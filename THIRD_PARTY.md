# Third-party skills

Generated from `manifests/skills.json`; keep it in step with that file.

## Shipped (vendored from origin at the pinned commit)

| Skill | Upstream | Commit | Licence | Copyright |
| --- | --- | --- | --- | --- |
| animations | emilkowalski/skills | 5eb02f79 | MIT | Emil Kowalski |
| apple-design | emilkowalski/skills | 5eb02f79 | MIT | Emil Kowalski |
| break-ui | emilkowalski/skills | 5eb02f79 | MIT | Emil Kowalski |
| claude-seo | AgriciDaniel/claude-seo | b209a097 | MIT | Daniel Agrici |
| codebase-design | mattpocock/skills | de544d8d | MIT | Matt Pocock |
| component-audit | murphytrueman/design-system-ops | f1678981 | MIT | Murphy Trueman |
| create-datadriven-aspnetcore | dotnet/skills | 261daba9 | MIT | .NET Foundation and Contributors |
| diagnosing-bugs | mattpocock/skills | de544d8d | MIT | Matt Pocock |
| dotnet-webapi | dotnet/skills | 261daba9 | MIT | .NET Foundation and Contributors |
| drift-detection | murphytrueman/design-system-ops | f1678981 | MIT | Murphy Trueman |
| emil-design-eng | emilkowalski/skills | 5eb02f79 | MIT | Emil Kowalski |
| experiment-ledger | anayy09/claude-research-skills | 94296527 | MIT | anayy09 |
| grill-me | mattpocock/skills | de544d8d | MIT | Matt Pocock |
| grilling | mattpocock/skills | de544d8d | MIT | Matt Pocock |
| i-have-adhd | ayghri/i-have-adhd | 658a9d0f | MIT | ayghri |
| mobile-native | emilkowalski/skills | 5eb02f79 | MIT | Emil Kowalski |
| optimizing-ef-core-queries | dotnet/skills | 261daba9 | MIT | .NET Foundation and Contributors |
| paper-notes | stephenturner/skill-focus | 84e521dc | MIT | Stephen Turner |
| ponytail | DietrichGebert/ponytail | 2f9ecb8a | MIT | Dietrich Gebert |
| prototype | emilkowalski/skills | 5eb02f79 | MIT | Emil Kowalski |
| strix | usestrix/strix | 4719329 | Apache-2.0 | Strix authors |
| tdd | mattpocock/skills | de544d8d | MIT | Matt Pocock |
| token-audit | murphytrueman/design-system-ops | f1678981 | MIT | Murphy Trueman |
| ui-ux-pro-max | nextlevelbuilder/ui-ux-pro-max-skill | 95b29e83 | MIT | Next Level Builder |
| web-design-guidelines | vercel-labs/agent-skills | 5a37a632 | MIT | Vercel Labs |

### Notes

- `animations` merges emilkowalski's 5 animation skills; `paper-notes` is upstream `focus`.
- `claude-seo` and `strix` ship selected upstream guidance as checklists, not the full plugin/tool (no runtime bundled).
- `ui-ux-pro-max` is its pack's umbrella; `token-audit`/`component-audit`/`drift-detection` are design-system-ops flagships.
- `web-design-guidelines`: bundled ruleset is vercel-labs/web-interface-guidelines (MIT, (c) 2025 Vercel Labs); wrapper (vercel-labs/agent-skills) states MIT in README but has no LICENSE file (see NOTICE.md).

## Own skills

| Skill | Author | Licence |
| --- | --- | --- |
| skill-router | Savan Agrawal | MIT (this repo's licence) |
| web-security-review | Savan Agrawal | MIT (this repo's licence) |
