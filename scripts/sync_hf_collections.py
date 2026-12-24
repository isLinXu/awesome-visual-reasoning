#!/usr/bin/env python3
"""Create/sync Hugging Face Collections, one per taxonomy category.

Each category collection contains:
  * the flagship survey paper (arXiv:2612.20089),
  * the full Awesome Visual Reasoning dataset,
  * every corpus/classics paper in that category that already has a HF paper page.

A parent collection indexes all six category collections.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Any

import yaml
from huggingface_hub import HfApi
from huggingface_hub.hf_api import Collection

ROOT = Path(__file__).resolve().parents[1]
TAXONOMY = ROOT / "config" / "taxonomy.yml"
PAPERS = ROOT / "data" / "papers.json"
HF_PAPER_CACHE = ROOT / "data" / "hf_paper_ids.json"

FLAGSHIP_PAPER = "2612.20089"
DEFAULT_NAMESPACE = "gatilin"
DEFAULT_DATASET = "gatilin/awesome-visual-reasoning"
PARENT_TITLE = "Awesome Visual Reasoning · Taxonomy Index"


def _clean_intro(text: str, limit: int = 150) -> str:
    flat = re.sub(r"\s+", " ", (text or "").strip())
    if len(flat) <= limit:
        return flat
    return flat[: limit - 1].rstrip() + "…"


def _note(text: str, limit: int = 500) -> str:
    return text if len(text) <= limit else text[: limit - 1].rstrip() + "…"


def _load_candidates() -> list[dict[str, Any]]:
    config = yaml.safe_load(TAXONOMY.read_text(encoding="utf-8"))
    papers_doc = json.loads(PAPERS.read_text(encoding="utf-8"))
    paper_records: dict[str, dict[str, Any]] = papers_doc.get("papers") or {}

    groups: list[dict[str, Any]] = []
    for category in config.get("categories", []):
        candidates: dict[str, dict[str, Any]] = {}

        for order, classic in enumerate(category.get("classics") or []):
            pid = classic.get("id")
            if not pid:
                continue
            candidates[pid] = {
                "priority": 0,
                "order": order,
                "note": classic.get("note", ""),
                "score": 0.0,
                "published": "",
            }

        for pid, record in paper_records.items():
            if category["id"] not in (record.get("categories") or []):
                continue
            if pid in candidates:
                continue
            candidates[pid] = {
                "priority": 1,
                "order": 0,
                "note": "",
                "score": float(record.get("score") or 0.0),
                "published": record.get("published", ""),
            }

        groups.append({"category": category, "candidates": candidates})
    return groups


def _probe_papers(api: HfApi, ids: set[str], refresh: bool = False) -> dict[str, str | None]:
    """Return arxiv_id -> HF paper title.

    data/hf_paper_ids.json is the authoritative cache. By default no network probe
    happens; pass --refresh-cache to check newly added ids conservatively.
    """
    cache: dict[str, dict[str, str]] = {}
    if HF_PAPER_CACHE.exists():
        cache = json.loads(HF_PAPER_CACHE.read_text(encoding="utf-8"))

    found: dict[str, str | None] = {
        pid: (cache[pid].get("title") or None)
        for pid in ids
        if pid in cache and not cache[pid].get("missing")
    }

    if not refresh:
        return found

    unknown = sorted(pid for pid in ids if pid not in cache)
    if not unknown:
        return found

    newly_found = 0
    newly_missing = 0
    for index, pid in enumerate(unknown, start=1):
        value: dict[str, str] | None = None
        for attempt in range(4):
            try:
                info = api.paper_info(pid)
                published = info.published_at.date().isoformat() if info.published_at else ""
                value = {"title": info.title, "published": published}
                break
            except Exception as exc:
                status = getattr(getattr(exc, "response", None), "status_code", None)
                if status == 404:
                    value = {"missing": True}
                    break
                if attempt == 3:
                    print(
                        f"  paper_info failed for {pid}: {type(exc).__name__}",
                        file=sys.stderr,
                    )
                else:
                    time.sleep(2 ** attempt)
        if value is None:
            # Transient failure: do not poison the cache.
            continue
        cache[pid] = value
        if value.get("missing"):
            newly_missing += 1
            found[pid] = None
        else:
            newly_found += 1
            found[pid] = value.get("title") or pid
        if index % 25 == 0:
            print(f"  probed {index}/{len(unknown)} unknown ids", file=sys.stderr)

    HF_PAPER_CACHE.write_text(
        json.dumps(dict(sorted(cache.items())), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(
        f"  cache refreshed: +{newly_found} found, +{newly_missing} missing, "
        f"total {len(cache)}"
    )
    return found


def _ordered_selection(
    candidates: dict[str, dict[str, Any]],
    available: dict[str, str | None],
    limit: int,
) -> list[tuple[str, dict[str, Any]]]:
    classics = [
        (pid, meta)
        for pid, meta in candidates.items()
        if meta["priority"] == 0 and available.get(pid) is not None
    ]
    classics.sort(key=lambda pair: pair[1]["order"])

    recent = [
        (pid, meta)
        for pid, meta in candidates.items()
        if meta["priority"] == 1 and available.get(pid) is not None
    ]
    recent.sort(key=lambda pair: pair[1]["published"], reverse=True)
    recent.sort(key=lambda pair: -pair[1]["score"])

    return (classics + recent)[:limit]


def _get_or_create_collection(
    api: HfApi, namespace: str, title: str, description: str
) -> Collection:
    for existing in api.list_collections(owner=namespace):
        if existing.title == title:
            api.update_collection_metadata(
                existing.slug, description=_clean_intro(description)
            )
            return existing
    collection = api.create_collection(
        title=title,
        namespace=namespace,
        description=_clean_intro(description),
        exists_ok=True,
    )
    api.update_collection_metadata(collection.slug, description=_clean_intro(description))
    return collection


def _add_item(
    api: HfApi,
    collection_slug: str,
    item_id: str,
    item_type: str,
    note: str,
    dry_run: bool = False,
) -> None:
    if dry_run:
        return
    api.add_collection_item(
        collection_slug=collection_slug,
        item_id=item_id,
        item_type=item_type,
        note=_note(note),
        exists_ok=True,
    )


def _refresh_notes(api: HfApi, collection_slug: str, notes: dict[str, str]) -> None:
    """Refresh notes using each item's internal object id."""
    collection = api.get_collection(collection_slug)
    for item in collection.items:
        wanted = notes.get(item.item_id)
        if wanted is not None and item.note != wanted:
            api.update_collection_item(
                collection_slug=collection_slug,
                item_object_id=item.item_object_id,
                note=wanted,
            )


