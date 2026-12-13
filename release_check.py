#!/usr/bin/env python3
"""Check version and changelog consistency before releasing a Python project."""
import argparse
from pathlib import Path
import re
import subprocess
import sys
import tomllib

VERSION = re.compile(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)")
HEADING = re.compile(r"^##[ \t]+\[?(\d+\.\d+\.\d+)\]?(?:[ \t]+-[ \t]+\d{4}-\d{2}-\d{2})?[ \t]*$", re.MULTILINE)

def inspect(root, expected=None):
    """Return (version, problems); do not write any project files."""
    issues = []
    try:
        with (root / "pyproject.toml").open("rb") as f:
            version = tomllib.load(f).get("project", {}).get("version")
    except (OSError, ValueError, AttributeError) as err:
        return None, [f"Cannot read pyproject.toml: {err}"]
    if not isinstance(version, str) or not VERSION.fullmatch(version):
        return None, ["[project].version must be a static X.Y.Z stable version (e.g. 1.2.3)."]
    if expected is not None and expected.removeprefix("v") != version:
        issues.append(f"Requested release {expected!r} does not match project version {version}.")
    try:
        contents = (root / "CHANGELOG.md").read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError) as err:
        return version, issues + [f"Cannot read CHANGELOG.md: {err}"]
    sections = []
    fence = None
    for line in contents.splitlines():
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if marker:
            mark = marker.group(1)
            if fence is None:
                fence = mark
            elif mark[0] == fence[0] and len(mark) >= len(fence) and not line[marker.end():].strip():
                fence = None
            continue
        if fence is None:
            sections.append(line)
    headings = HEADING.findall("\n".join(sections))
    if not headings or headings[0] != version:
        found = headings[0] if headings else "none"
        issues.append(f"Latest released changelog heading must be {version}; found {found}.")
    if headings.count(version) > 1:
        issues.append(f"CHANGELOG.md contains duplicate headings for {version}.")
    return version, issues

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="Project directory")
    parser.add_argument("--version", help="Compare against a planned tag, e.g. v1.2.3")
    parser.add_argument("--test-dir", type=Path, help="Explicitly run the trusted project's unittest suite")
    args = parser.parse_args(argv)
    root = args.root.resolve()
    version, issues = inspect(root, args.version)
    if issues:
        for issue in issues:
            print(f"FAIL: {issue}", file=sys.stderr)
        return 1
    if args.test_dir is not None:
        folder = (root / args.test_dir).resolve()
        if not folder.is_relative_to(root) or not folder.is_dir() or not any(folder.rglob("test*.py")):
            print("FAIL: test-dir must be inside the project and contain test*.py.", file=sys.stderr)
            return 1
        # Bytecode writes off. Use one fixed command and no shell or project-provided command string.
        result = subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", str(folder)], cwd=root)
        if result.returncode:
            print("FAIL: unittest failed.", file=sys.stderr)
            return 1
    print(f"PASS: {version}: project version and latest release heading agree"
          + ("; unittest passed." if args.test_dir is not None else "."))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
