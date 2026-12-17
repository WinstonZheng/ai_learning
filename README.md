# ai_learning

AI Agent 底层原理学习笔记 & 代码。

## 目录结构

- **[PLAN.md](./PLAN.md)** — 学习计划总纲（阶段、进度、日志）
- **[agent-skills-watchlist.md](./agent-skills-watchlist.md)** — GitHub Agent skill/工具观察清单（按周追加、带学习优先级）
- **[skill-tree.md](./skill-tree.md)** — 我的已装技能树：画图、金融、学习研究、Agent 开发、运维等分类索引
- **karpathy-gpt/** — 跟 Karpathy「Let's build GPT」视频手撸的代码
- **tips/** — 单条主题技巧笔记（一文件一主题，模板见 `tips/_template.md`）
- **skills/** — 完整 Claude Code Agent Skill 存档（模板见 `skills/_template/`）
- **notes/** — 论文/博客阅读笔记
  - `01-*.md` — 阶段 1（LLM 基础）
  - `02-*.md` — 阶段 2（Agent 核心范式）
  - `03-*.md` — 阶段 3（手撸 Agent）
  - `04-*.md` — 阶段 4（进阶前沿）

## 技巧与 Skill 归档

`tips/` 和 `skills/` 的内容统一通过本机 `ai-learning-publish` skill 上传（含密钥扫描和校验）：

- 给一段主题/经验文字 → 自动整理成 `tips/` 笔记并推送
- 指定一个本地 skill（`~/.claude/skills/<name>`）→ 镜像到 `skills/` 并推送

## 参考资源

- Karpathy - Let's build GPT: https://www.youtube.com/watch?v=kCc8FmEb1nY
- Karpathy - ng-video-lecture: https://github.com/karpathy/ng-video-lecture
- Karpathy - nanoGPT: https://github.com/karpathy/nanoGPT
- Lilian Weng - LLM Powered Autonomous Agents: https://lilianweng.github.io/posts/2023-06-23-agent/
- Anthropic - Building effective agents: https://www.anthropic.com/engineering/building-effective-agents
