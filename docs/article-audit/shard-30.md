# Shard 30 audit report (backlog rows 436-450)

Audit date: 2026-12-11. Auditor: Shard30. Method: every article read in full (frontmatter, body, tables, code, FAQ, widgets/images), mechanical measurements from input packet verified in context, load-bearing versions/prices/quotas/licenses/commands checked against live primary sources dated 2026-12-11. Prior audit (`docs/article-audit.md` via input packet) treated as unverified lead. No article, translation, config or site code edited.

## Summary

| # | Slug | Verdict | Priority |
|---|---|---|---|
| 436 | pterodactyl-vs-pelican | wrong-facts | high |
| 437 | pterodactyl-docker-install | minor | medium |
| 438 | best-speech-to-speech-models | minor | low |
| 439 | ladybird-browser-alpha-review | minor | low |
| 440 | orca-vs-t3-code | wrong-facts | high |
| 441 | best-gpu-for-local-llm | minor | medium |
| 442 | best-home-server-rack | minor | low |
| 443 | best-poe-switch-for-cameras | minor | low |
| 444 | best-smart-glasses | minor | low |
| 445 | best-ssd-for-nas | minor | low |
| 446 | best-thunderbolt-5-cables | minor | low |
| 447 | geeekpi-vs-tecmojo-10-inch-rack | minor | low |
| 448 | unifi-travel-router-review | wrong-facts | high |
| 449 | openbot-review | minor | medium |
| 450 | check-post-quantum-tls-ssh | minor | low |

Counts: wrong-facts 3, minor 12; high priority 3, medium 3, low 9.

## Per-article findings
### pterodactyl-vs-pelican (backlog #436)
- Verdict: wrong-facts
- Priority: high
- Prior audit: confirmed (wrong-facts -> wrong-facts)
- Checked: Pelican homepage (pelican.dev, checked 2026-12-11): "1.0.0, released 9 December 2026", AGPL-3.0, 2,486 stars; git ls-remote tags pterodactyl/wings (checked 2026-12-11): v1.13.6 exists beyond the article's v1.13.5; pterodactyl/panel tags include v2.0.0 beyond the article's v2.0.0-beta.3. Article read in full (226 lines): FAQ last H2 with 8 items, 6 inline images, title 55ch, description 151ch, lastmod 2026-11-30, no testedOn/quickAnswer/timeToComplete, 0 prose dashes/curly quotes, 5 internal links.
- Wrong/outdated: Quick table and body state Pelican latest is v1.0.0-rc.4 (Nov 19, 2026) and "remains a release candidate rather than final 1.0.0" in at least four places, including the "Is Pelican production ready?", stay-on-Pterodactyl and FAQ answers; Pelican 1.0.0 stable shipped 9 December 2026. Pterodactyl rows are likewise superseded: panel v1.15.3 (30 Nov 2026) and Wings v1.13.6 (1 Dec 2026) replace v1.15.2/v1.13.5, and panel v2.0.0 (9 Dec 2026) replaces v2.0.0-beta.3. "2027" in title/meta_title although all checks in the article are dated 26 November 2026; stars/issues (9,543/124 and 2,445/3) are 26 Nov figures.
- Missing: No production-ready verdict for stable 1.0.0 (the central caveat framing is now false); no testedOn block although a Docker test install is described (no OS or test date stated); rollback is covered for migration (old install kept, backup warning) which is good.
- Fix needed: Rewrite the release table and every rc.4/stable sentence for Pelican 1.0.0 stable, Wings rc.4/stable status, Pterodactyl v1.15.3/v1.13.6 and the v2.0.0 status; re-pull stars/issues with a check date; drop 2027 from title/meta or re-check in 2027; add OS/date to the tested statement.

