# Release Ready Check

A small, dependency-free pre-release check for Python projects. It catches a common mistake: tagging one version while `pyproject.toml` or the latest released entry in `CHANGELOG.md` says another.

Requires Python 3.11+. No package install required. From this repository:

```sh
python release_check.py --root . --version v0.1.1 --test-dir tests
```

For another project, point `--root` at its directory and pass its planned tag. The check reads a static `[project].version` and expects a Markdown heading such as `## [1.2.3] - 2026-12-14`. An Unreleased heading is skipped. This first release supports stable X.Y.Z versions only; dynamically generated versions and prereleases are out of scope.

Exit code 0 means the requested checks passed; 1 means they failed. Without `--test-dir` the checker only reads files. With it, Python executes the project's tests, so only use it for code you trust. It does not push tags or publish packages.

Run this tool's test suite: `python -B -m unittest discover -s tests -v`.

## 中文速用

发版前核对项目版本、变更日志和预定标签是否一致；需要时用 `--test-dir tests` 跑测试。工具不会提交代码、创建标签或发布软件包。

## Maintaining this project

- [How to contribute](CONTRIBUTING.md)
- [GPT × Codex maintenance workflow and handoff templates](docs/gpt-codex/README.md)
- [Release checklist and remaining work / 维护清单](MAINTENANCE.md)

The changelog heading style follows the stable-release convention used by [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). The checker intentionally handles a subset, not arbitrary Markdown or all Python package version formats. The test runner uses [Python's unittest discovery](https://docs.python.org/3/library/unittest.html#test-discovery).

MIT licensed.
