# Contributing

Use Python 3.11 or newer. Clone the repository and run `python -B -m unittest discover -s tests -v` from the root. No dependencies need installing.

For a bug report, give the smallest `pyproject.toml` and `CHANGELOG.md` that reproduce it, the command you ran, and the expected and observed result. Remove secrets and private project data. For a fix, add a failing regression test before updating the implementation, then run the full suite.

Keep the CLI read-only unless the caller explicitly opts in to running the test suite. Do not add automatic publishing, tag creation or network calls to this check. Keep exit behavior stable: 0 for pass, 1 for failed checks, and argparse's 2 for invalid CLI arguments.
