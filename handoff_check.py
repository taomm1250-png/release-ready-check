#!/usr/bin/env python3
"""Validate a GPT/Codex handoff record; never execute commands in the record."""
import argparse
import json
from pathlib import Path
import re
import sys

COMMIT = re.compile(r"(?:[a-f0-9]{40}|[a-f0-9]{64})")
STATUSES = ("verified", "partial", "blocked")
RESULTS = ("passed", "failed", "not_run", "blocked")

def nonblank(value):
    return isinstance(value, str) and bool(value.strip())

def unique_object(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError(f"duplicate JSON field: {key}")
        result[key] = value
    return result

def reject_constant(value):
    raise ValueError(f"invalid JSON constant: {value}")

def validate(record, require_verified=False):
    if not isinstance(record, dict):
        return ["record must be a JSON object"]
    errors = []
    if type(record.get("format_version")) is not int or record["format_version"] != 1:
        errors.append("format_version must be 1")
    for key in ("task_id", "repository", "next_action"):
        if not nonblank(record.get(key)):
            errors.append(f"{key} must be nonempty text")
    commit = record.get("base_commit")
    if not isinstance(commit, str) or not COMMIT.fullmatch(commit):
        errors.append("base_commit must be a full 40- or 64-character lowercase Git commit SHA")
    status = record.get("status")
    if status not in STATUSES:
        errors.append("status must be verified, partial or blocked")
    if require_verified and status != "verified":
        errors.append("--require-verified requires status=verified")
    if status == "blocked" and not nonblank(record.get("blocker")):
        errors.append("blocked records need a blocker")
    if status == "verified" and record.get("blocker") not in (None, ""):
        errors.append("verified records cannot have a blocker")
    checks = record.get("checks")
    if not isinstance(checks, list) or not checks:
        errors.append("checks must be a nonempty list")
        return errors
    names = set()
    for index, check in enumerate(checks, 1):
        label = f"checks[{index}]"
        if not isinstance(check, dict):
            errors.append(f"{label} must be an object")
            continue
        name = check.get("name")
        if not nonblank(name):
            errors.append(f"{label}.name must be nonempty text")
        elif name.strip() in names:
            errors.append(f"{label}.name duplicates an earlier check")
        else:
            names.add(name.strip())
        result = check.get("result")
        if result not in RESULTS:
            errors.append(f"{label}.result must be passed, failed, not_run or blocked")
        if result in ("passed", "failed") and not nonblank(check.get("evidence")):
            errors.append(f"{label} needs evidence for result={result}")
        if result in ("not_run", "blocked") and not nonblank(check.get("reason")):
            errors.append(f"{label} needs a reason for result={result}")
        if status == "verified" and result != "passed":
            errors.append(f"{label} is not passed; record cannot be verified")
    return errors

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path, help="Local JSON record")
    parser.add_argument("--require-verified", action="store_true", help="Reject blocked or partial records")
    args = parser.parse_args(argv)
    try:
        record = json.loads(args.record.read_text(encoding="utf-8-sig"),
                            object_pairs_hook=unique_object, parse_constant=reject_constant)
    except (OSError, ValueError, RecursionError) as exc:
        print(f"FAIL: cannot read handoff JSON: {exc}", file=sys.stderr)
        return 1
    errors = validate(record, args.require_verified)
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print(f"Valid handoff record; status={record['status']}. Evidence was not independently checked.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
