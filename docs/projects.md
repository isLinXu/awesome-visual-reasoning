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
| 1 | [**cybopal/PauliBot**](https://github.com/cybopal/PauliBot) 🆕 | Full-duplex omni-modal AI assistant for Computer Use & Robot Use by CyboPal La… | ⭐ 526 | +433 | — | Swift | `multimodal-reasoning` |
| 2 | [**agentex-ai/SonicDecision**](https://github.com/agentex-ai/SonicDecision) 🆕 | 🔱SonicDecision — Pure-JEPA multilingual System-1 decision routing (63.5–327.3… | ⭐ 237 | ≈+332 | — | Python | `vision-jev` |
| 3 | [**vllm-project/vllm-omni**](https://github.com/vllm-project/vllm-omni) | A framework for efficient model inference with omni-modality models | ⭐ 8,572 | +201 | +617 | Python | `multimodal-reasoning` |
| 4 | [**OpenBMB/MiniCPM-o**](https://github.com/OpenBMB/MiniCPM-o) | See, hear and speak while thinking and acting. | ⭐ 27,384 | ≈+181 | — | Python | `multimodal-reasoning` |
| 5 | [**om-ai-lab/VLX-Decide**](https://github.com/om-ai-lab/VLX-Decide) 🆕 | A robust decision model for multimodal agents with MoR | ⭐ 477 | +158 | — | Python | `vision-jev` |
| 6 | [**simular-ai/Agent-S**](https://github.com/simular-ai/Agent-S) | Agent S: the state-of-the-art open source computer use agents | ⭐ 13,329 | +94 | +285 | Swift | `agentic-vision` |
| 7 | [**OthersideAI/self-operating-computer**](https://github.com/OthersideAI/self-operating-computer) | An open-source computer-use AI agent framework… | ⭐ 10,333 | ≈+63 | — | Python | `agentic-vision` |
| 8 | [**agent-sh/computer-use-linux**](https://github.com/agent-sh/computer-use-linux) | Native Linux desktop control for AI agents (MCP, Pi… | ⭐ 1,147 | +59 | +208 | Rust | `agentic-vision` |
| 9 | [**primorLee/JEV-WAM**](https://github.com/primorLee/JEV-WAM) 🆕 | JEV-WAM: In-Context Learning from Human Ego Demonstrations | ⭐ 77 | +59 | — | Python | `vision-jev` |
| 10 | [**reacher-z/Awesome-CUA**](https://github.com/reacher-z/Awesome-CUA) 🆕 | Open, source-backed catalog of computer-use agents: reviewed papers… | ⭐ 1,638 | +46 | +389 | Python | `agentic-vision` |
| 11 | [**redai-studio/Relax**](https://github.com/redai-studio/Relax) | An Asynchronous Reinforcement Learning Engine for Omni-Modal Post-Training at… | ⭐ 738 | +39 | +59 | Python | `multimodal-reasoning` |
| 12 | [**Carol-lyh/Jeveration**](https://github.com/Carol-lyh/Jeveration) 🆕 | [arXiv] Jeveration: System One Models Now Generate… | ⭐ 375 | +36 | — | Python | `vision-jev` |
| 13 | [**HKUDS/VideoAgent**](https://github.com/HKUDS/VideoAgent) | [EMNLP2026] "VideoAgent: All-in-One Agentic Framework for Video Understanding… | ⭐ 2,272 | +23 | +210 | Python | `video-reasoning` |
| 14 | [**microsoft/OmniParser**](https://github.com/microsoft/OmniParser) | A simple screen parsing tool towards pure vision based GUI agent | ⭐ 25,709 | +22 | +72 | Jupyter Notebook | `agentic-vision` |
| 15 | [**OpenMOSS/MOSS-VL**](https://github.com/OpenMOSS/MOSS-VL) | An open-weight 11B model series for long-form and real-time video understandin… | ⭐ 877 | +22 | +38 | C++ | `video-reasoning` |
| 16 | [**QwenLM/Qwen3-VL**](https://github.com/QwenLM/Qwen3-VL) | Qwen3-VL is the multimodal large language model series developed by Qwen team… | ⭐ 20,367 | +20 | +111 | Jupyter Notebook | `multimodal-reasoning` |
| 17 | [**xlang-ai/OSWorld**](https://github.com/xlang-ai/OSWorld) | [NeurIPS 2024] OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in… | ⭐ 3,338 | +20 | +60 | Python | `agentic-vision` |
| 18 | [**OpenAdaptAI/OpenAdapt**](https://github.com/OpenAdaptAI/OpenAdapt) | The open-source computer-use harness for regulated industries… | ⭐ 1,954 | +19 | +53 | Python | `agentic-vision` |
| 19 | [**OpenBMB/MiniCPM-V**](https://github.com/OpenBMB/MiniCPM-V) | See, hear, and interact on your local devices. | ⭐ 27,288 | +17 | +96 | Python | `multimodal-reasoning` |
| 20 | [**open-mmlab/mmaction2**](https://github.com/open-mmlab/mmaction2) | OpenMMLab's Next Generation Video Understanding Toolbox and Benchmark | ⭐ 5,222 | ≈+15 | — | Python | `video-reasoning` |
| 21 | [**Tencent/WeMM-Video**](https://github.com/Tencent/WeMM-Video) 🆕 | WeMM-Video is a family of omni-modal foundation models by WeChat Vision at Ten… | ⭐ 345 | +14 | +186 | Python | `multimodal-reasoning` `video-reasoning` |
| 22 | [**OmniJev/Flide**](https://github.com/OmniJev/Flide) 🆕 | 🔥🔥 The extremely fast inference engine for Jev-style decision models… | ⭐ 635 | +14 | — | Python | `vision-jev` |
| 23 | [**VisionOPD/Vision-OPD**](https://github.com/VisionOPD/Vision-OPD) | Vision-OPD is a regional-to-global on-policy self-distillation framework that… | ⭐ 363 | ≈+11 | — | Python | `multimodal-reasoning` |
| 24 | [**X-PLUG/MobileAgent**](https://github.com/X-PLUG/MobileAgent) | Mobile-Agent: The Powerful GUI Agent Family | ⭐ 9,463 | +11 | +61 | Python | `agentic-vision` |
| 25 | [**uclanlp/OpenVLHarness**](https://github.com/uclanlp/OpenVLHarness) 🆕 | Official Code for OpenVLHarness: Real-World Visual Agentic Tool‑Use with Multi… | ⭐ 735 | +10 | +118 | Python | `agentic-vision` |
| 26 | [**sqwishai/ippon**](https://github.com/sqwishai/ippon) 🆕 | Run decision models on your Mac, down to 15 ms for 100 tokens of text… | ⭐ 162 | +10 | — | Python | `vision-jev` |
| 27 | [**xlang-ai/OSWorld-V2**](https://github.com/xlang-ai/OSWorld-V2) | OSWorld 2.0: Benchmarking Computer Use Agents on Long-Horizon Real-World Tasks | ⭐ 494 | +9 | +59 | Python | `agentic-vision` |
| 28 | [**alibaba/page-agent**](https://github.com/alibaba/page-agent) | JavaScript in-page GUI agent. Control web interfaces with natural language. | ⭐ 29,810 | +9 | +55 | TypeScript | `agentic-vision` |
| 29 | [**Valen-Team/Valen**](https://github.com/Valen-Team/Valen) 🆕 | Open multimodal decision models, 0.8B to 27B, for text, images and video… | ⭐ 964 | +9 | — | Python | `vision-jev` |
| 30 | [**OmniJev/OneJev**](https://github.com/OmniJev/OneJev) 🆕 | 🚀🚀 A multimodal System One decision model that gives calibrated answers to typ… | ⭐ 338 | +9 | — | Python | `vision-jev` |
| 31 | [**AMAP-ML/LongHorizon-Harness**](https://github.com/AMAP-ML/LongHorizon-Harness) | The long-horizon computer-use harness. Run AI agents across desktop apps and t… | ⭐ 1,940 | +8 | +50 | Python | `agentic-vision` |
| 32 | [**sotayang/Awesome-Streaming-Video-Understanding**](https://github.com/sotayang/Awesome-Streaming-Video-Understanding) | 🔥🔥🔥 [Awesome] Latest Papers, Codes & Datasets on Streaming / Online Video Unde… | ⭐ 519 | +7 | +17 | — | `video-reasoning` |
| 33 | [**bingjunluo/Video-RSI**](https://github.com/bingjunluo/Video-RSI) 🆕 | [arxiv] Video-RSI: Recursive Self-Improvement of Video Understanding Agents vi… | ⭐ 84 | ≈+7 | — | Python | `video-reasoning` |
| 34 | [**Purewhiter/mobilegym**](https://github.com/Purewhiter/mobilegym) | [EMNLP 2026] MobileGym: A Verifiable and Highly Parallel Simulation Platform f… | ⭐ 891 | +6 | +15 | Python | `agentic-vision` |
| 35 | [**deepseek-ai/DeepSeek-VL2**](https://github.com/deepseek-ai/DeepSeek-VL2) | DeepSeek-VL2: Mixture-of-Experts Vision-Language Models for Advanced Multimoda… | ⭐ 5,425 | +5 | +9 | Python | `multimodal-reasoning` |
| 36 | [**MCG-NJU/VideoJev**](https://github.com/MCG-NJU/VideoJev) 🆕 | VideoJev: System One Model for Video Understanding and Interaction | ⭐ 337 | +4 | +19 | Python | `video-reasoning` `vision-jev` |
| 37 | [**inclusionAI/UI-Venus**](https://github.com/inclusionAI/UI-Venus) | UI-Venus is a general-purpose foundation GUI agent for mobile apps… | ⭐ 1,089 | +4 | +5 | HTML | `agentic-vision` |
| 38 | [**dayuwang401/SCR-VL**](https://github.com/dayuwang401/SCR-VL) 🆕 | Reuse the KV cache after mid-context edits in video LLMs (M-RoPE): 1.7–1.8x fa… | ⭐ 498 | +4 | — | Python | `video-reasoning` |
| 39 | [**MassLab-SII/Harness2**](https://github.com/MassLab-SII/Harness2) 🆕 | Harness Tax for GUI Agents — Harness², the first configurable… | ⭐ 184 | +4 | — | Python | `agentic-vision` |
| 40 | [**OSU-NLP-Group/GUI-Agents-Paper-List**](https://github.com/OSU-NLP-Group/GUI-Agents-Paper-List) | Awesome GUI Agent Paper List | ⭐ 947 | +3 | +11 | TypeScript | `agentic-vision` |
| 41 | [**Tencent/UI-Mate**](https://github.com/Tencent/UI-Mate) | Advancing Foundation GUI Agents with In-Context Demonstrations | ⭐ 144 | +3 | +6 | JavaScript | `agentic-vision` |
| 42 | [**TurixAI/TuriX-CUA**](https://github.com/TurixAI/TuriX-CUA) | This is the official website for TuriX Computer-use-Agent | ⭐ 3,180 | +3 | +4 | Python | `agentic-vision` |
| 43 | [**IPADS-SAI/MobiAgent**](https://github.com/IPADS-SAI/MobiAgent) | The Intelligent GUI Agent for Mobile Phones | ⭐ 1,951 | +2 | +13 | Python | `agentic-vision` |
| 44 | [**MadeAgents/mobile-use**](https://github.com/MadeAgents/mobile-use) | MobileUse: an open-source mobile GUI agent for Android phone automation… | ⭐ 284 | +2 | +9 | Python | `agentic-vision` |
| 45 | [**yoloytang/BVB**](https://github.com/yoloytang/BVB) | [ICLR 2027] Offical repo for BVB: Benchmarking Agentic Video Understanding via… | ⭐ 132 | +2 | +8 | Python | `video-reasoning` |
| 46 | [**gokayfem/ComfyUI_VLM_nodes**](https://github.com/gokayfem/ComfyUI_VLM_nodes) | ComfyUI nodes for vision-language models: Qwen3-VL, Moondream 3, Florence-2… | ⭐ 599 | +2 | +6 | Python | `multimodal-reasoning` |
| 47 | [**sotayang/LiveStar**](https://github.com/sotayang/LiveStar) | [NeurIPS'2025] Official repository for "LiveStar: Live Streaming Assistant for… | ⭐ 166 | +2 | +3 | Python | `video-reasoning` |
| 48 | [**HITsz-TMG/Awesome-Large-Multimodal-Reasoning-Models**](https://github.com/HITsz-TMG/Awesome-Large-Multimodal-Reasoning-Models) | The development and future prospects of large multimodal reasoning models. | ⭐ 623 | +2 | +1 | — | `multimodal-reasoning` |
| 49 | [**YUTA-fywoo/jev-gui-delegate**](https://github.com/YUTA-fywoo/jev-gui-delegate) 🆕 | AI-assisted Windows and Chrome GUI delegation for Codex: task contracts… | ⭐ 166 | +2 | — | Python | `vision-jev` |
| 50 | [**Valen-Team/JevalKit**](https://github.com/Valen-Team/JevalKit) 🆕 | Evaluate typed decision models such as Jev and Valen on text… | ⭐ 15 | +2 | — | Python | `vision-jev` |
| 51 | [**Tongyi-MAI/MAI-UI**](https://github.com/Tongyi-MAI/MAI-UI) | Qwen-UI-Agent: Towards Next-Generation Real-World Centric Foundation GUI Agent | ⭐ 2,448 | +1 | +13 | Jupyter Notebook | `agentic-vision` |
| 52 | [**MugheesMehdi07/langvio**](https://github.com/MugheesMehdi07/langvio) | A powerful AI library that bridges Large Language Models (LLMs) with video pro… | ⭐ 412 | +1 | +7 | Python | `video-reasoning` |
| 53 | [**showlab/ShowUI**](https://github.com/showlab/ShowUI) | [CVPR 2025] Open-source, End-to-end, Vision-Language-Action model for GUI Agen… | ⭐ 1,940 | +1 | +6 | Python | `agentic-vision` |
| 54 | [**BBBBchan/DeltaStreamer**](https://github.com/BBBBchan/DeltaStreamer) 🆕 | DeltaStreamer: Towards Human-Like Agentic Streaming Video Understanding | ⭐ 101 | +1 | +6 | Python | `video-reasoning` |
| 55 | [**cambrian-mllm/cambrian-p**](https://github.com/cambrian-mllm/cambrian-p) | Cambrian-P: Pose-Grounded Video Understanding | ⭐ 125 | +1 | +4 | Python | `video-reasoning` |
| 56 | [**bytedance/vidi**](https://github.com/bytedance/vidi) | The official repo for "Vidi: Large Multimodal Models for Video Understanding a… | ⭐ 664 | +1 | +3 | Python | `video-reasoning` |
| 57 | [**TeleAI-UAGI/telemem**](https://github.com/TeleAI-UAGI/telemem) | TeleMem is a high-performance drop-in replacement for Mem0… | ⭐ 499 | +1 | +3 | Python | `video-reasoning` |
| 58 | [**OSU-NLP-Group/UGround**](https://github.com/OSU-NLP-Group/UGround) | [ICLR'25 Oral] UGround: Universal GUI Visual Grounding for GUI Agents | ⭐ 323 | +1 | +2 | Python | `agentic-vision` |
| 59 | [**tongjingqi/Thinking-with-Video**](https://github.com/tongjingqi/Thinking-with-Video) | We introduce 'Thinking with Video', a new paradigm leveraging video generation… | ⭐ 321 | +1 | +2 | Python | `multimodal-reasoning` |
| 60 | [**Computer-use-agents/dart-gui**](https://github.com/Computer-use-agents/dart-gui) | DART-GUI: Efficient Multi-turn RL for GUI Agents via Decoupled Training and Ad… | ⭐ 101 | +1 | +2 | Python | `agentic-vision` |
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
