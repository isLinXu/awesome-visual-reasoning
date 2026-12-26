# 🚀 项目雷达 · GitHub Tracker

> 每日快照 star 数，按 **7 日增速** 排序。增速比总量更能反映"现在大家在做什么"。
> 数据来自 `data/repos.json`（含每个仓库的 star 历史），由 `scripts/track_github.py` 维护。

[← 返回总览](../README.md) · [自动周报](digest.md)

---

## 榜单口径

| 项目 | 说明 |
| :-- | :-- |
| 入选 | 配置中的种子仓库 + 按赛道关键词搜索命中（`stars ≥ 阈值`、近半年有 push、非归档、不在黑名单） |
| 排序 | 7 日 star 增量 → 30 日增量 → 总 star；**快照不足 7 天时用日均增速折算兜底** |
| `≈+N` | **估算值**：按 `总 star ÷ 仓库存活天数 × 7` 折算，不是实测增量，仅供建库首日排序参考 |
| `—` | 该窗口无法计算，也没有估算依据（如缺少创建时间） |
| `🆕` | 仓库创建于近 120 天内 |

> 为什么不用总 star 排？因为总 star 是**存量**，会把多年前的老项目顶在上面；
> 增速是**流量**，才看得出赛道当前的注意力在哪。
>
> 为什么首日要用估算兜底？因为本仓库的快照是逐日累积的，刚建库时所有仓库都只有一天记录，
> 真实 7 日增量算不出来。若此时直接按总 star 排，榜单会退化成"老牌大项目榜"，
> 刚爆发的项目永远上不来——这恰好违背了做增速榜的初衷。所以用日均速度折算成 7 日估计值顶上，
> **满 7 天后自动切换为真实增量**，估算值随之消失。

## 当前榜单

先看增速，再看明细——条形长度是 7 日 star 增量，颜色是所属赛道：

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/ranking-dark.svg">
  <img src="../assets/ranking-light.svg" alt="项目 star 增速 Top 12">
</picture>

完整 60 条含语言、赛道、30 日增量的明细表：

