# Shard 27 audit (backlog rows 391-405)

Live-source checks dated 2026-12-11 per audit contract. Prior audit in `docs/article-audit.md` treated as unverified lead and re-checked independently.

| # | Slug | Verdict | Priority |
|---:|---|---|---|
| 391 | best-nas-homelab-docker-proxmox | minor | low |
| 392 | deploy-astro-bunny-net | minor | low |
| 393 | gifts-for-programmers | minor | low |
| 394 | migrate-synology-to-ugreen-nas | minor | low |
| 395 | nas-build-under-500 | refresh | medium |
| 396 | sell-digital-products-payhip | minor | low |
| 397 | tech-gifts-homelab-owners | minor | low |
| 398 | headscale-self-hosted-tailscale-setup | minor | low |
| 399 | ivanky-fusiondock-ultra-review | refresh | medium |
| 400 | netbird-self-hosted-setup | minor | low |
| 401 | netbird-vs-headscale-vs-tailscale | ok | low |
| 402 | tailscale-setup-guide | minor | low |
| 403 | vps-ai-coding-setup | refresh | medium |
| 404 | best-docker-desktop-alternatives | minor | low |
| 405 | black-friday-home-server-deals | wrong-facts | high |

Counts: ok 1, minor 10, refresh 3, wrong-facts 1, retire-candidate 0. Priorities: high 1, medium 3, low 11.

## Per-article findings

### best-nas-homelab-docker-proxmox (backlog #391)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Synology DS925+ official spec page https://www.synology.com/en-global/products/DS925-plus confirms up to 32GB DDR4 ECC SODIMM, 2026-12-11; UGREEN DXP4800 Plus specs (Pentium Gold 8505, DDR5, 10GbE) cross-checked against vendor listing leads, 2026-12-11, matches article. Prices dated "checked Nov 18" in article, 23 days before audit date.
- Wrong/outdated: none proven in spot-checked specs. Two em dashes sit in `imageAlt` frontmatter only; body prose dash count 0, curly quotes 0.
- Missing: no testedOn/quickAnswer block near top despite a "measured numbers" power/noise section with no device, date or meter method stated. Description 159 chars overlong; title 43 and meta_title 62 chars short of 50-60/<=60 targets. FAQ 7 items and last H2 is correct.
- Fix needed: add a tested/checked block (unit, date, meter/method) or relabel power figures as vendor/typical values; trim description to 150-160 without keyword stuffing; replace em dashes in imageAlt with commas.

### deploy-astro-bunny-net (backlog #392)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Bunny.net pricing https://bunny.net/pricing/ 2026-12-11 confirms EU/NA $0.01/GB, Volume first 500TB $0.005/GB, $1/mo minimum, 14-day trial, matching article table. Astro latest on npm registry https://registry.npmjs.org/astro/latest is 7.5.1 on 2026-12-11, so "targets Astro v7.x" is current.
- Wrong/outdated: none found. Year appears only in meta_title "(2026)"; post rechecked 2026-11-18 (lastmod), so defensible.
- Missing: no testedOn/quickAnswer/timeToComplete for a hands-on deploy guide (Astro version, OS, test date unstated near top). FAQ section (heading "Frequently asked questions", 7 items after 7 troubleshooting accordions) is not the last H2; a wrapping-up H2 follows it. Tag `astro` is retired per AGENTS taxonomy.
- Fix needed: add testedOn block; move FAQ last and rename heading to `## FAQ`; replace retired `astro` tag.

### gifts-for-programmers (backlog #393)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: in-article note dates pricing audit to November 14, 2026. Individual Amazon prices not re-verified live on 2026-12-11 (listings rotate), so Nov 14 prices are unverified today. Structure scan 2026-12-11: 6 FAQ accordions, 5 inline images, 0 prose dashes/curly quotes.
- Wrong/outdated: none proven wrong; prices are dated Nov 2026 and will drift.
- Missing: FAQ (6 items, heading "Frequently Asked Questions") is not last; "Bottom Line" H2 follows it. Title 62 chars and description 141 chars are outside targets. Sentence case: meta_title has capitalized "Under" mid-title. No testedOn (acceptable for a gift roundup; keep the audit date prominent).
- Fix needed: move FAQ last with exact `## FAQ` heading, trim title/description to targets, sentence-case meta_title, re-spot-check a sample of prices before republication.

