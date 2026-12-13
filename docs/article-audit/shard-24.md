# Shard 24 audit (rows 346-360)

Live checks dated 2026-12-11.

## Shard summary

| Backlog # | Slug | Verdict | Priority |
|---|---|---|---|
| 346 | `oh-my-fish-install-themes-plugins` | minor | low |
| 347 | `self-hosted-apps-cloudflare-workers` | refresh | medium |
| 348 | `stop-wasting-time-free-ai-tools` | minor | low |
| 349 | `best-cameras-frigate-home-assistant` | minor | low |
| 350 | `best-poe-doorbell-home-assistant` | minor | low |
| 351 | `best-zigbee-sensors-home-assistant` | minor | low |
| 352 | `ugreen-vs-synology` | minor | low |
| 353 | `create-a-sticky-block-in-gutenberg` | minor | medium |
| 354 | `modern-web-guidance-legacy-scan` | refresh | medium |
| 355 | `rex-use-cases` | minor | low |
| 356 | `superlogical-rex` | minor | low |
| 357 | `deindexed-in-bing-and-duckduckgo-now-what` | minor | low |
| 358 | `digitalocean-vs-vultr-vs-hetzner` | minor | low |
| 359 | `export-wordpress-post-urls-titles` | minor | medium |
| 360 | `hetzner-oracle-arm-performance` | minor | low |

Counts: ok 0, minor 13, refresh 2, wrong-facts 0, retire-candidate 0 (total 15). High priority: none. Note: row 358 was `wrong-facts`/high in the prior audit; live Vultr API data contradicts that lead (see its block), so it drops to minor/low.

## Per-article findings

### oh-my-fish-install-themes-plugins (backlog #346)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: OMF v8 released 2026-04-06 with Fish v4+ compatibility vs https://github.com/oh-my-fish/oh-my-fish/releases (2026-12-11); article's install/verify/rollback flow (`omf version`, `omf doctor`, `omf destroy`) and 2026-09-30 maintenance notes are internally consistent. Fish 4.9.3 date (2026-09-08) not re-verified against the fish-shell release list in this pass: unverified.
- Wrong/outdated: none found in load-bearing claims. Title/meta carry (2026) and it is justified by the April 2026 v8 release and the dated in-article maintenance notice.
- Missing: FAQ has 4 items and is not the last H2 ("Related guides" follows it); no tested-on block (Fish/OMF versions, OS, date) for a hands-on install guide, and no quickAnswer/timeToComplete despite a verifiable terminal result; title and meta_title are title case, not sentence case. 1 inline image only. No prose dashes or curly quotes; title 56, meta 46, description 152 chars are within limits.
- Fix needed: add a tested-on line (Fish version, OMF 8.x, OS, tested November 2026), expand FAQ to 6-8 and move it last, sentence-case both titles.

### self-hosted-apps-cloudflare-workers (backlog #347)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: 64 `###` app entries counted in file (file title now reads "64 Self-Hosted Apps...", not the packet's "31..."); Cloudflare Workers free tier 100,000 requests/day, D1 5 GB, KV 1 GB, R2 10 GB vs https://developers.cloudflare.com/workers/platform/pricing/ and https://www.cloudflare.com/plans/developer-platform/ (2026-12-11), matching the article. Individual app star counts and license labels not re-verified per app: unverified.
- Wrong/outdated: none load-bearing found. Star counts in headings/intro are undated and drift daily.
- Missing: no FAQ section at all (required last H2, 6-8 items); no "stars checked on <date>" line; no tested-on block. Title is title case, not sentence case. Description 137 and title/meta lengths are within limits; no prose dashes/curly quotes. `YouTubeEmbed` used without an import line (widget is injected globally, so this is style drift, not a build break).
- Fix needed: add an FAQ as last H2 (free-tier limits per primitive, Paid triggers such as HQBase/OpenSEO/Company Brain, data portability/migration off Workers, security caveats for a password manager on Workers), add a dated star-count check line, sentence-case the title.

### stop-wasting-time-free-ai-tools (backlog #348)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: OpenCode Go $10/month vs https://opencode.ai/docs/console/go/ (2026-12-11); T3 Code MIT license vs https://github.com/pingdotgg/t3code/blob/main/LICENSE (2026-12-11), settling the prior audit's open question; TinyFish free limits 30 searches/min, 150 fetches/min, 1,000 fetches/day vs https://tinyfish.ai/blog/ai-agents-vs-automation (2026-12-11), matching the FAQ.
- Wrong/outdated: none found. The "~200 calls/day" free-quota phrasing stays defensible with the tilde; per-model Go request figures (e.g. DeepSeek V4.1 Flash ~34,670/5h) are model-roster claims not re-verified here: unverified.
- Missing: FAQ has 4 items and is not last ("What should you know about where to go next?" follows it); title is title case, not sentence case ("Stop Wasting Time: Free AI Tools You Didn't Know Existed"). No tested-on block, acceptable for a roundup. No prose dashes/curly quotes; lengths within limits.
- Fix needed: expand FAQ to 6-8, move it last, sentence-case the title.

