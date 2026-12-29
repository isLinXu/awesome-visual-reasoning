#!/usr/bin/env python3
"""维护横切专题（topics）：在不改动 6 条主赛道归属与统计口径的前提下，
为 data/papers.json 挂载 `topics` 多标签并生成/增量刷新 `docs/<topic>.md`。

用法：
  python scripts/update_topics.py                      # 离线重建：仅扫描 data/papers.json
  python scripts/update_topics.py --fetch --days 45    # 增量抓取 arXiv 并同步专题表
  python scripts/update_topics.py --dry-run            # 预演，不写文件
"""

from __future__ import annotations

import argparse
import re
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from common import (
    ARXIV_API,
    DATA,
    DOCS,
    ROOT,
    arxiv_date_range,
    clean_text,
    http_get,
    load_config,
    log,
    md_escape,
    parse_arxiv_feed,
    read_json,
    replace_marked,
    replace_table_body,
    short_authors,
    shorten,
    today_utc,
    warn,
    write_if_changed,
    write_json,
)

PAPER_STORE = DATA / "papers.json"
READMES = [ROOT / "README.md", ROOT / "README_zh.md"]

_TRACK_SHORT = {
    "latent-visual-reasoning": "latent",
    "agentic-vision": "agentic",
    "video-reasoning": "video",
    "multimodal-reasoning": "multimodal",
    "efficient-visual-reasoning": "efficient",
    "vision-jev": "vision-jev",
}

_BOILERPLATE = re.compile(
    r"^(in this (paper|work|study)|we (propose|present|introduce|study|develop)|"
    r"this (paper|work|study) (proposes|presents|introduces)|here,? we)\b[,:]?\s*",
    re.I,
)


def has_modality_anchor(text: str, anchors: List[str]) -> bool:
    low = text.lower()
    return any(re.search(rf"\b{re.escape(a.lower())}\b", low) is not None for a in anchors)


def is_negative(text: str, negatives: List[str]) -> bool:
    low = text.lower()
    return any(n.lower() in low for n in negatives)


def match_topic_title(title: str, topic: Dict[str, Any]) -> bool:
    low = (title or "").lower()
    kw = topic.get("keywords") or {}
    if any(term.lower() in low for term in (kw.get("strong") or [])):
        return True
    for pat in (kw.get("title_regex") or []):
        if re.search(pat, title or "", re.I):
            return True
    return False


def match_topic_candidate(
    paper: Dict[str, Any],
    topic: Dict[str, Any],
    anchors: List[str],
    negatives: List[str],
) -> bool:
    text = f"{paper.get('title', '')} {paper.get('abstract', '')}"
    if anchors and not has_modality_anchor(text, anchors):
        return False
    exempt = {e.lower() for e in (topic.get("negative_exempt") or [])}
    active_neg = [n for n in negatives if n.lower() not in exempt]
    if active_neg and is_negative(text, active_neg):
        return False
    if match_topic_title(paper.get("title", ""), topic):
        return True
    if not topic.get("match_abstract", True):
        return False
    low_abs = (paper.get("abstract") or "").lower()
    return any(term.lower() in low_abs for term in ((topic.get("keywords") or {}).get("strong") or []))


def classify_subtype(title: str, note: str, topic: Dict[str, Any]) -> str:
    """按声明顺序匹配最贴切的子方向标签；未命中归入最后一个或 foundations。"""
    hay = f"{title} {note}".lower()
    # 先用标题精准判定，避免摘要里顺带提到 video/agent 造成误归
    title_low = (title or "").lower()
    for st in (topic.get("subtypes") or []):
        if any(k.lower() in title_low for k in (st.get("keywords") or [])):
            return str(st["id"])
    for st in (topic.get("subtypes") or []):
        if any(k.lower() in hay for k in (st.get("keywords") or [])):
            return str(st["id"])
    return "foundations"


def fetch_topic_arxiv(topic: Dict[str, Any], days: int, max_per_query: int) -> List[Dict[str, Any]]:
    date_filter = arxiv_date_range(days)
    collected: Dict[str, Dict[str, Any]] = {}
    for query in (topic.get("arxiv_queries") or []):
        params = {
            "search_query": f"({query}) AND {date_filter}",
            "start": 0,
            "max_results": max_per_query,
            "sortBy": "submittedDate",
            "sortOrder": "descending",
        }
        resp = http_get(ARXIV_API, params=params, timeout=40)
        if resp is None:
            warn(f"[topic:{topic['id']}] 查询失败，跳过: {query}")
            continue
        papers = parse_arxiv_feed(resp.content)
        fresh = 0
        for p in papers:
            if p["arxiv_id"] not in collected:
                collected[p["arxiv_id"]] = p
                fresh += 1
        log(f"  [topic:{topic['id']}] {len(papers):>3} 条 / 新增 {fresh:>3} ← {query[:72]}")
        time.sleep(3)
    return list(collected.values())