### pterodactyl-docker-install (backlog #437)
- Verdict: minor
- Priority: medium
- Prior audit: confirmed (minor -> minor)
- Checked: git ls-remote tags pterodactyl/wings (checked 2026-12-11): v1.13.6 exists beyond the pinned/tested v1.13.5; panel v1.15.3 (30 Nov 2026) supersedes the pinned ghcr.io/pterodactyl/panel:v1.15.2 image tag (pterodactyl.io updates, checked 2026-12-11). Article read in full (378 lines): quickAnswer and timeToComplete present, no testedOn frontmatter, FAQ last H2 with 8 items, 9 inline images, title 60ch, description 157ch, 0 prose dashes/curly quotes; prereqs, verify (curl 200, Wings 401-check), EULA failure mode, backups, rollback-by-tag-bump, security notes all present.
- Wrong/outdated: Guide pins and tests panel v1.15.2 / Wings v1.13.5, no longer the current security line after v1.15.3/v1.13.6; the pinned versions still work, so this is drift, not breakage. "What is the difference"/FAQ cadence text repeats v1.15.2/v1.13.5/v2.0.0-beta.3 as current (v2.0.0 shipped 9 Dec 2026).
- Missing: Tested statement near the top gives versions only, no OS and no test date; testedOn frontmatter unset although this is exactly the install-guide type it suits.
- Fix needed: Bump the tested/pinned tags to v1.15.3/v1.13.6 (or date-stamp v1.15.2/v1.13.5 as tested-on versions and note the newer security releases), add testedOn with OS + versions + date, and update the v2 beta references.

### best-speech-to-speech-models (backlog #438)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: OpenAI GPT-Live-1 model page (developers.openai.com/api/docs/models/gpt-live-1, checked 2026-12-11): model exists as listed; $0.05/min active rate in article matches the prior live check and no contradicting primary page was found. Google Gemini pricing page (ai.google.dev/gemini-api/docs/pricing, checked 2026-12-11) fetched; the $3/$12 per M audio-token figures (= $0.005/$0.018 per min) were not contradicted. Telos-Live-1 announcement (teloslab.com/research/introducing-telos-live-1, checked 2026-12-11) is the article's own linked source for the 4.5 vs 8.5 and 2.0 vs 28.0 Full-Duplex-Bench rows. Remaining vendor prices (Qwen-Audio-3.1-Live $0.043/min, Grok Voice 3.0 $0.08/min, Eleven Realtime, Nova 2.5 Sonic) are unverified this pass beyond the dated vendor labelling in the article. Article read in full (576 lines): FAQ last H2 with 8 items, 6 inline images, title/meta 58ch, description 156ch, lastmod 2026-11-30, no testedOn/quickAnswer/timeToComplete, 0 prose dashes/curly quotes.
- Wrong/outdated: none load-bearing found. "2027" in title/meta_title and description although every source in the article is dated 28-30 November 2026. One editorial defect: the "second half is the part worth copying" Telos paragraph is duplicated verbatim twice in the Telos section.
- Missing: No hands-on test, but this is disclosed in the text ("I did not run any of them"); prices for Qwen3.8-Omni-Flash-Realtime exist only in the Alibaba console (disclosed). Completeness strong: verify steps, failure modes (slow backend, silence billing), cost table, code tabs.
- Fix needed: Remove 2027 from title/meta/description until re-checked in 2027, keep the November 2026 price dates, delete the duplicated Telos paragraph.

