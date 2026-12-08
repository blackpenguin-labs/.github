#!/usr/bin/env python3
"""Offline checks for this repository: run before every push.

- issue forms parse, have unique field ids and labels, and every static label exists in labels.json
- every form carries the agent assignment section, and its options match agent_labels.py
- the workflow's inlined label script equals scripts/agent_labels.py
- agent_labels.py derives the expected labels from sample bodies
- labels.json: valid colors, descriptions within GitHub's 100-character limit, no duplicates
- no obvious private data (home paths, private IPs, non-example email addresses)
"""

import json
import pathlib
import re
import sys

import yaml  # PyYAML; the only non-stdlib dependency, used for local checks only

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import agent_labels  # noqa: E402

errors: list[str] = []
labels = json.loads((ROOT / "labels.json").read_text())["labels"]
names = [label["name"] for label in labels]
if len(names) != len({n.lower() for n in names}):
    errors.append("labels.json: duplicate names")
for label in labels:
    if not re.fullmatch(r"[0-9A-Fa-f]{6}", label["color"]):
        errors.append(f"labels.json: bad color for {label['name']}")
    if len(label["description"]) > 100:
        errors.append(f"labels.json: description too long for {label['name']}")

for form in sorted((ROOT / ".github/ISSUE_TEMPLATE").glob("0*.yml")):
    data = yaml.safe_load(form.read_text())
    body = data["body"]
    ids = [b["id"] for b in body if "id" in b]
    titles = [b["attributes"]["label"] for b in body if b["type"] != "markdown"]
    if len(ids) != len(set(ids)) or len(titles) != len(set(titles)):
        errors.append(f"{form.name}: duplicate id or label")
    for label in data.get("labels", []):
        if label not in names:
            errors.append(f"{form.name}: label {label} missing from labels.json")
    fields = {b["id"]: b for b in body if "id" in b}
    for field in ("agent_harness", "agent_model", "agent_effort", "agent_host"):
        if field not in fields:
            errors.append(f"{form.name}: agent assignment field {field} missing")
    if "agent_harness" in fields:
        opts = {o.lower() for o in fields["agent_harness"]["attributes"]["options"]}
        if not set(agent_labels.HARNESS) <= opts:
            errors.append(f"{form.name}: harness options do not match agent_labels.py")

script = (ROOT / "scripts/agent_labels.py").read_text()
workflow = yaml.safe_load((ROOT / ".github/workflows/agent-labels.yml").read_text())
step = workflow["jobs"]["sync"]["steps"][0]["run"]
inlined = step.split("<<'PYEOF'\n", 1)[1].rsplit("PYEOF", 1)[0]
if inlined != script:
    errors.append("agent-labels.yml: inlined script differs from scripts/agent_labels.py")

sample = (
    "### Agent\n\nClaude Code\n\n### Model\n\nharness default\n\n"
    "### Effort\n\nxhigh\n\n### Host\n\nserver\n"
)
if agent_labels.derive(sample)["add"] != ["harness:claude", "effort:xhigh", "host:server"]:
    errors.append("agent_labels.py: sample 1 failed")
sample2 = "### Agent\n\nunassigned\n\n### Effort\n\nharness default\n\n### Host\n\nany\n"
if agent_labels.derive(sample2)["add"] != []:
    errors.append("agent_labels.py: sample 2 failed")
for label in agent_labels.HARNESS.values():
    if label not in names:
        errors.append(f"agent_labels.py: {label} missing from labels.json")

private = re.compile(
    r"/home/[a-z]|/Users/[A-Za-z]|\b(10|192\.168|172\.(1[6-9]|2\d|3[01]))\.\d+\.\d+"
    r"|[\w.+-]+@(?!example\.(org|com|net)\b|noreply\.github\.com\b)[\w-]+\.[\w.]+"
)
SUFFIXES = {".md", ".yml", ".json", ".py"}
for path in ROOT.rglob("*"):
    if path.is_file() and ".git" not in path.parts and path.suffix in SUFFIXES:
        if path.name == "check.py":
            continue
        for number, line in enumerate(path.read_text().splitlines(), 1):
            if private.search(line):
                errors.append(f"{path.relative_to(ROOT)}:{number}: looks like private data")

if errors:
    print("\n".join(errors))
    sys.exit(1)
print("check.py: all checks passed")