### best-cameras-frigate-home-assistant (backlog #349)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: prices carry an in-article "checked on November 4, 2026" notice, earning the (2026) title; RLC-810A $99.99 corroborated by prior secondary listings. Other prices/ratings (RLC-510A $62.99, Duo 3 PoE $229.99, Amcrest ~$80) not independently re-priced 2026-12-11: unverified.
- Wrong/outdated: none found.
- Missing: FAQ has 5 items (needs 6-8); 0 inline images (cover, Amazon widgets and one YouTube embed only) where the reader must recognize Frigate main/sub-stream settings; YAML config is present and partially covers this. Title/meta are title case, not sentence case. No prose dashes/curly quotes; /go/ links resolve to known slugs with disclosure present.
- Fix needed: add 1-3 FAQ items, add one Frigate camera-config screenshot or stream-routing SVG diagram, sentence-case the titles.

### best-poe-doorbell-home-assistant (backlog #350)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Aqara G400 $99.99 and PoE-or-8-24V-transformer power option per prior check vs https://aqara.com/us/product/doorbell-camera-g400-wired (2026-12-11, carried from prior audit, not re-fetched here); Reolink pricing carries a dated "checked on November 11, 2026" notice, earning the (2026) title.
- Wrong/outdated: none found.
- Missing: FAQ has 5 items; 0 inline images and no video embed, so the PoE-vs-transformer wiring choice gets no visual; one banned-ish AI word ("actually", line 135, in "what you actually want"); titles are title case, not sentence case. No prose dashes/curly quotes.
- Fix needed: expand FAQ to 6+, add one wiring SVG (PoE run vs 2-wire transformer), remove "actually", sentence-case the titles.

### best-zigbee-sensors-home-assistant (backlog #351)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: SONOFF SNZB-03P device page exists (HTTP 200) vs https://www.zigbee2mqtt.io/devices/SNZB-03P.html (2026-12-11); prices carry a dated "checked on November 4, 2026" notice, earning the (2026) title. Remaining prices (SNZB-02D/01P/05P, Aqara FP1E, ~$131 kit total) not independently re-priced: unverified.
- Wrong/outdated: none found.
- Missing: FAQ has 5 items; only 2 internal non-affiliate links (coordinator guide, HA hardware) for a hub-style buyer's guide; 0 inline visuals, and no ZHA/Zigbee2MQTT pairing screenshot where readers actually fail. Titles are title case, not sentence case. No prose dashes/curly quotes.
- Fix needed: expand FAQ to 6+, add a pairing screenshot or diagram, add 2-3 relevant internal links (HA automations/hardware posts), sentence-case the titles.

### ugreen-vs-synology (backlog #352)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: DS225+ 2 GB DDR4, 6 GB max, no M.2 NVMe slots vs https://www.synology.com/en-global/products/DS225+ (2026-12-11), matching the article; prices carry a "checked in October and November 2026" notice, earning the (2026) title. DS925+ $742.62 still not corroborated (list $889.99 appears in-article): unverified, not proven wrong.
- Wrong/outdated: none proven. The DS925+ checked price is the load-bearing gap versus the UGREEN DXP4800 Plus comparison and should be treated as unverified.
- Missing: FAQ has 5 items; 0 inline images and no DSM-vs-UGOS UI screenshot where the software comparison is the deciding factor. Title is title case with (2026); meta_title drops the colon form. No prose dashes/curly quotes.
- Fix needed: re-verify the DS925+ checked price at next edit, expand FAQ to 6+, add one DSM/UGOS screenshot pair, sentence-case the titles.

### create-a-sticky-block-in-gutenberg (backlog #353)
- Verdict: minor
- Priority: medium
- Prior audit: partially confirmed (minor -> minor)
- Checked: native Position > Sticky on top-level Group blocks since WordPress 6.2 (prior audit vs make.wordpress.org, carried); Sticky Block plugin (slug `sticky-block`, Senff, 7,000+ installs) now shows "Tested up to 7.1.5" vs https://wordpress.org/plugins/sticky-block (2026-12-11); WordPress 7.2 shipped 2026-12-08 vs https://wordpress.org/download/releases/ (2026-12-11).
- Wrong/outdated: "tested up to WordPress 7.1.4 as of November 2026" and "7.1.4, the current stable release" are stale: the plugin directory already reads 7.1.5 and current stable is 7.2. The 92/100 rating figure was not re-verified: unverified.
- Missing: FAQ heading exists ("FAQ: Sticky blocks in Gutenberg") but only 3 items; 9 absolute bitdoze.com body links, several tangential Carrd URLs for a Gutenberg post, and 0 relative internal links; meta_title carries (2026) while the H1 title does not; title "How to Create a Sticky Block in Gutenberg (3 Easy Ways)" is title case. No prose dashes/curly quotes.
- Fix needed: update the tested-up-to/current-stable version to the live plugin directory value, expand FAQ to 6, replace tangential absolute Carrd links with relative links to existing WordPress/Gutenberg posts, align the year between title and meta_title.

