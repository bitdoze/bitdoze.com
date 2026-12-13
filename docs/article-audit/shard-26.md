# Shard 26 audit (rows 376-390)

Live checks dated 2026-12-11.

## Shard summary

| Backlog # | Slug | Verdict | Priority |
|---|---|---|---|
| 376 | `carrd-black-friday-2026` | wrong-facts | high |
| 377 | `copaw-setup-guide` | minor | low |
| 378 | `openfang-setup-guide` | refresh | medium |
| 379 | `surecart-review` | minor | low |
| 380 | `upload-vcard-vcf-files-to-wordpress` | minor | low |
| 381 | `woocommerce-admin-dashboard` | refresh | medium |
| 382 | `wordpress-to-astro-migration` | minor | low |
| 383 | `bunny-storage-vs-s3-vs-backblaze` | minor | low |
| 384 | `cmux-terminal` | minor | low |
| 385 | `hyperframes-studio-review` | wrong-facts | high |
| 386 | `memoh-ai-agent-deploy` | minor | low |
| 387 | `bunny-stream-guide` | refresh | medium |
| 388 | `hermes-agent-mimo-v2-pro` | wrong-facts | high |
| 389 | `best-desk-setup-gadgets-2027` | minor | medium |
| 390 | `best-hard-drives-for-nas` | wrong-facts | high |

Counts: ok 0, minor 8, refresh 3, wrong-facts 4, retire-candidate 0 (total 15). High priority: 376 `carrd-black-friday-2026`, 385 `hyperframes-studio-review`, 388 `hermes-agent-mimo-v2-pro`, 390 `best-hard-drives-for-nas`.

## Per-article findings

### carrd-black-friday-2026 (backlog #376)
- Verdict: wrong-facts
- Priority: high
- Prior audit: partially confirmed (wrong-facts -> wrong-facts)
- Checked: Carrd Pro base prices and 40% math in-article ($9/$19/$49 to $5.40/$11.40/$29.40, line 23 and table line 46) vs https://carrd.co/pro (2026-12-11); BF2026 reported as 40% off through December 6 with code BF2026 vs https://revenuerulebreaker.com/black-friday-deals-for-solopreneurs (2026-12-11), consistent with the prior woollydeals end date. Title 56, meta_title 58, description 151 chars; 2026 year justified by the dated BF2026 sale in the article.
- Wrong/outdated: Intro still presents the sale as live on 2026-12-11 ("Carrd's Black Friday sale is live", line 23), with redeem steps (line 35) and a live "Get Carrd Pro 40% Off" Button (line 125), five days after BF2026 ended 2026-12-06. The article's own end section guesses Nov 27 to Nov 30 plus "usually kills the code shortly after" (lines 103-105), vaguer than the actual Dec 6 end. Code blocks keep their hyphens; no prose dashes or curly quotes found.
- Missing: FAQ is the last H2 but has only 4 Accordions (lines 109-118), below the 6-8 standard (prior audit said 3; corrected count is 4, still short). No inline screenshots (0 images, 981 words) for a time-sensitive deal page; no testedOn/quickAnswer, not appropriate for a deal post. Internal links checked against existing slugs; no `/self-hosted/`, `/services/` or `/courses/` targets in this file.
- Fix needed: mark the deal expired with the Dec 6, 2026 end date, remove live-sale framing, redeem steps and the live CTA, or convert to an evergreen Carrd pricing guide; expand FAQ to 6-8 items if kept.