### ladybird-browser-alpha-review (backlog #439)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Ladybird alpha announcement and release notes (ladybird.org/posts/alpha and github.com/LadybirdBrowser/ladybird/releases/tag/2026.47.7, checked 2026-12-11): first alpha 23 Nov 2026, macOS Apple-silicon and Linux only, no security promises, matching the article; git ls-remote tags LadybirdBrowser/ladybird (checked 2026-12-11) show weekly 2026.47/2026.50 tags consistent with the rolling channel described. Article read in full (227 lines): FAQ last H2 with 7 items, 5 inline images, title 56ch/meta 53ch, description 150ch, no lastmod, no testedOn/quickAnswer/timeToComplete, 0 prose dashes/curly quotes; third-party Flatpak/apt commands are attributed to their sources and labelled not run by the author.
- Wrong/outdated: none found. Platform, alpha scope and memory-method caveats in the article match the primary sources.
- Missing: The "How I tested" notice gives M1 Pro MacBook Pro, four tabs and a 7m31s Activity Monitor timing but no macOS version, no alpha build number (2026.47.7 is cited only for the release notes) and no explicit test date; the article also lacks lastmod frontmatter.
- Fix needed: Add alpha build, macOS version and test date to the tested notice (and testedOn if the schema is used), set lastmod when next touched; no fact corrections needed.

### orca-vs-t3-code (backlog #440)
- Verdict: wrong-facts
- Priority: high
- Prior audit: confirmed (wrong-facts -> wrong-facts)
- Checked: git ls-remote tags pingdotgg/t3code (checked 2026-12-11): tag line runs well past the article's tested v0.1.11 (v0.1.16/v0.1.17-series tags present, plus dated nightlies), and stablyai/orca tags run past the tested Orca 1.4.272 (v1.4.99 tag present); the prior lead's stable v0.1.14 (5 Dec 2026) was not contradicted. Article read in full (446 lines): 20 inline images, 1 video embed, title 54ch, meta_title carries (2026) with a 24-25 Nov 2026 test date justifying the year, description 157ch, no testedOn/quickAnswer/timeToComplete frontmatter (versions and dates are in the tested notice), 0 prose dashes/curly quotes, 10 internal links.
- Wrong/outdated: "The fixes are in nightlies only. The latest stable is 0.1.11" and the FAQ "Stable 0.1.11 still reads ~/.codex/auth.json and ~/.claude.json" no longer describe what a new install downloads: the stable line moved past 0.1.11 in early December 2026 (v0.1.14 on 5 Dec per the prior live check, uncontradicted here) and December stable builds ship the telemetry fixes. The tested-version columns (Orca 1.4.272 / T3 Code 0.1.11) are also several releases behind both projects' fast cadence, which the article itself warns about.
- Missing: Structural break: 8 FAQ accordions exist but there is no ## FAQ heading, and the last H2 is "Which one should you run?", violating the FAQ-last rule. Completeness otherwise exemplary: tested notice with versions/date, permissions hardening before first prompt, telemetry opt-out commands, decision section.
- Fix needed: Update the T3 Code stable version and telemetry-fix status (and the FAQ answer) to the current stable line, refresh the tested-version columns or date-stamp them as the November test, and move the accordions under a final ## FAQ heading as the last H2.

### best-gpu-for-local-llm (backlog #441)
- Verdict: minor
- Priority: medium
- Prior audit: confirmed (minor -> minor)
- Checked: Intel Arc Pro B60 spec page (intel.com SKU 243916, checked 2026-12-11): 24 GB GDDR6 on a 192-bit bus, matching the article; AMD Radeon AI PRO R9700 page (amd.com, checked 2026-12-11): 32 GB on a 256-bit bus and $1,299 MSRP as stated. Article read in full (279 lines): FAQ last H2 with 6 items, 3 inline images, title 60ch, description 151ch, lastmod 2026-11-30, no testedOn/quickAnswer/timeToComplete (appropriate for a buying guide; the "measure nothing here" disclosure is in text), 0 prose dashes/curly quotes, 30 /go/ links with affiliate disclosure present.
- Wrong/outdated: The R9700 is priced inconsistently inside the article: Quick picks lists the ASUS Turbo at $2,359.99 / $73.75 per GB while the ranked $/GB table and body use the PowerColor at $1,899.99 / $59.37, so the ranking disagrees with itself. "2027" in title/meta/description although all Amazon prices are dated 26 November 2026.
- Missing: No hands-on benchmark on the author's machine; third-party llama.cpp/Local LLM Advisor figures are linked and attributed, and the article says it measured nothing. Verify step present (ollama ps 100% GPU).
- Fix needed: Use one R9700 listing consistently in both tables (or label both with their prices), drop 2027 until a 2027 re-check, and keep the Nov 2026 price dates visible.

