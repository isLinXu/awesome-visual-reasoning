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
| 1 | [**trycua/cua**](https://github.com/trycua/cua) | Scale computer-use 2.0 with open-source drivers, cross-OS sandboxes… | ⭐ 35,902 | +682 | +3,485 | Rust | `agentic-vision` |
| 2 | [**netease-youdao/LobsterAI**](https://github.com/netease-youdao/LobsterAI) | Open-source, local-first desktop AI agent powered by DeepSeek Harness (DSH) —… | ⭐ 6,739 | +479 | — | TypeScript | `agentic-vision` |
| 3 | [**vercel-labs/agent-desktop**](https://github.com/vercel-labs/agent-desktop) | Computer use CLI for AI agents | ⭐ 29,077 | +467 | +4,704 | Rust | `agentic-vision` |
| 4 | [**om-ai-lab/VLX-Decide**](https://github.com/om-ai-lab/VLX-Decide) 🆕 | A robust decision model for multimodal agents with MoR | ⭐ 276 | ≈+193 | — | Python | `vision-jev` |
| 5 | [**vllm-project/vllm-omni**](https://github.com/vllm-project/vllm-omni) | A framework for efficient model inference with omni-modality models | ⭐ 8,390 | +155 | +606 | Python | `multimodal-reasoning` |
| 6 | [**ComputerUseAgent/AutoCua**](https://github.com/ComputerUseAgent/AutoCua) 🆕 | Computer-use ecosystem for every OS: agent to control your phone, browser… | ⭐ 1,765 | +120 | +516 | Rust | `agentic-vision` |
| 7 | [**simular-ai/Agent-S**](https://github.com/simular-ai/Agent-S) | Agent S: the state-of-the-art open source computer use agents | ⭐ 13,204 | +60 | +223 | Swift | `agentic-vision` |
| 8 | [**w01fb0ss/PiBot**](https://github.com/w01fb0ss/PiBot) 🆕 | Tell Pi what you need: a local-first AI agent team works on your own computer… | ⭐ 985 | +60 | — | TypeScript | `agentic-vision` |
| 9 | [**agent-sh/computer-use-linux**](https://github.com/agent-sh/computer-use-linux) | Native Linux desktop control for AI agents (MCP, Pi… | ⭐ 1,065 | +55 | +174 | Rust | `agentic-vision` |
| 10 | [**QwenLM/open-computer-use**](https://github.com/QwenLM/open-computer-use) | MCP-based Computer Use service for Qwen Code and any AI agent — controls macOS… | ⭐ 376 | +33 | — | Rust | `agentic-vision` |
| 11 | [**dayuwang401/SCR-VL**](https://github.com/dayuwang401/SCR-VL) 🆕 | Reuse the KV cache after mid-context edits in video LLMs (M-RoPE): 1.7–1.8x fa… | ⭐ 485 | +29 | — | Python | `video-reasoning` |
| 12 | [**hr98w/jev-visual**](https://github.com/hr98w/jev-visual) 🆕 | An educational Jev-like visual inference experiment on Apple Silicon: shared c… | ⭐ 339 | ≈+26 | — | Python | `vision-jev` |
| 13 | [**QwenLM/Qwen3-VL**](https://github.com/QwenLM/Qwen3-VL) | Qwen3-VL is the multimodal large language model series developed by Qwen team… | ⭐ 20,338 | +26 | +122 | Jupyter Notebook | `multimodal-reasoning` |
| 14 | [**Hacker-Valley-Media/Interceptor**](https://github.com/Hacker-Valley-Media/Interceptor) | Browser automation and computer use for AI agents… | ⭐ 703 | +21 | +76 | TypeScript | `agentic-vision` |
| 15 | [**MassLab-SII/Harness2**](https://github.com/MassLab-SII/Harness2) 🆕 | Harness Tax for GUI Agents — Harness², the first configurable… | ⭐ 202 | +20 | — | Python | `agentic-vision` |
| 16 | [**xlang-ai/OSWorld-V2**](https://github.com/xlang-ai/OSWorld-V2) | OSWorld 2.0: Benchmarking Computer Use Agents on Long-Horizon Real-World Tasks | ⭐ 469 | +18 | +48 | Python | `agentic-vision` |
| 17 | [**OpenBMB/MiniCPM-V**](https://github.com/OpenBMB/MiniCPM-V) | See, hear, and interact on your local devices. | ⭐ 27,257 | +17 | +102 | Python | `multimodal-reasoning` |
| 18 | [**OpenAdaptAI/OpenAdapt**](https://github.com/OpenAdaptAI/OpenAdapt) | Compile, verify, and self-heal any GUI workflow or AI agent… | ⭐ 1,932 | +14 | +48 | Python | `agentic-vision` |
| 19 | [**Tencent/WeMM-Video**](https://github.com/Tencent/WeMM-Video) 🆕 | WeMM-Video is a family of omni-modal foundation models by WeChat Vision at Ten… | ⭐ 323 | +13 | — | Python | `multimodal-reasoning` `video-reasoning` |
| 20 | [**xlang-ai/OSWorld**](https://github.com/xlang-ai/OSWorld) | [NeurIPS 2024] OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in… | ⭐ 3,307 | +12 | +45 | Python | `agentic-vision` |
| 21 | [**HKUDS/VideoAgent**](https://github.com/HKUDS/VideoAgent) | [EMNLP2026] "VideoAgent: All-in-One Agentic Framework for Video Understanding… | ⭐ 2,236 | +11 | +187 | Python | `video-reasoning` |
| 22 | [**AMAP-ML/LongHorizon-Harness**](https://github.com/AMAP-ML/LongHorizon-Harness) | The long-horizon computer-use harness. Run AI agents across desktop apps and t… | ⭐ 1,929 | +9 | +55 | Python | `agentic-vision` |
| 23 | [**XD111ds/GUI-JEV-REPO**](https://github.com/XD111ds/GUI-JEV-REPO) 🆕 | （无描述） | ⭐ 25 | ≈+9 | — | Python | `vision-jev` |
| 24 | [**Purewhiter/mobilegym**](https://github.com/Purewhiter/mobilegym) | [EMNLP 2026] MobileGym: A Verifiable and Highly Parallel Simulation Platform f… | ⭐ 886 | +6 | +20 | Python | `agentic-vision` |
| 25 | [**skalesapp/skales**](https://github.com/skalesapp/skales) | Personal AI agent harness for macOS, Windows, Linux, Android & iOS… | ⭐ 2,250 | +6 | +9 | — | `agentic-vision` |
| 26 | [**OmniJev/PlayJev**](https://github.com/OmniJev/PlayJev) 🆕 | 🚀🚀 A 0.8B JEV-like multimodal model playing GUI games directly from raw pixels… | ⭐ 73 | ≈+6 | — | JavaScript | `vision-jev` |
| 27 | [**guanxuyu-sv/Visual-Jev**](https://github.com/guanxuyu-sv/Visual-Jev) 🆕 | （无描述） | ⭐ 63 | ≈+5 | — | Python | `vision-jev` |
| 28 | [**X-PLUG/MobileAgent**](https://github.com/X-PLUG/MobileAgent) | Mobile-Agent: The Powerful GUI Agent Family | ⭐ 9,444 | +5 | +62 | Python | `agentic-vision` |
| 29 | [**microsoft/OmniParser**](https://github.com/microsoft/OmniParser) | A simple screen parsing tool towards pure vision based GUI agent | ⭐ 25,684 | +5 | +58 | Jupyter Notebook | `agentic-vision` |
| 30 | [**e2b-dev/open-computer-use**](https://github.com/e2b-dev/open-computer-use) | AI computer use powered by open source LLMs and E2B Desktop Sandbox | ⭐ 2,430 | +4 | +19 | Python | `agentic-vision` |
| 31 | [**OSU-NLP-Group/GUI-Agents-Paper-List**](https://github.com/OSU-NLP-Group/GUI-Agents-Paper-List) | Awesome GUI Agent Paper List | ⭐ 941 | +4 | +9 | TypeScript | `agentic-vision` |
| 32 | [**MoonshotAI/Kimi-K2.5**](https://github.com/MoonshotAI/Kimi-K2.5) | Open Visual Agentic Intelligence | ⭐ 2,322 | +4 | -1 | — | `agentic-vision` |
| 33 | [**IamBusy/OpenJev-Vision**](https://github.com/IamBusy/OpenJev-Vision) 🆕 | Open visual probability research: encode an image once… | ⭐ 43 | ≈+3 | — | Python | `vision-jev` |
| 34 | [**Tongyi-MAI/OpenGCUA**](https://github.com/Tongyi-MAI/OpenGCUA) 🆕 | An open-source stack for generalist computer-use agents… | ⭐ 646 | +3 | +40 | HTML | `agentic-vision` |
| 35 | [**redai-studio/Relax**](https://github.com/redai-studio/Relax) | An Asynchronous Reinforcement Learning Engine for Omni-Modal Post-Training at… | ⭐ 697 | +3 | +21 | Python | `multimodal-reasoning` |
| 36 | [**OpenMOSS/MOSS-VL**](https://github.com/OpenMOSS/MOSS-VL) | An open-weight 11B model series for long-form and real-time video understandin… | ⭐ 852 | +3 | +19 | C++ | `video-reasoning` |
| 37 | [**ctoldigital/axuse**](https://github.com/ctoldigital/axuse) 🆕 | Accessibility-first browser & computer use for AI agents — one MCP server for… | ⭐ 822 | +3 | +18 | JavaScript | `agentic-vision` |
| 38 | [**IPADS-SAI/MobiAgent**](https://github.com/IPADS-SAI/MobiAgent) | The Intelligent GUI Agent for Mobile Phones | ⭐ 1,945 | +3 | +10 | Python | `agentic-vision` |
| 39 | [**bytedance/Lance**](https://github.com/bytedance/Lance) | A 3B-active-parameter native unified multimodal model for image and video unde… | ⭐ 1,378 | +3 | +10 | Python | `video-reasoning` |
| 40 | [**yoloytang/BVB**](https://github.com/yoloytang/BVB) | BVB: Benchmarking Agentic Video Understanding via Programmatic Reconstruction… | ⭐ 130 | +3 | +6 | Python | `video-reasoning` |
| 41 | [**ZJU-REAL/Awesome-GUI-Agents**](https://github.com/ZJU-REAL/Awesome-GUI-Agents) | A curated collection of resources, tools… | ⭐ 474 | +3 | +5 | — | `agentic-vision` |
| 42 | [**Sivasuthan9/fovea**](https://github.com/Sivasuthan9/fovea) 🆕 | A fast image decision model 🚀 \| 1k+ downloads in first 2 weeks on HF🤗 | ⭐ 20 | ≈+3 | — | Python | `vision-jev` |
| 43 | [**jyrao/UniSoccer**](https://github.com/jyrao/UniSoccer) | [CVPR 2025] "Towards Universal Soccer Video Understanding". | ⭐ 237 | ≈+2 | — | Python | `video-reasoning` |
| 44 | [**Tongyi-MAI/MAI-UI**](https://github.com/Tongyi-MAI/MAI-UI) | Qwen-UI-Agent: Towards Next-Generation Real-World Centric Foundation GUI Agent | ⭐ 2,446 | +2 | +17 | Jupyter Notebook | `agentic-vision` |
| 45 | [**sotayang/Awesome-Streaming-Video-Understanding**](https://github.com/sotayang/Awesome-Streaming-Video-Understanding) | 🔥🔥🔥 [Awesome] Latest Papers, Codes & Datasets on Streaming / Online Video Unde… | ⭐ 512 | +2 | +14 | — | `video-reasoning` |
| 46 | [**chekusu/yomado**](https://github.com/chekusu/yomado) 🆕 | Native macOS virtual displays for visual agents… | ⭐ 228 | +2 | +11 | Objective-C | `agentic-vision` |
| 47 | [**teee000/LiLa-WAM**](https://github.com/teee000/LiLa-WAM) | LiLa-WAM: Lightweight Latent Reasoning World-Action Model for Robotic Manipula… | ⭐ 177 | +2 | +11 | Python | `latent-visual-reasoning` |
| 48 | [**BBBBchan/DeltaStreamer**](https://github.com/BBBBchan/DeltaStreamer) 🆕 | DeltaStreamer: Towards Human-Like Agentic Streaming Video Understanding | ⭐ 99 | +2 | +10 | Python | `video-reasoning` |
| 49 | [**showlab/ShowUI**](https://github.com/showlab/ShowUI) | [CVPR 2025] Open-source, End-to-end, Vision-Language-Action model for GUI Agen… | ⭐ 1,938 | +2 | +8 | Python | `agentic-vision` |
| 50 | [**alchaincyf/huashu-mac-use**](https://github.com/alchaincyf/huashu-mac-use) 🆕 | 让任何 agent 操控 Mac 上没有 API 的原生 app，读后台、写不打扰、每步留取证 · Agent Skill for macOS comput… | ⭐ 353 | +2 | +8 | Swift | `agentic-vision` |
| 51 | [**zhaochen0110/Awesome_Think_With_Images**](https://github.com/zhaochen0110/Awesome_Think_With_Images) | Resources and paper list for "Thinking with Images for LVLMs"… | ⭐ 1,526 | +2 | +6 | — | `latent-visual-reasoning` |
| 52 | [**inclusionAI/UI-Venus**](https://github.com/inclusionAI/UI-Venus) | UI-Venus is a general-purpose foundation GUI agent for mobile apps… | ⭐ 1,085 | +2 | +4 | HTML | `agentic-vision` |
| 53 | [**wgcyeo/WorldMM**](https://github.com/wgcyeo/WorldMM) | [CVPR 2026 Highlight] WorldMM: Dynamic Multimodal Memory Agent for Long Video… | ⭐ 141 | +2 | +4 | Python | `video-reasoning` |
| 54 | [**CharlesFeng0314/JEV_sees**](https://github.com/CharlesFeng0314/JEV_sees) 🆕 | Eyes are All JEV Needs - real time visual devisions from RGB… | ⭐ 14 | ≈+1 | — | Python | `vision-jev` |
| 55 | [**MCG-NJU/VideoJev**](https://github.com/MCG-NJU/VideoJev) 🆕 | VideoJev: System One Model for Video Understanding and Interaction | ⭐ 331 | +1 | +21 | Python | `video-reasoning` `vision-jev` |
| 56 | [**MadeAgents/mobile-use**](https://github.com/MadeAgents/mobile-use) | MobileUse: an open-source mobile GUI agent for Android phone automation… | ⭐ 282 | +1 | +14 | Python | `agentic-vision` |
| 57 | [**kwai/MobileForge**](https://github.com/kwai/MobileForge) | [AAAI 2027] MobileForge: Annotation-Free Adaptation for Mobile GUI Agents with… | ⭐ 89 | +1 | +3 | Python | `agentic-vision` |
| 58 | [**cambrian-mllm/cambrian-p**](https://github.com/cambrian-mllm/cambrian-p) | Cambrian-P: Pose-Grounded Video Understanding | ⭐ 123 | +1 | +2 | Python | `video-reasoning` |
| 59 | [**HarryHsing/OmniAgent**](https://github.com/HarryHsing/OmniAgent) | OmniAgent (ICML 2026): the first native omni-modal agent for active video perc… | ⭐ 92 | +1 | +2 | Python | `multimodal-reasoning` |
| 60 | [**bytedance/vidi**](https://github.com/bytedance/vidi) | The official repo for "Vidi: Large Multimodal Models for Video Understanding a… | ⭐ 662 | +1 | -1 | Python | `video-reasoning` |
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
