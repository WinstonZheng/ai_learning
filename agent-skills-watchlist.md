# Agent Skill / 工具观察清单（持续追加）

> 用途：跟踪 GitHub 上值得拆解、可能直接用进自己 Agent 项目的 skill / 工具。
> 维护：每周从 `memory/AI项目日报.md` 筛一批，按"对我 Agent 开发的相关度"排学习优先级。
> 状态标记：⬜未学 / 🔄在学 / ✅已拆解 / ⭐已落地使用。
> 数据说明：star 为入清单当日快照，benchmark 多为作者自测，落地前需独立验证。

## 学习优先级口径
- **P0 高**：直接命中我当前的 Agent 工程痛点（上下文、记忆、IM 接入、prompt/reviewer 工程）
- **P1 中**：架构思路有借鉴价值，按需深读
- **P2 低**：垂直领域或理念参考，了解即可

---

## 2026-W50（12/08–12/14）首批 7 个

### P0

#### 1. mksglu/context-mode ⭐38.0k · JavaScript · source-available
- 链接：https://github.com/mksglu/context-mode
- 是什么：编码 Agent 上下文瘦身插件。本地沙箱接管工具执行，完整输出存 SQLite FTS5，Agent 按需只取片段进窗口。
- 关键数据：36 组基准中位省 99.4% 上下文；Code Mode 写小脚本替代直接读数据；零遥测可离线；Hooks+MCP+Skills 接 11 家宿主；npm 周载 110 万。
- 学什么：**上下文工程**——"原始数据落盘 + 索引 + 按需取段"的落地模式，可对照我工作区"先 grep 再取段、图片走子 agent"的铁律看工程化实现。
- 状态：⬜ 未学

#### 2. hindsightai/hindsight ⭐68.5k · Python · MIT
- 链接：https://github.com/hindsightai/hindsight
- 是什么：会"学习"的 Agent 长期记忆系统，不止存聊天历史，自动提炼心理/决策模型；LongMemEval SOTA（弗吉尼亚理工独立复现）。
- 关键机制：retain/recall/reflect 三操作；Python/TS/Go SDK；LLM Wrapper 两行无侵入接入；自带 MCP server；25+ provider 含本地 Ollama。
- 学什么：**Agentic RAG / 长期记忆架构**，三操作接口设计与无侵入 wrapper 接法。
- 状态：⬜ 未学

#### 3. langbot-app/LangBot ⭐23.2k · Python · Apache-2.0
- 链接：https://github.com/langbot-app/LangBot
- 是什么：开源聊天 Agent 平台，一个后台接微信/企微/公众号/QQ/飞书/钉钉/Discord/Telegram 等十余个 IM。
- 关键机制：可视化 Workflow+Agent+知识库 RAG，可挂 n8n/Dify/MCP，主流模型或本地 Ollama，一键自部署；已把 OpenClaw 列为可接入后端。
- 学什么：**多 IM 适配层 + 工作流编排**，与我正在用的 OpenClaw 同赛道，直接对照它的渠道抽象和 RAG 编排。
- 状态：⬜ 未学

#### 4. DietrichGebert/ponytail ⭐212k · JavaScript · MIT
- 链接：https://github.com/DietrichGebert/ponytail
- 是什么：编码 Agent 的"懒资深开发" SKILL（本质单个 SKILL.md 提示词），逼 Agent 先复用再动手、只写必需代码但不砍安全与测试。
- 关键机制：复用优先级阶梯 + 不对称护栏（防护永不砍）+ 全新 reviewer 多轮评审直到零发现、永不自动 merge。自测代码 -53%/token -45%/成本 -26%。
- 学什么：**prompt 工程与多 Agent reviewer 闭环**。深度拆解已存 `memory/learning/agent-ponytail原理拆解.md`。
- 状态：🔄 已拆解原理，待对照改造自己的规则

### P1

#### 5. jackwener/OpenCLI ⭐32.9k · JavaScript · Apache-2.0
- 链接：https://github.com/jackwener/OpenCLI
- 是什么：把任意网站变成 Agent 可调用的 CLI，经浏览器桥接驱动已登录 Chrome，170+ 站点适配器（B站/知乎/小红书/Reddit/X）。
- 关键机制：JSON 确定性输出、免导 cookie、零内置 LLM token；4 个 SKILL.md，npx 一键装。
- 学什么：**Browser/Computer Use 落地**、登录态网站操作的适配器模式；与 /tmp/agent-browser 同赛道可对比。
- 状态：⬜ 未学