### modern-web-guidance-legacy-scan (backlog #354)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: `modern-web-guidance` latest is 1.0.4 with Node >=22 engines vs https://registry.npmjs.org/modern-web-guidance/latest (2026-12-11); article's testedOn block (Linux, Node.js 24.17, Astro 7.4, modern-web-guidance 1.0) is present, earning trust but one patch series behind latest. Project/CLI stewardship claims rest on https://github.com/GoogleChrome/modern-web-guidance (prior audit, not re-fetched here).
- Wrong/outdated: none at publish; version drift applies (tested 1.0 vs latest 1.0.4). The 55%-to-92% eval pass-rate claim is sourced in-article to the vendor eval dashboard and was not re-checked: unverified.
- Missing: no FAQ section at all; no lastmod in frontmatter (date 2026-11-12 only). The four applied fixes cite repo file/line references rather than dated screenshots, and no post-fix re-scan result is shown, so the before/after proof is partial. Two Picture visuals exist (terminal capture, workflow diagram). No prose dashes/curly quotes; title/meta are sentence-case compliant.
- Fix needed: add an FAQ as last H2 (6-8: Node prerequisite, offline behavior, false positives on Astro/Vue SFCs, when to skip the tool), set lastmod with the next edit, bump testedOn to the 1.0.x actually re-run and add a post-fix re-scan capture.

### rex-use-cases (backlog #355)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Vercel Sandbox pricing 5 CPU-hours and 420 GB-hours included, $0.128/vCPU-hour active CPU, $0.0212/GB-hour memory, $0.08/GB-month snapshot storage (15 GB lifetime) vs https://vercel.com/docs/sandbox/pricing (2026-12-11), matching the article's table exactly.
- Wrong/outdated: none found. OSC 7501 and iPhone-over-Tailscale claims are framed in-article as vendor docs/beta-tester reports, not invented testing.
- Missing: no tested-on/version/date block for a fast-moving beta product; FAQ has 5 items and is not last (trailing H2 follows it); meta_title (31 chars) drops most of the title's scope. No prose dashes/curly quotes; 9 inline images present.
- Fix needed: add a "Rex build/commit and date observed" line near the top, expand FAQ to 6+ and move it last.

### superlogical-rex (backlog #356)
- Verdict: minor
- Priority: low
- Prior audit: partially confirmed (minor -> minor)
- Checked: "Rex is and will always be free", no account, self-hostable servers vs https://superlogical.com/updates/public-testing-beginning (2026-12-11); additionally, Rex opened to everyone with the waitlist removed on 2026-12-03 vs https://superlogical.com/updates/rex-available-to-everyone (2026-12-11), which postdates the article's lastmod (2026-11-12). Per-platform availability beyond those pages: unverified.
- Wrong/outdated: platform-availability framing ("in testing"/waitlist-era status) is now stale relative to the December 3, 2026 open release; the free/self-hosted claims still hold.
- Missing: FAQ has 4 items and is not last (trailing "short version" H2 follows it); no tested-on block or Rex version/date, and the post is a beta-era snapshot that will date quickly. Title/meta identical and title case ("Ghostty Creator's..."). No prose dashes/curly quotes.
- Fix needed: expand FAQ to 6+, move it last, add a dated "status as of <date>" line noting the December 3, 2026 waitlist removal, sentence-case the titles so title and meta_title need not be identical copy.

### deindexed-in-bing-and-duckduckgo-now-what (backlog #357)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: DuckDuckGo "largely sources" traditional links from Bing and also runs DuckDuckBot vs https://duckduckgo.com/duckduckgo-help-pages/results/sources (prior audit, 2026-12-11, not re-fetched here); IndexNow participants (Bing, Yandex, Seznam, Naver, Yep; Google does not participate) vs https://indexnow.org/searchengines (prior audit). The July 25 ticket / August 9 answer timeline is the author's own-site case study: unverified externally.
- Wrong/outdated: none found. IndexNow response-code guidance (200 received not indexed, 202 pending, 400/403/422 mismatch) is stated consistently in body and FAQ.
- Missing: FAQ has 4 items and is not last ("Summary" H2 follows it). Title/meta sentence case mismatch ("Deindexed from Bing and DuckDuckGo: How to Get Back In" vs "Deindexed From Bing? How to Get Reindexed (Case Study)"). No prose dashes/curly quotes; 7 inline images present; cost ($0) and 1-3 week expectation stated plainly.
- Fix needed: expand FAQ to 6+, move FAQ after the summary checklist (or fold the summary into the FAQ intro), align title/meta_title form.

