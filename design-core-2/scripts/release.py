#!/usr/bin/env python3
"""Calculate sketch versions and check the recorded approval gate (stdlib only)."""
import argparse
from pathlib import Path
import re
import sys

VERSION = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
COMMIT = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})")
FIELDS = ("phase", "sketch-version", "sketch-commit", "approved-version",
          "approved-commit", "approval-evidence")


def next_version(current, level):
    if not VERSION.fullmatch(current):
        raise ValueError("Expected numeric major.minor.patch without leading zeroes")
    a, b, c = map(int, current.split("."))
    if level == "patch":
        c += 1
    elif level == "minor":
        b, c = b + 1, 0
    elif level == "major":
        a, b, c = a + 1, 0, 0
    else:
        raise ValueError("Unknown version increment")
    return f"{a}.{b}.{c}"


def gate(status, version, commit):
    if not VERSION.fullmatch(version) or not COMMIT.fullmatch(commit):
        raise ValueError("Supply a real numeric version and full Git commit hash")
    fields = {}
    for line in status.splitlines():
        k, sep, v = line.partition(":")
        if sep and k in FIELDS:
            if k in fields:
                raise ValueError(f"Duplicate status field: {k}")
            fields[k] = v.strip()
    if set(fields) != set(FIELDS):
        raise ValueError("Missing required status fields")
    if fields["phase"] not in ("approved", "production"):
        raise ValueError("Current phase is not approved or production")
    if fields["sketch-version"] != version or fields["approved-version"] != version:
        raise ValueError("Sketch and approval versions must match the tested version")
    if fields["sketch-commit"] != commit or fields["approved-commit"] != commit:
        raise ValueError("Sketch and approval commits must match the tested commit")
    if not fields["approval-evidence"] or fields["approval-evidence"] == "-":
        raise ValueError("Explicit user approval evidence is missing")
    return "Recorded approval matches; verify actual user approval and Git source."


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    n = sub.add_parser("next")
    n.add_argument("current")
    n.add_argument("level", choices=("patch", "minor", "major"))
    g = sub.add_parser("gate")
    g.add_argument("status", type=Path)
    g.add_argument("--version", required=True)
    g.add_argument("--commit", required=True)
    args = p.parse_args()
    try:
        if args.cmd == "next":
            print(next_version(args.current, args.level))
        else:
            print(gate(args.status.read_text(encoding="utf-8"), args.version, args.commit))
    except (ValueError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
