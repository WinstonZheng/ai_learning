---
title: Agent 记忆方式全景：七类方案、优劣与选型路径
date: 2026-12-17
tags: [Agent, 记忆系统, RAG, 知识图谱, OpenClaw, Claude-Code]
source: 14 篇公开资料调研 + Claude Code / OpenClaw 实践整理
---

# Agent 记忆方式全景：七类方案、优劣与选型路径

> 同主题可阅读 HTML 版：[Agent 记忆方式调研](2026-12-17-agent-memory-landscape.html)（含目录导航、对比矩阵、明暗主题）。

## 场景 / 问题

Agent 的跨会话记忆方案很多：直接增大上下文、写 Markdown、接向量数据库、使用 MemGPT/Letta、上 Zep 知识图谱，或者让模型自己管理记忆。选型时容易把“存储介质”误当成“记忆能力”，也容易在只有几十个记忆文件时过早引入重型服务。

本文回答三个问题：

1. 主流记忆方式各自解决什么问题、代价是什么；
2. 哪些基准结论和工程直觉并不靠谱；
3. 个人 Agent / OpenClaw 这类场景应该按什么顺序演进。

## 核心结论

**记忆系统的胜负主要取决于写入什么、如何整理、何时遗忘，而不是单纯选择哪种数据库。**

生产环境通常是混合架构：文件或数据库做事实源，全文或向量索引做检索，上下文窗口负责最终呈现。对个人运维知识库而言，Markdown + 索引 + Skills 的可审计方案是合理起点；优先补版本化、一致性检查和全文检索，而不是先上图数据库。

## 具体做法

### 1. 用“写—管—读”循环拆解需求

- **写入**：对话、工具结果、决策、偏好、技能；先判断来源是否可信。
- **管理**：去重、评分、合并、更新、失效、遗忘和版本留痕。
- **读取**：按相关性、时间和当前任务检索，只把最小高信号内容放入上下文。

再按功能分成四层：

| 类型 | 存什么 | 典型实现 |
|---|---|---|
| 工作记忆 | 当前窗口内的信息 | prompt、对话历史、compaction 摘要 |
| 情景记忆 | 具体经历、任务和工具结果 | transcript、JSONL、运行日志 |
| 语义记忆 | 抽象后的事实、偏好和决策 | `MEMORY.md`、用户档案、知识图谱 |
| 程序性记忆 | 流程、技能和可执行方法 | Skills、Runbook、代码库 |

真正困难的是层间转换：一段经历何时“毕业”为长期事实，旧事实何时失效，以及何时把哪段记忆取回上下文。

### 2. 按规模和审计需求选择方案

| 方案 | 最擅长 | 可审计性 | 资源成本 | 主要风险 |
|---|---|---|---|---|
| 长上下文 + 压缩 | 单次任务、短期连贯 | 中 | 低基础设施 / 高 token | 压缩丢细节、上下文腐烂 |
| Markdown + 索引 | 规则、偏好、运维档案 | 最高 | 最低 | 漏记、重复、规模后难召回 |
| 向量 RAG | 大量历史片段模糊召回 | 低 | 中 | 召回过时或矛盾内容、不可解释 |
| MemGPT/Letta 分层 | 长对话自主换页 | 中 | 中高 | 工具决策不稳定、延迟 |
| 时序知识图谱 | 多跳关系、事实更新 | 中 | 高 | 实体抽取错误、图运维复杂 |
| 学习型记忆控制 | 特定任务和基准 | 低 | 研究/训练成本高 | 难复现、难治理 |
| 技能 + 后台整合 | 流程复用、自动沉淀 | 较高 | 中 | 错误被固化、后台资源开销 |

七类方案的详细取舍：

1. **长上下文 + compaction**：零外部依赖、短期连贯性最好，但跨会话仍然失忆，且摘要必然丢细节。实施时先保证关键决策、未解决问题和最近使用文件的召回，再清理冗余工具结果。
2. **Markdown/文件分层**：少量高频内容每次加载，主题文件按需读取。透明、可手改、可 diff，但需要防止漏记、重复和索引膨胀。Claude Code 的 `CLAUDE.md` + auto memory、OpenClaw 工作区、Letta MemFS 都是这一路线。
3. **向量 RAG**：适合大规模历史片段的语义召回，但“相似”不等于“仍然正确”。必须配合时间、来源、去重和更新机制。
4. **MemGPT/Letta**：由 Agent 像操作系统换页一样管理核心记忆和归档记忆，控制力强，但多一次工具决策，框架也更重。
5. **时序知识图谱**：适合人物关系、多跳推理和“过去与现在”的事实更新；简单偏好或个人运维档案属于过度设计。
6. **学习型控制**：通过程序进化或强化学习学习写入、压缩和检索策略，研究价值高，但行为和成本尚不稳定。
7. **技能 + 后台整合**：把成功流程存成可复用技能，并在空闲时回顾近期经历、评分和合并。OpenClaw memory-core 的 Light → REM → Deep 三阶段 sweep 是典型实现；其价值在自动整理，风险是把错误反思固化成长期事实。

### 3. 用实证结论校准预期

