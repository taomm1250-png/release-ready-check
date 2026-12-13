# Repository instructions

- This repository contains a dependency-free Python release checker and a GPT–Codex maintenance guide. Keep project code and guidance changes scoped separately.
- Before changing release logic, write down the expected and actual behavior and add a focused regression test. Check on Python 3.11+:
  `python -B -m unittest discover -s tests -v`
  `python -B release_check.py --root . --test-dir tests`
- For documentation-only changes, verify repository links and commands; distinguish walkthroughs and simulated examples from work actually performed.
- Distinguish tests passed, checks not run, and blockers in the final report. Never infer deployment or real-world usage from CI.
- No tags, publishing, external messages, or configuration changes without explicit task authorization. Do not include credentials, private logs, or internal paths in public examples.
- For pausing or transferring work, use the [task and handoff templates](docs/gpt-codex/task-and-handoff.md).
