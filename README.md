# skillshelf

**A curated shelf of agent skills: mostly pinned, fully attributed copies of excellent open-source skills, plus a router that picks and sequences them for you and a couple of originals.** Install it into Claude Code, Codex and other skill-aware agents from one source.

[![CI](https://github.com/savanagrawal/skillshelf/actions/workflows/ci.yml/badge.svg)](https://github.com/savanagrawal/skillshelf/actions/workflows/ci.yml)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Skills](https://img.shields.io/badge/skills-26-8A2BE2)
![Agents](https://img.shields.io/badge/agents-Claude%20Code%20%7C%20Codex-informational)

```sh
python3 scripts/install.py --setup      # detect your agents, install a lean set, done
```

---

## What it is

A skill is a folder with a `SKILL.md` (a short description of what it does and when to use it) plus any helper files. A skill-aware agent reads the description and decides on its own when the skill is worth using, so you get the behaviour without having to remember to ask for it.

skillshelf is a small, hand-picked set of those skills. **Most are pinned, properly-licensed copies of excellent upstream skills**, each freshly fetched from its source repo and credited in [`THIRD_PARTY.md`](THIRD_PARTY.md); a couple are original here. What ties them together is one skill the big packs don't have: a **router** that reads a request, works out which skills apply, resolves overlaps, and names them before any work starts.

## The problem it solves

The open skill ecosystem optimises for count. Packs ship hundreds of skills, and an agent watching hundreds of them picks worse, not better: selection is description-matching, and at that scale the descriptions blur. There is no layer that decides *which skills to combine* for a task that needs several.

skillshelf takes the opposite bet:

- **Curated, not maximal.** A sharp, deduplicated set beats a big one an agent can't choose from.
- **Routed.** A request that needs a plan, then code, then a review gets all three skills, in order, chosen on purpose.
- **Provenance-clean.** Every third-party skill is pinned to a commit with per-file hashes and its licence recorded, so a redistributed skill can't change under you.

## How the router works

For a task with more than one step, or where more than one skill could apply, the `skill-router` skill decomposes the request into phases, picks one skill per job, and states them first.

```mermaid
flowchart LR
    Q["your request<br/>(multi-step or multi-skill)"] --> R[["skill-router"]]
    R --> PL["plan"]
    R --> PR["produce"]
    R --> RV["review"]
    PL --> s1["codebase-design<br/>experiment-ledger"]
    PR --> s2["dotnet-webapi + tdd<br/>· ponytail overlay"]
    RV --> s3["optimizing-ef-core-queries<br/>web-security-review"]
    s1 --> OUT["names the skills it used,<br/>then does the work"]
    s2 --> OUT
    s3 --> OUT
```

### See it work

Ask an agent with skillshelf installed: *"build a fast endpoint to list orders from the DB, with tests, then check it for security."* The router opens with:

```
Skills: dotnet-webapi, tdd, optimizing-ef-core-queries, ponytail, web-security-review
Skill plan for: a tested, fast DB-backed endpoint, then a security check
- produce: dotnet-webapi + tdd, ponytail overlay - endpoint, test-first, minimal diff
- review:  optimizing-ef-core-queries, then web-security-review - query cost, then exposure
Skipped: create-datadriven-aspnetcore - no data-bound UI in this request
```

Then it builds it, naming skills as it goes.

## Install

```sh
python3 scripts/install.py --setup            # detects your agents, installs the lean profile, adds the per-reply skills line
python3 scripts/install.py --setup --remove   # undo it
```

`--setup` is collision-safe: a skill of the same name you already have is kept, not overwritten, and only the skills you're missing are added. For more control:

```sh
python3 scripts/install.py --agent claude --profile dotnet   # a chosen set
python3 scripts/install.py --agent claude --skill ponytail   # a single skill
python3 scripts/install.py --agent claude --list             # what's installed
```

Scope matters: `--scope user` (default) installs into your home directory so every repo gets the skills with **nothing added to any project repo**; `--scope project --target <path>` installs into one repo's `.claude/skills` to share with a team.

## How it compares

| | Large "awesome" packs | skillshelf |
| --- | --- | --- |
| Catalogue | hundreds of skills | ~26 distinct, sharp and deduplicated |
| Selection at scale | description-matching only | router + profiles + overlap lint |
| Combining skills | none | `skill-router` plans multi-skill tasks |
| Provenance | often copy-paste | pinned commits, per-file hashes, licences |
| Context cost | a large always-on set | a small active set, chosen by profile |

## Features

- **26 curated skills** across engineering, .NET, design, design systems, research, security, SEO, productivity and animation (the manifest lists 27 entries: one is a `grill-me` alias that routes to `grilling`).
- **A router** that plans and names the skills for any multi-step request, portable to wherever it's installed.
- **Profiles** (`lean`, `frontend`, `dotnet`, `research`, `security`, `productivity`, `design-system`, `seo`, `all`) so an agent sees a handful, not hundreds.
- **Provenance tooling**: `validate` checks every file against its recorded hash; `check-updates` reports upstream drift without changing anything; `add`/`update` re-pin deliberately.
- **Collision-safe install** that never overwrites your own skills, with `list`, `remove`, and an optional managed `CLAUDE.md` reply-rule.
- **Cross-agent**: Claude Code and Codex today, by the portable `SKILL.md` core plus thin per-agent adapters.

## Make your own, or bring more in

```sh
python3 scripts/new-skill.py my-skill                               # scaffold an original skill
python3 scripts/skills.py add <owner/repo> <path> --ref <c> --licence MIT   # import one from GitHub, provenance recorded
```

Both print the one-liner to link the new skill into your agent. See [`docs/authoring.md`](docs/authoring.md) for writing a description that actually triggers, and [`CONTRIBUTING.md`](CONTRIBUTING.md) for the bar a skill must clear to ship.

## Keeping copies current

Copies are pinned to a commit, not auto-updated, so a redistributed skill can't change its licence or behaviour behind your back.

```sh
python3 scripts/skills.py check-updates   # read-only: what has moved upstream
python3 scripts/skills.py update <skill>  # fetch, diff, re-check licence, re-pin
python3 scripts/skills.py validate        # every file matches its recorded hash
```

## Docs

- [`docs/routing.md`](docs/routing.md) - the router: phases, lenses, and the routing fields.
- [`docs/choosing-skills.md`](docs/choosing-skills.md) - how an agent selects, and how that scales.
- [`docs/model-routing.md`](docs/model-routing.md) - cheap work on a cheap model.
- [`docs/recommended-config.md`](docs/recommended-config.md) - optional `CLAUDE.md` and settings snippets to copy.
- [`docs/workspace-setup.md`](docs/workspace-setup.md) - one repo or many, where skills go.
- [`THIRD_PARTY.md`](THIRD_PARTY.md) - every upstream and its licence.

## Credits

skillshelf stands on skills from [Emil Kowalski](https://github.com/emilkowalski/skills), [Matt Pocock](https://github.com/mattpocock/skills), the [.NET team](https://github.com/dotnet/skills), [Murphy Trueman](https://github.com/murphytrueman/design-system-ops), [Dietrich Gebert](https://github.com/DietrichGebert/ponytail) and [others](THIRD_PARTY.md). Each keeps its upstream licence; full attribution in [`THIRD_PARTY.md`](THIRD_PARTY.md).

## Licence

This repo's own content is MIT (see [`LICENSE`](LICENSE)). Each bundled third-party skill keeps its upstream licence in its folder and is attributed in [`THIRD_PARTY.md`](THIRD_PARTY.md).
