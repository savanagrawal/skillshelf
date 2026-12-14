# Routing table

Generated from `manifests/skills.json` by `python3 scripts/skills.py route --write`.
Do not edit by hand: change the routing fields in the manifest and regenerate.

Pick one skill per lens. Skills that list each other under "conflicts" do the same
job, so choose one. Order by phase: plan, produce, then review.

## understand
- **diagnosing-bugs** (debug) - not when: building a new feature with no bug to chase
- **i-have-adhd** (focus) - not when: the task is already small and clear

## plan
- **codebase-design** (code-design) - not when: a one-line change or a trivial module
- **experiment-ledger** (research-tracking) - not when: a one-off script with nothing to compare or reproduce
- **grill-me** (stress-thinking) - not when: actually writing the plan or code; use grilling directly | conflicts: grilling
- **grilling** (stress-thinking) - not when: the user wants help building their idea, not challenging it | conflicts: grill-me

## produce
- **animations** (animation) - not when: static layout work with no motion
- **ponytail** (code) [overlay] - not when: a task that genuinely needs a large or defensive change; never cut validation or security to be brief
- **create-datadriven-aspnetcore** (code-dotnet) - not when: non-.NET stacks; APIs with no data-bound UI
- **dotnet-webapi** (code-dotnet) - not when: non-.NET stacks; EF query tuning (use optimizing-ef-core-queries)
- **tdd** (code-tdd) - not when: throwaway scripts or exploratory spikes where tests add no value
- **diagnosing-bugs** (debug) - not when: building a new feature with no bug to chase
- **i-have-adhd** (focus) - not when: the task is already small and clear
- **paper-notes** (research-writing) - not when: writing original prose or code; summarising non-scientific docs
- **claude-seo** (seo-writing) - not when: ordinary prose with no search-ranking goal
- **apple-design** (ui-design) - not when: backend or non-visual code; generic design with no Apple/HIG aesthetic asked for | conflicts: mobile-native, prototype, ui-ux-pro-max, emil-design-eng
- **emil-design-eng** (ui-design) - not when: backend logic; when a full design-system catalogue is needed (use ui-ux-pro-max) | conflicts: apple-design, mobile-native, prototype, ui-ux-pro-max
- **mobile-native** (ui-design) - not when: web or desktop UI; backend code | conflicts: apple-design, prototype, ui-ux-pro-max, emil-design-eng
- **prototype** (ui-design) - not when: production-grade UI or backend code | conflicts: apple-design, mobile-native, ui-ux-pro-max, emil-design-eng
- **ui-ux-pro-max** (ui-design) - not when: backend code; a quick throwaway prototype (use prototype) | conflicts: apple-design, mobile-native, prototype, emil-design-eng

## review
- **animations** (animation) - not when: static layout work with no motion
- **optimizing-ef-core-queries** (code-ef-perf) - not when: non-EF data access; general code style
- **component-audit** (design-system) - not when: one-off UI with no component library
- **drift-detection** (design-system) - not when: a brand-new design system with no implementation to compare
- **token-audit** (design-system) - not when: one-off UI with no design system to audit
- **strix** (security) - not when: a code-reading security review with no runtime (use web-security-review); the scanner runtime is unavailable | conflicts: web-security-review
- **web-security-review** (security) - not when: running an active live pentest (use strix) | conflicts: strix
- **claude-seo** (seo-writing) - not when: ordinary prose with no search-ranking goal
- **grill-me** (stress-thinking) - not when: actually writing the plan or code; use grilling directly | conflicts: grilling
- **grilling** (stress-thinking) - not when: the user wants help building their idea, not challenging it | conflicts: grill-me
- **emil-design-eng** (ui-design) - not when: backend logic; when a full design-system catalogue is needed (use ui-ux-pro-max) | conflicts: apple-design, mobile-native, prototype, ui-ux-pro-max
- **web-design-guidelines** (ui-review) - not when: stress-testing with worst-case data (use break-ui); producing UI from scratch
- **break-ui** (ui-stress-test) - not when: visual taste or accessibility review (use web-design-guidelines); producing UI
