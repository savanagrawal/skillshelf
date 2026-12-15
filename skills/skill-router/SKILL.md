---
name: skill-router
description: >
  Pick which skills to use, and in what order, when a request needs more than one
  step or could match more than one skill. Use this at the start of any task that
  spans phases (understand, plan, build, write, review), pairs a deliverable with a
  quality bar (fast, secure, tested, accessible, on-brand, refactored), or where
  several skills might apply and you have to choose and sequence them. It reads the
  routing table in manifests/skills.json and produces a short skill plan, the chosen
  skills grouped by phase with one reason each, before any work starts. Skip it only
  for a trivial one-step request that clearly maps to a single skill or to none.
license: MIT
---

# Skill Router

Most tasks are not one skill. "Build a fast endpoint with tests, then check it" is a
plan, a build and a review, and each of those could pull a different skill. Left to plain
description-matching, an agent tends to grab one skill and drop the rest, or pick two that
do the same job. This skill is the step that decomposes the request, picks one skill per
job, orders them, and says so before starting.

It earns its place only on tasks with more than one moving part. For a clean single
request ("review my UI", "summarise this paper") the normal match is already right. Use
that skill and skip the planning here.

## The method: phases, then lenses

Think in two layers.

**Phases run in order:** understand, then plan, then produce, then review. Most tasks use
only some. A quick fix might be produce alone; a research task might be plan then produce;
shipping a feature is often all four.

- understand: work out what is really being asked, break it down, reproduce a bug.
- plan: design the approach before writing. Module shape, experiment design, or
  stress-testing the idea itself.
- produce: write the thing. Code, prose, UI, SEO copy, notes.
- review: check what was produced. Correctness, security, accessibility, drift.

**Within a phase, each candidate skill is a lens.** Hold the request against it; it either
fires or it does not. A phase yields a small ordered set of skills, not a single pick.
Produce for a UI feature might fire the ui-design lens; review might fire both
accessibility and security.

## Steps

1. **Name the phases present.** Which of understand, plan, produce, review does this
   request actually contain? Ignore the ones it does not.
2. **For each phase, gather candidates.** Read `references/routing-table.md` next to this
   file. It lists every skill by phase with its intent, when-not line, conflicts and overlay
   flag, and it ships with the skill, so it works wherever the skill is installed. (In the
   skillshelf clone, `python3 scripts/skills.py route` prints the same table live from the
   manifest, and `route --write` refreshes the bundled copy after a manifest change.)
3. **Pick one skill per lens.** Two skills with the same intent that list each other in
   `conflicts_with` compete for the same job. Never run both. Choose with their when-not
   lines and the specifics of the request: a mobile app picks mobile-native over the
   general design skill. If none fits a lens well, use none. A forced skill is worse than
   no skill.
4. **Apply overlays on top, not as separate picks.** An overlay skill (ponytail) changes
   how another skill produces, so it rides along with the produce skills rather than taking
   a slot of its own.
5. **Order by phase and state it.** Produce the skill plan below, then load and follow each
   skill in that order. Plan before produce, review after.

## The skill plan (always show it)

Open with this block before starting work, and show it in your reply, even when the request
is to "make a plan". The point is that the person can see which skills shaped the work, the
way a reply that names its skills does. Lead with a one-line `Skills:` summary, then the
phases:

```
Skills: <the skills you used, comma-separated, overlays included>
Skill plan for: <one line restating the task>
- understand: <skill or "none"> - <why, one line>
- plan:       <skill or "none"> - <why>
- produce:    <skill> (+ <overlay>) - <why>
- review:     <skill> - <why>
Skipped: <any lens that could have fired but does not, and why>
```

List only the phases that apply. If one skill wins and one phase fires, the block is just the
`Skills:` line plus that phase, but still show it, so the choice stays visible. If, once you
start, you reach for a skill the plan did not name, add it to the `Skills:` line.

## Resolving overlap

The `conflicts_with` field is the tie-breaker that plain description-matching misses. Two
skills can be worded very differently yet do the same job (several UI-design skills, two
security skills). When both fire for the same lens, read their when-not lines and pick the
one the request points at. Record the loser on the "Skipped" line so the choice is visible.

Complementary skills in the same phase are not conflicts and can both run. A design-system
review may run token-audit, component-audit and drift-detection together; a UI review may
run accessibility and worst-case-data checks together.

## Model choice

Selecting a skill does not fix which model runs it. For a fan-out of review-style skills,
mechanical reading goes on a cheap model and judgement stays on the strong one. See
`docs/model-routing.md`. Name the cheap model explicitly where the host allows it; an
unnamed subagent inherits the session model.

## Worked examples

**"Build a fast ASP.NET endpoint with tests, then review it."**

```
Skills: codebase-design, dotnet-webapi, tdd, ponytail, optimizing-ef-core-queries, web-security-review
Skill plan for: a tested, performant ASP.NET endpoint, then a review
- plan:    codebase-design - shape the module before writing (skip if trivial)
- produce: dotnet-webapi + tdd, ponytail overlay - endpoint, test-first, minimal diff
- review:  optimizing-ef-core-queries, then web-security-review - EF perf, then exposure
Skipped: create-datadriven-aspnetcore - no data-bound UI in this request
```

**"Write an SEO landing page and make sure it looks good."**

```
Skills: claude-seo, ui-ux-pro-max, web-design-guidelines
Skill plan for: an SEO landing page that reads and looks right
- produce: claude-seo (copy + metadata) + ui-ux-pro-max (layout)
- review:  web-design-guidelines - accessibility and interface checks
Skipped: apple-design, mobile-native - no Apple or mobile-native brief
```

**"Summarise this paper."**

Single phase, single skill. The block is one line: `Skills: paper-notes`. No phases to route.

## When to skip this skill

- A one-step request that maps cleanly to one skill. Use that skill.
- A request no skill covers. Just do the work.
- A trivial question or edit. Answer it. Routing ceremony on a one-liner wastes the user's
  time, which is the opposite of the point.
