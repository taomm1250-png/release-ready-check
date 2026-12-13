# ChatGPT / Codex 功能故障排查笔记

核对日期：2026-12-14。这里记录可公开引用的产品故障和本仓库的维护观察，不把普通错误当安全漏洞，也不宣称这些历史故障现在仍然存在。

## 已由上游确认

| 表现 | 上游记录 | 排查意义 |
| --- | --- | --- |
| Codex Cloud 偶发无法启动或恢复任务 | [12 月 7 日结案的云任务事故](https://status.openai.com/incidents/yyndt3wp)，已恢复 | 同时有多条云任务受影响时，先核对服务事故和时间范围。不能用云事故解释本机沙箱拒绝。 |
| ChatGPT 网页功能及 Codex Web 同时出错 | [12 月 10 日网页事故](https://status.openai.com/incidents/c2mx5gsw)，已恢复 | 如果普通网页对话和 Codex Web 同时异常，先区分平台故障与单项目配置。 |
| 新版桌面客户端无法创建 Work 对话 | [10 月 7 日桌面事故](https://status.openai.com/incidents/01M4ADHMMBK7K92NJFJ0DXRYJM)，上游发布更新修复 | 只有某个客户端受影响时，记录客户端版本，并核对用户实际使用的是桌面、网页还是 CLI。 |

## 已进入发布版的 Codex 修复

[Codex CLI 0.177.0 发布说明](https://github.com/openai/codex/releases/tag/rust-v0.177.0)列出了两项与任务交接直接相关的功能修复：

| 上游修复 | 对维护的启发 |
| --- | --- |
| 自动压缩对话上下文期间发出的新指令，现在会带入压缩后的下一次模型请求。[修复 PR #66531](https://github.com/openai/codex/pull/66531) | 长任务中有关键改动时，把新要求写进任务交接文件，查看下一轮是否按它执行；不能只凭消息已发出就视为指令已生效。 |
| 项目说明在慢环境中可能因加载过早超时；该发布版将加载等待时间放宽到五分钟。[修复 PR #66604](https://github.com/openai/codex/pull/66604) | 对项目规则疑似未读取的问题，先区分「说明没加载」和「已加载但未遵守」。在自己的示例项目中，可用一个不含敏感数据的规则标识，核对本轮是否读到了预期版本。 |

以上是公开发布说明中的修复，不是本仓库复现结果。它们不解释下文的 Windows CLI 审批失败，也不代表桌面或网页一定有同一问题。没有发现或验证新的安全漏洞。

## 本地观察：只读交接核验没有执行

见[首轮试用](pilot-01.md)。Windows 上的 Codex CLI 0.177.3 在一次非交互、只读试用中没能执行读操作。会话仍能给出答复，但明确说没有读取任务文件、没有跑测试。后来任务负责人运行合成探针，功能检查通过。这证明**交接任务未在该 Codex 会话中执行**，不证明 Codex 读权限有缺陷，也不证明安全漏洞。

本次配置使用只读沙箱和不请求审批。按[官方沙箱说明](https://learn.chatgpt.com/docs/sandboxing?surface=cli)与[审批说明](https://learn.chatgpt.com/docs/agent-approvals-security)，沙箱范围和审批策略是两回事；若操作需要审批，不请求审批并不会把它变成允许。此次还没排除工作目录、Windows 文件权限、启动配置和会话宿主差异。[Windows 沙箱说明](https://learn.chatgpt.com/docs/windows/windows-sandbox)

相似但未证实是同一问题的上游线索：[公开 Issue #62943](https://github.com/openai/codex/issues/62943)描述的是 Windows 桌面 Work 的权限选项异常，不等于我们在 CLI 观察到的失败。不要合并成一个缺陷。

## 下次遇到相似现象

1. 写清时间和时区、产品界面、客户端版本，以及受影响的是一个任务还是多个任务。先对照服务状态，别根据一次报错修改全局策略。
2. 在自己有权限的空白示例里，记录预期和实际结果。分清「工具没获准启动」「命令启动但返回错误」「命令成功但结果不对」。仅在确认测试范围允许时再做正常的功能验证，不降低原有隔离或审批要求。
3. 交接单记为已验证、未运行或阻塞；提供脱敏的错误摘要，别上传原始日志、账号、密钥或路径。普通产品问题走 [OpenAI 支持](https://help.openai.com/en/articles/6614161-how-can-i-contact-support)；疑似越权或数据泄露停止测试，通过 [官方安全漏洞渠道](https://help.openai.com/en/articles/6653653-how-to-report-security-vulnerabilities-to-openai)私下报告。
