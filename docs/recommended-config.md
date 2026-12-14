# Recommended config (optional)

Nothing here is installed for you. These are starting points you copy if you want them. The
installer only ever manages the one marked reply-rule block (see `docs/routing.md`); settings and
`CLAUDE.md` stay yours to edit, because getting permissions or instructions wrong is a decision to
make on purpose, not a convenience to automate.

## CLAUDE.md snippet

`templates/claude-snippet.md` holds a few lines worth adding to a project's `CLAUDE.md` or
`AGENTS.md`: the per-reply skills line, a pointer to the router, and the model-routing convention.
Paste the bits you want.

`install.py --reply-rule` installs just the first line, the skills-naming rule, as a marked,
reversible block. The rest you add by hand, because it is advice, not something to toggle on and off.

## Fewer permission prompts

`templates/settings.example.json` is a small allowlist for the pack's read-only commands (validate,
list, lint, check-updates, `route`, the tests, and read-only git), so you stop being asked to approve
them. Merge the entries into:

- `.claude/settings.json` in a repo, to share with the team, or
- `~/.claude/settings.json` for yourself across every repo, or
- `settings.local.json` if you want them local and uncommitted.

It deliberately leaves out `install.py` and `route --write`, because those write: they install
skills, edit `CLAUDE.md`, or regenerate the routing table. Allowlisting a command means it runs
without asking, so only genuinely read-only commands belong there. If you want to widen it, add
commands yourself, knowing that is exactly the decision the allowlist is making.
