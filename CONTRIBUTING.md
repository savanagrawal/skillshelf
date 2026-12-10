# Contributing

Thanks for wanting to add to this. There are three different things you might be doing,
and only one of them is a pull request here.

## Which of these are you doing?

1. **Adding a skill for your own project.** Do this in your own fork or clone. Project-
   specific skills (anything tied to one company's repos, tools or domain) belong there,
   not in a pull request to this repo.
2. **Importing an existing GitHub skill into your copy.** Use the tooling, not copy-paste,
   so provenance is recorded:
   ```sh
   python3 scripts/skills.py add <owner/repo> <path/to/skill> --ref <commit> --licence <spdx>
   ```
   It copies the skill in, keeps its LICENSE, and writes a `manifests/skills.json` row.
3. **Contributing a skill back to this repo.** A pull request. Read the rest of this file.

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
3. Add it to a profile in `manifests/profiles.json` if it fits one.
4. `python3 scripts/skills.py validate` and the tests must pass.

## Adding a copy of an upstream skill

Use `scripts/skills.py add` (above). It records the upstream, commit, licence and file
hashes. Then confirm the skill's own `LICENSE` is in its folder and that `THIRD_PARTY.md`
lists it. Do not hand-edit copied skill content beyond what is needed to make it generic;
record any change in the manifest's `notes`.

## Pull request checklist

- `python3 scripts/skills.py validate` passes.
- `python3 -m pytest` (or `python3 -m unittest discover -s tests`) passes.
- Third-party skills keep their LICENSE and appear in `THIRD_PARTY.md`.
- Commits are signed off (`git commit -s`) so the skill's provenance is traceable (DCO).
