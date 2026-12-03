<div align="center">

<img src=".claude-plugin/icon.png" width="140" alt="better-oss logo">

<h1>better-oss</h1>

<h3>A Claude Code plugin for reliable open source contributions</h3>

<p>
Find, claim, plan and ship a pull request to someone else's repository,<br>
and hold every draft to a written rubric before it goes out.<br>
<b>It grades and drafts. You post every word yourself.</b>
</p>

<p>
<a href="https://github.com/mobeloper/better-oss/actions/workflows/ci.yml"><img src="https://github.com/mobeloper/better-oss/actions/workflows/ci.yml/badge.svg" alt="CI status"></a>
<img src="https://img.shields.io/badge/license-Apache--2.0-blue?style=flat-square" alt="License: Apache-2.0">
<img src="https://img.shields.io/badge/status-pre--1.0-orange?style=flat-square" alt="Status: pre-1.0">
<a href="https://github.com/mobeloper/better-oss/stargazers"><img src="https://img.shields.io/github/stars/mobeloper/better-oss?style=flat-square" alt="GitHub stars"></a>
<a href="https://github.com/mobeloper/better-oss/forks"><img src="https://img.shields.io/github/forks/mobeloper/better-oss?style=flat-square" alt="GitHub forks"></a>
<a href="https://github.com/mobeloper/better-oss/graphs/contributors"><img src="https://img.shields.io/github/contributors/mobeloper/better-oss?style=flat-square" alt="Contributors"></a>
<a href="https://github.com/mobeloper/better-oss/labels/good%20first%20issue"><img src="https://img.shields.io/github/issues/mobeloper/better-oss/good%20first%20issue?label=good%20first%20issues&color=7057ff&style=flat-square" alt="Good first issues"></a>
</p>

<p>
<a href="#install"><b>Install</b></a> &nbsp;·&nbsp;
<a href="#five-minute-start"><b>Quick start</b></a> &nbsp;·&nbsp;
<a href="examples/walkthrough.md"><b>Worked example</b></a> &nbsp;·&nbsp;
<a href="docs/ROADMAP.md"><b>Roadmap</b></a> &nbsp;·&nbsp;
<a href="#faq"><b>FAQ</b></a> &nbsp;·&nbsp;
<a href="#contributing"><b>Contribute</b></a>
</p>

</div>

<table align="center">
<tr>
<td align="center" width="33%"><h3>🔎 Find</h3>Pick an issue that is free, small and worth your time.</td>
<td align="center" width="33%"><h3>📝 Plan</h3>Check your repro and plan before you write code.</td>
<td align="center" width="33%"><h3>🚀 Ship</h3>Open a PR the maintainers will want to review.</td>
</tr>
</table>

> [!NOTE]
> better-oss is an independent open-source project. It is not affiliated with,
> endorsed by or sponsored by Anthropic. Claude and Claude Code are named only
> to describe the tool it plugs into.

## Why better-oss

Contributing to a stranger's repo goes wrong in predictable ways: an issue
someone already claimed, a "repro" nobody can rerun, a plan that wanders, a PR
that does more than it says, a comment that sounds like a bot. better-oss holds
each step to a written rubric before it goes out. It **grades and drafts; you
post every word yourself.**

<div align="center">

<table>
<tr>
<td align="center"><h2>24</h2><sub>pull requests merged</sub></td>
<td align="center"><h2>5</h2><sub>contributors</sub></td>
<td align="center"><h2>16</h2><sub>issues closed</sub></td>
<td align="center"><h2>v0.1.0</h2><sub>released</sub></td>
</tr>
</table>

<sub><b>Early, and moving.</b> The repository is under two weeks old; figures as of 3 December 2026. The badges above are live, and the roadmap is in the open.</sub>

</div>

**Who it is for.** Anyone sending a pull request to a project they do not
maintain: first-time contributors who want a checked path through the unwritten
rules, and experienced contributors who want the same checks to run every time.
It works with any language, because the grading is about the contribution
process, not the code.

```mermaid
flowchart LR
  S[issue-scout] --> L[issue-select] --> R[repro-check] --> P[plan-check] --> C[pr-precheck] --> PR((your PR))
  PR --> M[pr-monitor]
  VG[/voice-guard hook: every outgoing comment/] -.-> R
  VG -.-> P
  SG[/ship-gate hook: before gh pr create/] -.-> PR
```

## What is in it

