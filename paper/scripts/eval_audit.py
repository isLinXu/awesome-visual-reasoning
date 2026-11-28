#!/usr/bin/env python3
"""Evaluate manual dual-annotator audit on paper/scripts/audit_sample_100.csv
and compute deterministic score-margin diagnostics on the full corpus.

Usage:
  python3 paper/scripts/eval_audit.py               # evaluate human annotations if present, else run margin diagnostics
  python3 paper/scripts/eval_audit.py --latex       # emit ready-to-paste LaTeX confusion matrix table
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parents[2]
AUDIT_CSV = ROOT / "paper" / "scripts" / "audit_sample_100.csv"
TRACKS = [
    "multimodal-reasoning",
    "agentic-vision",
    "video-reasoning",
    "efficient-visual-reasoning",
    "latent-visual-reasoning",
]
SHORT_LABELS = {
    "multimodal-reasoning": "Multimodal",
    "agentic-vision": "Agentic",
    "video-reasoning": "Video",
    "efficient-visual-reasoning": "Efficient",
    "latent-visual-reasoning": "Latent",
}


def cohens_kappa(y1: List[str], y2: List[str], labels: List[str]) -> Tuple[float, float]:
    """Return (Cohen's kappa, asymptotic standard error)."""
    n = len(y1)
    if n == 0:
        return 0.0, 0.0
    po = sum(a == b for a, b in zip(y1, y2)) / n
    c1, c2 = Counter(y1), Counter(y2)
    pe = sum((c1[k] / n) * (c2[k] / n) for k in labels)
    if abs(1.0 - pe) < 1e-12:
        return 1.0, 0.0
    kappa = (po - pe) / (1.0 - pe)
    se = math.sqrt(max(po * (1.0 - po), 0.0) / (n * (1.0 - pe) ** 2))
    return kappa, se


def classification_metrics(y_true: List[str], y_pred: List[str], labels: List[str]) -> Dict[str, Dict[str, float]]:
    out: Dict[str, Dict[str, float]] = {}
    for lbl in labels:
        tp = sum(t == lbl and p == lbl for t, p in zip(y_true, y_pred))
        fp = sum(t != lbl and p == lbl for t, p in zip(y_true, y_pred))
        fn = sum(t == lbl and p != lbl for t, p in zip(y_true, y_pred))
        prec = tp / (tp + fp) if (tp + fp) else 0.0
        rec = tp / (tp + fn) if (tp + fn) else 0.0
        f1 = 2 * prec * rec / (prec + rec) if (prec + rec) else 0.0
        out[lbl] = {"precision": prec, "recall": rec, "f1": f1, "support": tp + fn}
    return out


def print_latex_confusion(y_true: List[str], y_pred: List[str], labels: List[str]) -> None:
    print("\n% Ready-to-paste LaTeX confusion matrix (rows = human gold, cols = automated classifier)")
    print(r"\begin{table}[t]")
    print(r"\centering")
    print(r"\caption{Confusion matrix of automated primary-track classification against human audit ($n=" + str(len(y_true)) + r"$).}")
    print(r"\label{tab:audit_confusion}")
    print(r"\footnotesize")
    print(r"\begin{tabular}{l r r r r r r}")
    print(r"\toprule")
    hdr = " & ".join(f"\\textbf{{{SHORT_LABELS[l]}}}" for l in labels)
    print(f"\\textbf{{Human \\textbackslash\\ Auto}} & {hdr} & \\textbf{{Recall}} \\\\")
    print(r"\midrule")
    for t in labels:
        row_cnts = [sum(yt == t and yp == p for yt, yp in zip(y_true, y_pred)) for p in labels]
        tot = sum(row_cnts)
        rec = 100.0 * row_cnts[labels.index(t)] / tot if tot else 0.0
        vals = " & ".join(f"\\textbf{{{c}}}" if i == labels.index(t) else str(c) for i, c in enumerate(row_cnts))
        print(f"{SHORT_LABELS[t]} & {vals} & {rec:.1f}\\% \\\\")
    print(r"\bottomrule")
    print(r"\end{tabular}")
    print(r"\end{table}")


def run_margin_diagnostics() -> None:
    """Compute exact score-margin clarity across all 991 papers (no human labels fabricated)."""
    papers = json.loads((ROOT / "data" / "papers.json").read_text(encoding="utf-8")).get("papers", {})
    tax_text = (ROOT / "config" / "taxonomy.yml").read_text(encoding="utf-8")
    cats_kw: Dict[str, Dict[str, List[str]]] = {}
    cur_cat = cur_lvl = None
    in_cats = False
    for ln in tax_text.splitlines():
        if ln.startswith("categories:"):
            in_cats = True
            continue
        if in_cats and ln and not ln[0].isspace() and not ln.startswith("#"):
            break
        if not in_cats:
            continue
        m = re.match(r"^\s*-\s+id:\s*(\S+)", ln)
        if m:
            cur_cat = m.group(1).strip('"')
            cats_kw[cur_cat] = {"strong": [], "medium": [], "weak": []}
            cur_lvl = None
            continue
        if cur_cat:
            lm = re.match(r"^\s+(strong|medium|weak):\s*$", ln)
            if lm:
                cur_lvl = lm.group(1)
                continue
            if re.match(r"^\s+[a-z_]+:", ln):
                cur_lvl = None
            if cur_lvl:
                tm = re.match(r'^\s+-\s+"?([^"#]+?)"?\s*$', ln)
                if tm:
                    cats_kw[cur_cat][cur_lvl].append(tm.group(1).strip().lower())

    snippets: Dict[str, str] = {}
    row_re = re.compile(r"^\|\s*(\d{4}-\d{2}-\d{2})\s*\|\s*\*\*(.+?)\*\*\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|$")
    id_re = re.compile(r"arxiv\.org/abs/([0-9]+\.[0-9]+)")
    for cid in TRACKS:
        for ln in (ROOT / "docs" / f"{cid}.md").read_text(encoding="utf-8").splitlines():
            m = row_re.match(ln.strip())
            if m:
                idm = id_re.search(m.group(5))
                if idm:
                    snippets[idm.group(1)] = m.group(4).lower()

    weights = {"strong": (6.0, 3.0), "medium": (3.0, 1.5), "weak": (1.0, 0.5)}
    margins: List[float] = []
    for pid, p in papers.items():
        t_txt = (p.get("title") or "").lower()
        a_txt = snippets.get(pid, "")
        prim = (p.get("categories") or [TRACKS[0]])[0]
        s_prim = float(p.get("score") or 0.0)
        s_sec = 0.0
        for cid, kws in cats_kw.items():
            if cid == prim:
                continue
            sc = 0.0
            for lvl, terms in kws.items():
                wt, wa = weights[lvl]
                for term in terms:
                    if term in t_txt:
                        sc += wt
                    elif term in a_txt:
                        sc += wa
            if sc > s_sec:
                s_sec = sc
        margins.append(s_prim - s_sec)

    margins.sort()
    n = len(margins)
    clear_3 = sum(m >= 3.0 for m in margins)
    clear_45 = sum(m >= 4.5 for m in margins)
    print(f"Deterministic Margin Audit (N={n} papers):")
    print(f"  Median top-1 vs. top-2 margin: {margins[n//2]:.1f} [IQR {margins[n//4]:.1f}, {margins[3*n//4]:.1f}]")
    print(f"  Margin >= 3.0: {clear_3}/{n} ({100*clear_3/n:.1f}%)")
    print(f"  Margin >= 4.5: {clear_45}/{n} ({100*clear_45/n:.1f}%)")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--latex", action="store_true", help="Print LaTeX confusion matrix")
    args = parser.parse_args()

    if not AUDIT_CSV.exists():
        print(f"ERROR: {AUDIT_CSV} not found", file=sys.stderr)
        return 1

    rows = list(csv.DictReader(AUDIT_CSV.open(encoding="utf-8")))
    a1 = [r["annotator_1_track"].strip() for r in rows]
    a2 = [r["annotator_2_track"].strip() for r in rows]
    pred = [r["assigned_track"].strip() for r in rows]

    has_a1 = all(x in TRACKS for x in a1)
    has_a2 = all(x in TRACKS for x in a2)

    if not has_a1:
        print(f"Manual audit columns in {AUDIT_CSV.relative_to(ROOT)} are not yet filled.")
        print("Fill 'annotator_1_track' (and optionally 'annotator_2_track') with one of:")
        print("  " + ", ".join(TRACKS))
        print("")
        run_margin_diagnostics()
        return 0

    acc1 = sum(p == t for p, t in zip(pred, a1)) / len(rows)
    m1 = classification_metrics(a1, pred, TRACKS)
    macro_f1 = sum(v["f1"] for v in m1.values()) / len(TRACKS)
    print(f"Automated Classifier vs. Annotator 1 (n={len(rows)}):")
    print(f"  Overall Primary-Track Accuracy: {100*acc1:.1f}% | Macro-F1: {100*macro_f1:.1f}%")
    for lbl in TRACKS:
        v = m1[lbl]
        print(f"  - {SHORT_LABELS[lbl]:10s}: P={100*v['precision']:5.1f}%, R={100*v['recall']:5.1f}%, F1={100*v['f1']:5.1f}% (n={int(v['support'])})")

    if has_a2:
        kappa, se = cohens_kappa(a1, a2, TRACKS)
        agree = sum(x == y for x, y in zip(a1, a2)) / len(rows)
        print(f"\nInter-Annotator Agreement (Annotator 1 vs. Annotator 2, n={len(rows)}):")
        print(f"  Raw agreement: {100*agree:.1f}% | Cohen's kappa: {kappa:.3f} (95% CI [{kappa - 1.96*se:.3f}, {min(1.0, kappa + 1.96*se):.3f}])")

    if args.latex:
        print_latex_confusion(a1, pred, TRACKS)
    return 0


if __name__ == "__main__":
    sys.exit(main())
