# 我的技能树（Skill Index）

> 用途：快速知道「这件事该调哪个技能」。记录已安装/已沉淀技能的分类、用途和来源。
> 更新：2026-12-23。技能状态以 `openclaw skills list` 为准（未 ready 的多为不适用或缺少依赖/配置）。
> 来源标记：`workspace` = 第三方安装到工作区；`workshop` = 实战后沉淀的 learned skill；`bundled/extra` = OpenClaw 自带。
> 详细进度仍以 `progress/ai-agent-interview.md` 为准；本文件是**工具索引**，不是学习进度表。

---

## 🎨 画图 / 可视化

| 技能 | 什么时候用 | 来源/位置 |
|---|---|---|
| **diagram-design** | **主力画图技能**。54 种技术/产品图：架构、流程、时序、状态机、ER、数据流、Sankey、泳道、Wardley、用户旅程等；输出自包含 HTML+内联 SVG，可导 PNG/PDF；支持 draw.io/Mermaid/Excalidraw/PlantUML 导入 | `workspace/skills/diagram-design`，v2.6，MIT，源自 cathrynlavery/diagram-design |
| **drawio-diagrammer-skill** | 生成 draw.io 流程图、ERD、架构、时序、类图，带强制视觉 QA；适合要 `.drawio` 且需规范布局时 | `workspace/skills/drawio-diagrammer`，ClawHub @spotlight-revenue，v0.1.1，Safe |
| **drawio-diagram-export** | 我们自己沉淀的 draw.io 导出流程：生成 drawio+SVG、中文 PNG 预览并做版式质检；含中文字体路径 | `workshop` |
| **diagram-maker** | 快速概念图、流程、教学图；可选 clean SVG、架构 SVG、Excalidraw | `bundled/extra` |
| **visualize** | 在对话/仪表盘里生成内联视觉内容或 widget | bundled |
| **canvas** | 在配对的 macOS 面板展示/导航 widget，不是导出图片 | bundled/extra |
| **creative-project** | 品牌、视觉识别、海报、插画等创意设计项目 | bundled/extra |
| **meme-maker** | 表情包/梗图搜索、模板与生成 | bundled/extra |
| **create-blobster** | Blobster 头像/图标设计与渲染 | bundled/extra |

**选用顺序：**
- 要正式、编辑级、图种复杂 → `diagram-design`
- 要 draw.io 标准 UML/ERD/架构图并强制视觉检查 → `drawio-diagrammer-skill`
- 要 `.drawio` + 中文 PNG 导出、复用已跑通的中文字体流程 → `drawio-diagram-export`
- 要快速草图/手绘风 → `diagram-maker` / Excalidraw
- 首次使用 `diagram-design` 会询问默认视觉风格；可选 keep default 或提供网站/设计系统色板。

---

## 💰 金融 / 记账 / 资产

| 技能 | 用途 | 来源 |
|---|---|---|
| **financial-analysis** | 多资产风险平价、滚动调仓、回测、收益风险指标与图表；Python 依赖尚未安装 | `workspace`，ClawHub @wzratgit |
| **ashare-financial-report-analysis** | A 股财报 16 节结构化拆解、三表核验、跨季度对比 | `workspace`，@chenxyzcyxpp |
| **bond-fund-risk-analysis** | 债基久期/杠杆/回撤、券商资管风险、下跌与分红除息诊断 | `workshop` |
| **monthly-asset-snapshot** | 6 账户截图 OCR、对账、大类占比、环比与资产月报 | `workshop` |
| **bill-screenshot-ocr** | 微信/支付宝/银行账单 OCR、退款/取消单/跨渠道去重、落日记账 | `workshop` |

相关档案：`memory/finance/金融分析Skill工具箱-2026-12-17.md`、`资产月报.md`、`风险测评与目标配置-2026-12-15.md`。

---

## 📚 学习 / 研究 / 信息获取

