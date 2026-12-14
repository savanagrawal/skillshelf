<!-- A few lines worth pasting into your project's CLAUDE.md or AGENTS.md. Take the bits you
want; this is advice, not a file to adopt whole. -->

## Skills

Start every reply with one line naming the skills you used, or "Skills: none".

For a task with more than one step (plan, then build, then review), or where more than one skill
could apply, use the skill-router skill first. It names the skills it will use, and the order,
before starting.

## Model routing (when you fan out subagents)

Send mechanical, checkable work to a cheap model: reading a file and reporting what it says,
scanning for a pattern, a first-pass extraction. Keep judgement, synthesis and the final answer on
the strong model. A subagent with no model named inherits the session model, so name the cheap one
where you mean it, or a large fan-out quietly runs entirely on the expensive model.
