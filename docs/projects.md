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
| 1 | [**cybopal/PauliBot**](https://github.com/cybopal/PauliBot) 🆕 | Full-duplex omni-modal AI assistant for Computer Use & Robot Use by CyboPal La… | ⭐ 422 | ≈+328 | — | Swift | `multimodal-reasoning` |
| 2 | [**agentex-ai/SonicDecision**](https://github.com/agentex-ai/SonicDecision) 🆕 | 🔱SonicDecision — Pure-JEPA multilingual System-1 decision routing (63.5–327.3… | ⭐ 135 | ≈+236 | — | Python | `vision-jev` |
| 3 | [**OpenBMB/MiniCPM-o**](https://github.com/OpenBMB/MiniCPM-o) | See, hear and speak while thinking and acting. | ⭐ 27,339 | ≈+181 | — | Python | `multimodal-reasoning` |
| 4 | [**om-ai-lab/VLX-Decide**](https://github.com/om-ai-lab/VLX-Decide) 🆕 | A robust decision model for multimodal agents with MoR | ⭐ 451 | +154 | — | Python | `vision-jev` |
| 5 | [**vllm-project/vllm-omni**](https://github.com/vllm-project/vllm-omni) | A framework for efficient model inference with omni-modality models | ⭐ 8,543 | +117 | +608 | Python | `multimodal-reasoning` |
| 6 | [**simular-ai/Agent-S**](https://github.com/simular-ai/Agent-S) | Agent S: the state-of-the-art open source computer use agents | ⭐ 13,315 | +88 | +281 | Swift | `agentic-vision` |
| 7 | [**primorLee/JEV-WAM**](https://github.com/primorLee/JEV-WAM) 🆕 | JEV-WAM: In-Context Learning from Human Ego Demonstrations | ⭐ 72 | +66 | — | Python | `vision-jev` |
| 8 | [**OthersideAI/self-operating-computer**](https://github.com/OthersideAI/self-operating-computer) | An open-source computer-use AI agent framework… | ⭐ 10,328 | ≈+63 | — | Python | `agentic-vision` |
| 9 | [**agent-sh/computer-use-linux**](https://github.com/agent-sh/computer-use-linux) | Native Linux desktop control for AI agents (MCP, Pi… | ⭐ 1,142 | +58 | +211 | Rust | `agentic-vision` |
| 10 | [**reacher-z/Awesome-CUA**](https://github.com/reacher-z/Awesome-CUA) 🆕 | Open, source-backed catalog of computer-use agents: reviewed papers… | ⭐ 1,626 | +51 | +414 | Python | `agentic-vision` |
| 11 | [**redai-studio/Relax**](https://github.com/redai-studio/Relax) | An Asynchronous Reinforcement Learning Engine for Omni-Modal Post-Training at… | ⭐ 735 | +38 | +56 | Python | `multimodal-reasoning` |
| 12 | [**Carol-lyh/Jeveration**](https://github.com/Carol-lyh/Jeveration) 🆕 | [arXiv] Jeveration: System One Models Now Generate… | ⭐ 374 | +35 | — | Python | `vision-jev` |
| 13 | [**HKUDS/VideoAgent**](https://github.com/HKUDS/VideoAgent) | [EMNLP2026] "VideoAgent: All-in-One Agentic Framework for Video Understanding… | ⭐ 2,269 | +27 | +207 | Python | `video-reasoning` |
| 14 | [**OpenBMB/MiniCPM-V**](https://github.com/OpenBMB/MiniCPM-V) | See, hear, and interact on your local devices. | ⭐ 27,288 | +22 | +100 | Python | `multimodal-reasoning` |
| 15 | [**microsoft/OmniParser**](https://github.com/microsoft/OmniParser) | A simple screen parsing tool towards pure vision based GUI agent | ⭐ 25,708 | +21 | +76 | Jupyter Notebook | `agentic-vision` |
| 16 | [**QwenLM/Qwen3-VL**](https://github.com/QwenLM/Qwen3-VL) | Qwen3-VL is the multimodal large language model series developed by Qwen team… | ⭐ 20,365 | +20 | +115 | Jupyter Notebook | `multimodal-reasoning` |
| 17 | [**OpenAdaptAI/OpenAdapt**](https://github.com/OpenAdaptAI/OpenAdapt) | The open-source computer-use harness for regulated industries… | ⭐ 1,952 | +19 | +52 | Python | `agentic-vision` |
| 18 | [**OpenMOSS/MOSS-VL**](https://github.com/OpenMOSS/MOSS-VL) | An open-weight 11B model series for long-form and real-time video understandin… | ⭐ 872 | +18 | +34 | C++ | `video-reasoning` |
| 19 | [**xlang-ai/OSWorld**](https://github.com/xlang-ai/OSWorld) | [NeurIPS 2024] OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in… | ⭐ 3,332 | +17 | +54 | Python | `agentic-vision` |
| 20 | [**open-mmlab/mmaction2**](https://github.com/open-mmlab/mmaction2) | OpenMMLab's Next Generation Video Understanding Toolbox and Benchmark | ⭐ 5,223 | ≈+16 | — | Python | `video-reasoning` |
| 21 | [**xlang-ai/OSWorld-V2**](https://github.com/xlang-ai/OSWorld-V2) | OSWorld 2.0: Benchmarking Computer Use Agents on Long-Horizon Real-World Tasks | ⭐ 494 | +15 | +62 | Python | `agentic-vision` |
| 22 | [**X-PLUG/MobileAgent**](https://github.com/X-PLUG/MobileAgent) | Mobile-Agent: The Powerful GUI Agent Family | ⭐ 9,463 | +14 | +65 | Python | `agentic-vision` |
| 23 | [**VisionOPD/Vision-OPD**](https://github.com/VisionOPD/Vision-OPD) | Vision-OPD is a regional-to-global on-policy self-distillation framework that… | ⭐ 363 | ≈+11 | — | Python | `multimodal-reasoning` |
| 24 | [**Tencent/WeMM-Video**](https://github.com/Tencent/WeMM-Video) 🆕 | WeMM-Video is a family of omni-modal foundation models by WeChat Vision at Ten… | ⭐ 341 | +10 | +198 | Python | `multimodal-reasoning` `video-reasoning` |
| 25 | [**alibaba/page-agent**](https://github.com/alibaba/page-agent) | JavaScript in-page GUI agent. Control web interfaces with natural language. | ⭐ 29,809 | +10 | +60 | TypeScript | `agentic-vision` |
| 26 | [**OmniJev/Flide**](https://github.com/OmniJev/Flide) 🆕 | 🔥🔥 The extremely fast inference engine for Jev-style decision models… | ⭐ 629 | +9 | — | Python | `vision-jev` |
| 27 | [**sqwishai/ippon**](https://github.com/sqwishai/ippon) 🆕 | Run decision models on your Mac, down to 15 ms for 100 tokens of text… | ⭐ 161 | +9 | — | Python | `vision-jev` |
| 28 | [**OmniJev/OneJev**](https://github.com/OmniJev/OneJev) 🆕 | 🚀🚀 A multimodal System One decision model that gives calibrated answers to typ… | ⭐ 337 | +8 | — | Python | `vision-jev` |
| 29 | [**uclanlp/OpenVLHarness**](https://github.com/uclanlp/OpenVLHarness) 🆕 | Official Code for OpenVLHarness: Real-World Visual Agentic Tool‑Use with Multi… | ⭐ 730 | +7 | +151 | Python | `agentic-vision` |
| 30 | [**AMAP-ML/LongHorizon-Harness**](https://github.com/AMAP-ML/LongHorizon-Harness) | The long-horizon computer-use harness. Run AI agents across desktop apps and t… | ⭐ 1,938 | +7 | +50 | Python | `agentic-vision` |
| 31 | [**sotayang/Awesome-Streaming-Video-Understanding**](https://github.com/sotayang/Awesome-Streaming-Video-Understanding) | 🔥🔥🔥 [Awesome] Latest Papers, Codes & Datasets on Streaming / Online Video Unde… | ⭐ 519 | +7 | +17 | — | `video-reasoning` |
| 32 | [**bingjunluo/Video-RSI**](https://github.com/bingjunluo/Video-RSI) 🆕 | [arxiv] Video-RSI: Recursive Self-Improvement of Video Understanding Agents vi… | ⭐ 83 | ≈+7 | — | Python | `video-reasoning` |
| 33 | [**dayuwang401/SCR-VL**](https://github.com/dayuwang401/SCR-VL) 🆕 | Reuse the KV cache after mid-context edits in video LLMs (M-RoPE): 1.7–1.8x fa… | ⭐ 498 | +6 | — | Python | `video-reasoning` |
| 34 | [**Purewhiter/mobilegym**](https://github.com/Purewhiter/mobilegym) | [EMNLP 2026] MobileGym: A Verifiable and Highly Parallel Simulation Platform f… | ⭐ 891 | +5 | +15 | Python | `agentic-vision` |
| 35 | [**IPADS-SAI/MobiAgent**](https://github.com/IPADS-SAI/MobiAgent) | The Intelligent GUI Agent for Mobile Phones | ⭐ 1,952 | +4 | +15 | Python | `agentic-vision` |
| 36 | [**MCG-NJU/VideoJev**](https://github.com/MCG-NJU/VideoJev) 🆕 | VideoJev: System One Model for Video Understanding and Interaction | ⭐ 336 | +3 | +18 | Python | `video-reasoning` `vision-jev` |
| 37 | [**OSU-NLP-Group/GUI-Agents-Paper-List**](https://github.com/OSU-NLP-Group/GUI-Agents-Paper-List) | Awesome GUI Agent Paper List | ⭐ 946 | +3 | +11 | TypeScript | `agentic-vision` |
| 38 | [**MadeAgents/mobile-use**](https://github.com/MadeAgents/mobile-use) | MobileUse: an open-source mobile GUI agent for Android phone automation… | ⭐ 284 | +3 | +10 | Python | `agentic-vision` |
| 39 | [**deepseek-ai/DeepSeek-VL2**](https://github.com/deepseek-ai/DeepSeek-VL2) | DeepSeek-VL2: Mixture-of-Experts Vision-Language Models for Advanced Multimoda… | ⭐ 5,423 | +3 | +7 | Python | `multimodal-reasoning` |
| 40 | [**Tencent/UI-Mate**](https://github.com/Tencent/UI-Mate) | Advancing Foundation GUI Agents with In-Context Demonstrations | ⭐ 144 | +3 | +6 | JavaScript | `agentic-vision` |
| 41 | [**yoloytang/BVB**](https://github.com/yoloytang/BVB) | [ICLR 2027] Offical repo for BVB: Benchmarking Agentic Video Understanding via… | ⭐ 132 | +2 | +8 | Python | `video-reasoning` |
| 42 | [**MugheesMehdi07/langvio**](https://github.com/MugheesMehdi07/langvio) | A powerful AI library that bridges Large Language Models (LLMs) with video pro… | ⭐ 413 | +2 | +7 | Python | `video-reasoning` |
| 43 | [**gokayfem/ComfyUI_VLM_nodes**](https://github.com/gokayfem/ComfyUI_VLM_nodes) | ComfyUI nodes for vision-language models: Qwen3-VL, Moondream 3, Florence-2… | ⭐ 599 | +2 | +6 | Python | `multimodal-reasoning` |
| 44 | [**BBBBchan/DeltaStreamer**](https://github.com/BBBBchan/DeltaStreamer) 🆕 | DeltaStreamer: Towards Human-Like Agentic Streaming Video Understanding | ⭐ 101 | +2 | +6 | Python | `video-reasoning` |
| 45 | [**inclusionAI/UI-Venus**](https://github.com/inclusionAI/UI-Venus) | UI-Venus is a general-purpose foundation GUI agent for mobile apps… | ⭐ 1,087 | +2 | +3 | HTML | `agentic-vision` |
| 46 | [**sotayang/LiveStar**](https://github.com/sotayang/LiveStar) | [NeurIPS'2025] Official repository for "LiveStar: Live Streaming Assistant for… | ⭐ 166 | +2 | +3 | Python | `video-reasoning` |
| 47 | [**TurixAI/TuriX-CUA**](https://github.com/TurixAI/TuriX-CUA) | This is the official website for TuriX Computer-use-Agent | ⭐ 3,179 | +2 | +2 | Python | `agentic-vision` |
| 48 | [**digiteinfotech/kairon**](https://github.com/digiteinfotech/kairon) | Agentic AI platform that harnesses Visual Agents Chaining to build proactive d… | ⭐ 285 | +2 | +2 | Python | `agentic-vision` |
| 49 | [**OmniJev/PlayJev**](https://github.com/OmniJev/PlayJev) 🆕 | 🚀🚀 A 0.8B JEV-like multimodal model playing GUI games directly from raw pixels… | ⭐ 75 | +2 | — | JavaScript | `vision-jev` |
| 50 | [**Valen-Team/JevalKit**](https://github.com/Valen-Team/JevalKit) 🆕 | Evaluate typed decision models such as Jev and Valen on text… | ⭐ 15 | +2 | — | Python | `vision-jev` |
| 51 | [**OpenGVLab/InternVL**](https://github.com/OpenGVLab/InternVL) | [CVPR 2024 Oral] InternVL Family: A Pioneering Open-Source Alternative to GPT-… | ⭐ 10,178 | +1 | +6 | Python | `multimodal-reasoning` |
| 52 | [**showlab/ShowUI**](https://github.com/showlab/ShowUI) | [CVPR 2025] Open-source, End-to-end, Vision-Language-Action model for GUI Agen… | ⭐ 1,940 | +1 | +6 | Python | `agentic-vision` |
| 53 | [**cambrian-mllm/cambrian-p**](https://github.com/cambrian-mllm/cambrian-p) | Cambrian-P: Pose-Grounded Video Understanding | ⭐ 125 | +1 | +4 | Python | `video-reasoning` |
| 54 | [**kwai/MemGUI-Agent**](https://github.com/kwai/MemGUI-Agent) | [ICLR 2027] MemGUI-Agent: An End-to-End Long-Horizon Mobile GUI Agent with Pro… | ⭐ 100 | +1 | +4 | Python | `agentic-vision` |
| 55 | [**bytedance/vidi**](https://github.com/bytedance/vidi) | The official repo for "Vidi: Large Multimodal Models for Video Understanding a… | ⭐ 664 | +1 | +3 | Python | `video-reasoning` |
| 56 | [**TeleAI-UAGI/telemem**](https://github.com/TeleAI-UAGI/telemem) | TeleMem is a high-performance drop-in replacement for Mem0… | ⭐ 499 | +1 | +3 | Python | `video-reasoning` |
| 57 | [**tongjingqi/Thinking-with-Video**](https://github.com/tongjingqi/Thinking-with-Video) | We introduce 'Thinking with Video', a new paradigm leveraging video generation… | ⭐ 321 | +1 | +2 | Python | `multimodal-reasoning` |
| 58 | [**Computer-use-agents/dart-gui**](https://github.com/Computer-use-agents/dart-gui) | DART-GUI: Efficient Multi-turn RL for GUI Agents via Decoupled Training and Ad… | ⭐ 101 | +1 | +2 | Python | `agentic-vision` |
| 59 | [**mbzuai-oryx/Video-ChatGPT**](https://github.com/mbzuai-oryx/Video-ChatGPT) | [ACL 2024 🔥] Video-ChatGPT is a video conversation model capable of generating… | ⭐ 1,518 | +1 | +1 | Python | `video-reasoning` |
| 60 | [**huggingface/screensuite**](https://github.com/huggingface/screensuite) | ScreenSuite - The most comprehensive benchmarking suite for GUI Agents! | ⭐ 153 | +1 | +1 | Python | `agentic-vision` |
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