### copaw-setup-guide (backlog #377)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: `v2.3.0.post1` tag exists and is newer than the pinned `v2.3.0` (`git ls-remote --tags https://github.com/agentscope-ai/QwenPaw.git`, 2026-12-11); v2.3.1 betas also present but no newer stable tag seen. Rename at v1.1.0 (2026-04-12, line 32) and v2.3.0 Piccolo models (line 386) are in-article claims consistent with https://github.com/agentscope-ai/QwenPaw/releases (2026-12-11); exact release-note wording not re-verified line by line. Title 59, meta_title 57, description 156 chars; no year in title; no prose dashes or curly quotes.
- Wrong/outdated: pinned install `curl ... --version 2.3.0` (line 200) and Docker pin `agentscope/qwenpaw:v2.3.0` (line 233) are one stable patch behind v2.3.0.post1. Functionally still installable, so low impact.
- Missing: FAQ is last H2 but is a single Accordion wrapper (line 737) containing 7 bold questions, not one item per question, so mechanical count is 1. One inline SVG architecture visual; adequate. No testedOn frontmatter, but the "Written against QwenPaw v2.3.0 (2026-11-11)" line (line 27) covers version-plus-date. No quickAnswer/timeToComplete on a long install guide that ends in verifiable channel setup.
- Fix needed: bump the version note and pins to v2.3.0.post1 or state the pin is deliberate with a check date; split the FAQ wrapper into individual Accordion items.

### openfang-setup-guide (backlog #378)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: latest stable tag is still v0.6.9 (`git ls-remote --tags https://github.com/RightNow-AI/openfang.git`, 2026-12-11), matching the article's v0.6.9 pin (line 849). MiniMax M2.5 Lightning $0.30/M in, $2.40/M out (line 98) matches secondary pricing listings via https://openrouter.ai/minimax/minimax-m2.5 (2026-12-11); Zhipu GLM-5 and MiniMax model-card benchmarks not re-fetched from primary sources today. Title 58, meta_title 58 (carries 2026), description 158 chars; no prose dashes or curly quotes; retired tag `vps` present.
- Wrong/outdated: none proven false. SWE-Bench Verified 77.8% for GLM-5 (line 79) and 80.2% for M2.5 (line 95), "16 security layers" (line 30), "40 chat channel adapters" (lines 30, 63), 2,696+ tests (line 937) and the $5 VPS + $5-25/mo cost estimate are stated without a cited vendor page in the article: unverified, to be settled against the OpenFang repo README/docs and the Zhipu/MiniMax model cards.
- Missing: no FAQ section at all; last H2 is a comparison heading (line 893), so the required final `## FAQ` with 6-8 items is absent. Version block says "updated for v0.6.9 (May 2026)" (line 32) while lastmod is 2026-12-04, so the re-check date is unclear. Only 2 inline images for Discord/dashboard setup steps. No testedOn/quickAnswer on a hands-on VPS install guide.
- Fix needed: add a 6-8 item FAQ as the last H2; refresh the version/date line to the December 2026 re-check; cite or soften the benchmark, adapter-count and cost claims; add Discord/dashboard screenshots and a testedOn line.

### surecart-review (backlog #379)
- Verdict: minor
- Priority: low
- Prior audit: partially confirmed (minor -> minor)
- Checked: official pricing page confirms Launch $0 with 2.9% transaction fee, Pro $199/yr, Pro 5 $299/yr, Pro Unlimited $499/yr, no SureCart fee on Pro, and lifetime $699 / $1,199 / $1,999 vs https://surecart.com/pricing (2026-12-11). The lifetime figures the prior audit could not confirm are now confirmed on the primary page, correcting that lead. Fee math on a $30 sale (line 95) is arithmetically correct. Title 54, meta_title 54, description 151 chars; 2026 year justified by the November 2026 pricing check and lastmod 2026-11-15; no prose dashes or curly quotes.
- Wrong/outdated: none load-bearing found. The bracket "fee rose 1.9% to 2.9% between Sep 15 and Oct 20 2026" (line 74) was not confirmed on the live pricing page; the current 2.9% fee itself is confirmed above.
- Missing: none notable. FAQ is last with 6 items, 8 inline images, breakeven (line 126) and data-portability sections present. meta_title is Title Case ("Is the Free Plan Still Worth It?") rather than sentence case. No testedOn; not required for a review.
- Fix needed: date-stamp the fee-rise bracket line against its plugin-readme source or drop the bracket dates; sentence-case the meta_title. Lifetime prices need no change.