<!-- table:start repos -->
| 排名 | 项目 | 一句话 | ⭐ | 7 日 Δ | 30 日 Δ | 语言 | 赛道 |
| --: | :-- | :-- | --: | --: | --: | :-- | :-- |
| 1 | [**cybopal/PauliBot**](https://github.com/cybopal/PauliBot) 🆕 | Full-duplex omni-modal AI assistant for Computer Use & Robot Use by CyboPal La… | ⭐ 563 | +444 | — | Swift | `multimodal-reasoning` |
| 2 | [**agentex-ai/SonicDecision**](https://github.com/agentex-ai/SonicDecision) 🆕 | 🔱SonicDecision — Pure-JEPA multilingual System-1 decision routing (63.5–327.3… | ⭐ 313 | ≈+365 | — | Python | `vision-jev` |
| 3 | [**vllm-project/vllm-omni**](https://github.com/vllm-project/vllm-omni) | A framework for efficient model inference with omni-modality models | ⭐ 8,594 | +208 | +620 | Python | `multimodal-reasoning` |
| 4 | [**OpenBMB/MiniCPM-o**](https://github.com/OpenBMB/MiniCPM-o) | See, hear and speak while thinking and acting. | ⭐ 27,411 | ≈+181 | — | Python | `multimodal-reasoning` |
| 5 | [**om-ai-lab/VLX-Decide**](https://github.com/om-ai-lab/VLX-Decide) 🆕 | A robust decision model for multimodal agents with MoR | ⭐ 493 | +156 | — | Python | `vision-jev` |
| 6 | [**simular-ai/Agent-S**](https://github.com/simular-ai/Agent-S) | Agent S: the state-of-the-art open source computer use agents | ⭐ 13,343 | +101 | +290 | Swift | `agentic-vision` |
| 7 | [**reacher-z/Awesome-CUA**](https://github.com/reacher-z/Awesome-CUA) 🆕 | Open, source-backed catalog of computer-use agents: reviewed papers… | ⭐ 1,645 | +73 | +346 | Python | `agentic-vision` |
| 8 | [**OthersideAI/self-operating-computer**](https://github.com/OthersideAI/self-operating-computer) | An open-source computer-use AI agent framework… | ⭐ 10,334 | ≈+63 | — | Python | `agentic-vision` |
| 9 | [**primorLee/JEV-WAM**](https://github.com/primorLee/JEV-WAM) 🆕 | JEV-WAM: In-Context Learning from Human Ego Demonstrations | ⭐ 81 | +56 | — | Python | `vision-jev` |
| 10 | [**agent-sh/computer-use-linux**](https://github.com/agent-sh/computer-use-linux) | Native Linux desktop control for AI agents (MCP, Pi… | ⭐ 1,154 | +54 | +206 | Rust | `agentic-vision` |
| 11 | [**redai-studio/Relax**](https://github.com/redai-studio/Relax) | An Asynchronous Reinforcement Learning Engine for Omni-Modal Post-Training at… | ⭐ 744 | +45 | +65 | Python | `multimodal-reasoning` |
| 12 | [**uclanlp/OpenVLHarness**](https://github.com/uclanlp/OpenVLHarness) 🆕 | Official Code for OpenVLHarness: Real-World Visual Agentic Tool‑Use with Multi… | ⭐ 744 | +35 | +104 | Python | `agentic-vision` |
| 13 | [**Carol-lyh/Jeveration**](https://github.com/Carol-lyh/Jeveration) 🆕 | [arXiv] Jeveration: System One Models Now Generate… | ⭐ 375 | +35 | — | Python | `vision-jev` |
| 14 | [**microsoft/OmniParser**](https://github.com/microsoft/OmniParser) | A simple screen parsing tool towards pure vision based GUI agent | ⭐ 25,713 | +23 | +65 | Jupyter Notebook | `agentic-vision` |
| 15 | [**HKUDS/VideoAgent**](https://github.com/HKUDS/VideoAgent) | [EMNLP2026] "VideoAgent: All-in-One Agentic Framework for Video Understanding… | ⭐ 2,272 | +22 | +207 | Python | `video-reasoning` |
| 16 | [**xlang-ai/OSWorld**](https://github.com/xlang-ai/OSWorld) | [NeurIPS 2024] OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in… | ⭐ 3,339 | +21 | +61 | Python | `agentic-vision` |
| 17 | [**OpenMOSS/MOSS-VL**](https://github.com/OpenMOSS/MOSS-VL) | An open-weight 11B model series for long-form and real-time video understandin… | ⭐ 877 | +20 | +37 | C++ | `video-reasoning` |
| 18 | [**QwenLM/Qwen3-VL**](https://github.com/QwenLM/Qwen3-VL) | Qwen3-VL is the multimodal large language model series developed by Qwen team… | ⭐ 20,369 | +17 | +107 | Jupyter Notebook | `multimodal-reasoning` |
| 19 | [**open-mmlab/mmaction2**](https://github.com/open-mmlab/mmaction2) | OpenMMLab's Next Generation Video Understanding Toolbox and Benchmark | ⭐ 5,224 | ≈+15 | — | Python | `video-reasoning` |
| 20 | [**Tencent/WeMM-Video**](https://github.com/Tencent/WeMM-Video) 🆕 | WeMM-Video is a family of omni-modal foundation models by WeChat Vision at Ten… | ⭐ 347 | +15 | +153 | Python | `multimodal-reasoning` `video-reasoning` |
| 21 | [**OpenAdaptAI/OpenAdapt**](https://github.com/OpenAdaptAI/OpenAdapt) | The open-source computer-use harness for regulated industries… | ⭐ 1,954 | +15 | +52 | Python | `agentic-vision` |
| 22 | [**OpenBMB/MiniCPM-V**](https://github.com/OpenBMB/MiniCPM-V) | See, hear, and interact on your local devices. | ⭐ 27,288 | +14 | +84 | Python | `multimodal-reasoning` |
| 23 | [**X-PLUG/MobileAgent**](https://github.com/X-PLUG/MobileAgent) | Mobile-Agent: The Powerful GUI Agent Family | ⭐ 9,467 | +14 | +59 | Python | `agentic-vision` |
| 24 | [**Valen-Team/Valen**](https://github.com/Valen-Team/Valen) 🆕 | Open multimodal decision models, 0.8B to 27B, for text, images and video… | ⭐ 964 | +13 | — | Python | `vision-jev` |
| 25 | [**OmniJev/Flide**](https://github.com/OmniJev/Flide) 🆕 | 🔥🔥 The extremely fast inference engine for Jev-style decision models… | ⭐ 635 | +13 | — | Python | `vision-jev` |
| 26 | [**alibaba/page-agent**](https://github.com/alibaba/page-agent) | JavaScript in-page GUI agent. Control web interfaces with natural language. | ⭐ 29,814 | +12 | +47 | TypeScript | `agentic-vision` |
| 27 | [**VisionOPD/Vision-OPD**](https://github.com/VisionOPD/Vision-OPD) | Vision-OPD is a regional-to-global on-policy self-distillation framework that… | ⭐ 364 | ≈+11 | — | Python | `multimodal-reasoning` |
| 28 | [**sqwishai/ippon**](https://github.com/sqwishai/ippon) 🆕 | Run decision models on your Mac, down to 15 ms for 100 tokens of text… | ⭐ 163 | +11 | — | Python | `vision-jev` |
| 29 | [**AMAP-ML/LongHorizon-Harness**](https://github.com/AMAP-ML/LongHorizon-Harness) | The long-horizon computer-use harness. Run AI agents across desktop apps and t… | ⭐ 1,942 | +8 | +48 | Python | `agentic-vision` |
| 30 | [**sotayang/Awesome-Streaming-Video-Understanding**](https://github.com/sotayang/Awesome-Streaming-Video-Understanding) | 🔥🔥🔥 [Awesome] Latest Papers, Codes & Datasets on Streaming / Online Video Unde… | ⭐ 520 | +8 | +17 | — | `video-reasoning` |
| 31 | [**OmniJev/OneJev**](https://github.com/OmniJev/OneJev) 🆕 | 🚀🚀 A multimodal System One decision model that gives calibrated answers to typ… | ⭐ 338 | +8 | — | Python | `vision-jev` |
| 32 | [**bingjunluo/Video-RSI**](https://github.com/bingjunluo/Video-RSI) 🆕 | [arxiv] Video-RSI: Recursive Self-Improvement of Video Understanding Agents vi… | ⭐ 84 | ≈+7 | — | Python | `video-reasoning` |
| 33 | [**xlang-ai/OSWorld-V2**](https://github.com/xlang-ai/OSWorld-V2) | OSWorld 2.0: Benchmarking Computer Use Agents on Long-Horizon Real-World Tasks | ⭐ 494 | +6 | +57 | Python | `agentic-vision` |
| 34 | [**Core-Mate/OpenGUI**](https://github.com/Core-Mate/OpenGUI) | OpenGUI is an Android GUI agent framework for phone-use AI that can see… | ⭐ 1,800 | +6 | -20 | HTML | `agentic-vision` |
| 35 | [**Purewhiter/mobilegym**](https://github.com/Purewhiter/mobilegym) | [EMNLP 2026] MobileGym: A Verifiable and Highly Parallel Simulation Platform f… | ⭐ 891 | +5 | +14 | Python | `agentic-vision` |
| 36 | [**deepseek-ai/DeepSeek-VL2**](https://github.com/deepseek-ai/DeepSeek-VL2) | DeepSeek-VL2: Mixture-of-Experts Vision-Language Models for Advanced Multimoda… | ⭐ 5,425 | +4 | +9 | Python | `multimodal-reasoning` |
| 37 | [**inclusionAI/UI-Venus**](https://github.com/inclusionAI/UI-Venus) | UI-Venus is a general-purpose foundation GUI agent for mobile apps… | ⭐ 1,089 | +4 | +6 | HTML | `agentic-vision` |
| 38 | [**Tongyi-MAI/OpenGCUA**](https://github.com/Tongyi-MAI/OpenGCUA) 🆕 | An open-source stack for generalist computer-use agents… | ⭐ 647 | +3 | +25 | HTML | `agentic-vision` |
| 39 | [**MCG-NJU/VideoJev**](https://github.com/MCG-NJU/VideoJev) 🆕 | VideoJev: System One Model for Video Understanding and Interaction | ⭐ 337 | +3 | +19 | Python | `video-reasoning` `vision-jev` |
| 40 | [**IPADS-SAI/MobiAgent**](https://github.com/IPADS-SAI/MobiAgent) | The Intelligent GUI Agent for Mobile Phones | ⭐ 1,951 | +3 | +13 | Python | `agentic-vision` |
| 41 | [**OSU-NLP-Group/GUI-Agents-Paper-List**](https://github.com/OSU-NLP-Group/GUI-Agents-Paper-List) | Awesome GUI Agent Paper List | ⭐ 947 | +3 | +11 | TypeScript | `agentic-vision` |
| 42 | [**MassLab-SII/Harness2**](https://github.com/MassLab-SII/Harness2) 🆕 | Harness Tax for GUI Agents — Harness², the first configurable… | ⭐ 184 | +3 | — | Python | `agentic-vision` |
| 43 | [**Valen-Team/JevalKit**](https://github.com/Valen-Team/JevalKit) 🆕 | Evaluate typed decision models such as Jev and Valen on text… | ⭐ 16 | +3 | — | Python | `vision-jev` |
| 44 | [**yoloytang/BVB**](https://github.com/yoloytang/BVB) | [ICLR 2027] Offical repo for BVB: Benchmarking Agentic Video Understanding via… | ⭐ 133 | +2 | +9 | Python | `video-reasoning` |
| 45 | [**showlab/ShowUI**](https://github.com/showlab/ShowUI) | [CVPR 2025] Open-source, End-to-end, Vision-Language-Action model for GUI Agen… | ⭐ 1,941 | +2 | +7 | Python | `agentic-vision` |
| 46 | [**MugheesMehdi07/langvio**](https://github.com/MugheesMehdi07/langvio) | A powerful AI library that bridges Large Language Models (LLMs) with video pro… | ⭐ 413 | +2 | +7 | Python | `video-reasoning` |
| 47 | [**gokayfem/ComfyUI_VLM_nodes**](https://github.com/gokayfem/ComfyUI_VLM_nodes) | ComfyUI nodes for vision-language models: Qwen3-VL, Moondream 3, Florence-2… | ⭐ 599 | +2 | +6 | Python | `multimodal-reasoning` |
| 48 | [**Tencent/UI-Mate**](https://github.com/Tencent/UI-Mate) | Advancing Foundation GUI Agents with In-Context Demonstrations | ⭐ 144 | +2 | +6 | JavaScript | `agentic-vision` |
| 49 | [**zai-org/GLM-V**](https://github.com/zai-org/GLM-V) | GLM-4.6V/4.5V/4.1V-Thinking: Towards Versatile Multimodal Reasoning with Scala… | ⭐ 2,413 | +2 | +4 | Python | `multimodal-reasoning` |
| 50 | [**bytedance/vidi**](https://github.com/bytedance/vidi) | The official repo for "Vidi: Large Multimodal Models for Video Understanding a… | ⭐ 664 | +2 | +3 | Python | `video-reasoning` |
| 51 | [**sotayang/LiveStar**](https://github.com/sotayang/LiveStar) | [NeurIPS'2025] Official repository for "LiveStar: Live Streaming Assistant for… | ⭐ 166 | +2 | +3 | Python | `video-reasoning` |
| 52 | [**HITsz-TMG/Awesome-Large-Multimodal-Reasoning-Models**](https://github.com/HITsz-TMG/Awesome-Large-Multimodal-Reasoning-Models) | The development and future prospects of large multimodal reasoning models. | ⭐ 623 | +2 | +2 | — | `multimodal-reasoning` |
| 53 | [**TurixAI/TuriX-CUA**](https://github.com/TurixAI/TuriX-CUA) | This is the official website for TuriX Computer-use-Agent | ⭐ 3,179 | +2 | +1 | Python | `agentic-vision` |
| 54 | [**Khang-9966/Computer-Browser-Phone-Use-Agent-Datasets**](https://github.com/Khang-9966/Computer-Browser-Phone-Use-Agent-Datasets) | This repository hosts a collection of datasets for training and evaluating CUA… | ⭐ 145 | +2 | +1 | — | `agentic-vision` |
| 55 | [**YUTA-fywoo/jev-gui-delegate**](https://github.com/YUTA-fywoo/jev-gui-delegate) 🆕 | AI-assisted Windows and Chrome GUI delegation for Codex: task contracts… | ⭐ 166 | +2 | — | Python | `vision-jev` |
| 56 | [**Tongyi-MAI/MAI-UI**](https://github.com/Tongyi-MAI/MAI-UI) | Qwen-UI-Agent: Towards Next-Generation Real-World Centric Foundation GUI Agent | ⭐ 2,448 | +1 | +13 | Jupyter Notebook | `agentic-vision` |
| 57 | [**MadeAgents/mobile-use**](https://github.com/MadeAgents/mobile-use) | MobileUse: an open-source mobile GUI agent for Android phone automation… | ⭐ 284 | +1 | +8 | Python | `agentic-vision` |
| 58 | [**chekusu/yomado**](https://github.com/chekusu/yomado) 🆕 | Native macOS virtual displays for visual agents… | ⭐ 229 | +1 | +7 | Objective-C | `agentic-vision` |
| 59 | [**BBBBchan/DeltaStreamer**](https://github.com/BBBBchan/DeltaStreamer) 🆕 | DeltaStreamer: Towards Human-Like Agentic Streaming Video Understanding | ⭐ 101 | +1 | +6 | Python | `video-reasoning` |
| 60 | [**ZJU-REAL/Awesome-GUI-Agents**](https://github.com/ZJU-REAL/Awesome-GUI-Agents) | A curated collection of resources, tools… | ⭐ 475 | +1 | +5 | — | `agentic-vision` |
<!-- table:end repos -->

## 怎么读这张榜

- **`agentic-vision` 扎堆**：说明工程侧正在从"模型能力"转向"可执行的 agent 产品"，GUI/computer-use 是最卷的落地场景。
- **`multimodal-reasoning` 长期霸榜**：底座模型的每一次发布都会带来一波 star 迁移，看增量比看总量更有信息量。
- **`latent-visual-reasoning` 仓库偏少**：这是典型的研究早期特征——论文多、开源少、复现成本高。想找机会的话，这里是空档。
- **增速突然拉起的仓库**，通常对应一次模型发布或一篇高传播度论文，值得点进去看 commit 时间线。

## 想看更细的？

- 每个仓库的完整 star 历史：`data/repos.json` → `repos.<full_name>.history`
- 赛道分布与总量：`data/stats.json`
- 想加仓库：改 `config/taxonomy.yml` 的 `github_seed` 或 `github_queries`，或直接提 Issue。

---

[← 返回总览](../README.md) · [自动周报](digest.md)
