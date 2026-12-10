# Writing a skill

A skill is a folder with a `SKILL.md` and any helper files. Scaffold one with:

```sh
python3 scripts/new-skill.py my-skill
```

Then fill it in. The guidance below is what separates a skill an agent actually reaches for
from one it ignores.

## The description is the trigger

An agent sees every skill's name and description all the time, but the body only once it
decides to use the skill. So the description does all the work of getting the skill picked.
Write it to say what the skill does and, just as important, when to use it.

Agents tend to under-reach for skills, so lean slightly pushy. Name the words and situations
a user would actually say.

- Weak: "Formats data into charts."
- Better: "Turn tabular data into a chart. Use whenever the user wants to plot, graph or
  visualise numbers, compare categories, or show a trend over time, even if they do not say
  the word 'chart'."

Also say when not to use it. Near-misses are where a skill mis-fires, so a line like "not
for editing an existing spreadsheet's formulas" saves a wrong trigger.

## Keep the body short, push depth down

An agent loads the whole body when the skill triggers, so keep `SKILL.md` tight, roughly
under 500 lines. When a skill covers several cases, put each in a reference file and have
`SKILL.md` point to the right one:

```
my-skill/
  SKILL.md            # the workflow, and which reference to read when
  references/
    aws.md
    gcp.md
  scripts/
    build.py          # deterministic work the agent runs instead of re-deriving
```

The agent reads only the reference it needs. If you notice every run writing the same little
helper, write it once in `scripts/` and tell the skill to call it.

## Explain why, not just what

Models follow reasoning better than rules. A line that explains why a step matters carries
further than an all-caps MUST. If you find yourself writing NEVER and ALWAYS everywhere,
that is a sign to reframe and explain instead.

## Frontmatter

```yaml
---
name: my-skill
description: One or two sentences. What it does, and when to use it (and when not).
---
```

Keep `name` lowercase-with-hyphens and matching the folder. Everything about when to use the
skill goes in `description`, not buried in the body.

## Testing it

If the skill has a checkable output (a file transform, an extraction, a fixed workflow), it
is worth a couple of test prompts: real phrasings a user would type, run with and without the
skill, and compare. Anthropic's `skill-creator` skill runs this loop for you if you have it.
For subjective skills (writing style, design taste), human judgement on a few examples beats
forcing assertions.
