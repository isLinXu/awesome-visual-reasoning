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
| 1 | [**AliSharjeell/BUADive**](https://github.com/AliSharjeell/BUADive) 🆕 | Ultra Fast Computer Use Agent Built in Rust. Speak while it works… | ⭐ 1,347 | ≈+1,572 | — | Rust | `agentic-vision` |
| 2 | [**OpenBMB/MiniCPM-o**](https://github.com/OpenBMB/MiniCPM-o) | See, listen, and speak while thinking and acting. | ⭐ 27,810 | +471 | — | Python | `multimodal-reasoning` |
| 3 | [**cybopal/PauliBot**](https://github.com/cybopal/PauliBot) 🆕 | Full-duplex omni-modal AI assistant for Computer Use & Robot Use by CyboPal La… | ⭐ 880 | +458 | — | Swift | `multimodal-reasoning` |
| 4 | [**agentex-ai/SonicDecision**](https://github.com/agentex-ai/SonicDecision) 🆕 | 🔱SonicDecision — Pure-JEPA multilingual System-1 decision routing (63.5–327.3… | ⭐ 562 | +427 | — | Python | `vision-jev` |
| 5 | [**vllm-project/vllm-omni**](https://github.com/vllm-project/vllm-omni) | A framework for efficient model inference with omni-modality models | ⭐ 8,744 | +201 | +690 | Python | `multimodal-reasoning` |
| 6 | [**om-ai-lab/VLX-Decide**](https://github.com/om-ai-lab/VLX-Decide) 🆕 | A robust decision model for multimodal agents with MoR | ⭐ 603 | +152 | — | Python | `vision-jev` |
| 7 | [**simular-ai/Agent-S**](https://github.com/simular-ai/Agent-S) | Agent S: the state-of-the-art open source computer use agents | ⭐ 13,389 | +74 | +298 | Swift | `agentic-vision` |
| 8 | [**reacher-z/Awesome-CUA**](https://github.com/reacher-z/Awesome-CUA) 🆕 | Open, source-backed catalog of computer-use agents: reviewed papers… | ⭐ 1,696 | +70 | +219 | Python | `agentic-vision` |
| 9 | [**alibaba/page-agent**](https://github.com/alibaba/page-agent) | JavaScript in-page GUI agent. Control web interfaces with natural language. | ⭐ 29,874 | +65 | +88 | TypeScript | `agentic-vision` |
| 10 | [**primorLee/JEV-WAM**](https://github.com/primorLee/JEV-WAM) 🆕 | JEV-WAM: In-Context Learning from Human Ego Demonstrations | ⭐ 123 | +51 | — | Python | `vision-jev` |
| 11 | [**agent-sh/computer-use-linux**](https://github.com/agent-sh/computer-use-linux) | Native Linux desktop control for AI agents (MCP, Pi… | ⭐ 1,184 | +42 | +207 | Rust | `agentic-vision` |
| 12 | [**simplexai-labs/linger-skydive**](https://github.com/simplexai-labs/linger-skydive) 🆕 | Open-source macOS Skydive plugin & GUI agent engine for Linger (any VLM) | ⭐ 82 | ≈+36 | — | TypeScript | `agentic-vision` |
| 13 | [**QwenLM/Qwen3-VL**](https://github.com/QwenLM/Qwen3-VL) | Qwen3-VL is the multimodal large language model series developed by Qwen team… | ⭐ 20,386 | +21 | +104 | Jupyter Notebook | `multimodal-reasoning` |
| 14 | [**uclanlp/OpenVLHarness**](https://github.com/uclanlp/OpenVLHarness) 🆕 | Official Code for OpenVLHarness: Real-World Visual Agentic Tool‑Use with Multi… | ⭐ 751 | +21 | +11 | Python | `agentic-vision` |
| 15 | [**redai-studio/Relax**](https://github.com/redai-studio/Relax) | An Asynchronous Reinforcement Learning Engine for Omni-Modal Post-Training at… | ⭐ 753 | +18 | +69 | Python | `multimodal-reasoning` |
| 16 | [**xlang-ai/OSWorld**](https://github.com/xlang-ai/OSWorld) | [NeurIPS 2024] OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in… | ⭐ 3,348 | +16 | +67 | Python | `agentic-vision` |
| 17 | [**OthersideAI/self-operating-computer**](https://github.com/OthersideAI/self-operating-computer) | An open-source computer-use AI agent framework… | ⭐ 10,343 | +15 | — | Python | `agentic-vision` |
| 18 | [**microsoft/OmniParser**](https://github.com/microsoft/OmniParser) | A simple screen parsing tool towards pure vision based GUI agent | ⭐ 25,720 | +12 | +55 | Jupyter Notebook | `agentic-vision` |
| 19 | [**OpenMOSS/MOSS-VL**](https://github.com/OpenMOSS/MOSS-VL) | An open-weight 11B model series for long-form and real-time video understandin… | ⭐ 884 | +12 | +39 | C++ | `video-reasoning` |
| 20 | [**OmniJev/Flide**](https://github.com/OmniJev/Flide) 🆕 | 🔥🔥 The extremely fast inference engine for Jev-style decision models… | ⭐ 641 | +12 | — | Python | `vision-jev` |
| 21 | [**OpenAdaptAI/OpenAdapt**](https://github.com/OpenAdaptAI/OpenAdapt) | The open-source computer-use harness for regulated industries… | ⭐ 1,963 | +11 | +55 | Python | `agentic-vision` |
| 22 | [**HKUDS/VideoAgent**](https://github.com/HKUDS/VideoAgent) | [EMNLP2026] "VideoAgent: All-in-One Agentic Framework for Video Understanding… | ⭐ 2,279 | +10 | +96 | Python | `video-reasoning` |
| 23 | [**X-PLUG/MobileAgent**](https://github.com/X-PLUG/MobileAgent) | Mobile-Agent: The Powerful GUI Agent Family | ⭐ 9,472 | +9 | +51 | Python | `agentic-vision` |
| 24 | [**Carol-lyh/Jeveration**](https://github.com/Carol-lyh/Jeveration) 🆕 | [arXiv] Jeveration: System One Models Now Generate… | ⭐ 383 | +9 | — | Python | `vision-jev` |
| 25 | [**Tencent/WeMM-Video**](https://github.com/Tencent/WeMM-Video) 🆕 | WeMM-Video is a family of omni-modal foundation models by WeChat Vision at Ten… | ⭐ 349 | +8 | +74 | Python | `multimodal-reasoning` `video-reasoning` |
| 26 | [**AMAP-ML/LongHorizon-Harness**](https://github.com/AMAP-ML/LongHorizon-Harness) | The long-horizon computer-use harness. Run AI agents across desktop apps and t… | ⭐ 1,945 | +7 | +40 | Python | `agentic-vision` |
| 27 | [**Tongyi-MAI/MAI-UI**](https://github.com/Tongyi-MAI/MAI-UI) | Qwen-UI-Agent: Towards Next-Generation Real-World Centric Foundation GUI Agent | ⭐ 2,454 | +7 | +15 | Jupyter Notebook | `agentic-vision` |
| 28 | [**bingjunluo/Video-RSI**](https://github.com/bingjunluo/Video-RSI) 🆕 | [arxiv] Video-RSI: Recursive Self-Improvement of Video Understanding Agents vi… | ⭐ 90 | +7 | — | Python | `video-reasoning` |
| 29 | [**Valen-Team/Valen**](https://github.com/Valen-Team/Valen) 🆕 | Open multimodal decision models, 0.8B to 27B, for text, images and video… | ⭐ 967 | +5 | — | Python | `vision-jev` |
| 30 | [**Core-Mate/OpenGUI**](https://github.com/Core-Mate/OpenGUI) | OpenGUI is an Android GUI agent framework for phone-use AI that can see… | ⭐ 1,803 | +5 | -20 | HTML | `agentic-vision` |
| 31 | [**MCG-NJU/VideoJev**](https://github.com/MCG-NJU/VideoJev) 🆕 | VideoJev: System One Model for Video Understanding and Interaction | ⭐ 340 | +4 | +17 | Python | `video-reasoning` `vision-jev` |
| 32 | [**open-mmlab/mmaction2**](https://github.com/open-mmlab/mmaction2) | OpenMMLab's Next Generation Video Understanding Toolbox and Benchmark | ⭐ 5,227 | +4 | — | Python | `video-reasoning` |
| 33 | [**SimpleJev/JevAny**](https://github.com/SimpleJev/JevAny) 🆕 | Open infrastructure for training, evaluating… | ⭐ 175 | +4 | — | Python | `vision-jev` |
| 34 | [**sqwishai/ippon**](https://github.com/sqwishai/ippon) 🆕 | Run decision models on your Mac, down to 15 ms for 100 tokens of text… | ⭐ 165 | +4 | — | Python | `vision-jev` |
| 35 | [**lupantech/ScienceQA**](https://github.com/lupantech/ScienceQA) | Data and code for NeurIPS 2022 Paper "Learn to Explain: Multimodal Reasoning v… | ⭐ 741 | ≈+3 | — | Python | `multimodal-reasoning` |
| 36 | [**xiaomi-research/xiaomi-gui**](https://github.com/xiaomi-research/xiaomi-gui) | Xiaomi-GUI: End-to-End Multimodal GUI Agents for the Human × Car × Home Ecosys… | ⭐ 92 | ≈+3 | — | Python | `agentic-vision` |
| 37 | [**IPADS-SAI/MobiAgent**](https://github.com/IPADS-SAI/MobiAgent) | The Intelligent GUI Agent for Mobile Phones | ⭐ 1,955 | +3 | +15 | Python | `agentic-vision` |
| 38 | [**MadeAgents/mobile-use**](https://github.com/MadeAgents/mobile-use) | MobileUse: an open-source mobile GUI agent for Android phone automation… | ⭐ 287 | +3 | +10 | Python | `agentic-vision` |
| 39 | [**yoloytang/BVB**](https://github.com/yoloytang/BVB) | [ICLR 2027] Offical repo for BVB: Benchmarking Agentic Video Understanding via… | ⭐ 135 | +3 | +9 | Python | `video-reasoning` |
| 40 | [**deepseek-ai/DeepSeek-VL2**](https://github.com/deepseek-ai/DeepSeek-VL2) | DeepSeek-VL2: Mixture-of-Experts Vision-Language Models for Advanced Multimoda… | ⭐ 5,426 | +3 | +7 | Python | `multimodal-reasoning` |
| 41 | [**bytedance/vidi**](https://github.com/bytedance/vidi) | The official repo for "Vidi: Large Multimodal Models for Video Understanding a… | ⭐ 667 | +3 | +7 | Python | `video-reasoning` |
| 42 | [**bytedance/Lance**](https://github.com/bytedance/Lance) | A 3B-active-parameter native unified multimodal model for image and video unde… | ⭐ 1,381 | +3 | +6 | Python | `video-reasoning` |
| 43 | [**TeleAI-UAGI/telemem**](https://github.com/TeleAI-UAGI/telemem) | TeleMem is a high-performance drop-in replacement for Mem0… | ⭐ 502 | +3 | +6 | Python | `video-reasoning` |
| 44 | [**VisionOPD/Vision-OPD**](https://github.com/VisionOPD/Vision-OPD) | Vision-OPD is a regional-to-global on-policy self-distillation framework that… | ⭐ 366 | +3 | — | Python | `multimodal-reasoning` |
| 45 | [**OmniJev/OneJev**](https://github.com/OmniJev/OneJev) 🆕 | 🚀🚀 A multimodal System One decision model that gives calibrated answers to typ… | ⭐ 340 | +3 | — | Python | `vision-jev` |
| 46 | [**ThinkFlowLab/system1-agents**](https://github.com/ThinkFlowLab/system1-agents) 🆕 | System 1 decision models (Jev, Laya, Cua-S1) as brain for agents: Browser use… | ⭐ 189 | +3 | — | Python | `vision-jev` |
| 47 | [**OmniJev/PlayJev**](https://github.com/OmniJev/PlayJev) 🆕 | 🚀🚀 A 0.8B JEV-like multimodal model playing GUI games directly from raw pixels… | ⭐ 78 | +3 | — | JavaScript | `vision-jev` |
| 48 | [**sotayang/Awesome-Streaming-Video-Understanding**](https://github.com/sotayang/Awesome-Streaming-Video-Understanding) | 🔥🔥🔥 [Awesome] Latest Papers, Codes & Datasets on Streaming / Online Video Unde… | ⭐ 521 | +2 | +15 | — | `video-reasoning` |
| 49 | [**Purewhiter/mobilegym**](https://github.com/Purewhiter/mobilegym) | [EMNLP 2026] MobileGym: A Verifiable and Highly Parallel Simulation Platform f… | ⭐ 893 | +2 | +14 | Python | `agentic-vision` |
| 50 | [**inclusionAI/UI-Venus**](https://github.com/inclusionAI/UI-Venus) | UI-Venus is a general-purpose foundation GUI agent for mobile apps… | ⭐ 1,089 | +2 | +7 | HTML | `agentic-vision` |
| 51 | [**chekusu/yomado**](https://github.com/chekusu/yomado) 🆕 | Native macOS virtual displays for visual agents… | ⭐ 230 | +2 | +5 | Objective-C | `agentic-vision` |
| 52 | [**zai-org/GLM-V**](https://github.com/zai-org/GLM-V) | GLM-4.6V/4.5V/4.1V-Thinking: Towards Versatile Multimodal Reasoning with Scala… | ⭐ 2,414 | +2 | +4 | Python | `multimodal-reasoning` |
| 53 | [**MugheesMehdi07/langvio**](https://github.com/MugheesMehdi07/langvio) | A powerful AI library that bridges Large Language Models (LLMs) with video pro… | ⭐ 415 | +2 | +4 | Python | `video-reasoning` |
| 54 | [**Khang-9966/Computer-Browser-Phone-Use-Agent-Datasets**](https://github.com/Khang-9966/Computer-Browser-Phone-Use-Agent-Datasets) | This repository hosts a collection of datasets for training and evaluating CUA… | ⭐ 146 | +2 | +3 | — | `agentic-vision` |
| 55 | [**hr98w/jev-visual**](https://github.com/hr98w/jev-visual) 🆕 | An educational Jev-like visual inference experiment on Apple Silicon: shared c… | ⭐ 341 | +2 | — | Python | `vision-jev` |
| 56 | [**YUTA-fywoo/jev-gui-delegate**](https://github.com/YUTA-fywoo/jev-gui-delegate) 🆕 | AI-assisted Windows and Chrome GUI delegation for Codex: task contracts… | ⭐ 166 | +2 | — | Python | `vision-jev` |
| 57 | [**hongliang-wei/jevtrainer**](https://github.com/hongliang-wei/jevtrainer) 🆕 | Easy and Efficient Decision Model Training | ⭐ 29 | +2 | — | Python | `vision-jev` |
| 58 | [**XD111ds/GUI-JEV-REPO**](https://github.com/XD111ds/GUI-JEV-REPO) 🆕 | （无描述） | ⭐ 27 | +2 | — | Python | `vision-jev` |
| 59 | [**OvO11559/llm-arxiv-daily**](https://github.com/OvO11559/llm-arxiv-daily) | Automatically update arXiv papers about LLM Reasoning, LLM Evaluation… | ⭐ 146 | ≈+1 | — | Python | `video-reasoning` |
| 60 | [**dayuwang401/SCR-VL**](https://github.com/dayuwang401/SCR-VL) 🆕 | Reuse the KV cache after mid-context edits in video LLMs (M-RoPE): 1.7–1.8x fa… | ⭐ 499 | +1 | +298 | Python | `video-reasoning` |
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