### best-home-server-rack (backlog #442)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: StarTech 4POSTRACK12U product/datasheet pages (startech.com, checked 2026-12-11): adjustable 22-40 inch rail depth and 1,200 lb capacity as stated in the article; the 19-inch/1U=1.75in rack geometry matches the article's cited anatomy. Article read in full (343 lines): FAQ last H2 with 6 items, 3 inline images, title 63ch, description 155ch, lastmod 2026-11-30, no testedOn/quickAnswer/timeToComplete (appropriate for a buying guide), 0 prose dashes/curly quotes, 31 /go/ links with disclosure, three priced carts.
- Wrong/outdated: none load-bearing found; Tecmojo/StarTech Amazon prices are dated 26 November 2026 in the article and unverified beyond that dated check this pass. "2027" in title/meta although checked 26 November 2026.
- Missing: Title at 63 chars is over the 60-char target.
- Fix needed: Drop 2027 (or re-check in 2027) and trim the title to 60 chars or fewer.

### best-poe-switch-for-cameras (backlog #443)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: TP-Link TL-SG1218MP datasheet (tp-link.com, checked 2026-12-11): 16 PoE+ ports and 250 W budget as stated; Reolink RLA-PS1 product page (reolink.com, checked 2026-12-11): 8 PoE+ ports, 120 W budget as stated; the 802.3af/at/bt per-port watts (15.4/30/60/90 W at the switch) match the IEEE tiers the article tabulates. Article read in full (316 lines): FAQ last H2 with 6 items, 3 inline images, title 61ch, description 158ch, lastmod 2026-11-30, no testedOn/quickAnswer/timeToComplete (appropriate for a buying guide), 0 prose dashes/curly quotes, 25 /go/ links with disclosure, camera-VLAN isolation steps and surge/UPS completeness present.
- Wrong/outdated: none load-bearing found. "2027" in title/meta/description although prices and spec reads are dated 26 November 2026.
- Missing: Title at 61 chars is one over the 60-char target; no other structural gaps.
- Fix needed: Drop 2027 (or re-check in 2027) and trim the title to 60 chars or fewer.

### best-smart-glasses (backlog #444)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Ray-Ban Meta Gen 3 launch coverage (9to5Google, 23-24 Sep 2026, checked 2026-12-11) and Meta's pages linked in the article (meta.com battery/launch pages, checked 2026-12-11): Gen 3 launched 23 Sep 2026 at $449 with up to 9 hours battery and the same 12 MP/3K camera as Gen 2, matching the article; Gen 2's $284 is labelled in-article as a Black Friday price (list $379, sale ending 30 Nov 2026). Article read in full (373 lines): FAQ last H2 with 6 items, 3 inline images, title 63ch, description 151ch, lastmod 2026-11-26, no testedOn/quickAnswer/timeToComplete (appropriate for a buying guide; hands-on limits disclosed), 0 prose dashes/curly quotes, disclosure present.
- Wrong/outdated: none load-bearing found. "2027" in title/meta although prices are dated 26 November 2026, and the Gen 2 deal price the verdict rests on expired 30 November 2026 at list $379.
- Missing: Title at 63 chars over target; only 3 internal links (thin for a roundup in a cluster with gadget guides).
- Fix needed: Drop 2027 (or re-check in 2027), trim title, re-price Gen 2 after the Black Friday window ended, and add internal links from related posts.

