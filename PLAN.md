# AI Agent 底层原理学习计划

**开始时间：** 2026-07-17
**预计周期：** 6-10 周
**当前阶段：** 阶段 1 - 进行中
**当前节奏（2026-08-01 改）：** 工作日不安排，**周末挑一天整块 60-90 分钟**（原「每天 15 分钟微量模式」已废除，断档 10 天证明碎片不适合概念类学习）

---

## 🎯 总目标
掌握 AI Agent 的底层原理架构，能够从零手撸一个 Agent 系统。

---

## 阶段 1：LLM 基础（1-2 周）
**状态：** 🟡 进行中
**开始日期：** 2026-07-19
**完成日期：** -

- [ ] 读《Attention Is All You Need》原论文
- [ ] 看 Karpathy 的 Let's build GPT 视频并手撸一遍
- [ ] 看 Karpathy 的 Intro to LLMs
- [ ] 用 PyTorch 复现 mini-GPT，跑通 tokenize → attention → 训练循环
- [ ] 搞懂：Tokenization、Context Window、Temperature、Top-p、Function Calling

**笔记链接：** -

---

## 阶段 2：Agent 核心范式（2 周）
**状态：** ⬜ 未开始
**开始日期：** -
**完成日期：** -

论文阅读：
- [ ] ReAct: Reasoning + Acting (2022)
- [ ] Toolformer (2023)
- [ ] Reflexion (2023)
- [ ] Voyager (2023)
- [ ] Tree of Thoughts (2023)

博客阅读：
- [ ] Lilian Weng - LLM Powered Autonomous Agents（读 3 遍）
- [ ] Anthropic - Building effective agents

**掌握四大件：** Planning / Memory / Tool Use / Reflection

**笔记链接：** -

---

## 阶段 3：从零手撸 Agent（2-3 周）⭐核心
**状态：** ⬜ 未开始
**开始日期：** -
**完成日期：** -

### Week 1: ReAct Agent
- [ ] 纯 Python + API 手写 ReAct Agent（只用 requests + json）
- [ ] 实现 prompt template
- [ ] 实现 tool dispatch 和 observation 循环
- [ ] 接入 2-3 个工具（计算器、搜索、读文件）

### Week 2: 高级特性
- [ ] 加入短期 memory（对话历史压缩）
- [ ] 加入长期 memory（Chroma 向量库）
- [ ] 加入 self-reflection loop

### Week 3: 多 Agent 协作
- [ ] 手写 supervisor-worker 结构
- [ ] 观察并总结 agent 打架 / 无限循环问题

**代码仓库：** -

---

## 阶段 4：进阶 & 前沿（持续）
**状态：** ⬜ 未开始

框架源码精读（挑一个）：
- [ ] LangGraph 源码
- [ ] AutoGen 源码

前沿方向（挑感兴趣的）：
- [ ] Computer Use / Browser Agent
- [ ] Coding Agent 架构（Cursor / Devin / Cline）
- [ ] Agentic RAG
- [ ] Agent 评估（AgentBench / SWE-bench / GAIA）

---

## 📝 进度日志
（每次 check-in 追加在这里）

- **2026-07-17**: 计划创建，等待启动。
- **2026-07-19**: 阶段 1 启动。从 Karpathy 的 "Let's build GPT" 视频入手（先看直觉，再啃论文）。
- **2026-07-20 00:11**: Karpathy 视频看了 7 分钟（开头介绍部分）。
- **2026-07-21 23:55**: 一周没顾上，切换到「微量启动」模式 —— 每天 15 分钟纯输入（看视频），不做笔记不复现，低压力持续。
- **2026-07-22 00:11**: 微量模式首日，继续看 Karpathy 视频。
- **2026-08-01 15:55**: ⚠️ **节奏改造——微量模式（每天 15 分钟）废除。** 主人反馈每日时间少，且本日志自 07-22 后**断档 10 天**。诊断断档是结构性原因：AI Agent 属于**概念知识**，需整块时间；15 分钟碎片里大半花在重新加载上下文，真正学到的不到 5 分钟——不是懒，是节奏错配。
  - **新节奏：工作日不安排 AI Agent（每日时间全给英语），改为周末挑一天整块 60-90 分钟，一次看完一个完整主题。**
  - 依据：周末整块 60-90 分钟的实际收益 > 原计划 7×15=105 分钟碎片（且碎片实际一天都没执行）。
  - 原则：**同一时期只保一条线的「每日节奏」**，当前给英语（口语会退步、周末课已在花钱、且英语同时喂工作/学习/副业三条线）。AI Agent 知识型，断一段不会忘。
  - 完整时间分配方案见 `memory/learning/学习线.md`「⏱ 时间分配方案」章节。
  - **下次整块学习时的入口：** 继续 Karpathy「Let's build GPT」（上次只看到 7 分钟），目标一次看完 60-90 分钟。
- **2026-12-14**: 新建 `agent-skills-watchlist.md`，把本周（W50）GitHub 上 7 个 Agent skill/工具收进去并排了学习优先级（P0：context-mode、Hindsight、LangBot、ponytail）。后续每周从 `memory/AI项目日报.md` 筛入。ponytail 原理已先拆解。
- **2026-12-16**：确认当前 AI 学习主线已切换为「AI 应用/Agent 岗 16 周备战」，唯一进度源为 `progress/ai-agent-interview.md`，当前 **W1 Day1 待完成 review**；本 Karpathy 阶段 1 暂停。`step1_bigram.py` 的字面量 `\n` 语法损坏与初始 loss 注释已修，仅属代码维护，不代表学习进度推进。
- **2026-12-30**：主人推荐土豆姐 Lauren Tan 的 **pstack**（中文精读站 `poteto.fyi/pstack`，官方源头 `cursor/plugins/pstack`）。已作为 W53 P0 工作流参考写入 `agent-skills-watchlist.md`：重点学验证技能化、重复错误门禁化、Prompt 五要素、子 Agent 上下文守卫与过夜任务契约；不直接安装第三方移植版，后续做 OpenClaw 技能迁移清单。
