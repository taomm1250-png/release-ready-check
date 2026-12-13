# GPT × Codex 维护手册

这组文件用于把一次维护任务从讨论交到实现，再交到验收。它不需要机器人互聊，也不假设新会话记得旧会话。目前是手动流程：**由维护者确认边界，再把任务单交给 Codex。**

| 环节 | 交付物 | 谁确认 |
| --- | --- | --- |
| 发现问题 | 最小复现、预期行为、实际行为 | 维护者确认问题值得改 |
| GPT 整理 | [任务单](task-and-handoff.md#1-任务单)；将已知事实和待核实项分开 | 维护者确认范围和验收条件 |
| Codex 实现 | 代码改动、回归测试、[交接单](task-and-handoff.md#2-交接单) | 维护者或审查者复核 |
| 发布前验收 | 测试输出或 CI 链接、未验证项、回退办法 | 维护者决定是否合并、发版或部署 |

**从一个小问题开始。** 把 [任务与交接模板](task-and-handoff.md) 复制出来，限制只改解决问题所需的文件。交接时带上仓库、分支和提交 SHA；下一位先看该提交的差异和测试结果，再做后续工作。环境不可用时标为阻塞，不把未运行的测试填成通过。看看 [本仓库的回归修复例子](worked-example.md)。

**规则怎么分层：**长期不变的仓库约定、测试入口、禁止修改的范围适合放在项目的 `AGENTS.md`；当前任务的预期结果、允许改动和验收条件放任务单；实际发生了什么放交接单。模板不提供账号权限，也不代替维护者的发布授权。不要把 token、账号数据、生产日志原文或私有路径放入公开记录。

## 可运行的交接检查

用 [交接记录检查器](handoff-check.md) 检查提交号、验收结果和证据是否完整。它会保留「阻塞」和「已验证」的区别，不执行交接里记录的操作。

## 怎么继续维护

- [停机恢复、验收和试用清单](maintenance.md)：接手人先核对什么，怎样判断流程有没有减少返工。
- 本仓库的长期开发约定见 [AGENTS.md](../../AGENTS.md)。它没有把待办任务写成长期指令。

- [ChatGPT / Codex 功能故障排查](bug-triage.md)：区分上游事故、客户端问题、审批拦截和未验证的安全问题。

## 参考来源

- OpenAI 的 [Iterating Development Workflows with Codex](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex)：参考了可接续的项目记录和证据链。
- OpenAI 的 [Using Goals in Codex](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex)：参考了把成功条件、验证方式和停止条件提前写清楚。
- OpenAI 的 [Custom Code Review rules for Codex](https://developers.openai.com/blog/custom-code-review-rules-for-codex)：参考了把仓库特有的审查标准留在项目里。

模板是本项目的工作约定，不是 OpenAI 官方模板或必须的文件结构。