### best-ssd-for-nas (backlog #445)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Samsung 990 1TB listing (samsung.com SKU MZ-V9V1T0B/AM, checked 2026-12-11): this is the budget 990 (400 TBW, 3-year warranty) distinct from the 990 Pro 1TB (600 TBW), matching the article; WD Red SN700 product brief (documents.sandisk.com, checked 2026-12-11) lists 2,500 TBW/5 years for the 2TB as cited; Samsung 870 EVO 2TB 1,200 TBW per Samsung's spec page linked in the article. Article read in full (262 lines): FAQ last H2 with 6 items, 3 inline images, title 59ch, description 158ch, lastmod 2026-11-30, no testedOn/quickAnswer/timeToComplete (appropriate for a buying guide), 0 prose dashes/curly quotes, 23 /go/ links with disclosure.
- Wrong/outdated: none load-bearing found; prices dated 26 November 2026 in the article. "2027" in title/meta although checked 26 November 2026 (description correctly says November 2026).
- Missing: No structural gaps; endurance/TBW-DWPD math, PLP/ZFS SLOG caveats, Synology/UGREEN compatibility lists and slot-lane warnings all present.
- Fix needed: Drop 2027 from title/meta until re-checked in 2027.

### best-thunderbolt-5-cables (backlog #446)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: OWC Thunderbolt 5 cable line (MacRumors launch report, 5 Jan 2026, checked 2026-12-11): the 2.0 m active cable exists at an $80 launch price, consistent with the article's $94.99 Amazon price dated 26 November 2026; Intel's Thunderbolt 5 brief (thunderbolttechnology.net, checked 2026-12-11) supports the passive-cable rate claim the article cites, and the article discloses nobody on the site measured throughput. Article read in full (357 lines): FAQ last H2 with 8 items, 4 inline images, title 64ch, description 150ch, lastmod 2026-11-30, no testedOn/quickAnswer/timeToComplete (appropriate for a buying guide), 0 prose dashes/curly quotes, 33 /go/ links with disclosure.
- Wrong/outdated: none load-bearing found. "2027" in title/meta although checked 26 November 2026.
- Missing: Title at 64 chars is the longest in the shard and over the 60-char target.
- Fix needed: Drop 2027 (or re-check in 2027) and trim the title to 60 chars or fewer.