- **存储格式不是魔法。** GitOfThoughts 对 none、Markdown、vector、graph、git 五种介质做对比后发现：新问题上没有哪种格式稳定带来帮助；只有检索案例与当前问题高度近似（相似度约 ≥0.8）时，准确率才明显提升。
- **基准高分不等于记忆连续。** LoCoMo、LongMemEval 偏重问答召回，对事实更新、时间顺序、矛盾消解和重构连贯性覆盖不足。选型时应加入自己的“修改旧事实”“跨周追踪一件事”测试。
- **厂商分数不能直接横向排名。** Mem0 自报 LoCoMo 92.5、LongMemEval 94.4；Zep 约 80.32/71.2；Letta 在 LoCoMo 约 74.0。模型、检索预算和配置不同，且多为厂商自测。
- **记忆会扩大安全攻击面。** 不可信内容可能经一次工具调用写入记忆，潜伏多个会话后在敏感话题中触发。网页、工具输出和陌生人消息不应自动升级为长期事实；需要来源隔离、写入审阅、diff 和删除能力。

### 4. 按阶段演进，而不是一次上齐基础设施

1. **现在：文件记忆 + 唯一事实源。** 一处维护完整档案，其他位置只放指针；定期检查失效路径、死链、索引漏登记和长期未核实事实。
2. **需要跨设备或多 Agent 共用时：版本化。** 将记忆档案、skills 和索引纳入私有 Git；提交前做密钥扫描，`.env`、token、私钥永不入库。
3. **主题文件约超过 100–200 个时：先加全文检索。** SQLite FTS5 或 ripgrep 通常就够；仍不足再考虑本地 embedding，不必先上图数据库。
4. **多运行时共享事实或历史达到上万条时：再评估记忆服务。** 优先选择可导出 Markdown、支持来源追踪、事实更新和彻底删除的方案，避免被单一存储锁定。
5. **任何阶段：保留审计与回滚。** 重要修改保留 Git diff 或带日期的备份；定期核对 IP、路径、容器名等易变事实，旧事实应标记失效而不是无限叠加。

## 示例

一个适合个人运维 Agent 的最小目录结构：

```text
~/.claude/
├── CLAUDE.md                    # 每会话加载：全局偏好与档案入口
├── servers/
│   ├── registry.md              # 服务器编号总台账
│   └── S01-example.md           # 单台机器的完整档案（唯一事实源）
└── skills/
    └── remote-ops/
        └── SKILL.md             # “如何操作”的程序性记忆

~/.claude/projects/<project>/memory/
├── MEMORY.md                    # 项目记忆索引，只放短指针
└── project-decisions.md         # 一文件一主题的事实记录
```

配套的维护检查可以写成简单清单：

```bash
# 1. 检查索引中的文件是否都存在（按实际记忆目录调整）
cd ~/.claude/projects/*/memory
grep -oE '\]\([^)]+\.md\)' MEMORY.md | tr -d ']()' | while read -r f; do
  [ -f "$f" ] || echo "missing: $f"
done

# 2. 搜索容易过期的基础设施信息
rg -n '([0-9]{1,3}\.){3}[0-9]{1,3}|/opt/|container|容器名' ~/.claude/servers/

# 3. 纳入 Git 前检查疑似凭证；命中后应人工确认，不要直接提交
rg -n 'LTAI|AKIA|ghp_|sk-[A-Za-z0-9]|BEGIN .*PRIVATE KEY' .
```

针对“事实更新”的验收问题，可以直接问 Agent：

```text
我之前记录的部署路径已经从 /opt/old 改为 /opt/new。
请找出所有引用旧路径的记忆和技能，说明哪些应更新、哪些属于历史记录应保留，
先给我变更清单，不要直接修改。
```

这比单纯测试“能否回忆起一条偏好”更能检验真实的记忆连续性。

## 适用边界

- 本文的量化分数来自特定论文和厂商报告，不能脱离模型、top-k、检索预算和评测方法直接比较。
- 文件式记忆适合个人和小团队；多用户、高并发、复杂权限和海量历史场景通常需要数据库与服务化检索。
- 后台“做梦”和自动反思会消耗模型与机器资源；小内存服务器应控制频率和数据规模。
- 全文检索解决“找到文件”，不自动解决“写入纪律、事实冲突和过时信息”；后者仍需定期整理。
- 不要把密钥、token、私钥或敏感个人信息写入公开仓库、长期记忆和命令轨迹。

## 参考

### 综述与框架

- [Memory in the Age of AI Agents: A Survey — Forms, Functions and Dynamics](https://arxiv.org/pdf/2512.13564v1)
- [Rethinking Memory in LLM based Agents: Representations, Operations, and Emerging Topics](https://arxiv.org/pdf/2505.00675v3)

### 工程实践

- [Claude Code: How Claude remembers your project](https://docs.anthropic.com/en/docs/claude-code/memory)
- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents)
- [Letta Docs: Memory](https://docs.letta.com/agent-sdk/memory)
- [OpenClaw: Memory overview](https://docs.openclaw.ai/concepts/memory)
- [OpenClaw: Dreaming](https://docs.openclaw.ai/concepts/dreaming)

### 基准与实证

- [Mem0: State of AI Agent Memory 2026](https://mem0.ai/blog/state-of-ai-agent-memory-2026)
- [Zep: State of the Art in Agent Memory](https://www.getzep.com/blog/state-of-the-art-agent-memory/)
- [ATANT v1.1: Continuity Evaluation](https://arxiv.org/pdf/2604.10981)
- [Discovering Effective Agent Memory Designs through Program Evolution](https://arxiv.org/pdf/2611.17068)
- [GitOfThoughts: Version-Controlled Reasoning and Agent Memory](https://arxiv.org/pdf/2606.14470v1.pdf)

### 安全

- [Trojan Hippo: Weaponizing Agent Memory for Data Exfiltration](https://arxiv.org/pdf/2605.01970)
- [Microsoft: Manage AI memory safety in agentic systems](https://learn.microsoft.com/en-au/security/zero-trust/sfi/manage-agentic-memory-safety)
