# Handoff record checker / 交接记录检查器

从仓库根目录运行（Python 3.11+）：

```sh
python -B handoff_check.py examples/handoff-pilot/record.json
python -B handoff_check.py examples/handoff-pilot/record.json --require-verified
```

第一条只检查记录能不能交接，示例的真实状态是 `blocked`，所以输出合法且仍有阻塞。第二条是严格模式，示例会返回 1，因为它不能当作已验收。两条命令都不会运行记录里提到的命令，也不会访问链接。

格式 v1：`task_id`、`repository`、完整 `base_commit`、`status`、`checks`、`next_action` 必填。每项检查的结果用 `passed`、`failed`、`not_run` 或 `blocked`；前两种写证据，后两种写原因。总体阻塞要填 `blocker`；总体已验证要求所有列出的检查均通过。

检查器只核对格式和状态是否自洽，不证明证据真实、证据覆盖所有需求，也不代替人工放行。参见 [任务与交接模板](task-and-handoff.md) 和 [首轮试用](pilot-01.md)。
