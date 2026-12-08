# blackpenguin-labs/.github

Shared defaults for every repository in the blackpenguin-labs organization: issue forms, the pull
request template, the label set, the agent assignment contract and an `AGENTS.md` template.

**This repository is public** (GitHub requires that for default community health files). Nothing
in it may name private hosts, paths, people, addresses or tenant IDs.

## What GitHub applies automatically, and what it does not

| Part | How it reaches a repository |
| --- | --- |
| `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md` | Used by GitHub **only for repositories without their own** issue templates or PR template. A repository's own folder replaces the default entirely; nothing is merged. |
| `labels.json` | Not a GitHub default file. `scripts/sync-labels.py` creates and updates the labels per repository (dry run by default). |
| `.github/workflows/agent-labels.yml` | Reusable workflow. A repository calls it with the six-line caller in `templates/repo/.github/workflows/agent-labels.yml`. |
| `templates/AGENTS.md`, `templates/CLAUDE.md`, `templates/GEMINI.md` | Copied once into a repository and then maintained there. |
| `profile/README.md` | Shown on the organization's public profile page. |

Existing repositories keep their own issue forms. They adopt the shared **agent assignment
section** (see [docs/agent-assignment.md](docs/agent-assignment.md)) in their own forms, so the
labels and the workflow work the same everywhere.

## Agents

The supported harnesses are **agy** (Antigravity, Gemini), **Codex**, **Claude Code**, **Pi** and
**Mistral Vibe**. Every issue can name the harness, the model, the reasoning effort and the host
that should take it. The contract is in [docs/agent-assignment.md](docs/agent-assignment.md).

## Maintenance

- Change a label: edit `labels.json`, run `python3 scripts/sync-labels.py --repo <owner>/<name>`
  (dry run), then again with `--apply`.
- Change a form: change it here and in every repository that carries its own copy of the agent
  assignment section.
- Check before a push: `python3 scripts/check.py` (needs PyYAML) and
  `ruff check --line-length 100 scripts/`.
- Repositories that pin every action to a commit SHA (liam-e) call the reusable workflow with
  `@<sha>` instead of `@main`.
- smartpaper-ng keeps its German approval labels (`freigabe:*`) and `harness:grok`; run the label
  sync there only after deciding how the two sets map.
