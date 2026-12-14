# Contributing

This is a private repo, so most of the time it is just you (or a teammate) adding to it.
The rules below matter most if you ever make it public, so they are written for that day.
There are three different things you might be doing.

## Which of these are you doing?

1. **Adding a skill for one project.** Keep it in a private branch or your own copy.
   Project-specific skills (anything tied to one company's repos, tools or domain) stay out
   of anything you might publish.
2. **Importing an existing GitHub skill.** Use the tooling, not copy-paste, so provenance is
   recorded:
   ```sh
   python3 scripts/skills.py add <owner/repo> <path/to/skill> --ref <commit> --licence <spdx>
   ```
   It copies the skill in, keeps its LICENSE, and writes a `manifests/skills.json` row.
3. **Adding a skill to the shared pack.** A commit (or a pull request, if others work here
   too). Read the rest of this file: it is the bar a skill must clear to belong in a pack you
   might open up.

## The publish rule

A skill is accepted here only if both are true:

- **It is generic.** It helps anyone doing a kind of work, not one organisation with its
  own internal systems. Rewrite out any private repo names, tools or domain terms, or keep
  the skill in your fork.
- **Its licence permits redistribution.** Original work you own, or a copy of an upstream
  skill under a licence that allows redistribution (MIT, Apache-2.0, BSD, and similar). A
  README that says "MIT" with no LICENSE file is a weak basis; prefer a real LICENSE file.

- **It is self-contained.** A skill ships as a working skill only if it runs from its own
  content plus commonly-available tooling, including scripts it bundles. If it is really a
  front-end to an external CLI, Docker image, cloud service, model or paid API that the user
  must install or pay for separately, it is a pointer to a tool, not a portable skill.

Skills with an unknown or non-redistributable licence, or that depend on external proprietary
tooling, are not published. They are listed as "install from upstream" pointers instead.

## Adding an original skill

1. `python3 scripts/new-skill.py my-skill` to scaffold it.
2. Write it. `docs/authoring.md` covers the one thing that matters most: the description
   is what makes an agent reach for the skill, so say plainly when to use it and when not.
3. Declare its routing in its `manifests/skills.json` entry so the router can place it:
   `phase` (understand, plan, produce or review), `intent` (a short job slug; reuse an
   existing one if the skill competes for that job), `overlay` (true only if it modifies
   how another skill produces, like `ponytail`), `when_not` (one line), and `conflicts_with`
   (skills that do the same job). `conflicts_with` must be symmetric: if you add B to A, add
   A to B. See `docs/routing.md`.
4. Run `python3 scripts/skills.py route --write` to refresh the router's bundled
   `routing-table.md` from your new fields. A test fails if it is left stale.
5. Add it to a profile in `manifests/profiles.json` if it fits one.
6. `python3 scripts/skills.py validate` and the tests must pass.

## Adding a copy of an upstream skill

Use `scripts/skills.py add` (above). It records the upstream, commit, licence and file
hashes. Then confirm the skill's own `LICENSE` is in its folder and that `THIRD_PARTY.md`
lists it. Do not hand-edit copied skill content beyond what is needed to make it generic;
record any change in the manifest's `notes`.

## Before you commit (or open a PR)

- `python3 scripts/skills.py validate` passes.
- `python3 tests/test_manifest.py` passes (needs no pytest; `python3 -m pytest -q` also
  works where pytest is installed, which is what CI runs). Note that `unittest discover`
  finds nothing here, since the checks are plain functions, not `TestCase` methods.
- Third-party skills keep their LICENSE and appear in `THIRD_PARTY.md`.
- If you plan to open the repo up, sign off commits (`git commit -s`) so provenance is
  traceable (DCO). Optional while it is private and just you.
