# AI Agent 底层原理学习计划

**开始时间：** 2026-07-17
**预计周期：** 6-10 周
**当前阶段：** 阶段 1 - 未开始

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
