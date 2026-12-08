#!/usr/bin/env python3
"""Create missing labels from labels.json and update color/description of existing ones.

Dry run by default; pass --apply to write. Never deletes or renames a label.
Uses the gh CLI (REST only).

    python3 scripts/sync-labels.py --repo blackpenguin-labs/Iceshelf-Capture
    python3 scripts/sync-labels.py --repo blackpenguin-labs/Iceshelf-Capture --apply
"""

import argparse
import json
import pathlib
import subprocess
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent


def gh(*args: str) -> str:
    result = subprocess.run(["gh", "api", *args], capture_output=True, text=True, check=False)
    if result.returncode != 0:
        sys.exit(f"gh api {' '.join(args)} failed: {result.stderr.strip()}")
    return result.stdout


def existing(repo: str) -> dict[str, dict]:
    labels: dict[str, dict] = {}
    page = 1
    while True:
        batch = json.loads(gh(f"repos/{repo}/labels?per_page=100&page={page}"))
        for label in batch:
            labels[label["name"].lower()] = label
        if len(batch) < 100:
            return labels
        page += 1


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True, help="owner/name")
    parser.add_argument("--apply", action="store_true", help="write changes")
    args = parser.parse_args()

    wanted = json.loads((ROOT / "labels.json").read_text())["labels"]
    have = existing(args.repo)
    changes = 0
    for label in wanted:
        current = have.get(label["name"].lower())
        if current is None:
            action = ["-X", "POST", f"repos/{args.repo}/labels", "-f", f"name={label['name']}"]
            verb = "create"
        elif (current["color"].lower(), current.get("description") or "") != (
            label["color"].lower(),
            label["description"],
        ):
            name = urllib.parse.quote(current["name"], safe="")
            action = ["-X", "PATCH", f"repos/{args.repo}/labels/{name}"]
            verb = "update"
        else:
            continue
        action += ["-f", f"color={label['color']}", "-f", f"description={label['description']}"]
        changes += 1
        print(f"{verb:7} {label['name']}")
        if args.apply:
            gh(*action)
    mode = "applied" if args.apply else "dry run, nothing written"
    print(f"{changes} change(s), {mode}.")


if __name__ == "__main__":
    main()
