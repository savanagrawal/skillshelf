# Router eval

Does selecting skills *with* the router beat selecting *without* it? This measures that
instead of asserting it.

## What it compares

Each case in `cases.json` is a real multi-skill prompt with a `gold` set: the bundled
skills a well-routed agent should pick. Two arms select skills for the same prompt:

- **baseline** - given only the skill catalogue (name + when-to-use), pick what to use.
- **with_router** - given the routing table (`skills.py route`) and the router method
  (phases, then one lens per job, conflicts, overlays), pick what to use.

Both arms return a JSON array of skill names. `score.py` compares each to the gold set and
reports precision (did it pick junk), recall (did it miss skills) and F1, per case and as a
mean, with the F1 delta between arms.

## Running it

The selection step is an LLM judgement, so it is not deterministic and is produced by
agents, not by this script. The scoring is deterministic.

1. For each case in `cases.json`, run the prompt twice - once per arm - with a capable
   model. Baseline sees `name: description` for every verified skill; with_router sees the
   output of `python3 scripts/skills.py route`. Ask each run to output only a JSON array of
   skill names.
2. Record the picks in `results.json`:

   ```json
   { "cases": { "<case-id>": { "baseline": ["..."], "with_router": ["..."] } } }
   ```

3. Score:

   ```sh
   python3 evals/router/score.py
   ```

`results.json` in this folder is one recorded run; `results.md` is its scored table. Re-run
and overwrite them when the skill set or the router method changes. This is a small,
qualitative check, not a statistical benchmark: a handful of cases, one run each. Treat a
positive F1 delta as evidence the routing metadata earns its place, not as a precise score.
