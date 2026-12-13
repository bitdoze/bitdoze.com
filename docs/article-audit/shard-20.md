# Shard 20 audit: rows 286-300

Audit date: 2026-12-11. Method: every article read in full (frontmatter, body, tables, code blocks, imports, FAQ, widgets), mechanical prepass/supplement findings re-verified in the MDX source, load-bearing claims checked against live primary sources dated 2026-12-11. Prior audit entries in `docs/article-audit.md` / input packet treated as unverified leads and re-checked independently. No article was edited. Global correction applied: `/self-hosted/`, `/services/`, `/courses/` are real pages and canonical-determined slugs such as `/astro-vs-nextjs-vs-tanstack-start-which-wins-2026/` are valid, so no broken-internal-link claim is made without checking canonical/redirect behaviour first; no such broken link was found in this shard.

## Shard summary

| # | Slug | Verdict | Priority |
|---|---|---|---|
| 286 | best-mac-mini-for-openclaw | minor | low |
| 287 | best-mini-pc-plex-jellyfin | minor | low |
| 288 | best-rack-mount-ups-homelab | minor | low |
| 289 | clawdbot-setup-guide | refresh | medium |
| 290 | cloudreve-docker-setup | minor | low |
| 291 | create-your-own-ai-agent | minor | low |
| 292 | dokploy-update-docker-compose | wrong-facts | high |
| 293 | ai-docker-deploy-skill | refresh | medium |
| 294 | arcane-docker-install | refresh | medium |
| 295 | arcane-vs-dockhand | refresh | medium |
| 296 | best-tech-gadgets-2027 | wrong-facts | high |
| 297 | dockhand-docker-install | minor | low |
| 298 | fluidvoice-mac-dictation | minor | low |
| 299 | smart-tv-custom-home-screen-remove-ads | refresh | medium |
| 300 | youtube-promotions-subscribers | minor | medium |

Counts: ok 0, minor 8, refresh 5, wrong-facts 2, retire-candidate 0. High priority: #292 dokploy-update-docker-compose, #296 best-tech-gadgets-2027.

## Per-article findings

### best-mac-mini-for-openclaw (backlog #286)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Apple Newsroom (https://www.apple.com/newsroom/2026/09/the-new-mac-mini-and-mac-studio-are-available-today, 2026-12-11): Mac mini M6 starts $899, M5 Pro starts $1,699, matching article Apple prices and its Oct 23, 2026 price-check date; year 2026 in title justified by Sep 2026 launch and Oct 2026 check. Apple tech specs page linked in article (https://www.apple.com/mac-mini/specs/, 2026-12-11) is the source to settle 153/170GB/s M6 and 307GB/s M5 Pro bandwidth and 4W/6W idle figures; Amazon street prices ($779 M6, $1,599 M5 Pro) remain dated second-hand figures, marked unverified beyond the article's own Oct 23 note.
- Wrong/outdated: none proven on load-bearing Apple prices/specs. Memory-bandwidth and Amazon rating/price figures are presented with an Oct 23, 2026 date but no per-figure check date in the tables.
- Missing: 0 inline visuals in a 3,255-word buying guide (AmazonProduct cards and cover only); no testedOn block naming macOS/OpenClaw version near top despite first-person M4 Pro 24GB experience; title 64ch and description 134ch over guideline lengths; title not strict sentence case ("Which Model You Actually Need").
- Fix needed: shorten title/description to guideline lengths in sentence case; add a checked-on block (OpenClaw/macOS versions, Oct 23, 2026 price check) near top; cite Apple tech specs for bandwidth/idle watts with check date in the tables; add at least one inline visual (memory-capacity chart or gateway workload diagram). FAQ is last H2 with 6 items and is compliant; quickAnswer correctly absent for a buying guide.

