# Agent assignment contract

Applies to every repository in blackpenguin-labs. A repository's own `AGENTS.md` may narrow it,
never widen it.

## Harnesses

| Harness | Label | Reads |
| --- | --- | --- |
| agy (Antigravity, Gemini) | `harness:agy` | `GEMINI.md`, which imports `AGENTS.md` (verify per release) |
| Codex | `harness:codex` | `AGENTS.md` |
| Claude Code | `harness:claude` | `CLAUDE.md`, which imports `AGENTS.md` |
| Pi | `harness:pi` | `AGENTS.md` |
| Mistral Vibe | `harness:vibe` | `AGENTS.md` (verify per release) |

`AGENTS.md` is the single rule source. `CLAUDE.md` and `GEMINI.md` only point to it.

## Assigning work

Every issue form ends with an **Agent assignment** section with four fields:

| Field | Values | Label set by `agent-labels` |
| --- | --- | --- |
| Agent | unassigned, one of the five harnesses, human | `harness:*` |
| Model | exact model ID, or `harness default` | none (models change too often for labels) |
| Effort | harness default, low, medium, high, xhigh, max | `effort:*` |
| Host | any, workstation, server, cloud | `host:*` |

Changing the form fields later (editing the issue) moves the labels with it. Setting a label by
hand works too; the next edit of the issue resets the managed labels to the form.

The same four fields exist in the planning tool ("it's a Plan") as issue fields, so an assignment
there and on GitHub reads the same. Where the two disagree, the newer entry wins and the agent
notes the difference in its status comment.

### Effort scale

The scale is neutral; each harness maps it to its own setting when it starts the run.

| Effort | Use for |
| --- | --- |
| low | Mechanical, fully specified changes (renames, version bumps, copy fixes) |
| medium | Normal task with clear acceptance criteria |
| high | Several modules, unclear cause, or a migration |
| xhigh | Architecture, security, hard debugging, final reviews |
| max | Only on explicit owner request |

How each harness takes the value (flag, config key or session command) must be checked against
the harness's current documentation before a runner relies on it. A harness that has no matching
level uses the next lower one and says so in its status comment.

### Model

Write the exact model ID the harness accepts. `harness default` leaves the choice to the runner's
configuration. A model name grants no permission and does not change the rules below.

### Host

`workstation` and `server` are the owner's self-hosted agent runners, `cloud` is a cloud session.
`any` lets the first free runner take it. Self-hosted runners never run work from forks.

## What an agent may do on its own

- `cloud-ok` (set by the owner only) marks an issue ready for an unattended agent. The agent sets
  `cloud-wip` when it takes it and opens its pull request with `agent-pr`.
- `cloud-no` keeps unattended agents away; only the owner removes it.
- `approval:open`: plan and comment, do not implement. `approval:granted`: implement within scope.
- `owner-action`: something only the owner can do; the agent does not work around it.
- Merging, releases, deployments, repository settings, secrets and destructive operations always
  need the owner's explicit approval for that target.

## Reviews

A final review comes from a different harness or model family than the author, is read-only, and
names harness, model, effort and the reviewed commit in the pull request.

## Pull requests

The pull request names harness, model, effort and host of the author. One task, one branch, one
pull request. Public repositories: no credentials, private names, addresses, hostnames, IPs or
local paths in code, commits, issues or pull requests.