### migrate-synology-to-ugreen-nas (backlog #394)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: article structure 2026-12-11: quickAnswer, testedOn and timeToComplete present, testedOn lists "Synology DSM 7.2" and "UGREEN UGOS Pro" with no UGOS version number. SHR incompatibility and rsync excludes (@eaDir, #recycle, #snapshot) are consistent with DSM/UGOS behaviour; no primary-source contradiction found 2026-12-11.
- Wrong/outdated: none found. Hard-drive price claim (~$38-44/TB) is undated and unverified in article.
- Missing: FAQ has only 4 items and is not last ("bottom line" H2 follows). Title 64 chars truncates. Only 1 inline image for a migration guide (no UGOS share/rsync screen to recognize). Title sentence case flags "Without".
- Fix needed: expand FAQ to 6-8 items and move it last as `## FAQ`, add UGOS Pro version to testedOn, trim title, add 1-2 real UGOS/rsync terminal captures, date or drop the $/TB drive claim.

### nas-build-under-500 (backlog #395)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: Unraid pricing https://unraid.net/pricing 2026-12-11 confirms Starter $49 one-time for 6 devices, matching article. Parts table dated "checked Nov 18, 2026" (~$478.49 diskless). Structure scan: 1 inline image, 0 dashes/curly quotes.
- Wrong/outdated: none proven wrong. Idle/load power figures presented as real-world measurements have no testedOn block, test date or meter/method anywhere in the article, so they stand unverified in-article.
- Missing: no testedOn despite measured power/noise/throughput claims. FAQ only 4 items and not last (bottom-line H2 after). Title 64 chars. Only 1 inline image for a build guide.
- Fix needed: add testedOn with measurement method/date or label figures unverified/vendor-typical; expand FAQ to 6-8 and move last; trim title; add assembly/terminal visuals.

### sell-digital-products-payhip (backlog #396)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Payhip pricing https://payhip.com/pricing and help article 102 https://help.payhip.com/article/102-billing-and-upgrading via search 2026-12-11 confirm Free Forever $0 + 5% fee, Plus $29/mo + 2%, Pro $99/mo + 0%, matching article table and FAQ. Break-even math ($970 Free-to-Plus, $3,500 Plus-to-Pro) is arithmetically correct from those fees.
- Wrong/outdated: none found for plan fees. Unverified in article: "$5/month video hosting, 16 hours, Cloudflare Stream" and "3 download attempts / 5GB per-file" defaults carry no source or date.
- Missing: no testedOn block for a step-by-step hands-on guide; "Tips from my own experience" is undated/unversioned. FAQ is last H2 with 8 proper FAQ items (plus 6 troubleshooting accordions earlier), which meets the contract. Title/meta sentence case flags "With".
- Fix needed: add dated testedOn/store-setup note; source or date the video-hosting and download-limit claims; sentence-case title/meta.

### tech-gifts-homelab-owners (backlog #397)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: prices dated "live Amazon pricing checked on November 18, 2026" in-article; not re-verified live 2026-12-11 (Amazon rotation), so the 14 prices are dated Nov 18 and unverified today. Structure scan: 1 inline image, 0 dashes/curly quotes, 36 /go/ links with disclosure.
- Wrong/outdated: none proven wrong.
- Missing: FAQ only 3 items and not last ("Bottom line" H2 follows). Description 141 chars. Only 1 inline image across 14 product picks, so readers get no product shots to recognize.
- Fix needed: expand FAQ to 6-8 and move last as `## FAQ`, trim description into range, re-spot-check prices, add product visuals where licensing allows.

