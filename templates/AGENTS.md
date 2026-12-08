# AGENTS.md

<!--
Template from blackpenguin-labs/.github (templates/AGENTS.md). Copy it, fill in every <...>,
delete sections that do not apply and these comments. Keep it short (well under 32 KiB, which is
what Codex reads by default); put domain detail in docs/agents/<area>.md and link it in the
change map. CLAUDE.md and GEMINI.md only import this file.
-->

Repository: <name>. <One or two sentences: what it is, main stack.>

This is the one rule source for every coding agent (agy, Codex, Claude Code, Pi, Mistral Vibe).
Assignment of harness, model, effort and host follows the organization contract:
https://github.com/blackpenguin-labs/.github/blob/main/docs/agent-assignment.md

## Hard rules

- Do not expose or commit secrets. A committed secret is burned: rotate first, then remove.
- Public repository: no real names, addresses, mail or calendar content, hostnames, IPs, local
  paths or tenant IDs in files, commits, issues or pull requests. Test data is synthetic
  (`example.org`, `*.test`).
- Do not revert changes you did not make unless asked.
- Merging, releases, deployments, repository settings and destructive operations need the owner's
  explicit approval for that target.
- Do not claim completion without running the validation below; report what was not run.

## Start of a task

1. `git status`, current branch, `git worktree list`; work on a feature branch.
2. Read the live issue with its acceptance criteria and its agent assignment (harness, model,
   effort, host). Check open pull requests that touch the same files.
3. Read the change map row for the area you change.

## Commands

```bash
<install>        # install dependencies
<lint>           # lint
<test>           # tests
<build>          # build (validation gate)
```

## Change map

| Change | Start here | Targeted test | Integration check |
| --- | --- | --- | --- |
| <area> | <paths, notes> | <test files> | <command> |

## Conventions

- <language, formatter, package manager>
- English for code, comments, docs, issues, pull requests and commits.

## Agents and roles

- One controller owns a task: clarifies it, delegates bounded work, integrates, runs final checks.
- A worker gets the issue text, acceptance criteria, change map row and allowed commands; nothing
  else is assumed to be visible to it.
- A reviewer is read-only, uses a different harness or model family, and names the reviewed commit.
- A worker's report is a claim; the controller checks the diff and runs the checks itself.

## Checks and completion

Run before every push:

```bash
<full validation>
```

Report PASS / FAIL / NOT_RUN per check with the commit it ran on.
