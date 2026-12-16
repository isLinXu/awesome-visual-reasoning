# 🎯 Vision-Jev · 系统 1 视觉决策模型

> 一句话：**跳过逐词自回归解码，在共享视觉上下文上一次前向直接输出校准后的类型化视觉决策。**
> 将 Jev 式「系统 1（System-1）类型化快决策」拓展至原生像素、GUI 交互与视频流——不生成冗长自由文本，而是直接输出运行时候选集上的校准概率、布尔判定、标量评分或空间/时序指针，并通过误差预算门控与 System-2 审慎推理无缝衔接。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/spark-vision-jev-dark.svg">
  <img src="../assets/spark-vision-jev-light.svg" alt="Vision-Jev 近 12 周论文发布趋势">
</picture>

[← 视觉推理效率](efficient-visual-reasoning.md) · [📄 配套论文 (arXiv:2612.20089)](https://arxiv.org/abs/2612.20089) · [返回总览](../README.md)

> [!TIP]
> **与统一决策论框架的理论衔接（[arXiv:2612.20089](https://arxiv.org/abs/2612.20089) · Sections 2 & 8）**：在算力受限主动感知推断目标 $\mathcal{J}(\theta; \boldsymbol{\lambda})$ 与三维推理账本 $(B_{\mathrm{vis}}^{(k)}, T_k, K)$ 下，`Vision-Jev` 对应**纯预填充快决策极值点（$T_k = 0$，Prefill-Only Typed Readout）**——当单帧/多帧视觉表征已具备充足判别证据时，直接以校准决策头读出后验分布，既彻底规避固定感知下的自回归过度思考（*Lemma 8.1*），又可作为高频子执行器或步级验证器与低频 System-2 规划模型组成双模态协同系统。

---

## 1. 为什么会有这条新赛道

在真实多模态部署（GUI 逐步点击验证、密集候选属性抽取、流式视频片段定位、批量视觉审核）中，超过半数的高频子任务本质上是**受控空间内的判别/选择决策**，而非开放式文本创作：

| 瓶颈维度 | 传统自回归 VLM（Text-Decode 路线） | Vision-Jev（System-1 类型化直出路线） |
| :-- | :-- | :-- |
| **解码延迟与方差** | 即使只需选一个候选或点击一个控件，也要逐 token 自回归生成推理链与格式字符串 | **单次前向（Prefill-Only，$T_{\mathrm{decode}}=0$）**直接从决策头读出结果，延迟降低数倍至数十倍 |
| **同图多问复用** | 同一张图/视频面对 $M$ 个结构化子问题时，常重复编码或串行排队解码 | **共享视觉前缀 KV-Cache** + 掩码隔离的批量问题后缀并行评分，一次编码回答整批决策 |
| **概率校准与确定性** | 采样温度与自由格式解析导致重复采样方差，且 token 似然受词表长度偏置影响 | 针对**运行时动态候选集**直接输出归一化校准分布（ECE / Brier 可直接度量与设阈值） |
| **快慢系统分工** | 重型 VLM 既当高层规划器又干底层高频点击/核验，成本与幻觉同步放大 | **System-2 管全局规划/难例思考，Vision-Jev 管高频接地执行与置信度门控** |

## 2. 核心架构解剖：共享视觉前缀 + 类型化决策头

```
                        ┌─ 后缀 q_1 + 候选集 C_1 ─▶ [Choice / Noul Head] ──▶ P(c | I, q_1)  (校准多选 / 布尔概率)
图像 / 屏幕 / 视频流     │
   ──▶ [视觉编码器] ──▶ [共享视觉前缀 KV] ─┼─ 后缀 q_2 (GUI 指令)   ─▶ [Patch Pointer + Offset] ▶ (x, y) 屏幕点击坐标
                        │
                        ├─ 后缀 q_3 (视频事件)   ─▶ [Temporal Span Head]   ──▶ [t_start, t_end] 时序片段
                        │
                        └─ 不确定性 / 误差预算超阈值 ──▶ 触发 ThinkJev 自适应 System-2 隐式/显式思考预算
```

理解 `Vision-Jev` 家族的四个关键设计支点：

1. **运行时候选集条件化（Runtime Candidate Conditioning）**：不同于传统固定类别数的分类器，候选集 $\mathcal{C}$ 在推理时才动态给定，模型在单次前向中对任意给定的文本/动作/区域候选输出条件概率分布。
2. **共享视觉上下文并行（Shared Visual Prefix Masking）**：高分辨率图像或多帧视频占据了绝大部分视觉 token；通过块对角后缀注意力掩码，多个独立决策后缀共享同一份视觉前缀表示而互不串扰。
3. **跨粒度类型化读出（Typed Readouts: Choice / Noul / Score / Pointer）**：从离散语义选项（`Visual Jev`、`PixelJev`）一路延伸至二维屏幕块指针 + 亚块偏移（`GUI-JEV`）与一维视频时间跨度指针（`VideoJev`）。
4. **单模型快慢自适应桥接（Budget-Gated System-1 ↔ System-2）**：以 `ThinkJev` 为代表，在同一模型内统一零思考直出与按误差预算按需分配思考计算量，无需维护两套异构权重。

## 3. 方法谱系

| 子方向 | 核心机制 | 代表工作 | 典型应用场景 |
| :-- | :-- | :-- | :-- |
| **共享上下文图像快决策** | 共享视觉前缀编码 + 批量后缀掩码并行 + LM Head 校准候选概率直出 | `Visual Jev`、`PixelJev` | 同图多属性抽取、密集视觉问答、细粒度候选排序 |
| **GUI / 移动端高频执行与校验** | 视觉块指针 + 局部偏移精炼，或「VLM 规划 + 轻量 Jev 执行/步级校验」双频解耦 | `GUI-JEV`、`Jev-Mobile` (`ScopeAct`)、`Jev-Vision` | 桌面/移动端 GUI 自动化、Computer-Use 动作接地与安全校验 |
| **视频 System-1 理解与交互** | 免自回归解码统一视频多选决策与时序片段定位，支持跨轮视觉缓存复用 | `VideoJev` | 流式视频交互检索、时序事件定位、低延迟长视频多轮问答 |
| **快慢预算统一与稳定性审计** | 误差预算门控的单模型快慢路由；受控视觉扰动下的决策稳定性基准 | `ThinkJev`、`Jeveration`、`VisualDecision` | 风险敏感型在线服务路由、受控生成扩展、决策鲁棒性审计 |

## 4. 关键矛盾与评测准则（读论文时重点核查）

| 核心张力 | 常见陷阱 | 严谨评测要求 |
| :-- | :-- | :-- |
| **零采样方差 ≠ 视觉鲁棒性** | 确定性前向消除了重复采样噪声，但在亮度/裁剪/排版等证据保持变换下仍可能翻转答案 | 区分**重复运行一致性**与**视觉偏移稳定性**（如 `VisualDecision` 的证据保持扰动集） |
| **准确率 ↔ 概率校准度** | Top-1 选对了，但输出的置信度虚高，导致下游风险门控与级联路由失灵 | 必须同时报告 **ECE / Brier Score / 覆盖率–风险曲线（Risk–Coverage）** |
| **单次前向 ↔ 多跳组合瓶颈** | 需要多步算术、跨区域链式演绎或主动裁剪放大才能看清微字时，纯 System-1 容量受限 | 明确报告在细粒度感知（`BLINK`）与多跳推理集上的能力边界及向 System-2 升级的触发率 |
| **均摊吞吐 ↔ 首问延迟** | 多问题共享视觉前缀能显著提升批量吞吐，但单图单问仍受前端 ViT 编码耗时制约 | 拆分汇报 **视觉前缀编码耗时** 与 **单个决策后缀增量耗时** |

## 5. 🏛 奠基与必读

> 由 `scripts/seed_classics.py` 按 arXiv ID 校验后自动填充；ID 失效会自动剔除，不留死链。

<!-- table:start classics -->
| 日期 | 论文 | 作者 | 为什么必读 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2026-09-22 | **Visual Jev: Accurate and Efficient Decisions from Shared Visual Context** | Guanxu Yu, Yuhang Yao | Visual Jev 开山之作：单次共享视觉前缀编码 + 批量独立问题后缀掩码并行，直接从 LM Head 输出校准候选概率 | [📄 2609.25845](https://arxiv.org/abs/2609.25845) |
| 2026-09-24 | **From Text Decisions to Pixels: An Study of Jev-Style Visual Choice Model** | Xunlan Zhou, Xianliang Yang et al. | PixelJev：系统研究轻量开源多模态模型从原生像素直接输出运行时候选集校准概率的迁移机制与校准边界 | [📄 2609.29283](https://arxiv.org/abs/2609.29283) |
| 2026-09-24 | **ScopeAct: Scoping Decision Models for Reliable Multi-Step Execution in Mobile GUI Agents** | Linghua Zhang | Jev-Mobile / ScopeAct：高层 VLM 低频规划 + 轻量类型化视觉决策模型高频执行的双频移动端 GUI 智能体 | [📄 2609.30186](https://arxiv.org/abs/2609.30186) |
| 2026-10-13 | **VideoJev: System One Model for Video Understanding and Interaction** | Yuhan Zhu, Xiangyu Zeng et al. | VideoJev：面向视频理解与交互的 System-1 模型，免自回归解码统一时序片段定位与多选问答并支持跨轮缓存复用 | [📄 2610.18615](https://arxiv.org/abs/2610.18615) |
| 2026-10-27 | **ThinkJev: One Thought, Every Budget for Calibrated Typed Decisions** | Xiaolu Ding, Kai Yang et al. | ThinkJev：单模型统一 System-1 直出校准概率与按误差预算自适应触发 System-2 思考，桥接快慢类型化决策 | [📄 2610.37732](https://arxiv.org/abs/2610.37732) |
| 2026-11-18 | **Jeveration: System One Models Now Generate** | Yuhe Liu, Qi Li et al. | Jeveration：探索 System-1 决策模型与生成能力的统一边界，拓展快系统在受控输出空间中的表达力 | [📄 2611.24738](https://arxiv.org/abs/2611.24738) |
| 2026-11-26 | **GUI-JEV: Grounded Action Selection for Fast GUI Automation** | Shuai Dong, Ziyue Wang et al. | GUI-JEV：基于共享视觉指针与块内偏移精炼的单次前向 GUI 动作选择架构，并构建 OSWorld-JEV 评测基准 | [📄 2611.35786](https://arxiv.org/abs/2611.35786) |
| 2026-12-09 | **VisualDecision: Stability of Visual Decision Models** | Jingqi Tian, Zixiang Xu et al. | VisualDecision：在 5,561 个证据保持视觉变换下解耦重复采样噪声与视觉偏移敏感度的视觉决策模型稳定性基准 | [📄 2612.14465](https://arxiv.org/abs/2612.14465) |
<!-- table:end classics -->

## 6. 📄 自动跟踪的最新论文

<!-- table:start papers -->
| 日期 | 论文 | 作者 | 核心贡献 | 链接 |
| :-- | :-- | :-- | :-- | :-- |
| 2026-09-24 | **ScopeAct: Scoping Decision Models for Reliable Multi-Step Execution in Mobile GUI Agents** | Linghua Zhang | Vision-language models (VLMs) enable mobile GUI agents to execute complex tasks… | [📄 2609.30186](https://arxiv.org/abs/2609.30186) `cs.AI` |
| 2026-12-10 | **Cheap to Adapt, Easy to Attack: Shared Adversarial Vulnerabilities Across Typed Decision Models** | Tao Han, Haiyan Yin et al. | Typed decision models are cheap to build: developers quickly adapt a few public backbone checkp… | [📄 2612.16507](https://arxiv.org/abs/2612.16507) `cs.CR` [💻](https://github.com/Tauhmax/Sibling-Attack) |
| 2026-12-09 | **VisualDecision: Stability of Visual Decision Models** | Jingqi Tian, Zixiang Xu et al. | Visual decision models are increasingly deployed to make discrete… | [📄 2612.14465](https://arxiv.org/abs/2612.14465) `cs.CV` |
| 2026-12-08 | **YoJo: Low-Cost Verification and Correction of Road Map Attributes from Driving Video** | Tiago Caldeira, Majid Khonji et al. | Open road maps often lack the attributes that drivers and route planners rely on… | [📄 2612.13112](https://arxiv.org/abs/2612.13112) `cs.AI` |
| 2026-12-07 | **VLX-Decide: A System One Model for Multimodal Agents across Digital and Physical Environments** | Tiancheng Zhao, Peng Liu et al. | Multimodal agents operating in digital and physical environments must repeatedly choose among a… | [📄 2612.11416](https://arxiv.org/abs/2612.11416) `cs.CL` [💻](https://github.com/om-ai-lab/VLX-Decide) |
| 2026-12-07 | **AnyContrast: Representing Anything with General-Purpose Contrastive Supervision** | Xuanming Cui, Shlok Kumar Mishra et al. | Recent Universal Multimodal Embedding (UME) models have extended representation learning to div… | [📄 2612.11604](https://arxiv.org/abs/2612.11604) `cs.AI` |
| 2026-12-04 | **BLIP-Live-Jev: Learning Jev-Style Response Decision Controller for Proactive Streaming Video Assistance** | Kanchana Ranasinghe, Artemis Panagopoulou et al. | Proactive streaming video assistants must repeatedly decide when to speak… | [📄 2612.07612](https://arxiv.org/abs/2612.07612) `cs.CV` [💻](https://github.com/SalesforceAIResearch/BLIPLiveJev) |
| 2026-12-02 | **Beyond Decodability: Visual-JEV for Auditing Frozen Multimodal Decisions** | Zhijie Zhu, Youshan Zhang | Visual-JEV is a framework for transferring external visual representations into frozen decision… | [📄 2612.03252](https://arxiv.org/abs/2612.03252) `cs.CV` |
| 2026-12-01 | **LATCH-VLA: Binding Historical Events to Closed-Loop Robot Actions** | Yi An, Ziling Zhang et al. | Memory-dependent manipulation requires both identifying what happened in a video and using that… | [📄 2612.01416](https://arxiv.org/abs/2612.01416) `cs.RO` |
| 2026-11-30 | **ForensicJev: Adapting Jev-style decision models for image forgery detection and source attribution** | Yaqi Li, Yabin Wang et al. | ForensicJev, the first Jev-style framework to unify image forgery detection and source attribut… | [📄 2611.41318](https://arxiv.org/abs/2611.41318) `cs.CV` |
| 2026-11-26 | **GUI-JEV: Grounded Action Selection for Fast GUI Automation** | Shuai Dong, Ziyue Wang et al. | Everyday type-free workflows, such as organizing files and adjusting settings… | [📄 2611.35786](https://arxiv.org/abs/2611.35786) `cs.CV` |
| 2026-11-23 | **PixelOne: From Options to Pixels in a Single Forward for GUI Grounding** | Kanghui Tian, Shuai Dong et al. | GUI grounding requires precise clicks at low latency… | [📄 2611.30235](https://arxiv.org/abs/2611.30235) `cs.CV` |
| 2026-11-21 | **OmniDecisionBench: Evaluating and Benchmarking the Multimodal Jev-Style System One Decision Models** | Tianxiang Gao, Jinzhe Li et al. | Multimodal System One models answer visual tasks with typed decisions and native probabilities… | [📄 2611.28924](https://arxiv.org/abs/2611.28924) `cs.AI` |
| 2026-11-21 | **Option Order and Labels in Jev-Style Visual Decisions: What Training-Free Debiasing Transfers from Text to Vision** | Youzhi Zhang | Jev-style decision models (typed system-1 interfaces) read a choice from one prefill and requir… | [📄 2611.37999](https://arxiv.org/abs/2611.37999) `cs.CV` |
| 2026-11-21 | **Where the Image Sits: Vision-Text Order Bias in Jev** | Youzhi Zhang | Jev-style system-1 decision models read a choice from a single prefill… | [📄 2611.28535](https://arxiv.org/abs/2611.28535) `cs.CV` |
| 2026-11-19 | **VisualJevBench: A Benchmark and Black-Box Attacks for Visual Typed Decision Models** | Li Zeng, Yeqi Zeng et al. | Typed decision models (TDMs) return structured decisions instead of generating free-text respon… | [📄 2611.25435](https://arxiv.org/abs/2611.25435) `cs.CR` |
| 2026-11-19 | **MM-SystemOneBias: Evaluating Bias in Multimodal Jev-Style System One Decision Models** | Jinzhe Li, Qi Wang et al. | Reliable multimodal decision models must preserve semantic decisions across presentation change… | [📄 2611.26557](https://arxiv.org/abs/2611.26557) `cs.AI` |
| 2026-11-02 | **VerdictAD: Few-Shot Anomaly Detection via Decision-Guided Refinement** | Shangquan Sun, Wenjun Luo et al. | Few-shot visual anomaly detection has recently been addressed by measuring feature differences… | [📄 2611.02654](https://arxiv.org/abs/2611.02654) `cs.CV` |
| 2026-11-02 | **Every Pixel Is an Option: A System One Model for Medical Ultrasound Biometry** | Moein Heidari, Junbo Rao et al. | **Purpose:** Ultrasound biometry is widely used across various clinical applications… | [📄 2611.03360](https://arxiv.org/abs/2611.03360) `cs.CV` |
| 2026-10-29 | **Radiology Guideline-derived Decision Graph for Efficient Clinical Decision Support** | Xuewen Zhou, Zhen Chen | Radiological risk stratification and management planning are essential downstream tasks in medi… | [📄 2610.40327](https://arxiv.org/abs/2610.40327) `cs.CV` |
| 2026-10-27 | **ThinkJev: One Thought, Every Budget for Calibrated Typed Decisions** | Xiaolu Ding, Kai Yang et al. | Many uses of language models end in a typed decision: a choice among a closed set of options… | [📄 2610.37732](https://arxiv.org/abs/2610.37732) `cs.AI` |
| 2026-10-22 | **ReDence: A Hybrid Agentic and System One Model Framework for Rapid, Evidence-Grounded Detection of Social Engineering Scams** | Jaishnoor Kaur, Josef Horáček et al. | Detecting online social engineering (SE) scams often requires examining website workflows… | [📄 2610.30963](https://arxiv.org/abs/2610.30963) `cs.CR` |
| 2026-10-19 | **UniJev: Separating Accuracy from Calibration in Trimodal System One Decision Models** | Jianing Wang, Youwen Jian et al. | System One models produce probabilistic judgments that software can consume directly… | [📄 2610.25784](https://arxiv.org/abs/2610.25784) `cs.CV` |
| 2026-10-16 | **Jarvis: Coordination Deserves a Brain of Its Own in Agentic Interactive Models** | Yuxiang Wang, Shengbo Cai et al. | Interactive models increasingly hand complex reasoning and tool use to a slow brain in the back… | [📄 2610.23804](https://arxiv.org/abs/2610.23804) `cs.SD` |
| 2026-10-13 | **VideoJev: System One Model for Video Understanding and Interaction** | Yuhan Zhu, Xiangyu Zeng et al. | Visual agents must turn video observations into timely decisions to track progress and choose w… | [📄 2610.18615](https://arxiv.org/abs/2610.18615) `cs.CV` |
| 2026-10-12 | **Proactive Physical AI through Continuous Observation and Timely Intervention** | Zhenhua Yang, Jiafeng Liang et al. | Physical AI is commonly formulated around an explicitly specified task: given a goal or instruc… | [📄 2610.16967](https://arxiv.org/abs/2610.16967) `cs.CV` |
| 2026-10-10 | **Fast Decisions Like Jev: Dissecting System One Modeling for Multimodal Medical Reasoning** | Raza Imam, Dwarikanath Mahapatra et al. | Many medical decisions are naturally bounded: selecting among diagnostic alternatives… | [📄 2612.23041](https://arxiv.org/abs/2612.23041) `cs.AI` |
| 2026-10-08 | **MetaEncoder: Exploring the Limit of Bi-Encoders for Multimodal System One Decision Making with Natural Language Interface** | Jianpeng Cheng, Guangyu Sun et al. | System One models prioritize fast, low-latency decision-making and calibrated probability distr… | [📄 2610.11316](https://arxiv.org/abs/2610.11316) `cs.CL` |
| 2026-10-07 | **Visual Jev Rewards: Reference-Bound Verification for Multi-Subject Image Generation** | Baoteng Li, Wenzhuo Wu et al. | Multi-subject image generation requires rewards that verify whether requested attributes… | [📄 2610.09328](https://arxiv.org/abs/2610.09328) `cs.CV` |
| 2026-10-01 | **LLM-as-Jev: LLMs Are Already Jev-Style Decision Models -- When and How to Fine-Tune Them** | Yinheng Li, Justin Wagle | Jev-style decision models have gained surging traction by making decision-making dramatically f… | [📄 2610.02076](https://arxiv.org/abs/2610.02076) `cs.CL` |
| 2026-09-24 | **From Text Decisions to Pixels: An Study of Jev-Style Visual Choice Model** | Xunlan Zhou, Xianliang Yang et al. | Visual software often needs a decision over supplied alternatives rather than a generated expla… | [📄 2609.29283](https://arxiv.org/abs/2609.29283) `cs.AI` |
| 2026-09-22 | **Visual Jev: Accurate and Efficient Decisions from Shared Visual Context** | Guanxu Yu, Yuhang Yao | Applications increasingly ask multiple closed-choice questions about the same image… | [📄 2609.25845](https://arxiv.org/abs/2609.25845) `cs.CV` |
<!-- table:end papers -->

## 7. 开放问题

- **原生多模态校准损失与候选集顺序不变性**：如何在运行时候选数量变化、选项措辞改写或顺序置换时保持严格的概率校准与置换不变性？
- **主动感知（Active Zoom/Crop）与 Vision-Jev 的闭环结合**：能否让轻量 `Vision-Jev` 指针头直接充当 `Agentic Vision` 的零解码注视点选择器（Foveation Policy），以极低延迟驱动多轮高分辨率局部放大？
- **从离散选择到连续具身动作块（VLA Action Chunking）**：类型化决策头与 `VR-JEPA` / `GUI-JEPA` 式预测潜表征能否进一步融合，为高频机器人控制与实时 GUI 流提供带不确定性度量的毫秒级策略？

---

[← 视觉推理效率](efficient-visual-reasoning.md) · [📄 配套论文 (arXiv:2612.20089)](https://arxiv.org/abs/2612.20089) · [返回总览](../README.md)
