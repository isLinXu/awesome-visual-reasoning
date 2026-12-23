# 🪞 Visual OPD & OPSD · 视觉在线策略自蒸馏（横切专题）

> 一句话：**让模型在自己的采样轨迹上，向“拥有特权视觉证据或更强感知视角”的教师对齐——把多轮放大、检索与工具调用内化成单次前向能力。**
> 这是一个**无损横切专题（Cross-Cutting Topic）**：不改变现有 6 条主赛道的互斥归属与统计口径，而是为横跨 `multimodal-reasoning`、`agentic-vision`、`video-reasoning`、`efficient-visual-reasoning` 与 `latent-visual-reasoning` 的 **OPD / OPSD / MOPD** 论文建立统一的多标签索引视图（当前共收录 **<!--STATS:topic_visual-opd-->48<!--/STATS:topic_visual-opd-->** 篇）。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/spark-visual-opd-dark.svg">
  <img src="../assets/spark-visual-opd-light.svg" alt="Visual OPD & OPSD 近 12 周论文发布趋势">
</picture>

[← 返回总览](../README.md) · [📄 配套论文 (arXiv:2612.20089)](https://arxiv.org/abs/2612.20089) · [多模态推理底座](multimodal-reasoning.md) · [智能体视觉](agentic-vision.md) · [视频推理](video-reasoning.md) · [视觉推理效率](efficient-visual-reasoning.md)

> [!TIP]
> **与统一决策论框架的理论衔接（[arXiv:2612.20089](https://arxiv.org/abs/2612.20089) · Sections 2, 4, 6 & 8）**：在率–失真–计算目标 $\mathcal{J}(\theta; \boldsymbol{\lambda})$ 下，Visual OPD / OPSD 同时连接三条主轴——（1）用教师的词元级分布替代稀疏纯结果奖励 RLVR，缓解视觉–语言梯度归因失衡（*Section 4 / Proposition 4.1*）；（2）用裁剪、线索或关键帧作为特权教师视角，把显式主动感知/视觉工具操作内化成免工具的单次前向策略（*Section 6 / Corollary 8.1*）；（3）在极端视觉 Token 压缩、量化或跨平台多专家合并场景下保持分布对齐，压缩推理延迟（*Section 8*）。

---

## 1. 为什么单开横切专题（而不拆成互斥主赛道）

- **`Vision-Jev`** 是与 System-2 正交的**推理范式**（预填充单次前向类型化决策），拆成独立 Track 几乎不与现有赛道冲突；
- **`Visual OPD & OPSD`** 则是横跨多条赛道的**后训练与监督范式**：它同时出现在细粒度 VQA、GUI 历史压缩、长视频关键帧、Token 压缩与潜空间推理中；
- 因此这里通过 `config/taxonomy.yml` 的 `topics` 字段和 `scripts/update_topics.py` 构建**无损多标签视图**：已有论文保留其唯一主赛道（表内以 `` `→ multimodal` `` / `` `→ agentic` `` 等标记来源），仅命中本专题的新增论文以 `categories: []`、`topics: ["visual-opd"]` 入库，确保 6 条主赛道的趋势图、占比图和论文审计口径零扰动。

## 2. 与其他多模态后训练范式的对比

| 维度 | 离线 SFT / 轨迹蒸馏 | 纯结果 RLVR（如 GRPO） | Visual OPD / OPSD |
| :-- | :-- | :-- | :-- |
| **采样分布** | 固定离线教师序列（off-policy） | 学生在线采样（on-policy） | 学生在线采样（on-policy） |
| **监督粒度** | 静态目标词元交叉熵 | 序列级稀疏标量奖励 | 沿学生轨迹的词元级分布散度（KL / JSD 等） |
| **特权信息来源** | 强教师或人工标注 | 规则/程序化可验证器 | 证据裁剪图、关键帧/线索、干净视图、多专家或自反射 |
| **标注 / 验证器依赖** | 需标准答案或强教师生成 | 需可验证答案或奖励模型 | 许多 OPSD 变体可免外部教师、免标签、免验证器 |
| **推理期额外开销** | 无（但易受暴露偏差影响） | 常伴随长 CoT 或多轮工具调用 | **可将主动缩放/多视角收益内化为单次前向** |

## 3. 六大子方向谱系

| 子方向标签 | 中文说明 | 核心机制 | 代表工作 |
| :-- | :-- | :-- | :-- |
| `perception` | 特权局部感知内化 | 证据裁剪/渐进视图/视觉线索/反事实增强 → 迁移至全图策略 | `Vision-OPD`、`VA-OPD`、`S2VOPD`、`PVD`、`EAD`、`Thinking Without Images`、`V-Zero`、`OPD-V`、`VC-OPD`、`RS-OPSD` |
| `multi-teacher` | 多教师 / 多专家聚合 | 多专家/多平台策略在线融合或共识引导蒸馏 | `UI-MOPD`、`Video-MOPD`、`Reframe`、`M3OPD-Reasoner`、`CP-MOPD` |
| `video` | 视频与时序特权蒸馏 | 线索片段特权、帧差分、时间反转等时序自蒸馏 | `Clue-OPSD`、`Video-OPSD`、`Frame Differential OPSD`、`Time-Reversal OPD` |
| `agentic` | 智能体 / GUI 与经验内化 | 历史压缩、技能内化、反思纠错与视觉证据蒸馏 | `ECHOES`、`VISTA`、`Prior-as-Skill`、`ReVuE`、`Reflection-Guided OPSD` |
| `efficiency` | Token 压缩与推理效率 | 极端 Token 剪枝、稀疏上下文、循环教师、编解码与量化自适应 | `ResiSight`、`SCOPD`、`LoOPSD`、`Fewer Tokens, Fewer Layers`、`Fewer Tokens, More Self-Teaching` |
| `foundations` | 理论、信用分配与潜空间 | 模仿差距缓解、视觉信用分配、插值连续谱、全局归一化、潜空间蒸馏 | `OPLD`、`VisAlloc`、`MM-OPD`、`Look Before You LEAP`、`Edit, Don't Imitate`、`Interpolated Policy Distillation`、`OnPoKD` |

## 4. 📄 专题论文汇总（自动同步）

> 由 `scripts/update_topics.py` 维护：按发布日期倒序展示，表格列保留主赛道去向（如 `` `→ multimodal` ``）与子方向标签（如 `` `perception` ``）。`categories: []` 的条目为本专题专门补齐的早期/漏召回文献。

<!-- table:start papers -->
| 日期 | 论文 | 作者 | 子方向 | 核心贡献 | 链接 |
| :-- | :-- | :-- | :-- | :-- | :-- |
| 2026-12-21 | **Fewer Tokens, Fewer Layers: Efficient Vision Token Pruning and On-Policy Distillation to Accelerate VLMs** | Shuai Wang, Shitong Shao et al. | `efficiency` | Vision-language models (VLMs) have achieved remarkable progress… | [📄 2612.34850](https://arxiv.org/abs/2612.34850) `cs.LG` `→ efficient` |
| 2026-12-10 | **ResiSight: Adapting Decoders to Visual Token Compression via On-Policy Self-Distillation** | Jiatong Si, Zhengyang Liang et al. | `efficiency` | Visual-token compression speeds up vision-language models… | [📄 2612.16368](https://arxiv.org/abs/2612.16368) `cs.CV` `→ efficient` |
| 2026-12-01 | **Time-Reversal On-Policy Distillation for Video LLMs** | Samyak Jha, Harshvardhan Saini et al. | `video` | Video language models (Video-LLMs) are becoming increasingly important for understanding and re… | [📄 2612.01875](https://arxiv.org/abs/2612.01875) `cs.CV` `→ video` |
| 2026-12-01 | **CP-MOPD: Consensus Policy-Guided Multimodal Multi-Expert On-Policy Distillation** | Qinxuan Wang, Shuo Tang et al. | `multi-teacher` | Multi-Teacher On-Policy Distillation (MOPD) transfers knowledge through supervision from domain… | [📄 2612.01698](https://arxiv.org/abs/2612.01698) `cs.AI` `→ multimodal` |
| 2026-11-27 | **Self-Supervised On-Policy Distillation for Omni-Modal Video Captioning** | Zinuo Li, Yongxin Guo et al. | `video` | Video captioning directly reflects a Video Large Language Model's perception… | [📄 2611.36990](https://arxiv.org/abs/2611.36990) `cs.CV` `→ multimodal` |
| 2026-11-25 | **Verifying Visual Claims Step by Step for On-Policy Distillation** | Peizhen Li, Zehong Cao et al. | `foundations` | On-policy distillation (OPD) for vision-language reasoning can transfer a teacher's visual erro… | [📄 2611.35321](https://arxiv.org/abs/2611.35321) `→ multimodal` [💻](https://github.com/lipzh5/VV-OPD) |
| 2026-11-24 | **VC-OPD: Learning to See What Matters via Visual Cue On-Policy Self-Distillation** | Qinxuan Wang, Zheyu Zhang et al. | `perception` | Visual On-Policy Distillation (OPD) commonly uses cropped or zoomed-in image regions as teacher… | [📄 2611.32292](https://arxiv.org/abs/2611.32292) `cs.AI` `→ multimodal` |
| 2026-11-23 | **Look Before You LEAP: Mitigating the Imitation Gap in Privileged Vision On-Policy Distillation with Verifiable Rewards** | Pengyu Dai, Hongruixuan Chen et al. | `foundations` | Multimodal Large Language Models (MLLMs) struggle with fine-grained visual understanding… | [📄 2611.38015](https://arxiv.org/abs/2611.38015) `cs.CV` `→ latent` |
| 2026-11-23 | **On-Policy Codec Distillation for Efficient All-in-One Video Generation** | Boyang Wang, Kevin Blackburn-Matzen et al. | `video` | Modern visual generative models operate on tokens, and every visual asset they receive… | [📄 2611.31184](https://arxiv.org/abs/2611.31184) `cs.CV` `→ efficient` |
| 2026-11-18 | **VisAlloc: Allocating Visual Supervision for On-Policy Self-Distillation** | Haoran Xu, Tian Chen et al. | `foundations` | On-policy self-distillation (OPSD) offers a promising approach to improving visual reasoning in… | [📄 2611.25069](https://arxiv.org/abs/2611.25069) `cs.CV` `→ multimodal` |
| 2026-11-17 | **M3OPD-Reasoner: An Open Recipe for Post-Training Multimodal Reasoning with Multi-Teacher On-Policy Distillation** | Nguyen Quang Trung, Hoang Phan et al. | `multi-teacher` | Multi-Teacher On-Policy Distillation (MOPD) enables a single student to absorb the skills of se… | [📄 2611.23034](https://arxiv.org/abs/2611.23034) `cs.CV` `→ multimodal` [💻](https://github.com/ngquangtrung57/M3OPD-Reasoner) |
| 2026-11-17 | **Teaching What to Look For: Privileged Perception Questions for Agentic On-Policy Distillation in Video Captioning** | Yifan Xu, Ruopeng Gao et al. | `video` | Detailed video captioning requires comprehensive and faithful descriptions of objects… | [📄 2611.22755](https://arxiv.org/abs/2611.22755) `cs.CV` `→ video` |
| 2026-11-11 | **Prior-as-Skill: Remember Outside and Read Inside with On-Policy Self-Distillation for Self-Evolving VLM Agents** | Yan Lin, Jingyu Sun et al. | `agentic` | Self-evolving visual agents keep what they learn as skills: key frames with step notes on a tas… | [📄 2611.15766](https://arxiv.org/abs/2611.15766) `cs.CV` `→ agentic` |
| 2026-11-09 | **Reframe: Observation-Aligned Multi-Teacher On-Policy Distillation for Agentic Visual Reasoning** | Haozhi Yuan, Handong Li et al. | `multi-teacher` | Agentic reinforcement learning (RL) and multi-teacher on-policy distillation (MOPD) offer compl… | [📄 2611.12886](https://arxiv.org/abs/2611.12886) `cs.CV` `→ multimodal` |
| 2026-10-21 | **Edit, Don't Imitate: Minimal-Edit On-Policy Distillation for Multimodal Reasoning** | Wen Ye, Ailin Deng et al. | `foundations` | Visual mathematical reasoning can fail before reasoning begins: when a vision-language model (V... | [📄 2610.30231](https://arxiv.org/abs/2610.30231) `cs.LG` `→ multimodal` |
| 2026-10-14 | **ECHOES: Seeing Beyond the Current Image via Recursive History Compression and Privileged On-Policy Distillation** | Tengda Guo, Jiawang Hu et al. | `agentic` | Long-horizon GUI agents rely on visual history to maintain task states... | [📄 2610.22408](https://arxiv.org/abs/2610.22408) `cs.AI` `→ agentic` |
| 2026-10-13 | **LoOPSD: On-Policy Self-Distillation with Looped Teachers** | Wei Fan, Qingyue Yang et al. | `efficiency` | On-policy self-distillation improves a model using guidance from the model itself... | [📄 2610.18162](https://arxiv.org/abs/2610.18162) `cs.LG` `→ efficient` |
| 2026-10-10 | **VC-OPD: Visual Counterfactual On-Policy Distillation for Grounded Vision-Language Reasoning** | Jiahe Feng | `perception` | GRPO-style reinforcement learning has advanced vision-language reasoning... | [📄 2610.14939](https://arxiv.org/abs/2610.14939) `cs.AI` `→ multimodal` |
| 2026-10-09 | **Rethinking Relative Policy Differences Transfer of On-Policy Distillation** | Rong Wu, Daocheng Fu et al. | `foundations` | On-policy distillation (OPD) trains a target policy on its own rollouts using token-level super... | [📄 2610.13205](https://arxiv.org/abs/2610.13205) `cs.LG` `→ multimodal` |
| 2026-10-04 | **Outcome-Guided On-Policy Self-Distillation** | ZheXu Wang, Mao-Lin Luo et al. | `agentic` | On-policy self-distillation (OPSD) provides denser token-level supervision and better computati... | [📄 2610.05070](https://arxiv.org/abs/2610.05070) `cs.LG` `→ multimodal` |
| 2026-09-30 | **OP-CAD: On-Policy Clean-Audio Distillation for Robust Audio-Visual Reasoning** | Xingming Shui, Dapeng Chen et al. | `foundations` | Omni-modal large language models deployed in real-world environments encounter external noise t... | [📄 2609.39150](https://arxiv.org/abs/2609.39150) `cs.CV` `→ multimodal` |
| 2026-09-30 | **Frame Differential On-Policy Self-Distillation for Video Reasoning** | Haiying He, Xin Zheng et al. | `video` | Reinforcement learning (RL) has substantially improved the reasoning ability of multimodal lang... | [📄 2609.39021](https://arxiv.org/abs/2609.39021) `cs.CV` `→ video` |
| 2026-09-29 | **VISTA: Internalizing Collective Visual Experience via On-Policy Distillation for Active Multimodal Agents** | Zheng Jiang, Houde Qian et al. | `agentic` | Active multimodal agents use visual tools to acquire task-relevant evidence while reasoning... | [📄 2609.38086](https://arxiv.org/abs/2609.38086) `cs.CV` `→ agentic` |
| 2026-09-29 | **RS-OPSD: Reliable Privileged On-Policy-Self-Distillation for Ultra-High-Resolution Remote Sensing VQA** | Chengjie Jiang, Yunqi Zhou et al. | `perception` | Ultra-high-resolution (UHR) remote sensing visual question answering (VQA) requires models to r... | [📄 2609.38072](https://arxiv.org/abs/2609.38072) `cs.CV` `→ efficient` |
| 2026-09-29 | **Interpolated Policy Distillation: A Controllable Continuum Between Off-Policy and On-Policy Distillation** | Youxu Shi, Yifan Sun et al. | `foundations` | Off-policy and on-policy distillation have traditionally been formulated as separate paradigms... | [📄 2609.37170](https://arxiv.org/abs/2609.37170) `cs.LG` `→ multimodal` |
| 2026-09-29 | **On-Policy Visual Evidence Distillation** | Shaohang Wei, Feifan Song et al. | `agentic` | Visual agents solve problems by interleaving reasoning with image operations... | [📄 2609.36838](https://arxiv.org/abs/2609.36838) `cs.CV` `→ agentic` |
| 2026-09-29 | **Calibrate the Decisions That Change the Future: On-Policy Post-Training Quantization for Multimodal Large Language Models** | — | `efficiency` | Calibrate the Decisions That Change the Future: On-Policy Post-Training Quantization for Multimodal Large Lang… | [📄 2609.36828](https://arxiv.org/abs/2609.36828) `cs.AI` `→ multimodal` |
| 2026-09-28 | **Evidence-Aligned Multimodal On-Policy Self-Distillation for Fine-Grained Visual Understanding** | Nanxing Hu, Qiwei Yan et al. | `perception` | EAD: aligns teacher corrections with task-relevant visual evidence using masked-image counterfactual references. | [📄 2609.34672](https://arxiv.org/abs/2609.34672) `cs.CV` |
| 2026-09-28 | **SCOPD: Sparse-Context On-Policy Self-Distillation for Efficient Vision-Language Models** | Ahmadreza Jeddi, Enming Zhang et al. | `efficiency` | Reasoning vision-language models (VLMs) process images and videos as long sequences of visual t... | [📄 2609.34044](https://arxiv.org/abs/2609.34044) `cs.CV` `→ efficient` |
| 2026-09-26 | **MM-OPD: Towards One More Bottleneck Between Perception and Reasoning** | Jintao Tong, Yujing Lou et al. | `foundations` | Recent multimodal large language models (MLLMs) advance visual reasoning by strengthening both... | [📄 2609.32690](https://arxiv.org/abs/2609.32690) `cs.CV` `→ multimodal` |
| 2026-09-26 | **Fewer Tokens, More Self-Teaching: On-Policy Self-Distillation for Extreme Visual Token Reduction** | Junxian Li, Ruixuan Yang et al. | `efficiency` | Visual token reduction is an effective way to accelerate multimodal large language models (MLLM... | [📄 2609.32353](https://arxiv.org/abs/2609.32353) `cs.CV` `→ efficient` |
| 2026-09-26 | **Progressive-View On-Policy Distillation for Regional-to-Global Transfer in Multimodal LLMs** | Shan-Feng Huang, Zhou Fang et al. | `perception` | PVD: progressively shifts the student view from localized crop to full image via padded crops with regional-advantage weighting. | [📄 2609.32333](https://arxiv.org/abs/2609.32333) `cs.CV` |
| 2026-09-09 | **On-Policy Distillation for Vision-Language Model Adaptation, an Effective Paradigm on Low-Quality Multimodal Data** | Hongyuan Zhang, Xianda Guo et al. | `foundations` | OnPoKD: lightweight controller balances teacher supervision, zero-shot priors, and hard labels for VLM adaptation under shift. | [📄 2609.10321](https://arxiv.org/abs/2609.10321) `cs.CL` |
| 2026-09-08 | **Video-MOPD: Multi-Teacher On-Policy Distillation for Video Understanding** | Zhenxin Qin, Peng Shi et al. | `multi-teacher` | Video understanding demands a convergence of complementary capabilities across perception... | [📄 2609.09300](https://arxiv.org/abs/2609.09300) `cs.CV` `→ video` |
| 2026-09-08 | **Eliciting Weak-to-Strong Generalization with On-Policy Reverse Distillation** | Youngrok Park, Sangmin Bae et al. | `agentic` | Weak-to-strong generalization asks whether stronger models can learn from weaker supervisors an... | [📄 2609.08798](https://arxiv.org/abs/2609.08798) `cs.LG` `→ agentic` |
| 2026-08-27 | **Video-OPSD: Exploiting Privileged Visual Evidence for On-Policy Self-Distillation in Video Large Language Models** | Ziyue Wang, Shiqi Huang et al. | `video` | On-policy self-distillation (OPSD) has recently emerged as an effective post-training paradigm... | [📄 2608.27065](https://arxiv.org/abs/2608.27065) `cs.CV` `→ video` |
| 2026-08-26 | **Where to Look Matters: On-Policy Self-Distillation for Long-Video Understanding** | Kaishen Wang, Dongdi Zhao et al. | `video` | Clue-OPSD: supervises full-video student rollouts using clue-privileged temporal intervals without test-time clue annotations. | [📄 2608.25356](https://arxiv.org/abs/2608.25356) `cs.CV` |
| 2026-08-14 | **Self-Supervised Visual On-Policy Distillation** | Yijiang Li, Yijun Liang et al. | `perception` | S2VOPD: creates teacher–student asymmetry by feeding augmented views to the student and clean images to the same model as teacher. | [📄 2608.14144](https://arxiv.org/abs/2608.14144) `cs.CV` |
| 2026-08-11 | **Test-Time Self-Evolving GUI Visual Grounding via Reflection-Guided On-Policy Self-Distillation** | Shiyu Xuan, Zechao Li | `agentic` | GUI Visual Grounding is a fundamental capability for GUI agents... | [📄 2608.11191](https://arxiv.org/abs/2608.11191) `cs.CV` `→ agentic` |
| 2026-08-05 | **OPD-V: Visual On-Policy Self-Distillation with Modality Balance** | Aniri, Jinhe Bi et al. | `perception` | On-Policy Self-Distillation (OPSD) has become a standard post-training approach for improving v... | [📄 2608.05131](https://arxiv.org/abs/2608.05131) `cs.CV` `→ multimodal` |
| 2026-07-30 | **OPLD: On-Policy Latent Distillation for Multimodal Reasoning** | Shoutai Zhu, Tianyang Xu et al. | `foundations` | Interleaved multimodal Chain-of-Thought (CoT) improves visual reasoning by incorporating auxili... | [📄 2607.28154](https://arxiv.org/abs/2607.28154) `cs.CV` `→ multimodal` |
| 2026-07-05 | **UI-MOPD: Multi-Platform On-Policy Distillation for Unified GUI Agents** | Niu Lian, Tongbo Chen et al. | `multi-teacher` | Recent advances in multimodal foundation models and agent systems have driven GUI agents from s... | [📄 2607.04425](https://arxiv.org/abs/2607.04425) `cs.CL` `→ agentic` |
| 2026-06-24 | **V-Zero: Answer-Label-Free On-Policy Distillation with Contrastive Evidence Gating for Fine-Grained Visual Reasoning** | Haoxiang Sun, Zhihang Yi et al. | `perception` | V-Zero: answer-label-free on-policy distillation gated by contrastive visual evidence for fine-grained reasoning. | [📄 2606.25319](https://arxiv.org/abs/2606.25319) `cs.CV` `→ multimodal` [💻](https://github.com/eVI-group-SCU/V-Zero) |
| 2026-06-17 | **Visual-OPSD: Cross-Modal On-Policy Self-Distillation for Efficient Unified Multimodal Reasoning** | Pengyu Li, Zhitao Gao et al. | `perception` | Visual-OPSD: cross-modal on-policy self-distillation for efficient unified multimodal reasoning. | [📄 2606.18974](https://arxiv.org/abs/2606.18974) `cs.CV` `→ multimodal` |
| 2026-06-08 | **Stabilizing On-Policy Distillation for MLLM Reasoning with Global Normalization** | Dongze Hao, Zhiwei Jin et al. | `foundations` | Stabilizes on-policy distillation for MLLM reasoning via global normalization. | [📄 2606.09091](https://arxiv.org/abs/2606.09091) `cs.LG` `→ multimodal` [💻](https://github.com/OPPO-Mente-Lab/GNDPO) |
| 2026-06-07 | **Thinking Without Images: Internalizing Visual Manipulation with On-Policy Self-Distillation** | Yishuo Cai, Jiahui Liu et al. | `perception` | Internalizes visual manipulation into single-pass reasoning using on-policy self-distillation. | [📄 2606.08719](https://arxiv.org/abs/2606.08719) `cs.CV` `→ multimodal` |
| 2026-05-21 | **Visual-Advantage On-Policy Distillation for Vision-Language Models** | Ruiqi Liu, Xiaolei Lv et al. | `perception` | Reweights rollout and token-level KL divergence by Visual Advantage (log-prob gap with vs. without fine-grained visual detail). | [📄 2605.21924](https://arxiv.org/abs/2605.21924) `cs.CV` |
| 2026-05-18 | **Vision-OPD: Learning to See Fine Details for Multimodal LLMs via On-Policy Self-Distillation** | Qianhao Yuan, Jie Lou et al. | `perception` | Regional-to-global on-policy self-distillation from a crop-conditioned teacher to internalize fine-grained perception without inference-time crops or tools. | [📄 2605.18740](https://arxiv.org/abs/2605.18740) `cs.CV` `→ multimodal` [💻](https://github.com/VisionOPD/Vision-OPD) |
<!-- table:end papers -->

## 5. 面向 `arXiv:2612.20089` v2 的开放问题

- **模仿差距与语言先验捷径**：当学生轨迹偏移到教师未见区域，或教师分布仍被文本先验主导时，如何通过反事实视觉门控（如 `VA-OPD` / `VisAlloc` / `EAD` / `VC-OPD`）保证梯度真正落在视觉证据 token 上？
- **特权信息的自动发现与课程调度**：除人工/启发式 bounding-box crop 与关键帧外，能否让轻量 `Vision-Jev` 空间/时序指针头在线提供教师特权区域，并与渐进视图（`PVD`）协同演化？
- **免验证器自蒸馏的上限与坍缩边界**：无标签、无外部验证器的自蒸馏（`Vision-OPD`、`S2VOPD`、`V-Zero`）在何种任务熵与表征容量下会饱和或放大自身偏差？与可验证 RLVR（`Look Before You LEAP`）的最佳交替配方是什么？

---

[← 返回总览](../README.md) · [📄 配套论文 (arXiv:2612.20089)](https://arxiv.org/abs/2612.20089) · [多模态推理底座](multimodal-reasoning.md) · [视觉推理效率](efficient-visual-reasoning.md)
