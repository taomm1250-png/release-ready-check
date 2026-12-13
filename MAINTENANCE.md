# Maintenance / 维护清单

## Before each release

1. Update the stable version in `pyproject.toml` and add the corresponding released section to `CHANGELOG.md`.
2. Run `python -B -m unittest discover -s tests -v`.
3. Run `python -B release_check.py --root . --version vX.Y.Z --test-dir tests`, replacing `X.Y.Z` with the planned tag. Confirm the test output shows a nonzero test count.
4. Review the diff and changelog before tagging. The CLI does not create tags or publish packages.

## Open work / 待维护

| Priority | Task | How to verify the fix |
| --- | --- | --- |
| P1 | **Fail when unittest discovers zero tests.** The current pre-check finds `test*.py` files, but a file can exist without defining any runnable tests. | A fixture containing an empty `test_empty.py` returns exit 1 with a clear message. A fixture with one passing test still returns exit 0. |
| P2 | **Tighten changelog version headings.** The current pattern allows unmatched brackets around the version. | Accept `## 1.2.3` and `## [1.2.3] - YYYY-MM-DD`. Reject `## [1.2.3` and `## 1.2.3]`. Keep the fenced-code regression test passing. |
| P2 | **Add pull request CI for Python 3.11 and 3.12.** The current release documents local tests but does not run them in GitHub Actions. | A pull request runs unittest discovery and the CLI smoke test on both versions; a broken fixture makes the check fail. CI needs no publish permissions. |
| Later | **Decide whether to support prereleases.** Stable `X.Y.Z` is the current contract; don't silently normalize `1.2.3rc1` into `1.2.3`. | If added, document supported formats and add tests for matching and mismatching tags and headings. |

## Bug reports / 反馈问题

Include your Python version, the command you ran, the smallest sample of `pyproject.toml` and `CHANGELOG.md` that reproduces the issue, and the expected and actual exit codes. Share minimal examples, not credentials or private repository contents.
