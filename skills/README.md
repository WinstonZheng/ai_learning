# skills/ — Agent Skill 存档

归档完整的 Claude Code Agent Skill（每个子目录是一个独立 skill，含 `SKILL.md` 及配套脚本/参考资料）。

## 约定

- 每个 skill 一个目录，名字用 kebab-case，与 `~/.claude/skills/` 下的目录名一致
- 必备 `SKILL.md`，frontmatter 至少包含 `name` 和 `description`，模板见 [`_template/SKILL.md`](./_template/SKILL.md)
- 本目录是**发布存档**：事实源仍是本机 `~/.claude/skills/`，改 skill 在本机改，再重新上传；不要在仓库里改完反向覆盖本机
- 插件自带的 skill（superpowers 等软链目录）不属于个人 skill，不上传
- 禁止提交 `.env`、`*.key`、私钥、token 等凭证

## 上传方式

通过本机的 `ai-learning-publish` skill 上传（说"把 xxx skill 上传到 ai_learning"即可触发），它负责镜像复制、垃圾文件排除、密钥扫描、commit 和 push，不要手动 `git push`。
