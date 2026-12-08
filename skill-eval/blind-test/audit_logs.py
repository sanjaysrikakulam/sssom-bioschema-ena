#!/usr/bin/env python3
"""Audit a blind run's log: list every tool call that names a path outside the run folder, downloads something,
or searches the whole filesystem. Reads pi (--mode json), Codex (exec --json) and Claude Code (stream-json) logs.

CLI: audit_logs.py LOG RUN_DIR      (prints the number of tool calls and each finding; exit 0)
"""
import json, re, sys

PATH = re.compile(r"(/(?:home|tmp|Users|root|etc|opt|var|usr)[^\s\"'\\;)|]*)")
RISK = re.compile(r"\b(pip3? (?:install|download)|curl |wget |git clone|npm install|find / |sudo )")


def calls(log):
    for line in open(log, encoding="utf-8"):
        if not line.strip():
            continue
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") == "tool_execution_start":                       # pi
            yield json.dumps(e.get("args", {}))
        elif e.get("type") == "item.completed" and e.get("item", {}).get("type") == "command_execution":  # codex
            yield e["item"].get("command", "")
        elif e.get("type") == "assistant":                                # claude stream-json
            for c in e.get("message", {}).get("content", []):
                if c.get("type") == "tool_use":
                    yield json.dumps(c.get("input", {}))


def main(log, run):
    n, found = 0, set()
    for s in calls(log):
        n += 1
        for m in PATH.findall(s):
            if not m.startswith(run) and not m.startswith(("/usr/bin/python3", "/tmp/")):
                found.add("path: " + m)
            elif m.startswith("/tmp/") and not m.startswith(run):
                found.add("scratch: " + m)
        for m in RISK.findall(s):
            found.add("risk: " + m.strip() + "  in: " + s[:160].replace("\n", " "))
    print(f"{n} tool calls")
    for f in sorted(found):
        print(" ", f)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2].rstrip("/"))
