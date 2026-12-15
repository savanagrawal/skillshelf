# Model routing: cheap work on a cheap model

When an agent fans out subagents, they do not all need the strongest model. Reading a file
and comparing it to a claim is not the same job as weighing conflicting evidence. Running
every subagent on the top model is the easy default and it is how a large fan-out quietly
costs many times what it needs to.

## The rule

- **Mechanical, high-volume, low-judgement work goes to a cheap model.** Reading a file and
  reporting what it says, scanning for a pattern, formatting, a first-pass extraction. The
  answer is checkable, so a cheaper model is fine.
- **Judgement and synthesis stay on the strong model.** Weighing evidence, deciding what is
  true, writing the final answer, anything the user reads. A wrong call here is expensive in
  a way a few saved tokens never pays back.

A useful pattern for review-style work: one cheap "reader" per section that opens the real
file and reports, then a strong "verifier" that weighs the readers against each other, whose
default answer is "not shown". The readers are the cheap bulk; the verifier is where the
judgement sits.

## How to apply it per agent

A skill is portable text and cannot force a model switch by itself. The host agent chooses
the model. What this doc gives you is the rule; here is the knob in each place.

- **Claude Code.** The Agent tool takes a `model` parameter, and a subagent definition takes
  a `model:` frontmatter field. Set readers to a cheap model explicitly. A subagent with no
  model named inherits the session model, so an unset reader in an Opus session runs on Opus.
  That inheritance is the trap: name the cheap model where you mean it.
- **Codex and others.** Use the agent's own model configuration for the delegated step. The
  reader/verifier split is the same; only the setting differs.

## Honest limits

This saves tokens only where the host lets you pick a per-task model. Where it does not, the
rule still helps a person decide which model to run a job on by hand. And "cheap" is relative
to the task: if the reader's job is subtle, give it a stronger model. The point is to match
the model to the work, not to minimise cost blindly.
