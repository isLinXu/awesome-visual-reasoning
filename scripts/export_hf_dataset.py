#!/usr/bin/env python3
"""Export the Awesome Visual Reasoning corpus to a Hugging Face Datasets repo.

The GitHub repository keeps the canonical daily-updated JSON files under data/.
This script turns them into the five existing tabular configs that the Hub
Dataset Viewer opens directly (papers, paper_lists, repos, repo_star_history,
stats), while additively supporting cross-cutting `topics` (e.g. visual-opd).
Publishing to Hugging Face Hub is strictly opt-in via --publish.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
DOCS_DIR = ROOT / "docs"
CARD_TEMPLATE = ROOT / "datasets" / "README.md"
DEFAULT_OUTPUT = ROOT / "hf_dataset"
DEFAULT_REPO_ID = "gatilin/awesome-visual-reasoning"
EXPECTED_CONFIGS = ("papers", "paper_lists", "repos", "repo_star_history", "stats")


def _read_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    with path.open("r", encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def _write_jsonl(path: Path, rows: Iterable[dict[str, Any]]) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with path.open("w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False, separators=(",", ":")))
            fh.write("\n")
            count += 1
    return count


def _as_list(value: Any) -> list[Any]:
    if value is None:
        return []
    return value if isinstance(value, list) else [value]


_TABLE_BLOCK_RE = re.compile(
    r"<!-- table:start (classics|papers) -->(.*?)<!-- table:end \1 -->", re.DOTALL
)
_ARXIV_LINK_RE = re.compile(r"\[📄\s*([^\]]+)\]\((https://arxiv\.org/abs/([^)]+))\)")
_CODE_LINK_RE = re.compile(r"\[💻\]\(([^)]+)\)")
_CATEGORY_RE = re.compile(r"`([a-zA-Z-]+\.[A-Z]{2})`")
_BACKTICK_RE = re.compile(r"`([^`]+)`")


def _split_md_row(line: str) -> list[str]:
    inner = line.strip().strip("|")
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", inner)]


def _parse_paper_lists(
    category_names: dict[str, str],
    topic_names: dict[str, str],
    paper_topics: dict[str, list[str]],
) -> list[dict[str, Any]]:
    """Extract curated paper-table rows from the six tracks and cross-cutting topics."""
    rows: list[dict[str, Any]] = []
    for path in sorted(DOCS_DIR.glob("*.md")):
        slug = path.stem
        is_category = slug in category_names
        is_topic = slug in topic_names
        if not is_category and not is_topic:
            continue
        display_name = category_names[slug] if is_category else topic_names[slug]
        text = path.read_text(encoding="utf-8")
        for kind, block in _TABLE_BLOCK_RE.findall(text):
            for line in block.splitlines():
                if not line.strip().startswith("|"):
                    continue
                cells = _split_md_row(line)
                if len(cells) < 5 or cells[1].startswith(":"):
                    continue
                if cells[0] in {"日期", "Date"}:
                    continue
                if is_topic and len(cells) >= 6:
                    # Cross-cutting topic tables: | 日期 | 论文 | 作者 | 子方向 | 核心贡献 | 链接 |
                    date, title, authors, subtype_cell, summary, links = cells[:6]
                    subtype_match = _BACKTICK_RE.search(subtype_cell)
                    subtype = subtype_match.group(1) if subtype_match else subtype_cell.strip("` ")
                else:
                    date, title, authors, summary, links = cells[:5]
                    subtype = ""
                arxiv_match = _ARXIV_LINK_RE.search(links)
                code_match = _CODE_LINK_RE.search(links)
                category_match = _CATEGORY_RE.search(links)
                if not arxiv_match:
                    continue
                arxiv_id = arxiv_match.group(3)
                row_topics = list(paper_topics.get(arxiv_id, []))
                if is_topic and slug not in row_topics:
                    row_topics.append(slug)
                row_topics = sorted(set(row_topics))
                rows.append(
                    {
                        "category": slug,
                        "category_name": display_name,
                        "table": kind,
                        "date": date,
                        "title": title.strip("*"),
                        "authors": authors,
                        "summary": summary,
                        "arxiv_id": arxiv_id,
                        "url": arxiv_match.group(2),
                        "primary_category": category_match.group(1) if category_match else "",
                        "code_url": code_match.group(1) if code_match else "",
                        "source_file": f"docs/{path.name}",
                        "topics": row_topics,
                        "subtype": subtype,
                    }
                )
    rows.sort(key=lambda row: (row["category"], row["table"], row["date"], row["arxiv_id"]), reverse=True)
    return rows


def build_rows() -> tuple[dict[str, list[dict[str, Any]]], dict[str, str]]:
    papers_doc = _read_json(DATA_DIR / "papers.json")
    repos_doc = _read_json(DATA_DIR / "repos.json")
    stats_doc = _read_json(DATA_DIR / "stats.json")
    category_names = {
        slug: info.get("name", slug)
        for slug, info in (stats_doc.get("categories") or {}).items()
    }
    topic_names = {
        slug: info.get("name", slug)
        for slug, info in (stats_doc.get("topics") or {}).items()
    }

    papers_updated = papers_doc.get("updated", "")
    repos_updated = repos_doc.get("updated", "")
    stats_updated = stats_doc.get("generated_at", "")
    source_updated = max(filter(None, (papers_updated, repos_updated, stats_updated)), default="")

    papers: dict[str, dict[str, Any]] = papers_doc.get("papers") or {}
    repos: dict[str, dict[str, Any]] = repos_doc.get("repos") or {}
    paper_topics = {
        arxiv_id: _as_list(record.get("topics")) for arxiv_id, record in papers.items()
    }

    paper_rows = [
        {
            "arxiv_id": arxiv_id,
            "title": record.get("title", ""),
            "published": record.get("published", ""),
            "url": record.get("url", ""),
            "categories": _as_list(record.get("categories")),
            "topics": _as_list(record.get("topics")),
            "primary_category": record.get("primary_category", ""),
            "score": record.get("score", 0.0),
            "first_seen": record.get("first_seen", ""),
            "source_updated": papers_updated,
        }
        for arxiv_id, record in papers.items()
    ]
    paper_rows.sort(key=lambda row: (row["published"], row["arxiv_id"]), reverse=True)

    repo_rows = []
    history_rows = []
    for full_name, record in repos.items():
        history = _as_list(record.get("history"))
        owner, _, name = full_name.partition("/")
        repo_rows.append(
            {
                "full_name": full_name,
                "owner": owner,
                "name": name or owner,
                "url": record.get("url", ""),
                "description": record.get("description", ""),
                "stars": record.get("stars", 0),
                "forks": record.get("forks", 0),
                "language": record.get("language", ""),
                "topics": _as_list(record.get("topics")),
                "categories": _as_list(record.get("categories")),
                "pushed_at": record.get("pushed_at", ""),
                "created_at": record.get("created_at", ""),
                "archived": bool(record.get("archived", False)),
                "first_seen": record.get("first_seen", ""),
                "last_seen": record.get("last_seen", ""),
                "delta_7d": record.get("delta_7d"),
                "delta_30d": record.get("delta_30d"),
                "is_new": bool(record.get("is_new", False)),
                "velocity": record.get("velocity", 0.0),
                "history_days": len(history),
                "source_updated": repos_updated,
            }
        )
        for point in history:
            if not isinstance(point, dict):
                continue
            history_rows.append(
                {
                    "full_name": full_name,
                    "date": point.get("date", ""),
                    "stars": point.get("stars"),
                    "source_updated": repos_updated,
                }
            )
    repo_rows.sort(key=lambda row: (-row["stars"], row["full_name"]))
    history_rows.sort(key=lambda row: (row["full_name"], row["date"]))

    global_labels = {
        "papers_total": "Indexed papers",
        "papers_in_docs": "Papers displayed in docs",
        "papers_new_7d": "New papers in last 7 days",
        "papers_last_30d": "Papers in last 30 days",
        "repos_total": "Tracked repositories",
        "repos_stars_total": "Cumulative GitHub stars",
    }
    stats_rows = [
        {
            "scope": "global",
            "key": key,
            "name": global_labels.get(key, key.replace("_", " ")),
            "value": stats_doc.get(key),
            "papers": None,
            "papers_last_30d": None,
            "papers_new_7d": None,
            "rows_in_doc": None,
            "source_updated": stats_updated,
        }
        for key in global_labels
    ]
    for slug, info in (stats_doc.get("categories") or {}).items():
        stats_rows.append(
            {
                "scope": "category",
                "key": slug,
                "name": info.get("name", slug),
                "value": None,
                "papers": info.get("papers"),
                "papers_last_30d": info.get("papers_last_30d"),
                "papers_new_7d": info.get("papers_new_7d"),
                "rows_in_doc": info.get("rows_in_doc"),
                "source_updated": stats_updated,
            }
        )
    for slug, info in (stats_doc.get("topics") or {}).items():
        stats_rows.append(
            {
                "scope": "topic",
                "key": slug,
                "name": info.get("name", slug),
                "value": None,
                "papers": info.get("papers"),
                "papers_last_30d": info.get("papers_last_30d"),
                "papers_new_7d": info.get("papers_new_7d"),
                "rows_in_doc": info.get("rows_in_doc"),
                "source_updated": stats_updated,
            }
        )

    paper_list_rows = _parse_paper_lists(category_names, topic_names, paper_topics)

    rows = {
        "papers": paper_rows,
        "paper_lists": paper_list_rows,
        "repos": repo_rows,
        "repo_star_history": history_rows,
        "stats": stats_rows,
    }
    meta = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source_updated": source_updated,
        "papers_total": str(len(paper_rows)),
        "paper_list_rows": str(len(paper_list_rows)),
        "repos_total": str(len(repo_rows)),
        "history_rows": str(len(history_rows)),
        "stats_rows": str(len(stats_rows)),
    }
    return rows, meta


def render_card(meta: dict[str, str]) -> str:
    template = CARD_TEMPLATE.read_text(encoding="utf-8")
    for key, value in meta.items():
        template = template.replace("{{" + key.upper() + "}}", value)
    return template


def export(output: Path) -> dict[str, int]:
    rows, meta = build_rows()
    if output.exists():
        shutil.rmtree(output)
    output.mkdir(parents=True, exist_ok=True)
    (output / "data").mkdir(exist_ok=True)

    counts: dict[str, int] = {}
    for name, records in rows.items():
        counts[name] = _write_jsonl(output / "data" / f"{name}.jsonl", records)
    (output / "README.md").write_text(render_card(meta), encoding="utf-8")

    print(f"Exported HF dataset to {output}")
    for name, count in counts.items():
        print(f"  {name}: {count} rows")
    print(f"  source_updated: {meta['source_updated']}")
    return counts


def verify(output: Path) -> None:
    """Verify exact 5 configs, ID parity, categories, and topics against data/*.json."""
    papers_src = _read_json(DATA_DIR / "papers.json").get("papers") or {}
    repos_src = _read_json(DATA_DIR / "repos.json").get("repos") or {}
    stats_src = _read_json(DATA_DIR / "stats.json")

    actual_files = sorted(p.stem for p in (output / "data").glob("*.jsonl"))
    if actual_files != sorted(EXPECTED_CONFIGS):
        raise SystemExit(
            f"Config mismatch: expected {sorted(EXPECTED_CONFIGS)}, got {actual_files}"
        )

    exported_papers = _read_jsonl(output / "data" / "papers.jsonl")
    exported_paper_map = {row["arxiv_id"]: row for row in exported_papers}
    if set(exported_paper_map) != set(papers_src):
        missing = sorted(set(papers_src) - set(exported_paper_map))
        extra = sorted(set(exported_paper_map) - set(papers_src))
        raise SystemExit(f"papers ID mismatch: missing={missing[:10]}, extra={extra[:10]}")
    for arxiv_id, src_rec in papers_src.items():
        exp_rec = exported_paper_map[arxiv_id]
        if exp_rec.get("categories") != _as_list(src_rec.get("categories")):
            raise SystemExit(f"categories mismatch for {arxiv_id}")
        if exp_rec.get("topics") != _as_list(src_rec.get("topics")):
            raise SystemExit(f"topics mismatch for {arxiv_id}")

    exported_repos = _read_jsonl(output / "data" / "repos.jsonl")
    exported_repo_ids = {row["full_name"] for row in exported_repos}
    if exported_repo_ids != set(repos_src):
        missing = sorted(set(repos_src) - exported_repo_ids)
        extra = sorted(exported_repo_ids - set(repos_src))
        raise SystemExit(f"repos ID mismatch: missing={missing[:10]}, extra={extra[:10]}")

    exported_lists = _read_jsonl(output / "data" / "paper_lists.jsonl")
    missing_list_ids = sorted(
        {
            row["arxiv_id"]
            for row in exported_lists
            if row["table"] == "papers" and row["arxiv_id"] not in exported_paper_map
        }
    )
    if missing_list_ids:
        raise SystemExit(f"paper_lists contains unknown paper IDs: {missing_list_ids[:10]}")

    expected_stats_topics = set((stats_src.get("topics") or {}).keys())
    exported_stats = _read_jsonl(output / "data" / "stats.jsonl")
    exported_stats_topics = {r["key"] for r in exported_stats if r["scope"] == "topic"}
    if exported_stats_topics != expected_stats_topics:
        raise SystemExit(
            f"stats topics mismatch: expected {sorted(expected_stats_topics)}, "
            f"got {sorted(exported_stats_topics)}"
        )
    for topic_slug in expected_stats_topics:
        src_topic_ids = {
            pid for pid, rec in papers_src.items() if topic_slug in _as_list(rec.get("topics"))
        }
        list_topic_ids = {
            row["arxiv_id"] for row in exported_lists if row["category"] == topic_slug
        }
        if src_topic_ids != list_topic_ids:
            raise SystemExit(
                f"topic '{topic_slug}' ID mismatch between papers and paper_lists: "
                f"only_in_papers={sorted(src_topic_ids - list_topic_ids)[:10]}, "
                f"only_in_lists={sorted(list_topic_ids - src_topic_ids)[:10]}"
            )

    print(
        f"Verified {len(EXPECTED_CONFIGS)} configs: "
        f"{len(exported_paper_map)} papers, {len(exported_repo_ids)} repos, "
        f"{len(exported_lists)} paper_lists rows, {len(exported_stats)} stats rows, "
        f"topics={sorted(expected_stats_topics)}"
    )


def publish(output: Path, repo_id: str, commit_message: str) -> None:
    try:
        from huggingface_hub import HfApi
    except ImportError as exc:  # pragma: no cover - depends on local env
        raise SystemExit("请先安装 huggingface_hub：pip install huggingface_hub") from exc

    # Prefer the workflow secret; fall back to a locally cached HF login.
    token = os.environ.get("HF_TOKEN", "").strip() or None
    api = HfApi(token=token)
    api.create_repo(repo_id=repo_id, repo_type="dataset", exist_ok=True, private=False)
    api.upload_folder(
        folder_path=str(output),
        repo_id=repo_id,
        repo_type="dataset",
        commit_message=commit_message,
    )
    print(f"Published dataset to https://huggingface.co/datasets/{repo_id}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="输出目录")
    parser.add_argument(
        "--repo-id",
        default=os.environ.get("HF_DATASET_REPO", DEFAULT_REPO_ID),
        help="Hugging Face dataset repo id",
    )
    parser.add_argument("--verify", action="store_true", help="校验导出配置、ID 一致性与 topics 字段")
    parser.add_argument("--publish", action="store_true", help="导出后发布到 Hugging Face Hub")
    parser.add_argument("--skip-export", action="store_true", help="复用已导出目录，仅执行校验/发布")
    args = parser.parse_args()

    if not args.skip_export:
        export(args.output)
    elif not args.output.is_dir():
        raise SystemExit(f"输出目录不存在：{args.output}")

    if args.verify:
        verify(args.output)

    if args.publish:
        stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        publish(args.output, args.repo_id, f"chore: sync corpus from GitHub ({stamp})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