#### 6. RinDig/icm-architect ⭐9.1k · Python · MIT
- 链接：https://github.com/RinDig/icm-architect
- 是什么：用文件夹结构当 Agent 架构（ICM 方法论），编号目录管顺序、Markdown 存状态，单 Agent 读文件替代多 Agent 编排框架。
- 学什么：**单 Agent + 文件系统状态**的极简编排思路，反思何时不该上多 Agent。
- 状态：⬜ 未学

### P2

#### 7. wrong-nebula/sculta ⭐17.6k · Rust · GPL-3.0
- 链接：https://github.com/wrong-nebula/sculta
- 是什么：给 Agent 用的纯 Rust 无头 3D 建模引擎，1.7MB 单文件替代 953MB headless Blender。
- 关键机制：声明式 Sculta-Pipe 语言 + 语义选择器替掉脆弱 bpy；MCP（仅 4 工具/900 token）/CLI/WASM；冷启比 bpy 快 77~89 倍。
- 学什么：仅作"重型软件→Agent 小工具"的极简 schema 设计样本，3D 非当前方向。
- 状态：⬜ 未学

---

## 2026-W53（12/28–01/03）主人推荐

### P0

#### 8. poteto/pstack（Lauren Tan @poteto / 土豆姐）· Cursor & Claude Code 插件 · MIT
- 官方源头：https://github.com/cursor/plugins/tree/main/pstack （`cursor/plugins` 仓库快照 31.8k★，2026-12-30；pstack 子目录含 MIT LICENSE，站点整理时版本 v0.15.51）
- 中文精读站：https://poteto.fyi/pstack ｜ 首页：https://poteto.fyi/
- 跨宿主移植参考：https://github.com/michael-denyer/pstack-claude ⭐5.95k · MIT（2026-12-30 快照）
- 是什么：Lauren Tan（React Compiler 核心团队、前 Meta/Netflix/Cursor）公开使用的严谨工程 Agent 技能包。入口 `/poteto-mode` 自动匹配 22 个 playbook（feature/bug-fix/refactor/perf/investigation/autonomous-run/shipping 等），外围有验证、评审、写作、委派和过夜自治技能。
- 关键机制：①Prompt 五要素=目标、可判 Pass/Fail 的 Done、真实证据、已知线索、硬约束；②`/in-your-own-words` 先复述目标，治意图错位；③`/create-verification-skill` 为项目生成可运行验证闭环，强调真实命令/录屏/落库值而非 build passed；④`/correct` 把重复错误上移成架构约束、类型、Lint、测试或脚本，而不是只写 Markdown 提醒；⑤信任阶梯从单 Agent 验证闭环到 worktree/云端沙箱并行、通宵契约（可测完成条件+决策日志+卡死逃生口）；⑥`/unslop`、`/no-comments`、多模型 arena/swarm 控制代码与评审质量。
- 学什么：对照 OpenClaw 本机技能体系，不盲目安装 Cursor 插件；优先迁移「验证技能化、重复纠错门禁化、子 Agent 读大批量材料、过夜任务契约化、结论必须带证据」。与现有 `github-repo-trial`、`bill-screenshot-ocr`、`gateway-memory-maintenance`、图片 OCR 子 Agent 和记账校验流程同源，可作为下一阶段技能重构蓝本。
- 风险/边界：poteto.fyi 是第三方中文整理站（虽标注一手来源与出处），不是 poteto 官方域名；官方能力绑定 Cursor/Claude Code 的命令、插件和模型路由，OpenClaw 只能借鉴工作流与 SKILL 结构。第三方移植版需按 `github-repo-trial`/`npm-package-audit` 先审计，不直接给主账号或仓库权限。
- 状态：🔄 已完成来源核验与入门精读，待做「pstack × OpenClaw 技能迁移清单」

---

## 本周脉络（2026-W50）
热点从"造 Agent 框架"转向**给 Agent 做基础设施**：
- 记忆/窗口：context-mode、Hindsight
- 手和嘴（接真实系统）：OpenCLI、LangBot
- 干活质量：ponytail、sculta
- 编排理念：icm-architect

## 学习排队建议（结合周末整块 60-90 分钟节奏）
1. context-mode（上下文工程，最贴痛点）
2. Hindsight（长期记忆/RAG）
3. LangBot（IM 编排，对照 OpenClaw）
4. ponytail（已有拆解，做一次动手改造）
