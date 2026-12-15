# Routing: using several skills together

`docs/choosing-skills.md` is about a human picking a profile to install. This doc is about
what the agent does at runtime, once a profile is installed, when a single request needs
more than one skill. That job belongs to the `skill-router` skill; this is the design
behind it.

## The problem it solves

Plain description-matching picks one skill well. It does three things badly:

- **Combination.** A request like "build a fast endpoint with tests, then review it" needs
  three or four skills. Matching tends to grab one and drop the rest.
- **Overlap.** Several skills can do the same job in different words (the UI-design cluster,
  the two security skills). Matching picks one and never notices the tie.
- **Order.** Nothing in a description says plan-before-build, review-after.

The router adds exactly those: decompose, pick one per job, order, and say so first.

## Phases, then lenses

Two layers, not one decision tree.

- **Phases run in sequence:** understand, plan, produce, review. A task uses only the ones
  it contains.
- **Lenses run in parallel within a phase:** each candidate skill is held against the
  request and either fires or not. A phase yields a small ordered set, not one leaf.

A single tree you walk once forces false either/ors, because real requests are often plan
*and* produce *and* review at the same time. The two layers avoid that.

## The routing fields

Each skill in `manifests/skills.json` carries the data the router reads:

- `phase`: one or more of understand, plan, produce, review.
- `intent`: a short slug for the job it does (`code-dotnet`, `ui-design`, `security`, ...).
  Skills that share an intent are candidates for the same lens.
- `overlay`: true for a skill that changes how another skill produces rather than standing
  alone. `ponytail` is the example: it rides along with a produce skill, it does not take a
  slot of its own.
- `when_not`: one line on when to reach past this skill. The tie-breaker when two fire.
- `conflicts_with`: skills that do the same job, so the router runs one of them, never both.

This is the single source of truth. Add a skill with these fields and the router sees it;
there is no separate graph to maintain. `python3 scripts/skills.py route` prints the table
grouped by phase, with conflicts and overlays flagged, so the reasoning is reproducible.

The `skill-router` skill ships a generated `references/routing-table.md` built from these
fields, so it still works when the skill is installed on its own, away from this clone.
`skills.py route --write` refreshes that file, and a test fails if it drifts from the
manifest, so the bundled copy stays honest.

## Why not a classifier

The model is the router. A keyword or embedding matcher would be more code and a worse
judge than the model reading sharp descriptions and these fields. The `route` command
surfaces candidates and flags conflicts; it does not choose. Choosing stays with the agent.

## Overlap that the lint misses

`skills.py lint` flags skills whose description *vocabulary* overlaps. Two skills can be
worded very differently yet do the same job: the UI-design skills share almost no words, so
the lint reports nothing, yet for a generic "design this page" they all compete.
`conflicts_with` records that semantic overlap by hand, which is why both exist: lint for
accidental wording collisions, `conflicts_with` for real same-job competition.

## Showing which skills ran

The router opens its plan with a `Skills:` line naming what it used, so the person can see
which skills shaped the work. That covers multi-skill tasks, which is when the router fires.

For a single-skill task the router stays out of the way, so it cannot announce anything. If
you want *every* reply to name its skills (the way this repo's own `CLAUDE.md` asks Claude
to), that is a repo-level rule, not something one portable skill can guarantee. Drop this
line into the target repo's `CLAUDE.md` or `AGENTS.md`:

> Start every reply with one line naming the skills you used, or "Skills: none".

A skill only sees its own turn; a per-reply habit lives in the agent's always-on
instructions. `install.py --reply-rule` adds that exact line as a marked block in `CLAUDE.md`
on install and strips it on `--remove`, so you do not have to hand-edit the file. For the
`codex` agent, add the line to `AGENTS.md` yourself.

## Model choice

Routing picks the skill, not the model. For a fan-out of review-style skills, put
mechanical reading on a cheap model and keep judgement on the strong one. See
`docs/model-routing.md`.
