# 🎯 Vision-Jev · 系统 1 视觉决策模型

> 一句话：**跳过逐词自回归解码，在共享视觉上下文上一次前向直接输出校准后的类型化视觉决策。**
> 将 Jev 式「系统 1（System-1）类型化快决策」拓展至原生像素、GUI 交互、流式视频与具身导航/VLA——不生成冗长自由文本，而是直接输出运行时候选集上的校准概率、布尔判定、标量评分或空间/时序指针，并通过不确定性与预算门控同 System-2 审慎推理协同路由。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/spark-vision-jev-dark.svg">
  <img src="../assets/spark-vision-jev-light.svg" alt="Vision-Jev 近 12 周论文发布趋势">
</picture>

[← 视觉推理效率](efficient-visual-reasoning.md) · [📄 配套论文 (arXiv:2612.20089)](https://arxiv.org/abs/2612.20089) · [返回总览](../README.md)

> [!TIP]
> **与统一决策论框架的理论衔接（[arXiv:2612.20089](https://arxiv.org/abs/2612.20089) · Sections 2 & 8）**：在算力受限主动感知推断目标 $\mathcal{J}(\theta; \boldsymbol{\lambda})$ 与三维推理账本 $(B_{\mathrm{vis}}^{(k)}, T_k, K)$ 下，`Vision-Jev` 对应**纯预填充快决策极值点（$T_k = 0$，Prefill-Only Typed Readout）**——当单帧/多帧视觉表征已具备充足判别证据时，直接以校准决策头读出后验分布，既彻底规避固定感知下的自回归过度思考（*Lemma 8.1*），又可作为高频子执行器、检索器或步级验证器与低频 System-2 规划模型组成双模态协同系统。

---

## 1. 为什么会有这条新赛道

在真实多模态部署（GUI 逐步点击验证、密集候选属性抽取、流式视频主动响应、具身动作候选评分、临床/遥感高通量筛查）中，大量高频子任务本质上是**受控空间内的判别/选择决策**，而非开放式文本创作：

| 瓶颈维度 | 传统自回归 VLM（Text-Decode 路线） | Vision-Jev（System-1 类型化直出路线） |
| :-- | :-- | :-- |
| **解码延迟与方差** | 即使只需选一个候选或点击一个控件，也要逐 token 自回归生成推理链与格式字符串 | **单次前向（Prefill-Only，$T_{\mathrm{decode}}=0$）**直接从决策头读出结果，延迟降低数倍至数十倍 |
| **同图多问复用** | 同一张图/视频面对 $M$ 个结构化子问题时，常重复编码或串行排队解码 | **共享视觉前缀 KV-Cache** + 掩码隔离的批量问题后缀并行评分，一次编码回答整批决策 |
| **概率校准与确定性** | 采样温度与自由格式解析导致重复采样方差，且 token 似然受词表长度偏置影响 | 针对**运行时动态候选集**直接输出归一化校准分布（ECE / Brier 可直接度量与设阈值） |
| **快慢系统分工** | 重型 VLM 既当高层规划器又干底层高频点击/检索/核验，成本与幻觉同步放大 | **System-2 管全局规划与难例推理，Vision-Jev 管高频接地执行、检索过滤与置信度门控** |

## 2. 核心架构解剖：共享视觉前缀 + 类型化决策头

```
                        ┌─ 后缀 q_1 + 候选集 C_1 ─▶ [Choice / Noul Head] ──▶ P(c | I, q_1)  (校准多选 / 布尔概率)
图像 / 屏幕 / 视频流     │
   ──▶ [视觉编码器] ──▶ [共享视觉前缀 KV] ─┼─ 后缀 q_2 (GUI 指令)   ─▶ [Patch Pointer + Offset] ▶ (x, y) 屏幕点击坐标
                        │
                        ├─ 后缀 q_3 (视频/具身)  ─▶ [Temporal / Action Head] ─▶ [t_start, t_end] / 动作候选能量
                        │
                        └─ 不确定性 / 风险超阈值 ─▶ 升级路由至 System-2 审慎推理 / 主动放大重看（LoopSeek / System Switch）
```

理解 `Vision-Jev` 家族的四个关键设计支点：

1. **运行时候选集条件化（Runtime Candidate Conditioning）**：不同于传统固定类别数的分类器，候选集 $\mathcal{C}$ 在推理时才动态给定，模型在单次前向中对任意给定的文本、区域或动作候选输出条件概率分布。
2. **共享视觉上下文并行与状态去重（Shared Visual Prefix & Compact Inference）**：高分辨率图像或多帧视频占据了绝大部分视觉 token；通过块对角后缀掩码与候选状态去重（如 `Visual Jev`、`FastJEV`、`ViDM`、`Flide`），多个独立决策后缀共享同一份视觉前缀而互不串扰。
3. **跨粒度类型化读出（Typed Readouts: Choice / Noul / Score / Pointer / Energy）**：从离散语义选项（`PixelJev`、`UniJev`、`OneJev`、`Valen`）延伸至二维屏幕块指针 + 亚块偏移（`GUI-JEV`、`PixelOne`）、一维视频时间跨度与主动响应（`VideoJev`、`BLIP-Live-Jev`）及具身动作能量适配（`JevVLA`）。
4. **快慢双系统解耦与协同路由（System-1 ↔ System-2 Routing）**：通过校准置信度门控将高频帧搜索、低层动作选择或异常检测留在 System-1，仅在模糊或长链组合状态升级至 System-2（如 `ScopeAct`、`LoopSeek`、`System Switch`）。

## 3. 六大方法与应用谱系

| 子方向 | 核心机制 | 代表工作与开源项目 | 典型应用场景 |
| :-- | :-- | :-- | :-- |
| **共享上下文图像与通用多模态快决策** | 共享视觉前缀编码 + 批量后缀掩码并行 + 跨模态概率校准（CORA 等）+ 推理引擎加速 | `Visual Jev`、`PixelJev`、`FastJEV`、`UniJev`、`ViDM`、`OneJev`、`Valen`、`Flide` | 同图多属性抽取、多模态重排序、高吞吐在线判别服务 |
| **GUI / 移动端高频执行与动作校验** | 视觉块指针 + 局部偏移精炼，或「VLM 低频规划 + Jev 高频执行/步级安全校验」双频解耦 | `GUI-JEV`、`PixelOne`、`ScopeAct` (`Jev-Mobile`)、`VLX-Decide`、`Jev-Vision` | 桌面/移动端 GUI 自动化、Computer-Use 动作接地与授权审计 |
| **视频 System-1 定位与主动流式交互** | 免自回归解码统一视频多选决策、时序片段定位、长视频 System-1 帧搜索与流式开口时机控制 | `VideoJev`、`BLIP-Live-Jev`、`LoopSeek`、`JEVQA` | 流式视频实时助手、长视频快检索慢问答、视频质量与异常判读 |
| **具身导航、空间智能与 VLA 策略** | 能量化候选动作适配、递归视觉记忆分层控制、注意力空间关系匹配与事件驱动验证 | `JevVLA`、`JEV-WAM`、`MemJev`、`RoboJev`、`NavJev`、`AgenticJevNav`、`MJev-Spatial` | 机器人操作成败判别、零样本视觉语言导航（VLN）、自动驾驶安全门控 |
| **医学影像、遥感与视觉取证专模** | 针对十亿像素病理切片、手术实时问答、超高分辨率遥感与伪造检测的单次前向校准决策 | `MedJev`、`SurgJev`、`SlideJev`、`OmniMed-Jev`、`GeoJeV`、`EO-Jev`、`FaceJev`、`ForensicJev` | 临床影像辅助诊断、全切片病理导航、遥感证据获取、图像篡改溯源 |
| **能力边界评测、偏置治理与单步生成** | 系统评测哪些多模态决策可交由 System-1，审计选项顺序/图文位置偏置与视觉扰动稳定性，拓展单步生成 | `S1Arena-MM`、`VisualDecision`、`OmniDecisionBench`、`HumanDec`、`DecisionRobust`、`Jeveration` | 重复噪声与视觉偏移解耦审计、免训练顺序去偏、单步全图生成与密集预测 |

## 4. 关键矛盾与评测准则（读论文时重点核查）

| 核心张力 | 常见陷阱 | 严谨评测要求 |
| :-- | :-- | :-- |
| **零采样方差 ≠ 视觉鲁棒性** | 确定性前向消除了重复采样噪声，但在亮度/裁剪/排版及选项顺序置换下仍可能翻转答案 | 同时报告**证据保持视觉扰动稳定性**（`VisualDecision`）与**选项/图文顺序不变性** |
| **准确率 ↔ 概率校准度** | Top-1 选对了，但输出的置信度虚高，导致下游风险门控与快慢级联路由失灵 | 解耦评估分类准确率与校准度（`UniJev`），报告 **ECE / Brier Score / Risk–Coverage 曲线** |
| **单次前向 ↔ 多跳组合瓶颈** | 需要多步算术、跨区域链式演绎或细粒度空间关系推理时，纯 System-1 容量存在明确天花板 | 明确界定 System-1 适用任务边界（`S1Arena-MM`）及向 System-2 升级的触发收益 |
| **均摊吞吐 ↔ 状态冗余** | 虽共享视觉前缀，但多候选评估若重复计算匹配历史仍会浪费算力 | 拆分汇报 **视觉前缀编码耗时**、**候选状态去重增益**（`FastJEV` / `Flide`）与单问端到端延迟 |

## 5. 🏛 奠基与必读

> 由 `scripts/seed_classics.py` 按 arXiv ID 校验后自动填充；ID 失效会自动剔除，不留死链。

<!-- table:start classics -->
| 日期 | 论文 | 作者 | 为什么必读 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2026-09-22 | **Visual Jev: Accurate and Efficient Decisions from Shared Visual Context** | Guanxu Yu, Yuhang Yao | Visual Jev 开山之作：单次共享视觉前缀编码 + 批量独立问题后缀掩码并行，直接从 LM Head 输出校准候选概率 | [📄 2609.25845](https://arxiv.org/abs/2609.25845) |
| 2026-09-24 | **From Text Decisions to Pixels: An Study of Jev-Style Visual Choice Model** | Xunlan Zhou, Xianliang Yang et al. | PixelJev：系统研究轻量开源多模态模型从原生像素直接输出运行时候选集校准概率的迁移机制与校准边界 | [📄 2609.29283](https://arxiv.org/abs/2609.29283) |
| 2026-09-24 | **ScopeAct: Scoping Decision Models for Reliable Multi-Step Execution in Mobile GUI Agents** | Linghua Zhang | Jev-Mobile / ScopeAct：高层 VLM 低频规划 + 轻量类型化视觉决策模型高频执行的双频移动端 GUI 智能体 | [📄 2609.30186](https://arxiv.org/abs/2609.30186) |
| 2026-10-08 | **FastJEV: Understanding Redundancy for Compact JEV Inference** | Jie Ma, Jie Gao et al. | FastJEV：深入剖析多模态候选直接评分中的推理状态冗余，实现紧凑高吞吐 JEV 推理加速 | [📄 2610.11379](https://arxiv.org/abs/2610.11379) |
| 2026-10-13 | **VideoJev: System One Model for Video Understanding and Interaction** | Yuhan Zhu, Xiangyu Zeng et al. | VideoJev：面向视频理解与交互的 System-1 模型，免自回归解码统一时序片段定位与多选问答并支持跨轮缓存复用 | [📄 2610.18615](https://arxiv.org/abs/2610.18615) |
| 2026-10-19 | **UniJev: Separating Accuracy from Calibration in Trimodal System One Decision Models** | Jianing Wang, Youwen Jian et al. | UniJev：在图文音三模态 System-1 决策模型中解耦分类准确率与概率校准度，构建跨模态统一快决策基线 | [📄 2610.25784](https://arxiv.org/abs/2610.25784) |
| 2026-10-26 | **JevVLA: Jev-Inspired Energy-Based Adaptation for Vision-Language-Action Policies** | Wei Wang, Wenqiao Zhang et al. | JevVLA：将 Jev 式能量化候选评分引入具身视觉–语言–动作（VLA）策略，统一离散候选选择与连续动作块适应 | [📄 2610.35010](https://arxiv.org/abs/2610.35010) |
| 2026-11-18 | **Jeveration: System One Models Now Generate** | Yuhe Liu, Qi Li et al. | Jeveration：探索 System-1 单次前向决策范式与高质量视觉生成的统一边界 | [📄 2611.24738](https://arxiv.org/abs/2611.24738) |
| 2026-11-22 | **S1Arena-MM: Which Multimodal Decisions Can Be Left to System 1?** | Lang Lin, Tianyu Chen et al. | S1Arena-MM：系统评测哪些多模态判别任务可安全交由 OneJev / Jev-Omni 等 System-1 模型独立完成 | [📄 2611.29773](https://arxiv.org/abs/2611.29773) |
| 2026-11-26 | **GUI-JEV: Grounded Action Selection for Fast GUI Automation** | Shuai Dong, Ziyue Wang et al. | GUI-JEV：基于共享视觉指针与块内偏移精炼的单次前向 GUI 动作选择架构，并构建 OSWorld-JEV 评测基准 | [📄 2611.35786](https://arxiv.org/abs/2611.35786) |
| 2026-12-04 | **BLIP-Live-Jev: Learning Jev-Style Response Decision Controller for Proactive Streaming Video Assistance** | Kanchana Ranasinghe, Artemis Panagopoulou et al. | BLIP-Live-Jev：面向主动流式视频助手的 Jev 式实时响应时机与交互决策控制器 | [📄 2612.07612](https://arxiv.org/abs/2612.07612) |
| 2026-12-09 | **VisualDecision: Stability of Visual Decision Models** | Jingqi Tian, Zixiang Xu et al. | VisualDecision：在 5,561 个证据保持视觉变换下解耦重复采样噪声与视觉偏移敏感度的视觉决策模型稳定性基准 | [📄 2612.14465](https://arxiv.org/abs/2612.14465) |
<!-- table:end classics -->

## 6. 📄 自动跟踪的最新论文

<!-- table:start papers -->
| 日期 | 论文 | 作者 | 核心贡献 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2026-11-18 | **Piccolo-1.5: Multimodal Decision Models through Data-Driven Recursive Self-Improvement** | Zhenqing Ling, Qirui Jiao et al. | Building on Piccolo 1.0, we present Piccolo-1.5, a family of 4B, 9B… | [📄 2611.24651](https://arxiv.org/abs/2611.24651) `cs.CL` |
| 2026-12-30 | **SingVL-S1: Unified Multimodal Decision Models with Efficient Shared-Prefix Parallel Inference** | SingVL Team | While large multimodal models excel at open-ended generation and reasoning… | [📄 2612.47735](https://arxiv.org/abs/2612.47735) `cs.AI` |
| 2026-12-28 | **Blue-Decide-2B: A Single-Pass Decision Model for Multi-Question Warehouse CCTV Monitoring** | Sahil Chachra, Akash James et al. | Warehouse video monitoring can be cast as a fixed checklist of yes/no questions asked about eve… | [📄 2612.44581](https://arxiv.org/abs/2612.44581) `cs.CV` |
| 2026-12-25 | **APUS-Reflex4-10M: A Unified Foundation Architecture for Zero-CoT Multimodal Decision Modeling at 10M-Token Scale** | Yipeng Cheng, Chuanqi Zhu et al. | Autonomous agents face three structural barriers under monolithic serving: (i) generation-decis… | [📄 2612.41873](https://arxiv.org/abs/2612.41873) `cs.AI` |
| 2026-12-16 | **DecOne: Fine-Tuning a Small Multimodal Decision Model for Legal-Action Robot Choices and Calibrated Escalation** | Ashish Bhardwaj, Mithun Mukherjee et al. | A robot's tactical layer repeatedly faces the same small question: given one camera frame… | [📄 2612.26237](https://arxiv.org/abs/2612.26237) `cs.HC` |
| 2026-12-16 | **JevAgent: Bringing Decision Models into Agent Systems** | Tao Zhang, Ziqi Zhang et al. | Existing agent systems typically make decisions in a System 2-like manner… | [📄 2612.26255](https://arxiv.org/abs/2612.26255) `cs.CV` [💻](https://github.com/taoszhang/JevAgent) |
| 2026-12-14 | **SurgJev: System One Surgical VQA Model with Intermediate-Layer Ensembling** | Shyam Nandan Rai, Francesco Di Salvo et al. | Vision-language models (VLMs) enable question answering about surgical scenes… | [📄 2612.23356](https://arxiv.org/abs/2612.23356) `cs.CV` |
| 2026-12-12 | **Valen-Decision-1.5 Technical Report** | Valen-Team | Valen-Decision-1.5 is an open family of five fast… | [📄 2612.19976](https://arxiv.org/abs/2612.19976) `cs.CV` [💻](https://github.com/Valen-Team/Valen) |
| 2026-12-10 | **Cheap to Adapt, Easy to Attack: Shared Adversarial Vulnerabilities Across Typed Decision Models** | Tao Han, Haiyan Yin et al. | Typed decision models are cheap to build: developers quickly adapt a few public backbone checkp… | [📄 2612.16507](https://arxiv.org/abs/2612.16507) `cs.CR` [💻](https://github.com/Tauhmax/Sibling-Attack) |
| 2026-12-09 | **VisualDecision: Stability of Visual Decision Models** | Jingqi Tian, Zixiang Xu et al. | Visual decision models are increasingly deployed to make discrete… | [📄 2612.14465](https://arxiv.org/abs/2612.14465) `cs.CV` |
| 2026-12-08 | **YoJo: Low-Cost Verification and Correction of Road Map Attributes from Driving Video** | Tiago Caldeira, Majid Khonji et al. | Open road maps often lack the attributes that drivers and route planners rely on… | [📄 2612.13112](https://arxiv.org/abs/2612.13112) `cs.AI` |
| 2026-12-07 | **VLX-Decide: A System One Model for Multimodal Agents across Digital and Physical Environments** | Tiancheng Zhao, Peng Liu et al. | Multimodal agents operating in digital and physical environments must repeatedly choose among a… | [📄 2612.11416](https://arxiv.org/abs/2612.11416) `cs.CL` [💻](https://github.com/om-ai-lab/VLX-Decide) |
| 2026-12-07 | **AnyContrast: Representing Anything with General-Purpose Contrastive Supervision** | Xuanming Cui, Shlok Kumar Mishra et al. | Recent Universal Multimodal Embedding (UME) models have extended representation learning to div… | [📄 2612.11604](https://arxiv.org/abs/2612.11604) `cs.AI` |
| 2026-12-06 | **Can Decision Models Authorize Actions Safely When Visual Relations Change?** | Yaoshuai Ma, Jingxiang Meng et al. | Decision models providing low-cost structured judgments are increasingly important while author… | [📄 2612.10068](https://arxiv.org/abs/2612.10068) `cs.AI` |
| 2026-12-05 | **JEV-WAM: In-Context Learning from Human Ego Demonstrations** | Wenzhen Li, Weitao Ma et al. | Humans can teach a manipulation task by showing it once… | [📄 2612.09104](https://arxiv.org/abs/2612.09104) `cs.RO` [💻](https://github.com/primorLee/JEV-WAM) |
| 2026-12-05 | **TRACE-J: Task-State Revision with Action-Conditioned Experience for Vision-and-Language Navigation** | Haodong Lu, Zejian Kang et al. | Vision-and-language navigation (VLN) requires agents to follow language instructions in unknown… | [📄 2612.08977](https://arxiv.org/abs/2612.08977) `cs.RO` |
| 2026-12-04 | **BLIP-Live-Jev: Learning Jev-Style Response Decision Controller for Proactive Streaming Video Assistance** | Kanchana Ranasinghe, Artemis Panagopoulou et al. | Proactive streaming video assistants must repeatedly decide when to speak… | [📄 2612.07612](https://arxiv.org/abs/2612.07612) `cs.CV` [💻](https://github.com/SalesforceAIResearch/BLIPLiveJev) |
| 2026-12-04 | **Many Decisions, One Interface: Evaluating and Adapting Multimodal Decision Models for Industrial Classification** | Zhengxiang Wang, Shitai Chen et al. | Decision models offer a general-purpose, unified interface for answering natural-language class… | [📄 2612.08250](https://arxiv.org/abs/2612.08250) `cs.LG` |
| 2026-12-03 | **MedDM-Bench: Multimodal Evaluation of Decision Models in Medicine** | Yunhao Bai, Zhongwei Qiu et al. | Decision models map inputs and predefined options directly to probabilities in a single pass… | [📄 2612.05872](https://arxiv.org/abs/2612.05872) `cs.CV` |
| 2026-12-03 | **Cutivis: Multimodal Decision Making for Dermatological Disease Recognition and Diagnostic Support** | Shuming Jiang, Hao Xie et al. | Skin diseases are common, and patients often assess skin lesions themselves before deciding whe… | [📄 2612.05874](https://arxiv.org/abs/2612.05874) `cs.CV` |
| 2026-12-02 | **Beyond Decodability: Visual-JEV for Auditing Frozen Multimodal Decisions** | Zhijie Zhu, Youshan Zhang | Visual-JEV is a framework for transferring external visual representations into frozen decision… | [📄 2612.03252](https://arxiv.org/abs/2612.03252) `cs.CV` |
| 2026-12-01 | **LATCH-VLA: Binding Historical Events to Closed-Loop Robot Actions** | Yi An, Ziling Zhang et al. | Memory-dependent manipulation requires both identifying what happened in a video and using that… | [📄 2612.01416](https://arxiv.org/abs/2612.01416) `cs.RO` |
| 2026-11-30 | **HumanDec: Are System One Decision Models Better Predictors of Human Visual Choices?** | Dengzhe Hou | Adapting pretrained visual models to human behavior requires choosing an initialization and sup… | [📄 2611.41675](https://arxiv.org/abs/2611.41675) `cs.CV` |
| 2026-11-30 | **ForensicJev: Adapting Jev-style decision models for image forgery detection and source attribution** | Yaqi Li, Yabin Wang et al. | ForensicJev, the first Jev-style framework to unify image forgery detection and source attribut… | [📄 2611.41318](https://arxiv.org/abs/2611.41318) `cs.CV` |
| 2026-11-30 | **Executable Decision Circuits of Multimodal Large Language Models** | Hikaru Shijo, Yutaka Yoshihama et al. | Multimodal large language models (MLLMs) typically execute their full computation even for disc… | [📄 2611.40389](https://arxiv.org/abs/2611.40389) `cs.CV` |
| 2026-11-30 | **OLED: Online Latent Exception Detector via Semantic Rules and Jev for Embodied Tasks** | Xueliang Sun, Ziyi Liu et al. | Failures in embodied task execution often originate from exceptions that occur in earlier steps… | [📄 2611.40847](https://arxiv.org/abs/2611.40847) `cs.RO` |
| 2026-11-30 | **BiArbiter: Anchored One-Pass Bidirectional Multimodal Scoring for Unified Routing, Verification, and Decision-Making** | Haoyue Peng, Yuan Liu et al. | Knowledge-based pipelines rely on four coupled decision primitives--checker routing… | [📄 2611.40421](https://arxiv.org/abs/2611.40421) `cs.AI` |
| 2026-11-28 | **Small Vision-Language Models Are Fast Self-Checking Pointing Decision Models** | Geewook Kim | Robots, drones and web agents act by pointing, yet vision-language models (VLMs) point by gener… | [📄 2611.38866](https://arxiv.org/abs/2611.38866) `cs.CV` [💻](https://github.com/naver-ai/ReadPoint) |
| 2026-11-28 | **BeliefNav: Deferred-Commitment Beliefs with a Structured Decision Model for Recoverable Vision-and-Language Navigation** | Shenyan Guo, Yuming Huang et al. | An agent can see an instructed doorway before it reaches the correct turn… | [📄 2611.38857](https://arxiv.org/abs/2611.38857) `cs.RO` |
| 2026-11-27 | **LightDecision-1: An Open-Vocabulary Probabilistic Multimodal Decision Model** | LightDecision-1 Team, : et al. | A visual agent acts on what it sees, and needs to observe at each step to make fast and scene-g… | [📄 2611.37375](https://arxiv.org/abs/2611.37375) `cs.LG` |
| 2026-11-26 | **GUI-JEV: Grounded Action Selection for Fast GUI Automation** | Shuai Dong, Ziyue Wang et al. | Everyday type-free workflows, such as organizing files and adjusting settings… | [📄 2611.35786](https://arxiv.org/abs/2611.35786) `cs.CV` |
| 2026-11-26 | **MemJev: Training Jev for Hierarchical Action Policy with Recurrent Visual Memory** | Jangho Park, Beomsu Kim et al. | History-dependent embodied tasks require robots to remember past observations when choosing the… | [📄 2611.35688](https://arxiv.org/abs/2611.35688) `cs.AI` |
| 2026-11-24 | **ViDM: Efficient and Order-Robust Parallel Visual Decision Making** | Xudong Tan, Peng Ye et al. | Visual decision-making demands accurate judgments and timely responses… | [📄 2611.32461](https://arxiv.org/abs/2611.32461) `cs.CV` |
| 2026-11-24 | **Searching Ultra-Long Videos with Decision Models** | Ce Zhang, Baiqi Li et al. | Understanding ultra-long videos requires retrieving sparse… | [📄 2611.33368](https://arxiv.org/abs/2611.33368) `cs.CV` |
| 2026-11-24 | **Clinical3D-Bench: Evaluating and Improving Spatial Intelligence of Multimodal LLMs in Hospital Environments** | Yang Bai, Yingzhi Xia et al. | Spatial reasoning in hospitals requires tracking look-alike equipment… | [📄 2611.32094](https://arxiv.org/abs/2611.32094) `cs.CV` |
| 2026-11-23 | **When "A or B" Is Less Likely than A: Coherent Probabilities for Vision Decision Models** | Seongrae Noh, SeongEun Hong et al. | Vision decision models answer a multiple-choice question about an image with one probability pe… | [📄 2611.30096](https://arxiv.org/abs/2611.30096) `cs.CV` |
| 2026-11-23 | **PixelOne: From Options to Pixels in a Single Forward for GUI Grounding** | Kanghui Tian, Shuai Dong et al. | GUI grounding requires precise clicks at low latency… | [📄 2611.30235](https://arxiv.org/abs/2611.30235) `cs.CV` |
| 2026-11-22 | **S1Arena-MM: Which Multimodal Decisions Can Be Left to System 1?** | Lang Lin, Tianyu Chen et al. | Perception systems often make discrete decisions: flag a hateful meme… | [📄 2611.29773](https://arxiv.org/abs/2611.29773) `cs.CV` |
| 2026-11-21 | **OmniDecisionBench: Evaluating and Benchmarking the Multimodal Jev-Style System One Decision Models** | Tianxiang Gao, Jinzhe Li et al. | Multimodal System One models answer visual tasks with typed decisions and native probabilities… | [📄 2611.28924](https://arxiv.org/abs/2611.28924) `cs.AI` |
| 2026-11-21 | **LoopSeek: Decoupling System One Search from System Two Answering for Long Video Understanding** | Chengzhong Wang, Lang Lin et al. | Long video question answering requires finding relevant evidence before reasoning over it… | [📄 2611.28635](https://arxiv.org/abs/2611.28635) `cs.CV` |
| 2026-11-21 | **Option Order and Labels in Jev-Style Visual Decisions: What Training-Free Debiasing Transfers from Text to Vision** | Youzhi Zhang | Jev-style decision models (typed system-1 interfaces) read a choice from one prefill and requir… | [📄 2611.37999](https://arxiv.org/abs/2611.37999) `cs.CV` |
| 2026-11-21 | **JevNavAgent: A Single-Forward Visual Navigation Agent with Trajectory-Level RL for Gigapixel Pathology** | Yonghuang Wu, Zhenyang Liang et al. | Gigapixel whole-slide images (WSIs) exceed single-pass vision-language model (VLM) capacity at… | [📄 2611.28766](https://arxiv.org/abs/2611.28766) `cs.CV` |
| 2026-11-21 | **Where the Image Sits: Vision-Text Order Bias in Jev** | Youzhi Zhang | Jev-style system-1 decision models read a choice from a single prefill… | [📄 2611.28535](https://arxiv.org/abs/2611.28535) `cs.CV` |
| 2026-11-19 | **VisualJevBench: A Benchmark and Black-Box Attacks for Visual Typed Decision Models** | Li Zeng, Yeqi Zeng et al. | Typed decision models (TDMs) return structured decisions instead of generating free-text respon… | [📄 2611.25435](https://arxiv.org/abs/2611.25435) `cs.CR` |
| 2026-11-19 | **MM-SystemOneBias: Evaluating Bias in Multimodal Jev-Style System One Decision Models** | Jinzhe Li, Qi Wang et al. | Reliable multimodal decision models must preserve semantic decisions across presentation change… | [📄 2611.26557](https://arxiv.org/abs/2611.26557) `cs.AI` |
| 2026-11-18 | **Jeveration: System One Models Now Generate** | Yuhe Liu, Qi Li et al. | System One models such as Jev return decisions through fast, parallel prediction… | [📄 2611.24738](https://arxiv.org/abs/2611.24738) `cs.CV` |
| 2026-11-18 | **Fast closed-loop STEM navigation using vision-language models with typed decisions** | Shuichiro Ozawa, Izumi Takahara et al. | Closed-loop scanning transmission electron microscopy (STEM)… | [📄 2611.23698](https://arxiv.org/abs/2611.23698) `cond-mat.mtrl-sci` |
| 2026-11-17 | **SlideJev: Order-Stable and Tissue-Grounded Jev Decisions for Whole-Slide Pathology** | Lei Wu, Jiashuai Liu et al. | Whole-slide visual question answering (VQA) offers a natural-language interface to pathology… | [📄 2611.22879](https://arxiv.org/abs/2611.22879) `cs.CV` |
| 2026-11-16 | **MedJev: A System One Vision-Language Decision Model for Fast and Effective Medical Image Understanding** | Fan Zhang, Hao Wu et al. | Medical image understanding with vision-language models (VLMs) typically relies on autoregressi… | [📄 2611.20992](https://arxiv.org/abs/2611.20992) `cs.CV` |
| 2026-11-16 | **FaceJev: Direct Visual Decisions for Face Forgery Detection** | Siran Peng, Tianshuo Zhang et al. | Face forgery detection methods often perform well on seen manipulations but generalize poorly t… | [📄 2611.21604](https://arxiv.org/abs/2611.21604) `cs.CV` |
| 2026-11-16 | **Deciding Without Pointing: A Case Study of Whether a Decision Model Localizes the Anomalies It Detects** | Hsiang-Hung Lee | Decision models can answer a typed question about an image with a probability per option… | [📄 2611.21995](https://arxiv.org/abs/2611.21995) `cs.CV` |
| 2026-11-15 | **AgenticJevNav: Agentic Object Search and Navigation via Event-Driven Verification** | Shuning Zhang, Shuli Zhang et al. | Agentic navigation must maintain goals and adapt actions from incomplete evidence despite execu… | [📄 2611.19912](https://arxiv.org/abs/2611.19912) `cs.RO` |
| 2026-11-08 | **NuJEV: Structured Visual Judgments for Consistent Nuclei Quantification** | Yonghuang Wu, Pengfei Wang et al. | Nuclear quantification requires locating and typing nuclei, beyond generating a count… | [📄 2611.11359](https://arxiv.org/abs/2611.11359) `cs.CV` |
| 2026-11-06 | **GeoJeV: Unified Spatial Probability for Training-Free Efficient Evidence Acquisition in Ultra-High-Resolution Remote Sensing** | Xinyi Niu, Lingfeng Chen et al. | Ultra-high-resolution (UHR) remote sensing imagery provides rich spatial details but poses chal… | [📄 2611.08879](https://arxiv.org/abs/2611.08879) `cs.CV` |
| 2026-11-03 | **Jev with Foresight: Safe Language-Guided Autonomous Driving via a Language World Model** | Yansong Qu, Jiancong Chen et al. | Large language models understand passengers' driving commands… | [📄 2611.05448](https://arxiv.org/abs/2611.05448) `cs.RO` |
| 2026-11-02 | **EO-Jev: Decision Model for Earth Observation** | Mohamed Atef Abouelhadid, Diaa Addeen Abuhani et al. | Earth observation (EO) workflows require selecting among known outcomes… | [📄 2611.03371](https://arxiv.org/abs/2611.03371) `cs.CV` |
| 2026-11-02 | **VerdictAD: Few-Shot Anomaly Detection via Decision-Guided Refinement** | Shangquan Sun, Wenjun Luo et al. | Few-shot visual anomaly detection has recently been addressed by measuring feature differences… | [📄 2611.02654](https://arxiv.org/abs/2611.02654) `cs.CV` |
| 2026-11-02 | **Every Pixel Is an Option: A System One Model for Medical Ultrasound Biometry** | Moein Heidari, Junbo Rao et al. | **Purpose:** Ultrasound biometry is widely used across various clinical applications… | [📄 2611.03360](https://arxiv.org/abs/2611.03360) `cs.CV` |
| 2026-11-01 | **EarthJev: Calibrated, Non-Generative Answers to Natural-Language Questions about Sentinel-2 Land Cover** | Domenico Benfenati, Antonio Maria Rinaldi et al. | Vision-language models for remote sensing answer questions about satellite images by generating… | [📄 2611.02096](https://arxiv.org/abs/2611.02096) `cs.CV` |
| 2026-11-01 | **Zero-shot evaluation of open vision-language models as System 1 decision models on radiology tasks** | Bradley J Erickson, Sara Salehi | Purpose: To compare two multimodal System 1 decision models (Clef 27B… | [📄 2611.01631](https://arxiv.org/abs/2611.01631) `cs.CV` |
| 2026-10-30 | **Beyond CLIP: Calibrated (Few-Shot) Defect Detection With System One Decision Models** | Fadel M. Megahed, Ying-Ju Chen | Cameras and vision sensors are widely used for product and process inspection in manufacturing… | [📄 2610.41199](https://arxiv.org/abs/2610.41199) `cs.CV` |
| 2026-10-26 | **JevVLA: Jev-Inspired Energy-Based Adaptation for Vision-Language-Action Policies** | Wei Wang, Wenqiao Zhang et al. | Vision-language-action (VLA) policies can select among discrete candidates for pick-and-place m… | [📄 2610.35010](https://arxiv.org/abs/2610.35010) `cs.RO` |
| 2026-10-24 | **RoboJev: An Open Vision-Language Judge for Robot Success Detection** | Josef Liyanjun Chen | Many robot manipulation videos do not indicate whether the task was successfully completed… | [📄 2610.33718](https://arxiv.org/abs/2610.33718) `cs.RO` |
| 2026-10-24 | **Seeing the Options: What Should a Visual Candidate See?** | Fengxin Li | Agents often choose among candidates that are images: elements of a screenshot… | [📄 2610.33702](https://arxiv.org/abs/2610.33702) `cs.AI` |
| 2026-10-23 | **EditJev: System One Routing for Image Editing Models** | Zhile Guan, Xu Jiang et al. | Instruction-based image editing models exhibit pronounced sample-specific performance variation… | [📄 2610.32635](https://arxiv.org/abs/2610.32635) `cs.CV` |
| 2026-10-20 | **Multimodal Reranking Is a System One Decision** | Zhuchenyang Liu, Yao Zhang et al. | Multimodal rerankers are usually dedicated models: a vision-language model (VLM) is trained on… | [📄 2610.28435](https://arxiv.org/abs/2610.28435) `cs.IR` |
| 2026-10-19 | **UniJev: Separating Accuracy from Calibration in Trimodal System One Decision Models** | Jianing Wang, Youwen Jian et al. | System One models produce probabilistic judgments that software can consume directly… | [📄 2610.25784](https://arxiv.org/abs/2610.25784) `cs.CV` |
| 2026-10-16 | **Jarvis: Coordination Deserves a Brain of Its Own in Agentic Interactive Models** | Yuxiang Wang, Shengbo Cai et al. | Interactive models increasingly hand complex reasoning and tool use to a slow brain in the back… | [📄 2610.23804](https://arxiv.org/abs/2610.23804) `cs.SD` |
| 2026-10-15 | **Intern-Decision: Efficient Multimodal Decision Making with Autoregressive Masked Language Modeling** | Tong Zhu, Zhe Xu et al. | Interactive agents repeatedly choose among a finite set of actions, labels… | [📄 2610.22131](https://arxiv.org/abs/2610.22131) `cs.CL` |
| 2026-10-15 | **MJev-Spatial: System One Spatial Intelligence via Native Attention Matching** | Luozheng Qin, Yuhan Zhu et al. | Spatial intelligence lets an agent perceive and act in the physical world… | [📄 2610.22276](https://arxiv.org/abs/2610.22276) `cs.CV` |
| 2026-10-13 | **VideoJev: System One Model for Video Understanding and Interaction** | Yuhan Zhu, Xiangyu Zeng et al. | Visual agents must turn video observations into timely decisions to track progress and choose w… | [📄 2610.18615](https://arxiv.org/abs/2610.18615) `cs.CV` |
| 2026-10-13 | **DecisionRobust: Benchmarking Robustness for JEV Style Decision Models Across Text and Vision** | Yifan Lan, Zhongye Liu et al. | Emerging decision models such as JEV provide typed interfaces that map task instructions and ob… | [📄 2610.19118](https://arxiv.org/abs/2610.19118) `cs.CL` |
| 2026-10-12 | **Proactive Physical AI through Continuous Observation and Timely Intervention** | Zhenhua Yang, Jiafeng Liang et al. | Physical AI is commonly formulated around an explicitly specified task: given a goal or instruc… | [📄 2610.16967](https://arxiv.org/abs/2610.16967) `cs.CV` |
| 2026-10-11 | **RSAJEV: Training-Free Abstaining Prototype Memory for Eliminating Silent Hallucination in JEV-Based Remote Sensing Classification** | Man Chen, Antai Chen et al. | Scene classification of remote sensing imagery with multimodal large language models (MLLMs) is… | [📄 2610.15742](https://arxiv.org/abs/2610.15742) `cs.CV` |
| 2026-10-10 | **Fast Decisions Like Jev: Dissecting System One Modeling for Multimodal Medical Reasoning** | Raza Imam, Dwarikanath Mahapatra et al. | Many medical decisions are naturally bounded: selecting among diagnostic alternatives… | [📄 2612.23041](https://arxiv.org/abs/2612.23041) `cs.AI` |
| 2026-10-09 | **Can Multimodal Decision Models Classify Breast Ultrasound Images? Benchmarking CLEF and CLEF-Flash Across Prompts and Datasets** | Tran Cao Minh, Hai Tran et al. | Multimodal decision models return probabilities over predefined alternatives… | [📄 2610.13675](https://arxiv.org/abs/2610.13675) `eess.IV` |
| 2026-10-08 | **FastJEV: Understanding Redundancy for Compact JEV Inference** | Jie Ma, Jie Gao et al. | JEV models make multimodal decisions by directly scoring candidates… | [📄 2610.11379](https://arxiv.org/abs/2610.11379) `cs.CV` |
| 2026-10-08 | **MetaEncoder: Exploring the Limit of Bi-Encoders for Multimodal System One Decision Making with Natural Language Interface** | Jianpeng Cheng, Guangyu Sun et al. | System One models prioritize fast, low-latency decision-making and calibrated probability distr… | [📄 2610.11316](https://arxiv.org/abs/2610.11316) `cs.CL` |
| 2026-10-07 | **Visual Jev Rewards: Reference-Bound Verification for Multi-Subject Image Generation** | Baoteng Li, Wenzhuo Wu et al. | Multi-subject image generation requires rewards that verify whether requested attributes… | [📄 2610.09328](https://arxiv.org/abs/2610.09328) `cs.CV` |
| 2026-10-07 | **System Switch: When Should a Fast Decision Model Stop and Think?** | Gian Luca Bailo | Dual-process agents pair a fast policy with a slow deliberative model… | [📄 2610.09683](https://arxiv.org/abs/2610.09683) `cs.AI` |
| 2026-10-01 | **LLM-as-Jev: LLMs Are Already Jev-Style Decision Models -- When and How to Fine-Tune Them** | Yinheng Li, Justin Wagle | Jev-style decision models have gained surging traction by making decision-making dramatically f… | [📄 2610.02076](https://arxiv.org/abs/2610.02076) `cs.CL` |
| 2026-09-30 | **OmniMed-Jev: Calibrating LVLM Confidence for Trustworthy Medical Multimodal Decisions via System One** | Luyao Tang, Cheng Chen | Medical models are judged not only on correctness… | [📄 2610.00381](https://arxiv.org/abs/2610.00381) `cs.LG` |
| 2026-09-28 | **Decision Readouts for Text-Mediated Video Anomaly Detection: An Exploratory Evaluation of Jev and Qwen** | Xukui Qin, Youting Wang et al. | How much does the decision readout matter when video-derived textual evidence is held fixed? We… | [📄 2609.34180](https://arxiv.org/abs/2609.34180) `cs.AI` |
| 2026-09-28 | **NavJev: Efficient Vision-Language Navigation via Action-Centric Visual Compression and Discriminative Action-Semantic Memory** | Kai Sheng, Liuyi Wang et al. | Recent zero-shot Vision-and-Language Navigation (VLN) methods increasingly rely on multimodal l… | [📄 2609.34969](https://arxiv.org/abs/2609.34969) `cs.RO` |
| 2026-09-27 | **JET: Justification Evaluation in Transformer** | Shenghao Ding | JET uses pretrained language and vision-language models to select among a finite set of answers… | [📄 2609.33874](https://arxiv.org/abs/2609.33874) `cs.LG` |
| 2026-09-24 | **From Text Decisions to Pixels: An Study of Jev-Style Visual Choice Model** | Xunlan Zhou, Xianliang Yang et al. | Visual software often needs a decision over supplied alternatives rather than a generated expla… | [📄 2609.29283](https://arxiv.org/abs/2609.29283) `cs.AI` |
| 2026-09-24 | **ScopeAct: Scoping Decision Models for Reliable Multi-Step Execution in Mobile GUI Agents** | Linghua Zhang | Vision-language models (VLMs) enable mobile GUI agents to execute complex tasks… | [📄 2609.30186](https://arxiv.org/abs/2609.30186) `cs.AI` |
| 2026-09-22 | **Visual Jev: Accurate and Efficient Decisions from Shared Visual Context** | Guanxu Yu, Yuhang Yao | Applications increasingly ask multiple closed-choice questions about the same image… | [📄 2609.25845](https://arxiv.org/abs/2609.25845) `cs.CV` |
| 2026-09-21 | **JEVQA - Video Quality from Metadata, Bitstream, and Pixel Features with a General-Purpose Decision Model** | Werner Robitza | Instrumental quality models for video quality prediction are usually trained for a fixed set of… | [📄 2609.24395](https://arxiv.org/abs/2609.24395) `eess.IV` |
<!-- table:end papers -->

## 7. 开放问题

- **原生多模态校准损失与候选集置换不变性**：如何在运行时候选数量动态变化、选项措辞改写、图文交错位置变化时保持严格的概率校准与置换不变性？
- **主动感知（Active Zoom/Crop）与 Vision-Jev 的闭环融合**：能否让轻量 `Vision-Jev` 空间指针头直接充当 `Agentic Vision` 的零解码注视点选择器（如 `GeoJeV` / `JevNavAgent`），以毫秒级延迟驱动超高分辨率局部放大？
- **从离散候选评分到连续具身动作流（VLA & World Models）**：类型化能量决策头（`JevVLA` / `JEV-WAM`）与 `VR-JEPA` / `GUI-JEPA` 式预测潜表征如何深度融合，为高频机器人闭环控制提供带校准不确定度的实时策略？

---

[← 视觉推理效率](efficient-visual-reasoning.md) · [📄 配套论文 (arXiv:2612.20089)](https://arxiv.org/abs/2612.20089) · [返回总览](../README.md)
