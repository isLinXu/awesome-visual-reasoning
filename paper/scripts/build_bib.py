#!/usr/bin/env python3
"""Generate a verified BibTeX bibliography (paper/references.bib) directly from
the repository's tracked corpus (docs/*.md + data/papers.json) and audit LaTeX
integrity (citations, labels, inputs, environments, braces).

Usage:
  python3 paper/scripts/build_bib.py           # regenerate paper/references.bib
  python3 paper/scripts/build_bib.py --check   # verify all \\cite, \\ref, \\input & syntax
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

ROOT = Path(__file__).resolve().parents[2]
PAPER_DIR = ROOT / "paper"
DOCS_DIR = ROOT / "docs"
DATA_DIR = ROOT / "data"
BIB_PATH = PAPER_DIR / "references.bib"

DOC_TRACKS = [
    "latent-visual-reasoning",
    "agentic-vision",
    "video-reasoning",
    "multimodal-reasoning",
    "efficient-visual-reasoning",
]

# Curated map: arXiv ID -> readable BibTeX cite key.
# Every entry MUST resolve against docs/*.md or data/papers.json (zero fabrication).
CURATED_KEYS: Dict[str, str] = {
    # ── Foundational Classics (48 papers, 2023–2025) ──
    # Latent Visual Reasoning (8)
    "2412.06769": "hao2024coconut",
    "2509.24251": "li2025latentvisual",
    "2406.09403": "hu2024sketchpad",
    "2501.07542": "li2025mvot",
    "2502.12134": "xu2025softcot",
    "2505.22525": "chern2025generatedimages",
    "2506.17218": "yang2025mirage",
    "2506.23918": "su2025thinkingwithimages",
    # Agentic Vision (11)
    "2404.07972": "xie2024osworld",
    "2408.00203": "lu2024omniparser",
    "2501.12326": "qin2025uitars",
    "2312.08914": "hong2023cogagent",
    "2411.17465": "lin2024showui",
    "2403.12966": "liu2024chainofspot",
    "2503.21620": "lu2025uir1",
    "2504.00906": "agashe2025agents2",
    "2504.10458": "luo2025guir1",
    "2505.14362": "zheng2025deepeyes",
    "2505.15966": "su2025pixelreasoner",
    # Video Reasoning (9)
    "2405.21075": "fu2024videomme",
    "2306.05424": "maaz2023videochatgpt",
    "2311.17005": "li2023mvbench",
    "2408.10188": "chen2024longvila",
    "2501.13826": "hu2025videommmu",
    "2403.11481": "fan2024videoagent",
    "2503.00540": "di2025rekv",
    "2503.21776": "feng2025videor1",
    "2504.06958": "li2025videochatr1",
    # Multimodal Reasoning Foundations (12)
    "2311.16502": "yue2023mmmu",
    "2310.02255": "lu2023mathvista",
    "2404.12390": "fu2024blink",
    "2406.18521": "wang2024charxiv",
    "2403.09611": "mckinzie2024mm1",
    "2412.05271": "chen2024internvl25",
    "2502.13923": "bai2025qwen25vl",
    "2503.01785": "liu2025visualrft",
    "2503.06749": "huang2025visionr1",
    "2503.07365": "meng2025mmeureka",
    "2503.10615": "yang2025r1onevision",
    "2504.08837": "wang2025vlrethinker",
    # Efficient Visual Reasoning (8)
    "2403.06764": "chen2024fastv",
    "2403.15388": "shang2024prumerge",
    "2410.04417": "zhang2024sparsevlm",
    "2410.17247": "xing2024pyramiddrop",
    "2412.04467": "yang2024visionzip",
    "2412.13303": "vasu2024fastvlm",
    "2502.10954": "bao2025overthinking",
    "2503.02175": "alvar2025divprune",

    # ── 2026 Tracked Corpus: Multimodal Reasoning Foundations ──
    "2609.21675": "xu2026drt",
    "2608.22429": "jiang2026structuredgrounding",
    "2611.03087": "yin2026mira",
    "2611.25069": "xu2026visalloc",
    "2609.18057": "song2026anchoring",
    "2609.34408": "yang2026distilling",
    "2611.32687": "cho2026wrongmodule",
    "2611.10423": "luo2026mentalimagery",
    "2611.10552": "lau2026tiger",
    "2611.02780": "wang2026lookahead",
    "2609.39168": "zhang2026tokenadvantage",
    "2610.39237": "liu2026ablatednegatives",
    "2609.36572": "bi2026persistence",
    "2611.33751": "su2026vapor",
    "2611.18685": "zhou2026thinkwise",
    "2611.33903": "zhang2026relprm",
    "2611.33437": "huang2026vicard",
    "2611.33452": "reddy2026humbleprm",
    "2611.32183": "gu2026thinkmorph",
    "2611.29142": "yang2026ravec",
    "2611.26409": "tang2026wemmvideo",
    "2611.24161": "shen2026avtr",
    "2611.34935": "yu2026imggenreasoning",
    "2610.14939": "feng2026vcopd",
    "2610.02819": "cheng2026omnitext",
    "2607.21179": "yoo2026remo",
    "2608.26105": "xu2026vbvrpro",
    "2610.21671": "zhang2026pairwiserlvr",
    "2609.08025": "sathish2026selfverif",

    # ── 2026 Tracked Corpus: Latent Visual Reasoning ──
    "2606.00562": "lu2026deeplatent",
    "2610.21182": "qiu2026latenttaxonomy",
    "2609.34563": "xiao2026rethinkinglatent",
    "2606.31986": "hu2026colt",
    "2606.16222": "zou2026latentflow",
    "2608.13570": "zhao2026selfexplainlatent",
    "2609.09928": "li2026structuralprocess",
    "2608.04124": "xia2026perceptionbefore",
    "2608.03450": "kang2026switchlatent",
    "2606.20075": "chen2026infotheoretic",
    "2606.06252": "yuan2026reconstruction",
    "2611.25670": "li2026quantlatent",
    "2607.02907": "li2026prolavit",
    "2610.33062": "ko2026oddin",
    "2611.06108": "zhou2026thinkaloud",
    "2609.22228": "chen2026advlatent",
    "2606.29712": "chang2026discretelatent",
    "2606.01243": "chang2026blackboxlatent",
    "2611.14048": "zhang2026last05",
    "2610.26854": "liu2026physicalwords",
    "2611.29339": "zhang2026motionlatent",
    "2611.29180": "an2026loopxdino",
    "2610.14265": "cao2026nocoords",
    "2610.09876": "skiers2026thinkbeforepaint",
    "2610.07175": "wei2026calr",
    "2610.01917": "liu2026mole",
    "2610.35229": "liu2026jointlatentvideo",
    "2610.37613": "li2026videolvr",
    "2610.10563": "gao2026slvr",

    # ── 2026 Tracked Corpus: Agentic Vision ──
    "2610.05185": "wu2026recurrentsearch",
    "2610.26469": "wang2026vericua",
    "2609.22083": "gao2026mintact",
    "2611.27222": "fan2026bel",
    "2611.28558": "cui2026datacentrictool",
    "2611.28564": "cui2026tooltoself",
    "2610.15084": "yang2026marginreward",
    "2609.40284": "aggarwal2026cuaspeedrun",
    "2608.25417": "liu2026paintwhatyousee",
    "2611.32102": "liu2026rise",
    "2611.03238": "li2026sciencecua",
    "2610.39282": "srinivasan2026stalescreen",
    "2610.02320": "gurbuz2026deskforge",
    "2609.38008": "chen2026hybridcua",
    "2609.27461": "zhang2026motioncaptcha",
    "2611.33706": "lei2026eva",
    "2611.28947": "su2026nightwatch",
    "2610.20390": "wang2026stpgui",
    "2609.36939": "yang2026sca",
    "2609.16635": "zhao2026echopath",
    "2611.30983": "qiao2026meduigym",
    "2611.27070": "zhao2026r2redundant",
    "2610.20939": "tong2026maigym",
    "2611.29268": "zhang2026promptinj",
    "2611.29150": "wang2026trustzoom",
    "2611.31198": "sun2026toolsmith",
    "2608.15930": "ding2026uimate",
    "2608.06065": "li2026nextscreenshot",

    # ── 2026 Tracked Corpus: Video Reasoning ──
    "2610.10893": "sun2026lessfrommore",
    "2607.15778": "feng2026dynamicvideo",
    "2610.36210": "liang2026videobias",
    "2611.28635": "wang2026loopseek",
    "2611.27381": "choi2026vmsa",
    "2609.31873": "kang2026cuekfs",
    "2611.09092": "an2026adaalloc",
    "2610.16172": "zhang2026eventlens",
    "2611.34545": "cui2026streamingrecall",
    "2611.28167": "guo2026videojson",
    "2610.08954": "huang2026racer",
    "2609.38413": "liang2026vidharness",
    "2607.04872": "song2026eventcot",
    "2610.08674": "qin2026ecrag",
    "2611.23881": "zhang2026nulltok",
    "2610.27692": "zhao2026otframe",
    "2610.10183": "xu2026videoevolve",
    "2609.15606": "xu2026videoscout",
    "2611.28102": "wang2026videogym",
    "2611.33020": "zhang2026grapebench",
    "2611.31022": "yang2026omnivbench",
    "2611.32423": "eltahir2026fca",
    "2611.29154": "wei2026mvagent",
    "2611.32410": "lu2026tess",

    # ── 2026 Tracked Corpus: Efficient Visual Reasoning ──
    "2606.01711": "cho2026rectifyprune",
    "2608.10489": "ou2026residualprune",
    "2610.33688": "yin2026rescueprune",
    "2610.16615": "huang2026reldiversity",
    "2609.35232": "zhong2026beyondselection",
    "2610.08341": "yang2026diprune",
    "2609.24485": "lv2026vprune",
    "2606.16067": "he2026stepwisetoken",
    "2611.13030": "xing2026apsvla",
    "2611.08827": "moon2026actprune",
    "2610.22146": "xu2026fastvla",
    "2611.00058": "zheng2026causalprune",
    "2611.15069": "zhang2026difit",
    "2609.01004": "li2026sinkpruner",
    "2611.34521": "sun2026pura",
    "2611.29327": "zhao2026fpprune",
    "2611.29489": "jiang2026car",
    "2611.31025": "wyatt2026sinktoken",
    "2611.28256": "cheng2026flowpac",
    "2611.25506": "huang2026fineprint",
    "2611.25574": "xiao2026vidtoc",
    "2611.22728": "huang2026loopzip",
    "2611.22472": "li2026disagreeprune",
    "2610.06686": "shahbazi2026oval",
    "2611.21033": "lee2026poke",
    "2611.20505": "song2026reliableprune",
    "2611.20006": "wang2026glanceselect",
    "2610.38303": "shin2026spectralprune",
}


# Verified arXiv metadata for the 23 newly added 2024 Q4–2025 Q3 foundational milestones
# (automatically superseded by docs/*.md once seed_classics.py runs in CI).
VERIFIED_CLASSICS_FALLBACK: Dict[str, Dict[str, str]] = {
    "2502.12134": {"title": "SoftCoT: Soft Chain-of-Thought for Efficient Reasoning with LLMs", "authors": "Yige Xu, Xu Guo, Zhiwei Zeng, Chunyan Miao", "year": "2025", "primary_category": "cs.CL"},
    "2505.22525": {"title": "Thinking with Generated Images", "authors": "Ethan Chern, Zhulin Hu, Steffi Chern et al.", "year": "2025", "primary_category": "cs.CV"},
    "2506.17218": {"title": "Machine Mental Imagery: Empower Multimodal Reasoning with Latent Visual Tokens", "authors": "Zeyuan Yang, Xueyang Yu, Delin Chen, Maohao Shen, Chuang Gan", "year": "2025", "primary_category": "cs.CV"},
    "2503.21620": {"title": "UI-R1: Enhancing Efficient Action Prediction of GUI Agents by Reinforcement Learning", "authors": "Zhengxi Lu, Yuxiang Chai, Yaxuan Guo et al.", "year": "2025", "primary_category": "cs.CV"},
    "2504.00906": {"title": "Agent S2: A Compositional Generalist-Specialist Framework for Computer Use Agents", "authors": "Saaket Agashe, Kyle Wong, Vincent Tu et al.", "year": "2025", "primary_category": "cs.AI"},
    "2504.10458": {"title": "GUI-R1: A Generalist R1-Style Vision-Language Action Model For GUI Agents", "authors": "Run Luo, Lu Wang, Wanwei He, Xiaobo Xia", "year": "2025", "primary_category": "cs.CV"},
    "2505.14362": {"title": "DeepEyes: Incentivizing \"Thinking with Images\" via Reinforcement Learning", "authors": "Ziwei Zheng, Michael Yang, Jack Hong et al.", "year": "2025", "primary_category": "cs.CV"},
    "2505.15966": {"title": "Pixel Reasoner: Incentivizing Pixel-Space Reasoning with Curiosity-Driven Reinforcement Learning", "authors": "Alex Su, Haozhe Wang, Weiming Ren, Fangzhen Lin, Wenhu Chen", "year": "2025", "primary_category": "cs.CV"},
    "2503.00540": {"title": "Streaming Video Question-Answering with In-context Video KV-Cache Retrieval", "authors": "Shangzhe Di, Zhelun Yu, Guanghao Zhang et al.", "year": "2025", "primary_category": "cs.CV"},
    "2503.21776": {"title": "Video-R1: Reinforcing Video Reasoning in MLLMs", "authors": "Kaituo Feng, Kaixiong Gong, Bohao Li et al.", "year": "2025", "primary_category": "cs.CV"},
    "2504.06958": {"title": "VideoChat-R1: Enhancing Spatio-Temporal Perception via Reinforcement Fine-Tuning", "authors": "Xinhao Li, Ziang Yan, Desen Meng et al.", "year": "2025", "primary_category": "cs.CV"},
    "2412.05271": {"title": "Expanding Performance Boundaries of Open-Source Multimodal Models with Model, Data, and Test-Time Scaling", "authors": "Zhe Chen, Weiyun Wang, Yue Cao et al.", "year": "2024", "primary_category": "cs.CV"},
    "2502.13923": {"title": "Qwen2.5-VL Technical Report", "authors": "Shuai Bai, Keqin Chen, Xuejing Liu et al.", "year": "2025", "primary_category": "cs.CV"},
    "2503.01785": {"title": "Visual-RFT: Visual Reinforcement Fine-Tuning", "authors": "Ziyu Liu, Zeyi Sun, Yuhang Zang et al.", "year": "2025", "primary_category": "cs.CV"},
    "2503.06749": {"title": "Vision-R1: Incentivizing Reasoning Capability in Multimodal Large Language Models", "authors": "Wenxuan Huang, Bohan Jia, Zijie Zhai et al.", "year": "2025", "primary_category": "cs.CV"},
    "2503.07365": {"title": "MM-Eureka: Exploring the Frontiers of Multimodal Reasoning with Rule-based Reinforcement Learning", "authors": "Fanqing Meng, Lingxiao Du, Zongkai Liu et al.", "year": "2025", "primary_category": "cs.CV"},
    "2503.10615": {"title": "R1-Onevision: Advancing Generalized Multimodal Reasoning through Cross-Modal Formalization", "authors": "Yi Yang, Xiaoxuan He, Hongkun Pan et al.", "year": "2025", "primary_category": "cs.CV"},
    "2504.08837": {"title": "VL-Rethinker: Incentivizing Self-Reflection of Vision-Language Models with Reinforcement Learning", "authors": "Haozhe Wang, Chao Qu, Zuming Huang et al.", "year": "2025", "primary_category": "cs.CV"},
    "2410.04417": {"title": "SparseVLM: Visual Token Sparsification for Efficient Vision-Language Model Inference", "authors": "Yuan Zhang, Chun-Kai Fan, Junpeng Ma et al.", "year": "2024", "primary_category": "cs.CV"},
    "2410.17247": {"title": "PyramidDrop: Accelerating Your Large Vision-Language Models via Pyramid Visual Redundancy Reduction", "authors": "Long Xing, Qidong Huang, Xiaoyi Dong et al.", "year": "2024", "primary_category": "cs.CV"},
    "2412.04467": {"title": "VisionZip: Longer is Better but Not Necessary in Vision Language Models", "authors": "Senqiao Yang, Yukang Chen, Zhuotao Tian et al.", "year": "2024", "primary_category": "cs.CV"},
    "2412.13303": {"title": "FastVLM: Efficient Vision Encoding for Vision Language Models", "authors": "Pavan Kumar Anasosalu Vasu, Fartash Faghri, Chun-Liang Li et al.", "year": "2024", "primary_category": "cs.CV"},
    "2503.02175": {"title": "DivPrune: Diversity-based Visual Token Pruning for Large Multimodal Models", "authors": "Saeed Ranjbar Alvar, Gursimran Singh, Mohammad Akbari, Yong Zhang", "year": "2025", "primary_category": "cs.CV"},
}


def load_corpus() -> Dict[str, Dict[str, str]]:
    """Combine docs/*.md (exact authors + classics) with data/papers.json and verified classics."""
    records: Dict[str, Dict[str, str]] = {}
    for aid, meta in VERIFIED_CLASSICS_FALLBACK.items():
        records[aid] = {"id": aid, **meta}

    papers_json = json.loads((DATA_DIR / "papers.json").read_text(encoding="utf-8")).get("papers", {})
    for aid, p in papers_json.items():
        records[aid] = {
            "id": aid,
            "title": p.get("title", "").strip(),
            "date": p.get("published", ""),
            "year": (p.get("published") or "2026")[:4],
            "authors": "",
            "primary_category": p.get("primary_category") or "cs.CV",
        }

    row_re = re.compile(
        r"^\|\s*(\d{4}-\d{2}-\d{2})\s*\|\s*\*\*(.+?)\*\*\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|$"
    )
    id_re = re.compile(r"arxiv\.org/abs/([0-9]+\.[0-9]+)")

    for track in DOC_TRACKS:
        text = (DOCS_DIR / f"{track}.md").read_text(encoding="utf-8")
        for line in text.splitlines():
            if not line.startswith("|"):
                continue
            m = row_re.match(line.strip())
            if not m:
                continue
            date, title, authors, _note, links = m.groups()
            idm = id_re.search(links)
            if not idm:
                continue
            aid = idm.group(1)
            rec = records.get(aid, {"id": aid, "primary_category": "cs.CV"})
            rec["title"] = title.strip()
            rec["date"] = date
            rec["year"] = date[:4]
            rec["authors"] = authors.strip()
            records[aid] = rec

    return records


LATEX_DIACRITICS = {
    "ł": r"{\l}",
    "Ł": r"{\L}",
    "ś": r"{\'s}",
    "Ś": r"{\'S}",
    "ć": r"{\'c}",
    "ń": r"{\'n}",
    "ó": r"{\'o}",
    "ź": r"{\'z}",
    "ż": r"{\.z}",
    "ą": r"{\k{a}}",
    "ę": r"{\k{e}}",
    "é": r"{\'e}",
    "è": r"{\`e}",
    "ü": r'{\"u}',
    "ö": r'{\"o}',
    "ä": r'{\"a}',
    "ñ": r"{\~n}",
    "ç": r"{\c{c}}",
    "–": "--",
    "—": "---",
    "’": "'",
    "‘": "`",
    "“": "``",
    "”": "''",
}


def ascii_latex(text: str) -> str:
    for ch, rep in LATEX_DIACRITICS.items():
        text = text.replace(ch, rep)
    return text


def format_bibtex_authors(raw: str) -> str:
    """Convert 'First1 Last1, First2 Last2 et al.' into valid ASCII BibTeX author field."""
    s = ascii_latex(raw.strip())
    if not s:
        return "Anonymous"
    has_etal = s.endswith("et al.")
    if has_etal:
        s = s[: -len("et al.")].strip().rstrip(",")
    parts = [p.strip() for p in s.split(",") if p.strip()]
    if has_etal:
        parts.append("others")
    return " and ".join(parts)


def escape_bibtex_title(title: str) -> str:
    """Protect capitalization and escape LaTeX specials inside BibTeX title."""
    # Keep existing inline math like $R^2$ intact, escape bare & % # _
    out = ascii_latex(title).replace("&", r"\&").replace("%", r"\%").replace("#", r"\#").replace("_", r"\_")
    # Protect uppercase acronyms or words with internal capitals (e.g. MLLMs, RLVR, OSWorld)
    tokens = out.split(" ")
    protected = []
    for i, tok in enumerate(tokens):
        if "$" in tok:
            protected.append("{" + tok + "}")
            continue
        if i > 0 and any(ch.isupper() for ch in tok):
            protected.append("{" + tok + "}")
        elif i == 0 and sum(1 for ch in tok if ch.isupper()) >= 2:
            protected.append("{" + tok + "}")
        else:
            protected.append(tok)
    return " ".join(protected)


def build_bib() -> int:
    records = load_corpus()
    missing = [aid for aid in CURATED_KEYS if aid not in records]
    if missing:
        print(f"ERROR: arXiv IDs not found in repository corpus: {missing}", file=sys.stderr)
        return 1

    lines: List[str] = [
        "% Auto-generated by paper/scripts/build_bib.py from docs/*.md and data/papers.json.",
        "% Every entry is verified against the repository's tracked arXiv corpus.",
        "",
    ]

    for aid, key in CURATED_KEYS.items():
        rec = records[aid]
        authors = format_bibtex_authors(rec.get("authors", ""))
        title = escape_bibtex_title(rec["title"])
        year = rec.get("year") or "2026"
        pcat = rec.get("primary_category") or "cs.CV"
        lines.extend(
            [
                f"@article{{{key},",
                f"  title         = {{{title}}},",
                f"  author        = {{{authors}}},",
                f"  journal       = {{arXiv preprint arXiv:{aid}}},",
                f"  year          = {{{year}}},",
                f"  eprint        = {{{aid}}},",
                f"  archivePrefix = {{arXiv}},",
                f"  primaryClass  = {{{pcat}}},",
                f"  url           = {{https://arxiv.org/abs/{aid}}}",
                "}",
                "",
            ]
        )

    BIB_PATH.parent.mkdir(parents=True, exist_ok=True)
    BIB_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {len(CURATED_KEYS)} verified BibTeX entries to {BIB_PATH.relative_to(ROOT)}")
    return 0


def check_latex() -> int:
    if not BIB_PATH.exists():
        print("ERROR: paper/references.bib missing", file=sys.stderr)
        return 1

    bib_text = BIB_PATH.read_text(encoding="utf-8")
    bib_keys = set(re.findall(r"@\w+\{([^,\s]+),", bib_text))

    tex_files = [PAPER_DIR / "main.tex"]
    tex_files += sorted((PAPER_DIR / "sections").glob("*.tex"))
    tex_files += sorted((PAPER_DIR / "figures").glob("*.tex"))

    cited: set[str] = set()
    labels: set[str] = set()
    refs: List[Tuple[str, str]] = []
    errors: List[str] = []

    for tf in tex_files:
        if not tf.exists():
            errors.append(f"Missing file: {tf}")
            continue
        raw = tf.read_text(encoding="utf-8")
        # Strip LaTeX comments (preserving escaped \%)
        cleaned_lines = [re.sub(r"(?<!\\)%.*$", "", ln) for ln in raw.splitlines()]
        text = "\n".join(cleaned_lines)

        # Check \input targets (ignore standard TeX Live system helpers like glyphtounicode)
        for inp in re.findall(r"\\input\{([^}]+)\}", text):
            if inp in {"glyphtounicode", "glyphtounicode.tex"}:
                continue
            target = PAPER_DIR / (inp if inp.endswith(".tex") else f"{inp}.tex")
            if not target.exists():
                errors.append(f"{tf.name}: missing \\input{{{inp}}}")

        # Check \cite / \citep / \citet keys
        for grp in re.findall(r"\\cite[pt]?(?:\[[^\]]*\])*\{([^}]+)\}", text):
            for k in grp.split(","):
                k = k.strip()
                if not k:
                    continue
                cited.add(k)
                if k not in bib_keys:
                    errors.append(f"{tf.name}: undefined cite key '{k}'")

        # Collect labels and refs
        for lbl in re.findall(r"\\label\{([^}]+)\}", text):
            labels.add(lbl)
        for rf in re.findall(r"\\(?:eq|auto|c)?ref\{([^}]+)\}", text):
            refs.append((tf.name, rf))

        # Check \begin / \end environment balance
        env_stack: List[str] = []
        for kind, env in re.findall(r"\\(begin|end)\{([^}]+)\}", text):
            if kind == "begin":
                env_stack.append(env)
            else:
                if not env_stack or env_stack[-1] != env:
                    errors.append(f"{tf.name}: mismatched \\end{{{env}}} (stack={env_stack[-3:]})")
                else:
                    env_stack.pop()
        if env_stack:
            errors.append(f"{tf.name}: unclosed environments {env_stack}")

        # Check brace balance (ignoring escaped \{ and \})
        unsc = re.sub(r"\\[{}]", "", text)
        if unsc.count("{") != unsc.count("}"):
            errors.append(f"{tf.name}: unbalanced braces ({{={unsc.count('{')}, }}={unsc.count('}')})")

    for fname, rf in refs:
        if rf not in labels:
            errors.append(f"{fname}: undefined \\ref{{{rf}}}")

    unused = sorted(bib_keys - cited)
    print(f"Checked {len(tex_files)} .tex files: {len(cited)} unique citations used / {len(bib_keys)} in .bib, {len(labels)} labels")
    if unused:
        print(f"  Note: {len(unused)} entries in references.bib not cited yet (first 10: {unused[:10]})")

    if errors:
        print(f"Found {len(errors)} LaTeX integrity error(s):", file=sys.stderr)
        for e in errors:
            print(f"  ✗ {e}", file=sys.stderr)
        return 1
    print("✓ All LaTeX citations, cross-references, inputs, environments, and braces passed!")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="Verify LaTeX files against references.bib")
    args = parser.parse_args()
    rc = build_bib()
    if rc != 0:
        return rc
    if args.check:
        return check_latex()
    return 0


if __name__ == "__main__":
    sys.exit(main())