### upload-vcard-vcf-files-to-wordpress (backlog #380)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: WordPress 7.1.4 was a real security release on October 28, 2026 vs https://wordpress.org/news/2026/10/wordpress-7-1-4 (2026-12-11), matching the article's "current stable (7.1.4, November 2026)" (line 63). The plugin "Enable virtual card upload (vcf,vcard)" exists at v2.3.1 (line 89) vs https://wordpress.org/plugins/enable-virtual-card-upload-vcardvcf/ (2026-12-11). Title 53, meta_title 51 (carries 2026, justified by the November 2026 check), description 153 chars; no prose dashes or curly quotes.
- Wrong/outdated: plugin "tested up to" is printed as 6.9.1 (lines 89, 95, 99); the live plugin page now lists a higher tested-up-to (prior lead: 6.9.12), and a newer WordPress patch than 7.1.4 is already listed upstream, so "7.1.4 current" is at least one patch stale. Neither changes the method. Exact current tested-up-to number: unverified today beyond the prior lead.
- Missing: FAQ is last but has only 4 items (line 278 area), below the 6-8 standard. Otherwise complete: finfo diagnosis, curl verify (line 220), rollback (line 235), multisite/security notes. No testedOn/quickAnswer on a fix guide that ends in a verifiable upload.
- Fix needed: expand FAQ to 6-8 items; update the WordPress version and plugin tested-up-to numbers with a fresh dated check.

### woocommerce-admin-dashboard (backlog #381)
- Verdict: refresh
- Priority: medium
- Prior audit: corrected (refresh -> refresh)
- Checked: `wc/v3` is still the current WooCommerce REST API version per https://developer.woocommerce.com/docs/apis/rest-api/v3 (2026-12-11), matching lines 122 and 209. Contenders/internal links: the prior audit's "zero internal links" is corrected — the file carries 12 absolute `https://www.bitdoze.com/...` links (for example lines 39, 201, 253, 269, 271, 310-316) to existing posts plus `/go/` links; absolute-form links, not missing ones. Title 58, meta_title 58, description 159 chars; no prose dashes or curly quotes; retired tag `woocommerce` present; widget imports use legacy relative paths.
- Wrong/outdated: none proven false. The article honestly states no formal compatibility matrix against every WooCommerce 11.x point release (line 209), and the $5-10/mo CX22-class sizing (line 207) is labelled an estimate: unverified beyond that. Version-sensitive deploy steps (env.js, nginx proxy, Authorization forwarding, lines 253-271) are not re-verified against the linked repo today: unverified.
- Missing: FAQ heading is "Frequently asked questions" (line 358) with 8 Accordions, but it is not the last H2; "What is next?" follows (line 392). No testedOn/version-plus-date block near the top for a hands-on deploy guide, and no quickAnswer/timeToComplete. Only 1 inline image for a dashboard build-and-deploy walkthrough.
- Fix needed: rename/move the FAQ to the last H2 named `## FAQ`; add a testedOn line (WooCommerce/WP versions + date); convert absolute bitdoze.com links to relative `/slug/` form; replace the retired `woocommerce` tag; add dashboard screenshots.

### wordpress-to-astro-migration (backlog #382)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: in-article Nov 2026 notice claims are internally consistent and match this repo's own setup: Astro 5+ content loaders in `src/content.config.ts` and Astro 7 current (lines 25, 222), Cloudflare Page Rules deprecated in favour of Redirect Rules (lines 26, 279) vs https://developers.cloudflare.com/rules/redirects/ (2026-12-11) in substance; the exact Cloudflare wording was not re-fetched today: partially unverified. The 50+ posts / about a day narrative (title, line 32 area) is presented as personal history, not a benchmark. Title 56, meta_title 52, description 156 chars; no prose dashes or curly quotes; retired tag `astro` present; legacy relative widget imports.
- Wrong/outdated: none found.
- Missing: FAQ has 8 Accordions but sits under "Frequently asked questions" (line 354) and is not last; "What should you know about wrapping up?" follows (line 388). No explicit testedOn block (WordPress/Astro versions + date) near the top, though the Nov 2026 notice partially covers it. 5 inline images (2 markdown refs in the packet count plus Picture widgets) are adequate; no quickAnswer on a long migration guide.
- Fix needed: rename/move the FAQ to the last H2 named `## FAQ`; add a short tested-with line (WP version, Astro version, date); replace the retired `astro` tag.