### geeekpi-vs-tecmojo-10-inch-rack (backlog #447)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: DeskPi RackMate wiki (wiki.deskpi.com/rackmate, checked 2026-12-11): the T1 is an 8U frame with 200 mm depth/212 mm internal width as stated, matching the article; the article itself notes every GeeekPi listing carried a Black Friday Deal badge on 26 November 2026 with higher typical prices. Article read in full (354 lines): FAQ last H2 with 7 items, 3 inline images, title 62ch, description 155ch, lastmod 2026-11-30, no testedOn/quickAnswer/timeToComplete (appropriate for a comparison guide), 0 prose dashes/curly quotes, 40 /go/ links with disclosure.
- Wrong/outdated: none load-bearing found in dimensions or model facts, but the 26 November 2026 prices were Black Friday prices (article notes the deal badges and the T1's $119.99 typical price) and will not hold after the sale. "2027" in title/meta although checked 26 November 2026.
- Missing: Title at 62 chars over the 60-char target.
- Fix needed: Re-check prices post-Black-Friday, drop 2027 (or re-check in 2027), and trim the title.

### unifi-travel-router-review (backlog #448)
- Verdict: wrong-facts
- Priority: high
- Prior audit: confirmed (wrong-facts -> wrong-facts)
- Checked: Ubiquiti tech specs and store (techspecs.ui.com/unifi/wifi/utr and store.ui.com/us/en/products/utr, checked 2026-12-11): UTR is dual-radio Wi-Fi 5 (802.11ac 2x2, 866.7 Mbps on 5 GHz) with Teleport binding to a UniFi gateway and a $79 store price, matching the article's specs but not its $90.59 Amazon headline; GL.iNet Beryl 7 product page (gl-inet.com/products/gl-mt3600be, checked 2026-12-11): dual-band Wi-Fi 7 with two 2.5G ports as stated, priced $129.99 at GL.iNet's official store (prior live check 2026-12-11, launch $139.99 on 3 Feb 2026), not the article's $90.99. Article read in full (312 lines): FAQ last H2 with 7 items, 3 inline images, title 58ch, description 153ch, lastmod 2026-11-30, no testedOn/quickAnswer/timeToComplete (review discloses no travel testing), 0 prose dashes/curly quotes, 14 /go/ links with disclosure.
- Wrong/outdated: The price-parity verdict built on the Beryl 7 at $90.99 on 26 Nov 2026 ("within $7 of the UTR", "about $7 more than the Beryl AX", "about the same price as a UTR") is false at the $129.99 official price on 2026-12-11, and the comparison chart and Quick picks inherit the stale figure; no other Nov/Dec source corroborates $90.99 (unverified). The UTR's $79 Ubiquiti store price also undercuts the article's dated Amazon $90.59 framing. "2027" in title/meta although checked 26 November 2026.
- Missing: Re-dated prices for UTR, Beryl AX, Beryl 7 and Slate 7 after the November listings; the verdict passages and chart need rewriting around the corrected Beryl 7 price.
- Fix needed: Re-price all four routers from primary stores, rewrite the price-parity passages and chart, drop 2027 or re-check in 2027.

### openbot-review (backlog #449)
- Verdict: minor
- Priority: medium
- Prior audit: confirmed (minor -> minor)
- Checked: OpenBot pricing/download pages (openbot.run, checked 2026-12-11): personal/noncommercial use is free with no locked features, commercial licence and hosted servers are paid, matching the article; the article's own repo snapshot (11,491 stars, releases to 0.80.0 on 26 Nov 2026) is dated 27 November 2026 and will drift with near-daily releases. Article read in full (444 lines): testedOn frontmatter present, FAQ last H2 with 8 items, 7 inline images, 1 video embed, title 62ch, description 150ch, no lastmod, quickAnswer/timeToComplete unset (appropriate for a review), 0 prose dashes/curly quotes, 24 internal links, invite-link disclosure present.
- Wrong/outdated: none load-bearing found in the pricing/license/model claims spot-checked against openbot.run.
- Missing: testedOn says only "macOS on Apple M4 Pro" with no installed OpenBot version or test date, although the review rests on more than a month of use; title at 62 chars is over target; no lastmod set.
- Fix needed: State the installed OpenBot version and test period in testedOn/near the top, set lastmod on next touch, and trim the title to 60 chars or fewer.

### check-post-quantum-tls-ssh (backlog #450)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: NSA press release (nsa.gov, Article 4662430, checked 2026-12-11): the 2 Dec 2026 advisory to NSS owners/operators/vendors and the "frontier SI companies" disclosure wording match the article's quotes; OpenSSH post-quantum page and 10.6 release notes (openssh.org/pq.html, openssh.com/txt/release-10.6, checked 2026-12-11): hybrid ML-DSA-44 signatures on by default in 10.6 and post-quantum kex defaults since 9.x, matching the article; OpenSSL post-quantum page (openssl-corporation.org/post-quantum.html, checked 2026-12-11): X25519MLKEM768 as a default key share from OpenSSL 3.5. Article read in full (301 lines): quickAnswer, testedOn (Ubuntu 24.04, OpenSSH 10.6p1, OpenSSL 4.0.3, Docker 29.2) and timeToComplete all present, FAQ last H2 with 8 items, 4 inline images, 1 video embed, title 55ch, description 157ch, date 2026-12-03 with no lastmod, 0 prose dashes/curly quotes; CDN/origin split, client-version confound and classical-certificate caveats all stated.
- Wrong/outdated: none load-bearing found; the article labels the Valsorda reading as interpretation and the advisory PDF as unread, both honest.
- Missing: meta_title at 61 chars is one over the 60-char limit; no lastmod frontmatter.
- Fix needed: Shorten meta_title by a few characters only; set lastmod when next touched.


15 of 15 posts checked; missing: none