| Piece | What it does |
|---|---|
| 🔎 `issue-scout` | Searches GitHub with your own queries, ranks results cheaply, grades the best few. |
| 🎯 `issue-select` | Grades one issue against a rubric: unclaimed? small? the maintainers alive? AI-friendly? |
| 🧪 `repro-check` | Grades your claim comment and repro report before you post them. |
| 📝 `plan-check` | Grades your plan and plan comment against the issue and your repro. |
| ✅ `pr-precheck` | Grades your PR title, description and diff against your plan and the repo's own rules. |
| 🗣️ **voice-guard** (hook) | Holds every outgoing `gh` comment and PR body against your voice guide. |
| 🚦 **ship-gate** (hook) | Before `gh pr create`: runs your repo's checks, then `pr-precheck`; blocks the PR if either fails. |
| 👀 **pr-monitor** | Reads your open PR (read-only) and drafts your next move: a review reply, a rebase plan, a nudge, or a wait note. |

## What better-oss will not do

| 🚫 It will not | Why you can trust that |
|---|---|
| **Post for you** | It grades and drafts. You post every comment and open every pull request yourself. |
| **Touch GitHub beyond reading** | The monitor's `gh` access is a read-only allowlist in code. |
| **Let a crash through** | The hooks fail closed: if one crashes, the command is blocked. |
| **Keep your files in the plugin** | Your voice guide and notes live in `~/.claude/better-oss/`, so updates never overwrite them. The code never edits your Claude `settings.json`. |
| **Replace your judgment** | The rubrics grade and cite evidence. A person decides what goes out. |

## Install

```sh
npx better-oss-cli init
```

That checks your prerequisites, installs the plugin, and copies the example
files you are meant to make your own into `~/.claude/better-oss/`. Without npm,
run this inside Claude Code, then `/better-oss:init`:

```text
/plugin install better-oss --marketplace mobeloper/better-oss
```

You need Claude Code, Python 3.9+, `git`, and `gh` (logged in). The installer
needs Node 18+. See [cli/README.md](cli/README.md) for its options.

**Environment notes.** Nothing needs a virtual environment: the Python code uses
only the standard library. `python3 core/init.py --check` (or `/better-oss:init
--check` in Claude Code) tells you whether `git`, `gh`, `claude` and your `gh`
login are all in place. The skills call the `claude` CLI, so it must be logged in
(or have an API key configured). Your own files live in `~/.claude/better-oss/`;
set `BETTER_OSS_HOME` to use a different folder.

## Five-minute start

1. **Make the voice guide yours.** Open `~/.claude/better-oss/voice-guide.md`
   and rewrite it. The hook enforces it, and until you do it enforces the
   shipped example.
2. **Say what you want.** Edit `fit-profile.md` (languages, repos, size of fix)
   and `search-strategy.md` (the `gh search issues` queries).
3. **Find an issue** in Claude Code (restart it first):

   ```text
   /better-oss:issue-scout
   /better-oss:issue-select https://github.com/OWNER/REPO/issues/123
   ```

4. **Draft, then grade, then post.** Start each draft from
   [`defaults/templates/`](defaults/templates/): `claim-comment.md` and
   `repro-report.md` for `repro-check`, `plan.md` and `plan-comment.md` for
   `plan-check`, `pr-draft.md` and `test-evidence.md` for `pr-precheck`.
5. **Ship.** In your clone, set up `ship-manifest.md` (the checks the project
   asks you to run); `/better-oss:init` prints the exact `cp` commands. Then open
   the PR through Claude Code and the gate runs first. After the PR is open,
   `/better-oss:monitor` drafts your next move.

For a whole run on a real issue, see the [worked example](examples/walkthrough.md).

## Design choices

- **A human posts; the tools grade.** Nothing here comments, claims, or opens a
  PR for you. The monitor's `gh` access is a read-only allowlist in code.
- **The rubrics are the judgment.** Each skill executes a table of checks you
  can read and change (`skills/*/rubric.md`), with evidence cited for every
  grade. The model follows the rubric; it does not improvise one.
- **Guardrails are hooks, so they always run.** Inside Claude Code the voice
  and ship checks fire on every command, not when you remember to ask. They
  fail closed: a crash blocks the command.
- **Your files are separate from the plugin.** Your voice guide, playbook and
  logs live in `~/.claude/better-oss/`, so plugin updates never overwrite them.
- **The model is pinned to Sonnet.** The rubrics were tuned and checked on it,
  so their pass bars only hold there.
- **The repo's rules outrank the tool's.** If a repo forbids AI attribution in PR
  text, `pr-precheck` accepts a description that quotes that rule instead of
  demanding a disclosure.

More in [docs/architecture.md](docs/architecture.md). For the trust boundaries
around the hooks and the ship manifest, see
[docs/threat-model.md](docs/threat-model.md). If something is not
working, see [docs/troubleshooting.md](docs/troubleshooting.md).

## Limits

