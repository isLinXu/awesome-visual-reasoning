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
| 1 | [**vercel-labs/agent-desktop**](https://github.com/vercel-labs/agent-desktop) | Computer use CLI for AI agents | ⭐ 27,966 | +1,190 | +14,450 | Rust | `agentic-vision` |
| 2 | [**trycua/cua**](https://github.com/trycua/cua) | Scale computer-use 2.0 with open-source drivers, cross-OS sandboxes… | ⭐ 34,043 | +1,087 | +2,344 | Rust | `agentic-vision` |
| 3 | [**ComputerUseAgent/AutoCua**](https://github.com/ComputerUseAgent/AutoCua) 🆕 | Automate with computer use agent (ComputerUse / CUA) for macOS, Windows… | ⭐ 1,543 | +240 | +337 | Rust | `agentic-vision` |
| 4 | [**reacher-z/Awesome-CUA**](https://github.com/reacher-z/Awesome-CUA) 🆕 | Open, source-backed catalog of computer-use agents: reviewed papers… | ⭐ 1,500 | +201 | +1,060 | Python | `agentic-vision` |
| 5 | [**scofield7419/Video-of-Thought**](https://github.com/scofield7419/Video-of-Thought) | Video Chain of Thought, Codes for ICML 2024 paper: "Video-of-Thought: Step-by-… | ⭐ 1,179 | +198 | — | Python | `video-reasoning` |
| 6 | [**w01fb0ss/PiBot**](https://github.com/w01fb0ss/PiBot) 🆕 | Tell Pi what you need: a local-first AI agent team works on your own computer… | ⭐ 832 | +194 | — | TypeScript | `agentic-vision` |
| 7 | [**dayuwang401/SCR-VL**](https://github.com/dayuwang401/SCR-VL) 🆕 | Reuse the KV cache after mid-context edits in video LLMs (M-RoPE): 1.7–1.8x fa… | ⭐ 278 | ≈+177 | — | Python | `video-reasoning` |
| 8 | [**netease-youdao/LobsterAI**](https://github.com/netease-youdao/LobsterAI) | Open-source, local-first desktop AI agent powered by DeepSeek Harness (DSH) —… | ⭐ 6,241 | ≈+148 | — | TypeScript | `agentic-vision` |
| 9 | [**HKUDS/VideoAgent**](https://github.com/HKUDS/VideoAgent) | [EMNLP2026] "VideoAgent: All-in-One Agentic Framework for Video Understanding… | ⭐ 2,206 | +141 | +205 | Python | `video-reasoning` |
| 10 | [**vllm-project/vllm-omni**](https://github.com/vllm-project/vllm-omni) | A framework for efficient model inference with omni-modality models | ⭐ 8,099 | +125 | +575 | Python | `multimodal-reasoning` |
| 11 | [**uclanlp/OpenVLHarness**](https://github.com/uclanlp/OpenVLHarness) 🆕 | Official Code for OpenVLHarness: Real-World Visual Agentic Tool‑Use with Multi… | ⭐ 740 | +100 | +367 | Python | `agentic-vision` |
| 12 | [**Tencent/WeMM-Video**](https://github.com/Tencent/WeMM-Video) 🆕 | WeMM-Video is a family of omni-modal foundation models by WeChat Vision at Ten… | ⭐ 292 | +98 | — | Python | `multimodal-reasoning` `video-reasoning` |
| 13 | [**simular-ai/Agent-S**](https://github.com/simular-ai/Agent-S) | Agent S: the state-of-the-art open source computer use agents | ⭐ 13,106 | +53 | +239 | Python | `agentic-vision` |
| 14 | [**agent-sh/computer-use-linux**](https://github.com/agent-sh/computer-use-linux) | Native Linux desktop control for AI agents (MCP, Pi… | ⭐ 985 | +37 | +191 | Rust | `agentic-vision` |
| 15 | [**QwenLM/Qwen3-VL**](https://github.com/QwenLM/Qwen3-VL) | Qwen3-VL is the multimodal large language model series developed by Qwen team… | ⭐ 20,296 | +34 | +133 | Jupyter Notebook | `multimodal-reasoning` |
| 16 | [**alibaba/page-agent**](https://github.com/alibaba/page-agent) | JavaScript in-page GUI agent. Control web interfaces with natural language. | ⭐ 29,794 | +27 | +168 | TypeScript | `agentic-vision` |
| 17 | [**OpenBMB/MiniCPM-V**](https://github.com/OpenBMB/MiniCPM-V) | See, hear, and interact on your local devices. | ⭐ 27,228 | +24 | +160 | Python | `multimodal-reasoning` |
| 18 | [**microsoft/OmniParser**](https://github.com/microsoft/OmniParser) | A simple screen parsing tool towards pure vision based GUI agent | ⭐ 25,668 | +20 | +62 | Jupyter Notebook | `agentic-vision` |
| 19 | [**Hacker-Valley-Media/Interceptor**](https://github.com/Hacker-Valley-Media/Interceptor) | Browser automation and computer use for AI agents… | ⭐ 667 | +18 | +73 | TypeScript | `agentic-vision` |
| 20 | [**X-PLUG/MobileAgent**](https://github.com/X-PLUG/MobileAgent) | Mobile-Agent: The Powerful GUI Agent Family | ⭐ 9,425 | +17 | +68 | Python | `agentic-vision` |
| 21 | [**Tongyi-MAI/OpenGCUA**](https://github.com/Tongyi-MAI/OpenGCUA) 🆕 | An open-source stack for generalist computer-use agents… | ⭐ 638 | +16 | +56 | HTML | `agentic-vision` |
| 22 | [**AMAP-ML/LongHorizon-Harness**](https://github.com/AMAP-ML/LongHorizon-Harness) | The long-horizon computer-use harness. Run AI agents across desktop apps and t… | ⭐ 1,909 | +15 | +69 | Python | `agentic-vision` |
| 23 | [**OpenAdaptAI/OpenAdapt**](https://github.com/OpenAdaptAI/OpenAdapt) | Compile, verify, and self-heal any GUI workflow or AI agent… | ⭐ 1,913 | +11 | +49 | Python | `agentic-vision` |
| 24 | [**xlang-ai/OSWorld-V2**](https://github.com/xlang-ai/OSWorld-V2) | OSWorld 2.0: Benchmarking Computer Use Agents on Long-Horizon Real-World Tasks | ⭐ 446 | +9 | +40 | Python | `agentic-vision` |
| 25 | [**PolyU-VCLab/OmniCompass**](https://github.com/PolyU-VCLab/OmniCompass) 🆕 | OmniCompass: A Holistic Benchmark for Omni-Modal Video Grounding and Understan… | ⭐ 151 | +9 | +14 | Python | `multimodal-reasoning` |
| 26 | [**MCG-NJU/VideoJev**](https://github.com/MCG-NJU/VideoJev) 🆕 | VideoJev: System One Model for Video Understanding and Interaction | ⭐ 326 | +8 | +37 | Python | `video-reasoning` |
| 27 | [**xlang-ai/OSWorld**](https://github.com/xlang-ai/OSWorld) | [NeurIPS 2024] OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in… | ⭐ 3,285 | +7 | +34 | Python | `agentic-vision` |
| 28 | [**OpenMOSS/MOSS-VL**](https://github.com/OpenMOSS/MOSS-VL) | An open-weight 11B model series for long-form and real-time video understandin… | ⭐ 847 | +7 | +33 | C++ | `video-reasoning` |
| 29 | [**e2b-dev/open-computer-use**](https://github.com/e2b-dev/open-computer-use) | AI computer use powered by open source LLMs and E2B Desktop Sandbox | ⭐ 2,423 | +7 | +24 | Python | `agentic-vision` |
| 30 | [**skalesapp/skales**](https://github.com/skalesapp/skales) | Personal AI agent harness for macOS, Windows, Linux, Android & iOS… | ⭐ 2,246 | +7 | +20 | — | `agentic-vision` |
| 31 | [**redai-studio/Relax**](https://github.com/redai-studio/Relax) | An Asynchronous Reinforcement Learning Engine for Omni-Modal Post-Training at… | ⭐ 686 | +7 | +18 | Python | `multimodal-reasoning` |
| 32 | [**heshuting555/Awesome-Visual-Agent**](https://github.com/heshuting555/Awesome-Visual-Agent) 🆕 | Visual Agents in the Era of Self-Evolution: Toward Recursive Self-Improvement | ⭐ 85 | ≈+7 | — | — | `agentic-vision` |
| 33 | [**sotayang/Awesome-Streaming-Video-Understanding**](https://github.com/sotayang/Awesome-Streaming-Video-Understanding) | 🔥🔥🔥 [Awesome] Latest Papers, Codes & Datasets on Streaming / Online Video Unde… | ⭐ 508 | +5 | +20 | — | `video-reasoning` |
| 34 | [**Tongyi-MAI/MAI-UI**](https://github.com/Tongyi-MAI/MAI-UI) | Qwen-UI-Agent: Towards Next-Generation Real-World Centric Foundation GUI Agent | ⭐ 2,440 | +5 | +12 | Jupyter Notebook | `agentic-vision` |
| 35 | [**OpenGVLab/InternVL**](https://github.com/OpenGVLab/InternVL) | [CVPR 2024 Oral] InternVL Family: A Pioneering Open-Source Alternative to GPT-… | ⭐ 10,177 | +5 | +3 | Python | `multimodal-reasoning` |
| 36 | [**om-ai-lab/VLX-VR**](https://github.com/om-ai-lab/VLX-VR) 🆕 | SDK to use VLX-VR: An Agentic-Aware Video Reasoning Model | ⭐ 87 | +5 | — | Jupyter Notebook | `video-reasoning` |
| 37 | [**MugheesMehdi07/langvio**](https://github.com/MugheesMehdi07/langvio) | A powerful AI library that bridges Large Language Models (LLMs) with video pro… | ⭐ 411 | +5 | -23 | Python | `video-reasoning` |
| 38 | [**ctoldigital/axuse**](https://github.com/ctoldigital/axuse) 🆕 | Accessibility-first browser & computer use for AI agents — one MCP server for… | ⭐ 816 | +4 | +42 | JavaScript | `agentic-vision` |
| 39 | [**deepseek-ai/DeepSeek-VL2**](https://github.com/deepseek-ai/DeepSeek-VL2) | DeepSeek-VL2: Mixture-of-Experts Vision-Language Models for Advanced Multimoda… | ⭐ 5,420 | +4 | +25 | Python | `multimodal-reasoning` |
| 40 | [**teee000/LiLa-WAM**](https://github.com/teee000/LiLa-WAM) | LiLa-WAM: Lightweight Latent Reasoning World-Action Model for Robotic Manipula… | ⭐ 173 | +4 | +12 | Python | `latent-visual-reasoning` |
| 41 | [**bytedance/Lance**](https://github.com/bytedance/Lance) | A 3B-active-parameter native unified multimodal model for image and video unde… | ⭐ 1,376 | +4 | +11 | Python | `video-reasoning` |
| 42 | [**Purewhiter/mobilegym**](https://github.com/Purewhiter/mobilegym) | [EMNLP 2026] MobileGym: A Verifiable and Highly Parallel Simulation Platform f… | ⭐ 880 | +3 | +30 | Python | `agentic-vision` |
| 43 | [**Tencent/UI-Mate**](https://github.com/Tencent/UI-Mate) 🆕 | Advancing Foundation GUI Agents with In-Context Demonstrations | ⭐ 141 | +3 | +26 | JavaScript | `agentic-vision` |
| 44 | [**Core-Mate/OpenGUI**](https://github.com/Core-Mate/OpenGUI) | OpenGUI is an Android GUI agent framework for phone-use AI that can see… | ⭐ 1,823 | +3 | +16 | HTML | `agentic-vision` |
| 45 | [**chekusu/yomado**](https://github.com/chekusu/yomado) 🆕 | Native macOS virtual displays for visual agents… | ⭐ 225 | +3 | +12 | Objective-C | `agentic-vision` |
| 46 | [**IPADS-SAI/MobiAgent**](https://github.com/IPADS-SAI/MobiAgent) | The Intelligent GUI Agent for Mobile Phones | ⭐ 1,941 | +3 | +6 | Python | `agentic-vision` |
| 47 | [**SeerRay-Lab/Xiaomi-GUI**](https://github.com/SeerRay-Lab/Xiaomi-GUI) | [Technical Report] An End-to-End Multimodal GUI Agent for Real Mobile Environm… | ⭐ 93 | +3 | +4 | Python | `agentic-vision` |
| 48 | [**microsoft/fara**](https://github.com/microsoft/fara) | Fara1.5 – A family of frontier computer use agent models | ⭐ 6,262 | +2 | +19 | Python | `agentic-vision` |
| 49 | [**yoloytang/BVB**](https://github.com/yoloytang/BVB) | BVB: Benchmarking Agentic Video Understanding via Programmatic Reconstruction… | ⭐ 126 | +2 | +6 | Python | `video-reasoning` |
| 50 | [**kwai/MemGUI-Agent**](https://github.com/kwai/MemGUI-Agent) | Official code for "MemGUI-Agent: An End-to-End Long-Horizon Mobile GUI Agent w… | ⭐ 98 | +2 | +5 | Python | `agentic-vision` |
| 51 | [**kwai/MobileForge**](https://github.com/kwai/MobileForge) | [AAAI 2027] MobileForge: Annotation-Free Adaptation for Mobile GUI Agents with… | ⭐ 88 | +2 | +5 | Python | `agentic-vision` |
| 52 | [**gokayfem/ComfyUI_VLM_nodes**](https://github.com/gokayfem/ComfyUI_VLM_nodes) | ComfyUI nodes for vision-language models: Qwen3-VL, Moondream 3, Florence-2… | ⭐ 595 | +2 | +4 | Python | `multimodal-reasoning` |
| 53 | [**OSU-NLP-Group/UGround**](https://github.com/OSU-NLP-Group/UGround) | [ICLR'25 Oral] UGround: Universal GUI Visual Grounding for GUI Agents | ⭐ 322 | +2 | +1 | Python | `agentic-vision` |
| 54 | [**MadeAgents/mobile-use**](https://github.com/MadeAgents/mobile-use) | MobileUse: an open-source mobile GUI agent for Android phone automation… | ⭐ 277 | +1 | +23 | Python | `agentic-vision` |
| 55 | [**zhaochen0110/Awesome_Think_With_Images**](https://github.com/zhaochen0110/Awesome_Think_With_Images) | Resources and paper list for "Thinking with Images for LVLMs"… | ⭐ 1,524 | +1 | +7 | — | `latent-visual-reasoning` |
| 56 | [**ZJU-REAL/ClawGUI**](https://github.com/ZJU-REAL/ClawGUI) | Build, Evaluate, and Deploy GUI Agents — online RL training… | ⭐ 1,376 | +1 | +7 | Python | `agentic-vision` |
| 57 | [**BBBBchan/DeltaStreamer**](https://github.com/BBBBchan/DeltaStreamer) 🆕 | DeltaStreamer: Towards Human-Like Agentic Streaming Video Understanding | ⭐ 96 | +1 | +7 | Python | `video-reasoning` |
| 58 | [**mrpulor-gh/nuphus-mcp**](https://github.com/mrpulor-gh/nuphus-mcp) | Desktop automation MCP server — computer use for any AI agent: control screen… | ⭐ 337 | +1 | +6 | Rust | `agentic-vision` |
| 59 | [**zai-org/GLM-V**](https://github.com/zai-org/GLM-V) | GLM-4.6V/4.5V/4.1V-Thinking: Towards Versatile Multimodal Reasoning with Scala… | ⭐ 2,410 | +1 | +5 | Python | `multimodal-reasoning` |
| 60 | [**yuruotong1/autoMate**](https://github.com/yuruotong1/autoMate) | Like Manus, Computer Use Agent(CUA) and Omniparser… | ⭐ 4,010 | +1 | +4 | Python | `agentic-vision` |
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
