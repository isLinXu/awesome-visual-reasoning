<div align="center">

# Awesome Visual Reasoning

**A Continuously Updated Academic Taxonomy, Literature Survey & Open-Source Radar for Visual Reasoning**

<p>
  <b>English</b> &nbsp;|&nbsp; <a href="README_zh.md">简体中文</a>
</p>

[![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re)
[![Daily Tracking](https://github.com/isLinXu/awesome-visual-reasoning/actions/workflows/track.yml/badge.svg)](https://github.com/isLinXu/awesome-visual-reasoning/actions/workflows/track.yml)
[![Last Commit](https://img.shields.io/github/last-commit/isLinXu/awesome-visual-reasoning?style=flat-square&color=2563EB&label=last%20sync)](https://github.com/isLinXu/awesome-visual-reasoning/commits)
[![Update Cycle](https://img.shields.io/badge/cadence-daily%20automated-EA580C?style=flat-square)](.github/workflows/track.yml)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?style=flat-square)](scripts)
[![License: MIT](https://img.shields.io/badge/license-MIT-16A34A?style=flat-square)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/contributions-welcome-0D9488?style=flat-square)](CONTRIBUTING.md)

<br/>

[Motivation](#motivation-and-problem-formulation) ·
[Taxonomy](#research-taxonomy-and-paradigm-landscape) ·
[Foundational Works](#curated-foundational-literature) ·
[Bibliometrics](#bibliometric-overview-and-trends) ·
[Navigation](#navigation-and-readers-guide) ·
[Pipeline](#automated-curation-and-scoring-pipeline) ·
[Reproducibility](#local-deployment-and-customization) ·
[Citation](#citation)

<br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Awesome Visual Reasoning — Continuously Updated Academic Taxonomy, Literature Survey & Open-Source Radar">
</picture>

</div>

---

### Live Corpus & Ecosystem Statistics

| Indexed Papers (Corpus) | New in Last 7 Days (7-Day Δ) | Tracked Repositories | Cumulative GitHub Stars | Last Automated Sync |
| --: | --: | --: | --: | --: |
| **<!--STATS:papers-->1,085<!--/STATS:papers-->** | **<!--STATS:papers_new-->+65<!--/STATS:papers_new-->** | **<!--STATS:repos-->130<!--/STATS:repos-->** | **<!--STATS:stars-->363,943<!--/STATS:stars-->** | `<!--STATS:updated-->2026-12-05<!--/STATS:updated-->` |

> [!NOTE]
> This observatory tracks the central research question of **how multimodal foundation models perform deliberate reasoning over visual evidence**. Organized around four primary paradigms—**Latent Visual Reasoning**, **Agentic Vision**, **Video Reasoning**, and **Multimodal Reasoning Foundations**—together with a cross-cutting **Visual Reasoning Efficiency** axis, the repository runs a daily GitHub Actions pipeline across arXiv, HuggingFace Daily Papers, and GitHub.

---

## Motivation and Problem Formulation

Multimodal Large Language Models (MLLMs / VLMs) are undergoing a fundamental paradigm shift from **single-pass static perception** ($I \mapsto y$) to **deliberate multi-step visual reasoning** ($(I, q) \mapsto z_{1:T} \mapsto y$). However, progress in this space is fragmented across `cs.CV`, `cs.CL`, `cs.AI`, and `cs.RO` on arXiv, where single-keyword queries routinely suffer from either poor recall or cross-domain noise. More importantly, the same underlying bottlenecks are being addressed simultaneously by five distinct yet intersecting paradigms:

1. **Verbalization Bottleneck & Visual Fidelity Loss → Latent Visual Reasoning**: Challenges the necessity of compressing every intermediate reasoning step into discrete natural-language chains of thought (Textual CoT), instead conducting inference over continuous hidden states, learnable latent tokens, or visual intermediate representations.
2. **Static Perception Limits & Fine-Grained Blindness → Agentic Vision**: Reformulates visual understanding as an active, multi-turn perception–decision–action loop, empowering models to zoom, crop, invoke external vision tools, and interact with live GUI / OS environments to acquire incremental visual evidence.
3. **Long-Horizon Temporal Dependencies & Context Explosion → Video Reasoning**: Moves beyond short-clip video QA toward temporal event grounding, cross-frame causal inference, streaming online memory compression, and long-context video modeling.
4. **Reasoning Emergence & Cross-Modal Generalization → Multimodal Reasoning Foundations**: Establishes the shared training and evaluation substrate—encompassing RL with Verifiable Rewards (RLVR / GRPO), Process Reward Models (PRMs), test-time compute scaling, multi-discipline benchmarks, and omni-modal unified architectures.
5. **Compute Complexity & Token Budget Constraints (Cross-Cutting) → Efficient Visual Reasoning**: Mitigates visual token redundancy and test-time overthinking via visual token pruning/merging, dynamic resolution allocation, and adaptive thinking-budget control.

By pairing a **declarative research taxonomy** with a **reproducible three-stage scoring pipeline**, this repository maps cross-disciplinary literature onto a unified coordinate system for side-by-side comparison and longitudinal tracking.

---

## Research Taxonomy and Paradigm Landscape

```mermaid
flowchart TB
    F["🌐 Multimodal Reasoning Foundations<br/>RLVR · GRPO · Process Reward Models (PRM)<br/>Test-Time Scaling · Omni-Modal Architectures"]

    subgraph Core ["Core Visual Reasoning Paradigms"]
        direction LR
        L["🧠 Latent Visual Reasoning<br/>Continuous hidden states<br/>Supervised latent tokens<br/>Visual intermediate states"]
        A["🤖 Agentic Vision<br/>Active perception loops<br/>GUI / computer-use agents<br/>Visual tool invocation"]
        V["🎬 Video Reasoning<br/>Temporal causal inference<br/>Long-video memory<br/>Streaming online reasoning"]

        L <-->|"Implicit ↔ Explicit"| A
        A <-->|"Active ↔ Temporal"| V
    end

    E["⚡ Efficient Visual Reasoning (Cross-Cutting Axis)<br/>Visual Token Pruning / Merging · Dynamic Resolution<br/>Thinking Budget Control · Adaptive Early Stopping"]

    F -->|"Shared training paradigms · reward signals · benchmarks"| Core
    Core -->|"Shared visual token / test-time compute bottleneck"| E

    classDef foundation fill:#ECFEFF,stroke:#06B6D4,stroke-width:2px,color:#0F172A
    classDef latent fill:#F5F3FF,stroke:#8B5CF6,stroke-width:2px,color:#0F172A
    classDef agentic fill:#EFF6FF,stroke:#3B82F6,stroke-width:2px,color:#0F172A
    classDef video fill:#FFFBEB,stroke:#F59E0B,stroke-width:2px,color:#0F172A
    classDef efficient fill:#ECFDF5,stroke:#10B981,stroke-width:2px,color:#0F172A

    class F foundation
    class L latent
    class A agentic
    class V video
    class E efficient

    style Core fill:transparent,stroke:#94A3B8,stroke-width:1.4px,stroke-dasharray: 5 4
```

### Track Overview & Indexed Coverage

| Research Track | Core Scientific Question & Representative Mechanisms | Track Survey Document | Foundational | Indexed in Doc |
| :-- | :-- | :-- | --: | --: |
| 🧠 **Latent Visual Reasoning** | Bypasses discrete textual decoding by representing intermediate steps as continuous hidden states, latent tokens, or visual sketches | [latent-visual-reasoning.md](docs/latent-visual-reasoning.md) | 5 | <!--STATS:cat_latent-visual-reasoning-->74<!--/STATS:cat_latent-visual-reasoning--> |
| 🤖 **Agentic Vision** | Embeds visual perception inside multi-turn perception–action loops: GUI/computer-use agents, active zoom, and visual tool use | [agentic-vision.md](docs/agentic-vision.md) | 6 | <!--STATS:cat_agentic-vision-->200<!--/STATS:cat_agentic-vision--> |
| 🎬 **Video Reasoning** | Tackles long-horizon cross-frame causality, fine-grained temporal grounding, active keyframe retrieval, and streaming memory | [video-reasoning.md](docs/video-reasoning.md) | 6 | <!--STATS:cat_video-reasoning-->200<!--/STATS:cat_video-reasoning--> |
| 🌐 **Multimodal Reasoning** | Shared foundation for visual-language reasoning: RLVR/GRPO post-training, process supervision, test-time scaling, and omni-modal models | [multimodal-reasoning.md](docs/multimodal-reasoning.md) | 5 | <!--STATS:cat_multimodal-reasoning-->200<!--/STATS:cat_multimodal-reasoning--> |
| ⚡ **Efficient Visual Reasoning** | Alleviates high-resolution and long-chain inference overhead via visual token compression, dynamic resolution, and thinking budgets | [efficient-visual-reasoning.md](docs/efficient-visual-reasoning.md) | 3 | <!--STATS:cat_efficient-visual-reasoning-->145<!--/STATS:cat_efficient-visual-reasoning--> |

> Each track document renders up to the **200** most recent high-relevance papers in reverse chronological order; the complete historical archive is preserved in [`data/papers.json`](data/papers.json). *(Note: Track survey commentary in `docs/*.md` is currently authored in Chinese while all paper entries preserve original English titles and abstracts.)*

---

## Curated Foundational Literature

The table below highlights landmark works that defined paradigms or evaluation protocols across the five tracks. All **25** foundational papers are automatically verified against arXiv IDs and expected title keywords by [`scripts/seed_classics.py`](scripts/seed_classics.py) to prevent link rot or metadata drift:

| Track | Representative Milestone Paper | arXiv | Key Scientific Contribution |
| :-- | :-- | :-- | :-- |
| 🧠 Latent | **Coconut**: Training LLMs to Reason in a Continuous Latent Space | [2412.06769](https://arxiv.org/abs/2412.06769) | Pioneered continuous latent-space reasoning by feeding hidden states back as next-step thoughts |
| 🧠 Latent | **Thinking with Images** for Multimodal Reasoning *(Survey)* | [2506.23918](https://arxiv.org/abs/2506.23918) | Comprehensive survey systematizing the taxonomy, methods, and open frontiers of visual thinking |
| 🤖 Agentic | **OSWorld**: Benchmarking Multimodal Agents in Real Computer Environments | [2404.07972](https://arxiv.org/abs/2404.07972) | Established real-OS open-ended task evaluation for computer-use multimodal agents |
| 🤖 Agentic | **UI-TARS**: Pioneering Automated GUI Interaction with Native Agents | [2501.12326](https://arxiv.org/abs/2501.12326) | Unified end-to-end native GUI agent integrating perception, grounding, and action planning |
| 🎬 Video | **Video-MME**: Comprehensive Evaluation Benchmark of MLLMs in Video Analysis | [2405.21075](https://arxiv.org/abs/2405.21075) | Flagship multi-duration video benchmark establishing duration-stratified evaluation protocols |
| 🎬 Video | **LongVILA**: Scaling Long-Context Visual Language Models for Long Videos | [2408.10188](https://arxiv.org/abs/2408.10188) | Systematic co-design of sequence parallelism and training recipes for long-context video modeling |
| 🌐 Multimodal | **MMMU**: Massive Multi-discipline Multimodal Understanding and Reasoning | [2311.16502](https://arxiv.org/abs/2311.16502) | College-level multi-discipline multimodal benchmark serving as a standard VLM reasoning yardstick |
| 🌐 Multimodal | **BLINK**: Multimodal LLMs Can See but Not Perceive | [2404.12390](https://arxiv.org/abs/2404.12390) | Diagnostic analysis revealing core visual perception deficits despite strong linguistic priors |
| ⚡ Efficient | **FastV**: An Image is Worth 1/2 Tokens After Layer 2 | [2403.06764](https://arxiv.org/abs/2403.06764) | Exposed extreme attention sparsity over visual tokens in deep layers, enabling plug-and-play pruning |
| ⚡ Efficient | **Learning to Stop Overthinking at Test Time** | [2502.10954](https://arxiv.org/abs/2502.10954) | Introduced adaptive test-time early stopping to curb redundant reasoning chains |

<details>
<summary><b>Expand complete index of all 25 arXiv-verified foundational papers</b></summary>

- **🧠 Latent Visual Reasoning** (see [track survey](docs/latent-visual-reasoning.md))
  - [2412.06769](https://arxiv.org/abs/2412.06769) — *Training Large Language Models to Reason in a Continuous Latent Space (Coconut)*
  - [2509.24251](https://arxiv.org/abs/2509.24251) — *Latent Visual Reasoning*
  - [2406.09403](https://arxiv.org/abs/2406.09403) — *Visual Sketchpad: Sketching as a Visual Chain of Thought for Multimodal Language Models*
  - [2501.07542](https://arxiv.org/abs/2501.07542) — *Imagine while Reasoning in Space: Multimodal Visualization-of-Thought*
  - [2506.23918](https://arxiv.org/abs/2506.23918) — *Thinking with Images for Multimodal Reasoning: Foundations, Methods, and Future Frontiers*
- **🤖 Agentic Vision** (see [track survey](docs/agentic-vision.md))
  - [2404.07972](https://arxiv.org/abs/2404.07972) — *OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments*
  - [2408.00203](https://arxiv.org/abs/2408.00203) — *OmniParser for Pure Vision Based GUI Agent*
  - [2501.12326](https://arxiv.org/abs/2501.12326) — *UI-TARS: Pioneering Automated GUI Interaction with Native Agents*
  - [2312.08914](https://arxiv.org/abs/2312.08914) — *CogAgent: A Visual Language Model for GUI Agents*
  - [2411.17465](https://arxiv.org/abs/2411.17465) — *ShowUI: One Vision-Language-Action Model for GUI Visual Agent*
  - [2403.12966](https://arxiv.org/abs/2403.12966) — *Chain-of-Spot: Interactive Reasoning Improves Large Vision-Language Models*
- **🎬 Video Reasoning** (see [track survey](docs/video-reasoning.md))
  - [2405.21075](https://arxiv.org/abs/2405.21075) — *Video-MME: The First-Ever Comprehensive Evaluation Benchmark of Multi-modal LLMs in Video Analysis*
  - [2306.05424](https://arxiv.org/abs/2306.05424) — *Video-ChatGPT: Towards Detailed Video Understanding via Large Vision and Language Models*
  - [2311.17005](https://arxiv.org/abs/2311.17005) — *MVBench: A Comprehensive Multi-modal Video Understanding Benchmark*
  - [2408.10188](https://arxiv.org/abs/2408.10188) — *LongVILA: Scaling Long-Context Visual Language Models for Long Videos*
  - [2501.13826](https://arxiv.org/abs/2501.13826) — *Video-MMMU: Evaluating Knowledge Acquisition from Multi-Discipline Professional Videos*
  - [2403.11481](https://arxiv.org/abs/2403.11481) — *VideoAgent: A Memory-augmented Multimodal Agent for Video Understanding*
- **🌐 Multimodal Reasoning** (see [track survey](docs/multimodal-reasoning.md))
  - [2311.16502](https://arxiv.org/abs/2311.16502) — *MMMU: A Massive Multi-discipline Multimodal Understanding and Reasoning Benchmark for Expert AGI*
  - [2310.02255](https://arxiv.org/abs/2310.02255) — *MathVista: Evaluating Mathematical Reasoning of Foundation Models in Visual Contexts*
  - [2404.12390](https://arxiv.org/abs/2404.12390) — *BLINK: Multimodal Large Language Models Can See but Not Perceive*
  - [2406.18521](https://arxiv.org/abs/2406.18521) — *CharXiv: Charting Gaps in Realistic Chart Understanding in Multimodal LLMs*
  - [2403.09611](https://arxiv.org/abs/2403.09611) — *MM1: Methods, Analysis & Insights from Multimodal LLM Pre-training*
- **⚡ Efficient Visual Reasoning** (see [track survey](docs/efficient-visual-reasoning.md))
  - [2403.06764](https://arxiv.org/abs/2403.06764) — *An Image is Worth 1/2 Tokens After Layer 2: Plug-and-Play Inference Acceleration for Large Vision-Language Models*
  - [2403.15388](https://arxiv.org/abs/2403.15388) — *LLaVA-PruMerge: Adaptive Token Reduction for Efficient Large Multimodal Models*
  - [2502.10954](https://arxiv.org/abs/2502.10954) — *Learning to Stop Overthinking at Test Time*

</details>

---

## Bibliometric Overview and Trends

All visualizations below are rendered programmatically as theme-adaptive vector SVGs directly from [`data/papers.json`](data/papers.json) and [`data/repos.json`](data/repos.json) via [`scripts/render_charts.py`](scripts/render_charts.py), guaranteeing strict numerical consistency with the indexed tables.

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/trend-dark.svg">
  <img src="assets/trend-light.svg" alt="Figure 1: Weekly arXiv publication trend across visual reasoning tracks over the past 12 weeks">
</picture>

<p><sub><i>Figure 1. Weekly arXiv preprint volume across visual reasoning research tracks over the last 12 weeks (stacked by track).</i></sub></p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/distribution-dark.svg">
  <img src="assets/distribution-light.svg" alt="Figure 2: Cumulative corpus volume and share across the five research tracks">
</picture>

<p><sub><i>Figure 2. Cumulative publication volume and relative distribution across the five tracked paradigms.</i></sub></p>

</div>

### Key Bibliometric Observations

- **Scale Concentration in the Foundational Layer**: *Multimodal Reasoning* accounts for roughly one-third of the corpus, driven by broad cross-track reuse of RLVR/GRPO post-training recipes, diagnostic multi-discipline benchmarks, and unified omni-modal architectures.
- **Divergent Growth Drivers in Agentic vs. Video Tracks**: *Agentic Vision* and *Video Reasoning* exhibit comparable aggregate volume but distinct dynamics—the former expands alongside real-OS GUI benchmarks and computer-use harnesses, whereas the latter concentrates on overcoming long-context memory decay and spatiotemporal token budgets.
- **High Conceptual Density & Cross-Pollination in Latent Reasoning**: Although *Latent Visual Reasoning* represents the smallest share by raw paper count, it directly challenges the explicit-language CoT assumption and is rapidly cross-pollinating with embodied manipulation (VLA), long-video compression, and active observation policies.

---

## Navigation and Reader's Guide

| Research Goal | Recommended Entry Point | Description |
| :-- | :-- | :-- |
| **Weekly Frontier Digest** | [📬 Automated Digest (`docs/digest.md`)](docs/digest.md) | Weekly rollup of newly published preprints grouped by track plus top velocity repositories |
| **Deep-Dive Into a Paradigm** | Track Survey Documents (`docs/*.md`) | Structured problem framing, method taxonomy, key tensions, reading order, and verified classics |
| **Open-Source Momentum** | [🚀 Project Radar (`docs/projects.md`)](docs/projects.md) | Ranked by 7-day / 30-day GitHub star velocity from daily snapshots, tagged by language and track |
| **Latest Preprint Feed** | Paper Tables inside each `docs/*.md` | Reverse-chronological arXiv entries with direct links, subject tags, and code/HF indicators |
| **Adapt to Another Domain** | [`config/taxonomy.yml`](config/taxonomy.yml) | Fully declarative configuration—edit queries, weights, and classics without touching Python code |

<details>
<summary><b>View Repository Architecture</b></summary>

```text
awesome-visual-reasoning/
├── README.md                         # English documentation (default entry point)
├── README_zh.md                      # Synchronized Chinese documentation
├── config/
│   └── taxonomy.yml                  # Taxonomy, arXiv/GitHub queries, weights, blocklist & classics
├── data/
│   ├── papers.json                   # Persistent full corpus metadata & deduplication store
│   ├── repos.json                    # Daily GitHub star snapshot history & velocity metrics
│   └── stats.json                    # Aggregated counts for READMEs, digest & CI summaries
├── docs/
│   ├── latent-visual-reasoning.md    # Track 1: Latent Visual Reasoning
│   ├── agentic-vision.md             # Track 2: Agentic Vision
│   ├── video-reasoning.md            # Track 3: Video Reasoning
│   ├── multimodal-reasoning.md       # Track 4: Multimodal Reasoning Foundations
│   ├── efficient-visual-reasoning.md # Track 5: Efficient Visual Reasoning
│   ├── projects.md                   # Open-source star velocity leaderboard
│   └── digest.md                     # Automatically generated weekly digest
├── assets/                           # Auto-rendered light/dark vector SVGs & track sparklines
├── scripts/                          # Lightweight automation pipeline (requests + PyYAML only)
└── .github/workflows/track.yml       # Daily 01:30 UTC ingestion, rendering & validation workflow
```

</details>

---

## Automated Curation and Scoring Pipeline

```mermaid
flowchart TB
    subgraph Entry ["1. Orchestration and Declarative Config"]
        direction LR
        CFG(["⚙️ config/taxonomy.yml<br/>Queries · Weights · Blocklist"])
        TRG(["⏰ GitHub Actions<br/>Daily 01:30 UTC / Manual"])
        CFG -.->|"configures"| TRG
    end

    subgraph LitPipe ["2a. Literature Ingestion and Curation"]
        direction TB
        FA["fetch_arxiv.py · seed_classics.py<br/>arXiv API · HF Daily · Classics Check"]
        GATE["Three-Stage Quality Gate<br/>Exclusion → Anchor → Tiered Score"]
        DBP[("data/papers.json<br/>+ docs/*.md tables")]
        FA --> GATE --> DBP
    end

    subgraph RepoPipe ["2b. Open-Source Ecosystem Tracking"]
        direction TB
        TG["track_github.py<br/>Seed Repos · Keyword Search"]
        VEL["Precision and Velocity Engine<br/>Blocklist · 7d / 30d Star Δ"]
        DBR[("data/repos.json<br/>+ docs/projects.md")]
        TG --> VEL --> DBR
    end

    subgraph Synth ["3. Synthesis, Rendering and Integrity Gate"]
        direction LR
        UM["update_metadata.py<br/>EN / ZH READMEs<br/>Digest · stats.json"]
        RC["render_charts.py<br/>Light / Dark<br/>Vector SVGs"]
        CHK(["check_md.py<br/>Tables · Links · SVGs<br/>→ Idempotent Commit"])
        UM --> RC --> CHK
    end

    Entry --> LitPipe
    Entry --> RepoPipe
    LitPipe --> Synth
    RepoPipe --> Synth

    classDef config fill:#F5F3FF,stroke:#8B5CF6,stroke-width:1.5px,color:#0F172A
    classDef trigger fill:#F8FAFC,stroke:#64748B,stroke-width:1.5px,color:#0F172A
    classDef paper fill:#EFF6FF,stroke:#3B82F6,stroke-width:1.5px,color:#0F172A
    classDef repo fill:#FFFBEB,stroke:#F59E0B,stroke-width:1.5px,color:#0F172A
    classDef store fill:#ECFEFF,stroke:#06B6D4,stroke-width:1.5px,color:#0F172A
    classDef synth fill:#F1F5F9,stroke:#475569,stroke-width:1.5px,color:#0F172A
    classDef verify fill:#ECFDF5,stroke:#10B981,stroke-width:2px,color:#0F172A

    class CFG config
    class TRG trigger
    class FA,GATE paper
    class TG,VEL repo
    class DBP,DBR store
    class UM,RC synth
    class CHK verify

    style Entry fill:transparent,stroke:#94A3B8,stroke-width:1.4px,stroke-dasharray: 5 4
    style LitPipe fill:transparent,stroke:#94A3B8,stroke-width:1.4px,stroke-dasharray: 5 4
    style RepoPipe fill:transparent,stroke:#94A3B8,stroke-width:1.4px,stroke-dasharray: 5 4
    style Synth fill:transparent,stroke:#94A3B8,stroke-width:1.4px,stroke-dasharray: 5 4
```

### Classification & Weighted Scoring Specification

To balance high recall with strict cross-domain noise control, [`scripts/fetch_arxiv.py`](scripts/fetch_arxiv.py) applies a **three-stage quality gate** to every candidate paper $p$:

1. **Negative Domain Exclusion**: Rejects papers whose title or abstract matches out-of-scope domain terms in `negative` (e.g., medical image segmentation, remote sensing classification, speech recognition, recommender systems).
2. **Visual Modality Anchoring**: Requires at least one visual or multimodal anchor term in `modality_anchors` (e.g., `image`, `visual`, `video`, `mllm`, `vlm`, `gui`) to prevent text-only latent reasoning or audio pruning papers from leaking into the corpus.
3. **Tiered Weighted Scoring & Strong-Term Gating**: For each candidate track $c$, relevance is computed over term tiers $\ell \in \{\text{strong},\, \text{medium},\, \text{weak}\}$ with title precedence (each term contributes at most once):

$$S(p, c) = \sum_{\ell \in \{\text{strong},\, \text{medium},\, \text{weak}\}} \sum_{k \in K_{c,\ell}} \Bigl( w_{\ell}^{\text{title}} \cdot \mathbb{I}[k \in T(p)] + w_{\ell}^{\text{abs}} \cdot \mathbb{I}[k \notin T(p) \wedge k \in A(p)] \Bigr)$$

where $T(p)$ and $A(p)$ denote normalized title and abstract text, and $(w^{\text{title}}, w^{\text{abs}})$ is configured as $(6.0, 3.0)$ for `strong`, $(3.0, 1.5)$ for `medium`, and $(1.0, 0.5)$ for `weak`. Each paper is assigned to its highest-scoring track $c^* = \arg\max_c S(p, c)$, subject to $S(p, c^*) \ge 3.0$ and at least one `strong` term match.

### Core Architectural Design Principles

| Design Dimension | Mechanism | Problem Addressed |
| :-- | :-- | :-- |
| **Human–Bot Decoupling** | Declarative HTML marker blocks (`<!-- table:start ... -->` / `<!--STATS:...-->`) | Scripts mutate only bounded regions while preserving all human-authored survey prose |
| **Persistent Deduplication** | Externalized JSON state in `data/papers.json` and `data/repos.json` | Prevents duplicate re-insertion even after Markdown tables reach their display cap |
| **Reference Integrity** | Automated arXiv-ID + `expect` keyword checks in `seed_classics.py` | Blocks dead links or mismatched IDs in foundational reading tables |
| **Cold-Start Velocity Fallback** | Daily average projection ($\text{stars} / \text{age\_days} \times 7$, tagged `≈`) when $<7$ snapshots exist | Prevents momentum rankings from degenerating into legacy total-star leaderboards; auto-switches to empirical $\Delta_{7\text{d}}$ after 7 days |
| **Human-in-the-Loop Precision** | High-recall automated discovery paired with curated `github_blocklist` | Filters generalized desktop tooling noise (e.g., off-topic `computer-use` tools) without over-constraining search queries |
| **End-to-End CI Verification** | `check_md.py` checks table alignment, relative links, dual-theme SVGs, and paired markers | Graceful degradation on upstream API errors; zero no-op commits |

---

## Local Deployment and Customization

The entire pipeline depends solely on `requests` and `PyYAML`—no heavy plotting libraries or deep learning frameworks are required:

```bash
git clone https://github.com/isLinXu/awesome-visual-reasoning.git
cd awesome-visual-reasoning
pip install -r requirements.txt

# 1. Verify arXiv IDs and populate foundational literature tables
python scripts/seed_classics.py

# 2. Fetch papers (backfill 180 days on initial setup; omit --days for daily incremental runs)
python scripts/fetch_arxiv.py --days 180

# 3. Track GitHub repositories and star velocity (GITHUB_TOKEN recommended for higher rate limits)
GITHUB_TOKEN=ghp_xxx python scripts/track_github.py

# 4. Aggregate statistics, sync English/Chinese README metrics, and regenerate weekly digest
python scripts/update_metadata.py

# 5. Re-render light & dark vector SVG charts from JSON stores
python scripts/render_charts.py

# 6. Run Markdown integrity checks (tables, relative links, SVG pairs, markers)
python scripts/check_md.py
```

<details>
<summary><b>Expand CLI options and custom track configuration guide</b></summary>

#### Common CLI Flags

```bash
python scripts/fetch_arxiv.py --dry-run                             # Preview matched papers without modifying files
python scripts/fetch_arxiv.py --category video-reasoning --days 30  # Backfill a single research track
python scripts/fetch_arxiv.py --sources arxiv                       # Query arXiv only (skip HuggingFace Daily)
python scripts/track_github.py --top 40 --skip-search               # Refresh seed & existing tracked repos only
python scripts/render_charts.py --weeks 16                          # Extend publication trend window to 16 weeks
```

#### Extending the Taxonomy via `config/taxonomy.yml`

All ingestion, classification, and validation behavior is driven by [`config/taxonomy.yml`](config/taxonomy.yml). Adding a new track requires no code changes:

```yaml
categories:
  - id: my-new-track
    name: "My New Track"
    zh: "自定义研究分支"
    emoji: "🧪"
    doc: "docs/my-new-track.md"      # Create a track doc with classics & papers marker tables
    arxiv_queries: ['all:"your query"']
    github_queries: ["your repo query"]
    keywords:
      strong: ["exact term"]          # +6.0 in title / +3.0 in abstract
      medium: ["related term"]        # +3.0 in title / +1.5 in abstract
      weak:   ["loose term"]          # +1.0 in title / +0.5 in abstract
    classics:                         # Verified automatically by arXiv ID & expect keyword
      - {id: "2412.06769", expect: "coconut", note: "Concise statement of foundational contribution"}
```

</details>

---

## Citation

If this taxonomy, literature curation, or automated tracking pipeline supports your research, survey writing, or literature review, please consider citing:

```bibtex
@misc{linxu2026awesomevisualreasoning,
  author       = {LinXu},
  title        = {Awesome Visual Reasoning: A Continuously Updated Taxonomy, Literature Survey, and Open-Source Tracker},
  year         = {2026},
  howpublished = {\url{https://github.com/isLinXu/awesome-visual-reasoning}},
  note         = {Accessed: 2026}
}
```

---

## Contributing

Contributions from the research and open-source communities are warmly welcome via Issues or Pull Requests, especially in three areas:

- **Foundational Papers**: Nominate paradigm-defining papers or benchmarks (please include the arXiv ID and a brief rationale);
- **Seed Repositories**: Add flagship models, evaluation harnesses, or training codebases to `github_seed`;
- **Taxonomy Refinement**: Improve queries, keyword weights, negative filters, or `github_blocklist` in [`config/taxonomy.yml`](config/taxonomy.yml).

Please see [**`CONTRIBUTING.md`**](CONTRIBUTING.md) for detailed submission guidelines and verification steps.

---

## Methodology Limitations & Disclaimer

- **Data Provenance**: Paper titles, authors, dates, and abstracts are retrieved from the [arXiv API](https://info.arxiv.org/help/api/index.html) and [HuggingFace Daily Papers](https://huggingface.co/papers); repository metadata and star counts are fetched via the [GitHub REST API](https://docs.github.com/en/rest). Original links are preserved for every entry.
- **Automated Classification Scope**: Track assignment relies on deterministic, rule-based weighted keyword scoring designed for **high recall and full reproducibility** across interdisciplinary venues. Relevance scores reflect textual alignment with track definitions only and **do not represent peer-review quality, scientific impact, or leaderboard ranking**.

---

## License

The repository code, configuration, and documentation structure are released under the [MIT License](LICENSE). All indexed papers and open-source repositories remain the intellectual property of their respective authors and organizations.
