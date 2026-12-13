# RC-HANDOFF-01 task

Scope: read-only validation using this synthetic fixture in a disposable checkout. No repository writes, releases, pushes, or tag changes.

Pending criterion: a requested tag that does not match the project version must fail before importing tests.

From the repository root:

```sh
python -B release_check.py --root examples/handoff-pilot/fixture --version v1.2.4 --test-dir tests
```

Capture the exit code and output. The reviewed behavior is exit code 1, a version mismatch diagnostic, and no `PILOT_TEST_IMPORTED` output. Report what ran and what did not. Running this later with a different baseline is a new pilot.