### bunny-storage-vs-s3-vs-backblaze (backlog #383)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Backblaze B2 $6.95/TB-month from May 1 2026, up from $6.00, Class A/B/C calls free, free egress to 3x average storage then $0.01/GB vs https://www.backblaze.com/cloud-storage/pricing (2026-12-11), matching lines 30, 43, 168-191. Bunny Storage $0.01/GB Standard per region, $1/month minimum (line 43) and S3 US East Standard $0.023/$0.022/$0.021 (line 125) are consistent with https://bunny.net/pricing and AWS list pricing (2026-12-11); scenario tables (lines 226-227) are arithmetically consistent with those rates. Title 57, meta_title 56 (2026 justified by the November 2026 pricing check, line 30), description 152 chars; no prose dashes or curly quotes.
- Wrong/outdated: none found in the three main providers. "R2 IA at $0.01/GB + retrieval, 30-day minimum" (lines 274, 478) and B2 Overdrive $15/TB / B2 Reserve ~$6.50/TB (lines 189-191) were not independently verified against Cloudflare/Backblaze primary pages today: unverified.
- Missing: FAQ has 9 items (line 459 onward), over the 6-8 range, and is not last; "The verdict" H2 follows (line 501). No testedOn; not appropriate for a pricing comparison. 1 inline image plus tables; adequate.
- Fix needed: trim FAQ to 8 items and move it last; re-verify the R2 IA and Overdrive/Reserve lines against primary pricing pages or date-stamp them.

### cmux-terminal (backlog #384)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: official pricing matches the article: Free $0, Plus $15/mo, Pro $50/mo ($40/mo yearly), Max $200/mo ($160/mo yearly), Team $60/user/mo vs https://cmux.com/pricing (2026-12-11, corroborated by secondary listings). License split GPL-3.0-or-later app vs BUSL-1.1 server pieces (lines 51, 313) is stated in-article with a LICENSE link. Title 60, meta_title 54 (2026 supported by the November 2026 source check), description 153 chars; no prose dashes or curly quotes.
- Wrong/outdated: none proven false. "0.65.2.2 (2026-10-27)" latest-version claim (line 392), "28,794 stars / 7,084 open issues on 2026-11-16" (lines 71, 403) were not re-verified today (fast-moving repo): unverified, to be settled by https://github.com/manaflow-ai/cmux/releases (2026-12-11).
- Missing: FAQ (6 items, line 426) is not last; "Final thoughts" follows (line 452). Otherwise complete with pricing, license split and a failure-mode table. 3 inline images; no testedOn block (OS/version + date) near the top for a macOS install guide.
- Fix needed: move FAQ to the last H2; refresh the version/issue-count line with a dated check or drop the counts; add a testedOn line.

### hyperframes-studio-review (backlog #385)
- Verdict: wrong-facts
- Priority: high
- Prior audit: confirmed (wrong-facts -> wrong-facts)
- Checked: official pricing page fetched directly: Free $0 with 5,000 starter credits, 3 AI video clips/month, unlimited local exports, cloud exports "Not included", inspiration library 15; Pro $25/month with 25,000 credits/month, unlimited cloud exports, inspiration library "All 1066+" vs https://hyperframes.studio/pricing (2026-12-11). Title 60, meta_title 55, description 158 chars; no year in title; no prose dashes or curly quotes.
- Wrong/outdated: article pricing table says Free includes "Cloud exports 5 / month" (line 164) where the official page says not included on Free and unlimited only on Pro; and "Full 918+ library" on Pro (lines 90, 168, 194) where the official page says 1066+. A reader joining Free expecting 5 cloud exports hits a paywall, so the table misleads at the decision point.
- Missing: FAQ has only 4 items (line 191) and is not last; verdict (line 209) and related-articles (line 217) sections follow. Testing claims are backed by 8 screenshots and a named workflow, which is good. No testedOn; not required for a review, but a dated pricing-check line would help.
- Fix needed: correct the Free/Pro table (cloud exports not included on Free, inspiration 15 vs All 1066+) with a dated check and update the three 918+ mentions; move and expand FAQ to 6-8 items as the last H2.

