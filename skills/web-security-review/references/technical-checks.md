# Technical checks by feature

Select the sections matching current features. Always trace the request to the enforcement point; a frontend check is not sufficient. Public read access and restricted writes can legitimately coexist.

## Secrets, build output and logs

- Classify credential capabilities: secret API/signing/admin keys versus intentionally public project IDs, publishable keys and Turnstile site keys. Public credentials still need correct provider restrictions.
- Inspect tracked/untracked candidates, complete available Git history, CI artefacts, source maps, generated static HTML/JS, browser requests and telemetry. Do not read or export unrelated private evidence.
- Use redacted secret-scanner output. Document shallow-history/ignored-file/artefact exclusions. Confirm leaks without attempting credential use against live providers.
- Check server-only env boundaries, least-privilege service identities, rotation paths, CI permissions, OAuth tokens and build caches. A private repo does not make committed secrets safe.
- Remove sensitive log values, not necessary audit events. Redact headers, session tokens, signed URLs, query secrets, chat text, email and uploads. Review access/retention for provider logs, traces, errors and replay.

## Authentication and session lifecycle

- Exercise missing, invalid, expired, wrong-audience/issuer and revoked credentials at APIs, WebSockets and admin paths, including nested/alternate methods. Test origin/host assumptions separately from identity.
- Verify signatures server-side, key handling, claim allowlists, expiry, session fixation/rotation and intended revocation. Review stolen-token exposure through URLs, localStorage, logs and postMessage.
- Cookie sessions: Secure/HttpOnly, appropriate SameSite and CSRF controls. Do not prescribe a cookie rewrite without examining cross-origin requirements and existing token design.
- Logout closes sockets/invalidates sessions as designed; reconnect cannot revive revoked privileges. Role changes and banned users cannot retain admin/write access through old sockets.
- OAuth if present: state, PKCE where applicable, exact redirect handling, linking/account takeover and token disclosure. Password/reset/MFA flows if present: enumeration, replay, brute force and recovery.

## Record access, IDOR and user isolation

Build a matrix of anonymous, A, B and admin against each resource's create/read/update/delete/export actions. Use owned fixture records and verify both response and resulting storage state.

- Substitute path/query/body/nested IDs, list filters, cursor IDs, thread parents, upload IDs and WebSocket room IDs. Test bulk endpoints and direct API calls, not only page navigation.
- Check ownership/tenant membership for every access, including joins, downloads, replies, moderation, counts and notifications. Public record IDs may be disclosed legitimately; private actions must remain protected.
- Forge ownerId, tenantId, role, author, approved, price, quota or moderation fields. Allowlist accepted fields; derive authority from trusted server context. Reject or safely ignore excess fields according to contract.
- Verify admin authentication AND authorisation at the server, including worker origin bypass routes. Bot verification is abuse mitigation, not a user/role permission system.
- Test response minimisation, errors, existence leaks, public caches and signed asset access without hiding fields the product intentionally exposes.

## Databases and storage

- SQL: bind untrusted values; allowlist identifiers/order fields where binding cannot apply. Test quoting, type confusion and representative non-destructive injection against a local database, verifying isolation/data integrity rather than just a 400 response.
- RLS applies only where supported and relied on (for example multi-user PostgreSQL/Supabase). Exercise anonymous, user A/B and privileged/service roles; service-role keys can bypass policies and must remain server-only. Do not add RLS to Durable Object SQLite by checklist.
- Document the actual alternative enforcement: server-side ownership checks, object namespace/tenant partitioning, Sanity grants/dataset permissions. A per-object boundary does not automatically protect application records within that object.
- Buckets/CMS: distinguish intentionally public published assets from private originals, drafts, exports and backups. Verify list/read/write/delete ACLs, signed URL scope/expiry, direct origins and cache behaviour.
- Uploads if present: authorise destination/owner; size/count/decompression limits; extension/MIME/signature checks; random server filenames; path containment; executable/SVG/HTML hazards; processing isolation; malware scanning when warranted; safe download content type/disposition. Browser accept= is not validation.

## Inputs, rendering and server logic

- Validate server-side schemas, lengths, ranges, encodings, URLs, enums, Unicode and unknown fields on HTTP, WebSocket, webhook and CMS/build input. Check request body limits before expensive processing.
- Check stored/reflected/DOM XSS, unsafe Markdown/HTML/MDX execution, javascript: links, dangerous embeds, template/command injection, prototype pollution, unsafe deserialisation, path traversal and open redirects. React text escaping is a mitigation; raw HTML is a separate sink.
- SSRF if URLs are fetched: redirects, credentials, internal/link-local addresses, DNS rebinding and provider metadata access; use local substitutes, never probe cloud metadata on a live host.
- CORS exact origins and credentials, CSRF, WebSocket origins AND permissions, message schemas, per-message auth, connection cleanup, reconnect/deduplication and order/race handling.
- Enforce field ownership, quotas, payment entitlement, publish state and moderation decisions on the server. Review cross-request races and idempotency. Protect previews and drafts with access control, not robots.txt/noindex.
- Review deployment TLS, CSP/frame-ancestors where appropriate, transport/security headers, caching of private responses and debug/source-map exposure. Avoid blanket headers that break necessary YouTube/CMS/auth flows without validation.

## Abuse and availability

- Define limits by operation and actor: anonymous IDs can be recreated; IP-only limits affect shared users. Verify enforcement across instances/restarts, allowed burst, 429/retry guidance and bounded memory/storage.
- Cover login/reset, join/send/report, comments/claps, uploads, search/exports, API pagination, connection counts and WebSocket payloads/heartbeats. Do not test with high-volume live requests.
- Check request size, timeout, bounded queues, pagination and algorithmic/resource exhaustion using small local limits. Verify retry loops terminate and legitimate recovery remains usable.

## Dependencies, skills and delivery

- Inspect lockfiles, package scripts, CI workflows, third-party skills and action pinning/provenance. Review dangerous permissions, fork-PR secret exposure, untrusted workflow input and artefact/cache poisoning.
- Classify dependency findings by advisory, affected version, runtime/build/dev reachability and available fix. Dev dependencies can still affect builds. Do not run force upgrades or suppress all findings just to get green output.
- Inspect external skill instructions/scripts before use; do not permit automatic uploads of source or credentials to scanners/services. Preserve licences and pin reviewed revisions when vendoring/installing.

## Future accounts, billing and integrations

Activate when introduced: cross-account saved trips, deletion/export, mobile API tokens and deep links, OAuth, subscription entitlement, webhook signatures/replay, currency/amount authority, duplicate events/refunds, renewal/cancellation state and offline private data. A YouTube subscribe link is not paid membership. Keep future-design recommendations separate from today's defects.
