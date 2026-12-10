---
name: web-security-review
description: Review web application security, privacy and launch readiness, or verify security fixes. Covers access control, secrets, sessions, API abuse, storage, uploads, dependencies and conditional UK website obligations. Use for explicit security reviews, threat modelling, penetration-test planning and privacy/cookie assessments; not every routine code change.
---
# Web security review

Find real boundary violations, establish evidence, and propose the smallest effective fix. Apply to the detected stack and current features; assess proposed features as design risks, never as existing vulnerabilities. No skill can certify an app secure or legally compliant.

## Select the work

- **Focused / changes**: default for a specific question, diff or fix. Trace related callers and controls; report only affected scope. Do not generate a full audit directory.
- **Full audit**: when requested, inventory routes, principals, assets, providers and trust boundaries, then cover applicable attack surfaces. Keep a compact coverage table so untested areas remain visible.
- **Launch / privacy**: include the full technical audit plus applicable obligations from [UK and privacy](references/uk-and-privacy.md). Do not silently add signup, age collection, banners, payments or identity verification.
- **Fix**: only when requested or already authorised. Add a regression that fails before the fix, preserve intended public access, verify the original reproduction, and check affected legitimate users.

Follow repository instructions and the user's scope. Review-only requests do not authorise source changes. Installation, cloud changes, deploys, legal submissions, paid services and destructive actions are separate from reviewing code. Existing explicit authorisation remains valid.

## Scope before tools

1. Record source commit/dirty state, reviewed repos and exclusions. Discover actual features from manifests, routes, schemas and configuration, rather than guessing from product plans.
2. List principals (anonymous, guest A/B, account A/B, owner, moderator/admin, service identity), resources and intended read/write permissions. A public guide must not become an authenticated route simply to pass a checklist.
3. Map entry points through validation, authorisation, storage and response. Include HTTP, WebSockets, webhooks, CMS, build/export paths, admin APIs and CI. Do not equate hidden UI, CORS, a CAPTCHA or an unpredictable ID with authorisation.
4. Identify which facts require runtime/cloud evidence. Repository configuration describes intent, not verified deployed configuration.
5. Read only applicable sections of [technical checks](references/technical-checks.md) and [verification and tools](references/verification.md). Read UK guidance only for a relevant question or launch review.

## Evidence rules

- **Confirmed**: identify attacker capability, input, reachable code path, missing/defeated control, affected principal/resource and concrete impact. Give a minimal safe reproduction or complete source proof; label which kind. Authentication does not exclude a vulnerability: authenticated attackers can cross user/role boundaries.
- **Needs verification**: state the exact missing evidence and safe next check. Do not give a speculative issue the presentation of a confirmed vulnerability.
- **Passed**: give the scope and evidence (source, mock, local integration, staging, deployed configuration). A mocked denial does not prove deployed enforcement. A scanner's clean result does not prove absence of vulnerabilities.
- **Not applicable**: explain the absent feature or architecture. Revisit when it is introduced. Unsupported tool execution is **not tested**, not not-applicable.
- Track security defects separately from hardening suggestions and legal applicability questions. Investigate framework protections, upstream validation and downstream ownership checks before flagging patterns. Attempt to disprove each significant finding.
- Redact credentials, tokens, personal data and payload contents from tool output and reports. Never print full environment files. An exposed secret needs revocation/rotation and impact review; hiding it or rewriting Git alone is insufficient.

## Controlled testing

Default to source inspection and bounded local tests with dummy principals/data in a disposable environment. Do not execute untrusted skill/repo scripts or install tools automatically. Inspect commands and dependencies first, isolate credentials and constrain execution/network/resources using the host's available sandbox; shell environment variables alone are not a sandbox. If adequate isolation is unavailable, stop that execution and describe the validation gap while continuing safe inspection.

An owned repository is not authorisation to attack deployed providers or third parties. Confirm any nonlocal test target and allowed operations from the user's existing scope before sending active probes. Never discover targets by scanning arbitrary hosts. Do not load-test shared/live systems, spend paid quota, persist access, exfiltrate records, enumerate real users or send public chat/email during a test. Use test accounts and stop at the minimum proof; fixtures must clean up their own data. Do not weaken live auth, origin checks, RLS, bot checks or bucket permissions to make tests pass.

## Report and follow-through

Lead with confirmed findings, ordered by impact. For each: severity with rationale, file/route, actor and precondition, evidence, expected/observed result, smallest fix and regression. Include separate needs-verification and coverage/limitations sections only when they contain useful information. A full audit also records feature applicability, source revision and test environment. Never put exploitable detail or secrets into public issue trackers without direction.

Default to a concise response; create persistent reports only when useful/requested, and keep sensitive evidence out of Git. For later reviews, reuse a current feature map and prior findings; revalidate changed paths, never inherit a stale pass. Check provider/legal guidance afresh for the jurisdiction and effective date. End with what was not checked and material remaining risk.

## Maintaining this skill

Original guidance, not vendored upstream instructions. [Verification](references/verification.md) lists optional tools and upstream references; installing or updating them requires source/licence/revision review. Do not import their entire workflows implicitly. Use [evaluation cases](references/evaluation.md) when changing this skill; distinguish scenario review from actually running an app penetration test.
