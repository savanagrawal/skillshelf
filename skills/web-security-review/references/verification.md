# Evidence, tools and maintenance

## Minimal verification matrix

Use dummy fixtures and expected storage outcomes, not real users' records.

| Feature | Legitimate case | Boundary/abuse case | Evidence |
| --- | --- | --- | --- |
| Private record | A reads/updates A | B substitutes A's ID in single/bulk/socket paths | Denial AND no changed/disclosed private record |
| Public guide | Anonymous reads published guide | Anonymous accesses draft or privileged write | Public read preserved; draft/write denied |
| Admin | Authorised admin acts | Anonymous/guest/wrong-role direct API, alternate path/method | Server enforcement, including bypass origin |
| Session | Valid session/reconnect | Expired, revoked, forged claims/audience | API and socket reject; no continued privileged writes |
| Upload | Allowed owned file | Oversize, disguised executable, traversal, another user's destination | Rejection before unsafe storage/processing |
| Input | Valid Unicode/text | Extra privileged fields, SQL/XSS payload, oversized message | Safe response and unchanged integrity |
| Limits | Legitimate burst/retry | Small bounded local burst over test limit | Enforced limit, bounded resources, usable recovery |
| Privacy | Documented permitted processing | Reject/withdraw optional purposes | Actual storage/network respects choice |
| Billing | Valid signed test event | Forged/replayed event, changed amount/owner | No duplicate or unauthorised entitlement |

## Tools: choose rather than install everything

- **Gitleaks**: scan working tree and available history with redaction. Verify installed version/help, exclusions and exit codes. Secret matches need classification; do not display discovered values. Source: https://github.com/gitleaks/gitleaks
- **Package-manager audit**: inspect lockfile advisories and exploitability. npm audit may submit dependency metadata to a registry; obtain any needed network authorisation and do not upload private code. No `audit fix --force`.
- **Semgrep/CodeQL**: use trusted reviewed rules and supported languages when available. Verify local versus hosted processing, tool licences and private-repo availability. Scanner alerts require reachable data-flow/control review. No blanket clean/secure verdict.
- **Browser/API integration**: existing Playwright/test clients, isolated local services and synthetic two-user records. Keep mock, local real enforcement, staging and production evidence distinct. Never mutate public chat or send real marketing mail as a fixture.
- **OWASP ZAP**: optional bounded local/staging checks after reviewing target/scope and tool configuration. Do not point an unrestricted active scan at live infrastructure.

Report missing tools as coverage gaps and supply the smallest safe command/next step for the owner when useful. Avoid copying tool output or large source files into the conversation; retain redacted evidence only when needed. Tool installation is not a prerequisite for useful source review.

## Upstream skills and sources

Original workflow informed by public research; no upstream files are vendored or executed by this skill:

- Cloudflare security-audit: https://github.com/cloudflare/security-audit-skill/tree/main/skills/security-audit — useful for explicitly requested deep audits and independent validation. Its full workflow is substantially heavier than a routine diff review.
- Trail of Bits: https://github.com/trailofbits/skills — differential review, insecure defaults, supply-chain analysis and false-positive verification; select relevant modules rather than loading the entire pack.
- Sentry security-review: https://github.com/getsentry/skills/tree/main/skills/security-review — data-flow/mitigation investigation. Do not adopt any blanket exclusion of authenticated attack paths: user isolation and privilege escalation remain in scope.
- OWASP ASVS: https://owasp.org/www-project-application-security-verification-standard/
- OWASP API Security: https://owasp.org/www-project-api-security/
- OWASP cheat sheets: https://cheatsheetseries.owasp.org/

Before separately installing/vendoring an upstream skill: inspect instructions, scripts, permissions, network behaviour and licence; pin the reviewed commit and record provenance in the existing external-skill manifest. A link to a moving branch is a discovery reference, not an installed/pinned dependency. Do not auto-fetch executable audit instructions during an app review.

## Review cadence

Use focused reviews for relevant changes; full reviews for launch and new trust boundaries (accounts, billing, uploads, admin/provider changes). Revisit dependency advisories and dated legal assumptions. Do not schedule automation without the owner's request. Record residual risk and recheck old findings against the current revision.
