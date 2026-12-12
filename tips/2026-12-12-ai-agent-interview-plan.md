---
title: AI 应用/Agent 开发岗 16 周面试备战计划（Java 主栈在职版）
date: 2026-12-12
tags: [求职面试, Agent, RAG, 学习路线]
source: 对话整理（参考鱼皮学习路线、腾讯云 Agent 转型路线图、CSDN 大模型面试备战指南）
---

# AI 应用/Agent 开发岗 16 周面试备战计划

## 场景 / 问题

面向 AI 应用/Agent 开发工程师岗位（非算法岗）的转型备战。个人约束：Java 主栈、Python 能写；在职每天约 1h（工作日 5×1h + 周末两个半天，约 10h/周）；起点是只用过聊天产品、没写过 LLM API。目标是 16 周内产出可讲的作品集并通过技术面。周末时间无法保证时整体顺延到 20 周，不压缩动手环节。

## 核心结论

应用岗本质是"后端 + 分布式 + 产品思维"的复合岗（约 70% 工程、20% 提示与编排、10% 模型理解），不要求会训练模型。两条策略：

1. **动手用 Python，简历保 Java**：项目主线用 Python(FastAPI)，最后阶段用 Spring AI/LangChain4j 重写一个模块，讲"Java 平台工程 + Python AI 应用"双栈故事。
2. **先手写再框架、先评测再上线**：不先啃 LangChain；每个项目必须带评测数据和量化结果，"你怎么证明它变好了"是新手与合格者的分水岭。

## 具体做法

### 阶段 0｜工具与地基（W1–2）

- W1：同一问题对比 DeepSeek/豆包/Claude 建立选型直觉；补 token、上下文窗口、温度、幻觉概念；Python 恢复（uv/venv、类型注解、async/await）。周末：Ollama 本地跑 Qwen 小模型 + Dify 零代码搭知识库 Agent。
- W2：FastAPI 教程（路由、Pydantic、依赖注入）；周末写一个带 SSE 流式返回的最小接口服务，GitHub 建仓。

### 阶段 1｜API 开发与手写 Agent 循环（W3–5）

- W3：国产便宜 API（DeepSeek/智谱，OpenAI 兼容接口）跑通对话；Key 走环境变量；超时/重试/限流；消息四角色（system/user/assistant/tool）。
- W4：流式输出与断线拼接、JSON Schema 结构化输出、**Function Calling 全流程手写一遍**（定义函数→模型决策→代码执行→结果回传）。
- W5：不看框架手写 Agent 循环（<100 行、2–3 个工具），含最大步数、失败重试、兜底、日志。交付 **项目 0：CLI 工具调用 Agent**。

### 阶段 2｜RAG 全链路 + 作品集项目 1（W6–9）

语料用私有知识库 `~/projects/mishangwo-knowledge-base`，区别于公开文档 Demo。

- W6：文档解析与切分实验（固定/语义/重叠窗口，记录 chunk size 效果）；Embedding 选型 BGE/Qwen3-Embedding。
- W7：向量库落地（先 pgvector，了解 Milvus 与 HNSW/IVF 取舍），跑通入库→余弦相似度检索。
- W8：混合检索（向量 + BM25）、Rerank、引用溯源、相似度阈值与"召回为空明说不知道"的兜底。
- W9：建 20+ 条评测题集，量化召回率/答准率，badcase 分类与优化前后对比；Streamlit 演示页。交付 **项目 1：上线 demo + 评测报告**。

### 阶段 3｜Agent 编排 + MCP + 上线（W10–13）

- W10：ReAct 与 Plan-Execute 模式及选型；此时再上 LangGraph，对照 W5 手写循环理解框架抽象。
- W11：MCP 协议，接 2 个现成 MCP server；上下文压缩策略。
- W12：**项目 2 二选一**：① 面试准备 Agent（抓面经→出题→评回答）② ECS 运维只读诊断 Agent（结合 workbench/OpenClaw 背景，安全红线：只读不写）。含状态机、人机确认节点、失败降级。
- W13：Docker 部署到上海 ECS（S01），接 trace 监控，统计延迟/单次成本/工具调用失败率，跑两周真实使用。交付 **项目 2 + 踩坑复盘**（如"工具调用失败率从 X% 降到 Y%"），作品集三件套齐活。

### 阶段 4｜工程化、Java 对接与面试冲刺（W14–16）

- W14：安全红线收口（提示注入、数据泄露、权限最小化、限流/缓存/灰度）；用 Spring AI 或 LangChain4j 把项目 1 检索服务重写 Java 最小版；半天速成 LoRA/QLoRA、量化、vLLM、RAG vs 微调概念。
- W15：八股收口；把 OpenClaw 经历包装成 3 个 STAR 故事（ECS 迁移与 owner 租约→分布式任务可靠性；read admission 故障备份重启→线上排查；记忆备份改版→Agent 运行时思维），每个补量化数字。
- W16：模拟面试、改简历项目段、HR 题、算法保持手感。

### 两条并行支线

- **算法（W3 起）**：每周 3 道 LeetCode Hot100 中低难度，用 Python 写；加练 AI 特色小题：手写 cosine similarity、文本切分、JSON 解析、模拟 KV Cache。
- **口述（W8 起）**：每周 2 次出声讲面试题，答题套四步结构：**结论 → 适用场景 → 方案细节 → 取舍代价**。

## 示例

大厂 Agent 岗最高频三问，作品集必须能直接回答：

1. 你怎么评测 Agent 效果？——评测集（20+ 真实问题）+ 离线指标（召回率/答准率）+ LLM-as-judge 的局限 + 线上 trace 与 badcase 回流。
2. 工具调用失败怎么兜底？——参数校验、重试与幂等、最大步数限制、降级到备用模型/人工确认节点。
3. 成本和延迟怎么优化？——Prompt Caching、模型分级路由（简单任务小模型）、Batch API、流式首 token 延迟监控。

每周时间分配模板：工作日 5 天各 1h（看文档/写代码/刷题），周六一个 3–4h 整块（项目主推进），周日一个 2–3h 整块（评测、复盘、口述、归档笔记）。

## 适用边界

- 本计划只覆盖**应用/Agent 岗**。算法岗需在 W6 前另花 2–3 个月系统学 ML/DL/NLP（Transformer 推导、RLHF/DPO、分布式训练）；Infra 岗需补 vLLM/Triton、显存估算、量化与并行。
- 明确不学：模型训练数学推导、LangChain 源码、自建向量库/推理引擎、复杂多 Agent 全家桶——框架半年一换，"拆任务、做评测、写兜底、控成本"才是长期能力。
- 只做 Demo 不上线是最大误区：上线才会遇到并发、成本、badcase 的真实问题；没有真实流量时也要用模拟场景把排查命令和判断依据讲全。
- 计划基于 2026 年末的技术生态（MCP、LangGraph、Spring AI），框架具体选型可能过时，能力模块（RAG/评测/编排/工程化）不会。

## 参考

- 鱼皮《AI 大模型应用开发学习路线（2026 最新）》：https://cloud.tencent.com/developer/article/2787263
- 《从 0 到 1 转型 Agent 应用开发工程师》：https://cloud.tencent.com/developer/article/2802957
- 《大模型面试备战指南：算法岗/工程岗/应用岗拆解》：https://bbs.csdn.net/weixin_29053073/article/details/100272488
- How to Interview an AI Engineer：https://www.salientinsights.com/how-to-interview-ai-engineer/
- Design a RAG System 面试 walkthrough：https://dev.to/gowthampotureddi/design-a-rag-system-the-system-design-interview-walkthrough-1li3
