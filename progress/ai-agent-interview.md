# AI 应用/Agent 岗备战进度追踪

> 本文件是**跨会话/跨工具的唯一进度事实源**，每次学习后更新顶部快照与周度表。
> 完整计划见 `tips/2026-12-12-ai-agent-interview-plan.md`。
> 新会话接手时：先读本文件 → 读完整计划 → 从"下一步动作"继续。

## 当前状态快照（2026-12-17 更新）

- **进度**：W1 Day 1 任务 A 已首次提交并批改，原始回传+反馈归档 `workspace/week01/day1-response.md`；B/C 未作答。需修正两处判分：豆包矛盾法是完整证明，DeepSeek 填“未知”不属于直接编造
- **下一步动作**：回答 response 文档“线上追问”两问，修正 A 的判分与结论；完成 B 四题和 C 的“先预测、后运行”，再次生成回传
- **本周末任务**：Ollama 本地跑 Qwen 小模型 + Dify 零代码搭知识库 Agent
- **启动日期**：2026-12-15；节奏：在职 ~10h/周（工作日 5×1h + 周末两个半天），计划 16 周，顺延上限 20 周

## 个人背景与策略（给新会话的上下文）

- Java 主栈、Python 能写；零 LLM API 经验（起点：只用过聊天产品）
- 策略：动手项目用 Python(FastAPI)，W14 用 Spring AI/LangChain4j 重写模块保 Java 叙事
- 目标岗位：AI 应用/Agent 开发工程师（非算法岗），不学训练数学推导
- 差异化王牌：OpenClaw 生产运维经历（Agent Harness/平台工程叙事），W15 包装 STAR 故事
- RAG 项目语料：`~/projects/mishangwo-knowledge-base`（私有领域知识库，辨识度高）

## 环境与仓库

| 项 | 值 |
|---|---|
| 动手工作区 | `~/projects/ai-agent-lab/`（本地工作区，含代码/评测集/实验记录、`.env` 不上传） |
| 任务云端副本 | 本仓库 `workspace/weekXX/`，每周任务发布版底稿 + 成果归档，规则见 `workspace/README.md` |
| 归档仓库 | 本仓库 ai_learning；技巧笔记走 `tips/`，进度只读本文件 |
| Python | 系统 3.14.5（`/usr/local/bin/python3`，不向其装包） |
| 包管理 | 一律用 `uv`（`~/.local/bin/uv`）；无 conda |
| Git remote | `git@github-personal:WinstonZheng/ai_learning.git`（账号级 key，勿改回默认 deploy key） |
| API Key 规则 | 只放 `.env`（已 gitignore），禁止硬编码/提交 |

## 周度进度表

| 周次 | 主题 | 状态 | 产出/备注 |
|---|---|---|---|
| W1 | 工具上手 + 概念 + Python 异步 | 🟡 进行中（D1 互动页已交付） | 本地 `ai-agent-lab/week01/`，云端副本 `workspace/week01/`：**day1.html（首选入口）**、day1.md、model-comparison.md、async_hello.py（已验证可跑，总耗时 0.50s）。HTML 草稿保存在当前浏览器 localStorage，换浏览器/设备前先导出回传 |
| W2 | FastAPI + SSE 最小服务 | ⬜ 未开始 | |
| W3 | API 调用基础（国产模型、重试限流） | ⬜ 未开始 | 算法支线启动（每周 3 题 Hot100，Python） |
| W4 | 流式/结构化输出/Function Calling 手写 | ⬜ 未开始 | |
| W5 | 手写 Agent 循环 → 项目 0 | ⬜ 未开始 | CLI 工具调用 Agent |
| W6 | RAG：文档切分实验 + Embedding | ⬜ 未开始 | 口述支线启动（每周 2 次） |
| W7 | 向量库 pgvector + 检索链路 | ⬜ 未开始 | |
| W8 | 混合检索 + Rerank + 溯源兜底 | ⬜ 未开始 | |
| W9 | 评测集 + 评测报告 → 项目 1 | ⬜ 未开始 | 迷上我知识库问答，20+ 评测题 |
| W10 | ReAct/Plan-Execute + LangGraph | ⬜ 未开始 | |
| W11 | MCP 协议 + 上下文压缩 | ⬜ 未开始 | |
| W12 | 项目 2（面试 Agent / ECS 只读诊断 Agent） | ⬜ 未开始 | |
| W13 | Docker 部署 S01 ECS + trace 监控 | ⬜ 未开始 | 踩坑复盘成文 |
| W14 | 安全红线 + Spring AI 重写 + 微调概念速成 | ⬜ 未开始 | |
| W15 | 八股收口 + OpenClaw 三个 STAR 故事 | ⬜ 未开始 | |
| W16 | 模拟面试 + 简历 + HR 题 | ⬜ 未开始 | |

状态图例：⬜ 未开始 ｜ 🟡 进行中 ｜ ✅ 完成

## 决策与变更日志

- 2026-12-12：16 周计划制定并归档（`tips/2026-12-12-ai-agent-interview-plan.md`）
- 2026-12-15：W1 启动；创建 ai-agent-lab 工作区与 day1 任务包；确立本文件为跨会话进度源
- 2026-12-16：week01 任务底稿同步到 `workspace/week01/`，确立"本地干活 + GitHub 云端副本"双轨规则
- 2026-12-17：W1D1 改为 HTML 互动训练台；私有 Artifact 托管因当前 `ANTHROPIC_AUTH_TOKEN` 登录配置未能发布，先以本地/GitHub 单文件 HTML 交付。后续每日任务沿用相同交互：填写、自动保存、导出回传
- 2026-12-18：收到并归档 D1A 首次回传（`workspace/week01/day1-response.md`）；批改重点：矛盾法可构成完整证明，unknown 保守填充与具体虚构须区分，单轮网页评测不能外推为模型整体排名