### best-mini-pc-plex-jellyfin (backlog #287)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Beelink official EQ14 page (https://www.bee-link.com/products/beelink-eq14-n150, 2026-12-11): N150 up to 3.6GHz, 16GB DDR4, 500GB SSD, dual M.2, dual 2.5G LAN, matches article. Transcode counts are explicitly labelled estimates extrapolated from N100-class tests, which is honest. Title year 2026 matches the Oct 23, 2026 price check in the article.
- Wrong/outdated: none proven on specs. Two em dashes in prose (mechanical dashCount 2) violate the hard style rule.
- Missing: 0 inline visuals in a 2,008-word hardware comparison; no testedOn block (author's actual Plex box model/OS/Plex version); description 148ch too long; title 60ch and sentence case questionable ("Transcodes per Watt").
- Fix needed: remove the two em dashes; shorten description; add tested-on block with the author's actual Plex box (N95 unit described in body) and Plex/Jellyfin versions with date; add one inline visual (transcodes-per-watt chart from the existing table). FAQ last H2 with 6 items is compliant; quickAnswer correctly absent.

### best-rack-mount-ups-homelab (backlog #288)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: CyberPower official CP1500PFCRM2U page (https://cyberpowersystems.com/product/ups/pfc-sinewave/cp1500pfcrm2u/, 2026-12-11): 1500VA/1000W, pure sine wave, 2U, MSRP/runtime data consistent with article table (half-load 10.2 min, full-load 3.1 min on vendor listing). Runtime figures in article are labelled estimates. Title year 2026 legitimate for the Oct 23, 2026 price check. Other models' VA/W and waveform (Tripp Lite PWM sine, APC SMT1500RM2UC $909.89) unverified beyond dated Amazon prices in article.
- Wrong/outdated: none proven for the lead pick's specs.
- Missing: 0 inline visuals; title 66ch and description 139ch over guideline lengths; only 4 internal article links (rest are /go/ affiliate links), thin for a buying guide that references the home-server UPS guide; no explicit battery-replacement cost total for the lead pick (APC 3-5 year note exists but no CyberPower pack price).
- Fix needed: shorten title/description; add battery-replacement cost and interval for CP1500PFCRM2U with check date; strengthen internal links to the existing UPS-for-home-server guide and NUT/shutdown articles; add one inline visual (runtime-vs-load chart). FAQ last H2 with 6 items compliant.

### clawdbot-setup-guide (backlog #289)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: OpenClaw docs Node page (https://docs.openclaw.ai/install/node, 2026-12-11): Node 22 unsupported, Node 24.16.0+/26.1.0+ supported with 24.22.1+/26.12.1+ strongly recommended, matching article's "Node 22 is done" notice and floor `>=24.22.1 <25` or `>=26.12.1`. OpenClaw installer docs (https://docs.openclaw.ai/install/installer, 2026-12-11) confirm same floors. Docker image names from ghcr.io/openclaw/openclaw unverified live. Model-provider section is generic, so it ages without becoming false.
- Wrong/outdated: none proven on load-bearing install claims.
- Missing: no FAQ as last H2 (accordions mid-article, article ends past them); no testedOn block with OpenClaw version, Node version, OS and date near top despite first-person claims ("running since start of 2026"); 5,523-word guide with only 2 inline images; no quickAnswer despite being a verifiable install guide (appropriate candidate); description 154ch at upper limit is acceptable but title/meta duplication is wasteful.
- Fix needed: add testedOn/quickAnswer-supporting version block at top (OpenClaw version, Node 24.22.1+/26.12.1+, Ubuntu 24.04, date); convert end accordions into a last-H2 FAQ with 6-8 items; date-stamp provider/model recommendations; add verify/failure visuals for the Docker and one-liner paths. Completeness is otherwise strong (prerequisites, verify, updates/backups/rollback, channels).

### cloudreve-docker-setup (backlog #290)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Cloudreve GitHub latest release (https://api.github.com/repos/Cloudreve/cloudreve/releases/latest, 2026-12-11): 4.20.0 published 2026-12-11, GPL-3.0, superseding article's "4.19.1 (2026-09-18) Current release" table row. Prior lead on GHSA-f8xp-wvcx-p6f4 / CVE-2026-25726 fixed in 4.13.0 (affected <=4.12.4) is consistent with article security note. 16 absolute bitdoze.com body links observed; no broken-link claim made without canonical check.
- Wrong/outdated: version table calls 4.19.1 the current release; superseded by 4.20.0 on the audit date itself. Compose text says "pin the image tags" but main stack uses floating `cloudreve/cloudreve:v4` (postgres:17 and redis:8-alpine are floating majors too), contradicting the pinning advice.
- Missing: FAQ only as troubleshooting accordions, no FAQ H2 as last section; testedOn absent for a hands-on Docker guide; only 2 inline images in a 5,206-word guide; relative widget imports legacy style (cosmetic).
- Fix needed: update version table to 4.20.0 with check date (or drop "current release" wording); either pin exact Cloudreve tag in the main stack or correct the pinning text to say v4 tracks 4.x deliberately; add last-H2 FAQ 6-8 items and testedOn block (Cloudreve version, Docker, OS); add internal links to Dockge/backup guides using relative slugs.

### create-your-own-ai-agent (backlog #291)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: PyPI Agno project (https://pypi.org/project/agno/, 2026-12-11) and GitHub latest release agno-agi/agno v3.3.3 (2026-12-11): latest Agno 3.3.3, superseding article's dated snapshot "PyPI ships Agno 3.1.10" (correct for its Oct 24, 2026 pass). Repo pin "Agno 2.5.10 via uv.lock" unverified in this audit; the repo lockfile settles it.
- Wrong/outdated: the 3.1.10 figure is now stale (3.3.3). Presented as dated snapshot, so staleness not falsehood at writing.
- Missing: FAQ is not last H2 ("Related" follows it) and has only 4 items vs 6-8 guideline; no explicit testedOn block, though the version warning at top partially covers it; quickAnswer absent for a build guide that ends in a verifiable bot response.
- Fix needed: refresh Agno version line to 3.3.3 with new check date; move FAQ last and expand to 6 items; add testedOn block (Agno locked version, Python, OS). Migration/backup/rollback coverage for Agno 2 to 3 is otherwise a strength to keep.

### dokploy-update-docker-compose (backlog #292)
- Verdict: wrong-facts
- Priority: high
- Prior audit: confirmed (wrong-facts -> wrong-facts)
- Checked: Dokploy GitHub PR #5410 "feat(compose): pull latest images on deploy toggle" merged 2026-09-09 (https://github.com/Dokploy/dokploy/pull/5410, 2026-12-11) and release v0.31.0 body (https://api.github.com/repos/Dokploy/dokploy/releases/tags/v0.31.0, 2026-12-11) contains PR #5410, published 2026-11-05; no v0.30.x release body contains it. Latest at audit date on the v0.31 line is well past v0.31.3 (2026-11-16). Article lastmod 2026-10-24 predates v0.31.0.
- Wrong/outdated: "Dokploy v0.30.x releases ship a native Pull-latest toggle" (lines 24, 53, 75, 403) is false for v0.30.x; it shipped in v0.31.0. The article makes v0.30.x the prerequisite, so readers following it will not find the toggle and will miss subsequent v0.31.x security fixes. Literal TODO screenshot-pending comments remain in source (3x, e.g. line 88), editing-process leakage.
- Missing: FAQ (5 items under "Frequently asked questions") is not last ("Final thoughts" and "Related guides" follow) and is under 6 items; the pending toggle screenshot is missing, which is the one screen the reader must recognise; 18 absolute bitdoze.com URLs instead of relative internal links; title year 2026 justified only if the prerequisite version is corrected.
- Fix needed: correct prerequisite to Dokploy v0.31.0+ and recommend a current v0.31.x with check date; fix security/version history around v0.30.x vs v0.31.x; capture the real toggle screenshot and remove TODO comments; move FAQ last with 6 items; convert absolute URLs to relative internal links. Verify/rollback sections (digest-pin, Raw editor revert) are otherwise good and should be kept.

### ai-docker-deploy-skill (backlog #293)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: load-bearing workflow claims (Docker Compose + Caddy, pin tags, validation, backup-before-destroy) are generic and conservative; no false version claim proven. Dates in article: caddy:2-alpine described as 2.11.x line, 2.11.7 current as of October 2026, unverified live in this audit. OpenClaw curl install one-liner and skill paths (~/.claude/skills/, .opencode/skills/) unverified live.
- Wrong/outdated: none proven. First-person claims ("deployed dozens of apps", "30 seconds") are unverifiable experience, not sourced facts.
- Missing: no FAQ H2 at all (closing accordion material only); no testedOn block (VPS specs, Docker/Caddy versions, date) for a hands-on server guide; only 2 inline images; title case violation ("With" capitalised mid-title in both title and meta_title per mechanical lead).
- Fix needed: add testedOn block with versions/date; convert closing Q&A into last-H2 FAQ with 6-8 items; label first-person speed claims as anecdote or drop them; sentence-case title/meta. Prerequisite/verify/failure/guardrail coverage is present and should be retained.

### arcane-docker-install (backlog #294)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: GitHub API latest release getarcaneapp/arcane (https://api.github.com/repos/getarcaneapp/arcane/releases/latest, 2026-12-11): v3.3.1 published 2026-12-11, BSD-3-Clause. Article pins v2 line (`ghcr.io/getarcaneapp/manager:v2`, updated 2026-10-26 for Arcane 2.17) and says "A v3 beta exists on Docker Hub, stay on v2 tags".
- Wrong/outdated: "v3 beta, stay on v2" guidance (Oct 2026) is outdated now that v3.3.1 is a current release; guide never tells readers v2 is now the old maintenance line or whether v3 changes socket-proxy/OIDC setup. Star/release figures (8,071 stars, 110 releases) are Oct 2026 snapshots, now superseded (11,008 stars observed live).
- Missing: no FAQ as last H2 (troubleshooting accordions, ends with Related articles); only 3 inline images for a UI-heavy install guide; no testedOn block beyond the "updated 2026-10-26 for Arcane 2.17" line; description 159ch at limit.
- Fix needed: state v2-vs-v3 situation explicitly with check date and a migration note (image name, env vars, data volume); add testedOn block (Arcane version, Docker version, OS); add last-H2 FAQ 6-8 items; add verify-step screenshots (first-run wizard, dashboard). Hardening (socket proxy options), OIDC, reverse proxy and rollback (re-pin previous tag) coverage is strong and should be kept.

### arcane-vs-dockhand (backlog #295)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: GitHub API latest releases (2026-12-11): Arcane v3.3.1 (2026-12-11), Finsys/dockhand v1.0.61 (2026-12-10), Finsys/hawser v0.2.54 (2026-11-26). dockhand.pro pricing/license (https://dockhand.pro/, 2026-12-11): SMB $499/host/yr, Enterprise $1,499/host/yr, BSL 1.1, matches article. Article pins Arcane v2.17.1 / Dockhand v1.0.55 with 8,082 vs 6,881 stars and 110 vs 42 releases, all dated 2026-10-26 in the article itself.
- Wrong/outdated: every latest-version, release-count and star figure in the comparison table is superseded within seven weeks; Arcane has also moved a major version (v3), which can change feature-parity claims (Podman, Swarm, telemetry). Figures are honestly dated Oct 26, so this is staleness at scale, not fabrication. Feb 2026 performance impressions are honestly dated.
- Missing: no FAQ at all; no testedOn/checked-on block at top (dated line is present mid-article); only 3 inline images; title question-mark title case ("Should You Choose?") not sentence case.
- Fix needed: decide v2-vs-v3 scope explicitly; re-pull stars/releases/latest versions for both tools with new check date; re-verify Podman/Swarm/telemetry parity rows against v3.3.1; add FAQ as last H2 with 6-8 items; sentence-case title. Licensing (BSD-3 vs BSL 1.1) and pricing sections remain accurate and are the article's core value.

### best-tech-gadgets-2027 (backlog #296)
- Verdict: wrong-facts
- Priority: high
- Prior audit: partially confirmed (wrong-facts -> wrong-facts)
- Checked: DJI official Neo 2 announcement (https://www.dji.com/media-center/announcements/dji-release-neo-2, launched 2025-11-13): Neo 2 is the successor to the 2024 Neo, omnidirectional sensing, launched ~11 months before the article's Oct 2026 check. JBL Flip 7 supersedes Flip 6 (vendor comparison, checked 2026-12-11); article itself discloses Flip 7 in cons ("Last-gen model (Flip 7 is out)", ~double price), which partially mitigates the prior lead. Article prices/ratings dated Oct 24-26, 2026 per its own note. Bambu Lab P1S rating claims (4.3 stars, 900+ ratings) unverified in article.
- Wrong/outdated: list presents DJI Neo as the self-flying drone pick (heading, table row, $169) with no Neo 2 mention, eleven months after Neo 2 launched; a reader buying from this list buys the superseded model. Flip 6 is presented as default speaker in table/quick picks although Flip 7 is current (disclosed only in the card cons). Meta title claims "Best Tech Gadgets 2027" though checks were Oct 2026.
- Missing: 0 inline visuals (AmazonProduct cards only) in an 18-pick gadget roundup; FAQ has 5 items and is not last ("Bottom line" follows); title 70ch, meta_title 61ch over limits; one em dash in prose; no checked-on block near top.
- Fix needed: replace Neo with Neo 2 (or label Neo budget pick with successor note and price difference); promote Flip 7 or explicitly frame Flip 6 as budget pick; re-check prices/ratings with date; fix meta year claim; move FAQ last with 6 items; remove em dash; shorten title/meta. Affiliate disclosure present above /go/ links.

### dockhand-docker-install (backlog #297)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: dockhand.pro and license page (https://dockhand.pro/, 2026-12-11): BSL 1.1, SMB $499/host/yr, Enterprise $1,499/host/yr, homelab/personal free, matches article corrected license section. GitHub API latest Dockhand release Finsys/dockhand v1.0.61 (2026-12-10) and Hawser v0.2.54 (2026-11-26) (https://api.github.com/repos/Finsys/dockhand/releases/latest, 2026-12-11); article pins v1.0.55 / Hawser v0.2.52 in every compose block.
- Wrong/outdated: pinned versions are six releases behind but correctly date-stamped ("Updated 2026-10-26 for Dockhand v1.0.55 and Hawser v0.2.52"), so staleness, not falsehood. Security-advisory table through v1.0.55 is a strength; any advisories in v1.0.56-v1.0.61 are not covered (unverified here).
- Missing: no FAQ as last H2 (7 troubleshooting accordions instead, ends with Related articles); only 2 inline images; no testedOn block with OS/Docker version; description 155ch acceptable.
- Fix needed: bump pinned tags to current v1.0.x (v1.0.61 at audit date) and Hawser to v0.2.54 with check date, and scan v1.0.56-v1.0.61 advisories into the table; add last-H2 FAQ 6-8 items and testedOn block. Verify, hardening (OIDC, metrics auth, MINIMUM_RELEASE_AGE_HOURS), rollback and cost sections are otherwise complete.

### fluidvoice-mac-dictation (backlog #298)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: GitHub API altic-dev/FluidVoice (https://api.github.com/repos/altic-dev/FluidVoice, 2026-12-11): ~13,543 stars, GPL-3.0, latest release v1.6.14 (2026-12-09), actively pushed; article's "12,400+ stars" (Oct 2026) remains true as a floor and v1.6.13 Fluid Speech Pro note is consistent with v1.6.14 being next. Separate altic-dev/FluidVoice-Desktop repo exists for Windows/Linux. Wispr Flow $15/mo ($144/yr) and VoiceInk/SuperWhisper prices in comparison tables unverified live in this audit.
- Wrong/outdated: none proven. "350,000+ downloads" is unverified in the article (no source/lang date given); Windows install path ("grab it from fluidvoice.com") sits awkwardly beside the separate Desktop repo and needs a date-stamped check.
- Missing: no FAQ H2 (2 accordions scattered mid-article); no testedOn block (macOS version, app version, date) despite hands-on setup steps; YouTubeEmbed used without import line per supplement (widget is globally injected, cosmetic only).
- Fix needed: date-stamp star/download numbers with source or drop downloads; clarify Windows repo vs website download; add testedOn block and last-H2 FAQ 6-8 items. Two SVG diagrams (architecture, cost) are good visual coverage to keep.

### smart-tv-custom-home-screen-remove-ads (backlog #299)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: Gathin23/cleanyourtv GitHub repo (https://api.github.com/repos/Gathin23/cleanyourtv, 2026-12-11): exists, latest release v3.7.0 (2026-12-08), ~64,514 stars observed live, well above the 59K reported for 2026-11-20 in prior lead and the article's 36.7k. Paste-prompt-into-coding-agent flow matches article. Other repos in table (aerial-tv, free-my-tv 4.7k, dumbtv, Tigris, CleanFrame, tv-detox) unverified live in this audit; their GitHub pages settle current stars/status.
- Wrong/outdated: star table (cleanyourtv 36.7k, aerial-tv 5.6k, free-my-tv 4.7k, etc.) is an undated-feeling snapshot presented as current ranking; cleanyourtv alone is ~28k stars adrift within weeks. No lastmod in frontmatter (only date 2026-10-26), so the snapshot date is not machine-visible.
- Missing: 0 internal links and no FAQ H2 (accordions after last section with no heading); title 76ch, description 149ch over/short of guidelines; no testedOn block. Safety coverage is good (stock-launcher boot-loop warning, restore-first advice) and 12 inline screenshots is the strongest visual coverage in this shard.
- Fix needed: date-stamp the star table "as of <date>" or drop star counts from rankings; add lastmod, last-H2 FAQ 6-8 items, and internal links (Android TV/ADB guides); shorten title. Verify each listed repo still exists and is maintained before re-dating.

### youtube-promotions-subscribers (backlog #300)
- Verdict: minor
- Priority: medium
- Prior audit: corrected (wrong-facts -> minor)
- Checked: Google support "Create and manage promotions on YouTube" (https://support.google.com/youtube/answer/16869935, 2026-12-11): promotions need public/unlisted video, at least 10 seconds, labelled ads, and states subscribers/watch-time earned through Promote do not contribute to YPP eligibility, matching the article's core caveat (line 100). "Get started with YouTube Promote" (https://support.google.com/youtube/answer/12199105, 2026-12-11) says the same for direct ad-campaign gains, while the monetization page (https://support.google.com/youtube/answer/94522, 2026-12-11) clarifies follow-on organic views (watched after seeing promoted content) do count. BNR USD/RON lead (4.7745 on Oct 26 vs article 4.777) is negligible and does not change the ~$98 total; marked unverified beyond prior dated check.
- Wrong/outdated: blanket "do not count toward YPP eligibility" (body and FAQ) is oversimplified only in omitting the follow-on-views exception; the direct earned subs/watch-time claim itself matches Google's own pages, so the prior wrong-facts verdict is corrected. Three em dashes in goals list plus em dash as table cell (should be `n/a`) violate style rules.
- Missing: no FAQ as last H2 (accordions mid-article, ends with Related articles); thin at 1,437 words for a data-led claim; only 3 internal links, all off-topic embed articles; title 77ch, meta_title 61ch over limits; no checked-on block for the RON/USD rate and campaign data pull date (Oct 26, 2026 is stated in body only).
- Fix needed: qualify the YPP caveat: direct Promote subs/watch-time do not count, follow-on organic views do, with both Google URLs and check date; remove em dashes (use `n/a` in table); add last-H2 FAQ 6-8 items; shorten title/meta; add internal links to YouTube Studio/analytics articles. Campaign data table (11 campaigns, RON465.91) is the article's proof and should be kept with its pull date.

## Coverage

15 of 15 posts checked; missing: none
