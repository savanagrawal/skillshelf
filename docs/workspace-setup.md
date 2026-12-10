# Setting up your workspace

Where skills live depends on how your work is laid out. There are two common shapes.

## One repo, direct use

You have a single project and want these skills available while you work on it. Install
them into the project, or into your user-level skills directory if you want them
everywhere.

```sh
python3 scripts/install.py --agent claude --profile lean --scope project --target /path/to/your-project
python3 scripts/install.py --agent claude --profile lean --scope user
```

- `--scope project` installs into the project's own agent directory (for Claude Code,
  `<project>/.claude/skills/`). The skills travel with that repo for anyone who clones it.
- `--scope user` installs into your home directory (for Claude Code, `~/.claude/skills/`),
  so every project sees them.

Pick project scope when the skills are part of how that repo is worked on. Pick user scope
when they are your personal toolkit across everything.

## Many repos, one hub

You work across several repos and want one place that holds the skills and config, reaching
into the others. This is the "hub" shape.

- Keep one home repo (a clone of this one, or your fork) as the hub.
- Point your agent at the sibling repos from the hub. For Claude Code, that is
  `additionalDirectories` in the hub's `.claude/settings.json`:

  ```json
  {
    "permissions": {
      "additionalDirectories": [
        "/home/you/work/service-a",
        "/home/you/work/service-b",
        "/home/you/work/shared-lib"
      ]
    }
  }
  ```

- Install the skills once, at user scope or into the hub, and they apply as you move
  between the sibling repos.

A hub earns its place when the same skills and conventions span several repos, when you
want one place to update them, and when tasks cross repo boundaries. The cost is that a
sub-repo's own instructions should still win inside it: if a repo has its own `CLAUDE.md`
or `AGENTS.md`, follow that over the hub's while working there.

## Where each agent looks for skills

| Agent | User scope | Project scope |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/` | `<project>/.claude/skills/` |
| Codex | `~/.agents/skills/` (linked) | per Codex config |

`install.py` writes to these for you. By default it links rather than copies, so a skill
follows this checkout and an update here reaches every install at once. Pass `--copy` for a
standalone install that does not depend on this clone staying in place.
