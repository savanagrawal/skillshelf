# skillshelf

A portable pack of agent skills for Claude Code, Codex and other skill-aware agents. This
file is guidance for an agent working on this repo itself.

## What this repo is

One clean copy of each skill, with its provenance and licence recorded in
`manifests/skills.json` and `THIRD_PARTY.md`. Skills live in `skills/<name>/` as a
`SKILL.md` plus helper files. Per-agent glue lives in each skill's `adapters/`.

## Rules that matter here

- A skill ships only if it is generic and its licence permits redistribution. See
  `CONTRIBUTING.md`. Never vendor a skill whose licence you have not confirmed.
- Read every file of a skill before adding or updating it.
- Copies are pinned to a commit. Do not bump a pin without running `update`, reading the
  diff and re-checking the licence.
- Run `python3 scripts/skills.py validate` and the tests before proposing a change.
- Do not commit or push unless asked.

## Writing style

Write plainly. A hyphen or full stop in place of a dash, straight quotes, three dots not an
ellipsis character, no emoji. Say the useful thing and stop. In code, a comment says why,
not what.

## Layout

- `skills/` the skills, one folder each.
- `manifests/skills.json` provenance, licence, pins, file hashes. `profiles.json` the
  named install sets.
- `scripts/` `skills.py` (validate, list, check-updates, add, update), `install.py`,
  `new-skill.py`.
- `docs/` workspace setup, model routing, authoring.
- `templates/skill-template/` the scaffold a new skill starts from.
