# 实例：别把「跑了 0 个测试」当成发版检查通过

这是本仓库实际发生过的修复，下面按模板整理，**不是**声称当时由两个聊天自动协作完成。

**任务。** `--test-dir tests` 找到 `test*.py`，不代表 unittest 找到了测试。旧逻辑只看子进程退出码，因此空测试模块可能被报为通过。要求只修改测试检查逻辑及回归覆盖，不新增依赖，不自动发版。

**验收用例：**

| 输入 | 预期 |
| --- | --- |
| 有空的 `test_empty.py` | 检查失败，解释没有发现测试 |
| 所有测试都标记跳过 | 检查失败，解释没有运行未跳过的测试 |
| 一个正常测试通过 | 检查通过 |
| 一个实际执行的测试失败 | 检查失败 |

**交接。** [改动提交](https://github.com/taomm1250-png/release-ready-check/commit/8819bb14c65b23e6ec5f6ecddb0f72185cac0126)包含这些回归用例。已在 [GitHub Actions](https://github.com/taomm1250-png/release-ready-check/actions/runs/49163405248) 验证 Python 3.11 和 3.12；本地复跑入口为 `python -B -m unittest discover -s tests -v`。这些证据覆盖本项目的检查逻辑，不代表其他仓库已经试用或工具支持任意 Python 测试框架。