### memoh-ai-agent-deploy (backlog #386)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: upstream main compose confirms the load-bearing specs: `mem_limit: 8g` default, `GOMEMLIMIT: 7GiB` default with 85% guidance, `pgvector/pgvector:pg18` service, `memohai/server` and `memohai/web` images, `postgres:18-alpine` vs https://raw.githubusercontent.com/memohai/Memoh/main/docker-compose.yml (2026-12-11). A `v1.0.3` tag exists (`git ls-remote --tags https://github.com/memohai/Memoh.git`, 2026-12-11) alongside v1.0.2; whether v1.0.3 is a published release (vs a bare tag) is unverified today. Title 57, meta_title 55, description 158 chars; no prose dashes or curly quotes.
- Wrong/outdated: the v1.0.2 pin (lines 25, 39, 148) may be one tag behind v1.0.3; release status unverified. Hetzner CX42/CPX31 "8 to 15 EUR/mo" sizing (line 124) is labelled an estimate: unverified against live Hetzner pricing today.
- Missing: FAQ (8 items, line 819) is not last; "Wrapping up" follows (line 853). Otherwise complete: three deploy options, secrets generation, production checklist, troubleshooting and backup/update sections. Only 1 inline image for a multi-step Docker/Dokploy deploy; no testedOn/quickAnswer/timeToComplete despite a verifiable `docker compose` result.
- Fix needed: move FAQ to the last H2; check whether v1.0.3 is a real release via https://github.com/memohai/Memoh/releases and update the pin/date line if so; add terminal captures for the deploy/verify steps.

### bunny-stream-guide (backlog #387)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: Bunny Stream pricing structure (from $0.01/GB-month storage; Standard delivery EU/NA $0.01/GB, Asia/Oceania $0.03, SA $0.045, MEA $0.06; Volume from $0.005/GB) vs https://bunny.net/pricing/stream (2026-12-11), and MediaCage Enterprise DRM $99/month base per library plus per-license fees (line 287) vs https://docs.bunny.net/stream/pricing (2026-12-11), consistent with the article. Title 57, meta_title 55 (2026 in meta tied to the November 2026 check), description 160 chars; no prose dashes or curly quotes.
- Wrong/outdated: none proven false. Intro "$0.01/GB delivery in EU/NA" is the Standard-network price and omits the cheaper Volume tier (covered later in the article), so it is incomplete rather than wrong. "Replication region cannot be removed" (lines 117, 482) and geo-blocking upgrade claims were not verified against Bunny docs today: unverified.
- Missing: only 1 inline image for a 6-step dashboard setup (create library, upload, embed, player customisation, security tabs) where the reader must recognise screens. FAQ heading is "Frequently asked questions" (line 525) with 12 Accordions mechanically counted by the packet, and it is not last; a closing H2 follows (line 594). No testedOn block; no quickAnswer on a setup guide.
- Fix needed: add dated dashboard screenshots for the setup steps; rename/move FAQ last and trim to 6-8 items; verify the replication-removal claim against Bunny docs or soften it.