def parse_doc_rows(doc_path: Path, is_topic_doc: bool = False) -> Dict[str, Dict[str, str]]:
    """从现有 markdown 表格中提取人工或脚本已写入的 authors / note / github / subtype。"""
    result: Dict[str, Dict[str, str]] = {}
    if not doc_path.exists():
        return result
    content = doc_path.read_text(encoding="utf-8")
    m = re.search(r"<!-- table:start papers -->(.*?)<!-- table:end papers -->", content, re.S)
    if not m:
        return result
    for line in m.group(1).splitlines():
        if not line.lstrip().startswith("| 20"):
            continue
        id_match = re.search(r"https://arxiv\.org/abs/(\d{4}\.\d{4,5}|[a-z-]+/\d+)", line)
        if not id_match:
            continue
        pid = id_match.group(1)
        cols = [c.strip() for c in re.split(r"(?<!\\)\|", line)]
        if is_topic_doc and len(cols) >= 7:
            # | 日期 | 论文 | 作者 | 子方向 | 核心贡献 | 链接 |
            subtype_m = re.search(r"`([^`]+)`", cols[4])
            gh_m = re.search(r"\[💻\]\((https://github\.com/[^)]+)\)", cols[6])
            result[pid] = {
                "authors": cols[3],
                "subtype": subtype_m.group(1) if subtype_m else "",
                "note": cols[5],
                "github": gh_m.group(1) if gh_m else "",
            }
        elif not is_topic_doc and len(cols) >= 6:
            gh_m = re.search(r"\[💻\]\((https://github\.com/[^)]+)\)", cols[5])
            result[pid] = {
                "authors": cols[3],
                "note": cols[4],
                "github": gh_m.group(1) if gh_m else "",
            }
    return result


def contribution_of(text: str, limit: int = 110) -> str:
    cleaned = _BOILERPLATE.sub("", clean_text(text), count=1).strip()
    if cleaned:
        cleaned = cleaned[0].upper() + cleaned[1:]
    return shorten(cleaned, limit)