### digitalocean-vs-vultr-vs-hetzner (backlog #358)
- Verdict: minor
- Priority: low
- Prior audit: contradicted (wrong-facts -> minor)
- Checked: Vultr plan API lists vc2-2c-2gb at $15/mo and vhf-2c-2gb at $18/mo (plus vc2-1c-2gb $10, vc2-2c-4gb $20, vhf-2c-4gb $24) vs https://api.vultr.com/v2/plans (2026-12-11), so the article's "2 vCPU / 2 GB Regular $15/mo, HF $18/mo" rows do exist; DigitalOcean per-second billing from 2026-01-01 (prior audit vs digitalocean.com, carried). Hetzner EU CX23 €5.49/€5.99 pricing carried from prior audit vs hetzner.com, not re-fetched here: unverified in this pass. Vultr VX1 rates ($0.060/hr etc.) not re-verified: unverified.
- Wrong/outdated: the prior audit's headline claim that no 2 vCPU/2 GB Vultr SKU exists is contradicted by the live Vultr plan API; no load-bearing price error found in this pass.
- Missing: benchmark stack (Ubuntu 22.04, PHP 8.0, MariaDB 10.9, CloudPanel) has no run date near the test setup, so readers cannot age the yabs/WordPress scores; retired tag `vps` still in frontmatter (taxonomy says do not use); no tested-on on a benchmark post. FAQ is 6 items and last, compliant. Title year (2026) is earned by the dated 2026 pricing section. No prose dashes/curly quotes.
- Fix needed: add the benchmark run date to the test-setup section, replace the retired `vps` tag with specific tags (e.g. `hetzner`, where not already present), and re-verify VX1 rates at next edit. Do not "correct" the $15/$18 Vultr rows: they match the live plan list.

### export-wordpress-post-urls-titles (backlog #359)
- Verdict: minor
- Priority: medium
- Prior audit: confirmed (minor -> minor)
- Checked: Export All URLs v6.0, 50K active installs, last updated Oct 14, 2026, CSV/JSON and snapshots vs https://wordpress.com/plugins/export-all-urls (2026-12-11), matching the article; the phpMyAdmin `home + '/' + post_name` caveat (Post-name permalinks only, WP-CLI `url` field is permalink-aware) is technically sound as written.
- Wrong/outdated: version references to "tested up to WordPress 7.1.4" (plugin section) are stale against current stable 7.2 (2026-12-08, wordpress.org/download/releases, 2026-12-11). The (2026) sits only in meta_title on an evergreen how-to.
- Missing: FAQ has only 3 items (needs 6-8); no tested-on line (WordPress/PHP versions for the screenshots undated) despite dated plugin/phpMyAdmin screenshots; title is title case, not sentence case. No prose dashes/curly quotes.
- Fix needed: expand FAQ to 6+ (multisite prefixes, draft/attachment exclusion, very large sites, CSV quoting of titles with commas), add a tested-on versions line, update the tested-up-to version, sentence-case the title and decide whether meta_title keeps (2026).

### hetzner-oracle-arm-performance (backlog #360)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Oracle Always Free Ampere A1 allowance 1,500 OCPU-hours + 9,000 GB-hours/month (2 OCPU/12 GB) vs https://docs.oracle.com/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm (2026-12-11), matching the FAQ; Hetzner June 2026 price-adjustment figures carried from prior audit vs hetzner.com/docs.hetzner.com (2026-12-11), not re-fetched here. The €3.29-11.99 lineup table is explicitly labeled "2025 EU price" in-article, so it reads as historical context, not a stale current-price claim.
- Wrong/outdated: none found. Benchmarks are dated February 2026 in-article, the possible CAX21/CAX31 mislabel is honestly flagged, and the PAYG-vs-free A1 question is marked unresolved.
- Missing: FAQ has 5 items and is not last (verdict H2 follows it); CAX41 "~€23.99" is the only 2025-row price not carried into a 2026 figure. Title carries (2026) via the dated price-cut history, which is justified. No prose dashes/curly quotes.
- Fix needed: expand FAQ to 6+, move FAQ last, fill in CAX41's June 2026 price or drop the approximation.

15 of 15 posts checked; missing: none