def _paper_note(meta: dict[str, Any], title: str) -> str:
    """Build an English-only note; paper titles from HF are already in English."""
    bits = []
    if meta["priority"] == 1:
        bits.append(f"score {meta['score']:g}")
        if meta["published"]:
            bits.append(meta["published"])
    bits.append(title)
    return " · ".join(bits)


def sync(args: argparse.Namespace) -> None:
    api = HfApi()
    groups = _load_candidates()

    all_ids = {FLAGSHIP_PAPER}
    for group in groups:
        all_ids.update(group["candidates"])
    available = _probe_papers(api, all_ids, refresh=args.refresh_cache)

    plans: list[dict[str, Any]] = []
    for group in groups:
        category = group["category"]
        selected = _ordered_selection(group["candidates"], available, args.limit)
        title = (
            f"Awesome Visual Reasoning · {category.get('emoji', '')} {category['name']}".strip()
        )
        plans.append(
            {
                "category": category,
                "title": title,
                "description": category.get("intro_en") or category.get("intro", ""),
                "selected": selected,
            }
        )
        print(
            f"{category['id']:28} {len(selected):3} HF paper pages available "
            f"(pool: {len(group['candidates'])})"
        )

    if args.dry_run:
        print("\nDry run only; no collections were created or modified.")
        return

    collection_slugs: list[str] = []
    manifest_rows: list[str] = []

    for plan in plans:
        category = plan["category"]
        collection = _get_or_create_collection(
            api, args.namespace, plan["title"], plan["description"]
        )
        collection_slugs.append(collection.slug)
        notes: dict[str, str] = {}

        flagship_note = (
            "Flagship survey: unified decision-theoretic framework, "
            "empirical corpus and roadmap."
        )
        dataset_note = (
            "Full machine-readable corpus with papers, curated lists, "
            "repos and star history."
        )
        _add_item(api, collection.slug, FLAGSHIP_PAPER, "paper", flagship_note)
        notes[FLAGSHIP_PAPER] = flagship_note
        _add_item(api, collection.slug, args.dataset, "dataset", dataset_note)
        notes[args.dataset] = dataset_note
        for pid, meta in plan["selected"]:
            title = available[pid]
            if title is None:
                continue
            note = _paper_note(meta, title)
            _add_item(api, collection.slug, pid, "paper", note)
            notes[pid] = note
        _refresh_notes(api, collection.slug, notes)

        url = f"https://huggingface.co/collections/{collection.slug}"
        print(f"{category['name']}: {url} ({len(plan['selected'])} papers + dataset + survey)")
        manifest_rows.append(
            f"| {category.get('emoji', '')} {category['name']} | "
            f"{len(plan['selected'])} | [Collection]({url}) |"
        )

    parent = _get_or_create_collection(
        api,
        args.namespace,
        PARENT_TITLE,
        "Six curated Hugging Face collections following the Awesome Visual Reasoning taxonomy.",
    )
    parent_notes: dict[str, str] = {}
    for slug in collection_slugs:
        note = "Taxonomy track collection."
        _add_item(api, parent.slug, slug, "collection", note)
        parent_notes[slug] = note
    _add_item(api, parent.slug, FLAGSHIP_PAPER, "paper", "Flagship survey paper.")
    parent_notes[FLAGSHIP_PAPER] = "Flagship survey paper."
    _add_item(api, parent.slug, args.dataset, "dataset", "Full machine-readable corpus.")
    parent_notes[args.dataset] = "Full machine-readable corpus."
    _refresh_notes(api, parent.slug, parent_notes)

    manifest = [
        "# Hugging Face Collections",
        "",
        "Category-based collections generated by `scripts/sync_hf_collections.py`.",
        "",
        f"- Index: [{PARENT_TITLE}](https://huggingface.co/collections/{parent.slug})",
        f"- Dataset: [{args.dataset}](https://huggingface.co/datasets/{args.dataset})",
        "",
        "| Category | Papers with HF pages | Collection |",
        "| --- | ---: | --- |",
        *manifest_rows,
        "",
    ]
    if args.manifest:
        args.manifest.write_text("\n".join(manifest), encoding="utf-8")
        print(f"Wrote manifest: {args.manifest}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--namespace", default=os.environ.get("HF_NAMESPACE", DEFAULT_NAMESPACE))
    parser.add_argument("--dataset", default=os.environ.get("HF_DATASET_REPO", DEFAULT_DATASET))
    parser.add_argument("--limit", type=int, default=100, help="每类最多收录多少篇论文")
    parser.add_argument("--dry-run", action="store_true", help="只统计，不创建/修改合集")
    parser.add_argument(
        "--refresh-cache",
        action="store_true",
        help="检查缓存中新出现的 arXiv ID 是否已有 HF 论文页",
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=ROOT / "datasets" / "COLLECTIONS.md",
        help="写入合集链接清单的路径",
    )
    args = parser.parse_args()
    sync(args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
