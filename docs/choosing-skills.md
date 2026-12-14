# How an agent chooses a skill, and how this scales

The thing to get right as the repo grows is skill selection: the agent picking the right skill
at the right moment, and not the wrong neighbour. Here is how that works and what keeps it
working at a hundred skills.

## Folders do not select; descriptions do

An agent sees the name and description of every *installed* skill, always, and chooses from
those. It does not read your folder tree or categories as a selection signal. So categories
exist for two reasons only:

- humans browsing the catalog (`skills.py list` groups by category), and
- install profiles (a category maps to a profile you install as a unit).

They do not tell the agent what to pick. The description does.

## The four levers that make selection scale

1. **Sharp, non-overlapping descriptions.** Each description says when to use the skill and,
   for near-misses, when not to. This is the main lever. See `authoring.md`.
2. **Profiles keep the active set small.** Do not install everything. Install `frontend`,
   `dotnet`, `research` or `seo`. The agent then chooses among a handful, not hundreds, and
   picks better. This is the real answer to "what happens when there are 200 skills": the
   agent never sees 200, it sees the profile you installed.
3. **Umbrella entries for deep domains.** A domain with many sub-tasks ships as one entry
   skill whose body routes to the sub-tasks as references, not as 40 flat peers. The agent
   picks the domain; the entry picks the sub-task. (A thing that can only work as an
   orchestrating plugin, like a 28-skill SEO plugin, is a pointer, not a skill here.)
4. **Lint catches overlap.** `skills.py lint` flags skills whose trigger vocabulary overlaps,
   so two skills do not compete for the same task. It is a keyword heuristic: it catches
   skills that *say* the same thing, not ones that *do* the same thing in different words, so
   a human pass on adjacent skills (several design skills, several animation skills) still
   matters.

## Adding skills later

- Give it one clear category and, if it fits, a profile.
- Write the description to say when to use it and when not, naming the skills it sits next to.
- Run `skills.py lint`. If it overlaps an existing skill, sharpen both descriptions or merge.
- For a new deep domain, add one umbrella entry, not many peers.

The repo stays usable not by having fewer skills, but by keeping the set an agent sees at once
small (profiles) and each description sharp (authoring + lint).

## At runtime: using several at once

The levers above get the right single skill picked. When one request needs several skills
together (plan, then build, then review), that is the `skill-router` skill's job: it
decomposes the request, picks one skill per job from the routing fields in the manifest,
and orders them. See `docs/routing.md`.
