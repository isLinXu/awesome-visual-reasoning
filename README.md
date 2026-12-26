<div align="center">

# Awesome Visual Reasoning

**A Continuously Updated Academic Taxonomy, Literature Corpus & Open-Source Radar for Visual Reasoning**

<p>
  <b>English</b> &nbsp;|&nbsp; <a href="README_zh.md">简体中文</a> &nbsp;|&nbsp; <a href="https://arxiv.org/abs/2612.20089"><b>📄 Paper (arXiv:2612.20089)</b></a> &nbsp;|&nbsp; <a href="https://huggingface.co/datasets/gatilin/awesome-visual-reasoning"><b>🤗 Live Dataset (Hugging Face)</b></a>
</p>

[![arXiv](https://img.shields.io/badge/arXiv-2612.20089-B31B1B?style=flat-square&logo=arxiv&logoColor=white)](https://arxiv.org/abs/2612.20089)
[![PDF EN](https://img.shields.io/badge/PDF-English%20(49p)-1B365D?style=flat-square)](assets/paper/visual-reasoning-roadmap-en.pdf)
[![PDF ZH](https://img.shields.io/badge/PDF-%E4%B8%AD%E6%96%87%E7%89%88%20(49p)-2A7B76?style=flat-square)](assets/paper/visual-reasoning-roadmap-zh.pdf)
[![Awesome](https://awesome.re/badge-flat2.svg)](https://awesome.re)
[![Daily Tracking](https://github.com/isLinXu/awesome-visual-reasoning/actions/workflows/track.yml/badge.svg)](https://github.com/isLinXu/awesome-visual-reasoning/actions/workflows/track.yml)
[![Last Commit](https://img.shields.io/github/last-commit/isLinXu/awesome-visual-reasoning?style=flat-square&color=2563EB&label=last%20sync)](https://github.com/isLinXu/awesome-visual-reasoning/commits)
[![Update Cycle](https://img.shields.io/badge/cadence-daily%20automated-EA580C?style=flat-square)](.github/workflows/track.yml)
[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?style=flat-square)](scripts)
[![License: MIT](https://img.shields.io/badge/license-MIT-16A34A?style=flat-square)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/contributions-welcome-0D9488?style=flat-square)](CONTRIBUTING.md)

<br/>

[News](#news-and-milestones) ·
[Paper & Roadmap](#flagship-paper-and-research-roadmap) ·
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
| **<!--STATS:papers-->1,419<!--/STATS:papers-->** | **<!--STATS:papers_new-->+52<!--/STATS:papers_new-->** | **<!--STATS:repos-->193<!--/STATS:repos-->** | **<!--STATS:stars-->419,225<!--/STATS:stars-->** | `<!--STATS:updated-->2026-12-26<!--/STATS:updated-->` |

> [!NOTE]
> This observatory tracks the central research question of **how multimodal foundation models perform deliberate reasoning and calibrated decision-making over visual evidence**. Organized around four primary System-2 paradigms—**Latent Visual Reasoning**, **Agentic Vision**, **Video Reasoning**, and **Multimodal Reasoning Foundations**—together with a cross-cutting **Visual Reasoning Efficiency** axis and a dedicated **Vision-Jev (System-1 Visual Decision Models)** track, the repository runs a daily GitHub Actions pipeline across arXiv, HuggingFace Daily Papers, and GitHub, and serves as the live companion corpus and reproducibility suite for our flagship research roadmap paper ([**arXiv:2612.20089**](https://arxiv.org/abs/2612.20089)).

---

## News and Milestones

- **`[2026-12-23]`** 🪞 **New Cross-Cutting Topic — `Visual OPD & OPSD` (On-Policy Self-Distillation) ([PR #6](https://github.com/isLinXu/awesome-visual-reasoning/pull/6))**: Introduced a lossless multi-label `topics` layer ([`config/taxonomy.yml`](config/taxonomy.yml), [`scripts/update_topics.py`](scripts/update_topics.py), daily CI sync & dual-theme sparklines) tracking **<!--STATS:topic_visual-opd-->135<!--/STATS:topic_visual-opd-->** visual OPD/OPSD/MOPD papers across six sub-axes without altering mutually audited primary track statistics, including 7 newly backfilled preprints (`Vision-OPD`, `VA-OPD`, `S2VOPD`, `Clue-OPSD`, `OnPoKD`, `PVD`, `EAD`; [`docs/visual-opd.md`](docs/visual-opd.md)).
- **`[2026-12-23]`** 📚 **Curated Literature Additions & Daily Sync ([PR #4](https://github.com/isLinXu/awesome-visual-reasoning/pull/4), [PR #5](https://github.com/isLinXu/awesome-visual-reasoning/pull/5))**: Added **Vision-OPD** ([`arXiv:2605.18740`](https://arxiv.org/abs/2605.18740), NeurIPS 2026) and its official repo [`VisionOPD/Vision-OPD`](https://github.com/VisionOPD/Vision-OPD) (`github_seed`), together with **Ψ-0.6** ([`arXiv:2610.32177`](https://arxiv.org/abs/2610.32177)) to *Multimodal Reasoning*, bringing the corpus snapshot to **1,323** papers, **192** tracked repositories, and **417,826** cumulative stars.
- **`[2026-12-16]`** 🎯 **New Track Launched — `Vision-Jev` (System-1 Visual Decision Models)**: Added automated daily ingestion, word-boundary visual modality gating, **12** verified foundational papers, **83** curated & backfilled preprints, and **52** open-source repositories spanning shared-prefix visual fast decisions, GUI/pointing readouts, streaming video controllers, and embodied VLA policies ([`docs/vision-jev.md`](docs/vision-jev.md)).
- **`[2026-12-16]`** 📄 **Flagship Roadmap Paper Live on arXiv ([`arXiv:2612.20089`](https://arxiv.org/abs/2612.20089))**: Released our 49-page paper *"Visual Reasoning in Foundation Models: A Unified Decision-Theoretic Framework, Empirical Analysis, and Research Roadmap"*, along with compiled [English](assets/paper/visual-reasoning-roadmap-en.pdf) & [Chinese](assets/paper/visual-reasoning-roadmap-zh.pdf) PDFs and high-resolution schematic diagrams.
- **`[2026-11-28]`** 🏛️ **1,000+ Paper Milestone & Foundational Audit Snapshot**: Expanded automated `seed_classics.py` arXiv-ID verification across core tracks and archived the 1,039-paper / 127-repository empirical audit snapshot (`commit 6f16e81`) analyzed in our paper.
- **`[2026-11-27]`** 🌐 **Bilingual Academic Edition (`EN` / `中文`)**: Launched synchronized English and Chinese documentation paired with dual-theme (`light` / `dark`) vector bibliometric SVGs.
- **`[2026-10-26]`** 🚀 **Observatory Initialized**: Launched the declarative taxonomy ([`config/taxonomy.yml`](config/taxonomy.yml)), daily `01:30 UTC` GitHub Actions tracking across arXiv / HuggingFace / GitHub, 7-day star velocity leaderboard ([`docs/projects.md`](docs/projects.md)), and automated weekly digest ([`docs/digest.md`](docs/digest.md)).

---

## Flagship Paper and Research Roadmap

> **Visual Reasoning in Foundation Models: A Unified Decision-Theoretic Framework, Empirical Analysis, and Research Roadmap**
> *Xu Lin, Zhifeng Shen, Weifu Fu, Jinlong Peng, Zixu Wang, Zehai Niu, Yanfei Zhang, Ming Ma, Ruilin Yao, Haoran Xu, Zixiang Wang, Chonghan Liu, Yunhang Shen, Xiawu Zheng, Yong Liu*
> 📄 [**arXiv Abstract (`2612.20089`)**](https://arxiv.org/abs/2612.20089) &nbsp;·&nbsp; 📥 [**arXiv PDF**](https://arxiv.org/pdf/2612.20089) &nbsp;·&nbsp; 📘 [**English PDF (GitHub)**](assets/paper/visual-reasoning-roadmap-en.pdf) &nbsp;·&nbsp; 🇨🇳 [**中文版 PDF (GitHub)**](assets/paper/visual-reasoning-roadmap-zh.pdf) &nbsp;·&nbsp; 📌 [**BibTeX**](#citation)

<div align="center">
  <a href="https://arxiv.org/abs/2612.20089">
    <img src="assets/paper/fig1_timeline.png" alt="Visual Reasoning in Foundation Models: Evolution & Condition-Gated Research Roadmap (2023–2028+)" width="100%">
  </a>
  <p><sub><i><b>Paper Figure 1 (<a href="https://arxiv.org/abs/2612.20089">arXiv:2612.20089</a>).</b> Evolution timeline and condition-gated research roadmap of Visual Reasoning in Foundation Models (2023–2028+), connecting 48 foundational milestones, 991 indexed 2026 preprints, 127 open-source repositories, and six falsifiable open problems (<code>OP1–OP6</code>) across five composable fronts.</i></sub></p>
</div>

- **Unified Decision-Theoretic Framework (Section 2)**: Formulates visual reasoning as *compute-constrained active perceptual inference* governed by a single Rate–Distortion–Computation objective $\mathcal{J}(\theta; \boldsymbol{\lambda})$, treating perceptual credit assignment, state geometry, external interaction, temporal memory, and serving compute budgets as composable design dimensions.
- **Formal Failure-Mode Characterizations (Sections 4, 5, 7, 8)**: Analyzes gradient attribution imbalance in outcome-only multimodal RLVR (*Proposition 4.1*), feedback-bandwidth vs. collapse trade-offs in continuous latent states (*Proposition 5.1*), query-agnostic bounded-memory error floors in long video (*Proposition 7.1*), and one-step cognitive overthinking with active-vision escape (*Lemma 8.1 & Corollary 8.1*).
- **Reproducible Corpus & Ecosystem Audit (Section 3 & Appendix A)**: Audits 1,039 curated and indexed papers alongside 127 open-source repositories (`commit 6f16e81`), quantifying arXiv-normalized growth, disciplinary stratification ($\chi^2 = 254.15$, Cramér's $V = 0.253$), star concentration ($\mathrm{HHI}_{\mathrm{stars}} = 0.551$ vs. $\mathrm{HHI}_{\mathrm{papers}} = 0.239$; $\mathrm{Gini} = 0.798$), and 100-paper audited classification precision.
- **20-Benchmark Multi-Axis Protocol & 2026–2028+ Roadmap (Sections 9–10)**: Separates paired counterfactual visual-change sensitivity ($\Delta_{\mathrm{vis}}$) from aggregate accuracy under matched compute ledgers, closing with a three-horizon condition-gated roadmap anchored by six testable open problems (`OP1–OP6`).

---

## Motivation and Problem Formulation

Multimodal Large Language Models (MLLMs / VLMs) are undergoing a fundamental paradigm shift from **single-pass static perception** ($I \mapsto y$) to **deliberate multi-step visual reasoning** ($(I, q) \mapsto z_{1:T} \mapsto y$). However, progress in this space is fragmented across `cs.CV`, `cs.CL`, `cs.AI`, and `cs.RO` on arXiv, where single-keyword queries routinely suffer from either poor recall or cross-domain noise. More importantly, the same underlying bottlenecks are being addressed simultaneously by five distinct yet intersecting paradigms:

1. **Verbalization Bottleneck & Visual Fidelity Loss → Latent Visual Reasoning**: Challenges the necessity of compressing every intermediate reasoning step into discrete natural-language chains of thought (Textual CoT), instead conducting inference over continuous hidden states, learnable latent tokens, or visual intermediate representations.
2. **Static Perception Limits & Fine-Grained Blindness → Agentic Vision**: Reformulates visual understanding as an active, multi-turn perception–decision–action loop, empowering models to zoom, crop, invoke external vision tools, and interact with live GUI / OS environments to acquire incremental visual evidence.
3. **Long-Horizon Temporal Dependencies & Context Explosion → Video Reasoning**: Moves beyond short-clip video QA toward temporal event grounding, cross-frame causal inference, streaming online memory compression, and long-context video modeling.
4. **Reasoning Emergence & Cross-Modal Generalization → Multimodal Reasoning Foundations**: Establishes the shared training and evaluation substrate—encompassing RL with Verifiable Rewards (RLVR / GRPO), Process Reward Models (PRMs), test-time compute scaling, multi-discipline benchmarks, and omni-modal unified architectures.
5. **Compute Complexity & Token Budget Constraints (Cross-Cutting) → Efficient Visual Reasoning**: Mitigates visual token redundancy and test-time overthinking via visual token pruning/merging, dynamic resolution allocation, and adaptive thinking-budget control.
6. **Autoregressive Decode Overhead in Structured Decisions → Vision-Jev (System-1 Visual Decision Models)**: Bypasses free-form token-by-token decoding ($T_{\mathrm{decode}} = 0$) by reading calibrated candidate probabilities, booleans, scores, or spatial/temporal pointers directly from a shared visual prefix KV-cache, while routing high-uncertainty queries to System-2 deliberation.

By pairing a **declarative research taxonomy** with a **reproducible three-stage scoring pipeline**, this repository maps cross-disciplinary literature onto a unified coordinate system for side-by-side comparison and longitudinal tracking.

---

## Research Taxonomy and Paradigm Landscape

```mermaid
flowchart TB
    F["🌐 Multimodal Reasoning Foundations<br/>RLVR · GRPO · Process Reward Models (PRM)<br/>Test-Time Scaling · Omni-Modal Architectures"]

    subgraph Core ["Core System-2 Visual Reasoning Paradigms"]
        direction LR
        L["🧠 Latent Visual Reasoning<br/>Continuous hidden states<br/>Supervised latent tokens<br/>Visual intermediate states"]
        A["🤖 Agentic Vision<br/>Active perception loops<br/>GUI / computer-use agents<br/>Visual tool invocation"]
        V["🎬 Video Reasoning<br/>Temporal causal inference<br/>Long-video memory<br/>Streaming online reasoning"]

        L <-->|"Implicit ↔ Explicit"| A
        A <-->|"Active ↔ Temporal"| V
    end

    subgraph Budget ["Compute-Optimal & System-1 Fast Decision Axes"]
        direction LR
        E["⚡ Efficient Visual Reasoning<br/>Visual Token Pruning / Merging · Dynamic Resolution<br/>Thinking Budget Control · Adaptive Early Stopping"]
        J["🎯 Vision-Jev (System-1 Decision Models)<br/>Shared Visual Prefix · Prefill-Only Typed Heads<br/>Calibrated Probabilities · Spatial/Temporal Pointers"]
        E <-->|"Budget-gated System-2 ↔ System-1 routing"| J
    end

    F -->|"Shared training paradigms · reward signals · benchmarks"| Core
    Core -->|"Shared visual token & fast–slow compute allocation"| Budget

    classDef foundation fill:#ECFEFF,stroke:#06B6D4,stroke-width:2px,color:#0F172A
    classDef latent fill:#F5F3FF,stroke:#8B5CF6,stroke-width:2px,color:#0F172A
    classDef agentic fill:#EFF6FF,stroke:#3B82F6,stroke-width:2px,color:#0F172A
    classDef video fill:#FFFBEB,stroke:#F59E0B,stroke-width:2px,color:#0F172A
    classDef efficient fill:#ECFDF5,stroke:#10B981,stroke-width:2px,color:#0F172A
    classDef jev fill:#FFF1F2,stroke:#F43F5E,stroke-width:2px,color:#0F172A

    class F foundation
    class L latent
    class A agentic
    class V video
    class E efficient
    class J jev

    style Core fill:transparent,stroke:#94A3B8,stroke-width:1.4px,stroke-dasharray: 5 4
    style Budget fill:transparent,stroke:#94A3B8,stroke-width:1.4px,stroke-dasharray: 5 4
```

<div align="center">
  <img src="assets/paper/fig2_architecture.png" alt="Unified Decision-Theoretic Framework for Visual Reasoning (Paper Figure 2)" width="96%">
  <p><sub><i><b>Paper Figure 2 (<a href="https://arxiv.org/abs/2612.20089">arXiv:2612.20089</a>, Sec. 2).</b> Active perceptual inference loop and Rate–Distortion–Computation objective $\mathcal{J}(\theta; \boldsymbol{\lambda})$ unifying the five composable visual reasoning design dimensions.</i></sub></p>

  <img src="assets/paper/fig3_computational_graph.png" alt="Aligned Computational Graph Anatomy across Five Visual Reasoning Paradigms (Paper Figure 3)" width="96%">
  <p><sub><i><b>Paper Figure 3 (<a href="https://arxiv.org/abs/2612.20089">arXiv:2612.20089</a>, Sec. 2).</b> Side-by-side computational graph anatomy across Grounded RLVR, Latent Visual Reasoning, Agentic Vision, Dual-System Video, and Efficient Visual Reasoning.</i></sub></p>
</div>

<details>
<summary><b>🖼️ Expand Additional Paper Diagrams: Front-End Encoding, Data Flywheel, RLVR/Pruning Operators & 2026–2028+ Roadmap (Figures 6–9)</b></summary>

<br/>

<div align="center">
  <img src="assets/paper/fig6_pre_encoder.png" alt="Front-end visual encoding bottlenecks (Paper Figure 6)" width="94%">
  <p><sub><i><b>Paper Figure 6 (Sec. 4).</b> Pre-encoder perceptual bottlenecks: global caption-aligned pooling vs. dense spatial encoders, and cross-tile AnyRes boundary fragmentation vs. native dynamic-resolution 2D-RoPE ViTs.</i></sub></p>

  <img src="assets/paper/fig7_data_flywheel.png" alt="Programmatic counterfactual synthesis and verifiable data flywheel (Paper Figure 7)" width="94%">
  <p><sub><i><b>Paper Figure 7 (Sec. 4).</b> Closed-loop programmatic synthesis flywheel generating paired counterfactual negatives ($\tilde{X}$) across programmatic rendering, executable OS/DOM sandboxes, and perception-to-reasoning reverse synthesis.</i></sub></p>

  <img src="assets/paper/fig8_operators.png" alt="Multimodal RLVR advantage operators and visual token pruning operators (Paper Figure 8)" width="94%">
  <p><sub><i><b>Paper Figure 8 (Secs. 4 & 8).</b> Operator evolution across (A) multimodal RLVR credit assignment (outcome-only GRPO → counterfactual grounding → token & relational PRM credit) and (B) visual token pruning (attention saliency → relevance–diversity → causal output fidelity).</i></sub></p>

  <img src="assets/paper/fig9_roadmap.png" alt="Three-horizon condition-gated research roadmap 2026–2028+ (Paper Figure 9)" width="94%">
  <p><sub><i><b>Paper Figure 9 (Sec. 10).</b> Three-horizon condition-gated research roadmap (2026–2028+) anchored to six falsifiable open problems (<code>OP1–OP6</code>).</i></sub></p>
</div>

</details>

### Track Overview & Indexed Coverage

| Research Track | Core Scientific Question & Representative Mechanisms | Track Survey Document | Foundational | Indexed in Doc |
| :-- | :-- | :-- | --: | --: |
| 🧠 **Latent Visual Reasoning** | Bypasses discrete textual decoding by representing intermediate steps as continuous hidden states, latent tokens, or visual sketches | [latent-visual-reasoning.md](docs/latent-visual-reasoning.md) | 8 | <!--STATS:cat_latent-visual-reasoning-->79<!--/STATS:cat_latent-visual-reasoning--> |
| 🤖 **Agentic Vision** | Embeds visual perception inside multi-turn perception–action loops: GUI/computer-use agents, active zoom, and visual tool use | [agentic-vision.md](docs/agentic-vision.md) | 11 | <!--STATS:cat_agentic-vision-->200<!--/STATS:cat_agentic-vision--> |
| 🎬 **Video Reasoning** | Tackles long-horizon cross-frame causality, fine-grained temporal grounding, active keyframe retrieval, and streaming memory | [video-reasoning.md](docs/video-reasoning.md) | 9 | <!--STATS:cat_video-reasoning-->200<!--/STATS:cat_video-reasoning--> |
| 🌐 **Multimodal Reasoning** | Shared foundation for visual-language reasoning: RLVR/GRPO post-training, process supervision, test-time scaling, and omni-modal models | [multimodal-reasoning.md](docs/multimodal-reasoning.md) | 12 | <!--STATS:cat_multimodal-reasoning-->200<!--/STATS:cat_multimodal-reasoning--> |
| ⚡ **Efficient Visual Reasoning** | Alleviates high-resolution and long-chain inference overhead via visual token compression, dynamic resolution, and thinking budgets | [efficient-visual-reasoning.md](docs/efficient-visual-reasoning.md) | 8 | <!--STATS:cat_efficient-visual-reasoning-->191<!--/STATS:cat_efficient-visual-reasoning--> |
| 🎯 **Vision-Jev** | System-1 typed visual decision models: shared visual prefix + prefill-only calibrated choice, boolean, score, and GUI/video/VLA pointer heads | [vision-jev.md](docs/vision-jev.md) | 12 | <!--STATS:cat_vision-jev-->85<!--/STATS:cat_vision-jev--> |

> Each track document renders up to the **200** most recent high-relevance papers in reverse chronological order; the complete historical archive is preserved in [`data/papers.json`](data/papers.json). *(Note: Track survey commentary in `docs/*.md` is currently authored in Chinese while all paper entries preserve original English titles and abstracts.)*

#### Cross-Cutting Topics (Lossless Multi-Label Views)

| Cross-Cutting Topic | Scope & Theoretical Axis | Topic Survey Document | Tagged Papers |
| :-- | :-- | :-- | --: |
| 🪞 **Visual OPD & OPSD** | On-policy distillation / self-distillation across perception, multi-teacher merging, video, agentic/GUI, compression & foundations (zero shift to primary track counts) | [visual-opd.md](docs/visual-opd.md) | <!--STATS:topic_visual-opd-->135<!--/STATS:topic_visual-opd--> |

---

## Curated Foundational Literature

The table below highlights representative landmark works that defined paradigms or evaluation protocols across the tracked fronts. All **48** core foundational milestones (`2023–2025`, analyzed in [**arXiv:2612.20089**](https://arxiv.org/abs/2612.20089)) together with **12** representative `2026` **Vision-Jev** milestones (archived in [`config/taxonomy.yml`](config/taxonomy.yml)) are automatically verified against arXiv IDs and expected title keywords by [`scripts/seed_classics.py`](scripts/seed_classics.py) to prevent link rot or metadata drift:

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
| 🎯 Vision-Jev | **Visual Jev**: Accurate and Efficient Decisions from Shared Visual Context | [2609.25845](https://arxiv.org/abs/2609.25845) | Pioneered shared visual prefix + parallel masked query suffixes for calibrated prefill-only visual decisions |
| 🎯 Vision-Jev | **VideoJev**: System One Model for Video Understanding and Interaction | [2610.18615](https://arxiv.org/abs/2610.18615) | Unified autoregressive-free video temporal grounding and multiple-choice QA with cache reuse |

<details>
<summary><b>Expand curated index of 25 early foundational papers (full 48-paper 2023–2025 set in <code>docs/*.md</code> &amp; <code>config/taxonomy.yml</code>)</b></summary>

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
- **🎯 Vision-Jev · System-1 Visual Decision Models** (see [track survey](docs/vision-jev.md))
  - [2609.25845](https://arxiv.org/abs/2609.25845) — *Visual Jev: Accurate and Efficient Decisions from Shared Visual Context*
  - [2610.18615](https://arxiv.org/abs/2610.18615) — *VideoJev: System One Model for Video Understanding and Interaction*
  - [2610.25784](https://arxiv.org/abs/2610.25784) — *UniJev: Separating Accuracy from Calibration in Trimodal System One Decision Models*
  - [2610.35010](https://arxiv.org/abs/2610.35010) — *JevVLA: Jev-Inspired Energy-Based Adaptation for Vision-Language-Action Policies*
  - [2611.35786](https://arxiv.org/abs/2611.35786) — *GUI-JEV: Grounded Action Selection for Fast GUI Automation*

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
  <img src="assets/distribution-light.svg" alt="Figure 2: Cumulative corpus volume and share across the tracked research paradigms">
</picture>

<p><sub><i>Figure 2. Cumulative publication volume and relative distribution across the tracked paradigms.</i></sub></p>

</div>

<details>
<summary><b>📊 Expand Archival Corpus &amp; Ecosystem Audit Figures from <a href="https://arxiv.org/abs/2612.20089">arXiv:2612.20089</a> (Paper Figures 4–5)</b></summary>

<br/>

<div align="center">
  <img src="assets/paper/fig4_bibliometrics.png" alt="Monthly corpus dynamics and 5x6 arXiv disciplinary stratification (Paper Figure 4)" width="95%">
  <p><sub><i><b>Paper Figure 4 (Sec. 3).</b> (a) Monthly preprint volume across tracks (June–October 2026 complete months: $2.03\times$ raw, $1.55\times$ arXiv-normalized); (b) $5 \times 6$ Track $\times$ Primary arXiv Subject stratification ($\chi^2 = 254.15$, Cramér's $V = 0.253$, highlighting 14.1% <code>cs.RO</code> in Latent and 8.5% in Efficient).</i></sub></p>

  <img src="assets/paper/fig5_ecosystem.png" alt="Open-source star concentration and ingestion-time metadata rates (Paper Figure 5)" width="95%">
  <p><sub><i><b>Paper Figure 5 (Sec. 3).</b> (a) Track-level publication share ($\mathrm{HHI}_{\mathrm{papers}} = 0.239$) vs. GitHub star share ($\mathrm{HHI}_{\mathrm{stars}} = 0.551$, $\mathrm{Gini} = 0.798$), revealing the infrastructure gap between Agentic Vision (70.2% stars) and Latent + Efficient (0.59% combined); (b) descriptive ingestion-time code-link and HF Daily rates.</i></sub></p>
</div>

</details>

### Key Bibliometric Observations

- **Scale Concentration in the Foundational Layer**: *Multimodal Reasoning* accounts for roughly one-third of the corpus, driven by broad cross-track reuse of RLVR/GRPO post-training recipes, diagnostic multi-discipline benchmarks, and unified omni-modal architectures.
- **Divergent Growth Drivers in Agentic vs. Video Tracks**: *Agentic Vision* and *Video Reasoning* exhibit comparable aggregate volume but distinct dynamics—the former expands alongside real-OS GUI benchmarks and computer-use harnesses, whereas the latter concentrates on overcoming long-context memory decay and spatiotemporal token budgets.
- **High Conceptual Density & Cross-Pollination in Latent Reasoning**: Although *Latent Visual Reasoning* represents the smallest share by raw paper count, it directly challenges the explicit-language CoT assumption and is rapidly cross-pollinating with embodied manipulation (VLA), long-video compression, and active observation policies.

---

## Navigation and Reader's Guide

| Research Goal | Recommended Entry Point | Description |
| :-- | :-- | :-- |
| **Read the Full Roadmap Paper** | [📄 **arXiv:2612.20089**](https://arxiv.org/abs/2612.20089) ([arXiv PDF](https://arxiv.org/pdf/2612.20089) · [EN PDF](assets/paper/visual-reasoning-roadmap-en.pdf) · [中文 PDF](assets/paper/visual-reasoning-roadmap-zh.pdf)) | 49-page decision-theoretic framework, formal failure-mode analysis, 1,039-paper + 127-repo audit, and 2026–2028+ roadmap |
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
│   ├── vision-jev.md                 # Track 6: Vision-Jev (System-1 Visual Decision Models)
│   ├── visual-opd.md                 # Cross-Cutting Topic: Visual OPD & OPSD
│   ├── projects.md                   # Open-source star velocity leaderboard
│   └── digest.md                     # Automatically generated weekly digest
├── assets/                           # Auto-rendered light/dark vector SVGs, sparklines, paper figures & compiled EN/ZH PDFs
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

If our decision-theoretic framework, research roadmap, empirical corpus audit, or automated tracking pipeline supports your research, please consider citing our paper ([**arXiv:2612.20089**](https://arxiv.org/abs/2612.20089)):

```bibtex
@article{lin2026visualreasoning,
  title         = {Visual Reasoning in Foundation Models: A Unified Decision-Theoretic Framework, Empirical Analysis, and Research Roadmap},
  author        = {Xu Lin and Zhifeng Shen and Weifu Fu and Jinlong Peng and Zixu Wang and Zehai Niu and Yanfei Zhang and Ming Ma and Ruilin Yao and Haoran Xu and Zixiang Wang and Chonghan Liu and Yunhang Shen and Xiawu Zheng and Yong Liu},
  journal       = {arXiv preprint arXiv:2612.20089},
  year          = {2026},
  eprint        = {2612.20089},
  archivePrefix = {arXiv},
  primaryClass  = {cs.CV},
  url           = {https://arxiv.org/abs/2612.20089}
}
```

To reference the continuously updated live GitHub observatory directly:

```bibtex
@misc{linxu2026awesomevisualreasoning,
  author       = {Xu Lin and Collaborators},
  title        = {Awesome Visual Reasoning: A Continuously Updated Taxonomy, Literature Corpus, and Open-Source Radar},
  year         = {2026},
  howpublished = {\url{https://github.com/isLinXu/awesome-visual-reasoning}},
  note         = {Companion repository for arXiv:2612.20089}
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
