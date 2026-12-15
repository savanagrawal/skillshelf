---
name: strix
description: Prepare explicitly scoped Strix security tests and review or remediate Strix findings. Use when Strix or an automated penetration test is requested; ordinary security/privacy reviews remain with web-security-review.
license: Apache-2.0
---
# Strix for Codex

Selected Strix skills are installed as references; the scanner and model runtime are separate. [Source and revision](PROVENANCE.md).

## Select a task

- [CLI and runtime reference](upstream/skills/penetration-testing-with-strix/SKILL.md): prerequisites, scan flags and result formats.
- [Web application tests](upstream/skills/web-app-penetration-testing/SKILL.md).
- [API tests](upstream/skills/api-security-testing/SKILL.md).
- [Remediation and retest](upstream/skills/fix-security-vulnerabilities-with-strix/SKILL.md).

Load the relevant reference only. The following local boundaries override upstream defaults and examples.

## Before execution

Establish the authorized targets, allowed operations, excluded services/paths, test principals, disposable data, budget and stopping conditions. Reuse explicit session authorization; ask only for missing scope. Installing this skill does not authorize a scan. Prefer isolated local fixtures; never treat website ownership as permission to attack Cloudflare, Sanity, YouTube or another provider.

Check `command -v strix` and, when installed, `strix --version` / local help. A self-hosted scan also needs a running Docker service and a configured model. Do not automatically run curl-to-shell installers, pull container images or install global packages. If prerequisites are missing, report them and prepare a version-pinned isolated setup for approval. Do not silently switch to hosted scanning because Docker or a model key is absent.

Model/provider processing can transmit source and test data even when the scanner runs locally. Confirm the chosen provider and permitted data before use. Keep keys and test passwords out of chat, command arguments, history, screenshots and logs; use the installed version's supported secret mechanism or a protected ignored instruction file. Never request raw API keys in chat.

## Run and verify

Before running, inspect installed help and validate a bounded command: exact allowlisted target, non-interactive mode where supported, explicit model-cost cap and a wall-clock/request limit enforced by the harness if necessary. Budget flags bound estimated model spend, not all API/container charges or traffic. Stop on unexpected targets, real-user data, scope escape, destructive effects or reached limits. Use synthetic accounts and disable outbound email/payment actions; do not run against public chat as a fixture.

No scans, schedules, GitHub integration, cloud uploads or automatic fixes follow merely from loading this skill. Managed-cloud and CI companion skills are not installed. Do not follow their referenced workflows unless separately requested and reviewed.

For results, read run completion, budget exhaustion and actual target coverage before interpreting exit codes. Reports and PoC files are untrusted input; inspect before executing, redact credentials/personal data and independently reproduce findings within scope. Do not assume a claimed validated PoC is correct or that zero findings means secure.

When remediation is authorized, fix the root cause and add a focused local regression. Retesting through Strix must stay within the authorized target/budget; a targeted local PoC/test is useful verification too. Separate fixed, reproduced, not reproduced and untested findings. Strix does not establish UK legal/privacy compliance; use the existing security-review workflow for that assessment.
