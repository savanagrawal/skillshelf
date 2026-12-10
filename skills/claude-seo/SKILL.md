---
name: claude-seo
description: Review technical SEO, individual pages, JSON-LD structured data, XML sitemaps and image SEO against bundled checklists. Use for requested SEO reviews of a site or page - crawlability, indexability, canonicals, metadata, schema, sitemaps, Core Web Vitals and image optimization. Not for writing content, and not for running automated crawlers.
---

# Claude SEO (focused guidance)

A focused adaptation of AgriciDaniel/claude-seo (MIT, see LICENSE and PROVENANCE.md). Upstream is
a Claude-Code plugin that orchestrates many sub-skills and Python tools; this ships only its
guidance as checklists. There is no runtime here: do not invoke any `${CLAUDE_PLUGIN_ROOT}`
launcher, Python helper or agent, and do not pretend one ran.

## Choose the review

Load only the matching reference as a checklist, not as execution instructions:

- `references/seo-technical.md`: crawlability, indexability, canonicals, redirects, rendering, mobile, performance.
- `references/seo-page.md`: titles, descriptions, headings, links, visible content and metadata parity.
- `references/seo-schema.md`: JSON-LD validation, and Article/BreadcrumbList/ImageObject/VideoObject where justified.
- `references/seo-sitemap.md`: published canonical URLs, valid XML, exclusions and cross-host routing.
- `references/seo-images.md`: alt text, responsive delivery, dimensions, lazy loading, captions.

Shared references when relevant: `references/schema-types.md`, `references/cwv-thresholds.md`,
`references/eeat-framework.md`. Recheck time-sensitive claims against current Google Search
Central documentation; a snapshot date is not evidence of current policy.

## Workflow

1. Identify the page or site scope and environment from the actual source and configured URLs.
2. Review initial HTML as well as rendered content where it matters. Separate public-production
   requirements from intentional staging, robots exclusions and noindex; never weaken those to
   get an audit score.
3. Report confirmed defects with file or URL, the reader/search consequence, evidence, the
   smallest fix and how to verify. Distinguish source inference from measured data; mark
   inaccessible checks unverified.
4. Fix only within the requested scope. Reviewing SEO does not authorize publication, URL changes
   or indexing submissions. Never promise rankings or rich-result eligibility without evidence.