| 技能 | 用途 | 来源 |
|---|---|---|
| **ai-learning-resume** | 继续 AI 备战学习：先同步仓库，以 `progress/ai-agent-interview.md` 为唯一进度源 | `workshop` |
| **ai-watchlist-curation** | 每周把 GitHub AI 工具筛进 `agent-skills-watchlist.md`，标优先级 | `workshop` |
| **x-public-post-fetch** | 解析单条 X 公开帖、X Article、配图；视频仍受托管网络限制 | `workshop` |
| **github-project-principle-research** | 不安装，只读拆解 GitHub 项目原理、机制与可信度 | `workshop` |
| **rental-listing-fetch** | 找房/租房：抓真实房源，按地铁、户型、租金、步行距离筛选 | `workshop` |
| **notion** | Notion 页面、Markdown、数据库与 API 操作 | bundled/extra |
| **weather** | 天气与预报 | bundled |

---

## ✍️ 写作 / 表达审查

| 技能 | 用途 | 来源 |
|---|---|---|
| **chinese-pos-expression-audit** | 从名词、动词、形容词、副词关系审查中文句段：主谓动宾、修饰范围、搭配、歧义、比喻与句间前提，给保留原意的最小改法；适合打磨说理文、规范和教程 | `workspace/skills/chinese-pos-expression-audit`，源自 ditingdapeng/ThinkingLearning，固定提交 `344e126`；个人学习使用，无 API/脚本依赖 |

---

## 🤖 Agent / Prompt / 开发工程

| 技能 | 用途 | 来源 |
|---|---|---|
| **concise-structured-prompts** | 反废话/去重、金字塔原理、方案与报告结构化；含可复用模板 | `workshop` |
| **skill-creator** | 创建、修复、校验 AgentSkill | bundled/extra |
| **spike** | 一次性技术原型，验证可行性并给结论 | bundled/extra |
| **github-repo-trial** | 第三方 GitHub 仓库安全审查、依赖安装、测试与本地试跑 | `workshop` |
| **npm-package-audit** | npm 包/安装脚本审计，混淆代码沙箱、副作用与网络行为检查 | `workshop` |
| **clawhub-skill-vetting** | 搜索、用完整 `@publisher/slug` 校验并安装 ClawHub 技能 | `workshop` |
| **browser-automation** | 多步网页操作、登录检查、标签管理与失效引用恢复 | bundled/extra |
| **python-debugpy** | Python pdb/断点/debugpy 远程调试 | bundled/extra |
| **node-inspect-debugger** | Node.js inspect、CDP、堆与 CPU 分析 | bundled/extra |

---

## 🛠 OpenClaw 运维 / 通道 / 凭据

- `openclaw-cron-edit`：定时任务时间、Prompt、投递、静默修改。
- `gateway-memory-maintenance`：内存/swap 诊断、会话存储清理、容器重启边界。
- `session-context-recovery`：会话过大、history omitted、压缩失败恢复。
- `control-ui` / `node-connect`：Control UI 与节点连接排障。
- `volcengine-credential-setup`：火山方舟 key、MCP、embedding 配置与验证。
- `healthcheck`：主机 SSH、防火墙、更新、暴露面、备份与磁盘审计。

---

## 🎬 媒体 / 内容解析

- `inbound-media-parse`：视频/语音转写、关键帧分析；本地 Whisper + ffmpeg。
- `drawio-diagram-export` 也可用于把解析出的结构做成图（见图类）。

---

## 🧭 待实践 / 待补依赖

- [ ] **diagram-design**：用一张真实架构图完成首次 style onboarding，验证 HTML/SVG/PNG 导出。
- [ ] **financial-analysis**：首次运行前按需安装 yfinance/pandas/numpy/matplotlib 等依赖，并用 CSV/现有持仓试跑。
- [ ] **ashare-financial-report-analysis**：选一家公司最新财报做一次完整 16 节拆解。
- [ ] **financial-analysis-toolkit / cn-financial-deep-analysis**：需要时再核验安装。
- [ ] **X 视频分析**：等主人提供可下载视频或 B站/YouTube 镜像后跑通长视频转写。

---

## 维护规则

1. 新技能安装后，在对应分类加一行：名称、用途、来源/路径。
2. 新技能先 `verify`/安全审查，再标 ready；未装依赖的写入「待实践」。
3. 学习进度不写在这里，统一更新 `progress/ai-agent-interview.md`。
4. 深度原理笔记放 `memory/learning/` 或 `tips/`，本树只做索引。
