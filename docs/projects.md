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
| 1 | [**trycua/cua**](https://github.com/trycua/cua) | Scale computer-use 2.0 with open-source drivers, cross-OS sandboxes… | ⭐ 35,220 | +1,428 | +3,177 | Rust | `agentic-vision` |
| 2 | [**vercel-labs/agent-desktop**](https://github.com/vercel-labs/agent-desktop) | Computer use CLI for AI agents | ⭐ 28,610 | +817 | +8,713 | Rust | `agentic-vision` |
| 3 | [**dayuwang401/SCR-VL**](https://github.com/dayuwang401/SCR-VL) 🆕 | Reuse the KV cache after mid-context edits in video LLMs (M-RoPE): 1.7–1.8x fa… | ⭐ 456 | +220 | — | Python | `video-reasoning` |
| 4 | [**vllm-project/vllm-omni**](https://github.com/vllm-project/vllm-omni) | A framework for efficient model inference with omni-modality models | ⭐ 8,235 | +158 | +597 | Python | `multimodal-reasoning` |
| 5 | [**MassLab-SII/Harness2**](https://github.com/MassLab-SII/Harness2) 🆕 | Harness Tax for GUI Agents — Harness², the first configurable… | ⭐ 182 | ≈+142 | — | Python | `agentic-vision` |
| 6 | [**ComputerUseAgent/AutoCua**](https://github.com/ComputerUseAgent/AutoCua) 🆕 | Automate with computer use agent (ComputerUse / CUA) for macOS, Windows… | ⭐ 1,645 | +128 | +548 | Rust | `agentic-vision` |
| 7 | [**w01fb0ss/PiBot**](https://github.com/w01fb0ss/PiBot) 🆕 | Tell Pi what you need: a local-first AI agent team works on your own computer… | ⭐ 925 | +123 | — | TypeScript | `agentic-vision` |
| 8 | [**reacher-z/Awesome-CUA**](https://github.com/reacher-z/Awesome-CUA) 🆕 | Open, source-backed catalog of computer-use agents: reviewed papers… | ⭐ 1,565 | +78 | +943 | Python | `agentic-vision` |
| 9 | [**simular-ai/Agent-S**](https://github.com/simular-ai/Agent-S) | Agent S: the state-of-the-art open source computer use agents | ⭐ 13,144 | +47 | +232 | Swift | `agentic-vision` |
| 10 | [**HKUDS/VideoAgent**](https://github.com/HKUDS/VideoAgent) | [EMNLP2026] "VideoAgent: All-in-One Agentic Framework for Video Understanding… | ⭐ 2,225 | +38 | +190 | Python | `video-reasoning` |
| 11 | [**agent-sh/computer-use-linux**](https://github.com/agent-sh/computer-use-linux) | Native Linux desktop control for AI agents (MCP, Pi… | ⭐ 1,010 | +30 | +179 | Rust | `agentic-vision` |
| 12 | [**netease-youdao/LobsterAI**](https://github.com/netease-youdao/LobsterAI) | Open-source, local-first desktop AI agent powered by DeepSeek Harness (DSH) —… | ⭐ 6,260 | +24 | — | TypeScript | `agentic-vision` |
| 13 | [**Tencent/WeMM-Video**](https://github.com/Tencent/WeMM-Video) 🆕 | WeMM-Video is a family of omni-modal foundation models by WeChat Vision at Ten… | ⭐ 310 | +23 | — | Python | `multimodal-reasoning` `video-reasoning` |
| 14 | [**QwenLM/Qwen3-VL**](https://github.com/QwenLM/Qwen3-VL) | Qwen3-VL is the multimodal large language model series developed by Qwen team… | ⭐ 20,312 | +21 | +130 | Jupyter Notebook | `multimodal-reasoning` |
| 15 | [**Hacker-Valley-Media/Interceptor**](https://github.com/Hacker-Valley-Media/Interceptor) | Browser automation and computer use for AI agents… | ⭐ 682 | +17 | +70 | TypeScript | `agentic-vision` |
| 16 | [**X-PLUG/MobileAgent**](https://github.com/X-PLUG/MobileAgent) | Mobile-Agent: The Powerful GUI Agent Family | ⭐ 9,439 | +15 | +67 | Python | `agentic-vision` |
| 17 | [**OpenBMB/MiniCPM-V**](https://github.com/OpenBMB/MiniCPM-V) | See, hear, and interact on your local devices. | ⭐ 27,240 | +14 | +135 | Python | `multimodal-reasoning` |
| 18 | [**microsoft/OmniParser**](https://github.com/microsoft/OmniParser) | A simple screen parsing tool towards pure vision based GUI agent | ⭐ 25,679 | +13 | +64 | Jupyter Notebook | `agentic-vision` |
| 19 | [**xlang-ai/OSWorld**](https://github.com/xlang-ai/OSWorld) | [NeurIPS 2024] OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in… | ⭐ 3,295 | +13 | +39 | Python | `agentic-vision` |
| 20 | [**QwenLM/open-computer-use**](https://github.com/QwenLM/open-computer-use) | MCP-based Computer Use service for Qwen Code and any AI agent — controls macOS… | ⭐ 343 | ≈+13 | — | Rust | `agentic-vision` |
| 21 | [**alibaba/page-agent**](https://github.com/alibaba/page-agent) | JavaScript in-page GUI agent. Control web interfaces with natural language. | ⭐ 29,803 | +12 | +152 | TypeScript | `agentic-vision` |
| 22 | [**AMAP-ML/LongHorizon-Harness**](https://github.com/AMAP-ML/LongHorizon-Harness) | The long-horizon computer-use harness. Run AI agents across desktop apps and t… | ⭐ 1,920 | +11 | +58 | Python | `agentic-vision` |
| 23 | [**Tongyi-MAI/OpenGCUA**](https://github.com/Tongyi-MAI/OpenGCUA) 🆕 | An open-source stack for generalist computer-use agents… | ⭐ 643 | +10 | +48 | HTML | `agentic-vision` |
| 24 | [**redai-studio/Relax**](https://github.com/redai-studio/Relax) | An Asynchronous Reinforcement Learning Engine for Omni-Modal Post-Training at… | ⭐ 694 | +9 | +19 | Python | `multimodal-reasoning` |
| 25 | [**uclanlp/OpenVLHarness**](https://github.com/uclanlp/OpenVLHarness) 🆕 | Official Code for OpenVLHarness: Real-World Visual Agentic Tool‑Use with Multi… | ⭐ 748 | +8 | +317 | Python | `agentic-vision` |
| 26 | [**OpenAdaptAI/OpenAdapt**](https://github.com/OpenAdaptAI/OpenAdapt) | Compile, verify, and self-heal any GUI workflow or AI agent… | ⭐ 1,918 | +8 | +49 | Python | `agentic-vision` |
| 27 | [**heshuting555/Awesome-Visual-Agent**](https://github.com/heshuting555/Awesome-Visual-Agent) 🆕 | Visual Agents in the Era of Self-Evolution: Toward Recursive Self-Improvement | ⭐ 88 | ≈+7 | — | — | `agentic-vision` |
| 28 | [**xlang-ai/OSWorld-V2**](https://github.com/xlang-ai/OSWorld-V2) | OSWorld 2.0: Benchmarking Computer Use Agents on Long-Horizon Real-World Tasks | ⭐ 451 | +6 | +39 | Python | `agentic-vision` |
| 29 | [**MCG-NJU/VideoJev**](https://github.com/MCG-NJU/VideoJev) 🆕 | VideoJev: System One Model for Video Understanding and Interaction | ⭐ 330 | +6 | +31 | Python | `video-reasoning` |
| 30 | [**OpenGVLab/InternVL**](https://github.com/OpenGVLab/InternVL) | [CVPR 2024 Oral] InternVL Family: A Pioneering Open-Source Alternative to GPT-… | ⭐ 10,183 | +6 | +14 | Python | `multimodal-reasoning` |
| 31 | [**MadeAgents/mobile-use**](https://github.com/MadeAgents/mobile-use) | MobileUse: an open-source mobile GUI agent for Android phone automation… | ⭐ 281 | +4 | +17 | Python | `agentic-vision` |
| 32 | [**Tongyi-MAI/MAI-UI**](https://github.com/Tongyi-MAI/MAI-UI) | Qwen-UI-Agent: Towards Next-Generation Real-World Centric Foundation GUI Agent | ⭐ 2,444 | +4 | +16 | Jupyter Notebook | `agentic-vision` |
| 33 | [**yuruotong1/autoMate**](https://github.com/yuruotong1/autoMate) | Like Manus, Computer Use Agent(CUA) and Omniparser… | ⭐ 4,014 | +4 | +6 | Python | `agentic-vision` |
| 34 | [**OpenMOSS/MOSS-VL**](https://github.com/OpenMOSS/MOSS-VL) | An open-weight 11B model series for long-form and real-time video understandin… | ⭐ 849 | +3 | +24 | C++ | `video-reasoning` |
| 35 | [**e2b-dev/open-computer-use**](https://github.com/e2b-dev/open-computer-use) | AI computer use powered by open source LLMs and E2B Desktop Sandbox | ⭐ 2,426 | +3 | +19 | Python | `agentic-vision` |
| 36 | [**ctoldigital/axuse**](https://github.com/ctoldigital/axuse) 🆕 | Accessibility-first browser & computer use for AI agents — one MCP server for… | ⭐ 819 | +3 | +16 | JavaScript | `agentic-vision` |
| 37 | [**sotayang/Awesome-Streaming-Video-Understanding**](https://github.com/sotayang/Awesome-Streaming-Video-Understanding) | 🔥🔥🔥 [Awesome] Latest Papers, Codes & Datasets on Streaming / Online Video Unde… | ⭐ 510 | +3 | +15 | — | `video-reasoning` |
| 38 | [**Tsinghua-MARS-Lab/OMG**](https://github.com/Tsinghua-MARS-Lab/OMG) | Official repository for "OMG: Omni-Modal Motion Generation for Generalist Huma… | ⭐ 128 | +3 | +4 | Python | `multimodal-reasoning` |
| 39 | [**scofield7419/Video-of-Thought**](https://github.com/scofield7419/Video-of-Thought) | Video Chain of Thought, Codes for ICML 2024 paper: "Video-of-Thought: Step-by-… | ⭐ 1,179 | +3 | — | Python | `video-reasoning` |
| 40 | [**oss-invisible/playwright_mcp**](https://github.com/oss-invisible/playwright_mcp) 🆕 | invisible playwright mcp: Playwright MCP server undetected by anti-bots and ca… | ⭐ 695 | +3 | — | Python | `agentic-vision` |
| 41 | [**aiming-lab/WebHarbor**](https://github.com/aiming-lab/WebHarbor) | WebHarbor: Docking Real Websites for Evolving GUI Agent Environments | ⭐ 81 | ≈+3 | — | Python | `agentic-vision` |
| 42 | [**Core-Mate/OpenGUI**](https://github.com/Core-Mate/OpenGUI) | OpenGUI is an Android GUI agent framework for phone-use AI that can see… | ⭐ 1,825 | +2 | +18 | HTML | `agentic-vision` |
| 43 | [**teee000/LiLa-WAM**](https://github.com/teee000/LiLa-WAM) | LiLa-WAM: Lightweight Latent Reasoning World-Action Model for Robotic Manipula… | ⭐ 175 | +2 | +12 | Python | `latent-visual-reasoning` |
| 44 | [**OSU-NLP-Group/GUI-Agents-Paper-List**](https://github.com/OSU-NLP-Group/GUI-Agents-Paper-List) | Awesome GUI Agent Paper List | ⭐ 937 | +2 | +10 | TypeScript | `agentic-vision` |
| 45 | [**zai-org/GLM-V**](https://github.com/zai-org/GLM-V) | GLM-4.6V/4.5V/4.1V-Thinking: Towards Versatile Multimodal Reasoning with Scala… | ⭐ 2,412 | +2 | +8 | Python | `multimodal-reasoning` |
| 46 | [**showlab/ShowUI**](https://github.com/showlab/ShowUI) | [CVPR 2025] Open-source, End-to-end, Vision-Language-Action model for GUI Agen… | ⭐ 1,936 | +2 | +7 | Python | `agentic-vision` |
| 47 | [**gokayfem/ComfyUI_VLM_nodes**](https://github.com/gokayfem/ComfyUI_VLM_nodes) | ComfyUI nodes for vision-language models: Qwen3-VL, Moondream 3, Florence-2… | ⭐ 597 | +2 | +5 | Python | `multimodal-reasoning` |
| 48 | [**TeleAI-UAGI/telemem**](https://github.com/TeleAI-UAGI/telemem) | TeleMem is a high-performance drop-in replacement for Mem0… | ⭐ 498 | +2 | +5 | Python | `video-reasoning` |
| 49 | [**cambrian-mllm/cambrian-p**](https://github.com/cambrian-mllm/cambrian-p) | Cambrian-P: Pose-Grounded Video Understanding | ⭐ 122 | +2 | +1 | Python | `video-reasoning` |
| 50 | [**Purewhiter/mobilegym**](https://github.com/Purewhiter/mobilegym) | [EMNLP 2026] MobileGym: A Verifiable and Highly Parallel Simulation Platform f… | ⭐ 880 | +1 | +24 | Python | `agentic-vision` |
| 51 | [**deepseek-ai/DeepSeek-VL2**](https://github.com/deepseek-ai/DeepSeek-VL2) | DeepSeek-VL2: Mixture-of-Experts Vision-Language Models for Advanced Multimoda… | ⭐ 5,421 | +1 | +20 | Python | `multimodal-reasoning` |
| 52 | [**chekusu/yomado**](https://github.com/chekusu/yomado) 🆕 | Native macOS virtual displays for visual agents… | ⭐ 226 | +1 | +12 | Objective-C | `agentic-vision` |
| 53 | [**IPADS-SAI/MobiAgent**](https://github.com/IPADS-SAI/MobiAgent) | The Intelligent GUI Agent for Mobile Phones | ⭐ 1,942 | +1 | +8 | Python | `agentic-vision` |
| 54 | [**BBBBchan/DeltaStreamer**](https://github.com/BBBBchan/DeltaStreamer) 🆕 | DeltaStreamer: Towards Human-Like Agentic Streaming Video Understanding | ⭐ 97 | +1 | +8 | Python | `video-reasoning` |
| 55 | [**inclusionAI/UI-Venus**](https://github.com/inclusionAI/UI-Venus) | UI-Venus is a general-purpose foundation GUI agent for mobile apps… | ⭐ 1,083 | +1 | +5 | HTML | `agentic-vision` |
| 56 | [**ZJU-REAL/Awesome-GUI-Agents**](https://github.com/ZJU-REAL/Awesome-GUI-Agents) | A curated collection of resources, tools… | ⭐ 471 | +1 | +5 | — | `agentic-vision` |
| 57 | [**yoloytang/BVB**](https://github.com/yoloytang/BVB) | BVB: Benchmarking Agentic Video Understanding via Programmatic Reconstruction… | ⭐ 127 | +1 | +5 | Python | `video-reasoning` |
| 58 | [**HarryHsing/OmniAgent**](https://github.com/HarryHsing/OmniAgent) | OmniAgent (ICML 2026): the first native omni-modal agent for active video perc… | ⭐ 91 | +1 | +5 | Python | `multimodal-reasoning` |
| 59 | [**The-Martyr/Awesome-Multimodal-Reasoning**](https://github.com/The-Martyr/Awesome-Multimodal-Reasoning) | Latest Advances on (RL based) Multimodal Reasoning and Generation in Multimoda… | ⭐ 111 | +1 | +4 | — | `multimodal-reasoning` |
| 60 | [**OpenMOSS/MOSS-Video-Preview**](https://github.com/OpenMOSS/MOSS-Video-Preview) | An 11B model for real-time video understanding with gated cross-attention and… | ⭐ 176 | +1 | +3 | Python | `video-reasoning` |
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
