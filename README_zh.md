<div align="center">

# Awesome Visual Reasoning

**视觉推理前沿文献与开源生态持续追踪系统**

*A Continuously Updated Academic Taxonomy, Literature Corpus & Open-Source Radar for Visual Reasoning*

<p>
  <a href="README.md">English</a> &nbsp;|&nbsp; <b>简体中文</b> &nbsp;|&nbsp; <a href="https://arxiv.org/abs/2612.20089"><b>📄 论文 (arXiv:2612.20089)</b></a> &nbsp;|&nbsp; <a href="https://huggingface.co/datasets/gatilin/awesome-visual-reasoning"><b>🤗 实时数据集（Hugging Face）</b></a>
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

[最新动态](#最新动态与里程碑) ·
[旗舰论文](#配套旗舰论文与研究路线图) ·
[研究背景](#研究背景与问题形式化) ·
[分类体系](#研究分类体系与范式图谱) ·
[奠基文献](#核心奠基文献速览) ·
[文献计量](#文献计量分析与领域趋势) ·
[阅读导览](#检索与阅读导览) ·
[自动化管线](#自动化文献追踪与评分管线) ·
[部署与扩展](#本地部署与扩展配置) ·
[学术引用](#学术引用)

<br/>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Awesome Visual Reasoning — 视觉推理前沿文献与开源生态持续追踪系统">
</picture>

</div>

---

### 实时文献与生态统计

| 收录文献总量 (Corpus) | 近 7 日新增 (7-Day Δ) | 追踪开源项目 (Repositories) | 社区累计 Star (Total Stars) | 最近自动同步 (Last Sync) |
| --: | --: | --: | --: | --: |
| **<!--STATS:papers-->1,406<!--/STATS:papers-->** 篇 | **<!--STATS:papers_new-->+59<!--/STATS:papers_new-->** 篇 | **<!--STATS:repos-->193<!--/STATS:repos-->** 个 | **<!--STATS:stars-->418,560<!--/STATS:stars-->** | `<!--STATS:updated-->2026-12-24<!--/STATS:updated-->` |

> [!NOTE]
> 本项目聚焦「**多模态模型如何在视觉空间中执行审慎推理与校准快决策**」这一核心科学问题，围绕**潜在视觉推理**、**智能体视觉**、**视频推理**、**多模态推理底座**四条 System-2 主干研究分支，以及横切**视觉推理效率**维度与新兴 **Vision-Jev（系统 1 视觉决策模型）** 专题，构建由 GitHub Actions 每日驱动的 arXiv / HuggingFace / GitHub 自动化文献计量与追踪系统，并作为我们旗舰研究路线图论文（[**arXiv:2612.20089**](https://arxiv.org/abs/2612.20089)）的持续更新配套语料库与统计可复现套件。

---

## 最新动态与里程碑

- **`[2026-12-23]`** 🪞 **新增 `Visual OPD & OPSD` 横切专题（视觉在线策略自蒸馏）([PR #6](https://github.com/isLinXu/awesome-visual-reasoning/pull/6))**：上线无损多标签 `topics` 机制（[`config/taxonomy.yml`](config/taxonomy.yml)、[`scripts/update_topics.py`](scripts/update_topics.py)、每日 CI 自动同步与双主题 Sparkline），在不改变 6 条主赛道互斥统计口径的前提下汇总追踪 **<!--STATS:topic_visual-opd-->133<!--/STATS:topic_visual-opd-->** 篇 OPD / OPSD / MOPD 视觉论文（含 6 大子方向与 7 篇补回文献：`Vision-OPD`、`VA-OPD`、`S2VOPD`、`Clue-OPSD`、`OnPoKD`、`PVD`、`EAD`；详见 [`docs/visual-opd.md`](docs/visual-opd.md)）。
- **`[2026-12-23]`** 📚 **精选论文增补与语料同步（[PR #4](https://github.com/isLinXu/awesome-visual-reasoning/pull/4)、[PR #5](https://github.com/isLinXu/awesome-visual-reasoning/pull/5)）**：向 *Multimodal Reasoning* 增补 **Vision-OPD**（[`arXiv:2605.18740`](https://arxiv.org/abs/2605.18740)，NeurIPS 2026）并纳入其官方仓库 [`VisionOPD/Vision-OPD`](https://github.com/VisionOPD/Vision-OPD)（`github_seed`），同时收录 **Ψ-0.6**（[`arXiv:2610.32177`](https://arxiv.org/abs/2610.32177)），当日语料快照更新至 **1,323 篇**论文、**192 个**追踪仓库与 **417,826** 累计 Star。
- **`[2026-12-16]`** 🎯 **新增 `Vision-Jev`（系统 1 视觉决策模型）追踪方向**：上线每日自动抓取与词边界视觉模态门控，完成 **12 篇**校验代表作、**83 篇**预印本与 **52 个**开源仓库的全谱系回溯，覆盖共享视觉前缀快决策、GUI 指点直出、流式视频响应控制与具身 VLA 策略（详见 [`docs/vision-jev.md`](docs/vision-jev.md)）。
- **`[2026-12-16]`** 📄 **旗舰研究路线图论文正式发布（[`arXiv:2612.20089`](https://arxiv.org/abs/2612.20089)）**：49 页长文 *"Visual Reasoning in Foundation Models: A Unified Decision-Theoretic Framework, Empirical Analysis, and Research Roadmap"* 上线 arXiv，仓库同步提供[英文编译版 PDF](assets/paper/visual-reasoning-roadmap-en.pdf)、[中文编译版 PDF](assets/paper/visual-reasoning-roadmap-zh.pdf) 与全套高清机理/计量插图。
- **`[2026-11-28]`** 🏛️ **文献库突破 1,000+ 篇并完成实证审计快照**：扩展核心分支奠基文献 `seed_classics.py` 自动校验，冻结论文实证章节所使用的 1,039 篇文献与 127 个开源项目审计基线（`commit 6f16e81`）。
- **`[2026-11-27]`** 🌐 **中英双语学术版上线**：发布同步维护的英文默认主文档与中文主文档，配套浅色/深色双主题自适应矢量文献计量图表。
- **`[2026-10-26]`** 🚀 **追踪系统初始化上线**：建立声明式分类配置（[`config/taxonomy.yml`](config/taxonomy.yml)）、每日 `01:30 UTC` GitHub Actions 跨源自动同步、7 日 Star 增速雷达榜（[`docs/projects.md`](docs/projects.md)）与自动周报（[`docs/digest.md`](docs/digest.md)）。

---

## 配套旗舰论文与研究路线图

> **Visual Reasoning in Foundation Models: A Unified Decision-Theoretic Framework, Empirical Analysis, and Research Roadmap**
> *Xu Lin, Zhifeng Shen, Weifu Fu, Jinlong Peng, Zixu Wang, Zehai Niu, Yanfei Zhang, Ming Ma, Ruilin Yao, Haoran Xu, Zixiang Wang, Chonghan Liu, Yunhang Shen, Xiawu Zheng, Yong Liu*
> 📄 [**arXiv 主页 (`2612.20089`)**](https://arxiv.org/abs/2612.20089) &nbsp;·&nbsp; 📥 [**arXiv PDF**](https://arxiv.org/pdf/2612.20089) &nbsp;·&nbsp; 📘 [**英文版 PDF (GitHub)**](assets/paper/visual-reasoning-roadmap-en.pdf) &nbsp;·&nbsp; 🇨🇳 [**中文版 PDF (GitHub)**](assets/paper/visual-reasoning-roadmap-zh.pdf) &nbsp;·&nbsp; 📌 [**BibTeX 引用**](#学术引用)

<div align="center">
  <a href="https://arxiv.org/abs/2612.20089">
    <img src="assets/paper/fig1_timeline.png" alt="基础模型中的视觉推理：2023–2028+ 演进时间轴与条件门控研究路线图 (Paper Figure 1)" width="100%">
  </a>
  <p><sub><i><b>论文图 1（<a href="https://arxiv.org/abs/2612.20089">arXiv:2612.20089</a>）.</b> 基础模型中的视觉推理演进时间轴与条件门控研究路线图（2023–2028+），贯通五大可组合前沿下的 48 篇奠基里程碑、991 篇 2026 追踪预印本、127 个开源仓库与六大可证伪开放问题（<code>OP1–OP6</code>）。</i></sub></p>
</div>

- **统一决策论框架（第 2 节）**：将视觉推理由经验任务分类重构为单一方程率–失真–计算目标 $\mathcal{J}(\theta; \boldsymbol{\lambda})$ 支配下的**算力受限主动感知推断（Compute-Constrained Active Perceptual Inference）**，统一感知信用分配、内部状态几何、外部环境交互、长程时间记忆与服务算力预算五大可组合设计轴。
- **核心失效机理的形式化刻画（第 4、5、7、8 节）**：系统分析纯结果奖励多模态 RLVR 的梯度归因失衡（*命题 4.1*）、连续潜空间反馈带宽与表征坍缩权衡（*命题 5.1*）、查询无关有界记忆视频压缩的 Fano 误差下界（*命题 7.1*），以及固定感知下的单步认知过度思考与主动视觉破局条件（*引理 8.1 与推论 8.1*）。
- **可复现文献计量与开源生态双源审计（第 3 节与附录 A）**：基于冻结快照（`commit 6f16e81`）审计 1,039 篇论文与 127 个开源仓库，量化 arXiv 归一化月度增速、$5 \times 6$ 跨学科分层（$\chi^2 = 254.15$，Cramér's $V = 0.253$）、开源 Star 集中度落差（$\mathrm{HHI}_{\mathrm{stars}} = 0.551$ vs. $\mathrm{HHI}_{\mathrm{papers}} = 0.239$；$\mathrm{Gini} = 0.798$）及 100 篇抽样分类审计精度。
- **20 个基准多轴评测协议与 2026–2028+ 条件门控路线图（第 9–10 节）**：区分静态总准确率与固定问题改图的反事实视觉敏感度（$\Delta_{\mathrm{vis}}$）及同预算算力账本，提出以六大可检验开放难题（`OP1–OP6`）锚定的三阶段研究路线图。

---

## 研究背景与问题形式化

随着多模态大语言模型（MLLMs / VLMs）的发展，视觉理解正经历从**单步静态感知**（Single-Pass Perception, $I \mapsto y$）向**多步审慎视觉推理**（Deliberate Visual Reasoning, $(I, q) \mapsto z_{1:T} \mapsto y$）的范式迁移。然而，该领域的最新成果高度分散于 arXiv 的 `cs.CV`、`cs.CL`、`cs.AI` 与 `cs.RO` 等跨学科分区，单一检索式往往难以兼顾查全率与查准率；更重要的是，同一组核心瓶颈正由多条差异显著的技术范式并行探索：

1. **语言瓶颈与表征失真 → 潜在视觉推理（Latent Visual Reasoning）**：质疑将全部中间推理压缩为离散自然语言思维链（Textual CoT）的必要性，主张在连续隐空间或视觉中间态中执行隐式推理，以兼顾视觉证据保真度与推理通量。
2. **细粒度感知局限与被动输入 → 智能体视觉（Agentic Vision）**：将视觉理解重构为闭环的感知–决策–行动（Perception–Action）交互过程，通过主动缩放、区域裁剪、工具调用与 GUI 环境交互动态获取增量视觉证据。
3. **长程时序依赖与上下文膨胀 → 视频推理（Video Reasoning）**：超越静态或短片段视频问答，聚焦事件时序定位、跨帧因果推演、流式在线记忆压缩与长上下文视频建模。
4. **推理能力涌现与范式泛化 → 多模态推理底座（Multimodal Reasoning）**：围绕可验证奖励强化学习（RLVR）、过程奖励建模（PRM）、测试时计算扩展（Test-Time Scaling）及全模态（Omni-Modal）统一架构，为上层范式提供共性训练与评测基座。
5. **计算复杂度与推理预算约束（横切维度） → 视觉推理效率（Efficient Visual Reasoning）**：针对高分辨率与长视频引入的视觉 Token 冗余及测试时过度思考（Overthinking）现象，研究视觉 Token 剪枝/归并、动态分辨率分配与自适应思考预算控制。
6. **受控判别任务的自回归解码冗余 → Vision-Jev（系统 1 视觉决策模型）**：跳过自由文本逐词自回归解码（$T_{\mathrm{decode}} = 0$），在共享视觉前缀 KV-Cache 上通过校准类型化决策头直接输出运行时候选概率、布尔判定、标量评分或 GUI/视频时空指针，并按误差预算与 System-2 慢思考协同路由。

本项目通过**可配置的分类体系（Taxonomy）与三阶段加权评分管线**，将跨学科分散文献映射至统一坐标系下，便于研究者开展跨范式的横向比较、方法谱系梳理与前沿趋势监测。

---

## 研究分类体系与范式图谱

```mermaid
flowchart TB
    F["🌐 多模态推理底座 · Multimodal Reasoning<br/>RLVR / GRPO · 过程奖励模型 (PRM)<br/>测试时计算扩展 · Omni-Modal 统一架构"]

    subgraph Core ["核心 System-2 视觉推理范式"]
        direction LR
        L["🧠 潜在视觉推理<br/>Latent Visual Reasoning<br/>连续隐状态 · 隐 Token<br/>视觉中间态推理"]
        A["🤖 智能体视觉<br/>Agentic Vision<br/>主动感知闭环 · GUI 交互<br/>视觉工具调用"]
        V["🎬 视频推理<br/>Video Reasoning<br/>时序因果推演 · 长视频记忆<br/>流式在线推理"]

        L <-->|"内隐 ↔ 外显"| A
        A <-->|"主动检索 ↔ 时序"| V
    end

    subgraph Budget ["计算最优与 System-1 快决策维度"]
        direction LR
        E["⚡ 视觉推理效率 · Efficient Visual Reasoning<br/>视觉 Token 剪枝与归并 · 动态分辨率<br/>Thinking Budget 控制 · 自适应早停"]
        J["🎯 Vision-Jev · 系统 1 视觉决策模型<br/>共享视觉前缀 · 免解码类型化决策头<br/>校准候选概率 · 空间/时序指针直出"]
        E <-->|"预算门控 System-2 ↔ System-1 协同路由"| J
    end

    F -->|"提供共性训练范式 · 奖励信号 · 评测基座"| Core
    Core -->|"共享视觉 Token 与快慢系统计算分配"| Budget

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
  <img src="assets/paper/fig2_architecture.png" alt="视觉推理统一决策论框架 (Paper Figure 2)" width="96%">
  <p><sub><i><b>论文图 2（<a href="https://arxiv.org/abs/2612.20089">arXiv:2612.20089</a>，第 2 节）.</b> 主动感知推断闭环与率–失真–计算统一目标 $\mathcal{J}(\theta; \boldsymbol{\lambda})$，将五大研究前沿统一为五个可组合的设计维度。</i></sub></p>

  <img src="assets/paper/fig3_computational_graph.png" alt="五大视觉推理范式的对齐计算图解剖 (Paper Figure 3)" width="96%">
  <p><sub><i><b>论文图 3（<a href="https://arxiv.org/abs/2612.20089">arXiv:2612.20089</a>，第 2 节）.</b> 锚定 RLVR、潜空间推理、智能体视觉、双系统长视频与高效视觉推理五大范式的横向对齐计算图解剖。</i></sub></p>
</div>

<details>
<summary><b>🖼️ 展开查看更多论文核心机理与路线图插图：前端编码瓶颈、反事实合成飞轮、RLVR/剪枝算子演进与 2026–2028+ 路线图（图 6–9）</b></summary>

<br/>

<div align="center">
  <img src="assets/paper/fig6_pre_encoder.png" alt="前端视觉编码感知瓶颈 (Paper Figure 6)" width="94%">
  <p><sub><i><b>论文图 6（第 4 节）.</b> 前端视觉编码瓶颈：全局图文池化对比密集空间编码器，以及 AnyRes 跨块切图接缝断裂对比原生动态分辨率 2D-RoPE ViT。</i></sub></p>

  <img src="assets/paper/fig7_data_flywheel.png" alt="程序化反事实合成与可验证数据飞轮 (Paper Figure 7)" width="94%">
  <p><sub><i><b>论文图 7（第 4 节）.</b> 程序化合成与反事实数据飞轮（驱动 $I(y^*; q) \approx 0$）及程序化代码渲染、可执行 OS/DOM 沙盒、感知逆向合成三大可验证内核。</i></sub></p>

  <img src="assets/paper/fig8_operators.png" alt="多模态 RLVR 优势算子与视觉词元剪枝算子三代演进 (Paper Figure 8)" width="94%">
  <p><sub><i><b>论文图 8（第 4、8 节）.</b> （A）多模态 RLVR 优势估计器三代演进（纯结果 GRPO → 反事实锚定 → 词元级与关系 PRM 信用）；（B）视觉词元剪枝算子三代演进（注意力显著性 → 相关性–多样性 → 因果输出保真）。</i></sub></p>

  <img src="assets/paper/fig9_roadmap.png" alt="2026–2028+ 三阶段条件门控研究路线图 (Paper Figure 9)" width="94%">
  <p><sub><i><b>论文图 9（第 10 节）.</b> 以六大可证伪开放问题（<code>OP1–OP6</code>）锚定的三阶段条件门控研究路线图（2026–2028+）。</i></sub></p>
</div>

</details>

### 分支定位与收录概览

| 研究分支 (Research Track) | 核心科学问题与典型机制 | 专题综述文档 | 奠基文献 | 文档收录 |
| :-- | :-- | :-- | --: | --: |
| 🧠 **Latent Visual Reasoning**<br/>潜在视觉推理 | 绕开离散语言解码瓶颈，以连续隐状态、可学习隐 Token 或视觉中间态承载推理过程 | [latent-visual-reasoning.md](docs/latent-visual-reasoning.md) | 8 篇 | <!--STATS:cat_latent-visual-reasoning-->79<!--/STATS:cat_latent-visual-reasoning--> 篇 |
| 🤖 **Agentic Vision**<br/>智能体视觉 | 将视觉感知嵌入多轮感知–行动闭环，涵盖 GUI/Computer-Use 智能体、主动缩放与视觉工具调用 | [agentic-vision.md](docs/agentic-vision.md) | 11 篇 | <!--STATS:cat_agentic-vision-->200<!--/STATS:cat_agentic-vision--> 篇 |
| 🎬 **Video Reasoning**<br/>视频推理 | 面向长程视频的跨帧因果推理、细粒度时序定位、关键帧主动检索与流式记忆管理 | [video-reasoning.md](docs/video-reasoning.md) | 9 篇 | <!--STATS:cat_video-reasoning-->200<!--/STATS:cat_video-reasoning--> 篇 |
| 🌐 **Multimodal Reasoning**<br/>多模态推理底座 | 视觉–语言推理的共性基础：RLVR/GRPO 训练、过程监督、测试时扩展、学科级评测与全模态建模 | [multimodal-reasoning.md](docs/multimodal-reasoning.md) | 12 篇 | <!--STATS:cat_multimodal-reasoning-->200<!--/STATS:cat_multimodal-reasoning--> 篇 |
| ⚡ **Efficient Visual Reasoning**<br/>视觉推理效率（横切） | 缓解长链推理与高分辨率输入的计算开销：视觉 Token 压缩剪枝、动态分辨率与 Thinking Budget | [efficient-visual-reasoning.md](docs/efficient-visual-reasoning.md) | 8 篇 | <!--STATS:cat_efficient-visual-reasoning-->186<!--/STATS:cat_efficient-visual-reasoning--> 篇 |
| 🎯 **Vision-Jev**<br/>系统 1 视觉决策模型 | 共享视觉前缀 + 免自回归解码的类型化决策头：运行时候选集校准概率、布尔/打分及 GUI/视频/具身指针直出 | [vision-jev.md](docs/vision-jev.md) | 12 篇 | <!--STATS:cat_vision-jev-->85<!--/STATS:cat_vision-jev--> 篇 |

> 各专题文档单表默认展示最近 **200** 篇高相关度文献（按提交日期倒序）；历史归档全量数据保留于 [`data/papers.json`](data/papers.json)。

#### 横切专题（无损多标签视图）

| 横切专题 | 覆盖范围与理论主轴 | 专题文档 | 标记论文数 |
| :-- | :-- | :-- | --: |
| 🪞 **Visual OPD & OPSD** | 视觉在线策略（自）蒸馏：跨特权感知内化、多教师合并、视频、Agent/GUI、压缩与理论（不改变主赛道归属与计数） | [visual-opd.md](docs/visual-opd.md) | <!--STATS:topic_visual-opd-->133<!--/STATS:topic_visual-opd--> 篇 |

---

## 核心奠基文献速览

下表精选各分支中定义研究范式或评测标准的里程碑工作（完整 **48 篇** 2023–2025 核心奠基清单详见论文 [**arXiv:2612.20089**](https://arxiv.org/abs/2612.20089)，连同 **12 篇** 2026 **Vision-Jev** 代表作一并收录于 [`config/taxonomy.yml`](config/taxonomy.yml)，均由 `scripts/seed_classics.py` 按 arXiv ID 自动校验元数据，杜绝死链与条目漂移）：

| 研究分支 | 代表性里程碑文献 | arXiv | 核心学术贡献 |
| :-- | :-- | :-- | :-- |
| 🧠 Latent | **Coconut**: Training LLMs to Reason in a Continuous Latent Space | [2412.06769](https://arxiv.org/abs/2412.06769) | 开创以连续隐状态替代离散文本 CoT 的隐空间推理范式 |
| 🧠 Latent | **Thinking with Images** for Multimodal Reasoning *(Survey)* | [2506.23918](https://arxiv.org/abs/2506.23918) | 系统梳理「以图思考」的理论谱系、方法分类与开放挑战 |
| 🤖 Agentic | **OSWorld**: Benchmarking Multimodal Agents in Real Computer Environments | [2404.07972](https://arxiv.org/abs/2404.07972) | 构建真实操作系统交互基准，确立 Computer-Use 智能体评测范式 |
| 🤖 Agentic | **UI-TARS**: Pioneering Automated GUI Interaction with Native Agents | [2501.12326](https://arxiv.org/abs/2501.12326) | 端到端原生 GUI 智能体代表作，统一感知、定位与动作规划 |
| 🎬 Video | **Video-MME**: Comprehensive Evaluation Benchmark of MLLMs in Video Analysis | [2405.21075](https://arxiv.org/abs/2405.21075) | 长视频理解标杆评测体系，确立按时长分档评估的方法论 |
| 🎬 Video | **LongVILA**: Scaling Long-Context Visual Language Models for Long Videos | [2408.10188](https://arxiv.org/abs/2408.10188) | 系统探索长上下文视频建模的并行训练框架与数据配比规律 |
| 🌐 Multimodal | **MMMU**: Massive Multi-discipline Multimodal Understanding and Reasoning | [2311.16502](https://arxiv.org/abs/2311.16502) | 学科专家级多模态推理评测基准，成为 VLM 推理能力核心参照 |
| 🌐 Multimodal | **BLINK**: Multimodal LLMs Can See but Not Perceive | [2404.12390](https://arxiv.org/abs/2404.12390) | 诊断 VLM 底层视觉感知短板的经典实证分析 |
| ⚡ Efficient | **FastV**: An Image is Worth 1/2 Tokens After Layer 2 | [2403.06764](https://arxiv.org/abs/2403.06764) | 揭示视觉 Token 在深层注意力中的高度稀疏性，开创即插即用剪枝 |
| ⚡ Efficient | **Learning to Stop Overthinking at Test Time** | [2502.10954](https://arxiv.org/abs/2502.10954) | 针对推理模型测试时冗余思考提出自适应早停与预算治理机制 |
| 🎯 Vision-Jev | **Visual Jev**: Accurate and Efficient Decisions from Shared Visual Context | [2609.25845](https://arxiv.org/abs/2609.25845) | 开创共享视觉前缀 + 批量掩码问题后缀并行的免解码校准视觉快决策范式 |
| 🎯 Vision-Jev | **VideoJev**: System One Model for Video Understanding and Interaction | [2610.18615](https://arxiv.org/abs/2610.18615) | 免自回归解码统一视频时序片段定位与多选决策，支持跨轮视觉缓存复用 |

<details>
<summary><b>展开查看 25 篇早期代表性奠基文献索引（完整 48 篇 2023–2025 奠基集见各 <code>docs/*.md</code> 与 <code>config/taxonomy.yml</code>）</b></summary>

- **🧠 Latent Visual Reasoning**（见 [专题文档](docs/latent-visual-reasoning.md)）
  - [2412.06769](https://arxiv.org/abs/2412.06769) — *Training Large Language Models to Reason in a Continuous Latent Space (Coconut)*
  - [2509.24251](https://arxiv.org/abs/2509.24251) — *Latent Visual Reasoning*
  - [2406.09403](https://arxiv.org/abs/2406.09403) — *Visual Sketchpad: Sketching as a Visual Chain of Thought for Multimodal Language Models*
  - [2501.07542](https://arxiv.org/abs/2501.07542) — *Imagine while Reasoning in Space: Multimodal Visualization-of-Thought*
  - [2506.23918](https://arxiv.org/abs/2506.23918) — *Thinking with Images for Multimodal Reasoning: Foundations, Methods, and Future Frontiers*
- **🤖 Agentic Vision**（见 [专题文档](docs/agentic-vision.md)）
  - [2404.07972](https://arxiv.org/abs/2404.07972) — *OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments*
  - [2408.00203](https://arxiv.org/abs/2408.00203) — *OmniParser for Pure Vision Based GUI Agent*
  - [2501.12326](https://arxiv.org/abs/2501.12326) — *UI-TARS: Pioneering Automated GUI Interaction with Native Agents*
  - [2312.08914](https://arxiv.org/abs/2312.08914) — *CogAgent: A Visual Language Model for GUI Agents*
  - [2411.17465](https://arxiv.org/abs/2411.17465) — *ShowUI: One Vision-Language-Action Model for GUI Visual Agent*
  - [2403.12966](https://arxiv.org/abs/2403.12966) — *Chain-of-Spot: Interactive Reasoning Improves Large Vision-Language Models*
- **🎬 Video Reasoning**（见 [专题文档](docs/video-reasoning.md)）
  - [2405.21075](https://arxiv.org/abs/2405.21075) — *Video-MME: The First-Ever Comprehensive Evaluation Benchmark of Multi-modal LLMs in Video Analysis*
  - [2306.05424](https://arxiv.org/abs/2306.05424) — *Video-ChatGPT: Towards Detailed Video Understanding via Large Vision and Language Models*
  - [2311.17005](https://arxiv.org/abs/2311.17005) — *MVBench: A Comprehensive Multi-modal Video Understanding Benchmark*
  - [2408.10188](https://arxiv.org/abs/2408.10188) — *LongVILA: Scaling Long-Context Visual Language Models for Long Videos*
  - [2501.13826](https://arxiv.org/abs/2501.13826) — *Video-MMMU: Evaluating Knowledge Acquisition from Multi-Discipline Professional Videos*
  - [2403.11481](https://arxiv.org/abs/2403.11481) — *VideoAgent: A Memory-augmented Multimodal Agent for Video Understanding*
- **🌐 Multimodal Reasoning**（见 [专题文档](docs/multimodal-reasoning.md)）
  - [2311.16502](https://arxiv.org/abs/2311.16502) — *MMMU: A Massive Multi-discipline Multimodal Understanding and Reasoning Benchmark for Expert AGI*
  - [2310.02255](https://arxiv.org/abs/2310.02255) — *MathVista: Evaluating Mathematical Reasoning of Foundation Models in Visual Contexts*
  - [2404.12390](https://arxiv.org/abs/2404.12390) — *BLINK: Multimodal Large Language Models Can See but Not Perceive*
  - [2406.18521](https://arxiv.org/abs/2406.18521) — *CharXiv: Charting Gaps in Realistic Chart Understanding in Multimodal LLMs*
  - [2403.09611](https://arxiv.org/abs/2403.09611) — *MM1: Methods, Analysis & Insights from Multimodal LLM Pre-training*
- **⚡ Efficient Visual Reasoning**（见 [专题文档](docs/efficient-visual-reasoning.md)）
  - [2403.06764](https://arxiv.org/abs/2403.06764) — *An Image is Worth 1/2 Tokens After Layer 2: Plug-and-Play Inference Acceleration for Large Vision-Language Models*
  - [2403.15388](https://arxiv.org/abs/2403.15388) — *LLaVA-PruMerge: Adaptive Token Reduction for Efficient Large Multimodal Models*
  - [2502.10954](https://arxiv.org/abs/2502.10954) — *Learning to Stop Overthinking at Test Time*
- **🎯 Vision-Jev · 系统 1 视觉决策模型**（见 [专题文档](docs/vision-jev.md)）
  - [2609.25845](https://arxiv.org/abs/2609.25845) — *Visual Jev: Accurate and Efficient Decisions from Shared Visual Context*
  - [2610.18615](https://arxiv.org/abs/2610.18615) — *VideoJev: System One Model for Video Understanding and Interaction*
  - [2610.25784](https://arxiv.org/abs/2610.25784) — *UniJev: Separating Accuracy from Calibration in Trimodal System One Decision Models*
  - [2610.35010](https://arxiv.org/abs/2610.35010) — *JevVLA: Jev-Inspired Energy-Based Adaptation for Vision-Language-Action Policies*
  - [2611.35786](https://arxiv.org/abs/2611.35786) — *GUI-JEV: Grounded Action Selection for Fast GUI Automation*

</details>

---

## 文献计量分析与领域趋势

以下统计图表均由 [`scripts/render_charts.py`](scripts/render_charts.py) 直接读取 [`data/papers.json`](data/papers.json) 与 [`data/repos.json`](data/repos.json) 实时渲染为矢量 SVG（支持浅色/深色主题自适应），确保可视化结果与结构化文献库严格同源。

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/trend-dark.svg">
  <img src="assets/trend-light.svg" alt="Figure 1: 近 12 周视觉推理领域论文周度发布趋势（按研究分支堆叠）">
</picture>

<p><sub><i>Figure 1. 近 12 周视觉推理各研究分支的 arXiv 预印本周度发布趋势（按分支堆叠统计）。</i></sub></p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/distribution-dark.svg">
  <img src="assets/distribution-light.svg" alt="Figure 2: 各研究分支的文献规模与结构占比分布">
</picture>

<p><sub><i>Figure 2. 文献库内各研究分支的累计收录数量与相对占比分布。</i></sub></p>

</div>

<details>
<summary><b>📊 展开查看论文冻结快照（<code>commit 6f16e81</code>）文献计量与开源生态审计插图（<a href="https://arxiv.org/abs/2612.20089">arXiv:2612.20089</a> 图 4–5）</b></summary>

<br/>

<div align="center">
  <img src="assets/paper/fig4_bibliometrics.png" alt="月度文献增速与 5x6 arXiv 跨学科分层结构 (Paper Figure 4)" width="95%">
  <p><sub><i><b>论文图 4（第 3 节）.</b> （a）2026 年 6–10 月完整自然月发文动态（原始增长 $2.03\times$，arXiv 归一化增长 $1.55\times$）；（b）$5 \times 6$ 赛道 $\times$ 主学科分层检验（$\chi^2 = 254.15$，Cramér's $V = 0.253$，具身机器人 <code>cs.RO</code> 在潜空间占 14.1%、高效推理占 8.5%）。</i></sub></p>

  <img src="assets/paper/fig5_ecosystem.png" alt="开源 Star 集中度与入库代码元数据占比 (Paper Figure 5)" width="95%">
  <p><sub><i><b>论文图 5（第 3 节）.</b> （a）各赛道论文占比（$\mathrm{HHI}_{\mathrm{papers}} = 0.239$）对比 GitHub Star 占比（$\mathrm{HHI}_{\mathrm{stars}} = 0.551$，$\mathrm{Gini} = 0.798$），揭示智能体视觉（70.2% Star）与潜空间 + 高效推理（合计仅 0.59%）的基础设施断层；（b）入库代码链接与 HF Daily 推荐率描述性分布。</i></sub></p>
</div>

</details>

### 关键文献计量观察

- **底座方向呈现显著规模聚集效应**：*Multimodal Reasoning* 约占全库文献的三分之一。RLVR/GRPO 强化学习后训练、多学科基准评测及全模态统一建模具有高度共性与复用价值，构成了当前研究产出最密集的基础层。
- **智能体视觉与视频推理呈双轨分化演进**：*Agentic Vision* 与 *Video Reasoning* 的总体发文规模接近，但增长机制不同——前者随 GUI / Computer-Use 智能体框架与真实环境基准的成熟而快速放量，后者则围绕长上下文视频记忆压缩与时空 Token 预算持续深耕。
- **潜在视觉推理具备高概念密度与交叉渗透性**：*Latent Visual Reasoning* 虽然发文绝对占比最低，但其直接反思「显式文本思维链」的底层假设，具有突出的范式牵引效应，并正加速向具身操作（VLA）、长视频压缩与主动观测策略等交叉场景渗透。

---

## 检索与阅读导览

| 研究场景 | 推荐入口 | 说明 |
| :-- | :-- | :-- |
| **系统研读旗舰论文** | [📄 **arXiv:2612.20089**](https://arxiv.org/abs/2612.20089)（[arXiv PDF](https://arxiv.org/pdf/2612.20089) · [英文 PDF](assets/paper/visual-reasoning-roadmap-en.pdf) · [中文 PDF](assets/paper/visual-reasoning-roadmap-zh.pdf)） | 49 页统一决策论框架、形式化失效机理证明、1,039 篇论文 + 127 个开源库审计与 2026–2028+ 路线图 |
| **每周前沿速览** | [📬 自动周报 (`docs/digest.md`)](docs/digest.md) | 汇总近 7 日新发布预印本（按研究分支分组）与高增速开源项目 |
| **分支系统入门** | 上方六篇专题文档 (`docs/*.md`) | 每篇均包含问题背景、方法谱系表、核心矛盾分析、阅读路径与 arXiv 校验奠基清单 |
| **开源生态监测** | [🚀 项目雷达 (`docs/projects.md`)](docs/projects.md) | 基于每日 Star 快照按 7 日/30 日增速排序，标注主要编程语言与分支归属 |
| **最新文献检索** | 各专题文档「最新论文」表格 | 按 arXiv 提交日期倒序排列，附标题直达链接、学科分区及开源代码/HF 标识 |
| **迁移至其他领域** | [`config/taxonomy.yml`](config/taxonomy.yml) | 全声明式配置驱动，修改检索式、关键词权重与奠基 ID 即可构建新领域追踪库 |

<details>
<summary><b>查看仓库目录结构 (Repository Architecture)</b></summary>

```text
awesome-visual-reasoning/
├── README.md                         # 英文主文档（默认入口）
├── README_zh.md                      # 中文同步文档
├── config/
│   └── taxonomy.yml                  # 分类体系、arXiv/GitHub 检索式、评分权重、黑名单与奠基 ID
├── data/
│   ├── papers.json                   # 全量文献元数据持久化存储（去重基准库）
│   ├── repos.json                    # 开源仓库每日 Star 历史快照与增速记录
│   └── stats.json                    # 聚合统计指标（供 README、周报与 CI 摘要消费）
├── docs/
│   ├── latent-visual-reasoning.md    # 专题 1：潜在视觉推理（综述 + 奠基 + 动态表）
│   ├── agentic-vision.md             # 专题 2：智能体视觉
│   ├── video-reasoning.md            # 专题 3：视频推理
│   ├── multimodal-reasoning.md       # 专题 4：多模态推理底座
│   ├── efficient-visual-reasoning.md # 专题 5：视觉推理效率
│   ├── vision-jev.md                 # 专题 6：Vision-Jev（系统 1 视觉决策模型）
│   ├── visual-opd.md                 # 横切专题：Visual OPD & OPSD（视觉在线策略自蒸馏）
│   ├── projects.md                   # GitHub 开源项目流速雷达榜
│   └── digest.md                     # 自动生成的周度前沿简报
├── assets/                           # 自动生成的浅色/深色矢量 SVG、Sparkline、论文高清插图与中英编译版 PDF
├── scripts/                          # 零重依赖自动化管线（仅依赖 requests + PyYAML）
└── .github/workflows/track.yml       # 每日 01:30 UTC 定时同步与校验工作流
```

</details>

---

## 自动化文献追踪与评分管线

```mermaid
flowchart TB
    subgraph Entry ["1. 调度触发与声明式配置"]
        direction LR
        CFG(["⚙️ config/taxonomy.yml<br/>检索式 · 评分权重 · 黑名单"])
        TRG(["⏰ GitHub Actions<br/>每日 01:30 UTC / 手动触发"])
        CFG -.->|"驱动配置"| TRG
    end

    subgraph LitPipe ["2a. 文献采集与质量门控"]
        direction TB
        FA["fetch_arxiv.py · seed_classics.py<br/>arXiv API · HF Daily · 奠基校验"]
        GATE["三阶段质量门控<br/>负向剔除 → 模态锚定 → 分层评分"]
        DBP[("data/papers.json<br/>+ docs/*.md 文献表")]
        FA --> GATE --> DBP
    end

    subgraph RepoPipe ["2b. 开源生态快照追踪"]
        direction TB
        TG["track_github.py<br/>种子校验 · 关键词检索"]
        VEL["精确去噪与增速引擎<br/>黑名单过滤 · 7d / 30d Star Δ"]
        DBR[("data/repos.json<br/>+ docs/projects.md")]
        TG --> VEL --> DBR
    end

    subgraph Synth ["3. 统计合成、渲染与自检"]
        direction LR
        UM["update_metadata.py<br/>中英 README 同步<br/>自动周报 · stats.json"]
        RC["render_charts.py<br/>浅色 / 深色<br/>矢量 SVG 图表"]
        CHK(["check_md.py<br/>表格 · 链接 · SVG<br/>→ 幂等自动提交"])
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

### 文献分类与加权评分机制

为兼顾高召回率与跨学科噪声控制，[`scripts/fetch_arxiv.py`](scripts/fetch_arxiv.py) 对每篇候选文献 $p$ 依次执行**三阶段质量门控（Three-Stage Quality Gating）**：

1. **负向域剔除（Negative Domain Exclusion）**：若标题或摘要命中非目标研究领域（如医学图像分割、遥感分类、语音识别、推荐系统等 `negative` 列表），直接过滤。
2. **视觉模态锚定（Visual Modality Anchoring）**：要求标题或摘要至少包含一项视觉/多模态锚点术语（`modality_anchors`，如 `image`、`visual`、`video`、`mllm`、`vlm`、`gui` 等），避免纯文本隐推理或音频剪枝工作误入。
3. **分层加权评分与强词门控（Tiered Weighted Scoring & Strong-Term Gating）**：针对每个候选研究分支 $c$，按术语层级 $\ell \in \{\text{strong},\, \text{medium},\, \text{weak}\}$ 及命中位置（标题优先于摘要，同一词条不重复计分）计算相关性得分：

$$S(p, c) = \sum_{\ell \in \{\text{strong},\, \text{medium},\, \text{weak}\}} \sum_{k \in K_{c,\ell}} \Bigl( w_{\ell}^{\text{title}} \cdot \mathbb{I}[k \in T(p)] + w_{\ell}^{\text{abs}} \cdot \mathbb{I}[k \notin T(p) \wedge k \in A(p)] \Bigr)$$

其中 $T(p)$ 与 $A(p)$ 分别表示归一化后的标题与摘要文本，权重 $(w^{\text{title}}, w^{\text{abs}})$ 配置为 `strong` $(6.0, 3.0)$、`medium` $(3.0, 1.5)$、`weak` $(1.0, 0.5)$。文献最终归入最高得分分支 $c^* = \arg\max_c S(p, c)$，且须同时满足**最低分阈值** $S(p, c^*) \ge 3.0$ 与**至少命中 1 个 `strong` 核心词条**。

### 核心系统设计原则

| 设计维度 | 实现机制 | 解决的工程与数据质量问题 |
| :-- | :-- | :-- |
| **人机编辑解耦** | 声明式标记块注入（`<!-- table:start ... -->` / `<!--STATS:...-->`） | 自动化脚本仅更新标记块内部数据，完全保留人工撰写的综述与分析正文 |
| **持久化去重** | 状态外置至 `data/papers.json` 与 `data/repos.json` | 去重逻辑不依赖 Markdown 表格截断上限，防止旧文献被重复写入 |
| **引用完整性校验** | `seed_classics.py` 按 arXiv ID 与 `expect` 关键词双重校验 | 自动阻断失效 ID 或标题漂移条目，确保奠基文献列表零死链 |
| **冷启动增速估计** | 历史快照不足 7 日时按日均增速折算（$\text{stars} / \text{age\_days} \times 7$）并标注 `≈` | 避免冷启动阶段榜单退化为「老牌高星存量榜」，满 7 日后自动切换实测 $\Delta_{7\text{d}}$ |
| **人机协同去噪** | 自动高召回检索 + 人工精确黑名单（`github_blocklist`） | 缓解 `computer-use` 等泛化检索词带来的离题桌面工具噪声，兼顾召回与精度 |
| **端到端自检与幂等性** | `check_md.py` 校验表格列宽、相对链接、双主题 SVG 与成对标记 | 任何单源接口故障仅优雅降级，无有效数据变更不产生冗余 Commit |

---

## 本地部署与扩展配置

本项目仅依赖 `requests` 与 `PyYAML` 两个轻量库，无需重量级绘图或深度学习框架即可在本地完整复现：

```bash
git clone https://github.com/isLinXu/awesome-visual-reasoning.git
cd awesome-visual-reasoning
pip install -r requirements.txt

# 1. 按 arXiv ID 校验并填充各分支「奠基文献」表格
python scripts/seed_classics.py

# 2. 抓取论文（首次建库建议回填 180 天；日常增量直接省略 --days）
python scripts/fetch_arxiv.py --days 180

# 3. 追踪开源仓库与 Star 增速（建议配置 GITHUB_TOKEN 以提高 API 限额）
GITHUB_TOKEN=ghp_xxx python scripts/track_github.py

# 4. 聚合统计数据、同步更新中英文 README 指标与生成周报
python scripts/update_metadata.py

# 5. 基于 JSON 数据重新渲染全套浅色/深色矢量 SVG 图表
python scripts/render_charts.py

# 6. 运行文档完整性自检（表格列数 / 链接可达性 / SVG 引用 / 标记闭合）
python scripts/check_md.py
```

<details>
<summary><b>展开查看常用 CLI 调试参数与自定义研究分支配置示例</b></summary>

#### 常用 CLI 参数

```bash
python scripts/fetch_arxiv.py --dry-run                             # 试运行，预览命中结果而不写入文件
python scripts/fetch_arxiv.py --category video-reasoning --days 30  # 仅针对单个分支回溯抓取
python scripts/fetch_arxiv.py --sources arxiv                       # 仅使用 arXiv 数据源，跳过 HuggingFace
python scripts/track_github.py --top 40 --skip-search               # 仅刷新种子与已入库仓库快照
python scripts/render_charts.py --weeks 16                          # 将周度趋势图统计窗口调整为 16 周
```

#### 在 `config/taxonomy.yml` 中扩展新研究分支

全部抓取、归类与校验逻辑均由 [`config/taxonomy.yml`](config/taxonomy.yml) 驱动，新增分支无需修改脚本代码：

```yaml
categories:
  - id: my-new-track
    name: "My New Track"
    zh: "自定义研究分支"
    emoji: "🧪"
    doc: "docs/my-new-track.md"      # 新建包含 classics 与 papers 标记块的专题文档
    arxiv_queries: ['all:"your query"']
    github_queries: ["your repo query"]
    keywords:
      strong: ["exact term"]          # 命中标题 +6.0 / 摘要 +3.0
      medium: ["related term"]        # 命中标题 +3.0 / 摘要 +1.5
      weak:   ["loose term"]          # 命中标题 +1.0 / 摘要 +0.5
    classics:                         # 按 arXiv ID 与 expect 词条自动校验
      - {id: "2412.06769", expect: "coconut", note: "简要说明该文献的奠基性学术贡献"}
```

</details>

---

## 学术引用

如果我们的统一决策论框架、研究路线图、实证语料审计或自动化追踪管线对您的研究有所帮助，欢迎引用我们的论文（[**arXiv:2612.20089**](https://arxiv.org/abs/2612.20089)）：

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

如需单独引用本持续更新的开源文献追踪仓库：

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

## 参与贡献

欢迎学术界与开源社区通过 Issue 或 Pull Request 共同完善本文献库，重点欢迎以下三类贡献：

- **补充奠基文献**：推荐具有范式定义或基准价值的代表性论文（请附 arXiv ID 与学术定位说明）；
- **增补种子仓库**：将代表性模型、评测框架或训练代码库加入 `github_seed` 长期追踪列表；
- **优化分类体系**：迭代 [`config/taxonomy.yml`](config/taxonomy.yml) 中的检索式、关键词权重、负向词表或 `github_blocklist`。

详细规范与提交流程请参阅 [**贡献指南 (`CONTRIBUTING.md`)**](CONTRIBUTING.md)。

---

## 方法学局限与声明

- **数据溯源**：文献标题、作者、提交日期及摘要均来自 [arXiv API](https://info.arxiv.org/help/api/index.html) 与 [HuggingFace Daily Papers](https://huggingface.co/papers)，开源项目元数据与 Star 统计来自 [GitHub REST API](https://docs.github.com/en/rest)，所有条目均保留原始官方链接。
- **自动分类边界**：自动归类与评分基于规则化的分层关键词匹配，侧重于保证跨学科文献的**高查全率与可复现性**；相关性得分仅反映文本术语与分支定义的匹配程度，**不代表论文的同行评审质量、学术影响力或排序优劣**。

---

## 开源协议

本项目代码、配置与编排文档采用 [MIT License](LICENSE) 开源；所索引论文与开源项目的知识产权及版权均归各自原作者与机构所有。