### headscale-self-hosted-tailscale-setup (backlog #398)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: `git ls-remote --tags https://github.com/juanfont/headscale` 2026-12-11 shows latest v0.29.8. Article testedOn says "Headscale 0.27", two minor series behind. Tailscale Personal limits (6 users, 50 tagged resources) verified at https://tailscale.com/pricing 2026-12-11.
- Wrong/outdated: testedOn version stale (0.27 vs current 0.29.8). The "v0.27+" floor in body text is not false, but the tested claim should be refreshed before republication, and compose image tags/config keys should be re-checked against 0.29 changes.
- Missing: FAQ only 4 items, though it is the last H2. Title 62 chars and description 149 chars are outside targets. Title sentence case flags "Your".
- Fix needed: retest on current Headscale, update testedOn, expand FAQ to 6-8, trim title/description.

### ivanky-fusiondock-ultra-review (backlog #399)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: iVANKY official FusionDock Ultra page https://www.ivanky.com/products/fusiondock-ultra fetched 2026-12-11 shows $749.99 list / $649.99 sale, extra $50 off = $599.99 at checkout, 24-month warranty, 14-day money-back, matching article figures.
- Wrong/outdated: none proven wrong on price/warranty. "macOS 26.3 or later for Studio Display XDR 120Hz" is unverified against Apple/iVANKY docs in article and should be sourced or labelled unverified.
- Missing: zero inline images in a hardware review that depends on port layout, two-cable connection and fan/vent recognition (cover image and YouTube embed only). FAQ heading is the opaque "What should you know about frequently Asked Questions?" with 9 items, over the 6-8 range. No testedOn block despite two-week hands-on claims (noise 44-46dBA at 1cm, dual-monitor tests).
- Fix needed: add inline product/port-layout photos and a testedOn block with test setup/date; rename FAQ heading to `## FAQ` and trim to 8 items; source the macOS 26.3 claim.

### netbird-self-hosted-setup (backlog #400)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: `git ls-remote --tags https://github.com/netbirdio/netbird` 2026-12-11 shows latest numeric release v0.85.1. Article testedOn says "NetBird 0.76+", well behind current. NetBird pricing https://netbird.io/pricing 2026-12-11 shows Free tier up to 5 users / 100 machines, consistent with the comparison claims elsewhere in this shard. quickAnswer, testedOn and timeToComplete are present.
- Wrong/outdated: testedOn 0.76+ is stale against current 0.85.1 (not a false floor, but the tested claim is outdated). "install went from an afternoon project to about 15 minutes" is first-person and untested elsewhere.
- Missing: FAQ only 4 items, though FAQ is the last H2. Quickstart script behaviour (embedded IdP, Traefik TLS) was not re-run in this audit, so it stands unverified here beyond version/pricing checks.
- Fix needed: retest and update testedOn to a current release, expand FAQ to 6-8.

### netbird-vs-headscale-vs-tailscale (backlog #401)
- Verdict: ok
- Priority: low
- Prior audit: confirmed (ok -> ok)
- Checked: Tailscale pricing https://tailscale.com/pricing 2026-12-11 confirms Personal $0 up to 6 users, 50 tagged resources, Standard $8/user/mo, matching the article cost table. NetBird pricing https://netbird.io/pricing 2026-12-11 confirms Free up to 5 users / 100 machines, matching. Lastmod 2026-12-11, FAQ 7 items and last H2, 4 inline images, 0 dashes/curly quotes, no mechanical flags.
- Wrong/outdated: none found.
- Missing: none notable. No testedOn, acceptable for a comparison rather than an install guide. Title sentence case flags "You" but this is a question-style title; cosmetic only.
- Fix needed: none required beyond normal drift monitoring.

