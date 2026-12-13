# Shard 31 input packet (rows 451-451)

This parent-generated packet consolidates the prior-audit lead and mechanical measurements for the assigned posts. Treat prior audit claims as unverified leads, not truth. Mechanical measurements are leads too; verify context in the article.

Global corrections: naive broken-internal-link flags are not reliable. `/self-hosted/`, `/services/`, `/courses/` are real pages, and `/astro-vs-nextjs-vs-tanstack-start-which-wins-2026/` is valid because canonical frontmatter determines the published URL. The corrected broken internal-link count is zero. Check canonical/redirect behavior before reporting any broken link.

Audit-contract date for live-source checks: 2026-12-11.

## 451. `faster-astro-builds-cloudflare-pages`
- Path: `src/content/posts/faster-astro-builds-cloudflare-pages.mdx`
- Title: Faster Astro builds on Cloudflare Pages, without stale pages
- Prior audit lead: verdict `minor`, priority `low`
  - Prior Checked: testedOn Astro 7.4.13 / Node 26.14.0 / Bun 1.3.14 against npm registry 2026-12-11 (astro latest 7.5.1, @astrojs/cloudflare latest 15.0.0); Node 26 matches repo .nvmrc; build-phase timings and cacheKey behavior are the author's dated lab measurements (2026-12-04), internally consistent except the intro line.
  - Prior Wrong/outdated: none load-bearing. Intro says the cache cut the build "from 5 min 27 s to 1 min 27 s", while the description, quickAnswer, and phase table say 6 min 8 s cold and 1 min 41 s warm total (1m27s appears to be a subtotal). Align the intro numbers with the table.
  - Prior Missing: FAQ is last H2 but has 5 items (standard is 6-8); meta_title is 62 chars (over the 60-char limit).
  - Prior Fix: add 1-3 FAQ items, trim meta_title to ≤60 chars, reconcile intro timings (5:27/1:27 vs 6:08/1:41).
- Mechanical pre-pass:
  - titleLen: 60
  - metaLen: 62
  - descLen: 156
  - date: 2026-12-04
  - lastmod: None
  - ageDays: 7
  - wordCount: 2681
  - faqExists: True
  - faqLast: True
  - faqCount: 5
  - inlineImages: 1
  - internalLinkCount: 9
  - selfLinks: 0
  - dashCount: 0
  - curlyQuoteCount: 0
  - quickAnswer: True
  - testedOn: True
  - timeToComplete: True
  - videoEmbeds: 0
  - flags: ['FAQcount', 'meta']
- Supplemental mechanical leads:
  - absolute bitdoze.com body links: 0; unsupported Button href count: 0
  - taxonomy: retired tags ['astro', 'cloudflare'], vague tags [], invalid categories []