def extract_github(text: str) -> str:
    m = re.search(r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", text or "")
    if not m:
        return ""
    return m.group(0).rstrip(".,);:")


def build_row(
    pid: str,
    rec: Dict[str, Any],
    topic: Dict[str, Any],
    meta: Dict[str, str],
) -> str:
    date = rec.get("published") or "—"
    title = md_escape(rec.get("title", pid))
    authors = meta.get("authors") or md_escape(short_authors(rec.get("authors") or [])) or "—"
    note = meta.get("note") or md_escape(contribution_of(rec.get("summary", "") or rec.get("title", "")))
    subtype = meta.get("subtype") or classify_subtype(rec.get("title", ""), note, topic)

    primary = (rec.get("primary_category") or "").strip()
    url = rec.get("url") or f"https://arxiv.org/abs/{pid}"
    links = [f"[📄 {pid}]({url})"]
    if primary:
        links.append(f"`{primary}`")
    cats = rec.get("categories") or []
    if cats:
        short = _TRACK_SHORT.get(cats[0], cats[0])
        links.append(f"`→ {short}`")
    gh = meta.get("github") or rec.get("github_repo") or ""
    if gh:
        links.append(f"[💻]({gh})")

    return f"| {date} | **{title}** | {authors} | `{subtype}` | {note} | {' '.join(links)} |"


def main() -> int:
    parser = argparse.ArgumentParser(description="更新横切专题（topics）多标签与汇总文档")
    parser.add_argument("--fetch", action="store_true", help="同时从 arXiv 增量抓取新论文")
    parser.add_argument("--days", type=int, default=45, help="抓取回溯天数（配合 --fetch）")
    parser.add_argument("--topic", action="append", help="仅处理指定 topic id")
    parser.add_argument("--prune", action="store_true", help="移除不再命中标题规则或 manual_include 的误召回标签（纯 topic-only 条目一并清理）")
    parser.add_argument("--dry-run", action="store_true", help="不写文件")
    args = parser.parse_args()

    config = load_config()
    topics = config.get("topics") or []
    if not topics:
        log("config/taxonomy.yml 未配置 topics，跳过")
        return 0
    if args.topic:
        wanted = {t.lower() for t in args.topic}
        topics = [t for t in topics if t["id"].lower() in wanted]
        if not topics:
            warn(f"未找到 topic: {args.topic}")
            return 1

    filters = config["meta"].get("filters") or {}
    anchors = filters.get("modality_anchors") or []
    negatives = config.get("negative") or []
    max_per_query = int(config["meta"].get("arxiv_max_per_query", 80))

    store = read_json(PAPER_STORE, {"updated": "", "papers": {}})
    papers: Dict[str, Any] = store.get("papers", {})
    today_str = today_utc().strftime("%Y-%m-%d")

    # 预读所有主赛道文档，复用已有作者/简介/代码链接
    cat_meta: Dict[str, Dict[str, str]] = {}
    for cat in config["categories"]:
        doc_path = DOCS / Path(cat["doc"]).name
        for pid, info in parse_doc_rows(doc_path, is_topic_doc=False).items():
            cat_meta.setdefault(pid, info)

    store_changed = False

    for topic in topics:
        tid = topic["id"]
        doc_path = DOCS / Path(topic["doc"]).name
        existing_topic_meta = parse_doc_rows(doc_path, is_topic_doc=True)
        fetched_meta: Dict[str, Dict[str, str]] = {}
        new_count = 0

        # 1) 可选 arXiv 增量抓取（无损：已有论文不改 categories，新论文 categories: []）
        if args.fetch:
            log(f"━━ {topic.get('emoji', '•')} [topic:{tid}] 抓取最近 {args.days} 天 ━━")
            for p in fetch_topic_arxiv(topic, args.days, max_per_query):
                if not match_topic_candidate(p, topic, anchors, negatives):
                    continue
                pid = p["arxiv_id"]
                gh = extract_github(f"{p.get('abstract', '')} {p.get('comment', '')}")
                fetched_meta[pid] = {
                    "authors": md_escape(short_authors(p.get("authors") or [])),
                    "note": md_escape(contribution_of(p.get("abstract") or p.get("title", ""))),
                    "github": gh,
                }
                if pid in papers:
                    cur_topics = list(papers[pid].get("topics") or [])
                    if tid not in cur_topics:
                        cur_topics.append(tid)
                        papers[pid]["topics"] = sorted(set(cur_topics))
                        store_changed = True
                else:
                    papers[pid] = {
                        "title": p["title"],
                        "published": p.get("published", ""),
                        "url": p["url"],
                        "categories": [],
                        "topics": [tid],
                        "score": 0.0,
                        "primary_category": p.get("primary_category", ""),
                        "first_seen": p.get("published") or today_str,
                    }
                    if gh:
                        papers[pid]["github_repo"] = gh
                    store_changed = True
                    new_count += 1

        # 2) 全量扫描 data/papers.json：补打 topic 标签（--prune 时剔除不满足标题/manual_include 的误召回条目）
        manual_ids = {str(x).strip() for x in (topic.get("manual_include") or [])}
        strict_title_only = not topic.get("match_abstract", True)
        tagged_ids: List[str] = []
        pruned_tags = 0
        pruned_records: List[str] = []
        for pid, rec in list(papers.items()):
            cur_topics = list(rec.get("topics") or [])
            matched = pid in manual_ids or match_topic_title(rec.get("title", ""), topic)
            if matched:
                if tid not in cur_topics:
                    cur_topics.append(tid)
                    rec["topics"] = sorted(set(cur_topics))
                    store_changed = True
                tagged_ids.append(pid)
            elif tid in cur_topics:
                if args.prune and strict_title_only:
                    new_topics = [t for t in cur_topics if t != tid]
                    pruned_tags += 1
                    store_changed = True
                    if not (rec.get("categories") or []) and not new_topics:
                        pruned_records.append(pid)
                        del papers[pid]
                    elif new_topics:
                        rec["topics"] = new_topics
                    else:
                        rec.pop("topics", None)
                else:
                    tagged_ids.append(pid)
        if pruned_tags:
            log(f"  [topic:{tid}] 清理误召回标签 {pruned_tags} 条（其中移除纯 topic-only 记录 {len(pruned_records)} 条）")

        tagged_ids.sort(key=lambda pid: (papers[pid].get("published", ""), pid), reverse=True)
        max_rows = int(topic.get("max_rows", 300))

        rows: List[str] = []
        for pid in tagged_ids[:max_rows]:
            merged: Dict[str, str] = {}
            for src in (cat_meta.get(pid), fetched_meta.get(pid), existing_topic_meta.get(pid)):
                if not src:
                    continue
                for k, v in src.items():
                    if v:
                        merged[k] = v
            rows.append(build_row(pid, papers[pid], topic, merged))

        replace_table_body(doc_path, "papers", rows, dry_run=args.dry_run)
        if doc_path.exists() and not args.dry_run:
            txt = doc_path.read_text(encoding="utf-8")
            txt = replace_marked(txt, f"topic_{tid}", f"{len(tagged_ids):,}")
            write_if_changed(doc_path, txt)

        for readme_path in READMES:
            if not readme_path.exists() or args.dry_run:
                continue
            txt = readme_path.read_text(encoding="utf-8")
            txt = replace_marked(txt, f"topic_{tid}", f"{len(tagged_ids):,}")
            write_if_changed(readme_path, txt)

        log(f"  [topic:{tid}] 共 {len(tagged_ids)} 篇（本次新增入库 {new_count} 篇）→ {doc_path.name}")

    if store_changed and not args.dry_run:
        store["updated"] = today_utc().strftime("%Y-%m-%dT%H:%M:%SZ")
        store["papers"] = papers
        write_json(PAPER_STORE, store)

    return 0


if __name__ == "__main__":
    sys.exit(main())