### tailscale-setup-guide (backlog #402)
- Verdict: minor
- Priority: low
- Prior audit: partially confirmed (minor -> minor)
- Checked: Tailscale pricing https://tailscale.com/pricing 2026-12-11 confirms Personal $0 up to 6 users, Standard $8/user/mo, matching the article. Node-key expiry default of 180 days now verified at https://tailscale.com/kb/1028/node-key-expiry ("By default, new domains are set with an expiry period of 180 days"), 2026-12-11, which resolves the prior audit's unverified flag. testedOn present (Ubuntu 24.04, macOS 15, Docker 27.3) but carries no Tailscale client version.
- Wrong/outdated: none proven wrong.
- Missing: FAQ only 4 items, though FAQ is the last H2. Add client version to testedOn.
- Fix needed: expand FAQ to 6-8, add Tailscale client version to testedOn.

### vps-ai-coding-setup (backlog #403)
- Verdict: refresh
- Priority: medium
- Prior audit: partially confirmed (refresh -> refresh)
- Checked: `git ls-remote --tags https://github.com/anomalyco/opencode` 2026-12-11 shows current v2.5.1, so the V2 framing is current. OpenCode Go price now verified at https://opencode.ai/go 2026-12-11 ("Go $10 per month"), resolving the prior unverified flag on price; the "300+ providers via models.dev" count remains unverified in-article.
- Wrong/outdated: none proven wrong on versions or price. Provider count unverified (no dated source in article).
- Missing: no FAQ section at all (article ends with a "How long does the setup take?" H2). No testedOn block for a hands-on hardening guide (no OS/agent versions near top). Zero inline images (no terminal/CrowdSec/opencode screens to recognize). Meta_title carries "(2026)" while title does not. Tag `vps` is retired per AGENTS taxonomy.
- Fix needed: add testedOn, add FAQ (6-8 items) as last H2 `## FAQ`, add 2-3 real terminal screenshots, source the provider count, replace retired `vps` tag.

### best-docker-desktop-alternatives (backlog #404)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: OrbStack pricing https://orbstack.dev/pricing 2026-12-11 confirms Pro/Business $8 per user per month ($96 billed annually), free for personal use, matching article. Kiri site https://runkiri.com fetched 2026-12-11 promotes "New Kiri 0.3.2" as current release (with 0.3.0/0.3.1 update-bug notice), and still carries the 22ms `docker run` claim.
- Wrong/outdated: article presents "Kiri (0.2.2 beta)" as current; live promoted version on 2026-12-11 is 0.3.2, and its benchmarks (22ms vs 152ms Colima etc.) come from the 0.2.2-era test, now superseded.
- Missing: FAQ only 4 items, though FAQ is the last H2. Title and meta_title 61 chars each, description 147 chars, all outside targets. No testedOn (acceptable for a comparison, but Kiri version should be dated).
- Fix needed: update Kiri to 0.3.2 with current benchmarks or label 0.2.2 figures as dated, expand FAQ to 6-8, trim title/meta/description.

### black-friday-home-server-deals (backlog #405)
- Verdict: wrong-facts
- Priority: high
- Prior audit: confirmed (wrong-facts -> wrong-facts)
- Checked: article's own update line states prices re-checked "every three hours through Cyber Monday", most recent check "November 28 at 06:15 UTC", 92 products, and dates Black Friday 2026 to November 27 with Cyber Monday November 30. Audit date is 2026-12-11, after the event ended. Individual current prices not re-verified; the defect is expiry, not any single number.
- Wrong/outdated: presented deal prices (e.g. Beelink Mini S13 $349, GMKtec K15 $664.99 Black Friday Deal, MINISFORUM MS-01 $1,295) are expired-event prices shown as a live deals page on 2026-12-11.
- Missing: FAQ only 5 items. Zero inline images (acceptable for deal tables, but no product thumbnails to disambiguate merged listings the article itself warns about).
- Fix needed: retire/archive the page or convert to a dated post-event roundup with fully rechecked prices; do not leave Nov 28 deal prices live as current deals. Expand FAQ to 6-8 if the page is kept in any form.

15 of 15 posts checked; missing: none
