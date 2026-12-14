# skillshelf

A portable pack of agent skills you can install into Claude Code, Codex, and other
skill-aware agents from one source. Every skill is either original here or a pinned,
properly-licensed copy of an upstream skill, with its provenance recorded.

This is a private repo: a personal (or small-team) pack you install into your own agents.
The licensing and provenance discipline is kept anyway, so the repo can be opened up later
without untangling anything.

A skill is a folder with a `SKILL.md` (a short description of what it does and when to
use it) plus any helper files. A skill-aware agent reads the description and decides on
its own when a skill is worth using, so you get the behaviour without having to remember
to ask for it.

## Why this exists

Good skills are scattered across many repos, each with its own layout, and most agents
expect skills installed into their own directory in their own way. This repo keeps one
clean copy of each skill, records where it came from and under what licence, and installs
the same set into whichever agent you use.

## Install

One command for a first-time setup: it detects the agents you have, installs the `lean`
profile at user scope, and adds the per-reply skills line to `CLAUDE.md`.

```sh
python3 scripts/install.py --setup            # add --dry-run to preview, --no-reply-rule to skip the CLAUDE.md edit
python3 scripts/install.py --setup --remove   # undo it
```

Install is collision-safe: a skill of the same name you already have is kept, not
overwritten, and only the skills you are missing are added. Pass `--force` to replace your
own with this pack's version.

For more control, install a chosen profile into a chosen agent:

```sh
python3 scripts/install.py --agent claude --profile lean
python3 scripts/install.py --agent codex  --profile lean
```

`--agent` picks the target (`claude`, `codex`, or `all`). `--profile` picks a named set
(see `manifests/profiles.json`): `lean`, `frontend`, `dotnet`, `research`, `security`,
`productivity`, or `all`. Install links the selected skills into the agent's skills
directory and writes any per-agent adapter. `--scope user` (the default) installs into your
home directory so every repo gets the skills with nothing added to any project; `--scope
project --target <path>` installs into one repo's `.claude/skills`. Add `--copy` for
standalone copies instead of links, and `--dry-run` to preview.

See and undo what you installed:

```sh
python3 scripts/install.py --agent claude --list              # what is installed, links vs copies
python3 scripts/install.py --agent claude --profile lean --remove   # remove that set
```

`--remove` deletes the links it made; a real folder of the same name (a copy, or a skill you
wrote) is left alone unless you add `--force`.

Add `--reply-rule` to also manage a one-line rule in `CLAUDE.md` that asks the agent to name
the skills it used at the top of every reply (handy since a single-skill task does not
trigger the router). On install it adds a marked block; on `--remove` it strips just that
block, leaving your own content alone:

```sh
python3 scripts/install.py --agent claude --profile all --reply-rule          # user ~/.claude/CLAUDE.md
python3 scripts/install.py --agent claude --profile all --remove --reply-rule # strip it again
```

## The catalog

The shipped skills and where each comes from are in `manifests/skills.json`, and every
upstream licence is listed in `THIRD_PARTY.md`. The README catalog table is generated
from the manifest; run `python3 scripts/skills.py list` to print it.

## Using several skills at once

Plain description-matching picks one skill well, but a request that needs a plan, then
code, then a review needs several. The `skill-router` skill handles that: it decomposes the
request, picks one skill per job from the manifest's routing fields, and orders them before
work starts. `python3 scripts/skills.py route` prints the routing table it reads.
See `docs/routing.md`.

## Three things you can do

- **Create your own skill.** `python3 scripts/new-skill.py my-skill` scaffolds a skill
  from `templates/skill-template/`. See `docs/authoring.md` for how to write a
  description that actually triggers.
- **Import a skill from GitHub into your copy.** `python3 scripts/skills.py add
  <repo> <path> --ref <commit> --licence <spdx>` copies it in, keeps its LICENSE, and
  records its provenance for you.
- **Keep it shareable.** If you ever open this repo up, `CONTRIBUTING.md` has the rules a
  skill must meet to ship (generic, redistributable licence, self-contained). Following them
  now means nothing has to be reworked later.

Extending this pack for your own work is the main use: project-specific skills (anything
tied to one company's repos, tools or domain) go in a private branch or your own copy, kept
out of anything you might publish.

## Keeping copies current

Copies are pinned to a commit, not auto-updated, so a redistributed skill can't change
its licence or behaviour behind your back. To see what has moved upstream and to adopt
an update deliberately:

```sh
python3 scripts/skills.py check-updates     # read-only, reports pins that are behind
python3 scripts/skills.py update <skill>    # fetch, diff, re-check licence, re-pin
python3 scripts/skills.py validate          # files match their recorded hashes
```

## Setting up your own workspace

Whether you have one repo or many, `docs/workspace-setup.md` shows where skills go and
when a shared "hub" repo beats installing per project.

## Licence

This repo's own content is MIT (see `LICENSE`). Each bundled third-party skill keeps its
upstream licence in its folder and is attributed in `THIRD_PARTY.md`.
