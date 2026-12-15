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
| 1 | [**trycua/cua**](https://github.com/trycua/cua) | Scale computer-use 2.0 with open-source drivers, cross-OS sandboxes… | ⭐ 35,902 | +845 | +3,542 | Rust | `agentic-vision` |
| 2 | [**vercel-labs/agent-desktop**](https://github.com/vercel-labs/agent-desktop) | Computer use CLI for AI agents | ⭐ 29,077 | +603 | +5,167 | Rust | `agentic-vision` |
| 3 | [**netease-youdao/LobsterAI**](https://github.com/netease-youdao/LobsterAI) | Open-source, local-first desktop AI agent powered by DeepSeek Harness (DSH) —… | ⭐ 6,739 | +482 | — | TypeScript | `agentic-vision` |
| 4 | [**vllm-project/vllm-omni**](https://github.com/vllm-project/vllm-omni) | A framework for efficient model inference with omni-modality models | ⭐ 8,390 | +180 | +626 | Python | `multimodal-reasoning` |
| 5 | [**ComputerUseAgent/AutoCua**](https://github.com/ComputerUseAgent/AutoCua) 🆕 | Computer-use ecosystem for every OS: agent to control your phone, browser… | ⭐ 1,765 | +128 | +541 | Rust | `agentic-vision` |
| 6 | [**w01fb0ss/PiBot**](https://github.com/w01fb0ss/PiBot) 🆕 | Tell Pi what you need: a local-first AI agent team works on your own computer… | ⭐ 985 | +99 | — | TypeScript | `agentic-vision` |
| 7 | [**simular-ai/Agent-S**](https://github.com/simular-ai/Agent-S) | Agent S: the state-of-the-art open source computer use agents | ⭐ 13,204 | +65 | +231 | Swift | `agentic-vision` |
| 8 | [**agent-sh/computer-use-linux**](https://github.com/agent-sh/computer-use-linux) | Native Linux desktop control for AI agents (MCP, Pi… | ⭐ 1,065 | +61 | +180 | Rust | `agentic-vision` |
| 9 | [**MassLab-SII/Harness2**](https://github.com/MassLab-SII/Harness2) 🆕 | Harness Tax for GUI Agents — Harness², the first configurable… | ⭐ 202 | +53 | — | Python | `agentic-vision` |
| 10 | [**dayuwang401/SCR-VL**](https://github.com/dayuwang401/SCR-VL) 🆕 | Reuse the KV cache after mid-context edits in video LLMs (M-RoPE): 1.7–1.8x fa… | ⭐ 485 | +37 | — | Python | `video-reasoning` |
| 11 | [**QwenLM/open-computer-use**](https://github.com/QwenLM/open-computer-use) | MCP-based Computer Use service for Qwen Code and any AI agent — controls macOS… | ⭐ 376 | +34 | — | Rust | `agentic-vision` |
| 12 | [**QwenLM/Qwen3-VL**](https://github.com/QwenLM/Qwen3-VL) | Qwen3-VL is the multimodal large language model series developed by Qwen team… | ⭐ 20,338 | +30 | +127 | Jupyter Notebook | `multimodal-reasoning` |
| 13 | [**OpenBMB/MiniCPM-V**](https://github.com/OpenBMB/MiniCPM-V) | See, hear, and interact on your local devices. | ⭐ 27,257 | +24 | +106 | Python | `multimodal-reasoning` |
| 14 | [**Hacker-Valley-Media/Interceptor**](https://github.com/Hacker-Valley-Media/Interceptor) | Browser automation and computer use for AI agents… | ⭐ 703 | +24 | +76 | TypeScript | `agentic-vision` |
| 15 | [**xlang-ai/OSWorld-V2**](https://github.com/xlang-ai/OSWorld-V2) | OSWorld 2.0: Benchmarking Computer Use Agents on Long-Horizon Real-World Tasks | ⭐ 469 | +18 | +48 | Python | `agentic-vision` |
| 16 | [**HKUDS/VideoAgent**](https://github.com/HKUDS/VideoAgent) | [EMNLP2026] "VideoAgent: All-in-One Agentic Framework for Video Understanding… | ⭐ 2,236 | +15 | +187 | Python | `video-reasoning` |
| 17 | [**OpenAdaptAI/OpenAdapt**](https://github.com/OpenAdaptAI/OpenAdapt) | Compile, verify, and self-heal any GUI workflow or AI agent… | ⭐ 1,932 | +14 | +50 | Python | `agentic-vision` |
| 18 | [**Tencent/WeMM-Video**](https://github.com/Tencent/WeMM-Video) 🆕 | WeMM-Video is a family of omni-modal foundation models by WeChat Vision at Ten… | ⭐ 323 | +14 | — | Python | `multimodal-reasoning` `video-reasoning` |
| 19 | [**xlang-ai/OSWorld**](https://github.com/xlang-ai/OSWorld) | [NeurIPS 2024] OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in… | ⭐ 3,307 | +13 | +47 | Python | `agentic-vision` |
| 20 | [**AMAP-ML/LongHorizon-Harness**](https://github.com/AMAP-ML/LongHorizon-Harness) | The long-horizon computer-use harness. Run AI agents across desktop apps and t… | ⭐ 1,929 | +10 | +56 | Python | `agentic-vision` |
| 21 | [**X-PLUG/MobileAgent**](https://github.com/X-PLUG/MobileAgent) | Mobile-Agent: The Powerful GUI Agent Family | ⭐ 9,444 | +9 | +65 | Python | `agentic-vision` |
| 22 | [**microsoft/OmniParser**](https://github.com/microsoft/OmniParser) | A simple screen parsing tool towards pure vision based GUI agent | ⭐ 25,684 | +8 | +61 | Jupyter Notebook | `agentic-vision` |
| 23 | [**reacher-z/Awesome-CUA**](https://github.com/reacher-z/Awesome-CUA) 🆕 | Open, source-backed catalog of computer-use agents: reviewed papers… | ⭐ 1,563 | +6 | +652 | Python | `agentic-vision` |
| 24 | [**Purewhiter/mobilegym**](https://github.com/Purewhiter/mobilegym) | [EMNLP 2026] MobileGym: A Verifiable and Highly Parallel Simulation Platform f… | ⭐ 886 | +6 | +20 | Python | `agentic-vision` |
| 25 | [**skalesapp/skales**](https://github.com/skalesapp/skales) | Personal AI agent harness for macOS, Windows, Linux, Android & iOS… | ⭐ 2,250 | +6 | +11 | — | `agentic-vision` |
| 26 | [**OSU-NLP-Group/GUI-Agents-Paper-List**](https://github.com/OSU-NLP-Group/GUI-Agents-Paper-List) | Awesome GUI Agent Paper List | ⭐ 941 | +5 | +12 | TypeScript | `agentic-vision` |
| 27 | [**MoonshotAI/Kimi-K2.5**](https://github.com/MoonshotAI/Kimi-K2.5) | Open Visual Agentic Intelligence | ⭐ 2,322 | +5 | +1 | — | `agentic-vision` |
| 28 | [**e2b-dev/open-computer-use**](https://github.com/e2b-dev/open-computer-use) | AI computer use powered by open source LLMs and E2B Desktop Sandbox | ⭐ 2,430 | +4 | +20 | Python | `agentic-vision` |
| 29 | [**OpenMOSS/MOSS-VL**](https://github.com/OpenMOSS/MOSS-VL) | An open-weight 11B model series for long-form and real-time video understandin… | ⭐ 852 | +4 | +19 | C++ | `video-reasoning` |
| 30 | [**Tongyi-MAI/MAI-UI**](https://github.com/Tongyi-MAI/MAI-UI) | Qwen-UI-Agent: Towards Next-Generation Real-World Centric Foundation GUI Agent | ⭐ 2,446 | +4 | +17 | Jupyter Notebook | `agentic-vision` |
| 31 | [**Tongyi-MAI/OpenGCUA**](https://github.com/Tongyi-MAI/OpenGCUA) 🆕 | An open-source stack for generalist computer-use agents… | ⭐ 646 | +3 | +44 | HTML | `agentic-vision` |
| 32 | [**redai-studio/Relax**](https://github.com/redai-studio/Relax) | An Asynchronous Reinforcement Learning Engine for Omni-Modal Post-Training at… | ⭐ 697 | +3 | +21 | Python | `multimodal-reasoning` |
| 33 | [**ctoldigital/axuse**](https://github.com/ctoldigital/axuse) 🆕 | Accessibility-first browser & computer use for AI agents — one MCP server for… | ⭐ 822 | +3 | +18 | JavaScript | `agentic-vision` |
| 34 | [**teee000/LiLa-WAM**](https://github.com/teee000/LiLa-WAM) | LiLa-WAM: Lightweight Latent Reasoning World-Action Model for Robotic Manipula… | ⭐ 177 | +3 | +11 | Python | `latent-visual-reasoning` |
| 35 | [**IPADS-SAI/MobiAgent**](https://github.com/IPADS-SAI/MobiAgent) | The Intelligent GUI Agent for Mobile Phones | ⭐ 1,945 | +3 | +10 | Python | `agentic-vision` |
| 36 | [**bytedance/Lance**](https://github.com/bytedance/Lance) | A 3B-active-parameter native unified multimodal model for image and video unde… | ⭐ 1,378 | +3 | +10 | Python | `video-reasoning` |
| 37 | [**yoloytang/BVB**](https://github.com/yoloytang/BVB) | BVB: Benchmarking Agentic Video Understanding via Programmatic Reconstruction… | ⭐ 130 | +3 | +6 | Python | `video-reasoning` |
| 38 | [**ZJU-REAL/Awesome-GUI-Agents**](https://github.com/ZJU-REAL/Awesome-GUI-Agents) | A curated collection of resources, tools… | ⭐ 474 | +3 | +5 | — | `agentic-vision` |
| 39 | [**jyrao/UniSoccer**](https://github.com/jyrao/UniSoccer) | [CVPR 2025] "Towards Universal Soccer Video Understanding". | ⭐ 237 | ≈+2 | — | Python | `video-reasoning` |
| 40 | [**MadeAgents/mobile-use**](https://github.com/MadeAgents/mobile-use) | MobileUse: an open-source mobile GUI agent for Android phone automation… | ⭐ 282 | +2 | +15 | Python | `agentic-vision` |
| 41 | [**sotayang/Awesome-Streaming-Video-Understanding**](https://github.com/sotayang/Awesome-Streaming-Video-Understanding) | 🔥🔥🔥 [Awesome] Latest Papers, Codes & Datasets on Streaming / Online Video Unde… | ⭐ 512 | +2 | +14 | — | `video-reasoning` |
| 42 | [**chekusu/yomado**](https://github.com/chekusu/yomado) 🆕 | Native macOS virtual displays for visual agents… | ⭐ 228 | +2 | +11 | Objective-C | `agentic-vision` |
| 43 | [**BBBBchan/DeltaStreamer**](https://github.com/BBBBchan/DeltaStreamer) 🆕 | DeltaStreamer: Towards Human-Like Agentic Streaming Video Understanding | ⭐ 99 | +2 | +10 | Python | `video-reasoning` |
| 44 | [**alchaincyf/huashu-mac-use**](https://github.com/alchaincyf/huashu-mac-use) 🆕 | 让任何 agent 操控 Mac 上没有 API 的原生 app，读后台、写不打扰、每步留取证 · Agent Skill for macOS comput… | ⭐ 353 | +2 | +9 | Swift | `agentic-vision` |
| 45 | [**showlab/ShowUI**](https://github.com/showlab/ShowUI) | [CVPR 2025] Open-source, End-to-end, Vision-Language-Action model for GUI Agen… | ⭐ 1,938 | +2 | +8 | Python | `agentic-vision` |
| 46 | [**zhaochen0110/Awesome_Think_With_Images**](https://github.com/zhaochen0110/Awesome_Think_With_Images) | Resources and paper list for "Thinking with Images for LVLMs"… | ⭐ 1,526 | +2 | +6 | — | `latent-visual-reasoning` |
| 47 | [**inclusionAI/UI-Venus**](https://github.com/inclusionAI/UI-Venus) | UI-Venus is a general-purpose foundation GUI agent for mobile apps… | ⭐ 1,085 | +2 | +5 | HTML | `agentic-vision` |
| 48 | [**wgcyeo/WorldMM**](https://github.com/wgcyeo/WorldMM) | [CVPR 2026 Highlight] WorldMM: Dynamic Multimodal Memory Agent for Long Video… | ⭐ 141 | +2 | +4 | Python | `video-reasoning` |
| 49 | [**HarryHsing/OmniAgent**](https://github.com/HarryHsing/OmniAgent) | OmniAgent (ICML 2026): the first native omni-modal agent for active video perc… | ⭐ 92 | +2 | +2 | Python | `multimodal-reasoning` |
| 50 | [**MCG-NJU/VideoJev**](https://github.com/MCG-NJU/VideoJev) 🆕 | VideoJev: System One Model for Video Understanding and Interaction | ⭐ 330 | +1 | +20 | Python | `video-reasoning` |
| 51 | [**Tsinghua-MARS-Lab/OMG**](https://github.com/Tsinghua-MARS-Lab/OMG) | Official repository for "OMG: Omni-Modal Motion Generation for Generalist Huma… | ⭐ 128 | +1 | +3 | Python | `multimodal-reasoning` |
| 52 | [**kwai/MobileForge**](https://github.com/kwai/MobileForge) | [AAAI 2027] MobileForge: Annotation-Free Adaptation for Mobile GUI Agents with… | ⭐ 89 | +1 | +3 | Python | `agentic-vision` |
| 53 | [**cambrian-mllm/cambrian-p**](https://github.com/cambrian-mllm/cambrian-p) | Cambrian-P: Pose-Grounded Video Understanding | ⭐ 123 | +1 | +2 | Python | `video-reasoning` |
| 54 | [**MME-Benchmarks/Video-MME-v2**](https://github.com/MME-Benchmarks/Video-MME-v2) | Video-MME-v2: Towards the Next Stage in Benchmarks for Comprehensive Video Und… | ⭐ 369 | +1 | +1 | Python | `video-reasoning` |
| 55 | [**mbzuai-oryx/Video-ChatGPT**](https://github.com/mbzuai-oryx/Video-ChatGPT) | [ACL 2024 🔥] Video-ChatGPT is a video conversation model capable of generating… | ⭐ 1,517 | +1 | 0 | Python | `video-reasoning` |
| 56 | [**bytedance/vidi**](https://github.com/bytedance/vidi) | The official repo for "Vidi: Large Multimodal Models for Video Understanding a… | ⭐ 662 | +1 | -1 | Python | `video-reasoning` |
| 57 | [**om-ai-lab/VLX-VR**](https://github.com/om-ai-lab/VLX-VR) 🆕 | SDK to use VLX-VR: An Agentic-Aware Video Reasoning Model | ⭐ 89 | +1 | — | Jupyter Notebook | `video-reasoning` |
| 58 | [**heshuting555/Awesome-Visual-Agent**](https://github.com/heshuting555/Awesome-Visual-Agent) 🆕 | Visual Agents in the Era of Self-Evolution: Toward Recursive Self-Improvement | ⭐ 89 | +1 | — | — | `agentic-vision` |
| 59 | [**microsoft/fara**](https://github.com/microsoft/fara) | Fara1.5 – A family of frontier computer use agent models | ⭐ 6,262 | 0 | +7 | Python | `agentic-vision` |
| 60 | [**zai-org/GLM-V**](https://github.com/zai-org/GLM-V) | GLM-4.6V/4.5V/4.1V-Thinking: Towards Versatile Multimodal Reasoning with Scala… | ⭐ 2,412 | 0 | +6 | Python | `multimodal-reasoning` |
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
