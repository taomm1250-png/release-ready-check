# Maintenance / 维护清单

## Release checklist

1. Update the stable version in `pyproject.toml` and its release heading in `CHANGELOG.md`.
2. Run `python -B -m unittest discover -s tests -v` and then `python -B release_check.py --root . --version vX.Y.Z --test-dir tests` with the actual planned version.
3. Inspect the patch and changelog before tagging. The check neither tags nor publishes packages.

## Reviewed and covered

- An empty test module and a suite with all tests skipped both fail; failing and passing suites are covered separately.
- Brackets around a release version must match; release dates must be real calendar dates. Unreleased headings and examples inside fenced blocks are ignored.

## Still open

- Decide whether to support PEP 440 pre-releases and dynamic versions. If supported, document exact matching rules with regression cases for tags and changelog entries.
- Decide whether to expose machine-readable output for release scripts. Keep the default human-readable output and make the JSON schema explicit before adding it.
- Try the example with an independent Python project before claiming wider adoption or compatibility.

The GPT–Codex handbook has its own [documentation maintenance checklist](docs/gpt-codex/maintenance.md). Review it separately from CLI release readiness.