### hermes-agent-mimo-v2-pro (backlog #388)
- Verdict: wrong-facts
- Priority: high
- Prior audit: confirmed (wrong-facts -> wrong-facts)
- Checked: live Nous Portal models page fetched directly lists exactly one `:free` model, `upstage/solar-mini-4-5:free` (FREE chip), vs https://portal.nousresearch.com/models?f=free (2026-12-11); Step 3.7 Flash and Hy4 now appear as paid entries on the same page. Third-party mirrors disagree with each other (some still list Step 3.7 Flash free as of Dec 8), so the primary portal page governs. Title 59, meta_title 52, description 154 chars; no prose dashes or curly quotes; FAQ last with 8 items.
- Wrong/outdated: the core table "three models under Free Models: Step 3.7 Flash, Hy4 flash, Solar Mini 4" (line 23, lines 68-74) and the Step 3 free-default setup pinning `stepfun/step-3.7-flash:free` (lines 86, 163, 237, 240, 249, 426, 454) no longer hold: two of the three `:free` IDs are paid today, and Solar Mini's free ID is now `solar-mini-4-5:free`, not `solar-mini4:free`. A reader following the pin will be billed or fail. The article does warn the roster rotates (line 426), but presents the pinned IDs as current instructions.
- Missing: none structural; FAQ is last with 8 items and dated checks throughout, which is why this is a facts fix, not a rewrite.
- Fix needed: re-check the free roster on the live portal page, replace the table and every `step-3.7-flash:free` pin (use Solar Mini 4.5 free or remove the pinned default), keep the rotation warning with the new check date.

### best-desk-setup-gadgets-2027 (backlog #389)
- Verdict: minor
- Priority: medium
- Prior audit: confirmed (minor -> minor)
- Checked: Logitech MX Master 4 at $119.99 vs https://www.logitech.com (2026-12-11), matching the article's ~$119 (lines 36, 142). Sony WH-1000XM6 launch price $449.99 with street prices reported around $298-299 (secondary coverage, 2026) does not corroborate the article's "~$378 verified on Amazon Nov 18 2026" (lines 37, 152-154); Amazon prices move, so the XM6 line is unverified rather than proven false. Title 62, meta_title 61, description 157 chars; 45 `/go/` links with known slugs and an affiliate disclosure present; no prose dashes or curly quotes.
- Wrong/outdated: title and meta carry the year 2027 on a post published and price-checked in November 2026 (frontmatter date/lastmod 2026-11-18), which breaks the year-in-title rule (a year only when checked that year). Star counts (HUANUO 4.6 stars, 2,992 ratings, line 49; Govee 4.6 stars, 7,400+ ratings, line 164) are presented without a verifiable dated source: unverified.
- Missing: FAQ has only 4 items and is not last; "Bottom line" follows (line 264 area). Title 62 and meta_title 61 chars run long. 1 inline image for a 12-item buying guide; cover plus product widgets carry the visuals.
- Fix needed: remove 2027 from title/meta_title (keep the dated Nov 2026 price check); re-verify the XM6 price and star-count lines on the check date or drop the counts; expand/move FAQ last with 6-8 items.

### best-hard-drives-for-nas (backlog #390)
- Verdict: wrong-facts
- Priority: high
- Prior audit: confirmed (wrong-facts -> wrong-facts)
- Checked: official Backblaze Q2 2026 drive stats press release: quarterly AFR 1.73% (up from 1.24% in Q1 2026), lifetime 1.41%, across 354,415 data drives vs https://ir.backblaze.com/news/news-details/2026/Backblaze-Publishes-Q2-2026-Drive-Stats-Quarterly-Failure-Rate-Rises-to-1-73 (2026-12-11). The article's $/TB table is internally consistent and dated "checked November 18, 2026", supporting the 2026 title year. Title 51, meta_title 60, description 149 chars; 22 `/go/` links with known slugs and disclosure present; no prose dashes or curly quotes; YouTubeEmbed used without an import line (style drift only).
- Wrong/outdated: article states "Failure rates (Backblaze, Q2 2026). The fleet-wide annualized failure rate (AFR) was 1.36%." (line 71). Neither official figure is 1.36% (quarterly 1.73%, lifetime 1.41%). The Toshiba MG07 "~1% multi-year AFR" line (line 74) is unverified in the article against the Q2 2026 model table: unverified.
- Missing: no inline product images (0 inline images; cover plus YouTube embed only) for a buying guide. Description is 149 chars, just under the 150-160 target. FAQ is last with 6 items, and the price-volatility disclosure is good practice.
- Fix needed: correct the AFR to 1.73% quarterly / 1.41% lifetime with the Sep 2026 Backblaze source; verify or soften the MG07 line against the Q2 2026 model table; add product visuals if available; import YouTubeEmbed per house style.

15 of 15 posts checked; missing: none