- Pre-1.0 (`0.1.0`). The rubrics and files may change.
- Built and tested on macOS. The hooks call `python3`, so Windows is untested
  and probably needs work ([see the open issues](https://github.com/mobeloper/better-oss/issues)).
- The scripts, hooks, skills' structure and docs have automated tests, but the
  rubrics' *judgments* do not: a rubric change is judged on manual before/after
  runs.
- Grading calls the model. In the author's runs a candidate costs roughly
  $0.20, so a scan of five is about a dollar; your cost depends on your setup.
- A single maintainer, so replies are best effort.

## Roadmap

v0.1.0 is released. The path to v0.2.0 (enforcing the contribution rules and the
evals in CI, fully testing the hooks, a self-verifying release) and what comes
after it (Windows support, more examples, a standalone CLI) is in
[docs/ROADMAP.md](docs/ROADMAP.md); every item is a
[GitHub issue](https://github.com/mobeloper/better-oss/issues).

## FAQ

**What is better-oss?** A Claude Code plugin with five skills, two hooks and a
read-only monitor that help you contribute to other people's open source
repositories. See [What is in it](#what-is-in-it).

**Does it post to GitHub for me?** No. It grades and drafts. You post every
comment and open every pull request. The monitor's `gh` access is a read-only
allowlist in code.

**Which languages and repositories does it work with?** Any. The rubrics grade
the contribution process (is the issue free, does the PR match the plan), not
the code. Your own `fit-profile.md` says which languages and repositories you want.

**What does it cost?** The plugin is free and open source. Grading calls the
model, and in the author's runs a candidate costs roughly $0.20; your cost
depends on your setup.

**Does it work on Windows?** Untested, and probably needs work. It is the
biggest open limit ([#4](https://github.com/mobeloper/better-oss/issues/4)).

**Is it ready for production?** It is pre-1.0. The scripts, hooks and structure
are tested; the rubrics' judgments are checked by hand. See [Limits](#limits).

## Contributing

Issues, rubric tuning, examples and fixes are welcome. Pick the path that fits:

- **New to open source?** Start with the
  [`good first issue`](https://github.com/mobeloper/better-oss/labels/good%20first%20issue)
  items. Each says what to do and what "done" looks like, and
  [CONTRIBUTING.md](CONTRIBUTING.md) walks through the checks to run before a
  pull request. If you are unsure, ask in
  [Discussions](https://github.com/mobeloper/better-oss/discussions) first.
- **Experienced?** The
  [`help wanted`](https://github.com/mobeloper/better-oss/labels/help%20wanted)
  items cover Windows support for the hooks, the evals suite, and rubric
  changes. Rubric changes need a before and after verdict on a real case; see
  [Changing a rubric](CONTRIBUTING.md#changing-a-rubric).

### Contributors

Thank you to everyone who has shipped a change.

<a href="https://github.com/mobeloper/better-oss/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=mobeloper/better-oss" alt="Avatars of the people who have contributed to better-oss">
</a>

[AGENTS.md](AGENTS.md) is the short guide for coding agents. Please follow the
[Code of Conduct](CODE_OF_CONDUCT.md), and report security problems through
[SECURITY.md](SECURITY.md).

## Sponsors

better-oss is free, and the code stays open source under Apache-2.0. It has a
single maintainer, and grading calls a paid model, so the project has real
running costs. Sponsorship would go to three things: maintainer time, the model
credits that the evals suite needs to run in CI ([#16](https://github.com/mobeloper/better-oss/issues/16)),
and Windows support for the hooks ([#4](https://github.com/mobeloper/better-oss/issues/4)).

**What a sponsor gets.** A clearly labeled place in this section, with a logo and
a link, and a say in nothing else. **Sponsorship buys visibility, never
influence:** no amount of money changes the rubrics, the roadmap or any verdict,
and sponsors never appear inside the tools' output.

**Who it suits.** Companies and foundations that rely on open source
contributions flowing well (maintainers drowning in low-quality pull requests is
the problem this tool attacks), and teams that build on Claude Code.

There are no sponsors yet, so this spot is open. To start a conversation, open a
[discussion](https://github.com/mobeloper/better-oss/discussions/new?category=general).
The most useful non-financial help is a pull request, a well-written issue, or a
real case that a rubric graded wrongly.

## Star history

[![Star history chart for better-oss](https://api.star-history.com/svg?repos=mobeloper/better-oss&type=Date)](https://star-history.com/#mobeloper/better-oss&Date)

## License

The code is open source under [Apache-2.0](LICENSE).

The branding and artwork are not part of that license: the project name, the logo
and the plugin icon are Copyright © 2026 Eric Michel, all rights reserved. See
[BRANDING.md](BRANDING.md).

Original Author: Eric Michel.
