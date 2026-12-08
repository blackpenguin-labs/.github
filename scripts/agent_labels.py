#!/usr/bin/env python3
"""Derive harness:/effort:/host: labels from the agent assignment section of an issue body.

Reads the issue body from stdin and prints one JSON object:
{"add": [...], "remove_prefixes": ["harness:", "effort:", "host:"]}.
Standard library only, so it runs on any GitHub-hosted runner without setup.
"""

import json
import re
import sys

HARNESS = {
    "agy (antigravity, gemini)": "harness:agy",
    "codex": "harness:codex",
    "claude code": "harness:claude",
    "pi": "harness:pi",
    "mistral vibe": "harness:vibe",
}
EFFORT = {e: f"effort:{e}" for e in ("low", "medium", "high", "xhigh", "max")}
HOST = {h: f"host:{h}" for h in ("workstation", "server", "cloud")}
PREFIXES = ["harness:", "effort:", "host:"]


def section(body: str, heading: str) -> str | None:
    """Return the first non-empty line under '### <heading>' as GitHub renders issue forms."""
    match = re.search(
        rf"^###\s+{re.escape(heading)}\s*$\n+(.*?)(?=^###\s|\Z)", body, re.MULTILINE | re.DOTALL
    )
    if not match:
        return None
    for line in match.group(1).splitlines():
        if line.strip():
            return line.strip().lower()
    return None


def derive(body: str) -> dict:
    add = []
    for heading, table in (("Agent", HARNESS), ("Effort", EFFORT), ("Host", HOST)):
        value = section(body, heading)
        if value in table:
            add.append(table[value])
    return {"add": add, "remove_prefixes": PREFIXES}


if __name__ == "__main__":
    print(json.dumps(derive(sys.stdin.read())))
