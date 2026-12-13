# EN article audit: accuracy and completeness log

Audit date: 2026-12-11. Scope: all 451 English posts in `src/content/posts/` (backlog rows 1-451 in `docs/to-do-update-posts.md`). Method: read-only. No article was edited for this audit.

How it ran: a mechanical pre-pass over every post (frontmatter lengths, year in title/meta, lastmod age, FAQ presence/position/count, inline images, dash and curly-quote counts, internal-link validity, word counts) split the backlog into 31 shards of 15 posts. Five audit agents (meta/muse-ember-1.1, high effort) ran at a time; each auditor read frontmatter, headings, intro, and tables, then spot-checked the 2-4 load-bearing claims per article (versions, prices, limits, current defaults) against live official sources dated 2026-12-11 (vendor pricing and docs pages, PyPI, npm registry, GitHub tags/pages, official release notes). Each shard wrote a findings fragment; this file collates all 31 fragments verbatim after the summary tables.

Verdicts: `ok` = accurate and complete enough. `minor` = small fixes (lengths, dashes, one stale number, FAQ count). `refresh` = structurally behind (no FAQ or tested block, missing operator pieces, several stale facts) but topic still valid. `wrong-facts` = a load-bearing claim is false or outdated today and can mislead a reader. `retire-candidate` = product or service dead or superseded, owner decision needed.

## Summary counts

| Verdict | Posts |
|---|---:|
| ok | 61 |
| minor | 219 |
| refresh | 122 |
| wrong-facts | 48 |
| retire-candidate | 1 |

## Mechanical flags across all 451 posts (pre-pass, judged in context by auditors)

| Flag group | Posts |
|---|---:|
| yearInTitle | 255 |
| noFAQ | 193 |
| stale | 137 |
| noInlineImgs | 118 |
| dashes | 99 |
| title | 70 |
| fewLinks | 66 |
| desc | 62 |
| FAQnotLast | 56 |
| FAQcount | 49 |
| hasTestedOn | 20 |
| meta | 14 |
| brokenLinks | 9 |
| short | 3 |
| selfLink | 3 |

Notes on mechanical flags: a year in a title is only a defect when the post was not actually re-checked in that year. Several 2026/2027 titles rest on genuine late-2026 checks and were judged ok or minor by auditors; evergreen install guides carrying a year were judged minor or refresh.

## Coverage log

| Shard | Backlog rows | Posts | Auditor | ok | minor | refresh | wrong-facts | retire |
|---:|---|---:|---|---:|---:|---:|---:|---:|
| 01 | 1-15 | 15 | Audit01 | 7 | 8 | 0 | 0 | 0 |
| 02 | 16-30 | 15 | Audit02 | 9 | 3 | 2 | 1 | 0 |
| 03 | 31-45 | 15 | Audit03 | 3 | 9 | 2 | 1 | 0 |
| 04 | 46-60 | 15 | Audit04 | 4 | 7 | 4 | 0 | 0 |
| 05 | 61-75 | 15 | Audit05 | 8 | 7 | 0 | 0 | 0 |
| 06 | 76-90 | 15 | Audit06 | 8 | 1 | 5 | 1 | 0 |
| 07 | 91-105 | 15 | Audit07 | 9 | 3 | 3 | 0 | 0 |
| 08 | 106-120 | 15 | Audit08 | 3 | 7 | 5 | 0 | 0 |
| 09 | 121-135 | 15 | Audit09 | 1 | 5 | 7 | 2 | 0 |
| 10 | 136-150 | 15 | Audit10 | 0 | 5 | 3 | 7 | 0 |
| 11 | 151-165 | 15 | Audit11 | 1 | 4 | 8 | 2 | 0 |
| 12 | 166-180 | 15 | Audit12 | 0 | 6 | 4 | 4 | 1 |
| 13 | 181-195 | 15 | Audit13 | 0 | 8 | 5 | 2 | 0 |
| 14 | 196-210 | 15 | Audit14 | 1 | 6 | 7 | 1 | 0 |
| 15 | 211-225 | 15 | Audit15 | 3 | 6 | 6 | 0 | 0 |
| 16 | 226-240 | 15 | Audit16 | 0 | 8 | 6 | 1 | 0 |
| 17 | 241-255 | 15 | Audit17 | 1 | 9 | 4 | 1 | 0 |
| 18 | 256-270 | 15 | Audit18 | 0 | 7 | 6 | 2 | 0 |
| 19 | 271-285 | 15 | Audit19 | 0 | 7 | 7 | 1 | 0 |
| 20 | 286-300 | 15 | Audit20 | 0 | 7 | 5 | 3 | 0 |
| 21 | 301-315 | 15 | Audit21 | 0 | 11 | 3 | 1 | 0 |
| 22 | 316-330 | 15 | Audit22 | 0 | 5 | 7 | 3 | 0 |
| 23 | 331-345 | 15 | Audit23 | 0 | 7 | 7 | 1 | 0 |
| 24 | 346-360 | 15 | Audit24 | 0 | 12 | 2 | 1 | 0 |
| 25 | 361-375 | 15 | Audit25 | 0 | 10 | 2 | 3 | 0 |
| 26 | 376-390 | 15 | Audit26 | 0 | 8 | 3 | 4 | 0 |
| 27 | 391-405 | 15 | Audit27 | 1 | 10 | 3 | 1 | 0 |
| 28 | 406-420 | 15 | Audit28 | 0 | 11 | 3 | 1 | 0 |
| 29 | 421-435 | 15 | Audit29 | 2 | 9 | 3 | 1 | 0 |
| 30 | 436-450 | 15 | Audit30 | 0 | 12 | 0 | 3 | 0 |
| 31 | 451-451 | 1 | Audit31 | 0 | 1 | 0 | 0 | 0 |

Total covered: 451 of 451 slugs. Unparsed or missing: none.

## Priority queue: wrong facts and retire candidates

Fix these before any date bump on the affected posts. Each entry condenses the wrong claim and the required fix; full evidence is in the per-article blocks below.

- `best-cheap-models-hermes-agent` (wrong-facts): DeepSeek V4.1 Flash now $0.09/M input, $0.36/M output (article: $0.05/$0.20, called "cheapest"); GLM 5.3 Flash now $0.105/$0.34 (article: $0.15/$0.50, called best value at that price); Qwen 3.8 Flash now $0.113/$0.382 (article: $0.15/$0.47); MiniMax M3.1 Flash now $0.075/$0.30 (article: $0.15/$0.60 "half price off-peak
  Fix: re-pull all nine OpenRouter prices, recompute the cheapest/best-value picks, update intro, table and per-model sections together
- `tinyfish-free-firecrawl-alternative` (wrong-facts): "Enhanced mode adds another 4 credits" -> Firecrawl billing docs charge +0 credits for Enhanced proxy/proxy escalation; only JSON/Question/Highlight adds +4 (docs.firecrawl.dev/billing, live 2026-12-11) -> The cost example "100,000-credit Standard plan could deliver as few as 11,000 usable pages" is wrong: JSON plus En
  Fix: Correct Enhanced-mode credit cost and the 11,000-page example, move/expand FAQ to last with 6-8 items, add internal links and at least one pricing/UI visual, add tested-on line.
- `fish-audio-vs-elevenlabs` (wrong-facts): Fish Audio pricing table is wrong today: article lists "Starter ~$15/mo" and "Pro ~$45/mo" (lines 90-95). Official page 2026-12-11 has no $45 Pro tier; plans are Plus $15/mo (annual billing) and Pro $100/mo ($75/mo annual). The "$84/year saving" headline is built on the $15 tier, which is correct for Plus, but the Pro 
  Fix: Correct Fish plan names/prices to Plus $11-15/mo and Pro $75-100/mo with check date, recompute savings, fix credits wording, add proper FAQ.
- `crowdsec-secure-server` (wrong-facts): "Version 1.7.8 ... is the latest stable release" and "over 14,000 stars" -> v1.8.3, 16,047 stars. "Premium starts at $31/month" -> no flat $31 price on official pricing page checked 2026-12-11. Advice to update to 1.7.8 is superseded by 1.8.3.
  Fix: Update version/stars/CVE advice to 1.8.3, remove or source the $31 Premium price, add FAQ, strip dashes.
- `fasthtml-complex-ai-tools` (wrong-facts): "Python 3.10+, required by Pydantic AI" -> current pydantic-ai requires >=3.11, so a reader on 3.10 cannot install the stack as written today. "You get free credits on signup" and "500+ models" are unverified in article (settle on openrouter.ai pricing/keys pages).
  Fix: Correct Python requirement to >=3.11 (or pin older deps explicitly), re-test on python-fasthtml 0.15.3 + pydantic-ai 2.80.0, add FAQ, strip dashes.
- `windsurd-build-astro-blog` (wrong-facts): "Teams ($40/user/mo)" (line 296) -> official pricing lists Teams at $80/month shared for up to 100 members, not $40/user/month (devin.ai/pricing, 2026-12-11).
  Fix: correct Teams pricing, trim description, clean dashes, add FAQ as last H2 and screenshots of the Devin Desktop/scaffold flow.
- `uv-get-start` (wrong-facts): "As of August 2026, Python 3.14 is the current stable feature release... Python 3.15 is in release candidate" -> 3.15.0 shipped 2026-10-09 and is the current feature release (devguide.python.org, 2026-12-11). Star count 88,800 -> 93,198 (GitHub API, 2026-12-11). uv 0.12.5 "current" -> 0.13.14.
  Fix: update Python 3.14/3.15 status and uv/star numbers with a dated re-check, trim FAQ to 6-8, add cross-links to the other uv posts, clean dashes. Title year 2026 is only defensible if this re-check is actually done.
- `agno-get-start` (wrong-facts): Agno 2.8.6 presented as the current verified version -> 3.3.3 is current and 3.0 is a breaking release requiring migration (PyPI/GitHub tags + docs.agno.com, 2026-12-11), so 2.x code (e.g. DuckDuckGoTools/session handling) cannot be presented as current without a v3 migration note. `model="openai:gpt-5.5"` availability
  Fix: migrate or explicitly pin-and-date the 2.x code, add v3 migration warning, DO NOT bump to 3.x claims without re-running the code; expand FAQ to 6-8 as last H2, clean dashes, add screenshots of AgentOS/output.
- `google-adk-multi-agent-search` (wrong-facts): "Python 3.10+ installed (ADK 2.x requires it)" -> current google-adk 2.16.1 declares requires_python >=3.11 (PyPI, 2026-12-11); a 3.10 reader following the prerequisite fails at install. Tavily "1,000 free credits/month, $0.008/credit PAYG" and `gemini-flash-latest` alias are unverified in the article; tavily.com/prici
  Fix: fix Python prerequisite to >=3.11, re-verify Tavily free tier/PAYG and the Gemini model id, add FAQ + `adk web` screenshot, add tested-with block with current versions.
- `agno-workflow-writing-team` (wrong-facts): Agno 2.x/Workflows 2.0 code presented as current -> Agno 3.x is current with breaking workflow/agent changes (2026-12-11), so the DuckDuckGoTools `enable_search/enable_news` code and workflow wiring must be re-verified or pinned to 2.x with a dated note. `ddgs` package rename note is correct for 2.x but unverified for 
  Fix: pin to Agno 2.x with tested versions/date or migrate the code to 3.x, add FAQ + Streamlit screenshot, add series cross-links.
- `agno-mcp-tools-context7` (wrong-facts): Pro "5,000/seat + $10/1,000 additional" -> official terms are 2,000 calls/seat and $5/1,000 additional (context7.com/plans, 2026-12-11). Agno code anchored to v2.7.3 while 3.x (breaking) is current. `gpt-5.4-mini`/`gpt-5.4` model ids are unverified in the article.
  Fix: correct Context7 Pro quota/overage prices, move FAQ to last H2 with 6-8 items, pin or migrate Agno version, verify the OpenAI model ids.
- `tanstack-start-get-start` (wrong-facts): "TanStack Start is now at v1 Release Candidate, feature-complete with a stable API" -> 1.0 stable shipped 2026-10-13 (tanstack.com, 2026-12-11), with the migration changes above. `npm create convex@latest -- -t tanstack-start` and `npx create-start-app@latest` flows are unverified against the stable release.
  Fix: rewrite the status/scaffold section for stable 1.0 + `@tanstack/cli`, fix the broken comparison link, add FAQ as last H2, clean dashes, drop or re-earn the 2026 title year via a real re-run.
- `kimi-k2-ai-model` (wrong-facts): Article table and verdict repeatedly price K3 at $2.80/$14.00 with no provider qualifier -> correction: official list $3.00/$15.00, cached $0.30 (article also says K3 cache $0.29/M). Provider counts (K2.5 "10 providers", K2.6 "20") and MCPMark 94.5 unverified in article against a dated OpenRouter snapshot.
  Fix: Correct K3 price to official $3.00/$15.00 or label $2.80/$14.00 as a specific provider rate with date; add 1-3 FAQ items and an inline pricing/context visual; date-stamp provider counts.
- `stirling-pdf-self-host-manipulation` (wrong-facts): (1) Licensing table: Server $99/mo / $999/yr, 100-user blocks, "SSO on Server tier" -> current official model is Team $1/user/month, free up to 5 users self-hosted. (2) Production pin advice `v2.14.3` presented as current -> v3.5.0 shipped 2026-11-22, and article itself notes security fixes ship only in latest. (3) FAQ
  Fix: Rewrite licensing section from stirling.com/pricing with date, bump image pin guidance to v3.5.0 (check v3 breaking changes in changelog), move FAQ last, add internal links.
- `google-opal-ai-app-builder` (retire-candidate): presents Opal as a current product "available in 160+ countries" with build instructions -> opal.google was turned down 2026-11-17 and "Gems made by Labs" was turned down the same day; files remain in Google Drive but Opals no longer run (https://developers.google.com/opal/faq, fetched 2026-12-11).
  Fix: owner decision - retire, or rewrite as shutdown/migration-to-Gemini-Skills piece; remove present-tense build instructions either way.
- `n8n-self-host-workflow-automation` (wrong-facts): "version 2.37.x stable" and compose pins `n8nio/n8n:2.37.7` (4 places) -> n8n 3.0.0 shipped 2026-10-27 (GitHub release n8n@3.0.0), latest release n8n@3.5.6 on 2026-12-10. "n8n 3.0 is planned for October 2026" is now past. "203k+ stars / 100M+ pulls" -> 213,858 stars / 298.6M pulls (GitHub API + hub.docker.com, 2026-12-
  Fix: repin all compose examples to current 3.x, rewrite 3.0-as-future passages as shipped, update star/pull counts, add FAQ and tested-on.
- `ai-affiliate-websites-amazon` (wrong-facts): "5,000 free requests per month in Rapid mode", "$10 of PRO mode credit", "PRO mode unlocks Amazon product and review extractors" -> the Rapid/PRO split no longer exists; structured extractors are in the free tier (brightdata.com/pricing/mcp-server, 2026-12-11). Prerequisite "Node.js 20+" -> Astro 7.5.1 requires >=22.23
  Fix: rewrite BrightData mode passages to the current single free tier, bump Node floor, expand/move FAQ, date-stamp the $2/40-articles case study as a past result.
- `amp-code-free-ai-coding-agent` (wrong-facts): pricing table "Free = Paused / Smart = pay-as-you-go / Enterprise = usage plus markup" and "you can't bring your own key" contrast are superseded - Hobby (free, BYOK/subscriptions) launched 2026-09-13, before this post's 2026-09-10 lastmod was supposed to be current, and paid tiers are now subscription Megawatt/Gigawat
  Fix: rewrite pricing/history sections around Hobby BYOK + Megawatt/Gigawatt, remove "can't BYOK" claims, move FAQ last.
- `best-32-inch-oled-monitors-guide` (wrong-facts): street prices have fallen well below the article's bands: XG32UCWG "~$1,000-1,100" vs $599.99 at the ASUS US store ($799 list); MSI MAG 321CUP "~$800-900" vs $699.99 at MSI US store (checked 2026-12-11). Price tiers ("under $1,000 budget" vs "$1,200-1,400 premium") mislead at current prices. Meta title 61 chars.
  Fix: re-price all 9 picks from dated retailer/manufacturer checks, rebuild tier bands, add proper FAQ H2 with 6-8 items last, dash cleanup.
- `asus-thunderbolt-5-dock-dc510-review` (wrong-facts): "~$350 US street price" (also drives ports-per-dollar and value verdict) -> ASUS US store lists $599.99 list / $499.99 sale on 2026-12-11 (asus.com product page; SHI lists $578 backordered). No dated retailer source in article for $350. Razer rival at ~$390 is roughly right (razer.com $369.99-379.99), which flips the p
  Fix: Reprice DC510 from a dated named retailer or use $499.99 official sale price, redo value verdict, move FAQ last, shorten title.
- `asus-vs-razer-thunderbolt-5-comparison` (wrong-facts): ASUS "~$350 street price" and derived $26.90/port math -> official ASUS US price $499.99 sale / $599.99 list on 2026-12-11 (asus.com). At $499.99 the ASUS-vs-Razer price winner reverses or ties.
  Fix: Reprice both docks with dated retailer links, redo comparison table and verdict math, move FAQ last, add side-by-side photo/port diagram.
- `termix-self-host` (wrong-facts): "minimum safe version is now 2.5.1 or newer" plus a 2.8.0 pin presents a months-old build as the current deploy for an app the article itself says has had over 30 security advisories, several critical. Star count "over 15,000" understates the current about 16,100. Screenshots are honestly labelled as the 1.x interface,
  Fix: repin compose examples to the current 26.x release (or `latest` with a stated update policy), restate the minimum safe version against the current release line, trim FAQ to 8 and move it last, update star count with check date.
- `shots-so-mockups` (wrong-facts): Plus is $12/mo not $10, Pro is $16/mo not $15, and a Max tier ($20/mo) exists that the article omits -> aicarousels.com 2026-11-30 + shots.so/terms (2026-12-11); settle finally on shots.so pricing page in-app
  Fix: re-verify all tiers/prices in-app and rewrite the pricing tables; add real export-panel screenshots; move FAQ last
- `deploy-astro-easypanel` (wrong-facts): article pins `"engines": { "node": ">=22.12.0" }` and "Node.js v22.12.0+ required by Astro 7" -> current Astro 7.5.1 requires >=22.23.4 (npm registry, 2026-12-11); a reader pinning 22.12 and scaffolding latest Astro can fail the engines check / pick too-old Node in Railpack. `static-web-server v2.44.x` claim (Dockerfil
  Fix: raise Node pin to >=22.23.4 (or pin Astro version), add tested-on block, move FAQ last with 6-8 items, add internal links.
- `docker-containers-business` (wrong-facts): "Flowise AI" section (and catalog table row) recommends installing an end-of-life product with no security patches since Aug 31, 2026, presents "v3.x line is current", and links to the install tutorial as a live recommendation. Directly contradicts the site's own Flowise guide. Also: 2 em/en dashes in prose.
  Fix: Remove or quarantine Flowise AI entry with EOL warning and migrate-to pointer (n8n/Langflow), re-check other picks' release recency (Dockge warning already present is the right pattern), fix dashes, add final FAQ.
- `freebuff-free-ai-coding-agent` (wrong-facts): Article model table and free-tier section state GLM 5.3 Flash, DeepSeek V4.1 Flash, and MiMo Fast are "unmetered at full access" and Muse Spark 1.3 is "Paid plans" only; live lander shows DeepSeek V4.1 Flash variants metered (30h/10h), MiMo v2.6 Flash Fast metered (15h), Muse Spark 1.3 in the free-hours list (10h), and
  Fix: Rewrite model/free-tier tables from current lander, verify or remove paid-plan prices, replace dashes, shorten title, add screenshots + tested block, expand FAQ to 6-8 last.
- `use-claude-sonnet-4-5-gpt-5-free` (wrong-facts): Method 3 / intro promise "Google Antigravity $0 Individuals plan with Gemini 3.8 Flash, Claude Sonnet/Opus 4.6 thinking, and GPT-OSS-120b" — all three removed from individual plans on 2026-12-01; 3.8 Flash is Enterprise-only now. Article's Gemini 3.1 Pro line "API preview pricing is $2/$10 ... only through 2026-11-30, 
  Fix: Rewrite Method 3 to the post-2026-12-01 Antigravity lineup (or drop the method and renumber/re-title from "5 ways"), correct Gemini 3.1 Pro pricing, re-date the verified box only after re-checking every method, add FAQ last.
- `dokploy-update-docker-compose` (wrong-facts): "Dokploy v0.30.x releases ship a native Pull-latest toggle" is false for v0.30.x; it arrived in v0.31.0. Readers at v0.30.x (the version the article recommends) will not find the toggle, and miss the v0.31.1 security fix entirely. Also a literal TODO screenshot-pending comment remains at line 88 (editing-process leakag
  Fix: correct prerequisite to Dokploy v0.31.0+, recommend v0.31.3 or later, fix the security/version history, add the toggle screenshot, move FAQ last with 6 items, convert absolute URLs to internal links.
- `best-tech-gadgets-2027` (wrong-facts): the list presents DJI Neo (Oct 2026) as the self-flying drone pick eleven months after Neo 2 launched, and JBL Flip 6 as the default speaker after Flip 7 superseded it. Bambu Lab P1S rating claims (4.3 stars, 900+ ratings) are unverified in article and stale-prone. Meta title claims "Best Tech Gadgets 2027" though chec
  Fix: replace Neo with Neo 2 and Flip 6 with Flip 7 (or label them budget picks with successor note), re-check prices/ratings with date, fix meta year claim, move FAQ last with 6 items.
- `youtube-promotions-subscribers` (wrong-facts): the caveat "Subscribers and watch time earned through Promote do not count toward YouTube Partner Program eligibility" is at minimum oversimplified against Google's own Promote documentation, which states follow-on views from Audience Growth promotions count toward YPP eligibility (support.google.com/youtube/answer/121
  Fix: correct/qualify the YPP caveat against the official Promote page with check date, remove em dashes, add last-H2 FAQ, shorten title/meta.
- `zeroclaw-setup-guide` (wrong-facts): "v0.8 / v0.8.7 is current" was already false at lastmod: v0.9.0 shipped 2026-11-12, three weeks before the 2026-12-04 update. Any v0.9 config/install changes are missing.
  Fix: Re-check against v0.9.0 release notes, update version framing/config diffs, add tested block and FAQ last H2 before keeping the 2026-12-04 lastmod.
- `nvm-fish-shell` (wrong-facts): Article (lastmod 2026-11-04) states "latest tagged release is 2.2.17 (2025-02-07)", "low-maintenance", and pins `fisher install jorgebucaran/nvm.fish@2.2.17`; line ~225 claims `.nvmrc` parsing is strict and "`22 # my project` will fail" and files with spaces fail. All superseded: 3.0.0/3.1.0 (Nov 30 / Dec 3, 2026) fix 
  Fix: Update to nvm.fish 3.1.0 (install pin, version table, .nvmrc parsing section, exit-code/stderr behavior), add FAQ + tested-on block.
- `best-free-dictation-apps` (wrong-facts): Article lists VoiceInk as "Mac only" / "macOS 14.4+ on Apple silicon" and "Prebuilt binaries cost $29-69 one-time"; vendor now ships Windows + macOS with Pro $89/year or $179 lifetime (voice-ink.com, 2026-12-11). Also title says "10 Best" while description says "9 best free dictation apps"; description is 141ch.
  Fix: Correct VoiceInk platform/pricing/limits from vendor page, reconcile 9 vs 10 count, add FAQ as last H2, rename closing heading.
- `best-nas-for-plex` (wrong-facts): Article repeatedly recommends the Synology DS225+ as "the cheapest Synology that still transcodes", "~1 (QSV) 4K transcode", "Plex hardware transcoding still works" (intro, table, section 3, Docker /dev/dri instructions). On stock DSM that is false for x25+ models; the J4125's UHD 600 exists in silicon but DSM does not
  Fix: Move DS225+ to the "can't transcode (stock)" section with the unofficial-module caveat, fix intro/table/FAQ/conclusion lines that call it a transcoder, re-date all prices against official/vendor pages.
- `breakdance-kinsta-static-site` (wrong-facts): bandwidth overage stated as "$0.10 per GB" in the limits table, the verify checklist and the closing cost paragraph vs official $0.05/GB (docs.sevalla.com/billing/pricing and /platform/limits, checked 2026-12-11): the article doubles the overage price readers would budget with. Simply Static "v3.8.24 as of November 9, 
  Fix: correct $0.10/GB to $0.05/GB in all three places today, bump Simply Static version, add small ## FAQ (6 items) and a tested-on line.
- `digitalocean-vs-vultr-vs-hetzner` (wrong-facts): Vultr "2 vCPU / 2 GB Regular $15/mo" (same-tier table, "what changed" list and FAQ) - no such SKU exists: Vultr Cloud Compute tiers are 1 vCPU/2 GB at $10/mo and 2 vCPU/4 GB at $20/mo (vc2-1c-2gb, vc2-2c-4gb; vultr.com/pricing via docs.vultr.com, checked 2026-12-11). The article's own next row lists 2/4 GB Regular at $
  Fix: correct every Vultr 2/2 row/FAQ line to the real SKUs (1/2 $10 or 2/4 $20 Regular), add the benchmark run date to the test-setup section.
- `serveros-panel-review` (wrong-facts): Hosted plans "from £5/£12 mo" and "£5/month single machine, £12/month multi-machine" are legacy prices retained only for grandfathered workspaces. Current public pricing for new accounts is Free $0 (1 server), Essential $24/mo (2 machines), Pro $59/mo (10), Scale $249/mo (25); Enterprise is sales-priced. A reader budge
  Fix: Replace £5/£12 hosted rows with current $0/$24/$59/$249 tiers (serveros.com/pricing, checked 2026-12-11) and note legacy grandfathering in one line; move FAQ last with 6-8 items.
- `zcode-ai-review` (wrong-facts): The Dec 4, 2026 refresh still presents v3.17.2 as the current app ("The app itself is at v3.17.2", closing section "covers the app as of v3.17.2") although v4.0.0 shipped November 23, eleven days before lastmod. Version-specific claims (updater behaviour, model presets, macOS 13 requirement source) are anchored to the 
  Fix: Re-check against v4.0.0, update version claims and "What's new" FAQ with check date, or explicitly scope the review to v3.17.2; rename to ## FAQ as last H2; trim superseded changelog sections.
- `secure-wordpress-2fa` (wrong-facts): (1) "Free covers one passkey per user" / "Passkey support (likely one passkey per user)" / FAQ "passkey support are in the free tier" / closing "TOTP plus passkeys... zero-recurring-cost path" mislead free-tier readers: passkeys require Premium per Melapress's own pricing comparison. The in-article hedge ("plugin readm
  Fix: Correct passkey tier to Premium everywhere (passkeys section, cost tabs, FAQ answer, closing line) or prove a free single-passkey allowance from the current pricing page with check date; update core version to 7.2 (2026-12-08) or drop the c
- `carrd-black-friday-2026` (wrong-facts): Intro presents the sale as live ("Carrd's Black Friday sale is live", redeem steps, "Check price" CTA) on 2026-12-11, after the BF2026 code ended 2026-12-06. The article's own end section guesses Nov 27 to Nov 30 plus "usually kills the code shortly after", which is vaguer than the actual Dec 6 end and still leaves a l
  Fix: Mark deal expired with end date, remove live CTA/code redemption framing, or convert to an evergreen Carrd pricing guide; expand FAQ if kept.
- `hyperframes-studio-review` (wrong-facts): Article pricing table says Free includes "Cloud exports 5 / month" (official: not included on Free, unlimited only on Pro), and "full 918+ library unlocked on Pro" (official: 1066+). A reader joining Free expecting 5 cloud exports will hit a paywall.
  Fix: Correct the Free/Pro table (cloud exports, inspiration counts) with a dated check, move and expand FAQ to 6-8 items last.
- `hermes-agent-mimo-v2-pro` (wrong-facts): The article's core table ("three models under Free Models: Step 3.7 Flash, Hy4 flash, Solar Mini 4") and the Step 3 free-default setup pinning `stepfun/step-3.7-flash:free` no longer hold: two of the three `:free` IDs are paid today. A reader following the pin will be billed or fail. The article does warn the roster ro
  Fix: Re-check the free roster today, replace the table and Step 3 pin (Solar Mini 4.5 free), keep the rotation warning with the new check date.
- `best-hard-drives-for-nas` (wrong-facts): Article states "Failure rates (Backblaze, Q2 2026). The fleet-wide annualized failure rate (AFR) was 1.36%." Neither official figure is 1.36% (quarterly 1.73%, lifetime 1.41%). The Toshiba MG07 "~1% multi-year AFR" line is also unverified in the article against the Q2 2026 model table.
  Fix: Correct AFR to 1.73% quarterly / 1.41% lifetime with the Sep 2026 Backblaze source, verify or soften the MG07 line, add product visuals if available.
- `black-friday-home-server-deals` (wrong-facts): presented deal prices (e.g. Beelink Mini S13 $349, GMKtec K15 $664.99 Black Friday Deal, MINISFORUM MS-01 $1,295) are expired-event prices shown as a live deals page on 2026-12-11. Individual current prices not re-verified; the defect is expiry, not any single number.
  Fix: retire/archive the page or convert to a dated post-event roundup with fully rechecked prices; do not leave Nov 28 deal prices live as current.
- `peakcut-self-hosted-ai-video-clipper` (wrong-facts): Comparison table says hardware needed is "Any modern laptop or 2-4 vCPU VPS"; upstream DEPLOY.md (fetched 2026-12-11) says plan on 8+ CPU cores, 16 GB RAM and 200+ GB disk for shared use, transcription roughly 10x real time on 4 cores. The article understates server sizing several-fold and will mislead small-VPS buyers
  Fix: Correct the sizing row and small-VPS section to upstream figures (8+ cores/16 GB/200 GB for shared, 4-core transcription speed), expand FAQ to 6-8.
- `qwen36-ai-coding-agents` (wrong-facts): Qwen 3.6 27B listed $0.32/$3.20 vs live $0.249/$2.43; 3.6 35B-A3B listed $0.10/$0.90 vs live $0.12/$0.90; Qwen 3.7 Plus listed $0.32/$1.28 vs live $0.2208/$0.8808 (cut 2026-12-09); Qwen 3.8 27B listed $0.06/$1.96 vs live $0.04/$1.35; Qwen 3.8 Flash listed $0.15/$0.47 vs live $0.113/$0.382 (all OpenRouter API, 2026-12-1
  Fix: re-pull all OpenRouter prices, rebuild cost table, add tested-on block and one pricing visual.
- `pterodactyl-vs-pelican` (wrong-facts): "Latest panel release Pelican v1.0.0-rc.4" and "remains a release candidate rather than final 1.0.0" -> Pelican 1.0.0 shipped 9 December 2026 (pelican.dev homepage "Latest release 1.0.0, 9 December 2026", checked 2026-12-11); Pterodactyl panel v1.15.3 (30 Nov 2026), Wings v1.13.6 (1 Dec 2026) and panel v2.0.0 (9 Dec 20
  Fix: rewrite release table and "Is Pelican production ready?" for 1.0.0 stable, drop 2027 from title/meta or re-check in 2027
- `orca-vs-t3-code` (wrong-facts): "latest stable is 0.1.11" and FAQ "fix is in nightlies only... Stable 0.1.11 still reads ~/.codex/auth.json and ~/.claude.json" -> stable line moved to 0.1.14 by 5 Dec 2026 (github.com/pingdotgg/t3code/releases/tag/v0.1.14) and December stable builds ship the telemetry fixes, so the nightly-only warning no longer descr
  Fix: update T3 Code version and telemetry-fix status to the current stable, and put the accordions under a final ## FAQ heading
- `unifi-travel-router-review` (wrong-facts): Beryl 7 at $90.99 on 26 Nov 2026 and "within $7 of the UTR / about $7 more than the Beryl AX / for about the same price as a UTR" -> $129.99 official/Amazon price on 2026-12-11 breaks the price-parity verdict; the $90.99 figure is corroborated by no other Nov/Dec source found (settling source: Amazon price history for 
  Fix: re-price all four routers, rewrite the price-parity passages and chart, drop 2027 or re-check in 2027

## Refresh queue (structurally behind, topics still valid)

`hermes-dashboard-guide`, `vercel-eve-ai-agent`, `add-cookie-notice-carrd`, `add-stickey-header-carrd`, `carrd-add-pricing-table`, `best-hermes-dashboards`, `hermes-agent-setup-guide`, `carrd-add-domain`, `carrd-mobile-navbar`, `build-ai-agent-mastra`, `fish-audio-clone-voice`, `fish-audio-vs-minimax`, `carrd-back-to-top-button`, `docmost-docker-install`, `deploy-filebrowser-docker`, `traefik-proxy-docker`, `memos-install`, `dokploy-docker-compose-app`, `sink-install`, `install-wezterm-mac`, `self-hosted-airtable-alternatives`, `sever-monitoring`, `ai-images-mac`, `ai-coding-tools`, `fasthtml-multiple-pages`, `fasthtml-start`, `fasthtml-pydenticai-tools`, `fasthtml-sqlite-db`, `fasthtml-user-auth`, `uv-run-scripts-guide`, `uv-text-to-speech-script`, `add-users-to-docker-container`, `exclude-directories-files-copy-remote-machine`, `podman-vs-docker`, `why-need-home-server`, `setup-nfs-linux`, `setup-samba-linux`, `setup-webdav-nginx`, `searxng-self-host-privacy-search`, `astro-convex-realtime-app`, `carrd-sidebar-menu`, `astro-i18n-localization`, `astro-ssg-build-optimization`, `tanstack-start-dokploy-deploy`, `cognee-self-host`, `convex-self-hosted-benchmark`, `notifuse-self-host-newsletter`, `python-video-intro-editor`, `docker-compose-secrets`, `starship-ghostty-terminal`, `best-mini-pc-proxmox`, `best-tb5-dock-macbook-pro`, `carrd-dark-mode-toggle`, `carrd-popup-modal`, `tugtainer-docker-autoupdate`, `best-mini-pc-home-server`, `carrd-smooth-scroll`, `carrd-testimonial-slider`, `executor-sh-vs-composio`, `gatsby-js-online-courses`, `coolify-install-heroku-alternative`, `deploy-astro-on-vps`, `deploy-uptime-kuma`, `emdash-custom-theme`, `install-plausible-analytics`, `shottr-mac-screenshot-tool`, `add-accordion-carrd`, `best-oh-my-zsh-plugins`, `dockge-install`, `streamlit-vs-nicegui`, `nicegui-get-started`, `flowiseai-install`, `langflow-docker-install`, `langfuse-docker-install`, `ollama-docker-install`, `litellm-docker-install`, `google-adk-openrouter-models`, `hetzner-cloud-review`, `muse-tinyfish-search-fetch`, `opencode-go-plan`, `tinyfish-ai-agents-web-search`, `tinyfish-free-search-coding-agents`, `vibeproxy-ai-subscriptions-guide`, `carrd-countdown-styling`, `clawdbot-setup-guide`, `ai-docker-deploy-skill`, `arcane-docker-install`, `arcane-vs-dockhand`, `smart-tv-custom-home-screen-remove-ads`, `openclaw-alternatives`, `usulnet-docker-install`, `nanobot-setup-guide`, `fish-shell-macos-setup`, `fish-shell-starship-prompt`, `fish-shell-vs-zsh`, `best-fish-shell-plugins`, `best-open-source-grok-bot-alternatives`, `nullclaw-deploy-guide`, `fish-shell-abbreviations-vs-aliases`, `hex-dictation`, `openclaw-ollama-local-models`, `openclaw-security-guide`, `fish-shell-syntax-highlighting`, `fish-shell-themes-prompts`, `fish-shell-vs-bash-vs-zsh`, `install-fish-shell-ubuntu`, `self-hosted-apps-cloudflare-workers`, `modern-web-guidance-legacy-scan`, `install-uptime-kuma`, `secure-cloudpanel`, `openfang-setup-guide`, `woocommerce-admin-dashboard`, `bunny-stream-guide`, `nas-build-under-500`, `ivanky-fusiondock-ultra-review`, `vps-ai-coding-setup`, `block-ads-malware-dns-protection`, `nextdns-review`, `herdr-agent-multiplexer`, `mirage-virtual-filesystem-ai-agents`, `coolify-v5-self-hosted-paas-review`, `traceway-self-host-guide`

## Per-article findings

### Shard 01 findings

### plausible-tool (backlog #1)
- Verdict: ok
- Priority: low
- Checked: CE v3.2.2 still latest CE release (github.com/plausible/community-edition releases, checked 2026-12-11); article deliberately omits exact Cloud prices and links to plausible.io pricing, so no stale price claim; Stats API v2 `POST /api/v2/query` and CE cloud-only feature table sourced to self-hosting docs checked 2026-11-23 in article.
- Wrong/outdated: none found
- Missing: none notable (FAQ last with 8, 7 inline images, tested-on CE v3.2.2 with dated screenshots, internal links valid per mechanical.json)
- Fix needed: none

### screen-studio-review (backlog #2)
- Verdict: minor
- Priority: low
- Checked: subscription model and no one-time license for new buyers match screen.studio pricing page (checked 2026-12-11, $29/mo or $9/mo billed yearly there); article omits exact prices and links to pricing page, so pricing is not stale. Feature table through 4.1.0 (2026-10-21) matches vendor changelog entries.
- Wrong/outdated: article updated for v4/4.1 only; vendor released 4.2.1 on 2026-12-01 (screen.studio/changelog timestamp 1796083200000 = 2026-12-01, checked 2026-12-11), which adds MCP server and other items the review does not mention. Not false, just one minor release behind.
- Missing: note that the export wall inside the app is untested here is disclosed in article; no other gap (FAQ last with 8, 4 inline images)
- Fix needed: add a dated 4.2.1 note or re-check line, or leave until next review pass

### upload-directory-oci-bucket-python (backlog #3)
- Verdict: minor
- Priority: low
- Checked: pinned `oci==2.192.0` was newest on PyPI on 2026-11-23 as claimed; PyPI now lists 2.194.0 (pypi.org/pypi/oci/json, checked 2026-12-11), so the pin still installs but is two releases behind. Tested-on block (Python 3.12.3, fake Object Storage API, no real bucket) is disclosed. Oracle price list confirms 10 GB/month free allowances context (oracle.com/cloud/price-list via search, 2026-12-11).
- Wrong/outdated: free-tier nuance missing: the separate 10 GB Standard + 10 GB Archive allowances apply to paid/trial accounts; lapsed Always Free accounts get a combined cap (docs.oracle.com Always Free Resources, checked 2026-12-11). Article wording is not wrong for its stated source but incomplete for lapsed-trial readers.
- Missing: none notable (FAQ last with 8, prerequisites, dry-run, verify, failure modes, rollback, cost notes all present; 2 inline images)
- Fix needed: bump OCI pin after a re-run or keep pin with dated note; add one line on the Always Free combined cap

### fix-kernel-panic-unable-mount-root-fs (backlog #4)
- Verdict: minor
- Priority: low
- Checked: commands (`update-initramfs -c/-u -k`, `update-grub`, `lsinitramfs`, `apt-mark hold`) are evergreen Ubuntu/Debian initramfs-tools operations and match the linked kernel/initramfs-tools sources in article; claims spot-checked, none load-bearing found wrong on 2026-12-11. Description is 144 chars (mechanical flag desc144ch).
- Wrong/outdated: none factual found. The worked example is the author's May 2023 Ubuntu 22.04 / kernel 5.15.0-71 case; there is no near-top tested-on block naming a current Ubuntu/Debian version and test date for the 2026-11-23 refresh.
- Missing: tested-on/version block near top; description slightly under the usual length band. Otherwise complete (diagnosis table, chroot steps, verify, rollback, prevention, FAQ last with 8, 3 inline images)
- Fix needed: add a short tested-on note (OS, date, method) or state commands were re-checked against current initramfs-tools docs on the lastmod date; lengthen description

### updating-container-docker-compose (backlog #5)
- Verdict: minor
- Priority: low
- Checked: update flow (`pull`, `up -d`, `--wait`, `--remove-orphans`, digest rollback) matches current Compose behavior; lab versions stated in article are Docker 29.2.1 / Compose v5.0.2 (live latest Compose tag is v5.8.1, github.com/docker/compose tags, checked 2026-12-11), but article presents these as lab versions with real output, not as latest. Claims spot-checked, none load-bearing found wrong.
- Wrong/outdated: none factual found
- Missing: FAQ has 9 items, one over the 6-8 standard (mechanical FAQcount9). Otherwise complete (backups, verify, rollback, locally built images, 2 inline images, FAQ last)
- Fix needed: merge or drop one FAQ item to bring FAQ to 8

### fix-ssh-too-many-authentication-failures (backlog #6)
- Verdict: ok
- Priority: low
- Checked: `MaxAuthTries` default 6 matches sshd_config(5) (man.openbsd.org, checked 2026-12-11); OpenSSH 9.8 `PerSourcePenalties` behavior (5 s per failed login, drop once over 15 s) matches 9.8 release notes summary (openssh.com/txt/release-9.8 linked in article, cross-checked 2026-12-11). Tested-on block near top: OpenSSH 9.6p1 client on Ubuntu 24.04, 10.0p2 server in Debian 13 container.
- Wrong/outdated: none found
- Missing: no inline images (mechanical flag), but the `ssh -v` debug output blocks serve as the visual evidence a reader needs; FAQ last with 8, prerequisites/verify/failure modes covered
- Fix needed: none

### cleanup-all-docker-things (backlog #7)
- Verdict: ok
- Priority: low
- Checked: safe order (system df, containers, images, volumes, networks, build cache) and named-volume warning match `docker system prune` / `docker volume prune` documented behavior; lab Engine 29.10.1 / Compose v5.8.0 stated as lab versions, not latest claims (live docker-ce repo now at 29.10.2 for noble/jammy arm64, download.docker.com, checked 2026-12-11). Claims spot-checked, none load-bearing found wrong.
- Wrong/outdated: none found
- Missing: none notable (FAQ last with 8, 1 inline diagram, real output, backup warning before any removal)
- Fix needed: none

### opnform-open-source (backlog #8)
- Verdict: minor
- Priority: low
- Checked: hosted pricing in article ($25/$29 Pro, $67/$79 Business, $220/$250 Enterprise, $1,999/yr self-hosted Enterprise) matches opnform.com/pricing and repo plans.php (checked 2026-12-11). Article ran v2.8.7 as latest on 2026-11-27 with Docker 29.2.1 / Compose v5.0.2 lab disclosure.
- Wrong/outdated: v2.8.7 was latest on 2026-11-27 as claimed, but GitHub now lists 2.8.8 (github.com/OpnForm/OpnForm releases, checked 2026-12-11); the dated claim is not false, just one patch behind.
- Missing: none notable (FAQ last with 6, within the 6-8 band; 6 inline images; Compose setup, backups, upgrades, failure modes present)
- Fix needed: bump ran-version line to 2.8.8 after a smoke run, or keep dated wording (already dated, so low urgency)

### install-docker-ubuntu-arm (backlog #9)
- Verdict: minor
- Priority: low
- Checked: Docker apt repo dists list includes jammy, noble, resolute (26.04 LTS) and stonking (26.10) with arm64 columns (download.docker.com/linux/ubuntu/dists/, checked 2026-12-11), matching the article's supported-version table read 2026-11-27. Newest docker-ce in noble/jammy arm64 Packages is now 5:29.10.2 (checked 2026-12-11); Compose v5.8.1 in article matches latest Compose tag v5.8.1.
- Wrong/outdated: version table says newest docker-ce 5:29.10.1 on 2026-11-27; repo now serves 29.10.2. Dated claim, commands unchanged.
- Missing: disclosure is honest that outputs were captured 2026-11-27 in x86_64 Ubuntu 24.04/22.04 containers, not on ARM hardware, with arm64 checked by URL. A real ARM run would close this gap. Otherwise complete (FAQ last with 8, checks, upgrade/rollback, uninstall)
- Fix needed: update version table after next repo check; ideally add one real ARM host run

### compare-folders-content-differences (backlog #10)
- Verdict: ok
- Priority: low
- Checked: lab versions stated near top (GNU diffutils 3.10, git 2.43.0, rsync 3.5.1, Ubuntu 24.04 container, checked 2026-11-27 in article); `diff -rq`, `git diff --no-index --name-status` exit codes and rsync dry-run trailing-slash behavior are stable coreutils/git/rsync semantics. Claims spot-checked, none load-bearing found wrong on 2026-12-11.
- Wrong/outdated: none found
- Missing: no inline images (mechanical flag), but real terminal output blocks cover every step; FAQ last with 8, failure modes and exit-status-in-scripts sections present
- Fix needed: none

### fix-rpmdb-error-bdb0087-db_runrecovery (backlog #11)
- Verdict: ok
- Priority: low
- Checked: backend table matches Red Hat docs: RHEL 9 moved rpmdb to sqlite (RHEL 9.0 release notes linked in article); systems run stated near top (CentOS 7.9 rpm 4.11.3, RHEL 8.10 rpm 4.14.3, Rocky 9.9/Amazon Linux 2023 rpm 4.16.1.3). `rm -f /var/lib/rpm/__db.*` then `rpm --rebuilddb` sequence is the documented Berkeley DB recovery. None load-bearing found wrong on 2026-12-11.
- Wrong/outdated: none found
- Missing: none notable (diagnose-first flow, Packages-file repair, sqlite-era section, FAQ last with 8, 1 inline flow diagram)
- Fix needed: none

### oha-website-load-testing (backlog #12)
- Verdict: ok
- Priority: low
- Checked: oha 1.17.0 is still the latest GitHub release (github.com/hatoo/oha/releases, checked 2026-12-11); article's star count (10,758) and Homebrew formula version are explicitly dated 2026-11-27. Flag reference, latency-correction and JSON CI gating sections match the 1.17.0 feature set described.
- Wrong/outdated: none found (star count will drift, but it is dated in article)
- Missing: none notable (FAQ last with 8, 1 inline image, real output, oha vs k6 comparison, permissions section)
- Fix needed: none

### agno-squad (backlog #13)
- Verdict: minor
- Priority: medium
- Checked: code checked block states Agno 3.2.1 / Streamlit 1.67.0 on 2026-11-27 with no model call made (disclosed). PyPI now lists agno 3.3.3 and streamlit 1.68.0 (pypi.org, checked 2026-12-11), and the tutorial installs with `agno[sqlite]>=3.2.1`, so a fresh install pulls a newer, unverified Agno.
- Wrong/outdated: no false claim found for 3.2.1 as tested; risk is drift: Agno 2.0/3.x renamed many Agent/Team parameters (article's own table), so 3.3.x could break the code unverified in article. Source that would settle it: re-run the tutorial venv against agno 3.3.3.
- Missing: none structural (FAQ last with 8, 6 inline images, failure-mode section, cost-in-model-calls section, internal links from single-agent tutorial)
- Fix needed: re-check code against current Agno (3.3.3 on 2026-12-11) and update the checked-against versions, or pin `agno==3.2.1` in the uv add line

### google-adk-start (backlog #14)
- Verdict: minor
- Priority: low
- Checked: Tavily free plan 1,000 credits/month, basic search 1 credit, advanced 2 (tavily.com/pricing and help.tavily.com, checked 2026-12-11) matches article cost section. Article states google-adk 2.15.1 on 2026-11-25 with real output and no model call (disclosed, callback screenshot).
- Wrong/outdated: PyPI now lists google-adk 2.16.1 (pypi.org/pypi/google-adk/json, checked 2026-12-11); article's `google-adk>=2.15.1` pin will pull the newer release unverified. Dated version claim itself was correct on its date.
- Missing: none notable (FAQ last with 8, 4 inline images, failure modes, session-service table, no-key check path)
- Fix needed: re-run quick check on 2.16.x and update version lines, or pin `google-adk==2.15.1`

### fix-rpm-transaction-lock-waiting (backlog #15)
- Verdict: ok
- Priority: low
- Checked: tested-on table near top (Rocky 9.9 rpm 4.16.1.3, Rocky 8.10 rpm 4.14.3, CentOS 7.9 rpm 4.11.3, Rocky 10.3 rpm 4.19.1.1, run 2026-11-27 in article); lock semantics (`fcntl` on .rpm.lock, never delete the file) and Rocky 10 `/usr/lib/sysimage/rpm` path are consistent with rpm/dnf behavior. None load-bearing found wrong on 2026-12-11.
- Wrong/outdated: none found
- Missing: none notable (FAQ last with 8, 1 inline image, holder table incl. PackageKit/Ansible not run in lab and labeled as such, post-wait rpmdb check)
- Fix needed: none

### Shard 02 findings

# Shard 02 findings (backlog #16-30, checked 2026-12-11)

### asus-rog-strix-oled-xg32ucwg-review (backlog #16)
- Verdict: ok
- Priority: low
- Checked: ASUS official spec page (rog.asus.com) and manual PDF on 2026-12-11: 31.5in 4K WOLED, 165Hz at 4K / 330Hz at 1080p, 15W USB-C PD, 250 cd/m2 SDR / 1,300 cd/m2 HDR peak, all match the specs table. Hands-on framing is dated (first week before 2025-09-26, MacBook Pro M1), ratings table present, no price figures invented.
- Wrong/outdated: none found
- Missing: none notable (single inline photo plus video review; FAQ 6 items, last H2)
- Fix needed: none

### choose-domain-name (backlog #17)
- Verdict: ok
- Priority: low
- Checked: Registrar table dated 2026-11-23 in article; live spot-check 2026-12-11 confirms Porkbun free WHOIS privacy on every eligible extension (porkbun.com/products/whois_privacy) and Cloudflare Registrar at-cost model (developers.cloudflare.com/registrar). RDAP/whois steps, trademark check, transfer, failure modes and expiry sections all present.
- Wrong/outdated: none found
- Missing: none notable (FAQ 8, last H2; 4 inline images)
- Fix needed: none

### cloudpanel-varnish-cache (backlog #18)
- Verdict: minor
- Priority: low
- Checked: CloudPanel changelog (cloudpanel.io/docs/v2/changelog, 2026-12-11): v2.5.4 (2026-07-01) is still the latest entry, matching the article's "current release is 2.5.4 (July 2026)". Varnish docs pages confirm turn-key integration, settings page and /etc/varnish/default.vcl path. Guide has prerequisites, hit/miss verification, failure modes and rollback.
- Wrong/outdated: Legacy migration one-liner runs `php8.1 /tmp/enable-varnish.php` (line 105); on a current 2.5.x install the php8.1 binary name is unverified and may not exist. Source that would settle it: a fresh 2.5.4 box `ls /usr/bin/php*`.
- Missing: no dated tested-on line near the top (versions are stated, but OS/test date are not); no `testedOn` frontmatter
- Fix needed: verify/fix the php binary in the pre-2.1 migration snippet; add a one-line tested-on note

### pangolin-cloudflare-tunnels-alternative (backlog #19)
- Verdict: minor
- Priority: low
- Checked: GitHub tags via `git ls-remote` 2026-12-11: latest Pangolin release is now 1.28.3 (1.28.2 released 2026-12-08), stars 24,209 via GitHub API, vs article's 1.27.1 / 24,016 stars dated 2026-11-27. Cloudflare Tunnel upload limits (100MB Free/Pro, 200MB Business) as cited from Cloudflare docs remain the documented figures.
- Wrong/outdated: "Version 1.27.1 runs three containers" and the 24,016-star count are superseded (1.28.3 / 24,209 on 2026-12-11, github.com/fosrl/pangolin/releases). Article dates the check, so this is drift, not fabrication.
- Missing: none notable (installer, DNS, firewall, backup/update, VPS-down section all present; FAQ 7)
- Fix needed: bump version/star figures or re-pin wording to "tested on 1.27.1"

### coolify-vs-dokploy-vs-kamal-2 (backlog #20)
- Verdict: minor
- Priority: low
- Checked: GitHub API 2026-12-11: Coolify 68,181 stars (article ~67,000), Dokploy 39,030 (article ~38,800), Kamal 14,803 stars, latest tags v4.7.9/v4.8.0-rc.1 (Coolify), v0.31.11 (Dokploy), v2.12.0 (Kamal). Year in meta_title is legitimate: article states the table was checked on 2026-11-28 against the GitHub API and project docs.
- Wrong/outdated: Star counts in prose and the Nov 28 stats chart image have drifted by 1-2k stars in two weeks; no load-bearing reversal (ordering unchanged).
- Missing: none notable (proxy/RAM/cost table near top, per-tool sections, FAQ 6 last)
- Fix needed: refresh star numbers/chart when next touching; idle-RAM figures remain author-measured and unverifiable from docs

### best-cheap-models-hermes-agent (backlog #21)
- Verdict: wrong-facts
- Priority: high
- Checked: OpenRouter models API (openrouter.ai/api/v1/models) on 2026-12-11 vs article table dated 2026-11-27 (M4 row 2026-12-04). Still matching: MiniMax M4 $0.80/$3.10, MiniMax M3 $0.30/$1.20, GLM 5.3 $0.07/$1.40, MiMo V2.6 Pro $0.44/$0.87. Title year 2026 is legitimate (re-checked Dec 2026).
- Wrong/outdated: DeepSeek V4.1 Flash now $0.09/M input, $0.36/M output (article: $0.05/$0.20, called "cheapest"); GLM 5.3 Flash now $0.105/$0.34 (article: $0.15/$0.50, called best value at that price); Qwen 3.8 Flash now $0.113/$0.382 (article: $0.15/$0.47); MiniMax M3.1 Flash now $0.075/$0.30 (article: $0.15/$0.60 "half price off-peak"); DeepSeek V4 Pro now $0.64/$1.57 (article: $0.88/$1.51). Consequence: among the nine listed, GLM 5.3 input ($0.07) now undercuts DeepSeek V4.1 Flash ($0.09), so the "cheapest" pick in the intro and table is wrong today. Source: OpenRouter API, 2026-12-11.
- Missing: no inline images (pricing table carries the visuals; acceptable but flagged); prices will keep drifting, article already dates them
- Fix needed: re-pull all nine OpenRouter prices, recompute the cheapest/best-value picks, update intro, table and per-model sections together

### codex-app-any-model (backlog #22)
- Verdict: ok
- Priority: low
- Checked: 2026-12-11: Z.AI docs confirm GLM Coding Plan starting at $18/month (docs.z.ai/devpack/overview); MiniMax M Plan page shows $220/year billed annually as the entry tier (minimax.io/m-plan); Xiaomi Token Plan Lite $6/month (mimo.mi.com/docs/en-US/price/token-plan); OpenCode Go $10/month and Go Plus $40/month (opencode.ai/docs/console/go). Codex custom-provider shape (`[model_providers.<id>]`, `wire_api = "responses"`) matches current Codex config docs coverage found in search. The model-picker image is captioned as a mockup, per rules.
- Wrong/outdated: none found (plan prices are dated in article to 2026-11-28)
- Missing: none notable (broken-setup section, feature limits vs OpenAI account, FAQ 7 last)
- Fix needed: none

### hermes-dashboard-guide (backlog #23)
- Verdict: refresh
- Priority: medium
- Checked: Hermes Agent GitHub releases API 2026-12-11: latest release is v1.0.2 (published 2026-12-10/11, mostly desktop-build parity per release notes). Current docs on main still document the web dashboard on port 9119 (github.com/NousResearch/hermes-agent web-dashboard.md), so the core setup is not dead. Article pins itself to v0.23.4 (November 2026) and its title year 2026 was legitimate at the 2026-11-27 re-check.
- Wrong/outdated: "As of v0.23.4" version framing is superseded by the 1.0.x line shipped 2026-12-10; whether the machine-level dashboard move, sign-in gate and gateway Webapp (port 9120) behave identically on 1.0.x is unverified in the article.
- Missing: re-check against 1.0.x for dashboard flags, auth providers and the systemd/gateway migration section; `testedOn` frontmatter absent (version stated in text only)
- Fix needed: run the dashboard flow on Hermes 1.0.x, update the version pin and any changed flags/ports, keep or drop the title year based on that re-check

### s3-bucket-filesystem-vps (backlog #24)
- Verdict: ok
- Priority: low
- Checked: `git ls-remote --tags` 2026-12-11: ZeroFS latest v2.3.7 and JuiceFS latest v1.4.2, both matching the comparison table. Bunny limits/pricing claims are linked to bunny.net docs; lab results are dated 2026-11-28 and attributed to a local MinIO lab, not presented as Bunny measurements.
- Wrong/outdated: none found
- Missing: none notable (prerequisites, both mount paths, systemd units, troubleshooting, FAQ 8 last)
- Fix needed: none

### block-ads-manifest-v3-nextdns (backlog #25)
- Verdict: ok
- Priority: low
- Checked: NextDNS pricing page (nextdns.io/pricing, 2026-12-11): Free 300,000 queries/month, Pro $1.99/month unlimited, matching the article (article quotes euro pricing, region-dependent). Chrome's official MV2 deprecation timeline confirms the end state the article describes (MV2 disabled everywhere, remaining MV2 extensions removed from the Web Store in 2026).
- Wrong/outdated: none found in the load-bearing claims; the exact "Chrome 150 stable June 2026 / 151 July 2026" month attribution was not independently confirmed against a Chrome release post, only the timeline end state
- Missing: none notable (extension vs DNS table, per-device setup, YouTube-ads limit honesty section, FAQ 8 last)
- Fix needed: none; optionally cite the Chrome release posts for the 150/151 months

### tanstack-start-bunny-database-drizzle (backlog #26)
- Verdict: ok
- Priority: low
- Checked: npm registry 2026-12-11: @tanstack/react-start latest 1.170.1 (article run: 1.169.7 on 2026-11-28, dated in text); drizzle-kit `rc` dist-tag is 1.0.0-rc.6, matching the article. Bunny Database limits confirmed live: 50 databases, 1 GB each, public preview (bunny.net/docs/database/limits). Article honestly states migrations were re-run against a local libSQL server standing in for Bunny, with dashboard steps from Bunny's docs/UI.
- Wrong/outdated: none found; TanStack version drift is one minor release and the article dates its run
- Missing: none notable (prereqs, verify via HTTP API, VPS deploy section, troubleshooting, FAQ 8 last)
- Fix needed: none

### astro-db-bunny-database (backlog #27)
- Verdict: ok
- Priority: low
- Checked: npm registry 2026-12-11: @astrojs/db latest is still 0.21.3; Astro 7.0.0 release notes (github.com/withastro/astro) confirm @astrojs/db deprecated in 6.4.5 and removed in 7.0. Article's Astro 7.4.14 failure capture is dated 2026-12-06 (astro latest is now 7.5.1, patch drift only). Bunny public-preview limits match bunny.net/docs/database/limits.
- Wrong/outdated: none found
- Missing: none notable (Astro 6 path and Astro 7 Drizzle path both covered and labelled, FAQ 8 last)
- Fix needed: none

### vercel-eve-ai-agent (backlog #28)
- Verdict: refresh
- Priority: medium
- Checked: npm registry 2026-12-11: eve 1.5.0 (2026-11-25, the article's pin) has been followed by 1.7.0 (2026-12-03), 1.8.0, 1.9.0, 1.10.0 (2026-12-07) and 1.11.0 (2026-12-10).
- Wrong/outdated: The pin notice itself is honest, but the body repeatedly instructs `npx eve@latest init`, `npm install eve@latest ai zod` and a prompt telling an agent to scaffold with `@latest` (lines 21, 93, 113, 143, 512), which today installs 1.11.0, six releases past the tested 1.5.0, across a framework whose 1.0 already renamed most session events.
- Missing: re-verification of scaffold/commands/session-stream field names on current 1.x; Node 26 engine note may also have moved
- Fix needed: either pin every command to the tested version or re-run the tutorial on current eve and update the pin, commands and stream-event names together

### monitor-cpu-usage-and-send-email-alerts-in-linux (backlog #29)
- Verdict: ok
- Priority: low
- Checked: Article-internal evidence re-run 2026-12-06: lab captures show the three-run sequence (alert at 99%, cooldown silence, recovery mail), honestly discloses the stand-in sendmail and isolated namespace, and gives the real-relay caveat (`echo test | /usr/sbin/sendmail` check). ps_mem 3.14/upstream facts and msmtp-mta package claims are sourced to upstream/package pages in text. All internal links resolve (mechanical broken_links empty; `/sever-monitoring/` is the real slug).
- Wrong/outdated: none found
- Missing: cover is an old JPEG (`cpu_monitoring.jpeg`) rather than a WebP cover per current image rules; FAQ 8 last, failure modes and systemd-timer alternative present
- Fix needed: none required; optionally swap the legacy JPEG cover for a WebP

### install-nodejs-using-nvm-macos-ubuntu (backlog #30)
- Verdict: ok
- Priority: low
- Checked: nodejs.org dist index 2026-12-11: Node 26 (Lithium) is current LTS, v26.15.0 dated 2026-12-07, consistent with the article's 2026-12-06 run (v26.14.0). `git ls-remote` shows nvm v0.41.0 is still the latest tag, matching the install script URL. Ubuntu package table is dated 2026-12-06 from packages.ubuntu.com; captures are dated and run in a throwaway home.
- Wrong/outdated: none found
- Missing: none notable (.nvmrc, version switching, shell-startup cost, troubleshooting, FAQ 8 last)
- Fix needed: none

### Shard 03 findings

# Shard 03 findings (audit date 2026-12-11)

### tinyfish-free-firecrawl-alternative (backlog #31)
- Verdict: wrong-facts
- Priority: high
- Checked: TinyFish free allowances 1,000 fetched URLs/day and 12,000 searches/day at $0 Wallet (tinyfish.ai/pricing and docs.tinyfish.ai, live 2026-12-11); Firecrawl Standard $83/month billed yearly for 100,000 credits and JSON mode +4 credits/page (firecrawl.com/pricing and Firecrawl billing docs, live 2026-12-11); Proxyway protected-site success 33.69% at 2 rps, article says roughly 34% (proxyway.com/research/web-scraping-api-report-2025, live 2026-12-11).
- Wrong/outdated: "Enhanced mode adds another 4 credits" -> Firecrawl billing docs charge +0 credits for Enhanced proxy/proxy escalation; only JSON/Question/Highlight adds +4 (docs.firecrawl.dev/billing, live 2026-12-11) -> The cost example "100,000-credit Standard plan could deliver as few as 11,000 usable pages" is wrong: JSON plus Enhanced costs 5 credits/page, so about 20,000 pages, not 11,000. WebVoyager 91.1% and Mind2Web 89.9% are vendor-reported via Mersault with no independent source linked in article: unverified in article.
- Missing: FAQ is not last (Bottom line H2 follows it) and has only 5 items, need 6-8; 0 internal links; 0 inline images (no UI/pricing screenshot for a pricing-led comparison); no dated tested block for the first-person Firecrawl/TinyFish use claims.
- Fix needed: Correct Enhanced-mode credit cost and the 11,000-page example, move/expand FAQ to last with 6-8 items, add internal links and at least one pricing/UI visual, add tested-on line.

### best-astrojs-online-courses (backlog #32)
- Verdict: minor
- Priority: low
- Checked: Learn Astro $150 one-time (learnastro.dev homepage banner, fetched 2026-12-11; $50 student price in its FAQ is not mentioned in article); Astro 7.0.0 published 2026-06-22 (npm registry time field, checked 2026-12-11), matching article; Scrimba Pro annual-plan price $24.50/month against article "$49 a month list" (scrimba.com/articles/how-to-learn-astro-2026, live 2026-12-11) so the list-price framing is defensible.
- Wrong/outdated: "7.4.14 is the current release" was true on 2026-12-06 but Astro 7.5.0 shipped 2026-12-10 and 7.5.1 on 2026-12-11 (npm registry, checked 2026-12-11). Title/meta say 2027 while lastmod is 2026-12-06: year-ahead framing, not a 2027 re-check.
- Missing: No tested-on block, but this is a course roundup and version-taught per course is the substitute; student discount for Learn Astro omitted.
- Fix needed: Drop 2027 from title/meta or keep only with a real re-check, update the "current Astro release" line, optionally add the $50 student price.

### deploy-astrojs-cloudflare (backlog #33)
- Verdict: minor
- Priority: low
- Checked: Pages free plan 500 builds/month, 1 concurrent build (developers.cloudflare.com/pages/platform/limits, live 2026-12-11), matches article; Astro Node floor: npm astro@7.5.1 engines require node >=22.23.4 (registry.npmjs.org/astro/latest, 2026-12-11), so article advice to move .node-version from 22.12.0 to 22.23.4+ is still correct; Cloudflare docs recommending Workers for new projects is stated consistently with Astro Cloudflare guide direction.
- Wrong/outdated: "Astro 7.4.14" references are a 2026-12-06 snapshot; current is 7.5.1 (2026-12-11). Title and meta_title carry 2027 with lastmod 2026-12-06.
- Missing: No tested-on block near top (no dated Astro/Node/Wrangler run stated in intro); FAQ (8), 11 inline images, 20 internal links otherwise complete.
- Fix needed: Add tested-on line (Astro, Node, Wrangler, date), drop 2027 from title/meta or re-check in 2027, refresh 7.4.14 mentions.

### link-github-with-ssh-maco-linux (backlog #34)
- Verdict: minor
- Priority: low
- Checked: Intro states every terminal output comes from a real run on 2026-12-06 in a throwaway HOME on Ubuntu with OpenSSH 9.6p1 (article line 23); standard ed25519/ssh-agent/ssh -T git@github.com flow spot-checked, no load-bearing error found. Claims spot-checked, none load-bearing found wrong.
- Wrong/outdated: none found for the Linux path. macOS-specific steps (Keychain UseKeychain handling) are presented for macOS but the dated run is Ubuntu only, so those steps are unverified on a Mac in article.
- Missing: Explicit note that macOS steps were not run on macOS (or a short macOS run note); FAQ 8 last and 10 inline images are fine.
- Fix needed: Add one line marking macOS steps as untested-on-macOS in this run, or run them on macOS and date it.

### astro-7-faster-builds (backlog #35)
- Verdict: ok
- Priority: low
- Checked: Benchmark is explicitly dated and versioned in body (743-page July run Astro 6 103s to 7.0.4 46.9s; 2,989-page 2026-11-28 run on 7.4.11, 313s cold / 98s warm, Node v24.17.0, Bun 1.3.14, machine specs stated); Node floor progression 22.12.0 -> 22.22.0 -> 22.23.4 consistent with npm engines for astro 7.5.1 (node >=22.23.4, registry 2026-12-11). Own-site timing claims are not externally reproducible; treated as dated first-party lab numbers, internally consistent between description, tables and chart caption.
- Wrong/outdated: none found. Astro 7.5.1 existing on 2026-12-11 does not falsify a dated 7.4.11 benchmark.
- Missing: none notable (FAQ 8 last, 6 images, related links present).
- Fix needed: none.

### cognee-vs-hindsight (backlog #36)
- Verdict: minor
- Priority: low
- Checked: Snapshot is dated 2026-11-28 in article (stars Cognee 33,681 / Hindsight 63,932; latest Cognee v1.6.11 2026-11-26, Hindsight v1.3.0 2026-11-24). Live tags on 2026-12-11: Cognee v1.6.12, Hindsight v1.3.2 (git ls-remote --tags, 2026-12-11). Benchmarks are attributed in article: Hindsight 94.6% LongMemEval-S vendor-reported, Cognee BEAM 0.79 self-reported, no LongMemEval score published.
- Wrong/outdated: Latest-release and star snapshot superseded within two weeks (above). Internal inconsistency: Hindsight bank screenshot caption says version 1.2.3 while table lists 1.3.0 as latest, screenshot predates table.
- Missing: none structural (FAQ 8 last, 7 images). Star counts will keep drifting; dated label is present.
- Fix needed: Refresh the dated snapshot (stars, releases, screenshot version caption) or keep date label and accept staleness.

### add-cookie-notice-carrd (backlog #37)
- Verdict: refresh
- Priority: medium
- Checked: Carrd Pro Standard $19/year and Embed element requiring Pro Standard or higher (carrd.co/pro and carrd.com/docs/pro/plans, live 2026-12-11) correct. Code does what text says (365-day cookie_consent cookie, no script blocking) and article honestly lists that limitation.
- Wrong/outdated: "Black Friday 2026: Carrd Pro is 40% off with code BF2026" promo line is stale on 2026-12-11 (Black Friday has passed). Title is Title Case ("Upgrade Your Carrd.co Website With A Cookie Notice in Minutes", 61ch) and description is thin promo copy; 18 em/en dashes in prose per mechanical scan.
- Missing: No FAQ at all (need last H2, 6-8 items); only 1 relative internal link (related list uses absolute bitdoze.com URLs); no tested-on/date note for Carrd editor steps; 1 inline image only.
- Fix needed: Add FAQ section last, remove BF2026 promo line, sentence-case title, replace em dashes, add 2-3 relative internal links to other Carrd tutorials.

### add-stickey-header-carrd (backlog #38)
- Verdict: refresh
- Priority: medium
- Checked: Pro Standard $19/year and Pro Plus $49/year (carrd.co/pro, live 2026-12-11) correct; CSS approach (fixed container, spacer Divider, page padding 0, container ID via inspect on Standard vs Advanced Settings on Plus) internally coherent and troubleshooting covers overlap/flicker/z-index traps. Claims spot-checked, none load-bearing found wrong.
- Wrong/outdated: "Black Friday 2026 ... code BF2026" line stale on 2026-12-11. slug itself misspells sticky as stickey (URL kept, noted only). 9 em/en dashes, description 135ch, no meta_title.
- Missing: No FAQ (need last H2, 6-8 items); short at 1,129 words; only 1 relative internal link plus absolute-URL tutorial list at top; no tested-on note; 1 inline image.
- Fix needed: Add FAQ last, remove BF2026 line, dash cleanup, add meta_title, convert tutorial list to relative internal links.

### astro-vs-nextjs-vs-tanstack-start-which-wins (backlog #39)
- Verdict: minor
- Priority: low
- Checked: Vercel Pro $20 per seat/month (vercel.com/pricing, live 2026-12-11) correct. Dated snapshot in FAQ ("On November 28, 2026 the stable releases were Astro 7.4.13, Next.js 16.4.6, TanStack Start 1.169.7") was accurate then: next@16.4.6 published 2026-11-09 per npm registry (checked 2026-12-11).
- Wrong/outdated: By 2026-12-11 currents are Astro 7.5.1 (2026-12-11), Next.js 16.5.1 (2026-12-07) and @tanstack/react-start 1.170.1 (npm registry latest, 2026-12-11). Title asks "Which wins in 2027?" with lastmod 2026-11-30. The $1,180/month Vercel estimate at 50K MAU is labeled an estimate in article: unverified in article, no calculator/source linked.
- Missing: none structural (FAQ 8 last, 15 links, 4 images). JS bundle comparison (135 KB Next.js 16.4.2 vs 109 KB TanStack 1.169.3, Oct 2026) is attributed in article.
- Fix needed: Update dated version snapshot, drop or justify 2027 in title, link the hosting-cost estimate method.

### pi-coding-agent-setup-guide (backlog #40)
- Verdict: minor
- Priority: medium
- Checked: @earendil-works/pi-coding-agent 1.8.0 published 2026-12-03 and Node >=22.19.0 required (npm registry, checked 2026-12-11), matching article's dated 1.8.0 screenshots. Old @mariozechner/pi-coding-agent deprecated at 0.73.1 (npm, live 2026-12-11). OpenRouter live API 2026-12-11: minimax/minimax-m3 $0.30/$1.20 per 1M matches article exactly.
- Wrong/outdated: Current Pi is 1.9.1 (1.9.0 on 2026-12-09, npm registry 2026-12-11), article installs 1.8 and description says "Install Pi coding agent 1.8". OpenRouter table dated 2026-12-06 now stale for two models: qwen/qwen3.7-plus article $0.32/$1.28 vs live API $0.2208/$0.8808; deepseek/deepseek-v4-pro article $0.89/$1.51 vs live $0.64403/$1.5722 (openrouter.ai/api/v1/models, 2026-12-11).
- Missing: none structural (FAQ 8 last, 10 images, 18 links); price table already carries a dated "prices move" note.
- Fix needed: Bump guide to 1.9.x (re-screenshot --version), refresh OpenRouter price rows from live API on edit date.

### chatto-self-hosted (backlog #41)
- Verdict: minor
- Priority: medium
- Checked: EU Parliament 2026-07-09 Chat Control vote numbers in article (276 favour, 314 against, 17 abstentions, rejection needed absolute majority) match europarl.europa.eu press release reporting via live search 2026-12-11. Chatto v0.6.0 exists (github.com/chattocorp/chatto releases, live 2026-12-11). Lab run dated 2026-11-28 near top (4-container stack, 105 MiB idle) with version named.
- Wrong/outdated: Mattermost table cell "Professional listed at $10/user/mo" -> mattermost.com/pricing now shows Professional as contact-sales with no public per-user price; $10/user/month traces to an older Mattermost Cloud document (mattermost.com/pricing and docs.mattermost.com/editions, live 2026-12-11). Entry free tier with SSO and 10,000-message cap in article is correct per same docs. Chatto current release now v0.6.1 tag (git ls-remote 2026-12-11) vs article "Current release is 0.6.0" dated 2026-11-26. "~3,000 GitHub stars" unverified in article (no dated source shown). Slack "$7.25 to $15 per user/mo" unverified in article.
- Missing: none structural (FAQ 8 last, 11 images, 13 links).
- Fix needed: Fix Mattermost Professional price cell to contact-sales, date or drop star count and Slack range, note 0.6.1 if re-checked.

### enable-command-autocomplete-in-zsh (backlog #42)
- Verdict: minor
- Priority: low
- Checked: zsh-autosuggestions latest tag v0.7.1 (git ls-remote --tags zsh-users/zsh-autosuggestions, 2026-12-11) matches article; dated 2026-12-06 run with uv 0.9.28 for compinit/_comps behaviour is stated mid-article. compinit dump-cache qualifier and Oh My Zsh custom-plugin priority claims spot-checked in context, none load-bearing found wrong.
- Wrong/outdated: none found.
- Missing: No tested-on block near top (first dated run evidence is around the compinit section, not the intro); FAQ 8 last, 7 images, 9 links otherwise complete.
- Fix needed: Add short tested-on line at top (zsh/OS/plugin versions, date).

### build-one-page-website-budget (backlog #43)
- Verdict: minor
- Priority: low
- Checked: .com at Cloudflare Registrar $11.17/year (pricing.registrar.cloudflare.com, live 2026-12-11) matches article cost table; Carrd Pro Standard $19/year (carrd.co/pro, 2026-12-11) correct; Sevalla formerly Kinsta static hosting, moved 2026-02-02 (simplystatic.com Kinsta tutorial and kinsta.com changelog, live 2026-12-11) correct, article move date matches.
- Wrong/outdated: meta_title carries "(2027 Guide)" with lastmod 2026-12-06 and description "checked December 2026". Simply Static "version 3.9.3, last updated 2026-12-04" and Cloudflare Workers "3,000 build minutes a month" free-plan row are unverified in this audit (would settle at wordpress.org/plugins/simply-static and developers.cloudflare.com/workers/platform/pricing).
- Missing: No explicit tested-on block; description's "checked December 2026" partially covers it. FAQ 8 last, 7 images, 12 links fine.
- Fix needed: Drop 2027 from meta_title or re-check in 2027, re-verify Simply Static version and Workers build-minute allowance at edit.

### check-remote-port-in-linux-nc (backlog #44)
- Verdict: ok
- Priority: low
- Checked: Dated evidence at top: outputs from a 2026-12-06 run across nc.openbsd, netcat-traditional, Ncat and BusyBox in an Ubuntu 24.04 container, with update-alternatives priorities (50/40/10) captioned on the screenshot; exit-status-based scripting advice and per-flavour flag differences are the article's subject and internally consistent. Claims spot-checked, none load-bearing found wrong.
- Wrong/outdated: none found.
- Missing: none notable (FAQ 7 items last, within 6-8; 8 images; 10 links). UDP limitation of -z covered.
- Fix needed: none.

### enable-syntax-highlighting-zsh (backlog #45)
- Verdict: ok
- Priority: low
- Checked: Dated run near top: Zsh 5.9 on Ubuntu 24.04 in tmux 3.4, plugin from master version string 0.8.1-dev (article). Latest release tag for zsh-users/zsh-syntax-highlighting is 0.8.0 (git ls-remote --tags, 2026-12-11), consistent with a master dev string above it. "Source it last" ordering rule and highlighter names spot-checked in context, none load-bearing found wrong.
- Wrong/outdated: none found.
- Missing: none notable (FAQ 8 last, quickAnswer present, 6 images, 9 links).
- Fix needed: none.

### Shard 04 findings

# Audit findings shard 04 (rows 46-60, audited 2026-12-11)

### best-self-hosted-panels (backlog #46)
- Verdict: minor
- Priority: low
- Checked: CloudPanel v2.5.4 (2026-07-01, Node 24 LTS/MariaDB 12.3/Ubuntu 26.04) and CyberPanel v3.0.22 build 22 (2026-12-04, Django 5.2 LTS) against vendor release pages, 2026-12-11; EasyPanel Hobby $14.9 / Growth $23.9 / Business $37.9 per server/month ($10.9/$16.9/$29.9 annual) against easypanel.io/pricing.md, 2026-12-11; Coolify tag v4.7.10 exists, v4.8.0-rc.1 also tagged (git ls-remote, 2026-12-11). All match the article.
- Wrong/outdated: Title/meta/description carry year 2027 but the post was checked on 2026-12-06 (lastmod) and cannot have been checked in 2027; violates title-year policy. Broken internal link `/self-hosted/` (mechanical flag; no such slug in src/content/posts/) on line 48.
- Missing: none notable (7-item FAQ last, 11 inline images, comparison tables present).
- Fix needed: Change 2027 to 2026 (or drop the year) in title/meta/description; retarget or remove the `/self-hosted/` link.

### carrd-add-pricing-table (backlog #47)
- Verdict: refresh
- Priority: medium
- Checked: CarrdMe pricing-table plugin $5 one-time against carrdme.com, 2026-12-11 (still $5); Carrd Pro Standard $19/year against Carrd pricing coverage, 2026-12-11. Both article prices still correct.
- Wrong/outdated: Em dash in the inserted Black Friday 2026 line (line 45, `grep -c` dash = 1); that BF2026 promo line also sits oddly in a July-dated tutorial. Title "How To Add Pricing Table to Carrd.co" is not sentence case and is 36 chars. No other load-bearing fact found wrong.
- Missing: No FAQ at all (0 items, must be last H2 with 6-8), 0 inline images/screenshots for a step-by-step embed tutorial, 1,120 words (below the 1,500-2,500 how-to range), only 1 counted internal link, no tested/dated check block. Lastmod 2026-07-13 (151 days stale).
- Fix needed: Add proper FAQ (6-8), real screenshots of CarrdMe embed + Carrd Embed element + toggle result, sentence-case title, internal links to carrd-add-domain/carrd-review, remove dash line, date the pricing check.

### keila-setup (backlog #48)
- Verdict: ok
- Priority: low
- Checked: Keila latest release 0.40.2 published 2026-11-04 against GitHub API (pentacent/keila/releases/latest), 2026-12-11; matches article's "latest tag 0.40.2, 2026-11-04" and 0.40.1 XSS / 0.40.2 dependency-fix framing.
- Wrong/outdated: none found
- Missing: none notable. Tested block exists in prose near top (2026-12-06 lab run of 0.40.2 with Mailpit) though no `testedOn` frontmatter; FAQ 8 last, 19 inline images, backup/update/failure sections present.
- Fix needed: none (optionally add testedOn frontmatter for parity).

### mail-baby-review (backlog #49)
- Verdict: minor
- Priority: low
- Checked: $1/month nominal account fee plus $0.20 per 1,000 emails against mail.baby homepage billing block ("charges you $1 per month to keep the account active"), 2026-12-11; matches article table ($1.20/1k ... $21/100k). One third-party guide claims the $1 "includes roughly 5,000 messages", which contradicts the vendor block the article screenshots; vendor page wins, noted as unverified-in-audit secondary claim.
- Wrong/outdated: Title/meta/description say "Review 2027" but the review was checked 2026-12-07 (lastmod); a future year cannot have been checked. Title-year policy violation only, prices themselves correct.
- Missing: none notable (FAQ 7 last, 11 images, SPF/limits/TLS/API/WP sections, competitor price table dated 2026-12-07).
- Fix needed: Change 2027 to 2026 (or drop year) in title/meta/description.

### astro-plausible-cloudflare-workers (backlog #50)
- Verdict: minor
- Priority: low
- Checked: Plausible pricing $9/$14/$19 at 10k pageviews (and article's higher tiers) against plausible.io pricing coverage, 2026-12-11; `@astrojs/cloudflare` on npm registry, 2026-12-11.
- Wrong/outdated: Article states adapter "14.4.10 on 2026-12-07"; npm registry shows 15.0.0 published 2026-12-11 (14.4.10 was 2026-12-01), so the version line is already superseded, though honestly dated in the article.
- Missing: none notable (FAQ 8 last per mechanical count, 12 images incl. terminal capture and labelled mockup, Workers/Plausible pricing, troubleshooting).
- Fix needed: Bump adapter version line to current 15.x or drop the patch version; re-verify Pages-support-drop claim against 15.0.0 notes.

### best-hermes-dashboards (backlog #51)
- Verdict: refresh
- Priority: medium
- Checked: Hermes Agent releases page (github.com/NousResearch/hermes-agent/releases), 2026-12-11, now lists v0.24.0, v1.0.0, v1.0.1, v1.0.2 and v1.1.0 beyond the article's November frame; star counts in article are dated November 2026 in-text.
- Wrong/outdated: "266K+ stars (November 2026)" headline and per-app star counts (WebUI 19.6K, Workspace 6.8K, Ekko 11.8K, etc.) are dated but the ecosystem has since moved to Hermes v1.1.0; Bot Mode/dashboard claims unverified against 1.x. Not proven false, but stale within two weeks of lastmod.
- Missing: FAQ has 9 items (over the 6-8 rule) and is not the last H2 (## Conclusion follows it); only 1 inline image for 8,949 words covering 10+ UIs the reader must recognize (no screenshots of WebUI/Workspace/Ekko/desktop/mobile screens); that single image embeds a raw `.svg` (`ecosystem-overview.svg`) although repo rule serves WebP only. Description 141 chars.
- Fix needed: Move FAQ last with 6-8 items, add real screenshots per major UI, convert SVG embed to WebP, re-date star/version claims against v1.x (title 2026 is justified by the Nov 2026 check).

### hermes-agent-setup-guide (backlog #52)
- Verdict: refresh
- Priority: medium
- Checked: Hermes releases, 2026-12-11: GitHub API latest release v1.0.2 (2026-12-11) and releases page lists v0.24.0, v1.0.0-v1.0.2, v1.1.0. Article frames everything on v0.23.4 (2026-11-23); the one-line installer it recommends lands new installs on latest stable, i.e. v1.1.x today, not the covered v0.23.4.
- Wrong/outdated: Version framing superseded within ~2 weeks (v0.23.4 -> v0.24/v1.x); Bot Mode, dashboard (port 9120/9119/8642) and CLI reference claims are unverified against v1.x and may mislead a fresh installer. Commands not proven deprecated, so not classed wrong-facts.
- Missing: 0 inline images in 9,991 words (no Bot Mode roster, dashboard, or gateway screens the reader must find); `testedOn` lists only "Ubuntu 22.04" with no version/date-tested block near the top (body mentions v0.23.4 only); year 2026 in title of an evergreen setup guide (policy: no year on install guides); title 65 chars, description 149 chars.
- Fix needed: Re-check against current v1.x (or pin and label the guide as v0.23.x), add tested block (tool/version/OS/date) near top, add screenshots for dashboard/Bot Mode/messaging setup, drop year from title.

### nodejs-update-dependencies (backlog #53)
- Verdict: ok
- Priority: low
- Checked: npm-check-updates latest 23.1.1 with engines `node ^22.22.2 || ^24.15.0 || >=26.0.0`, `npm >=10.0.0` against registry.npmjs.org/npm-check-updates/latest, 2026-12-11; matches article exactly.
- Wrong/outdated: none found
- Missing: none notable (FAQ 8 last, 11 inline images incl. semver diagram, staged/doctor/cooldown/audit/Dependabot coverage). No testedOn block, acceptable for a commands guide with dated version claims.
- Fix needed: none

### add-contact-form-static-websites (backlog #54)
- Verdict: minor
- Priority: low
- Checked: Web3Forms free 250 submissions/month and Pro $12/month billed yearly against web3forms.com/pricing coverage, 2026-12-11; Formspree free 50 submissions/month against formspree.io/plans (JSON-LD + page text fetched 2026-12-11). Both match article.
- Wrong/outdated: Description says "2027 limits" but all pricing was checked 2026-12-07; future-year claim in description (title itself carries no year). FormSubmit-down reporting in article is honestly dated 2026-12-07 and cannot be re-verified here (site bot-walled), left as dated observation.
- Missing: none notable (FAQ 7 last, 14 images incl. dated pricing screenshots, comparison table, GDPR/spam sections).
- Fix needed: Change "2027 limits" in description to 2026 or remove the year.

### carrd-add-domain (backlog #55)
- Verdict: refresh
- Priority: medium
- Checked: Carrd tiers Pro Lite $9/yr (3 sites, no custom domains), Pro Standard $19/yr (10 sites), Pro Plus $49/yr (25 sites) and custom-domain gating against Carrd pricing sources (carrd.com/docs/pro/plans and 2026 pricing coverage), 2026-12-11; article prices correct.
- Wrong/outdated: Em dash in Black Friday 2026 line (line 52, dash count 1). No load-bearing price/feature fact found wrong.
- Missing: FAQ heading is "## Frequently asked questions" not "## FAQ", and ## Conclusion follows it so FAQ is not the last H2; only 1 internal link counted because body links use absolute bitdoze.com URLs instead of relative slugs; 0 markdown inline images (one Picture import); description 148 chars; lastmod 2026-07-15 (149 days stale) with no dated check block.
- Fix needed: Rename heading to ## FAQ and make it last (move Conclusion above), remove dash, switch absolute links to relative slugs (/carrd-review/, /carrd-add-pricing-table/), add dated pricing check + screenshot of Publish/DNS settings.

### mastra-vs-eve-typescript-ai-agents (backlog #56)
- Verdict: minor
- Priority: low
- Checked: Mastra platform Starter $25 / Team $250 per workspace/month against mastra.ai/pricing, 2026-12-11 (still correct); version currency against npm registry, 2026-12-11: `@mastra/core` latest 1.89.0 (1.86.0 was 2026-11-25) and `eve` latest 1.11.0 (1.5.0 was 2026-11-25, then 1.6.0 on 2026-11-28 through 1.11.0 on 2026-12-10).
- Wrong/outdated: Article's version/star/npm-download figures were correct on its stated check date (2026-11-28) but are superseded two weeks later: Mastra 1.86.0 -> 1.89.0, Eve 1.5.0 -> 1.11.0. Dated-in-text, so drift rather than deception; Eve GA date (2026-11-17) not independently re-verified here.
- Missing: none notable (comparison table near top, same-agent build in both, FAQ 8 last, 10 images; title year 2026 justified by Nov 2026 re-check).
- Fix needed: Refresh version/star/download numbers with a new dated check or soften to ranges; confirm Eve 1.x API notes still hold at 1.11.0.

### meetily-self-hosted-ai-meeting-assistant (backlog #57)
- Verdict: ok
- Priority: low
- Checked: Meetily latest release v0.5.0 published 2026-11-14 against GitHub API (Zackriya-Solutions/meetily/releases/latest), 2026-12-11; matches article's "updated for v0.5.0 (14 November 2026)" Linux .deb/AppImage frame. Star count (33,110) and competitor prices are dated 2026-11-28 in-text.
- Wrong/outdated: none found
- Missing: none notable (FAQ 8 last, 11 inline images incl. release-assets and settings captures, Pro comparison, limitations, backup/update section; meta_title year 2026 justified by Nov 2026 re-check).
- Fix needed: none

### slash-docker-deploy (backlog #58)
- Verdict: ok
- Priority: low
- Checked: Slash latest release v0.5.3 published 2024-02-06 against GitHub API (yourselfhosted/slash/releases/latest), 2026-12-11; matches article, which itself flags the stale `latest` Docker tag (pushed 2024-10-21) and the 1.0.0-rc.3 pre-release. Pro $4/month / Team from $10/month are dated 2026-12-07 in-app readings.
- Wrong/outdated: none found
- Missing: none notable (FAQ 8 last, 21 inline images, backup/restore with SQLite-online-copy method, failure table, root/no-healthcheck image notes). No testedOn frontmatter, but run dates are given per claim.
- Fix needed: none

### streamlit-deploy-vps-cloudflare (backlog #59)
- Verdict: minor
- Priority: low
- Checked: Streamlit latest 1.68.0 with `requires_python >=3.11` against PyPI JSON, 2026-12-11; matches article's expected `Streamlit, version 1.68.0` verify step and Python 3.11 floor from 1.66.0. Hetzner prices in article are dated 2026-12-07.
- Wrong/outdated: none found on load-bearing versions/commands.
- Missing: No tested/dated block near the top (prereqs appear at line 75 without OS/date tested); first-person experience claim at line 24 ("I've used it for quick data exploration apps...") with no run behind it in the refreshed text, against the no-invented-first-person rule.
- Fix needed: Add a short tested line (Streamlit 1.68.0 / Python / OS / date) near the top; delete or reattribute the "I've used it" sentence.

### kie-ai-review (backlog #60)
- Verdict: minor
- Priority: low
- Checked: Kie Nano Banana 2 $0.04 (1K) / $0.06 (2K) / $0.09 (4K), Nano Banana Pro $0.09 (1K/2K) / $0.12 (4K), and fal.ai Nano Banana Pro $0.15 against kie.ai model pages and fal.ai/pricing via search, 2026-12-11; all match article tables. Full 711-row pricing page is JS-rendered and was not exhaustively re-read.
- Wrong/outdated: Catalog counts (149 models, 711 price rows, median-discount percentages) are dated 2026-11-28 in-text; kie.ai/pricing now banners "Nano Banana 3 is now live", so counts/median have drifted. Dated claims, not false at check time. Title year 2026 justified by the Nov 2026 re-check.
- Missing: none notable (FAQ 8 last, 9 images, createTask flow, rate-limit/failed-job billing, fal/Google alternatives).
- Fix needed: Re-run the pricing-page count/median on the next refresh and update the dated figures; spot prices above still hold.

### Shard 05 findings

# Shard 05 findings (rows 61-75)

Audit date for all live checks: 2026-12-11. No articles edited.

### lm-studio-bionic (backlog #61)
- Verdict: ok
- Priority: low
- Checked: Bionic+ $20/month confirmed on https://lmstudio.ai/pricing via TinyFish fetch 2026-12-11 (Free $0, Bionic+ "$20USD / month", hosted models Kimi K3 / GLM 5.3 / DeepSeek V4 Flash match the article picker list). Meta title year 2026 is justified: article states Version 1.2.3 arrived 2026-11-25 and second run done November 28, with a dated "Updated November 28, 2026" notice. FAQ 8 items last, 15 images, 0 dashes per mechanical data.
- Wrong/outdated: Pro at $100/month (line 30) not confirmed from static pricing HTML 2026-12-11 (page is JS-rendered; $20 tier confirmed, $100 not extracted). Release dates/build names are vendor-stated in article and not independently contradicted.
- Missing: none notable. Tested block info is at top (M4 Pro 24 GB July run + Linux VM Bionic 1.2.3 run Nov 28); visuals present; internal links valid (0 broken).
- Fix needed: none required; re-confirm Pro $100 on rendered pricing page at next touch.

### pm2-env-vars (backlog #62)
- Verdict: ok
- Priority: low
- Checked: PM2 latest on npm registry 2026-12-11 is 7.1.4, published 2026-12-04, matching the article's "npm release is dated 2026-12-04" and PM2 7.1.4 lab claims. `engines.node >=18.0.0` confirmed on registry. FAQ 8 last, 12 images.
- Wrong/outdated: none found.
- Missing: no formal "Tested on" notice box (mechanical has_testedOn=false), but intro/description states each command was run on PM2 7.1.4 and lab output is shown throughout. Prereqs, verify (`pm2 env`), save/resurrect trap, secret-leak section all present.
- Fix needed: none.

### pm2-manage-apps (backlog #63)
- Verdict: ok
- Priority: low
- Checked: PM2 7.1.4 is npm latest 2026-12-11 (published 2026-12-04), `node >=18.0.0` confirmed. Node schedule verified against nodejs/Release README on GitHub 2026-12-11: 24.x Maintenance LTS from 2026-10-20 until 2028-04-30 (Krypton), 26.x Active LTS from 2026-10-28 (Lithium), exactly as article states. Download claim plausible: api.npmjs.org last-month to 2026-12-10 = 17,304,362 (article: 16.9M in 30 days to 2026-12-05); stars 43,342 on 2026-12-07 vs 43,346 live 2026-12-11.
- Wrong/outdated: none found.
- Missing: none notable. FAQ 7 last, 15 images, install/logs/rotation/boot/PM2-vs-systemd all covered.
- Fix needed: none.

### pm2-fork-cluster (backlog #64)
- Verdict: minor
- Priority: low
- Checked: PM2 7.1.4 current on npm 2026-12-11. Stars "43,000+" and "~160 million npm downloads over the last year (checked 2026-12-07)": live last-year to 2026-12-10 = 163,155,763, consistent. Lab basis stated (7.1.4 on Node 24.17.0, 8 cores, 2026-12-07).
- Wrong/outdated: meta_title "PM2 Fork vs Cluster Mode: How to Choose (2027 Guide)" carries a 2027 year although the check/lab run was 2026-12-07. Per year-in-title policy a year belongs only when checked that year.
- Missing: none notable (FAQ 8 last, 12 images, WebSocket/graceful/container sections present).
- Fix needed: drop "(2027 Guide)" from meta_title (or change to 2026) at next touch.

### streamlit-vs-taipy (backlog #65)
- Verdict: minor
- Priority: low
- Checked: PyPI JSON 2026-12-11: streamlit 1.68.0 uploaded 2026-12-01, requires Python >=3.11; taipy 4.1.1 uploaded 2026-02-16, taipy-gui 4.1.2 uploaded 2026-04-29, both >=3.9,<3.13. All match article table. GitHub stars article 46,666 / 19,462 on 2026-12-07 vs live 46,726 / 19,457 on 2026-12-11 (normal drift, dated). Taipy last push 2026-08-10 confirmed live.
- Wrong/outdated: title and meta_title say "2027" but versions/plans were checked 2026-12-07; year-ahead violates title-year policy. Streamlit Community Cloud limits are explicitly sourced to docs "as of February 2024" (line 345), so labelled stale rather than current.
- Missing: current Community Cloud limits unverified in article (2024 figures presented with date caveat). FAQ 7 last, 10 images, Dockerfiles stated as adapted not built in lab.
- Fix needed: remove 2027 from title/meta_title; refresh Community Cloud limits from current docs when next touching.

### pdf-extract-text-linux-cmd (backlog #66)
- Verdict: minor
- Priority: low
- Checked: Poppler upstream latest is 26.12.0 on https://poppler.freedesktop.org/ fetched 2026-12-11, matching article "latest upstream release is 26.12.0 from 2026-12-03". Ubuntu 24.04 pdftotext 24.02.0 terminal claim is consistent with pdf-merge article's captured Ubuntu build. FAQ 8 last, 17 images.
- Wrong/outdated: meta_title "[2027 Guide]" although package pages were read 2026-12-07; future year not justified.
- Missing: none notable. Scanned-PDF OCR routes, password/qpdf route, batch script, exit-code troubleshooting present; intro states coverage and version check step.
- Fix needed: drop 2027 from meta_title.

### pdf-merge-linux-cmd (backlog #67)
- Verdict: ok
- Priority: low
- Checked: Poppler 26.12.0 upstream confirmed 2026-12-11 as above; article scopes lab to Ubuntu 24.04.3, poppler 24.02.0, qpdf 11.9.0, Ghostscript 10.02.1, pdftk-java 3.3.3 with dated Tested-on notice. pdftk correctly presented as pdftk-java port, old pdftk noted gone, stapler noted unreleased since 2020. FAQ 8 last, 9 images, decision-flow visual present, internal link to pdf-extract guide valid.
- Wrong/outdated: none found. "qpdf drops bookmarks, Ghostscript/pdftk keep them" is presented as a dated lab result on the stated versions, not a universal claim.
- Missing: upstream qpdf 12 / viewers explicitly stated as not run; acceptable scoping.
- Fix needed: none.

### openship-self-hosted-paas (backlog #68)
- Verdict: ok
- Priority: low
- Checked: GitHub API 2026-12-11: oblien/openship latest release still v1.0.2 (2026-11-23), repo created 2026-03-05, stars 15,544 live vs article 15,406 dated 2026-11-28. Dokploy stars 39,030 live vs 38,763 dated 2026-11-28. All star figures in article are explicitly dated 28 November 2026, so drift is expected and disclosed. v1.0.0 2026-11-16 / v1.0.2 2026-11-23 dates match release list.
- Wrong/outdated: none found. "Eight releases between 2 and 23 November" not fully re-counted from API pages in this audit (unverified, non-load-bearing).
- Missing: none notable. Idle RAM method (v1.0.2 Compose, docker stats samples) and disk costs stated; FAQ 8 last, 12 images.
- Fix needed: none.

### outline-install (backlog #69)
- Verdict: minor
- Priority: low
- Checked: GitHub API 2026-12-11: outline latest release v1.13.0 published 2026-11-15, matching article. Tested-on notice present (Outline 1.13.0, Postgres 18.7, Redis 7, Keycloak 26.4.7, Ubuntu 24.04.3, Docker 29.2.1). FAQ 8 last, 13 images, 19 internal links, 0 broken.
- Wrong/outdated: none found in versions. Slack login path is explicitly marked not tested (table: "No, there was no Slack account") and the Slack screenshot is dated February 2024 in text.
- Missing: Slack setup steps are untested in this lab run (OIDC/Keycloak path was tested); reader following Slack OAuth gets unverified steps, though the gap is disclosed.
- Fix needed: label Slack subsection "untested" inline at its heading, or test Slack path at next refresh.

### php-cloud-hosting (backlog #70)
- Verdict: ok
- Priority: low
- Checked: PHP 8.6.0 released 19 Nov 2026 confirmed on php.net releases page fetched 2026-12-11; support-table sequencing (8.4 security-only from 2027, 8.2 security until Dec 2026) consistent with article as of its 2026-12-11 check. Hetzner page contains CX23-era €5.99 pricing; Hostinger VPS page contains $6.49. Checked-on notice (2026-12-11) at top, FAQ 7 last, cost chart image present.
- Wrong/outdated: none confirmed wrong. Cloudways $14/mo, Vultr $3.50, DigitalOcean $6/mo, Linode $5/mo and Hostinger shared $1.99/$10.99 figures are rendered-client-side or API-sourced in the article and could not be re-verified from static fetches on 2026-12-11; treat as dated vendor reads, not independently reconfirmed here.
- Missing: none notable. "Two common needs" comparison at top, practical-minimum definition (1 GB + IPv4), verify-PHP section and hidden-costs section present.
- Fix needed: none required; re-read JS pricing pages before any future price edit.

### bun-package-manager (backlog #71)
- Verdict: minor
- Priority: low
- Checked: Bun 1.4.5 is latest GitHub release bun-v1.4.5 published 2026-11-19, and npm `bun` latest 1.4.5 on 2026-12-11; npm 12.2.3 is npm latest. Anthropic acquisition claim traces to bun.sh/blog/bun-joins-anthropic (fetched 2026-12-11, confirms Anthropic acquisition). Benchmark fully dated (2026-12-11, Ubuntu 24.04.3, 8-core VM).
- Wrong/outdated: pnpm comparator is stale at publication: article benchmarks "pnpm 11.21.0" (published 2026-08-09 per npm registry) on 2026-12-11, but pnpm 12.29.0 was already latest on the registry (published 2026-12-10) and latest-11 was 11.29.1. The article names the exact version used, so the numbers are not fabricated, but presenting 11.21.0 as the current pnpm benchmark understates the current comparator.
- Missing: rerun against current pnpm. FAQ 7 last, tested-on notice present, migration/CI/trust flows covered.
- Fix needed: rerun install benchmark with pnpm 12.29.0 (or 11.29.1) and update the three version mentions and chart, or label 11.21.0 as an older pinned comparator.

### mastra-image-agent-kie-ai (backlog #72)
- Verdict: minor
- Priority: low
- Checked: npm registry 2026-12-11: @mastra/core latest 1.89.0 with engines node >=22.13.0, matching article's "checked against Mastra core 1.89" and Node 22.13+ prerequisite. Kie pricing page contains nano-banana pricing tokens $0.02 and $0.090 (fetched 2026-12-11), matching nano-banana-3 $0.020-$0.090 claim; docs.kie.ai homepage contains nano-banana-3 / nano-banana-2 ids. Tested-on notice present, 6 images, FAQ 7 last.
- Wrong/outdated: none confirmed wrong.
- Missing: lab validation used a stubbed `fetch` (10 tests against stub, TypeScript compile) per the tested-on notice; no live Kie.ai task run is claimed/verified in this audit, so per-model field requirements (resolution required, quality, field names per model) remain unverified against live API responses. Settle with one live create/poll/download per model family.
- Fix needed: run one live Kie task per model row at next touch, or keep the stub-only caveat prominent (already in the notice).

### umami-analytics-install (backlog #73)
- Verdict: ok
- Priority: low
- Checked: GitHub API 2026-12-11: umami latest releases v3.5.1 (2026-12-02), v3.5.0 (2026-11-12), matching article. Umami pricing page fetched 2026-12-11 contains $20 and 100K / 1 million event figures matching the Cloud comparison table. Stars live 40,733 vs article "about 41k". Tested-on notice (3.5.1, Docker 29.2.1, Compose 5.0.2, postgres:18-alpine) at top. FAQ 8 last, 14 images.
- Wrong/outdated: none found.
- Missing: none notable. Backup sidecar, APP_SECRET requirement since 3.5.0, v2-to-v3 upgrade, ad-blocker bypass and verification steps all covered; Jan 2024 Cloudflare Tunnel screenshot is labelled as old/blurred.
- Fix needed: none.

### block-ai-crawlers (backlog #74)
- Verdict: minor
- Priority: low
- Checked: Cloudflare bots changelog fetched 2026-12-11 contains a 2026-07-01 entry, matching the article's three-policy date. ai-robots-txt repo stars 4,306 live vs article "about 4.3k". Tested-on notice (2026-12-11, Nginx 1.31.11 / Caddy 2.11.7 containers) at top; Apache snippet explicitly marked not run. FAQ 8 last, 7 images, Cloudflare mockups labelled as mockups not screenshots.
- Wrong/outdated: internal count inconsistency: line 128 says ai-robots-txt "tracks 214 user agents (counted on 2026-12-11)" while line 294 says the file "matches 213 tokens"; one of the two counts is off by one for the same date.
- Missing: none notable. Verify section with curl expectations per crawler class present; EU AI Act / Content Signals / RSL coverage present.
- Fix needed: reconcile 214 vs 213 token count at next touch.

### seo-gets-tool (backlog #75)
- Verdict: ok
- Priority: low
- Checked: https://seogets.com/pricing fetched 2026-12-11 contains $59, $590 and $6/Super Site tokens, matching Core $59/mo, $590/yr and Super Site $6/mo claims. Checked-on notice at top discloses dashboard/MCP were not opened for this review; 2024 video and Feb 2024 dashboard screenshot are labelled as old layout. FAQ 8 last, 9 images including dated pricing capture.
- Wrong/outdated: none confirmed wrong. 50,000-row Free limit and 16-month vs 5-year retention figures were not re-extracted from the rendered pricing/help pages in this audit (JS-heavy), so treat as dated 2026-12-11 vendor reads.
- Missing: none notable. Two-needs structure at top (free overlay vs Core reporting), comparison table vs GSC/Looker/Ahrefs, feature-by-plan tables and "what it doesn't do" present.
- Fix needed: none.

### Shard 06 findings

# Audit findings shard 06 (checked 2026-12-11)

### carrd-mobile-navbar (backlog #76)
- Verdict: refresh
- Priority: medium
- Checked: Carrd Pro pricing $9/$19/$49 per year (Lite/Standard/Plus) matches carrd.com/docs/pro/plans, fetched 2026-12-11; article's $19/yr Standard and $49/yr Plus claims correct. Plugin prices are stated only as "plus plugin cost" (no verifiable number in article).
- Wrong/outdated: none found on pricing. 18 lines contain em/en dashes in prose (e.g. line 444), violating the zero-dash rule.
- Missing: FAQ is not the last H2 and has only 4 items (needs 6-8 as last H2); 0 inline images although Methods 1-3 require finding Carrd editor screens; only 1 internal link; no tested/checked block (lastmod 2026-07-23, 141 days stale).
- Fix needed: Add screenshots per method, rebuild FAQ as last H2 with 6-8 items, strip dashes in prose, add internal links, date a re-check.

### cloudpanel-setup-dockge (backlog #77)
- Verdict: ok
- Priority: low
- Checked: CloudPanel v2.5.4 is current stable (cloudpanel.io/blog/cloudpanel-v2-5-4-release; patchletter lists 2.5.4 stable 2026-07-01), Dockge 1.5.0 is latest tag (`git ls-remote --tags` 2026-12-11), both as stated. Article transparently dates its lab limits (Docker 29.10.2, Compose v5.8.1, nginx checks; CloudPanel/Dockge not installed for this pass) on 2026-12-11.
- Wrong/outdated: none found.
- Missing: none notable. FAQ 8 items as last H2, 13 inline images, prerequisites/verify/failure modes present.
- Fix needed: none.

### best-python-web-frameworks (backlog #78)
- Verdict: ok
- Priority: low
- Checked: PyPI live 2026-12-11: fastapi 0.167.0 (requires Python >=3.11), django 6.1.4, flask 3.1.3. Article table matches (FastAPI 0.167.0/3.11+, Django 6.1.4/3.12+). Article dates the check 2026-12-11 with quick-start runs noted.
- Wrong/outdated: none found on versions. GitHub star counts in the table were not independently re-verified in this audit (HTML scrape returned no usable count); article claims a 2026-12-11 GitHub check.
- Missing: none notable. FAQ 8 items as last H2, 9 inline images, category table near top.
- Fix needed: none (re-verify star counts only if the table is edited again).

### build-ai-agent-mastra (backlog #79)
- Verdict: refresh
- Priority: medium
- Checked: npm registry 2026-12-11: @mastra/core 1.89.0 (also GitHub release 2026-12-09), and @mastra/memory, @mastra/libsql, @mastra/fastembed, @mastra/agent-browser, @mastra/observability, @mastra/duckdb, @mastra/editor, @mastra/loggers, @mastra/evals, @tiny-fish/sdk all exist at current versions. `create-mastra@latest` and Node.js 22 prerequisite are current.
- Wrong/outdated: none found on packages/commands.
- Missing: No FAQ section (1 accordion mid-article, article ends "Where to go from here", not FAQ as last H2 with 6-8 items); only 1 inline image for a 4,603-word, 11-step guide where the reader must recognize Mastra Studio and browser-automation screens; no dated tested block (lastmod 2026-12-04).
- Fix needed: Add Studio/browser screenshots, add tested block (Node/Mastra version, date), add FAQ as last H2.

### bunny-net-review (backlog #80)
- Verdict: minor
- Priority: medium
- Checked: bunny.net/pricing and /pricing/stream fetched 2026-12-11: Standard CDN $0.01/GB in Europe/North America, $1/month minimum, 119 PoPs, Stream transcoding free, storage from $0.01/GB. Article's dated 2026-12-06 check matches.
- Wrong/outdated: Title says "Bunny.net Review 2027" while lastmod is 2026-12-06; a future year in the title is not a tested-that-year claim (policy violation, and misleading in Dec 2026). Stream line "$0.01/GB for storage and delivery" oversimplifies: official Stream page lists CDN from $0.005/GB (Volume tier), though the article distinguishes tiers later (lines 240, 418).
- Missing: none structural (FAQ 7 last, 11 images). First-person production-use claims (12 months) are the author's own and cannot be verified from vendor pages.
- Fix needed: Remove 2027 from title/meta_title or change to 2026, clarify Stream delivery pricing by tier.

### fish-audio-clone-voice (backlog #81)
- Verdict: refresh
- Priority: medium
- Checked: Fish Audio docs/blog 2026-12-11: S3 Pro launched 2026-12-02, 68 languages, $15/million UTF-8 bytes, `s3-pro-free` is the same model at $0 for testing/development; S2.1 Pro 83 languages. Official pricing page: Free $0, 8,000 credits/month, 500 characters per generation. Article's 15-second sample, 68/83 language counts, and its line that commercial use needs paid plans are consistent.
- Wrong/outdated: none found. Year 2026 in title matches the 2026-12-02 lastmod/re-check.
- Missing: FAQ is not the last H2 ("Related articles" is last) and has only 5 items (needs 6-8 as last H2); only 2 inline images for a UI step-by-step; description is short (146 chars).
- Fix needed: Move/expand FAQ to last H2 with 6-8 items, add per-step screenshots (upload/test/export screens).

### fish-audio-vs-elevenlabs (backlog #82)
- Verdict: wrong-facts
- Priority: high
- Checked: elevenlabs.io/pricing fetched 2026-12-11: Starter $6/mo (30k credits), Creator $22/mo (121k credits), Pro $99/mo, Eleven v4 listed. Fish Audio pricing page fetched 2026-12-11 (fish.audio/plan): Plus $15/mo billed annually ($11/mo, $132/yr), Pro $75/mo billed annually ($100/mo monthly), 250,000 credits on Plus. S3 Pro facts (2026-12-02 launch, 68 languages) verified on docs.fish.audio.
- Wrong/outdated: Fish Audio pricing table is wrong today: article lists "Starter ~$15/mo" and "Pro ~$45/mo" (lines 90-95). Official page 2026-12-11 has no $45 Pro tier; plans are Plus $15/mo (annual billing) and Pro $100/mo ($75/mo annual). The "$84/year saving" headline is built on the $15 tier, which is correct for Plus, but the Pro price and plan names mislead buyers comparing tiers. Also "121,000 characters" conflates ElevenLabs credits with characters.
- Missing: FAQ not last H2, only 4 items, "Related articles" last; only 2 inline images for a pricing/quality comparison.
- Fix needed: Correct Fish plan names/prices to Plus $11-15/mo and Pro $75-100/mo with check date, recompute savings, fix credits wording, add proper FAQ.

### fish-audio-vs-minimax (backlog #83)
- Verdict: refresh
- Priority: medium
- Checked: minimax.io pricing docs (2026-11-23): speech-2.8-turbo $60/million characters, speech-2.8-hd $100/million, matching the article. Fish Audio S3 Pro $15/million UTF-8 bytes verified on fish.audio/blog/fish-audio-s3-pro 2026-12-11. Article's $15 vs $60 API comparison holds.
- Wrong/outdated: none found on load-bearing prices/models.
- Missing: FAQ not the last H2 and only 4 items ("Related articles" last); description short (142 chars); only 2 inline images. Year 2026 in title is tied to the 2026-12-02 re-check, so acceptable, but evergreen-guide policy would drop it.
- Fix needed: Add FAQ as last H2 (6-8 items), lengthen description, consider dropping year from title.

### install-wordpress-docker (backlog #84)
- Verdict: ok
- Priority: low
- Checked: WordPress 7.2 released 2026-12-08 (wordpress.org/news/2026/12/vince and release archive, fetched 2026-12-11), matching the article's tested block (WordPress 7.2, PHP 8.3.37, MySQL 8.4.13, phpMyAdmin 5.2.3, Redis 8.12.2, WP-CLI 3.0.1, all dated 2026-12-11). Salt handling in the article (image writes eight random values; env values used as-is) is presented as a dated 2026-12-11 run with terminal capture, and the guide explicitly states what was not run (Cloudflare Tunnel, MariaDB, core upgrade).
- Wrong/outdated: none found.
- Missing: none notable. FAQ 8 items as last H2, 13 inline images incl. stack diagram, prerequisites/verify/backup/restore/failure modes present.
- Fix needed: none.

### carrd-back-to-top-button (backlog #85)
- Verdict: refresh
- Priority: medium
- Checked: Carrd Pro Standard $19/yr and Pro Plus $49/yr verified at carrd.com/docs/pro/plans 2026-12-11, matching the article's Embed-requires-Pro claim. Article structure (prerequisites, verify, troubleshooting, accessibility) is otherwise complete.
- Wrong/outdated: "(2026 Guide)" in title/meta_title on an evergreen how-to lastmod 2026-07-25; per title-year policy an evergreen guide should carry no year. 1 prose dash line.
- Missing: No FAQ at all (0 items, needs FAQ as last H2 with 6-8 items); stale since 2026-07-25 (139 days); only 1 inline image for editor steps where the reader must find the Embed element.
- Fix needed: Remove year from title, add FAQ, add Carrd editor screenshot, clean dash, re-date after re-check.

### groq-api-mistral-streamlit (backlog #86)
- Verdict: ok
- Priority: low
- Checked: console.groq.com/docs/model/openai/gpt-oss-20b (fetched 2026-12-11): $0.17 input / $0.36 output per million tokens, matching the article table; free-tier limits 30 RPM, 1,000 RPD, 8K TPM, 200K TPD match Groq rate-limits docs. PyPI 2026-12-11: groq SDK 1.7.0, matching the article's dated stub run. The article discloses that the March 2024 video uses retired `mixtral-8x7b-32768` and that current code uses current models.
- Wrong/outdated: none found.
- Missing: none notable. FAQ 8 items as last H2, error-flow diagram and dated Streamlit capture present, retry/failure modes covered.
- Fix needed: none.

### cloudpanel-remote-backups (backlog #87)
- Verdict: ok
- Priority: low
- Checked: CloudPanel Remote Backups docs (cloudpanel.io/docs/v2/admin-area/backups, fetched 2026-12-11) confirm Google Drive/S3-style providers and the Custom Rclone Config path for OneDrive/personal Drive; CloudPanel v2.5.4 is current stable (see #77). Article dates its verification (v2.5.4 demo UI, rclone v1.75.0 on Ubuntu 24.04.3, upstream rclone v1.76.1 of 2026-12-09) in the text.
- Wrong/outdated: none confirmed. Per-vendor storage prices in the comparison table (S3 ~$0.023/GB-mo, R2 $0.015/GB-mo, B2 $6.95/TB-mo, Google One/M365 tiers) were not each re-fetched from vendor pricing pages in this audit, so treat them as article-dated (Dec 2026), not auditor-verified; the "$9.99/mo (2 TB, Google AI Plus)" label in particular should be re-checked against Google One naming.
- Missing: none notable. FAQ 7 items as last H2, prerequisites/verify/restore steps present.
- Fix needed: none required; optionally re-check the Google One plan label vs price next edit.

### perplexity (backlog #88)
- Verdict: ok
- Priority: low
- Checked: Official Perplexity help center "What advanced AI models are included" and Agent API models docs (docs.perplexity.ai, fetched 2026-12-11) list GPT-6.2 Sol/Astra, Claude Sonnet 5.5, Claude Opus 5.5, Claude Fable 5.2, Gemini 4 Neon/Carbon exactly as the article's tables state. Pricing page (perplexity.ai/hub/pricing, 2026-12-11): Pro $20/mo, Max $200/mo, matching the article.
- Wrong/outdated: none found.
- Missing: none notable. FAQ 7 items as last H2, plan/model tables present. As a review it does not need a testedOn block.
- Fix needed: none.

### buzz-block-docker-setup (backlog #89)
- Verdict: ok
- Priority: low
- Checked: Raw `deploy/compose/.env.example` on block/buzz main fetched 2026-12-11 still pins `BUZZ_IMAGE=ghcr.io/block/buzz:0.3.0`, exactly as the article states (commit 55823dd, image built 2026-11-11, outputs dated to that run). The v0.5.x git tags are app releases, not the relay pin, so the article is not stale on this point. Star count (37,820 on 2026-11-28) is dated in-article and was not re-counted.
- Wrong/outdated: none found.
- Missing: none notable. FAQ 8 items as last H2, 9 inline images, verify/backup/failure modes present.
- Fix needed: none.

### migrate-astro-bun (backlog #90)
- Verdict: ok
- Priority: low
- Checked: bun.com/blog/bun-v1.4.5 (2026-11-19) confirms Bun 1.4.5 is the current release line the article pins; npm registry 2026-12-11 shows astro latest 7.5.1, while the article's dated local run used Astro 7.5.0 on 2026-12-11 (a patch-level difference, explicitly presented as the tested version, not a wrong claim). Article includes a real terminal capture and labels the Cloudflare settings image as a UI mockup.
- Wrong/outdated: none found.
- Missing: none notable. FAQ 7 items as last H2, tested block at top, troubleshooting and skip-criteria sections present.
- Fix needed: none.

Counts: ok=8, minor=1, refresh=5, wrong-facts=1, retire-candidate=0 (total 15)

### Shard 07 findings

# Shard 07 audit findings (checked 2026-12-11)

### nicegui-pages (backlog #91)
- Verdict: ok
- Priority: low
- Checked: Tested block (NiceGUI 4.1.0, Python 3.12.3, Ubuntu 24.04.3, 2026-12-11) against PyPI (nicegui 4.1.0 uploaded 2026-11-24, requires_python >=3.11,<4) and GitHub API zauberzeug/nicegui (16,403 stars, MIT, pushed 2026-12-11). Routing claims (ui.sub_pages, @ui.page, APIRouter) consistent with v4 docs structure in article.
- Wrong/outdated: none found. Note: NiceGUI 4.2.0 was published 2026-12-11T14:45Z (PyPI), after the tested 4.1.0 run; the tested-version label stays accurate, no correction needed.
- Missing: none notable. FAQ is last H2 with 7 items, 3 images, 13 internal links (all valid slugs), verify/troubleshooting and Docker deploy sections present.
- Fix needed: none

### add-new-drive-lvm (backlog #92)
- Verdict: ok
- Priority: low
- Checked: Command sequence (pvcreate/vgcreate/lvcreate/mkfs/fstab nofail/systemd daemon-reload) is standard LVM practice; Ubuntu 25.10/26.04 direction confirmed (packages.ubuntu.com resolute lists rust-coreutils). Article honestly labels the 4 TB sample outputs as illustrative, not live captures.
- Wrong/outdated: none found. Exact 26.04 package versions claimed (lvm2 2.03.31-2ubuntu3, e2fsprogs 1.47.2-3ubuntu4, xfsprogs 6.18.0-3) unverified in this audit (packages.ubuntu.com grep inconclusive); would be settled by the resolute package pages or a 26.04 host.
- Missing: none notable. FAQ last H2 with 7 items, 2 images, 15 valid internal links, failure modes (fstab boot hang, inactive LV, signature warning) covered.
- Fix needed: none

### docker-run-python (backlog #93)
- Verdict: ok
- Priority: low
- Checked: Local host matches tested block exactly: Docker 29.2.1, Docker Compose v5.0.2, Ubuntu 24.04.3, Python 3.12.3 (docker --version / docker compose version, 2026-12-11). python:3.14-slim exists on Docker Hub (3.14.11-slim latest). Python 3.15.3 is the current python.org release, consistent with "3.15 newest feature release, 3.13 security-only".
- Wrong/outdated: none found
- Missing: none notable. FAQ last H2 with 7 items, 3 images, 21 links (only /tags, a live route). Has prerequisites, verify steps, troubleshooting, hardening.
- Fix needed: none

### deploy-pgvector-pgadmin-docker (backlog #94)
- Verdict: ok
- Priority: low
- Checked: Docker Hub 2026-12-11: pgvector/pgvector 1.0.0-pg18 (and 1.0.0-pg19) tags exist; dpage/pgadmin4 9.20.0 exists (tagged 2026-12-08). Pinecone pricing confirmed via pinecone.io/pricing (web search 2026-12-11): Starter free, Builder $20/mo flat, Standard $50/mo minimum usage, Enterprise $500/mo minimum, matching the article table.
- Wrong/outdated: none found for load-bearing claims. Hetzner "€5.49/mo + €0.50 IPv4" starting price unverified in this audit; settle at hetzner.com cloud pricing.
- Missing: none notable. FAQ last H2 with 7 items, 4 images, 23 valid links, backup/restore, CVE upgrade path, loopback binding covered.
- Fix needed: none

### install-upgrade-python-mac (backlog #95)
- Verdict: ok
- Priority: low
- Checked: Homebrew formulae API 2026-12-11: python@3.15 = 3.15.3, python@3.14 = 3.14.11, python@3.13 = 3.13.18, uv = 0.13.14, pyenv = 2.9.0, pipx = 1.19.4. PyPI pip latest = 26.3.1. All match the article. Article honestly states Homebrew paths were API-verified, not run on macOS hardware.
- Wrong/outdated: none found
- Missing: none notable. FAQ last H2 with 7 items, 2 images, PEP 668/venv/uv paths covered.
- Fix needed: none

### mastra-fish-audio-tts (backlog #96)
- Verdict: minor
- Priority: low
- Checked: Fish Audio pricing/models via fish.audio docs and blog (web search 2026-12-11): s3-pro $15 per million UTF-8 input bytes, s3-pro-free $0, s1 deprecated with retirement 2026-12-31 and fallback to s3-pro. All match the article's December 2, 2026 dated claims.
- Wrong/outdated: none found on pricing or model lifecycle (9 days old at audit date, explicitly dated in article)
- Missing: FAQ has 9 items, over the 6-8 standard (site rule: FAQ last H2 with 6-8). Otherwise complete: 13 images, prerequisites, dry-run verification, production tips, troubleshooting.
- Fix needed: trim FAQ from 9 to 8 items (merge or drop the weakest question); no fact changes

### docker-commands (backlog #97)
- Verdict: ok
- Priority: low
- Checked: Local host: Docker 29.2.1 (API 1.53 claim consistent), Compose v5.0.2, Buildx tested block matches environment. Article itself notes newer upstream (Engine 29.10.2, Compose v5.8.1 on 2026-11-27), so the tested versions are honestly framed.
- Wrong/outdated: none found
- Missing: none notable. FAQ last H2 with 7 items, 3 images (terminal, lifecycle diagram, cleanup-safety diagram), 24 valid links, Compose v2-to-v5 jump explained.
- Fix needed: none

### git-commands (backlog #98)
- Verdict: ok
- Priority: low
- Checked: Local git 2.43.0 matches the tested block. git-scm.com (web search 2026-12-11): latest stable Git 2.56.1 released 2026-10-26, matching the article; minimum-version labels per command handle the gap honestly.
- Wrong/outdated: none found. The "v2.98.0-rc1 / BreakingChanges" upstream check is unverified in this audit; settle at git-scm.com release notes.
- Missing: none notable. FAQ last H2 with 7 items, 3 images, 12 valid links, safe-undo/reflog/bisect/worktree coverage complete.
- Fix needed: none

### mastra-tools-vs-mcp (backlog #99)
- Verdict: minor
- Priority: low
- Checked: npm registry 2026-12-11: @mastra/mcp latest is 2.13.0 (published 2026-12-09); 2.11.0 was published 2026-11-25, so the article's "2.11" was correct for its 2026-11-28 lab date. RAM figures (74 MB lean, 413 MB via npx) are dated lab measurements, presented as such.
- Wrong/outdated: "@mastra/mcp is at 2.11" is now two patch releases behind (2.13.0, 2026-12-09). MCP revision "2026-07-28" unverified in this audit; settle at modelcontextprotocol.io specification changelog.
- Missing: none structural. FAQ last H2 with 8 items, 5 images including memory chart and decision flowchart.
- Fix needed: bump the "@mastra/mcp 2.11" mention to the current 2.x with a new check date, or date-label it as the November lab snapshot (already partly done)

### linux-commands (backlog #100)
- Verdict: ok
- Priority: low
- Checked: Local host matches tested block: Ubuntu 24.04.3 LTS, kernel 6.8.0-149-generic, git/docker lines consistent. packages.ubuntu.com resolute lists rust-coreutils, supporting the claim that Ubuntu 25.10/26.04 switched most core utilities to uutils while cp/mv/rm stay GNU.
- Wrong/outdated: none found. Stack Overflow Developer Survey 2026 figures (14,099 respondents, Bash/Shell 51.3%, fifth) unverified in this audit; settle at survey.stackoverflow.co.
- Missing: none notable. FAQ last H2 with 7 items, 3 images, 23 valid links, distro-family coverage (apt/dnf/pacman) and modern replacements present.
- Fix needed: none

### secure-ssh-server-linux (backlog #101)
- Verdict: ok
- Priority: low
- Checked: Local openssh-server is 1:9.6p1-3ubuntu13.20 on Ubuntu 24.04.3, exactly as the tested block states (2026-12-11). OpenSSH 10.6p2 released 2026-11-05 confirmed at openssh.org release notes (web search 2026-12-11). regreSSHion CVE-2024-6387 backport framing is correct for LTS.
- Wrong/outdated: none found
- Missing: none notable. FAQ last H2 with 7 items, 3 images, 19 valid links, lockout recovery and ssh.socket/PerSourcePenalties (9.8+) covered with version labels.
- Fix needed: none

### top-ai-github-repos (backlog #102)
- Verdict: minor
- Priority: medium
- Checked: GitHub API 2026-12-11: ollama/ollama 189,946 stars pushed 2026-12-11 (article: 188,421 on 2026-11-29, honest drift), openclaw/openclaw 396,010 stars pushed 2026-12-11 (article: 395,409 on 2026-11-29). Exclusions confirmed: FlowiseAI/Flowise archived=true last push 2026-08-13, microsoft/autogen archived=true. Star/push data honestly dated 2026-11-29 in body and tables.
- Wrong/outdated: Title says "in 2027" but every repo was checked 2026-11-29 and today is 2026-12-11, not 2027. AGENTS.md rule: year in title only when checked that year with a real re-check. The 2027 year claim is unsupported today.
- Missing: none structural. FAQ last H2 with 8 items, 6 images, 46 links, exclusion rationale documented.
- Fix needed: retitle to 2026 now (or re-run the full GitHub check in January 2027 and only then use 2027); do not bump lastmod without the re-check

### docmost-docker-install (backlog #103)
- Verdict: refresh
- Priority: medium
- Checked: GitHub API 2026-12-11: docmost/docmost 22,640 stars, pushed 2026-12-11, AGPL-3.0, not archived. Docker Hub: docmost/docmost latest = 0.98.1 line; postgres:18 and redis:8 tags exist (updated 2026-11-26 / 2026-12-11), so the compose base images are still valid.
- Wrong/outdated: "over 21,200 GitHub stars" (line 30) is stale, now 22,640. No tested/checked date block anywhere; lastmod 2026-08-01 (132 days stale).
- Missing: No FAQ section at all (conclusion is last H2; site standard is FAQ last with 6-8 items). Only 1 relative internal link plus 2 absolute bitdoze.com URLs (style: relative slug links). 8 em/en dashes in prose. Only visual is a generic Cloudflare Tunnel screenshot; the Docmost UI import (imag2, line 22) is dead code and never rendered, so readers get no Docmost screen. Description is 142 chars. Compose uses unpinned :latest with no version/date anchor.
- Fix needed: add dated tested block (Docmost 0.98.x on stated Postgres/Redis), add FAQ H2 with 6-8 items, replace dashes, convert absolute URLs to relative, render or remove the UI screenshot import, add 2-3 relevant internal links, refresh star count with check date

### deploy-filebrowser-docker (backlog #104)
- Verdict: refresh
- Priority: medium
- Checked: GitHub API 2026-12-11: filebrowser/filebrowser archived=true, last push 2026-07-31 (supports the "original is archived, use Quantum" move); gtsteffaniak/filebrowser 9,585 stars, Apache-2.0, pushed 2026-12-11. Docker Hub: gtstef/filebrowser stable and stable-slim tags exist, updated 2026-11-24, so the compose image references still resolve.
- Wrong/outdated: "7.6k+ GitHub stars" for Quantum (line 30) is stale, now 9,585. meta_title carries "(2026)" (65 chars) while the post was last checked 2026-08-02; title itself has no year, so the year sits in the wrong field. "Archived on 2026-09-01" is an announcement date claim; API confirms archived flag and July push, exact archive date unverified here.
- Missing: 48 em/en dashes in prose (hard-constraint violation, worst in shard). FAQ accordions exist (7, group="faq") but sit inside Switching/Troubleshooting sections; there is no FAQ H2 as the last H2 (Conclusion is last), so it fails the FAQ standard despite the count. Description only 89 chars. No tested/checked block. Only image is a generic Cloudflare Tunnel screenshot; no Quantum UI capture. Lastmod 2026-08-02 (131 days stale).
- Fix needed: sweep all 48 dashes, move FAQ questions into a final FAQ H2 (6-8 items), drop "(2026)" from meta_title or re-check and date it, extend description to ~150 chars, update star count with check date, add tested block and one real Quantum UI screenshot, then bump lastmod

### traefik-proxy-docker (backlog #105)
- Verdict: refresh
- Priority: medium
- Checked: GitHub API 2026-12-11: traefik/traefik actively maintained, latest release v3.8.2 published 2026-12-10; Docker Hub library/traefik v3.7 and v3.8 tags both updated 2026-12-10, so the pinned v3.7 example still runs patched branches. FlowiseAI/Flowise archived=true, last push 2026-08-13 (GitHub API 2026-12-11).
- Wrong/outdated: Step 10 deploys flowiseai/flowise:latest (line 502) as the first app behind Traefik, but Flowise was archived in August 2026 and is frozen; presenting an archived, unmaintained app as the worked example is outdated. Guide targets Traefik v3.7 while v3.8.2 is current (v3.7 remains patched, so this is staleness, not breakage).
- Missing: No FAQ section (last H2 is a summary; 6 troubleshooting accordions exist but no FAQ H2 with 6-8 items). No tested/checked date block; lastmod 2026-08-02 (131 days stale). Only 1 inline image (architecture diagram), 4 relative internal links plus 6 absolute bitdoze.com URLs. Example app also pins postgres:16-alpine (still published, but two majors behind current 18).
- Fix needed: replace the Flowise example app with a maintained one (or label Flowise archived and swap it), update Traefik target to v3.8.x with a dated tested block, add FAQ H2 with 6-8 items, convert absolute URLs to relative slug links, add 1-2 screenshots (dashboard/certificate output), then bump lastmod

### Shard 08 findings

# Audit findings, shard 08

Checked 2026-12-11 unless a dated source is named. Live checks used official vendor docs/pricing pages, GitHub tag listings and repo pages, and dated search results; see Checked lines.

### traefik-wildcard-certificate (backlog #106)
- Verdict: minor
- Priority: medium
- Checked: Let's Encrypt lifetime timeline in the post (classic default 64-day on 2027-02-10, 45-day on 2028-02-16, `certificatesDuration` 1536/1080) against letsencrypt.org/docs/cert-lifetimes via search on 2026-12-11, snippet confirms the shortening plan (maximum 47 days from 2029-03-15 at CA/B level), no contradiction found; Traefik latest release is v3.8.2 (2026-12-10, github.com/traefik/traefik/releases/latest), post pins `traefik:v3.7`, still a valid tag.
- Wrong/outdated: none found load-bearing; the v3.7 pin is one minor behind current v3.8.2.
- Missing: no FAQ section at all (0 items, standard is last H2 with 6-8); no tested-on block near the top (no Traefik version, OS or check date stated); 2 relative internal links (several absolute bitdoze.com links exist, so link coverage is better than the flag suggests); 2 em/en dashes in prose.
- Fix needed: add a tested-on line (Traefik version, OS, date rechecked), add a last-H2 FAQ with 6-8 items, fix the 2 dashes, optionally note v3.8.

### kie-ai-video-generation (backlog #107)
- Verdict: ok
- Priority: low
- Checked: Veo 3.1 prices in post ($0.15 Lite / $0.30 Fast / $1.25 Quality per 720p clip, 1 credit about $0.005) against dated external corroboration on 2026-12-11: genmagic.co Kie.ai comparison (Nov 2026) lists Kie Veo 3.1 Fast $0.30 and Veo 3.1 $1.25 per clip, matching the post; post dates its own price check to 2026-11-29 in the description and top notice, so the 2026 references are a genuine same-year recheck, 12 days stale at audit time.
- Wrong/outdated: none found.
- Missing: no formal tested-on block, but the dated price-check notice near the top serves the same purpose; FAQ is present, last, 8 items; 7 inline images; internal links present.
- Fix needed: none.

### opencode-go-vs-clinepass-cheap-models (backlog #108)
- Verdict: ok
- Priority: low
- Checked: OpenCode Go $10/month and Go Plus $40/month against opencode.ai/docs/console/go and opencode.ai/console/go via search/fetch on 2026-12-11, both confirmed verbatim; fetched the Go docs page and confirmed model slugs kimi-k3 and Qwen3.8 family are listed; the post dates its roster check to 2026-11-29 (lastmod 2026-12-04), legitimate same-year recheck.
- Wrong/outdated: none found.
- Missing: none notable; FAQ last with 8 items, 10 inline images, dated roster in the description.
- Fix needed: none (recheck rosters again when either plan changes its model list).

### traefik-basic-authentication (backlog #109)
- Verdict: minor
- Priority: medium
- Checked: basicauth middleware syntax (`traefik.http.middlewares.<name>.basicauth.users`, `usersFile`, bcrypt `$2y$` hashes, `removeHeader`) is current Traefik v3 documented behaviour, no deprecated flags found in the snippets; example pins `traefik:v3.3` while latest is v3.8.2 (2026-12-10, GitHub releases), old minor but a valid, working tag.
- Wrong/outdated: none found load-bearing.
- Missing: FAQ exists only as 5 Accordion items buried under "Common issues and troubleshooting", not as a last H2 FAQ with 6-8 items (Limitations and closing sections follow it); no tested-on block; 4 dashes, all in code comments (`# Public router — no auth` etc.), which still violate the prose rule as written; description truncated with an ellipsis at 146 chars.
- Fix needed: promote the troubleshooting accordions into a final `## FAQ` with 6-8 items, add tested-on line, replace comment dashes with colons, shorten the description.

### traefik-redirect-http-https (backlog #110)
- Verdict: minor
- Priority: medium
- Checked: "Tested with Traefik v3.7" notice and the claim Traefik v2.11 reached end of life in February 2026; latest release is now v3.8.2 (2026-12-10, github.com/traefik/traefik/releases/latest), so v3.7 pin valid but behind; CVE-2025-32431 patched in v3.3.6+ is consistent with the post's pinning advice; the (2026) in meta_title is backed by the dated tested notice from the August 2026 update.
- Wrong/outdated: none found; v3.7 advice is a minor version behind, not false.
- Missing: no FAQ (0 items) and FAQ is not the last H2; 0 inline images (a terminal-only guide can survive this, but an entrypoint diagram would help); no OS/date in the tested notice beyond the version; 1 dash in prose (the 2026 VPS-prices promo line).
- Fix needed: add last-H2 FAQ (6-8), extend tested notice with OS and check date, fix the dash, consider noting v3.8.

### carrd-floating-menu (backlog #111)
- Verdict: minor
- Priority: low
- Checked: Carrd plan pricing in the post (Pro Lite $9/yr, Pro Standard $19/yr, Pro Plus $49/yr, Embed/code allowed from Pro Standard) against a dated November 2026 pricing source (scienceofapps.com/carrd-pricing, retrieved 2026-12-11) listing the same $9/$19/$49 tiers; the core claim that Free and Pro Lite cannot use custom Code Embeds matches.
- Wrong/outdated: none found.
- Missing: no FAQ section; title is short at 45 chars and description at 145 chars (both flagged); 1 dash in prose (Black Friday 2026 promo line); only 1 inline image for a visual UI task where the reader must recognise the Embed element and resulting menu (the linked back-to-top embed screenshot helps but is not this menu).
- Fix needed: add FAQ (6-8, last H2) covering plan requirement and mobile/z-index failures, add a screenshot of the working floating menu, fix dash, lengthen title/description modestly.

### memos-install (backlog #112)
- Verdict: refresh
- Priority: medium
- Checked: current Memos release is 26.11.3 (2026-11-28, github.com/usememos/memos/releases/latest) under a new calendar version scheme, repo now under usememos (65,036 stars on GitHub, fetched 2026-12-11); official docs confirm `neosmemo/memos:stable` still tracks latest stable and show a pin example of `26.11.3`, so the post's `:stable` compose command still works.
- Wrong/outdated: post presents "Memos v0.27 to v0.30" as the current what's-new (v0.30.0, July 2025, "over 60,000 stars as of v0.30.0") with no mention of the 26.x releases; pin example `neosmemo/memos:0.29.0` is mountable but roughly 16 months of releases old.
- Missing: no FAQ; no tested-on block (no version/OS/date near the top); 1 relative internal link (absolute bitdoze.com links exist); 3 dashes in prose/code comments; "What's new" section needs replacing, not extending.
- Fix needed: rewrite version/what's-new content around 26.11.3 with a dated tested-on block, add FAQ, update star count, fix dashes.

### bsi-security-report-docker-ufw (backlog #113)
- Verdict: ok
- Priority: low
- Checked: the load-bearing technical claims (Docker-published ports bypass ufw, DOCKER-USER chain fix, bind to 127.0.0.1) match the linked official Docker docs (docs.docker.com/engine/network/packet-filtering-firewalls and port-publishing, linked in post); BSI/CERT-Bund and Hetzner forwarding claims cite BSI pages checked 2026-11-29 in-text; lastmod 2026-11-29, FAQ last with 8 items, 8 inline images, 12 internal links.
- Wrong/outdated: none found.
- Missing: none notable.
- Fix needed: none.

### dokploy-docker-compose-app (backlog #114)
- Verdict: refresh
- Priority: medium
- Checked: current Dokploy release line is v0.31.x (git ls-remote tags on github.com/dokploy/dokploy reach v0.31.11, checked 2026-12-11) versus the post's references to v0.22.0-era UI (Domains tab DNS validation "since v0.22.0", screenshots from 2024, video recorded on an earlier version, admitted in the post's own video note).
- Wrong/outdated: Flowise example uses unpinned `flowiseai/flowise:latest` plus a brittle `sleep 3; flowise start` entrypoint with no version floor stated for Flowise or PostgreSQL; no claim found outright false, but the example is not reproducible as written.
- Missing: no FAQ; no tested-on block (no Dokploy version tested against, OS, or date near the top); screenshots are 2024-era for a UI that has since moved to v0.31.
- Fix needed: re-shoot the Domains-tab screenshots on current Dokploy, state tested version/date, pin Flowise and Postgres images (or warn about `:latest`), add last-H2 FAQ.

### nexterm-docker-install (backlog #115)
- Verdict: minor
- Priority: low
- Checked: latest Nexterm tag is v1.2.3-BETA and repo has 5,182 stars (git ls-remote --tags and github.com/gnmyt/Nexterm, checked 2026-12-11), versus the post's "v1.2.2-BETA with nearly 5,000 stars"; the post's own advice to pin `nexterm/aio:1.2.2-BETA` still resolves but is one beta behind.
- Wrong/outdated: version/star figures one step stale (1.2.2-BETA/~5,000 vs 1.2.3-BETA/5,182); no load-bearing claim false.
- Missing: no FAQ; no tested-on block; 2 relative internal links (several absolute bitdoze.com links exist); host-vs-bridge network section present (good), but no beta-status warning near the top despite every release being a BETA.
- Fix needed: bump version/star references or drop them for a dated check line, add FAQ and tested-on block noting BETA status, fix the 1 dash.

### postfix-external-smtp (backlog #116)
- Verdict: minor
- Priority: medium
- Checked: provider table against official pricing pages on 2026-12-11: Brevo Starter from $9/month (help.brevo.com) matches; Mailgun free 100/day and Basic $15/month matches dated Nov 2026 sources; Resend free 3,000/month (100/day) and Pro $20/month matches resend.com pricing reporting; SMTP2GO free 1,000/month and plans from $15/month matches smtp2go.com/pricing fetched directly; SendGrid 60-day trial (100/day) then Essentials $19.95/month matches dated Nov 2026 reporting.
- Wrong/outdated: Amazon SES per-email fee stated as $0.10/1,000 emails; official AWS SES pricing page (aws.amazon.com/ses/pricing, fetched 2026-12-11) lists $0.08/1,000 emails for 0-10M/month. Correction: use $0.08.
- Missing: no FAQ; 0 inline images (acceptable for a terminal guide, a DNS-records screenshot would be the one useful visual); no tested-on block (Postfix/Ubuntu versions and check date not stated).
- Fix needed: correct SES fee to $0.08/1,000, add FAQ and tested-on line, fix the 1 dash.

### sink-install (backlog #117)
- Verdict: refresh
- Priority: medium
- Checked: latest Sink tag is v0.3.7 with 7,331 GitHub stars (git ls-remote --tags and github.com/miantiao-me/Sink, checked 2026-12-11) versus the post's "now at v0.3.0" and "around 7,000 stars"; Cloudflare D1 overage claim ($0.001 per million rows read, Workers Paid $5/month) corroborated by dated Oct 2026 D1 pricing analysis retrieved 2026-12-11.
- Wrong/outdated: version position stale by seven patches (v0.3.0 claimed current, v0.3.7 is latest); star count drifted; the (2026 Guide) title year rests on the August 2026 D1 rewrite, which was real, but the version claims have since moved.
- Missing: no FAQ (13 H2s, none a FAQ); no tested-on block; 8 dashes in prose (the verification checklist bullets); Cloudflare dashboard steps (D1/KV/binding creation) have no screenshots, only 2 images early in the post.
- Fix needed: update version/star claims with a dated check line, add FAQ and UI screenshots for the binding steps, fix dashes.

### install-wezterm-mac (backlog #118)
- Verdict: refresh
- Priority: medium
- Checked: upstream WezTerm stable releases stalled at 2024-02-03 (github.com/wez/wezterm/releases, checked 2026-12-11) while nightly builds continue (open Jan 2026 issue #7522 still discusses `brew upgrade --cask wezterm@nightly`, and the `--no-quarantine` flag the docs recommend is deprecated in Homebrew); `brew install --cask wezterm` still resolves per that issue trail, but the post states no WezTerm version, macOS version, or check date.
- Wrong/outdated: no single false command found, but the guide presents a Feb 2024-stable project as a current recommendation with no maintenance-status note; Powerlevel10k section sits oddly beside the Starship/Ghostty alternative, and bundled Nerd Font Symbols version (v3.3.0) is a 2024-era figure.
- Missing: no FAQ; 0 inline images for a terminal-appearance guide (no screenshot of the finished prompt/font ligatures); no tested-on block; lastmod August 2026 with no visible recheck evidence in the text.
- Fix needed: add tested-on block (WezTerm build, macOS, date), note stable-vs-nightly status honestly, add a terminal screenshot, add FAQ, trim or date the Powerlevel10k section.

### swap-usage-linux (backlog #119)
- Verdict: minor
- Priority: low
- Checked: core methods are evergreen kernel interfaces (`VmSwap` in /proc/<pid>/status, smaps_rollup since kernel 4.14, vm.swappiness 0-200 since kernel 5.8, cgroups v2 swap files) and no deprecated flags were found in the scripts; the htop-no-SWAP-column claim cites htop issue #1712 and the htop FAQ in-post and remains the documented position; procps-ng 3.3.10+ SWAP-column caveat is sourced to Red Hat KB 237633 in-post.
- Wrong/outdated: none found.
- Missing: no FAQ; 0 inline images (fine for CLI content); no tested-on block (no kernel/distro/date stated); only 1 relative internal link despite absolute bitdoze.com links existing; 9 dashes in prose, the worst in this shard.
- Fix needed: add FAQ and tested-on line, replace the 9 prose dashes (headings take colons per house style).

### self-hosted-airtable-alternatives (backlog #120)
- Verdict: refresh
- Priority: medium
- Checked: Airtable pricing in post ($20/user/month Team annual, $45 Business annual) confirmed against airtable.com/pricing via search on 2026-12-11; GitHub stars/tags fetched 2026-12-11: NocoDB 65,715 stars (post says 64.4k, latest tag v2026.06.1 vs post's 2026.05.2 reference), Teable 22,085 (post 21.6k), Baserow 6,539 (post 5.5k, about 19% low), Grist 12,184 (post 11.4k), undb-io/undb 2,973 (post 3.0k, and post itself notes undb's last push was July 2025), Mathesar 5,200 (post 5.1k).
- Wrong/outdated: star table stale on every row, worst Baserow 5.5k vs current 6.5k; NocoDB version reference two releases behind; $5,400/year math for 10-person Business team checks out at $45 ($45 x 10 x 12), so pricing claims themselves are correct.
- Missing: only 1 relative internal link (absolute bitdoze.com links exist); 4 dashes in prose (including the $20-45 range written with an en dash); the (2026) title year is backed only by the August 2026 lastmod with no in-text dated recheck note; undb viability caveat is present in body text but the recommendation lists still point to it without a fresh-activity check date.
- Fix needed: refresh star/version table with an explicit "checked 2026-12-11" line or drop star counts, add dated recheck note for the 2026 title, fix dashes, add relative internal links to the individual tool guides.

### Shard 09 findings

# Shard 09 findings (checked 2026-12-11)

### sever-monitoring (backlog #121)
- Verdict: refresh
- Priority: medium
- Checked: Beszel version/stars via GitHub API and `git ls-remote --tags` (2026-12-11): latest tag v0.21.2, 28,050 stars. Article states 0.18.7 and 22,700+ stars. Internal links all resolve to existing slugs (verified locally).
- Wrong/outdated: "Version 0.18.7, 22,700+ GitHub stars" -> v0.21.2, 28,050 stars (github.com/henrygd/beszel, 2026-12-11). Prometheus/Grafana and Netdata RAM figures in the comparison table are unverified in article (no dated source; settle against each vendor's docs).
- Missing: No FAQ section (last H2 is Conclusions), no tested/checked block near top, 60 em/en dashes in prose.
- Fix needed: Update Beszel version/stars and re-verify RAM figures, add tested block, add FAQ as last H2, strip dashes.

### ai-images-mac (backlog #122)
- Verdict: refresh
- Priority: medium
- Checked: FLUX.2 [klein] 4B release January 2026 and Apache 2.0 license, Draw Things+ $8.99/mo on drawthings.ai (US App Store also lists $12.99) via web search 2026-12-11. FLUX.1 dev non-commercial license claim matches BFL licensing as described in article.
- Wrong/outdated: none confirmed. The 50-second M4 Pro benchmark, Q6_K ~10GB guidance, and "FLUX 3 early access mid-2026" claim are unverified in article (no dated test block; settle with a dated local run on named hardware/macOS version).
- Missing: No FAQ, 0 inline images although the core steps are Draw Things UI actions (model picker, settings), no tested block with macOS version/date near top.
- Fix needed: Add FAQ (6-8), 2-3 dated Draw Things screenshots, tested block (Mac model, RAM, macOS, Draw Things version, date).

### mac-find-big-files (backlog #123)
- Verdict: minor
- Priority: medium
- Checked: Commands and concepts (Finder search, `mdfind`, `ncdu`, Full Disk Access, `sudo find`) are standard macOS tooling; macOS Sequoia and Tahoe naming current in description. Internal links resolve (verified locally).
- Wrong/outdated: none confirmed. "Apple Intelligence uses ~7 GB" notice is unverified in article (settle against Apple support storage guidance for the named macOS version).
- Missing: FAQ has 5 items (standard is 6-8) and is correctly last; 0 inline images for the Finder/storage steps; 28 dashes; no tested block naming macOS version/date.
- Fix needed: Add 1-3 FAQ items, add Finder Storage screenshot(s), add tested block, strip dashes.

### docker-bypasses-firewall (backlog #124)
- Verdict: minor
- Priority: medium
- Checked: CVE-2025-54388 affects Docker/Moby 28.2.0-28.3.2 with firewalld reload, fixed in 28.3.3 (scout.docker.com, 2026-12-11); Docker 29 native nftables backend is experimental (docs.docker.com/engine/network/firewall-nftables). ufw-docker 6,891 stars (GitHub API, 2026-12-11), so "6.6k+" is still true.
- Wrong/outdated: none confirmed.
- Missing: No FAQ section (last H2 Conclusion), 0 inline images/diagram for iptables chains, tested block names Docker 28.x/29.x but no OS or test date.
- Fix needed: Add FAQ as last H2, add dated tested block (OS, Docker exact version, date), optional chain diagram.

### ssh-proxyjump-jumphost (backlog #125)
- Verdict: minor
- Priority: low
- Checked: ProxyJump built into OpenSSH since 7.3 claim is correct (OpenSSH release history, 2026-12-11 web check). Internal links resolve; only 2 internal links measured.
- Wrong/outdated: none found.
- Missing: No FAQ, few internal links for a hub-like SSH topic (no link to ssh-tunneling-linux found in count), title flagged at 62 chars, 19 dashes, no tested block (OpenSSH version/OS/date).
- Fix needed: Add FAQ as last H2, add tested block, add contextual links to ssh tunneling/secure-ssh posts, trim title, strip dashes.

### crowdsec-secure-server (backlog #126)
- Verdict: wrong-facts
- Priority: high
- Checked: Latest CrowdSec tag v1.8.3 and 16,047 stars (GitHub tags/API, 2026-12-11). CVE-2026-44982 fixed in 1.7.8 per GHSA-rw47-hm26-6wr7, affecting 1.5.0-1.7.7. Official pricing page describes Console Premium as pay-as-you-grow per enrolled engine, no flat $31/mo found (crowdsec.net/pricing, 2026-12-11).
- Wrong/outdated: "Version 1.7.8 ... is the latest stable release" and "over 14,000 stars" -> v1.8.3, 16,047 stars. "Premium starts at $31/month" -> no flat $31 price on official pricing page checked 2026-12-11. Advice to update to 1.7.8 is superseded by 1.8.3.
- Missing: No FAQ, only 1 inline image, 11 dashes, year in title is justified only if the 1.8.3 re-check is done.
- Fix needed: Update version/stars/CVE advice to 1.8.3, remove or source the $31 Premium price, add FAQ, strip dashes.

### ssh-tunneling-linux (backlog #127)
- Verdict: minor
- Priority: medium
- Checked: Ed25519 ssh-keygen default since OpenSSH 9.5 (October 2023) is correct (openssh.org release notes, 2026-12-11). Hetzner pricing checked 2026-12-11: successor CX23 is EUR 5.49/mo ex VAT in DE/FI from 2026-06-15, EUR 4.67 in Helsinki after 2026-11-10 reduction (docs.hetzner.com price adjustment).
- Wrong/outdated: "Hetzner ... starting at ~4 EUR/month" is stale -> CX23 EUR 5.49 (DE/FI) / 4.67 (Helsinki) ex VAT, IPv4/VAT separate (Hetzner docs, 2026-12-11).
- Missing: No FAQ H2 as last section (2 accordions elsewhere do not count), 25 dashes, no tested block with OpenSSH version/OS/date.
- Fix needed: Update Hetzner price, add FAQ as last H2, add tested block, strip dashes.

### ai-coding-tools (backlog #128)
- Verdict: refresh
- Priority: medium
- Checked: GitHub Copilot Pro $10/mo and June 2026 move to GitHub AI Credits, Claude Pro $20 / Max $100, Cursor Pro $20 (github.com/features/copilot/plans, claude.com/pricing, cursor.com/pricing, checked 2026-12-11). Spot-checked table prices match.
- Wrong/outdated: none confirmed in spot-checks. Dozens of table entries (star counts such as OpenCode ~193k, Codex ~105k, Cline ~66k, Goose ~52k; tier prices for v0, bolt.new, Lovable, Replit, Trae, Kiro, Antigravity) are unverified in article for Dec 2026 and need a dated re-check; settle per vendor pricing page / GitHub repo.
- Missing: No FAQ, 0 inline images, frontmatter has no lastmod although body cites a 29 November 2026 check, so the 2026 title year is not backed by metadata.
- Fix needed: Add lastmod matching the re-check date, re-verify table prices/stars with dated sources, add FAQ and comparison visuals.

### sound-blaster-gs5-review (backlog #129)
- Verdict: minor
- Priority: low
- Checked: Creative US store lists GS5 at $89.99 promo / $99.99 normal (us.creative.com, 2026-12-11), matching article "$90 to $100". Firmware v1.25.251009.1430 released 2025-10-22 is still the latest listed (support.creative.com, 2026-12-11).
- Wrong/outdated: none found.
- Missing: No FAQ section (last H2 Final Verdict), 16 dashes. Has 4 inline images and a dated firmware/price basis, so the 2026 title year is defensible.
- Fix needed: Add FAQ as last H2, strip dashes, re-date the price check line.

### fasthtml-multiple-pages (backlog #130)
- Verdict: refresh
- Priority: medium
- Checked: python-fasthtml latest is 0.15.3 on PyPI (2026-12-11); 0.15.0 (2026-11-28) defaults to HTMX 4 with `htmx_cfg` (github.com/AnswerDotAI/fasthtml releases/CHANGELOG). Article pins/targets 0.14.11 and description says "FastHTML 0.14". Internal links resolve; series field = "2".
- Wrong/outdated: Tutorial target 0.14.x is superseded; readers following unpinned `pip install python-fasthtml` get 0.15.3 with HTMX 4 default, behavior the article never mentions. Pinned installs still reproduce, so this is staleness, not a broken pin.
- Missing: 0 inline images for project structure/routing (diagram would help), 20 dashes. FAQ present with 6 items as last H2 (meets standard).
- Fix needed: Add 0.15/HTMX 4 upgrade note or retarget/re-test the tutorial on 0.15.3, update description version, strip dashes.

### fasthtml-start (backlog #131)
- Verdict: refresh
- Priority: medium
- Checked: PyPI python-fasthtml 0.15.3 requires Python >=3.11 (2026-12-11); 0.15.0 defaults to HTMX 4 (AnswerDotAI/fasthtml releases). Article troubleshooting says Python below 3.10 causes ModuleNotFoundError while the tutorial is written against the 0.14 era. Internal links resolve; series "1".
- Wrong/outdated: Python minimum guidance (3.10) is wrong for current installs: latest python-fasthtml needs >=3.11 (PyPI, 2026-12-11). "5 minutes" meta promise and serve() production notes are untested against 0.15.3.
- Missing: No FAQ, 0 inline images, 30 dashes, description flagged long in mechanical data.
- Fix needed: Retarget or annotate for 0.15.3/HTMX 4 and Python >=3.11, add FAQ as last H2, strip dashes.

### hqbase-self-hosted-shared-inbox (backlog #132)
- Verdict: ok
- Priority: low
- Checked: Cloudflare Workers Paid $5/mo minimum, 10M requests and 30M CPU-ms included, Email Sending 3,000/mo included then $0.35 per 1,000 (developers.cloudflare.com/workers/platform/pricing and email-service pricing, 2026-12-11). Article cost examples ($5 / $7.45 / $14.45 / $38.95 at 3k/10k/30k/100k sends) recompute correctly. FAQ 8 items as last H2, 18 inline images, 0 dashes, lastmod 2026-11-29.
- Wrong/outdated: none found. HQBase Stable 1.4.0 (2026-09-06) / Nightly 1.4.5 (2026-10-12) and competitor prices (Front, Zoho, Google Workspace) are author/product claims not independently verified 2026-12-11; settle against HQBase release notes and each vendor pricing page.
- Missing: none notable.
- Fix needed: none.

### fasthtml-complex-ai-tools (backlog #133)
- Verdict: wrong-facts
- Priority: high
- Checked: PyPI pydantic-ai latest 2.80.0 requires Python >=3.11 (2026-12-11); python-fasthtml 0.15.3 also >=3.11. OpenRouter gpt-4o-mini $0.15/$0.60 per 1M tokens confirmed (openrouter.ai, 2026-12-11).
- Wrong/outdated: "Python 3.10+, required by Pydantic AI" -> current pydantic-ai requires >=3.11, so a reader on 3.10 cannot install the stack as written today. "You get free credits on signup" and "500+ models" are unverified in article (settle on openrouter.ai pricing/keys pages).
- Missing: No FAQ, 0 inline images, 18 dashes, FastHTML 0.14-era code untested against 0.15.3/HTMX 4.
- Fix needed: Correct Python requirement to >=3.11 (or pin older deps explicitly), re-test on python-fasthtml 0.15.3 + pydantic-ai 2.80.0, add FAQ, strip dashes.

### fasthtml-pydenticai-tools (backlog #134)
- Verdict: refresh
- Priority: medium
- Checked: PyPI pydantic-ai 2.80.0 (>=3.11) and python-fasthtml 0.15.3 (2026-12-11). OpenRouter gpt-4o-mini $0.15 input / $0.60 output per 1M tokens confirmed (openrouter.ai, 2026-12-11), matching article. Internal links resolve; series "3".
- Wrong/outdated: none confirmed, but article targets "PydanticAI >= v2.0" and "FastHTML >= 0.14.11" with unpinned installs, so readers land on 2.80.0/0.15.3 (HTMX 4 default) that the tutorial never tested. `~openai/gpt-latest` alias claim is unverified in article (settle on openrouter.ai/models).
- Missing: No FAQ, 0 inline images, 37 dashes, no dated tested block.
- Fix needed: Pin or re-test against current majors (declare exact tested versions), add FAQ and tested block, strip dashes.

### fasthtml-sqlite-db (backlog #135)
- Verdict: refresh
- Priority: medium
- Checked: OpenAI deprecations list gpt-3.5-turbo-0125 shut down 2026-10-23 (developers.openai.com/api/docs/deprecations, 2026-12-11), matching article. PyPI fastlite 0.2.4 and python-fasthtml 0.15.3 current (2026-12-11). Series fields verified locally: this post "5", fasthtml-pydenticai-tools "3", fasthtml-complex-ai-tools "4".
- Wrong/outdated: Intro says "In [part 4](/fasthtml-pydenticai-tools/)" -> that slug is series part 3; part 4 is fasthtml-complex-ai-tools. FastHTML 0.14-era code is superseded by 0.15.3/HTMX 4, unmentioned in article.
- Missing: No FAQ section (last H2 Next steps), 0 inline images, 11 dashes.
- Fix needed: Fix part numbering/link, add 0.15 note or re-test, add FAQ as last H2, strip dashes.

### Shard 10 findings

# Shard 10 audit findings (checked 2026-12-11)

### fasthtml-user-auth (backlog #136)
- Verdict: refresh
- Priority: medium
- Checked: FastHTML current release on PyPI (`python-fasthtml` 0.15.3, checked 2026-12-11) against the article, which pins no FastHTML version; internal series links (`/fasthtml-start/`, `/fasthtml-multiple-pages/`, etc.) resolve to existing slugs; default LLM in code is inherited `openai/gpt-4o-mini` (line 465), not load-bearing for the auth flow.
- Wrong/outdated: none confirmed load-bearing. Whether `GitHubAppClient` and the Beforeware flow still match FastHTML 0.15.3 is unverified in the article; the FastHTML docs/changelog for 0.15.x would settle it.
- Missing: FAQ section entirely (mechanical faq=0); no tested-with block (FastHTML/Python versions, OS, date) near the top; no inline screenshots of the GitHub OAuth consent screen or admin UI where a reader must recognise a screen; 1 dash flag to clean.
- Fix needed: add tested-with block + 6-8 item FAQ as last H2, add OAuth/admin screenshots, re-verify auth code against FastHTML 0.15.3 and pin the version.

### windsurd-build-astro-blog (backlog #137)
- Verdict: wrong-facts
- Priority: high
- Checked: Devin Desktop pricing against devin.ai/pricing (checked 2026-12-11): Pro $20/mo and Max $200/mo match the article; Teams does not. Node 22.12.0+ requirement and Astro 7/Tailwind 4 framing are consistent with a genuine August 2026 re-check, so the 2026 title year is earned.
- Wrong/outdated: "Teams ($40/user/mo)" (line 296) -> official pricing lists Teams at $80/month shared for up to 100 members, not $40/user/month (devin.ai/pricing, 2026-12-11).
- Missing: FAQ entirely; no inline images; description 149 chars over the limit; 12 dash flags; the `@tailwindcss/vite` workaround is hedged ("may be fixed") rather than verified.
- Fix needed: correct Teams pricing, trim description, clean dashes, add FAQ as last H2 and screenshots of the Devin Desktop/scaffold flow.

### dokploy-python-railpack-uv (backlog #138)
- Verdict: minor
- Priority: low
- Checked: Dokploy Cloud Hobby $4.50/mo per server against dokploy.com/pricing (checked 2026-12-11) - matches. Current upstream versions via git tags: Dokploy v0.31.11, Railpack v0.46.1 (2026-12-11), versus the article's Railpack v0.35.0 browser-binary note.
- Wrong/outdated: none confirmed. The v0.35.0 browser-binaries behaviour and `MISE_PYTHON_COMPILE=1` workaround are unverified against Railpack 0.46.x; Railway's railpack repo/docs would settle it.
- Missing: FAQ entirely; no tested-with block (Dokploy/Railpack/uv versions, date); only 4 internal links, none to the newer `/hindsight-docker-deploy/` or `/pluton-self-hosted-backup/` Docker guides. Prerequisites, verify step, troubleshooting and cost notes are present; 2 screenshots present.
- Fix needed: add 6-8 item FAQ as last H2, add tested-with versions, re-verify the Railpack browser note on 0.46.x, clean 4 dash flags.

### uv-get-start (backlog #139)
- Verdict: wrong-facts
- Priority: high
- Checked: uv latest on PyPI/GitHub 0.13.14 with 93,198 stars (checked 2026-12-11) vs article's uv 0.12.5 / ~88,800 stars (August 2026). Python release status via devguide.python.org (checked 2026-12-11): Python 3.15.0 released 2026-10-09 (PEP 790); 3.14 (Oct 2025, PEP 745) is now in bug-fix, not the current feature release.
- Wrong/outdated: "As of August 2026, Python 3.14 is the current stable feature release... Python 3.15 is in release candidate" -> 3.15.0 shipped 2026-10-09 and is the current feature release (devguide.python.org, 2026-12-11). Star count 88,800 -> 93,198 (GitHub API, 2026-12-11). uv 0.12.5 "current" -> 0.13.14.
- Missing: FAQ present but 11 items (standard is 6-8) and not last (Troubleshooting/Conclusion order needs checking); only 1 internal link despite sibling uv guides (`/uv-run-scripts-guide/`, `/uv-text-to-speech-script/`, `/dokploy-python-railpack-uv/`); 17 dash flags; only 1 inline image (SVG).
- Fix needed: update Python 3.14/3.15 status and uv/star numbers with a dated re-check, trim FAQ to 6-8, add cross-links to the other uv posts, clean dashes. Title year 2026 is only defensible if this re-check is actually done.

### agno-get-start (backlog #140)
- Verdict: wrong-facts
- Priority: high
- Checked: Agno latest on PyPI/GitHub is 3.3.3 (checked 2026-12-11) vs article's "verified against Agno 2.8.6 (August 2026)" and "v3.x" teaser. Agno's own v3 migration guide (docs.agno.com/other/v3-migration, checked 2026-12-11) documents breaking changes in v3.0: runs moved to their own table requiring a database migration, renamed agent parameters. GitHub stars ~43,465 today vs "~40k" in the article.
- Wrong/outdated: Agno 2.8.6 presented as the current verified version -> 3.3.3 is current and 3.0 is a breaking release requiring migration (PyPI/GitHub tags + docs.agno.com, 2026-12-11), so 2.x code (e.g. DuckDuckGoTools/session handling) cannot be presented as current without a v3 migration note. `model="openai:gpt-5.5"` availability is unverified in the article.
- Missing: FAQ present but only 5 items and not last; no inline images; no tested-with block beyond the prose version claim; 48 dash flags (worst in shard); only 4 internal links.
- Fix needed: migrate or explicitly pin-and-date the 2.x code, add v3 migration warning, DO NOT bump to 3.x claims without re-running the code; expand FAQ to 6-8 as last H2, clean dashes, add screenshots of AgentOS/output.

### fish-audio-image-video-generation (backlog #141)
- Verdict: minor
- Priority: low
- Checked: Fish Audio billing page and Fish Creative launch post (fish.audio/app/billing, beta.fish.audio/blog/image-video-generation-mcp, checked 2026-12-11): Free $0/8,000 credits images-only, Plus $15/mo ($132/yr, 250,000 credits), Pro $100/mo ($900/yr, 2,000,000), Max $999/mo ($8,988/yr) all match the article's 2026-11-29 check. MCP untested disclaimer in the article is honest.
- Wrong/outdated: Max plan credits "Not shown on the plan cards" (2026-11-29) -> current billing page shows 25,000,000 credits/month for Max (fish.audio, 2026-12-11). The first-month campaign the article counted down to 2026-12-05 has expired; a newer first-year promo is shown, so the campaign note is stale.
- Missing: none notable. FAQ 8 items last, 7 inline images, dated price check, affiliate disclosure at top. Model lists (Seedance 2.5, Kling O3, WAN 3.0, etc.) are unverified beyond the vendor page snapshot.
- Fix needed: update Max credits + promo wording with a fresh dated check; everything else stands.

### google-adk-multi-agent-search (backlog #142)
- Verdict: wrong-facts
- Priority: high
- Checked: google-adk on PyPI is 2.16.1 requiring Python >=3.11 (checked 2026-12-11) vs article's "tested against Google ADK 2.7.1 (Aug 2026)" and prerequisite "Python 3.10+". Crawl4AI 0.9.6 and langchain-tavily 0.2.18 on PyPI (2026-12-11).
- Wrong/outdated: "Python 3.10+ installed (ADK 2.x requires it)" -> current google-adk 2.16.1 declares requires_python >=3.11 (PyPI, 2026-12-11); a 3.10 reader following the prerequisite fails at install. Tavily "1,000 free credits/month, $0.008/credit PAYG" and `gemini-flash-latest` alias are unverified in the article; tavily.com/pricing and Google's model list would settle them.
- Missing: FAQ entirely; no inline images (no `adk web` UI screenshot); no dated cost/limits re-check; benefits from links to `/agno-workflow-writing-team/` and `/agno-get-start/` as the Agno alternative.
- Fix needed: fix Python prerequisite to >=3.11, re-verify Tavily free tier/PAYG and the Gemini model id, add FAQ + `adk web` screenshot, add tested-with block with current versions.

### agno-workflow-writing-team (backlog #143)
- Verdict: wrong-facts
- Priority: high
- Checked: Agno latest 3.3.3 on PyPI/GitHub (checked 2026-12-11) vs article's "complete rewritten code for Agno v2.9+ / Workflows 2.0" and "Updated for Agno 2.x". Agno v3 migration guide (docs.agno.com/other/v3-migration, 2026-12-11) lists breaking changes covering agents, teams and workflows plus a mandatory runs-table migration.
- Wrong/outdated: Agno 2.x/Workflows 2.0 code presented as current -> Agno 3.x is current with breaking workflow/agent changes (2026-12-11), so the DuckDuckGoTools `enable_search/enable_news` code and workflow wiring must be re-verified or pinned to 2.x with a dated note. `ddgs` package rename note is correct for 2.x but unverified for 3.x.
- Missing: FAQ entirely; no inline images (no Streamlit UI screenshot); only 1 internal link (to a VPS pricing post) despite `/agno-get-start/`, `/agno-squad/`, `/agno-mcp-tools-context7/` being the natural series links; 5 dash flags.
- Fix needed: pin to Agno 2.x with tested versions/date or migrate the code to 3.x, add FAQ + Streamlit screenshot, add series cross-links.

### pluton-self-hosted-backup (backlog #144)
- Verdict: minor
- Priority: low
- Checked: Pluton tags on GitHub (plutonhq/pluton, checked 2026-12-11): v0.25.0 is now latest; v0.24.0 (2026-11-23) matches the article's checked version. Restic/rclone versions shipped in the image and the 95/165 MiB RAM figures are the author's own dated 2026-11-29 measurements.
- Wrong/outdated: "The current release is v0.24.0" -> v0.25.0 now exists (GitHub tags, 2026-12-11); changelog impact on the wizard/settings is unverified in the article. Zerobyte PRO "$59 a year, 5 machines" is unverified here; zerobyte's pricing page would settle it.
- Missing: none notable. FAQ 7 items, 9 real screenshots, verified restore, idle RAM, troubleshooting, Zerobyte comparison. This is the shard's reference example.
- Fix needed: check the 0.25.0 changelog, bump the version claim with a dated note if nothing breaks, verify Zerobyte PRO price.

### agno-mcp-tools-context7 (backlog #145)
- Verdict: wrong-facts
- Priority: high
- Checked: Context7 official pricing (context7.com/plans, checked 2026-12-11): Free 1,000 calls/month, Pro $10/seat/month with 2,000 calls per seat, additional usage $5 per 1,000 calls. Context7 npm `@upstash/context7-mcp` latest is 4.9.9 (npm registry, 2026-12-11). Agno latest is 3.3.3 (PyPI, 2026-12-11) vs article's Agno v2.7.3+ references.
- Wrong/outdated: Pro "5,000/seat + $10/1,000 additional" -> official terms are 2,000 calls/seat and $5/1,000 additional (context7.com/plans, 2026-12-11). Agno code anchored to v2.7.3 while 3.x (breaking) is current. `gpt-5.4-mini`/`gpt-5.4` model ids are unverified in the article.
- Missing: FAQ has 6 items but is not the last H2 (article ends with "Final thoughts"); no inline images; title year 2026 needs the re-check this fix provides; 2 dash flags.
- Fix needed: correct Context7 Pro quota/overage prices, move FAQ to last H2 with 6-8 items, pin or migrate Agno version, verify the OpenAI model ids.

### tanstack-start-get-start (backlog #146)
- Verdict: wrong-facts
- Priority: high
- Checked: TanStack blog/docs (tanstack.com/blog/tanstack-start-1-0 and getting-started, checked 2026-12-11): TanStack Start 1.0 went stable 2026-10-13 (`@tanstack/react-start@1.169`); scaffolding is now `npx @tanstack/cli@latest create`; stable requires Vite 8, `.inputValidator()` is replaced by `.validator()`, `useSession` is removed. The article's internal link `/astro-vs-nextjs-vs-tanstack-start-which-wins-2026/` is broken: the existing slug is `/astro-vs-nextjs-vs-tanstack-start-which-wins/` (no `-2026`).
- Wrong/outdated: "TanStack Start is now at v1 Release Candidate, feature-complete with a stable API" -> 1.0 stable shipped 2026-10-13 (tanstack.com, 2026-12-11), with the migration changes above. `npm create convex@latest -- -t tanstack-start` and `npx create-start-app@latest` flows are unverified against the stable release.
- Missing: FAQ effectively absent (1 item, not last H2); no inline images; 26 dash flags; broken internal link (above) plus missing links to `/astro-convex-realtime-app/` follow-ups already partially present.
- Fix needed: rewrite the status/scaffold section for stable 1.0 + `@tanstack/cli`, fix the broken comparison link, add FAQ as last H2, clean dashes, drop or re-earn the 2026 title year via a real re-run.

### uv-run-scripts-guide (backlog #147)
- Verdict: refresh
- Priority: medium
- Checked: uv latest 0.13.14 on PyPI (checked 2026-12-11) vs article's "current version is 0.12.x (as of writing)". OpenAI announced its agreement to acquire Astral on 2026-03-19 (openai.com/index/openai-to-acquire-astral, checked 2026-12-11), so "now an OpenAI company" is directionally right but the announcement was subject to closing conditions at announcement time.
- Wrong/outdated: none load-bearing for the PEP 723/`uv run --with` technique itself, which is evergreen. Version-sensitive bits (0.12.x currency, `exclude-newer` examples dated 2026-01-01) will drift.
- Missing: FAQ entirely; no inline images; zero internal links despite `/uv-get-start/`, `/dokploy-python-railpack-uv/`, `/uv-text-to-speech-script/` being direct siblings; 17 dash flags; no tested-with block.
- Fix needed: add FAQ last H2, cross-link the uv series, add tested-with uv/Python versions, clean dashes, soften "OpenAI company" to the announced-acquisition wording with its date.

### hindsight-docker-deploy (backlog #148)
- Verdict: minor
- Priority: low
- Checked: Hindsight repo exists at vectorize-io/hindsight with v1.3.x tags (latest v1.3.2 via git ls-remote, checked 2026-12-11), consistent with the Dec 4 lastmod. The guide is recent, has prerequisites, verify steps, troubleshooting and cost notes, and 1 real UI screenshot.
- Wrong/outdated: none confirmed. Unverified-in-article figures: full image "~9 GB" / slim "~500 MB" and "1.5-2 GB RAM" for local models (no dated measurement note); OpenCode Go "$10/month" in text vs "$5 First Month" button promo needs a dated check against opencode.ai. `gpt-4o-mini` as the recommended default is presented without a check date.
- Missing: FAQ entirely (the main gap); title is 61 chars and may truncate in SERPs; no further inline screenshots of the Retain/Reflect configuration screens the guide walks through.
- Fix needed: add 6-8 item FAQ as last H2, date-stamp the image-size/RAM figures and the OpenCode Go price, shorten title to under ~60 chars.

### sed-search-replace (backlog #149)
- Verdict: minor
- Priority: low
- Checked: Content is evergreen GNU/BSD/busybox sed guidance (capital `I` flag portability, `LC_ALL=C` note, GNU vs BSD `-i` differences); no version- or price-bearing claims to verify live. The 2026 year sits in meta_title/description, not the H1 title, and sed needs no annual re-check.
- Wrong/outdated: none found. Performance advice ("significantly faster" with LC_ALL=C) is appropriately hedged with "benchmark on your own data".
- Missing: FAQ entirely; zero internal links (natural targets exist: Linux commands/cheat-sheet posts already linked externally via absolute URL in the intro); no inline images (acceptable for a CLI topic, but example outputs are not shown); the intro links to itself-adjacent content via `https://www.bitdoze.com/linux-commands/` instead of a relative internal link.
- Fix needed: add FAQ as last H2, convert the absolute self-link to relative internal links, add 3-5 contextual links, drop "(2026 Guide)"/"for 2026" from meta/description.

### uv-text-to-speech-script (backlog #150)
- Verdict: refresh
- Priority: medium
- Checked: PyPI current versions (checked 2026-12-11): edge-tts 7.4.2, py3-tts 4.1, piper-tts 1.9.0, all live. OpenAI API docs (developers.openai.com, checked 2026-12-11): `tts-1` $15/1M characters and `tts-1-hd` $30/1M match the article's table, but `gpt-4o-mini-tts` is token-priced ($0.60/1M text tokens + $12/1M audio tokens), not "~$0.015/min", and OpenAI marks both `tts-1` and `gpt-4o-mini-tts` deprecated with shutdown scheduled 2027-01-06.
- Wrong/outdated: `gpt-4o-mini-tts`: "~$0.015/min audio" and presentation as a current go-to option -> token-based pricing and deprecated status with a 2027-01-06 shutdown date (OpenAI docs, 2026-12-11). ElevenLabs "$0.10/1K chars... Creator plan: $22/mo" is unverified in the article; elevenlabs.io/pricing would settle it. Core script engines (edge-tts/py3-tts/say) are unaffected.
- Missing: FAQ entirely; no inline images; only 2 internal links; Kokoro/Piper sections present but the tested-with block (uv/Python/engine versions, OS, date) is buried in prerequisites rather than stated near the top.
- Fix needed: rewrite the paid-API comparison row with correct/deprecated OpenAI pricing, verify ElevenLabs numbers, add FAQ last H2, add tested-with block, cross-link `/best-open-source-tts/` already present plus `/uv-run-scripts-guide/`.

### Shard 11 findings

# Shard 11 findings (checked 2026-12-11)

### kimi-k2-ai-model (backlog #151)
- Verdict: wrong-facts
- Priority: high
- Checked: K2.5 $0.45/$2.25 and 262K context match live aggregators (noometry/OpenRouter listings, 2026-12-11); K2.6 $0.57/$3.41 matches OpenRouter listing snippets; K3 2.8T/1M context confirmed, but official Moonshot pricing is $3.00 input / $15.00 output / $0.30 cached per 1M (Moonshot forum announcement, https://forum.moonshot.ai/t/kimi-k3-is-here-our-most-capable-model/480, checked 2026-12-11; also aipricing.guru $3.00/$15.00).
- Wrong/outdated: Article table and verdict repeatedly price K3 at $2.80/$14.00 with no provider qualifier -> correction: official list $3.00/$15.00, cached $0.30 (article also says K3 cache $0.29/M). Provider counts (K2.5 "10 providers", K2.6 "20") and MCPMark 94.5 unverified in article against a dated OpenRouter snapshot.
- Missing: Inline visuals (0); FAQ has 5 items, needs 6-8; title 49ch with 2025+2026; "Real-world testing" section is present but no tested-on block with version/date near top.
- Fix needed: Correct K3 price to official $3.00/$15.00 or label $2.80/$14.00 as a specific provider rate with date; add 1-3 FAQ items and an inline pricing/context visual; date-stamp provider counts.

### kiro-ai-ide (backlog #152)
- Verdict: minor
- Priority: medium
- Checked: Pricing Free 50 credits, Pro $20/1,000, Pro+ $40/2,000, Pro Max $100/5,000, Power $200/10,000, overage $0.04/credit matches kiro.dev/pricing and multiple 2026-11/12 sources (checked 2026-12-11). Kiro Crew Apache-2.0 open source 2026-08-04 confirmed: github.com/kirodotdev/KiroCrew and kiro.dev/blog/introducing-kiro-crew (checked 2026-12-11).
- Wrong/outdated: none found on load-bearing pricing/Crew claims. Version pins (IDE 1.0.337, CLI 2.19.0, Code OSS 1.109.5, dated Aug 18-19 2026) will have drifted by December; unverified as current today.
- Missing: FAQ exists (6 items) but is not the last H2 ("Getting started" follows it); 15 em/en dashes in prose; no tested-on block.
- Fix needed: Move FAQ to last H2, clean dashes, re-check IDE/CLI version numbers and date them.

### add-users-to-docker-container (backlog #153)
- Verdict: refresh
- Priority: medium
- Checked: Docker 29.5.0 gvisor-tap-vsock default rootless driver confirmed (Docker docs release notes 29.md, released 2026-05-14, checked 2026-12-11). nginx UID 101 confirmed (docker-library docs). postgres UID 999 confirmed only for Debian variants; Alpine variant is UID 70 (docker-library/postgres Dockerfile-alpine, checked 2026-12-11).
- Wrong/outdated: Base-image table lists postgres UID 999 with no variant caveat -> postgres:alpine is 70, so readers pinning 999 on Alpine get wrong ownership.
- Missing: No FAQ section (ends with TL;DR/Quick Reference, 3 accordion items only); 0 inline images; only 1 internal link; 17 dashes; no tested-on block.
- Fix needed: Add 6-8 item FAQ as last H2, fix postgres UID caveat (Debian 999 / Alpine 70), add 2-4 relevant internal links (Docker/rootless/Compose guides), dash cleanup.

### exclude-directories-files-copy-remote-machine (backlog #154)
- Verdict: refresh
- Priority: medium
- Checked: rsync 3.5.0 released 2026-08-13 fixing 33 security issues confirmed (rsync.samba.org, checked 2026-12-11); CVE-2024-12084 was fixed earlier in 3.4.0 (2025-01-15, CERT VU#952657 / rsync security page). Latest upstream is now 3.5.2 (2026-11-04) per rsync.samba.org (checked 2026-12-11).
- Wrong/outdated: Security notice presents 3.5.0 as the current fix and frames CVE-2024-12084 under "versions up to and including 3.4.4 have 33 known CVEs" -> correction: 3.5.2 is current; CVE-2024-12084 specifically was fixed in 3.4.0, the 33 are the later audit findings fixed in 3.5.0. Distro package pins (Ubuntu 24.04 3.2.7-1ubuntu1.5, Debian trixie) unverified today.
- Missing: FAQ (5 items) is not last ("Conclusion" follows); 0 inline images; 14 dashes; no tested-on block.
- Fix needed: Update security notice to 3.5.2 with corrected CVE timeline, move/expand FAQ to 6-8 items as last H2, add internal links and dash cleanup.

### uv-url-checker-script (backlog #155)
- Verdict: minor
- Priority: medium
- Checked: Latest uv on PyPI is 0.13.14 (2026-12-10) and astral-sh/setup-uv latest is v10.4.2 (2026-12-03) via PyPI/GitHub releases (checked 2026-12-11), so the article's pinned setup-uv v10.0.1 and uv 0.12-era notes still resolve but are several releases behind. Script logic (PEP 723 header, Session pooling, HEAD-then-GET) is sound on reading.
- Wrong/outdated: none load-bearing found; `exclude-newer = "2026-08-01"` and v10.0.1 pin are dated choices, not errors, but should be re-dated.
- Missing: FAQ has 5 items (needs 6-8); 0 inline images; only 2 internal links; 14 dashes.
- Fix needed: Bump setup-uv/uv pins with a dated note, add 1-3 FAQ items, add internal links to related uv/Python guides, dash cleanup.

### best-ai-skills-for-web-design (backlog #156)
- Verdict: minor
- Priority: medium
- Checked: Article explicitly dates its GitHub/skills.sh reads to 2026-11-29 (stars/installs, e.g. anthropics/skills 202,252 stars / 1,185,747 installs). Live spot-checks differ: skillsbot lists anthropics/skills at ~195.3K stars / 1.1M installs and agentcraft.dev tested table lists 194,788 stars (checked 2026-12-11) - consistent with fast drift, not provably false at read time, but no longer current.
- Wrong/outdated: Title and intro claim "best ... in 2027" / "(2027)" while lastmod is 2026-11-30 and all checks are dated 2026-11-29 -> violates year-only-when-checked-that-year rule. Pricing ladder (Codex Go $8, Claude Max $100 / Ultra $200, Gemini CLI 1,000 req/day) is asserted without a dated source citation in the table; unverified today, settle via openai.com/codex pricing, claude.com pricing, and Gemini CLI docs.
- Missing: none structural (FAQ 8 items last, 4 inline images, 16 links).
- Fix needed: Retitle to 2026 or drop year, re-read stars/installs with a new date, add source/date to the pricing ladder.

### podman-vs-docker (backlog #157)
- Verdict: refresh
- Priority: medium
- Checked: Docker Desktop pricing Pro $9 / Team $15 / Business $24 per user/month annual billing matches live 2026 sources (checked 2026-12-11); Podman 6.0 (2026-06-24, removed CNI/slirp4netns/cgroups v1/BoltDB) and 6.1.x confirmed via release coverage (checked 2026-12-11). Article's Aug-2026 pricing table is accurate.
- Wrong/outdated: none confirmed wrong. DHI Select "starts at $5k/repo" and several 2026 CVE IDs (CVE-2026-41567 etc.) are unverified in this audit; settle against docker.com and NVD/GitHub Advisory pages before republication.
- Missing: No FAQ at all (0 items); 0 inline images; 51 em/en dashes (worst in shard); title spans 2026-2027 while lastmod is 2026-08-28.
- Fix needed: Add 6-8 item FAQ as last H2, add at least one architecture/CVE visual, full dash cleanup, resolve or drop the 2027 half of the title.

### what-postgres-replaces (backlog #158)
- Verdict: ok
- Priority: low
- Checked: PostgreSQL 19.0 released 2026-11-19 confirmed (postgresql.org/about/news/postgresql-19-released-3449 and docs/19/release-19, checked 2026-12-11) - matches article's "run on PostgreSQL 19.0 on 2026-11-29". pgvector 0.8.7 confirmed current (Railway PG19 template / pgvector repo, checked 2026-12-11). Article honestly separates lab-run captures from docs-only swaps (TimescaleDB explicitly "No pg19 image on 2026-11-29").
- Wrong/outdated: none found.
- Missing: none notable (tested-on/lab framing near top, 10 inline images incl. terminal captures, FAQ 8 items last, 16 links, 0 dashes).
- Fix needed: none. Optional: re-verify TimescaleDB 2.32.1 / pg_cron versions when claiming docs-derived swaps.

### why-need-home-server (backlog #159)
- Verdict: refresh
- Priority: medium
- Checked: Plex Lifetime $749.99 from 2026-07-01 confirmed (plex.tv/blog/new-lifetime-plex-pass-pricing, checked 2026-12-11). Netflix US Standard $19.99 / Premium $26.99 from 2026-03-26 confirmed (help.netflix.com/node/24926, checked 2026-12-11). Jellyfin 10.11.0 released 2025-10-19 confirmed (jellyfin.org/posts/jellyfin-release-10.11.0).
- Wrong/outdated: Core prices correct. Unverified claims: "DRAM and NAND prices spiked 200-400%", "Google rebranded storage tiers... 2TB to 5TB at $19.99/mo" - no dated source in article; settle via Google One pricing page and a DRAM market report.
- Missing: No FAQ; 0 inline images; 36 dashes; broken internal link /self-hosted/ (line 39, no such slug); title year 2026 on an evergreen opinion piece.
- Fix needed: Fix/remove /self-hosted/ link, add 6-8 item FAQ and 1-2 visuals (cost table already exists in text), source or soften DRAM/Google claims, dash cleanup.

### linux-dd-command-guide (backlog #160)
- Verdict: minor
- Priority: medium
- Checked: GNU coreutils 9.11 released 2026-04-20 (GNU announcement, checked 2026-12-11) matches article's 9.11 manual link. Ubuntu 25.10 ships uutils/rust-coreutils as default dd (Ubuntu 25.10 release notes, checked 2026-12-11) - article's verify-your-dd warning is correct and load-bearing.
- Wrong/outdated: none confirmed. Advice to `sudo apt install coreutils` on Ubuntu 25.10 to restore GNU dd is unverified against Ubuntu's provider packaging; settle via ubuntu.com/server/docs sudo-rs/coreutils page.
- Missing: FAQ (8 items) is not last ("Conclusion" follows); only 1 internal link; 29 dashes; title 46ch and meta year 2026 vs evergreen title.
- Fix needed: Move FAQ to last H2, add 3-5 internal links (LVM/backup/ventoy-adjacent guides), dash cleanup, verify the Ubuntu 25.10 GNU-dd install step.

### setup-nfs-linux (backlog #161)
- Verdict: refresh
- Priority: medium
- Checked: CVE-2025-12801 (rpc.mountd NFSv3 subtree, CVSS 6.5) confirmed real and correctly described, including that NFSv4-only avoids it (Oracle CVE page / GHSA-q8x7-jg6-2fpc, checked 2026-12-11). testedOn frontmatter present (Ubuntu 24.04, Debian 12); NFSv4.2-on-modern-Linux claim is sound.
- Wrong/outdated: none found.
- Missing: No FAQ at all; only 1 internal link; testedOn lists OSes but no dates/versions like nfs-utils version; 1 dash in a boilerplate line.
- Fix needed: Add 6-8 item FAQ as last H2 (mount hangs, squash/PUID, automount, NFSv4-only), add dated tested-on detail, add internal links to Samba/WebDAV sibling guides.

### setup-samba-linux (backlog #162)
- Verdict: refresh
- Priority: medium
- Checked: Samba 4.22.10 exists as a security release (samba.org CVE-2026-3238 page lists 4.22.10/4.23.8/4.24.3, checked 2026-12-11), matching the article's Debian 13 = 4.22.10 table row. wsdd2-for-Windows-11-24H2-discovery guidance matches current community/docs practice. testedOn present (Ubuntu 24.04).
- Wrong/outdated: none confirmed. Headline CVE-2025-10230 (CVSS 10.0, WINS hook RCE, fixed 4.23.2/4.22.5/4.21.9) is unverified in this audit; settle against samba.org/security before republication.
- Missing: No FAQ; description 140ch (short); meta_title carries 2026 while title does not; only 2 internal links.
- Fix needed: Add 6-8 item FAQ as last H2, verify CVE-2025-10230 against samba.org, lengthen description, add sibling-guide links (NFS/WebDAV).

### setup-webdav-nginx (backlog #163)
- Verdict: refresh
- Priority: medium
- Checked: CVE-2026-27654 (ngx_http_dav_module heap overflow, MOVE/COPY + alias) and fixes nginx 1.28.3 / 1.29.7 confirmed (nginx.org security advisories, CNVD/Rapid7/Tenable entries, checked 2026-12-11) - matches article exactly, including Ubuntu noble 1.24.0-2ubuntu7.7. Base dav module vs dav_ext module distinction correctly handled.
- Wrong/outdated: none found.
- Missing: No FAQ; no testedOn block at all; description 144ch; 18 dashes; only 2 internal links; (2026 Guide) year in title on an evergreen how-to.
- Fix needed: Add tested-on block (nginx/distro versions + date), 6-8 item FAQ as last H2, internal links, dash cleanup.

### searxng-self-host-privacy-search (backlog #164)
- Verdict: refresh
- Priority: medium
- Checked: Valkey-as-limiter-backend and rolling-release model confirmed (docs.searxng.org admin/settings_valkey, docs versioned 2026.12.6, checked 2026-12-11). Article dates its check to docs 2026.8.29, which is honest.
- Wrong/outdated: Engine counts drifted: article says "up to 272 search services (245 engines, 88 enabled by default)"; current SearXNG docs homepage says "up to 261 search services" (docs.searxng.org, 2026.12.6, checked 2026-12-11). Minor numeric drift, wrong today.
- Missing: No FAQ at all; 22 dashes; no testedOn frontmatter (version noted only at line 725).
- Fix needed: Add 6-8 item FAQ as last H2, update engine counts with a fresh dated read, dash cleanup, promote version note into a tested-on block near top.

### stirling-pdf-self-host-manipulation (backlog #165)
- Verdict: wrong-facts
- Priority: high
- Checked: Official pricing now reads "Free for up to 5 users self-hosted. Team is $1 per user a month. Enterprise by quote" (stirling.com/pricing, checked 2026-12-11), superseding the article's Server $99/mo-or-$999/yr for 100 users. Latest release is v3.5.0 (2026-11-22) per GitHub Releases, with v2.14.3 (2026-08-06) the last v2 release (checked 2026-12-11).
- Wrong/outdated: (1) Licensing table: Server $99/mo / $999/yr, 100-user blocks, "SSO on Server tier" -> current official model is Team $1/user/month, free up to 5 users self-hosted. (2) Production pin advice `v2.14.3` presented as current -> v3.5.0 shipped 2026-11-22, and article itself notes security fixes ship only in latest. (3) FAQ (6 items, mechanical) is not the last H2 - Maintenance/Conclusion follow.
- Missing: Only 1 internal link; 7 dashes; no testedOn block; meta_title year 2026 while title has none.
- Fix needed: Rewrite licensing section from stirling.com/pricing with date, bump image pin guidance to v3.5.0 (check v3 breaking changes in changelog), move FAQ last, add internal links.

### Shard 12 findings

# Shard 12 findings (audit date 2026-12-11)

### add-youtube-videos-astro-blog (backlog #166)
- Verdict: minor
- Priority: low
- Checked: Astro 7.2.10 engines `>=22.12.0` via npm registry (matches article at writing); live Astro 7.5.1 requires `>=22.23.4` (registry.npmjs.org/astro/latest, 2026-12-11). YouTube RSS endpoint format `feeds/videos.xml?channel_id=` per article; a live test ID returned 404 on 2026-12-11, consistent with the article's own 404 warning. FAQ: 7 items, last H2, compliant.
- Wrong/outdated: Node floor "22.12.0+" and "7.2.10 as of Aug 2026" -> current Astro 7.5.1 needs Node >=22.23.4 (npm registry, 2026-12-11).
- Missing: no tested-on block with date near top; 0 inline images (acceptable for code guide, but a rendered listing screenshot would help); only 1 counted internal link.
- Fix needed: bump Node/Astro floor, add tested-on line (Astro version, adapter, date), add 2-3 internal links.

### google-opal-ai-app-builder (backlog #167)
- Verdict: retire-candidate
- Priority: medium
- Checked: Agent step launched 2026-02-24 (blog.google, techcrunch.com/2026/02/24) - article correct historically. Gemini CLI consumer sunset 2026-06-18 and Antigravity CLI replacement confirmed (developers.googleblog.com; antigravity.google/docs/cli/gcli-migration, checked 2026-12-11).
- Wrong/outdated: presents Opal as a current product "available in 160+ countries" with build instructions -> opal.google was turned down 2026-11-17 and "Gems made by Labs" was turned down the same day; files remain in Google Drive but Opals no longer run (https://developers.google.com/opal/faq, fetched 2026-12-11).
- Missing: no FAQ at all; no tested-on block.
- Fix needed: owner decision - retire, or rewrite as shutdown/migration-to-Gemini-Skills piece; remove present-tense build instructions either way.

### astro-convex-realtime-app (backlog #168)
- Verdict: refresh
- Priority: medium
- Checked: Convex pricing claims (EU West 1.3x multiplier, free-tier hard caps) match convex.dev/pricing fetched 2026-12-11. Live npm: astro 7.5.1, convex 1.51.2 (2026-12-11).
- Wrong/outdated: internal link `/astro-vs-nextjs-vs-tanstack-start-which-wins-2026/` is broken - the existing slug is `astro-vs-nextjs-vs-tanstack-start-which-wins` (verified in src/content/posts). "Astro 7.2, Convex 1.45, React 19" and Node 22.12.0+ floor are stale (Astro 7.5.1 needs Node >=22.23.4). Claim `compressHTML: 'jsx'` as new default could not be verified; docs.astro.build configuration reference shows boolean examples only.
- Missing: no FAQ; 0 inline images in an 20-H2 tutorial (chat UI result never shown); no tested-on block.
- Fix needed: fix broken slug, bump versions/Node floor, add FAQ (6-8) as last H2, add a screenshot of the running chat app.

### astro-convex-vercel-deployment (backlog #169)
- Verdict: minor
- Priority: low
- Checked: Convex pricing table verified live 2026-12-11 at convex.dev/pricing: Professional $25/developer, $2,500/mo Business minimum, $2.20 per additional 1M function calls, EU 1.3x. Vercel Web Analytics claim verified: 50,000 events/mo on Hobby, then $3 per 100,000 events on Pro, Plus add-on $10/mo (vercel.com/docs/analytics/limits-and-pricing, Jan 2026 pricing docs, checked 2026-12-11). Vercel Pro $20/mo with $20 usage credit verified on vercel.com/pricing.
- Wrong/outdated: `@astrojs/vercel` "v11" -> latest is 12.0.1 with peer astro ^7.0.0 (npm registry, 2026-12-11). Node >=22.12.0 floor stale vs Astro 7.5.1 (>=22.23.4).
- Missing: no FAQ; 0 inline images (Vercel dashboard steps have no screenshots); no tested-on block.
- Fix needed: bump adapter/Node versions, add FAQ as last H2, add dashboard screenshots for env-var steps.

### carrd-sidebar-menu (backlog #170)
- Verdict: refresh
- Priority: medium
- Checked: Carrd Pro Standard $19/year with Embeds included verified live at carrd.co/pro (2026-12-11). Pro Lite and Pro Plus tiers exist on the same page, but the article's $9/yr and $49/yr prices were not confirmable from the live page (tiers now shown by site-count variants, e.g. Pro Standard 10 sites $19/yr).
- Wrong/outdated: "Black Friday 2026: Carrd Pro is 40% off with code BF2026" promo is expired by 2026-12-11. Pro Plus $49/yr / Pro Lite $9/yr unverified against current carrd.co/pro.
- Missing: no FAQ; no tested-on block; only 1 inline image for a visual UI task (no screenshot of the published sidebar or mobile state); 1 counted internal link.
- Fix needed: remove expired BF2026 promo, re-verify tier prices, add FAQ (6-8, last H2), add published-result/mobile screenshots.

### n8n-self-host-workflow-automation (backlog #171)
- Verdict: wrong-facts
- Priority: high
- Checked: n8n Cloud pricing verified live at n8n.io/pricing (2026-12-11): Starter 20 EUR/mo, Pro 50 EUR/mo billed annually - matches article. GitHub API: n8n-io/n8n has 213,858 stars, pushed 2026-12-11. Docker Hub API: n8nio/n8n pull_count 298,630,830.
- Wrong/outdated: "version 2.37.x stable" and compose pins `n8nio/n8n:2.37.7` (4 places) -> n8n 3.0.0 shipped 2026-10-27 (GitHub release n8n@3.0.0), latest release n8n@3.5.6 on 2026-12-10. "n8n 3.0 is planned for October 2026" is now past. "203k+ stars / 100M+ pulls" -> 213,858 stars / 298.6M pulls (GitHub API + hub.docker.com, 2026-12-11).
- Missing: no FAQ; no tested-on block (compose files never dated against a tested version).
- Fix needed: repin all compose examples to current 3.x, rewrite 3.0-as-future passages as shipped, update star/pull counts, add FAQ and tested-on.

### astro-i18n-localization (backlog #172)
- Verdict: refresh
- Priority: medium
- Checked: native Astro i18n routing (`locales`, `defaultLocale`, `astro:i18n`) claim is correct in substance (docs.astro.build). Sample-content H2s in the outline (Our Mission, etc.) are inside code fences, not rendered headings - not a defect.
- Wrong/outdated: prerequisite "Node.js 18+ installed" -> Astro 7.5.1 requires Node >=22.23.4 (npm registry engines, 2026-12-11); a Node 18 reader following this guide fails immediately.
- Missing: FAQ has only 4 items and is not last (Conclusion follows); 0 counted internal links; 0 inline images; no tested-on block (no Astro version/date tested stated anywhere in a 9,286-word hands-on guide).
- Fix needed: fix Node floor, expand FAQ to 6-8 items and move it last, add tested-on block and internal links to related Astro guides.

### astro-ssg-build-optimization (backlog #173)
- Verdict: refresh
- Priority: medium
- Checked: `build.concurrency` is a real Astro option (docs.astro.build configuration reference: number, default 1, added in Astro 4.16) - Step 3 is valid. Headline 35->127 pages/sec and 9,642s->2,659s figures are attributed to a third-party Reddit case study (linked), not the author's own measurement - article is transparent about this.
- Wrong/outdated: verify steps say Node >=22.12 suffices -> Astro 7.5.1 requires >=22.23.4 (2026-12-11). "Node 26 built my 3,000-page site 16% faster than Node 22" is an unverified first-person benchmark with no dates/method in the article.
- Missing: no FAQ; 0 inline images; no tested-on block for the author's own claims (site, Astro/Node versions, date).
- Fix needed: add tested-on block, source or remove the Node 26 benchmark, bump Node floor, add FAQ as last H2.

### ai-affiliate-websites-amazon (backlog #174)
- Verdict: wrong-facts
- Priority: high
- Checked: Bright Data official MCP pricing page (brightdata.com/pricing/mcp-server, modified 2026-09-01, fetched 2026-12-11): 5K free requests including structured data; no Rapid/PRO mode split. The site's own BrightData guide states the same. Amazon Associates compliance section (disclosure, current prices, no tag stuffing) is accurate in substance.
- Wrong/outdated: "5,000 free requests per month in Rapid mode", "$10 of PRO mode credit", "PRO mode unlocks Amazon product and review extractors" -> the Rapid/PRO split no longer exists; structured extractors are in the free tier (brightdata.com/pricing/mcp-server, 2026-12-11). Prerequisite "Node.js 20+" -> Astro 7.5.1 requires >=22.23.4. Droid CLI "20-40M tokens per month on the free plan" unverified in article (no vendor page cited).
- Missing: FAQ has 5 items and is not last (Conclusion + Next steps follow); no tested-on block for the workflow stack.
- Fix needed: rewrite BrightData mode passages to the current single free tier, bump Node floor, expand/move FAQ, date-stamp the $2/40-articles case study as a past result.

### amp-code-free-ai-coding-agent (backlog #175)
- Verdict: wrong-facts
- Priority: high
- Checked: live pricing at https://ampcode.com/pricing (fetched 2026-12-11): Hobby is Free with full Amp experience, BYOK and own ChatGPT/Claude subscriptions at no Amp fee; Megawatt $20/mo incl. $20 credits; Gigawatt $200/mo tier exists; Enterprise custom. Amp stopped new Amp Free signups 2026-02-10 and introduced Hobby on 2026-09-13 (ampcode.com/news, via search 2026-12-11).
- Wrong/outdated: pricing table "Free = Paused / Smart = pay-as-you-go / Enterprise = usage plus markup" and "you can't bring your own key" contrast are superseded - Hobby (free, BYOK/subscriptions) launched 2026-09-13, before this post's 2026-09-10 lastmod was supposed to be current, and paid tiers are now subscription Megawatt/Gigawatt (ampcode.com/pricing, 2026-12-11). A reader looking for a $0 agent is told Amp has none, which is no longer true.
- Missing: FAQ (7 items) is not last (Conclusion follows); 0 inline images; description 137 chars (short).
- Fix needed: rewrite pricing/history sections around Hobby BYOK + Megawatt/Gigawatt, remove "can't BYOK" claims, move FAQ last.

### astro-vs-wordpress (backlog #176)
- Verdict: minor
- Priority: low
- Checked: fresh post (lastmod 2026-11-30) with dated price reads (2026-11-29) throughout - good practice. GitHub API 2026-12-11: withastro/astro 64,706 stars and license NOASSERTION - matches article's "64,319 stars (checked 29 Nov 2026)" and NOASSERTION caveat. WordPress latest stable is 7.2 per api.wordpress.org/core/version-check (2026-12-11). FAQ: 8 items, last H2, compliant; 8 inline images, 36 internal links.
- Wrong/outdated: title/meta claim "2027" but content was checked in November 2026 - future year violates the year-in-title-only-when-checked-that-year rule. "Astro 7.4.13 is current (18 November 2026)" -> Astro 7.5.1 is latest (npm registry, 2026-12-11). "WordPress 7.2 is due on 8 December 2026" is now past (7.2 released). W3Techs figures (38.3% / 29 Nov 2026) could not be re-verified live (w3techs.com fetch returned no data, 2026-12-11); they are at least dated in-article.
- Missing: no tested-on block (acceptable for a comparison, but the build timings cited from other posts are undated here beyond the anchor text).
- Fix needed: retitle to 2026 (or hold 2027 title until a Jan 2027 re-check), update the "current version" lines for Astro/WordPress.

### best-32-inch-oled-monitors-guide (backlog #177)
- Verdict: wrong-facts
- Priority: high
- Checked: specs verified against manufacturer pages via search 2026-12-11 (rog.asus.com, msi.com): XG32UCWG is 4K 165Hz / 1080p 330Hz dual-mode, glossy WOLED, 15W USB-C - matches article. MSI MAG 321CUP QD-OLED is 4K 165Hz QD-OLED - matches.
- Wrong/outdated: street prices have fallen well below the article's bands: XG32UCWG "~$1,000-1,100" vs $599.99 at the ASUS US store ($799 list); MSI MAG 321CUP "~$800-900" vs $699.99 at MSI US store (checked 2026-12-11). Price tiers ("under $1,000 budget" vs "$1,200-1,400 premium") mislead at current prices. Meta title 61 chars.
- Missing: FAQ is 4 scattered accordions with no FAQ H2 (not last, under-count); only 2 counted internal links in 9,557 words; 56 em dashes (mechanical count).
- Fix needed: re-price all 9 picks from dated retailer/manufacturer checks, rebuild tier bands, add proper FAQ H2 with 6-8 items last, dash cleanup.

### best-headless-cms-for-astro (backlog #178)
- Verdict: minor
- Priority: low
- Checked: GitHub star counts spot-checked 2026-12-11 (api.github.com): tinacms/tinacms 13,907 (article ~13.7k), strapi/strapi 73,696 (article ~73k), decaporg/decap-cms 19,516 (article ~19.3k) - all close. sveltia/sveltia-cms 3,169 vs article ~2.6k - stale.
- Wrong/outdated: link to `https://www.bitdoze.com/astro-vs-nextjs-vs-tanstack-start-which-wins-2026/` is broken; real slug omits `-2026` (verified in src/content/posts). Title 62 chars and meta title 62 chars (over length). Vendor pricing for 16 CMS options (Pages CMS, Sitepins $12/mo, TinaCMS $24/mo, CloudCannon $55/mo, Sanity $15/seat, Storyblok $99/mo, Keystatic Cloud $10/mo) was not re-verified against live vendor pages in this audit - unverified in article, each needs a dated vendor pricing check.
- Missing: FAQ 6 items but not last (Wrapping up follows); 51 em dashes; only 1 inline image in a comparison readers navigate by vendor UI.
- Fix needed: fix broken slug, trim title/meta, update Sveltia stars, date-stamp pricing table with per-vendor checks, move FAQ last, dash cleanup.

### brightdata-mcp-guide (backlog #179)
- Verdict: minor
- Priority: low
- Checked: official pricing page brightdata.com/pricing/mcp-server (modified 2026-09-01, fetched 2026-12-11): Free tier 5K requests/month including structured data from 100+ domains and browser automation; pay-as-you-go $1.50/1K requests, managed stealth browsers $8/GB - matches the article's claims including "covers every tool". Tool names in the article match the official FAQ list (search_engine Google/Bing/Yandex, web_data_amazon_product, scraping_browser_*).
- Wrong/outdated: none load-bearing found. Minor: "$100 to $500/month" heavy-use estimate and per-tool request multipliers are estimates presented without a dated source.
- Missing: FAQ is 12 items (over the 6-8 guideline) and not last (success story, checklist, conclusion follow); no dated tested-on block for client versions (Claude Code/Cursor/Droid CLI versions not stated).
- Fix needed: trim FAQ to 6-8 items and move it last; add tested-on line with client versions and date.

### dokploy-install (backlog #180)
- Verdict: minor
- Priority: low
- Checked: install command `curl -sSL https://dokploy.com/install.sh | sh` is live (script fetched 2026-12-11, pins Docker 28.5.0). Latest Dokploy release v0.31.11 published 2026-12-10 (GitHub API). Article has testedOn [Ubuntu 24.04, Debian 12] and quickAnswer - the only post in this shard with a tested block.
- Wrong/outdated: testedOn names OSes but no Dokploy version or test date, so it does not show the guide was re-checked against current Dokploy (v0.31.x as of 2026-12-11). No specific claim found wrong.
- Missing: FAQ has 5 items and is not last ("Next steps" section follows); only 1 inline image for a dashboard-heavy install (panel screenshots largely absent).
- Fix needed: add Dokploy version + tested date to testedOn, expand FAQ to 6 and move it last, add 2-3 panel screenshots.

### Shard 13 findings

# Shard 13 audit findings (checked 2026-12-11)

### github-copilot-complete-guide (backlog #181)
- Verdict: minor
- Priority: low
- Checked: Pro $10/1,500 credits (1,000 base + 500), Pro+ $39/7,000, Max $100/20,000, 1 credit = $0.01, Business $19, Enterprise $39 — all match GitHub Docs "Plans for GitHub Copilot" and usage-based-billing pages, checked 2026-12-11. Node 20+ CLI requirement consistent with docs.
- Wrong/outdated: none found on pricing. Per-model burn estimates (~$0.02 chat, ~$0.50 multi-file, ~$5-8/hr agent) are presented as approximates with no dated source in article; unverified in article, settle against GitHub per-token rate table.
- Missing: No dated tested/checked block near top (recheck implied by Sep 2026 lastmod only); FAQ is not last H2 (Conclusion + Related articles follow); 0 inline images; 2 em dashes in prose.
- Fix needed: Add tested/checked block with date, move FAQ last, add one billing screenshot or credits table image, replace em dashes.

### asus-thunderbolt-5-dock-dc510-review (backlog #182)
- Verdict: wrong-facts
- Priority: high
- Checked: Specs match ASUS official techspecs (checked 2026-12-11, asus.com/us/.../asus-master-thunderbolt-5-dock-dc510/techspec/): 3x TB5, 2.5GbE, PCIe 4.0 M.2 2280, 140W host power, 3840x2160@144Hz output. SSD 5,800 MB/s read is the author's Oct 2025 test result, honestly dated in article.
- Wrong/outdated: "~$350 US street price" (also drives ports-per-dollar and value verdict) -> ASUS US store lists $599.99 list / $499.99 sale on 2026-12-11 (asus.com product page; SHI lists $578 backordered). No dated retailer source in article for $350. Razer rival at ~$390 is roughly right (razer.com $369.99-379.99), which flips the price-gap story.
- Missing: FAQ not last H2 (Final thoughts follows, 8 items otherwise fine); title 77ch too long; en dashes in price ranges ($195-300); only 2 internal links for a review in a dense dock cluster.
- Fix needed: Reprice DC510 from a dated named retailer or use $499.99 official sale price, redo value verdict, move FAQ last, shorten title.

### asus-vs-razer-thunderbolt-5-comparison (backlog #183)
- Verdict: wrong-facts
- Priority: high
- Checked: Razer specs match razer.com (checked 2026-12-11): 1GbE, 2x USB-A 10Gbps + 1x USB-C 10Gbps, $369.99-379.99 vs article ~$390 (close). ASUS ports/2.5GbE match ASUS techspecs. Candidate prices for Kensington SD5000T5 (~$195-300), Anker Prime TB5 (~$400), iVANKY/CalDigit ($650-750) unverified in article (no retailer/date).
- Wrong/outdated: ASUS "~$350 street price" and derived $26.90/port math -> official ASUS US price $499.99 sale / $599.99 list on 2026-12-11 (asus.com). At $499.99 the ASUS-vs-Razer price winner reverses or ties.
- Missing: FAQ not last (Complete specifications, Final verdict, Related follow); 0 inline images; only 1 internal link; Kensington/Anker/OWC alternative prices undated.
- Fix needed: Reprice both docks with dated retailer links, redo comparison table and verdict math, move FAQ last, add side-by-side photo/port diagram.

### docker-podman-ai-cli-tools-safe-environment (backlog #184)
- Verdict: minor
- Priority: low
- Checked: Base image tag `nikolaik/python-nodejs:python3.14-nodejs26-bookworm` exists and is active on Docker Hub (checked 2026-12-11; pushed 2026-12-10). Podman 6.0 removing slirp4netns/CNI/cgroups v1 and pasta as only rootless option matches Podman 6 design docs and release notes (checked 2026-12-11); 6.1.x current (6.1.4 listed at podman.io). Article's own Blocked claim "Verified September 2026: Docker Engine 29.7.2, Podman 6.1.0, Node 26.8.2, Python 3.14.7" is dated and specific.
- Wrong/outdated: Description promises "zero host risk" — overstated; article body correctly scopes isolation but containers are not zero-risk (escapes, mounted sockets, credential mounts). Amp "dropped a free tier during 2025" is hedged with "check current pricing" — unverified in article, settle at ampcode.com/pricing.
- Missing: FAQ not last H2 (Conclusion follows); 0 inline images where terminal/output recognition matters; 2 em dashes. Otherwise strong: prereqs, verify steps, failure modes, rollback/rmi cleanup all present.
- Fix needed: Soften "zero host risk" in description, move FAQ last, replace em dashes, add one terminal screenshot.

### tanstack-start-dokploy-deploy (backlog #185)
- Verdict: refresh
- Priority: medium
- Checked: TanStack Start went stable at @tanstack/react-start 1.169.0 on 2026-10-13, latest 1.170.1 published 2026-12-05 (npmjs.com/@tanstack/react-start, tanstack.com, checked 2026-12-11). Article (Sep 2026) covers the Nitro v2-to-v3 transition generically and both scaffold commands (`npx @tanstack/cli@latest create`, `npm create @tanstack/start@latest`), so no command is presented as the only current path.
- Wrong/outdated: None load-bearing found in deploy steps. Postgres 17 rationale is dated author preference, fine.
- Missing: No FAQ H2 at all (troubleshooting Accordions exist but no concluding FAQ block, mechanical faq=0 as an H2); no tested/checked block with Start version + date near top (critical since stable 1.0 landed after lastmod); 0 inline images/screen recognition for Dokploy forms; broken internal link `/astro-vs-nextjs-vs-tanstack-start-which-wins-2026/` (real slug is `/astro-vs-nextjs-vs-tanstack-start-which-wins/`, confirmed on disk).
- Fix needed: Fix broken link, add tested block (Start 1.170.x, Dokploy version, date), add FAQ H2 last with 6-8 items, add 1-2 Dokploy UI screenshots, re-verify scaffold/Nitro steps against stable 1.169+ docs.

### ai-programming-beginners-guide (backlog #186)
- Verdict: minor
- Priority: low
- Checked: Copilot tiers/credits match GitHub Docs (checked 2026-12-11, same as #181). OpenCode Go "31 models on December 4, 2026" is explicitly dated in article, matching its fresh 2026-12-04 lastmod. $10 Pro recommendation consistent.
- Wrong/outdated: "AgentRouter: around $100 in free API credits (more via referrals)" — no source, date, or terms in article; unverified in article, settle at agentrouter.org pricing/promo terms. Namecheap "$1-15/year" and UptimeRobot "free tier with 50 monitors" also undated in article; plausible but unchecked.
- Missing: Broken internal links x2 to `/astro-vs-nextjs-vs-tanstack-start-which-wins-2026/` (real slug lacks the 2026 suffix); FAQ not last H2 (Related resources follows); 0 inline images in a 10,379-word beginner guide; no tested/checked block.
- Fix needed: Fix both broken links, date or drop AgentRouter/UptimeRobot claims, move FAQ last, add 1-2 setup screenshots.

### dokploy-backups-cloudflare-r2 (backlog #187)
- Verdict: minor
- Priority: low
- Checked: R2 pricing matches Cloudflare official pricing page (checked 2026-12-11, developers.cloudflare.com/r2/pricing): $0.015/GB-month, 10 GB-month free, egress free. S3 comparison lines ($0.023/GB-month, ~$0.09/GB egress) consistent. Article has a dated recheck block ("re-checked against Dokploy docs in September 2026") and a real restore-test procedure.
- Wrong/outdated: "~$1.50 per 100 GB/month" above free tier omits R2 Class A/B operation charges (officially $4.50/1M and $0.36/1M), minor at backup volumes. Backblaze B2 "~$0.006, free daily allowance, 10 GB free" unverified in article with no date.
- Missing: FAQ not last H2 (closing keepLatestCount summary H2 follows); title 61ch and description 145ch slightly long; otherwise complete (prereqs, verify via aws cli + pg_restore listing, failure modes, costs, retention).
- Fix needed: Move FAQ last, trim title/description, date the B2/S3 comparison or link official pricing pages, note R2 request charges.

### cognee-self-host (backlog #188)
- Verdict: refresh
- Priority: medium
- Checked: Cognee latest release v1.6.12 on 2026-12-04 with `ladybug==0.22.3` included (github.com/topoteretes/cognee/releases, checked 2026-12-11). Current upstream config names the default embedded graph provider `ladybug` (Kuzu-derived), with `kuzu` retained as a supported alias/handler (.env.template and skill.md on main). So article's `GRAPH_DATABASE_PROVIDER=kuzu` still works but is no longer the canonical name.
- Wrong/outdated: No pinned version anywhere: all three compose variants use `cognee/cognee:main` and `cognee/cognee-mcp:main` (unpinned moving tags) with no tested version/date block near top; "kuzu is default" wording stale vs ladybug naming.
- Missing: Only 1 internal link; FAQ has 10 items (over the 6-8 standard) though it is last; no dated tested block; cost lines ($8/mo VPS, $15-60/mo total) undated. Strengths: 2 SVG diagrams, prereqs, verify via /docs health, teardown with volume warnings.
- Fix needed: Pin tested image tags + add tested block, switch default provider to ladybug (note kuzu alias), trim FAQ to 8, add 2-3 relevant internal links.

### convex-self-hosted-benchmark (backlog #189)
- Verdict: refresh
- Priority: medium
- Checked: FAQ free-tier limits (1M function calls, 0.5 GB database, 1 GB file storage, as of Sep 2026) still match convex.dev/pricing and docs limits page (checked 2026-12-11). Self-hosted backend is officially open source (github.com/get-convex/convex-backend). Article honestly caveats that geographic routing is hypothesis and WebSockets unmeasured.
- Wrong/outdated: Headline inference "self-hosted beat cloud on every metric / ~12x faster" rests on mismatched oha targets: self-hosted configs hit `https://sh-convex.bitbuddies.me/` while the cloud config hits `https://bitbuddies.me/` (the site homepage), not the Convex deployment/API endpoint. Numbers may be accurately measured for those URLs but do not isolate Convex backend performance. Title claims "2026 Benchmarks" but tests predate the Sep 2026 recheck (only limits were rechecked).
- Missing: FAQ count 5 items (standard 6-8) though FAQ is last; only 1 internal link in body; no oha version or test date pinned in methodology; 1 dash.
- Fix needed: Rerun oha against equivalent Convex HTTP/API endpoints on both setups with version/date, or retitle/reframe as homepage-latency test; expand FAQ to 6-8; drop or justify 2026 in title.

### notifuse-self-host-newsletter (backlog #190)
- Verdict: refresh
- Priority: medium
- Checked: BSL 1.1 from v40 converting to AGPL-3.0-or-later after 4 years, v39.x staying AGPL, five licensed capabilities in v40, and Cloud Lite from $16/mo billed yearly all match notifuse.com/pricing, /docs/self-hosting/licence/, and /terms/ (checked 2026-12-11).
- Wrong/outdated: "The current release is v40.0, shipped 5 September 2026" is stale by Dec 2026: upstream tags now reach v45.1 (`git ls-remote --tags` on Notifuse/notifuse, checked 2026-12-11), and terms describe eight licensed capabilities from v45. The docker-run example also uses `notifuse/notifuse:latest`, contradicting the article's own pin-the-tag advice. Repo stars/pulls (100K+, ~2.2k) are Sep 2026 figures, undated as of check.
- Missing: FAQ not last H2 (Key takeaways follows); 8 em/en dashes; no dated tested block naming OS/Dokploy version. Strengths: licence section, SECRET_KEY footgun, backup/upgrade failure modes, cost table.
- Fix needed: Either update guide to current v45.x (capability count, tags) or frame explicitly as "tested on v40.0 pinned", fix the :latest example, move FAQ last, clean dashes.

### beszel-uptime-kuma (backlog #191)
- Verdict: minor
- Priority: low
- Checked: Beszel v0.19.0 (2026-09-03) HTTPS agent certificate-verification change and Uptime Kuma v2.0.0 stable (2025-10-20) with v1->v2 migration requirement match GitHub releases (checked 2026-12-11). Article has a proper dated tested block: "Verified with Beszel 0.19.0 and Uptime Kuma 2.5.4, September 2026," and labels older screenshots as pre-0.19 (good versioning practice).
- Wrong/outdated: "Current stable is 2.5.4" for Uptime Kuma is superseded: 2.5.10 shipped 2026-11-12 (github.com/louislam/uptime-kuma/releases). Compose snippets use unpinned `henrygd/beszel-agent` (no tag) while hub is pinned to 0.19, risking hub/agent mismatch the article itself warns about.
- Missing: FAQ 11 items (over 6-8 standard) though last; Brevo "300 emails/day free" undated in article. Otherwise complete: prereqs, verify steps, agent-red troubleshooting, backups/costs.
- Fix needed: Update Kuma stable line to 2.5.10 (or use floating :2 wording only), pin beszel-agent to match hub 0.19, trim FAQ to 8, date Brevo claim.

### mcp-introduction-beginners (backlog #192)
- Verdict: minor
- Priority: low
- Checked: Docker MCP Catalog and MCP Toolkit are still active (Beta) in Docker Desktop 4.62+ docs, not deprecated (docs.docker.com/ai/mcp-catalog-and-toolkit, checked 2026-12-11). Context7 via `@upstash/context7-mcp` npx config pattern remains the documented install shape.
- Wrong/outdated: "Update Docker Desktop to version 4.48+" is below the current documented-support floor (4.62+, Feb 2026); "Node.js 18 or newer" is stale guidance (Node 18 is EOL; current lts lines are 22/24). Title year 2026 is evergreen-guide usage with no dated recheck block in article.
- Missing: FAQ not last H2 (closing section + Related resources follow); no tested/checked block with client/OS/date; 2 inline images present but no screenshot of a working connection handshake. Strengths: five failure modes, security/trust section, context-bloat warning.
- Fix needed: Bump Docker Desktop floor to 4.62+, raise Node floor to a supported LTS, add tested block, move FAQ last.

### rustfs-self-host (backlog #193)
- Verdict: minor
- Priority: low
- Checked: RustFS 1.0.0 GA on 2026-09-16 confirmed by upstream announcement and release tags (github.com/rustfs/rustfs, checked 2026-12-11); latest maintenance release is 1.0.7 (2026-11-26). Article's dated recheck block ("re-checked against official docs in September 2026") and the two self-reported compose fixes (log volume, credential guard) are present and specific. Port split 9000 S3 / 9001 console consistent with upstream docs.
- Wrong/outdated: Compose comment "latest = 1.0.0 as of 2026-09-16" is now stale (1.0.7 exists); pinning 1.0.0 is defensible if framed as tested version, but article does not say so. "~2.3x MinIO" benchmark and "33k+ stars, 10M+ pulls" figures are vendor/undated claims in article (the 2.3x is correctly attributed as early vendor benchmark).
- Missing: 72 em/en dashes flagged mechanically (worst in shard, style hard-constraint violation); FAQ 9 items (one over standard) though last H2. Strengths: verify via /health, backup/scaling, MinIO migration path, console-vs-API proxying.
- Fix needed: Sweep dashes to commas/colons, note 1.0.7 exists or frame 1.0.0 as the tested pin, trim FAQ to 8.

### python-video-intro-editor (backlog #194)
- Verdict: refresh
- Priority: medium
- Checked: Pins are explained in article and remain technically motivated: MoviePy 2.x (current 2.2.1 on PyPI, checked 2026-12-11) removed `moviepy.editor`, Pillow 10 removed `Image.ANTIALIAS` used by MoviePy 1.0.3, so the legacy stack is internally coherent. Silero VAD via `torch.hub.load("snakers4/silero-vad", ...)` is still the upstream loading pattern.
- Wrong/outdated: No load-bearing claim proven false, but the script is not re-verified today: header leaves `torch` unpinned while capping `torchaudio<2.6` (torchaudio current is 2.11.1), so resolution depends on resolver backtracking to a matched pair; `openai-whisper` is imported but never called (article admits this). Unverified in article as of Dec 2026; settle by running `uv run` on current macOS/Python.
- Missing: No tested block (macOS version, Python version, date tested) near top for a hands-on script guide; FAQ not last (Conclusion follows) with 11 items (over standard); 0 inline images (no sample output frame/timeline a reader can compare against); only 1 internal link.
- Fix needed: Retest on current Mac/Python, pin torch+torchaudio as a matched pair or port to MoviePy 2.x, drop unused openai-whisper, add tested block + sample output image, move FAQ last and trim to 8.

### sed-delete-lines (backlog #195)
- Verdict: minor
- Priority: low
- Checked: GNU sed 4.10 released 2026-04-21 fixing the >2GiB-line panic (exit 4) confirmed via GNU announcement (lists.gnu.org, checked 2026-12-11); article's verified-on-4.9 framing plus 4.10 note is accurate. Core commands (address ranges, `-i.bak` testing habit, BSD-vs-GNU `-i` syntax, symlink/hardlink `--follow-symlinks` traps) are evergreen and spot-checked correct.
- Wrong/outdated: none found.
- Missing: FAQ violates the standard twice over: it is an H3 ("### FAQ") nested under Conclusion with only 4 items (standard: last H2, 6-8 items); only 1 internal link. Meta title carries 2026 while H1 title does not; evergreen topic, so year framing is unnecessary but harmless given the genuine 4.10 update.
- Fix needed: Promote FAQ to final H2, expand to 6-8 specific items, add 1-2 internal links (awk/grep alternatives already discussed in body).

### Shard 14 findings

# Shard 14 audit findings (checked 2026-12-11)

### docker-compose-secrets (backlog #196)
- Verdict: refresh
- Priority: medium
- Checked: core claim (plain Compose mounts secret files, encrypted service-scoped secrets are Swarm-only) against Docker docs, docs.docker.com/engine/swarm/secrets/ and docs.docker.com/compose/how-tos/use-secrets/, 2026-12-11. Claim holds. Prerequisites state Docker Engine 27+ / Compose v2.
- Wrong/outdated: none found on the load-bearing claim. meta_title carries "(2026)" while the title does not; inconsistent but the post was checked Sep 2026 (lastmod 2026-09-20).
- Missing: no tested-on block near the top (no Engine/Compose versions actually run, host OS, or date). FAQ (6 items) is not the last H2: Conclusion follows it. 1 em dash in prose (line 49, VPS callout). Only 3 internal links for a hub topic.
- Fix needed: add tested-on block, move FAQ last, replace the em dash, add 2-3 inbound/outbound internal links.

### starship-ghostty-terminal (backlog #197)
- Verdict: refresh
- Priority: medium
- Checked: install commands (brew install --cask ghostty, starship/zoxide/eza, meslo nerd font, starship preset) still the documented path; Ghostty 1.4.0 released 2026-10-27 (ghostty.org release notes, checked 2026-12-11) and supports macOS 13+, consistent with the guide. Claims spot-checked, none load-bearing found wrong.
- Wrong/outdated: none found. No version numbers are asserted, which is why nothing is stale on paper.
- Missing: no tested-on block (no Ghostty/Starship version, macOS version, or test date near the top, despite a 2026-09-20 lastmod). Zero inline images: the reader must recognize the prompt, presets and icon-box failures with no screenshot. FAQ has 5 items (below the 6 to 8 range) and is not last (Conclusion follows).
- Fix needed: add tested-on block with versions tested, add 2-3 screenshots (prompt before/after, preset result, broken-font state), grow FAQ to 6-8 and move it last.

### astro-link-shortener (backlog #198)
- Verdict: minor
- Priority: low
- Checked: mechanism comparison (astro.config redirects = meta-refresh stub, public/_redirects = edge HTTP redirect with no page load, generated pages = JS + Plausible event) is accurate for Astro/Cloudflare Pages as described; FAQ is in fact last (heading "Frequently Asked Questions", 6 Accordion items), so the mechanical noFAQ flag is a false positive. No load-bearing claim found wrong, 2026-12-11.
- Wrong/outdated: none found.
- Missing: 27 em dashes in prose (hard-constraint violation, largest count in this shard). Zero inline images for a build-and-verify code guide. Title 62 chars and description 147 chars (overfilled). No tested-on block, though this is the site's own production pattern so risk is low.
- Fix needed: sweep all em dashes to commas/colons, trim title/description, add one screenshot of a /go/ redirect page or network tab if available.

### best-2-5-10gbe-switch-homelab (backlog #199)
- Verdict: minor
- Priority: low
- Checked: UGREEN 6-port spec (5x 2.5GbE + 1x 10G SFP+, 3 modes) confirmed on Amazon/UGREEN listings 2026-12-11. Prices are explicitly dated in-article to 2026-11-29 (Black Friday week) with a "confirm on the product page" warning; live Amazon reading today shows $49.99 vs the $39.99 Black Friday price, which matches the article's own caveat rather than contradicting it.
- Wrong/outdated: none presented as current; the $105.99 TP-Link TL-SG108S-M2 figure is labelled third-party seller. Title claims "(2027)" on a November 2026 check.
- Missing: nothing structural. FAQ 8 items and last, 8 inline images including a dated price-per-port chart, 13 internal links.
- Fix needed: drop or justify the 2027 title year, or recheck prices in 2027 and keep it.

### best-mini-pc-local-llm (backlog #200)
- Verdict: minor
- Priority: low
- Checked: GMKtec EVO-X2 128GB $3,499.99/1TB figure corroborated by third-party store listings read 2026-12-11; Mac Studio M5 Max 36GB/512GB at $2,499 corroborated by Apple Store and Best Buy listings ($2,423.99 to $2,499 open-box range). Memory bandwidth figures (256 GB/s LPDDR5X-8000, DGX Spark 273 GB/s) match vendor specs. Prices are dated 2026-11-29 in-article.
- Wrong/outdated: the NVIDIA DGX Spark "about $6,950 with 4TB" figure is second-hand (Aliteq reading of NVIDIA's browser-rendered price, 2026-11-17) and is labelled as such in the article; treat as unverified in article. Title claims 2027 on a November 2026 check.
- Missing: no structural gaps. FAQ 8 items and last, 8 inline images, 12 internal links. The about-3-tok/s dense-70B Vulkan figure is attributed to one measurement, correctly hedged.
- Fix needed: verify the DGX Spark price at source or drop the number; align the 2027 title year with a 2027 recheck.

### best-mini-pc-proxmox (backlog #201)
- Verdict: refresh
- Priority: medium
- Checked: i226-V link-drop claim is attributed to a Nov 2025 Proxmox forum thread (linked in-article) and the article hedges correctly (test both ports, SFP+ for trusted links, EEE-off workaround with iperf3 verify steps). Prices dated 2026-09-21 in-article.
- Wrong/outdated: lastmod is 2026-12-01 but the price check inside is still 2026-09-21, and the title now says "in 2027", so the year claim is not backed by a December recheck. MS-A2 "only 1 left in stock when checked" is a September stock claim carried into December.
- Missing: no FAQ section at all (0 items). Title 32 chars is very short, description 144 chars. Day-one checklist and topology diagram are present and good.
- Fix needed: add a 6 to 8 item FAQ as last H2, recheck prices/stock if the 2027 title and Dec lastmod stand.

### best-tb5-dock-macbook-pro (backlog #202)
- Verdict: refresh
- Priority: medium
- Checked: CalDigit TS5 spec (140W charging, fanless, 3 downstream TB5) matches CalDigit's product page 2026-12-11; list price $399.99 confirmed on us.caldigit.com collections page, though the direct TS5 product page currently shows $349.99 sale and out of stock (read 2026-12-11, undated sale). Article's $399.95 is the September Amazon reading, dated in-article.
- Wrong/outdated: none asserted as undated current pricing, but the "(2027)" title sits on a 2026-09-21 price check while lastmod was bumped to 2026-12-01.
- Missing: no FAQ section at all (0 items). Title 46 chars short. Otherwise complete: arrival-test section, monitor-count and 140W rationale sections.
- Fix needed: add FAQ (6 to 8, last), recheck TS5/TS5 Plus/iVANKY prices and stock before keeping the 2027 title.

### best-tb5-nvme-enclosures (backlog #203)
- Verdict: minor
- Priority: low
- Checked: the JHL9480-controller framing and ~6,000 MB/s (80Gbps) vs ~2,800 MB/s (40Gbps) tiers are consistent with enclosure vendor specs; individual prices/ratings are Amazon readings presented in a comparison table. No load-bearing claim spot-checked wrong, 2026-12-11. Exact current prices unverified beyond the dated reading.
- Wrong/outdated: star counts and prices in the table (for example OWC 4.5/156 ratings, Acasis 4.2/288) are point-in-time Amazon values with no check date stated near the table; they will drift. Title 66 chars overfilled.
- Missing: nothing structural. FAQ 6 items and last, 5 inline images.
- Fix needed: state the price/rating check date in the disclosure, shorten the title, drop or date the star counts.

### best-ups-for-home-server (backlog #204)
- Verdict: minor
- Priority: low
- Checked: runtime table is honestly labelled: 66 min at 100W (CP1500PFCLCD) and 73 min (BR1500MS2) are vendor figures, cross-checked in-article against CustomPCReview load-bank and Wirecutter measurements, with an explicit "optimistic ceiling" warning. Pure-sine and NUT-readability criteria are sound. Prices dated 2026-09-21 / 2026-10-23 in-article.
- Wrong/outdated: none presented as measured fact. Title claims 2027 on Sep/Oct 2026 prices with a 2026-12-01 lastmod.
- Missing: description is 120 chars (short, will truncate oddly less but wastes the slot). Only 1 inline image (the cover) for a buying guide that would benefit from a runtime chart; FAQ 7 items and last, shutdown wiring section present.
- Fix needed: lengthen description toward 150 chars, add a runtime-at-load chart image, recheck prices if the 2027 title stands.

### caldigit-ts5-vs-anker-prime-tb5 (backlog #205)
- Verdict: minor
- Priority: low
- Checked: TS5 port counts (15 total, 3 downstream TB5, dual UHS-II readers, fanless, 140W) and Anker Prime TB5 contrast (fan, shared HDMI/DP output, no Linux/TB3 support) match vendor pages read 2026-12-11. TS5 list $399.99 confirmed on us.caldigit.com same date.
- Wrong/outdated: ratings row (TS5 4.2/80 ratings, Anker 4.1/465 ratings) is a Sep 2026 Amazon snapshot; the Anker main-vs-second-listing price split ($399.99 vs $347.86) is likewise dated 2026-09-21 in the table, correctly labelled. Title 71 chars is the longest in this shard.
- Missing: nothing structural. FAQ 6 items and last, 3 inline images.
- Fix needed: shorten the title, refresh or remove the ratings row, keep the dated-price labelling.

### termix-self-host (backlog #206)
- Verdict: wrong-facts
- Priority: high
- Checked: latest Termix tags via git ls-remote, 2026-12-11: v26.11.3 (2026-11-21) and v26.12.0 exist; the project has moved to date-based versioning. Search corroboration same date: latest release v26.11.3, about 16,100 GitHub stars. The article's deploy sections pin `ghcr.io/lukegus/termix:2.8.0` with no upgrade path stated, and attribute current features to 2.5.0 to 2.8.0 releases.
- Wrong/outdated: "minimum safe version is now 2.5.1 or newer" plus a 2.8.0 pin presents a months-old build as the current deploy for an app the article itself says has had over 30 security advisories, several critical. Star count "over 15,000" understates the current about 16,100. Screenshots are honestly labelled as the 1.x interface, but paired with a stale pin the whole setup path misleads.
- Missing: FAQ has 11 items (over the 8 maximum) and is not last (Final thoughts follows). Only 2 internal links. 1 em dash.
- Fix needed: repin compose examples to the current 26.x release (or `latest` with a stated update policy), restate the minimum safe version against the current release line, trim FAQ to 8 and move it last, update star count with check date.

### carrd-dark-mode-toggle (backlog #207)
- Verdict: refresh
- Priority: medium
- Checked: Carrd pricing re-verified 2026-12-11 against carrd.co docs: Pro Standard $19/yr for 10 sites is the first Embed tier, Pro Lite $9/yr has no embeds; article figures hold. Selector claims (#wrapper, #main, .inner) are the article's own Sep 2026 check, labelled as such.
- Wrong/outdated: the "Black Friday 2026: Carrd Pro is 40% off with code BF2026" banner is expired as of 2026-12-11 and now misleads. Title year 2026 matches the Sep 2026 check, so that part is fine.
- Missing: FAQ exists but has only 4 items (below the 6 minimum) and is not last (Conclusion follows). 1 em dash, in the expired banner. Mechanical internal-link count (1) understates the many absolute bitdoze.com Carrd links at the top, but those are a link dump rather than contextual links.
- Fix needed: remove or retire the BF2026 banner, grow FAQ to 6 to 8 items and move it last, replace the dash.

### carrd-popup-modal (backlog #208)
- Verdict: refresh
- Priority: medium
- Checked: Carrd plan gating re-verified 2026-12-11 (Pro Standard $19/yr minimum for Embeds, Pro Plus adds On Click events); article figures and the "no native popup feature through Sep 2026" claim are consistent with Carrd docs/changelog as cited. The `dialog`/Popover approach is current practice.
- Wrong/outdated: expired "Black Friday 2026 ... BF2026" banner still in the intro as of 2026-12-11. Title year 2026 matches the Sep 2026 check.
- Missing: FAQ has only 4 items and is not last (Conclusion follows). 1 em dash in the banner line. Verify/failure-modes/rollback section is present and good.
- Fix needed: remove the expired banner, grow FAQ to 6 to 8 items and move it last.

### self-host-jellyfin (backlog #209)
- Verdict: ok
- Priority: low
- Checked: Jellyfin 12.4 is the current stable release, tagged v12.4 on 2026-10-26 (github.com/jellyfin/jellyfin/releases/tag/v12.4 and `git ls-remote` tags v12.0 to v12.4, read 2026-12-11). The article's "checked 2026-12-05" dating, 12.x versioning explanation, and the Dokploy-template warning (template pins jellyfin:10) all line up with that. Plex paywall contrast (Remote Watch Pass / Plex Pass for hardware transcoding) is stated accurately.
- Wrong/outdated: none found. The "(2027 Guide)" title runs ahead of the Dec 2026 check, which is the same pattern as #199 to #205 but the underlying facts are current.
- Missing: nothing notable. FAQ 8 items and last, 13 inline images, 24 internal links, tested-on style dating block near the top ("Versions used here" notice plus check date), backups/upgrade ladder and troubleshooting present.
- Fix needed: none, other than the optional title-year decision shared with the other 2027 titles.

### tugtainer-docker-autoupdate (backlog #210)
- Verdict: refresh
- Priority: medium
- Checked: latest release via GitHub releases page and search, 2026-12-11: v1.45.3 "released this last month", and `git ls-remote` shows tags through the v2.x line. Compose examples pin the floating `ghcr.io/quenary/tugtainer:1` tag, so installs still track current 1.x, but the article's "everything added through v1.41.0 (September 2026)" framing is three months behind and appears to miss a major release.
- Wrong/outdated: feature/security notes stop at v1.41.0 (health monitoring) and v1.37.0 (socket-proxy variables) presented without a "current as of" caveat beyond the September date in the intro; a reader cannot tell a v2.x exists. No retired command is presented as current, hence refresh rather than wrong-facts.
- Missing: FAQ has 10 items (over the 8 maximum) and is not last (Related articles follows). Only 1 internal link. 1 em dash. No tested-on block.
- Fix needed: recheck against the current release line (note any v2 breaking changes), trim FAQ to 8 and move it last, add internal links and a tested-on block.

Skipped: no full re-reads of the five 2027 buying guides; prices there were spot-checked at the vendor level only, not re-scraped per Amazon listing. Risk: Amazon prices and star counts in #199 to #205 will have moved since their dated readings; the articles mostly label those dates, so the risk is drift, not deception, except where noted.

### Shard 15 findings

# Shard 15 audit findings (checked 2026-12-11)

### best-mini-pc-home-server (backlog #211)
- Verdict: refresh
- Priority: medium
- Checked: Mac mini M6 $899 / M5 Pro $1,699, released Aug 25 2026 (Apple Newsroom, 9to5Mac 2026-08-25); MINISFORUM AI X1 Pro-470 and Beelink SER10 MAX HX 470 exist (official stores, checked 2026-12-11). Article lastmod 2026-09-23, so 2026 title year was justified at check time.
- Wrong/outdated: AI X1 Pro-470 quoted "$759 sale ($949 reg)" with no RAM/SSD config stated; MINISFORUM official store on 2026-12-11 lists barebone $727 and 32GB/1TB at $1,327 (store.minisforum.com), so the figure is unverifiable as written and easily misread. SER10 MAX "$1,299 pre-order" vs Beelink US store $1,479 for 32GB/1TB on 2026-12-11 (us.bee-link.com); channel/sale differences make this stale rather than proven false.
- Missing: no tested-on block despite "I run several in my homelab" (no tool/version/date block near top); broken internal link /self-hosted/ (no such slug in src/content/posts/); 5 dash hits (meta_title en dash, 2 prose em dashes, code comment exempt).
- Fix needed: re-price the HX 470 boxes with config stated, add tested-on block, fix /self-hosted/ link and prose dashes.

### carrd-review (backlog #212)
- Verdict: minor
- Priority: low
- Checked: Carrd Pro Lite $9/yr (3 sites), Standard $19/yr (10), Plus $49/yr (25) corroborated on carrd.com/pro and a 2026-11-20 pricing read; Pro Lite has no custom domains, embeds start at Standard. FAQ is last H2 with 8 items.
- Wrong/outdated: none load-bearing found. The "*Black Friday 2026: Carrd Pro is 40% off with code BF2026*" banner (line 49) is a spent promo on 2026-12-11.
- Missing: mechanical "fewLinks1" understates it (page uses absolute bitdoze.com links); no tested-on block, but this is a review with dated pricing checks in text, acceptable.
- Fix needed: remove or date-limit the BF2026 banner; re-check "324+ templates" count.

### carrd-smooth-scroll (backlog #213)
- Verdict: refresh
- Priority: medium
- Checked: plan ladder Free/Pro Lite $9/Standard $19 (Embeds)/Plus $49 (Advanced Settings) matches carrd.com/pro (checked 2026-12-11). Native Scroll Point behavior (750ms default, speed 1-5 = 1250/1000/750/500/250ms) is the article's own September 2026 verification on a live published site; not independently re-verified here, Carrd docs "using Scroll Points" would settle it.
- Wrong/outdated: none proven. BF2026 banner (line 48) is spent.
- Missing: no FAQ section as last H2 (7 accordions are scattered; page ends with Conclusion). Only 1 counted internal link (others are absolute URLs).
- Fix needed: restructure into a closing 6-8 item FAQ, drop BF2026 banner, convert key absolute links to relative.

### vps-price-increases (backlog #214)
- Verdict: ok
- Priority: low
- Checked: Hetzner CX23 €5.49/mo excl. VAT/IPv4 since 2026-06-15 corroborated by Dec 2026 price trackers (eucloudcost.com read 2026-12-02, trackvps.com); CPX22 €19.49 post-June figure matches third-party reporting of the June hike. Article is dated 2026-12-05 with named sources per figure, FAQ last with 8 items, break-even math shown with ECB rate 1 EUR = 1.0801 USD (2026-12-04).
- Wrong/outdated: none found. Article itself flags that four mini PC Amazon listings did not load on 2026-12-05.
- Missing: none notable.
- Fix needed: none.

### carrd-testimonial-slider (backlog #215)
- Verdict: refresh
- Priority: medium
- Checked: Embed element requires Pro Standard $19/yr or higher, Free/Pro Lite excluded (Carrd plans docs, article checked 2026-09-24; ladder corroborated 2026-12-11). Code quality notes (hardcoded dots in Option 1, 5000ms vs 6000ms restart sites) are internally consistent.
- Wrong/outdated: none load-bearing found. BF2026 banner (line 58) is spent.
- Missing: no FAQ at all (faq=0) and page ends with changelog/service notes (Cloudflare/PostHog analytics 2026-04-27/28, Framing 2026-08-23) after the main content; only 1 counted internal link.
- Fix needed: add closing 6-8 item FAQ as last H2, remove BF2026 banner.

### carrd-whatsapp-button (backlog #216)
- Verdict: minor
- Priority: low
- Checked: Pro Standard $19/yr embeds gate and $9/yr Pro Lite exclusion verified against carrd.com/pro September 2026 claim in article and corroborated 2026-12-11. wa.me link format and international-number requirement are correct.
- Wrong/outdated: none load-bearing found. BF2026 banner (line 44) is spent.
- Missing: FAQ has 5 items (needs 6-8) and is not last (## Conclusion follows it); 1 counted internal link, 1 inline image plus inline SVGs.
- Fix needed: extend FAQ to 6-8 items and move it last, drop BF2026 banner.

### benchmark-cloud-servers (backlog #217)
- Verdict: minor
- Priority: low
- Checked: YABS `-7` flag for Geekbench 7 exists, GB6 remains default, scores do not cross-compare (masonr/yet-another-bench-script wiki, checked 2026-12-11). FAQ (## VPS benchmark FAQ) is the last H2 with 6 items; mechanical "noFAQ" flag is a naming artifact.
- Wrong/outdated: article pins Geekbench 7 as 7.0.0; current YABS wiki pins Geekbench 7.1.0 (checked 2026-12-11). Sample output is YABS v2026-09-20, fine as a dated example.
- Missing: no tested-on block, but the guide carries a dated sample run and cost note; 2 inline images only.
- Fix needed: update GB7 pinpoint version (or drop the pinpoint), keep FAQ heading naming consistent.

### composio-mcp-guide (backlog #218)
- Verdict: ok
- Priority: low
- Checked: For You Free $0 with 10,000 tool calls/mo and Standard $18/seat "coming soon", Platform Hobby 100,000 calls/mo hard-capped and Pro $29/mo credit model, all corroborated on composio.dev/pricing pages (checked 2026-12-11). "2,000+ apps" is the For You marketing figure while Platform lists 1,700+ toolkits, and the article separates the two. FAQ last with 8 items, pages dated 2026-12-05.
- Wrong/outdated: none found in the Composio figures. Executor.sh row (4,779 stars, 2026-12-05) could not be reconciled with third-party snapshots showing ~4.3k; GitHub repo page settles it, low stakes either way.
- Missing: none notable; Zapier MCP "free until 2027-01-05" and ACI.dev rows are vendor-dated in the article.
- Fix needed: none.

### executor-sh-vs-composio (backlog #219)
- Verdict: refresh
- Priority: medium
- Checked: Executor Team $15/member/month corroborated on executor.sh/pricing (checked 2026-12-11); Composio Scale/Pro $29 credit then $0.0003/call matches the Dec 2026 Composio guide figures. Docker image ghcr.io/rhyssullivan/executor-selfhost:latest on port 4788 used consistently.
- Wrong/outdated: Composio "1,500+ pre-built toolkits" (September 2026) is superseded by 2,000+ apps (For You) / 1,700+ toolkits (Platform) per composio.dev, checked 2026-12-11. Executor "~3,982 GitHub stars" (2026-09-25) is stale. "Hetzner Cloud starting at around €4.49/month" is below the current €5.49 CX23 floor (checked 2026-12-11). Free tier "100K execs/month" and "unlimited executions" wording could not be confirmed on the live pricing page.
- Missing: FAQ (6 items) is not last; a concluding H2 follows it. One prose em dash (line 174).
- Fix needed: update toolkit/star/Hetzner figures, soften unconfirmed quota wording, move FAQ last.

### fish-audio-review (backlog #220)
- Verdict: ok
- Priority: low
- Checked: Free 8,000 credits/mo, 500 chars/generation, 3 public voice slots; Plus $15/mo ($11 annual) 250,000 credits; Pro $100/mo ($75 annual) 2,000,000 credits; API s3-pro $15 per million UTF-8 bytes and s3-pro-free at $0, all corroborated on fish.audio/plan and docs.fish.audio (checked 2026-12-11). Article dated 2026-12-02, FAQ last with 8 items.
- Wrong/outdated: none found. The free-plan commercial-use ambiguity is flagged in the article itself.
- Missing: none notable.
- Fix needed: none.

### embed-youtube-videos-to-gatsby (backlog #221)
- Verdict: minor
- Priority: low
- Checked: gatsby@5.16.1 released 2026-02-10 (GitHub releases), 5.16.0 added React 19 and Node 24 support, engines >=18 <26, so the article's maintenance-mode matrix is accurate (checked 2026-12-11). gatsby-remark-embed-video staleness is disclosed in the article.
- Wrong/outdated: none load-bearing found.
- Missing: FAQ is last but only 4 items (needs 6-8); zero inline images, cover only, though this is a code guide.
- Fix needed: expand FAQ to 6-8 items.

### gatsby-js-online-courses (backlog #222)
- Verdict: refresh
- Priority: medium
- Checked: Gatsby 5.16.1 (2026-02-10) as latest stable and maintenance-mode framing are correct (checked 2026-12-11). Broken link confirmed: article links /astro-vs-nextjs-vs-tanstack-start-which-wins-2026/ but the slug on disk is astro-vs-nextjs-vs-tanstack-start-which-wins.mdx.
- Wrong/outdated: Udemy ratings/enrollments (4.5★/1,748 reviews; 4.7★/762) and pinpoint versions (Next.js 16.3.6, TanStack Start 1.168.58 "as of October 2026") are unverified in article beyond their September 2026 lastmod; live Udemy pages and npm would settle them.
- Missing: FAQ has 4 items (named "Frequently asked questions", last H2); thin at 2,212 words for a buyer's list.
- Fix needed: fix the broken comparison link, re-verify ratings and version pinpoints or drop pinpoints, expand FAQ.

### install-cloudpanel-host-nodejs (backlog #223)
- Verdict: minor
- Priority: medium
- Checked: CloudPanel v2.5.4 (2026-07-01) remains the latest release on the official changelog/GitHub releases as of 2026-12-11, with Node.js 24 LTS, MariaDB 12.3 and Ubuntu 26.04 support, exactly as the article states.
- Wrong/outdated: Node 26 framing is stale in the present tense: Node 26 LTS date 2026-10-28 has passed, yet FAQ/Conclusion still say "Node 26 becomes LTS in October 2026" and "expect a later CloudPanel release". No v2.5.5/v2.6 exists yet per official changelog, so the substance (Node 24 is newest in panel) still holds.
- Missing: FAQ is an H3 under "Verify and troubleshoot" with ## Conclusions after it, so FAQ is not the last H2; no tested-on block.
- Fix needed: rephrase Node 26 lines to past tense with current panel status, promote FAQ to last H2.

### responsive-youtube-astrojs (backlog #224)
- Verdict: minor
- Priority: medium
- Checked: astro-embed@0.14.0 and @astro-community/astro-embed-youtube@0.5.10 are still the latest npm versions (checked 2026-12-11), matching the article. Manual-import path works across Astro 5/6/7 as claimed.
- Wrong/outdated: none proven. "Astro 7.3.5 (current)" pinpoint is dated September 2026 and will drift.
- Missing: no meta_title in frontmatter (meta_len 0); no FAQ section (3 accordions only, ends "Wrapping up"); title year 2026 on an evergreen guide rests on the September re-check.
- Fix needed: add meta_title, add closing 6-8 item FAQ, drop or soften the Astro pinpoint.

### coolify-install-heroku-alternative (backlog #225)
- Verdict: refresh
- Priority: medium
- Checked: Coolify v4.0.0 stable April 2026 is correct, but the release line has moved: v4.4 shipped 2026-10-06 and v4.7.x was current by late November 2026 (GitHub releases via search, checked 2026-12-11); service count is now marketed as 360+ one-click services vs the article's 340+. Install flow via the official script remains the documented path.
- Wrong/outdated: "v4.3.23 (2026-09-18) is the latest stable" and conclusion "v4.3.x is current" are superseded; "62,000+ GitHub stars" is stale (snapshots show 63k-66k). Article itself warns screenshots predate the August 2026 v4.3 UI redesign, now two redesigns behind.
- Missing: FAQ (6 items, ## Coolify install FAQ) is not last; ## Conclusion follows it. Coolify Cloud "$5/month base + $3/server" (verified 2026-09-28 in article) not re-verified here.
- Fix needed: update latest-version, star and service counts, refresh screenshots for current UI, move FAQ last.

### Shard 16 findings

# Shard 16 findings (checked 2026-12-11)

### deploy-astro-on-vps (backlog #226)
- Verdict: refresh
- Priority: medium
- Checked: CloudPanel v2.5.4 (2026-07-01) claimed as current -> still latest on cloudpanel.io/docs/v2/changelog (checked 2026-12-11); Node 24 LTS support in 2.5.4 matches. Rollback/verify/troubleshooting sections present.
- Wrong/outdated: none found on load-bearing claims
- Missing: no FAQ section at all (standards require FAQ as last H2, 6-8 items); title year 2026 with 2026-09-28 lastmod is acceptable but getting stale; 2023 video walkthrough is honestly flagged in-article
- Fix needed: add 6-8 item FAQ as last H2; keep title year only if re-checked

### muse-ai-meta-agent (backlog #227)
- Verdict: minor
- Priority: low
- Checked: Power USD 20/month, 500M tokens/week, 10 calls/day and top plan USD 100/month, 3B/week, 20 calls/day -> confirmed on Meta Help Centre "About Muse subscriptions" (meta.com/help/subscriptions/1021145227643680, checked 2026-12-11); promo/additional tokens never expire -> confirmed on Meta "How to buy additional Muse tokens" page (checked 2026-12-11)
- Wrong/outdated: official plan name is "Maximum plan", article tables say "Max" (meta.com snippet, 2026-12-11); title says (2027) but everything was checked 2026-12-05, so the year is a year ahead of the check
- Missing: none notable (FAQ 8 items, last; 6 images incl. dated Help Centre capture)
- Fix needed: drop 2027 from title or re-check in 2027; rename Max -> Maximum to match Meta

### uptime-kuma-vs-gatus (backlog #228)
- Verdict: minor
- Priority: low
- Checked: Uptime Kuma lab pin 2.5.13 -> git ls-remote tags on louislam/uptime-kuma shows 2.5.13 is still the newest 2.5.x tag (2026-12-11); Gatus lab v5.37.0 vs newest tag v5.38.0 (2026-12-11); `latest` Docker tag deprecated pointing at v1 claim consistent with linked Docker Tags wiki
- Wrong/outdated: title says (2027) but lab/claims are 2026 checks; Gatus version drift is one patch release
- Missing: none notable (FAQ 6 last, 20 images, backup/restore and sizing covered)
- Fix needed: remove 2027 from title; note Gatus version may have moved one patch

### deploy-uptime-kuma (backlog #229)
- Verdict: refresh
- Priority: medium
- Checked: article's "v2.5: latest (August-September 2026)" timeline ending at v2.5.5 (2026-09-16) -> git ls-remote tags on louislam/uptime-kuma shows 2.5.6 through 2.5.13 now exist (checked 2026-12-11)
- Wrong/outdated: v2.5.5 presented as latest; latest 2.5.x tag is 2.5.13 (2026-12-11)
- Missing: no FAQ section at all; upgrade/backup section exists but version timeline underneath it is stale
- Fix needed: add 6-8 item FAQ as last H2; update "what's new" to current 2.5.x and re-date the check

### emdash-cms-review (backlog #230)
- Verdict: minor
- Priority: low
- Checked: emdash@1.7.0 claimed current -> npm registry latest is 1.7.1, MIT (registry.npmjs.org/emdash/latest, 2026-12-11); GitHub stars 14,738 claimed -> api.github.com/repos/emdash-cms/emdash shows 14,799 (2026-12-11); npm downloads 629,353 (Nov 5-Dec 4) claimed -> api.npmjs.org shows 646,554 for last month Nov 11-Dec 10 (2026-12-11), consistent drift
- Wrong/outdated: meta_title carries (2027) while checks are dated 2026-12-05; "current release 1.7.0" superseded by patch 1.7.1 (2026-12-11)
- Missing: none notable (FAQ 7 last, 17 images, dated captures)
- Fix needed: drop 2027 from meta_title; bump current-release/download figures or label them as-of 2026-12-05

### emdash-cms-tutorial (backlog #231)
- Verdict: minor
- Priority: low
- Checked: `emdash@1.7.0`/`create-emdash@1.7.0` checked-against versions -> npm latest is now 1.7.1 (registry.npmjs.org, 2026-12-11); Node 22.23.4 floor via Astro 7.4 is internally consistent with the stated `npm view` advice in-article
- Wrong/outdated: meta_title carries (2027) while the run is dated 2026-12-05; patch drift 1.7.0 -> 1.7.1 (2026-12-11)
- Missing: none notable (FAQ 8 last, verify step present, dated terminal captures)
- Fix needed: drop 2027 from meta_title; version references are self-correcting via the article's own `npm view emdash version` instruction

### shots-so-mockups (backlog #232)
- Verdict: wrong-facts
- Priority: high
- Checked: article pricing (verified 2026-09-29 in-app: Plus $10/mo or $95/yr, Pro $15/mo or $125/yr, no Max tier) vs aicarousels.com in-app listing dated 2026-11-30: Plus $12/mo, Pro $16/mo, Max $20/mo (checked 2026-12-11); shots.so/terms lists "Free, Plus, Pro, and Max plans" (checked 2026-12-11)
- Wrong/outdated: Plus is $12/mo not $10, Pro is $16/mo not $15, and a Max tier ($20/mo) exists that the article omits -> aicarousels.com 2026-11-30 + shots.so/terms (2026-12-11); settle finally on shots.so pricing page in-app
- Missing: zero inline images (reader never sees the export panel the pricing matrix depends on); FAQ 6 exists but is not last (Conclusion follows it)
- Fix needed: re-verify all tiers/prices in-app and rewrite the pricing tables; add real export-panel screenshots; move FAQ last

### convert-images-to-svg (backlog #233)
- Verdict: minor
- Priority: medium
- Checked: Vectorizer.ai pricing model -> official pricing page fetched 2026-12-11 confirms free preview/no download, credit rollover up to 5x, 0.2-credit watermarked previews, cards+PayPal only, no invoices, credits lost on cancel, subscription fees non-refundable; USD 9.99/mo Web App and 50-credit API at $9.99 corroborated by softwarefinder.com listing dated 2026-11-18 (checked 2026-12-11)
- Wrong/outdated: none confirmed wrong; the EUR 8.99 figure was not directly re-verified on the live page (page serves region-priced JS), settle at vectorizer.ai/pricing with currency toggle
- Missing: FAQ is 5 items and not last ("When Vectorizer.ai is worth paying for" follows it); title/meta "Free" framing is corrected in-body (preview free, download paid)
- Fix needed: expand FAQ to 6-8 and move it last; re-confirm EUR price figure

### emdash-custom-theme (backlog #234)
- Verdict: refresh
- Priority: medium
- Checked: core concepts (seed/seed.json via package.json#emdash.seed, PortableText sections, blocks vs portableText) -> corroborated by docs.emdashcms.com guides/sections and seed docs (checked 2026-12-11); specific hard limits in-article (block fields cannot contain references/json/slug/nested blocks/repeaters) not re-verified line-by-line this pass, settle against docs.emdashcms.com theme/seed reference
- Wrong/outdated: none confirmed wrong
- Missing: FAQ only 3 items and not last ("Next: ship it" follows); only 2 internal links; only 1 inline image for a visual theming topic; en dash leaks in prose (line 110 token row, line 252, line 495 FAQ label) against the no-dash rule
- Fix needed: expand FAQ to 6-8 and move last; add internal links (tutorial/review/deploy parts) and a couple of real theme/admin screenshots; clean dashes

### install-plausible-analytics (backlog #235)
- Verdict: refresh
- Priority: medium
- Checked: "Plausible CE v3.2.1 (May 2026) is the current release, pin that tag" -> git ls-remote tags on plausible/analytics shows v3.2.2 now exists, v3.2.1 no longer newest (checked 2026-12-11); ClickHouse backup warning and Coolify S3-backup gap are sound operator advice as written
- Wrong/outdated: v3.2.1 presented as current release; latest tag is v3.2.2 (2026-12-11). Whether v3.2.2 changes the `/storybook` CVE advice in-article needs the v3.2.2 release notes, not checked
- Missing: no FAQ section at all; Coolify "predefined Docker Compose app updated to v3.2.1 in September 2026" claim unverified this pass, settle in Coolify's template catalog/releases
- Fix needed: add 6-8 item FAQ as last H2; update pin to current and re-check the CVE note against release notes

### copy-multiple-files-in-one-layer-using-a-dockerfile (backlog #236)
- Verdict: minor
- Priority: medium
- Checked: "releases current as of 2026-09-30 are Docker Engine 29.8.x, BuildKit 0.33.x" -> git ls-remote tags show moby latest v29.10.2 and BuildKit v0.35.2 (checked 2026-12-11); COPY --exclude (syntax 1.19) / --parents (1.20) table: web search surfaced only this article itself, so the syntax-version rows are unverified against docs.docker.com this pass
- Wrong/outdated: Engine/BuildKit "current" versions superseded (29.10.2 / 0.35.2, 2026-12-11); syntax-version table unverified, settle at docs.docker.com/reference/dockerfile/#copy
- Missing: FAQ 5 items and not last (Conclusion follows); zero internal links
- Fix needed: bump version footnote or drop exact current versions; verify 1.19/1.20 rows on Docker docs; FAQ to 6-8 moved last; add internal links

### shottr-mac-screenshot-tool (backlog #237)
- Verdict: refresh
- Priority: medium
- Checked: article "What's new in 2026 (v1.9.2-v1.9.3)" presented as current -> shottr.cc/api/version.json returns latestVersion 1.10.0, releaseDate 2026-11-08 (checked 2026-12-11); pricing Basic $12 one-time (currently $9 sale) and Friends Club $30 -> confirmed on shottr.cc/purchase.html (checked 2026-12-11); macOS 27 / v1.9.x compatibility claims rest on the article's own dated notes
- Wrong/outdated: latest version is 1.10.0 (2026-11-08), not v1.9.3 (2026-12-11); the Oct 2026 sale-expiry notice ($9 until Oct 14) is also time-expired as written
- Missing: FAQ 4 items and not last (Verdict follows); only 1 inline image beyond cover for a screenshot-tool review
- Fix needed: update version/what's-new to 1.10.0 and drop or re-date the sale notice; expand FAQ to 6-8 moved last; add dated UI screenshots

### add-accordion-carrd (backlog #238)
- Verdict: refresh
- Priority: medium
- Checked: Carrd Pro Standard $19/year as the Embed-element floor -> confirmed on carrd.com/docs/pro/changing ("Pro Standard plan ($19/year)", checked 2026-12-11) and carrd.co/pro now redirects to carrd.com as article states; Google FAQ rich-results restriction claim dated Oct 2026 not re-verified this pass, settle at developers.google.com FAQPage docs
- Wrong/outdated: "Black Friday 2026: Carrd Pro is 40% off with code BF2026" promo line (line 35) is time-expired by 2026-12-11 and contains an em dash against house style
- Missing: no FAQ H2 (the "Will Google show my FAQ accordion as a rich result?" section is not a 6-8 item FAQ and is not last); only 1 internal link
- Fix needed: remove expired BF2026 line and dash; add proper 6-8 item FAQ as last H2; add internal links to sibling Carrd guides

### redirect-docker-logs-to-a-single-file (backlog #239)
- Verdict: minor
- Priority: low
- Checked: "latest stable 29.8.2, re-checked Oct 2026" -> git ls-remote tags on moby/moby show v29.10.2 as newest (checked 2026-12-11); local-driver defaults (20m/5/compress=true) as written are the documented defaults but were not re-fetched from docs.docker.com this pass
- Wrong/outdated: Engine version presented as current in Oct 2026 is two minors behind (29.10.2, 2026-12-11); behaviour guidance unaffected
- Missing: zero internal links; FAQ 5 items (needs 6-8); otherwise complete (rotation, forwarding, failure modes)
- Fix needed: bump Engine footnote; add 1-3 FAQ items and internal links

### add-contact-form-astro (backlog #240)
- Verdict: minor
- Priority: medium
- Checked: Web3Forms free plan 250 submissions/month -> confirmed on web3forms.com homepage snippet (checked 2026-12-11); OpnForm Pro $25/mo and free-with-unlimited-submissions framing -> corroborated by techyorker.com/fomr.io listings (checked 2026-12-11, secondary; settle at opnform.com/pricing); Astro Node floor: article says Astro 7 "requires Node 22.12 or newer" (line 32) while Astro 7.4+ requires 22.23.4+ (komalnakrani.com upgrade guide 2026-11-02 summarising Astro requirements, checked 2026-12-11; matches this site's own emdash tutorial)
- Wrong/outdated: for current Astro 7.4+, Node 22.12 satisfies the article's stated floor but fails in practice; floor is 22.23.4+ on 7.4+ (2026-12-11)
- Missing: FAQ only 4 items (last H2 is correct, count is not); no tested-on block naming Astro/Node versions near top beyond the one-line claim
- Fix needed: correct Node floor to 22.23.4+ for Astro 7.4+ (or scope 22.12 to 7.0-7.3); expand FAQ to 6-8

### Shard 17 findings

# Shard 17 findings (checked 2026-12-11)

### easypanel-modern-server-control-panel (backlog #241)
- Verdict: minor
- Priority: low
- Checked: pricing table vs vendor https://easypanel.io/pricing.md on 2026-12-11 (Free $0/3 projects; Hobby $14.9 monthly / $10.9 annual; Growth $23.9/$16.9; Business $37.9/$29.9 per server) matches article exactly; "PostgreSQL 18 default in 2.34.0" and "Traefik 3.7.13, restart required" vs https://easypanel.io/changelog on 2026-12-11 match.
- Wrong/outdated: none load-bearing found. Coolify/Dokku star counts and "750+ templates" are explicitly dated 2026-10-03 in-article; template total unverified in article (settle via easypanel.io/templates count).
- Missing: FAQ is 4 accordions inside Troubleshooting, not a last H2 with 6-8 items; no tested-on block near top (install steps include verify steps, so minor only). 14 internal links, 2 inline images present.
- Fix needed: promote FAQ to last H2 with 6-8 items; add tested-on line (panel version, OS, date).

### best-oh-my-zsh-plugins (backlog #242)
- Verdict: refresh
- Priority: medium
- Checked: central claim "Oh My Zsh merged PR #14088 on 2026-09-10 vendoring zsh-autosuggestions and zsh-syntax-highlighting" vs commit https://github.com/ohmyzsh/ohmyzsh/commit/a1115e6eb8383e41245c33382c0ae1151967b675 (2026-12-11) confirmed. Star/version callouts (eza v0.23.5 ~23k, fzf v0.74.x ~83k, starship v1.26.0) are labelled point-in-time October 2026 in-article.
- Wrong/outdated: none found wrong as dated; dated counts will drift (settle by re-pulling GitHub pages at refresh).
- Missing: no FAQ at all (0 items, ends with Conclusion); no tested-on block (has verify steps: `echo $ZSH`, `omz update` notes); only 1 inline image and reader must recognise ghost-text/highlighting output with no screenshot.
- Fix needed: add FAQ as last H2 (6-8), tested-on line, one terminal screenshot of autosuggestion/highlighting.

### deploy-astro-easypanel (backlog #243)
- Verdict: wrong-facts
- Priority: high
- Checked: Railpack Astro detection (`astro.config.js` exists, output not server) vs https://railpack.com/languages/node and https://railway.com/guides/astro (2026-12-11) confirmed; `serve` latest 14.2.8 via npm registry (2026-12-11) close to article "v14.2.x". Node requirement checked vs npm registry: `npm view astro version engines.node` on 2026-12-11 gives astro 7.5.1 with engines.node `>=22.23.4`.
- Wrong/outdated: article pins `"engines": { "node": ">=22.12.0" }` and "Node.js v22.12.0+ required by Astro 7" -> current Astro 7.5.1 requires >=22.23.4 (npm registry, 2026-12-11); a reader pinning 22.12 and scaffolding latest Astro can fail the engines check / pick too-old Node in Railpack. `static-web-server v2.44.x` claim (Dockerfile option B) unverified in article beyond "at time of writing".
- Missing: FAQ (4 items) is not last H2 (Conclusions follows); only 2 internal links despite sibling Easypanel review and nvm guide existing; no tested-on block (Astro/Easypanel versions, date).
- Fix needed: raise Node pin to >=22.23.4 (or pin Astro version), add tested-on block, move FAQ last with 6-8 items, add internal links.

### deploy-emdash-cloudflare-workers (backlog #244)
- Verdict: minor
- Priority: low
- Checked: "EmDash 1.0 shipped late Sep 2026" vs Cloudflare blog (EmDash 1.0, 2026-09-28) and EmDash docs https://developers.cloudflare.com/workers/framework-guides/web-apps/emdash/ (2026-12-11); "Dynamic Workers / LOADER needs Workers Paid $5/mo, strip it for $0 CMS" confirmed by same docs; free/paid limits table in-article is sourced to Cloudflare pricing/limits pages dated Aug-Sep 2026.
- Wrong/outdated: none found.
- Missing: FAQ (6 items, count OK) is followed by a closing H2 summary, so not last H2; otherwise complete (pre-flight checklist, troubleshooting, costs, visuals: 6 inline images/diagram). No tested-on block, but first-party metrics screenshot and dated limit sources partially cover it.
- Fix needed: move FAQ to last H2 position; add one-line tested-on (EmDash/Wrangler version, date).

### emdash-send-email (backlog #245)
- Verdict: minor
- Priority: low
- Checked: "Workers Paid includes 3,000 outbound emails/month" vs https://developers.cloudflare.com/email-service/platform/pricing/ (2026-12-11) confirmed; "Brevo free = 300 sends/day" vs https://help.brevo.com/hc/en-us/articles/208580669 (2026-12-11) confirmed; send_email binding + `cloudflareEmail()` and `503 EMAIL_NOT_CONFIGURED` behaviour spot-checked against article's own flow: internally consistent, provider-repo claim (`masonjames/emdash-smtp`, needs EmDash 1.0.1+) unverified in article beyond link.
- Wrong/outdated: none found.
- Missing: 0 inline images; reader must find admin Extensions/Settings > Email screens with no screenshot. FAQ 6 items present but followed by closing H2. Title 63 chars (minor).
- Fix needed: add 1-2 admin screenshots (plugin activation, Email settings), move FAQ last, shorten title.

### sed-change-case (backlog #246)
- Verdict: ok
- Priority: low
- Checked: GNU sed `\L`/`\U`/`\u`/`\l`/`\E` and portable `y` command semantics spot-checked against GNU sed manual behaviour (2026-12-11); intro states "verified against GNU sed 4.9, notes for 4.10 and macOS/BSD", which is a dated tested statement near top. FAQ heading is last H2 with 7 items.
- Wrong/outdated: meta_title adds "(2026)" while title has no year; harmless given in-article verification claim, flagged only as inconsistency.
- Missing: none notable (8 internal links, 2 inline images, FAQ 7 items last).
- Fix needed: none required; optionally drop year from meta_title for title/meta consistency.

### sed-insert-append-text (backlog #247)
- Verdict: minor
- Priority: low
- Checked: one-line `sed '1i text'` failing on BSD/macOS vs portable three-line form, `-i` suffix differences GNU/BSD, and version probe (`sed --version` absent on BSD) are standard documented GNU/BSD sed behaviour, spot-checked 2026-12-11; no load-bearing claim found wrong. No $/version numbers to go stale (sed 4.9/4.10 shown only as example output).
- Wrong/outdated: none found.
- Missing: 0 internal links (sibling sed-change-case post exists and is not linked); FAQ accordions (11) sit after Conclusion + Quick reference with no ## FAQ heading, and 11 exceeds the 6-8 target; only 2 tags.
- Fix needed: add ## FAQ heading as last H2 trimmed to 6-8 items, add internal links to sed-change-case and related sed posts.

### deploy-emdash-docker (backlog #248)
- Verdict: minor
- Priority: low
- Checked: stack claims (adapter baked at build, Postgres default, `@emdash-cms/sandbox-workerd` on Node) internally consistent and linked to EmDash GitHub (2026-12-11). Benchmark table (container ~194-200 req/s at c=20/50, p50 100-238ms; emdashhq.com 348.7 req/s, p50 42ms) has method disclosed (oha, warmup, homepage GET, 8-vCPU EPYC/16GB box stated) but no run date; numbers are first-party and unverified in article (settle by re-running the stated oha commands).
- Wrong/outdated: none confirmed wrong. 3 em dashes flagged mechanically are all inside code comments (lines 62, 121, 150), which house rules allow; no prose dashes. Benchmarks presented without a date should not be quoted as current.
- Missing: FAQ 6 items present but Closing H2 follows; title 63 chars / description 146 chars (minor); two `172.20.0.23` host-specific commands copy-pasted would confuse readers (no placeholder warning at the command).
- Fix needed: date the benchmark run and box spec at the table, move FAQ last, replace raw container IP with placeholder note.

### docker-env-vars (backlog #249)
- Verdict: minor
- Priority: low
- Checked: "BuildKit default since Engine 23", "`version:` obsolete in Compose", exec-form CMD no-expansion, ARG-after-FROM scoping, secret mount syntax (`--mount=type=secret`, Compose `secrets:` + `_FILE`) spot-checked 2026-12-11; "checked against current Docker (October 2026): Compose is on v5.x" vs local `docker compose version` v5.0.2 and Docker Compose releases (v5.6.0 line, 2026-12-11) confirmed.
- Wrong/outdated: none found.
- Missing: FAQ 5 items (below 6-8) and a Conclusion H2 follows it; only 1 internal link; 0 inline images but an inline SVG precedence diagram is present (mechanical img count understates visuals). No tested-on block beyond the October 2026 line.
- Fix needed: expand FAQ to 6-8 and move last, add tested-on (Docker/Compose versions, date), add a few internal links.

### dockge-install (backlog #250)
- Verdict: refresh
- Priority: medium
- Checked: "1.5.0 is last stable, console off by default, bundled Compose 2.34.0" vs `git ls-remote --tags https://github.com/louislam/dockge` on 2026-12-11 (highest stable tag still 1.5.0) and Dockge 1.5.0 release notes (console disabled by default for security) confirmed; GHSA-7vx4-hf96-mqq6 timeline in-article matches release notes.
- Wrong/outdated: none found wrong as dated ("facts as of October 2026" section). Star count "24,500+" will drift; nightly-only PUID/PGID flagging is correct and well labelled.
- Missing: no FAQ H2 at all (troubleshooting accordions exist but are not an FAQ block, 0 faq items mechanically); otherwise complete (prereqs, quick/custom install, verify at :5001, backup, security table, update/rollback).
- Fix needed: add FAQ as last H2 with 6-8 items (console missing, port 5001 in use, nightly vs stable, backup location); re-pull star count at refresh.

### streamlit-vs-nicegui (backlog #251)
- Verdict: refresh
- Priority: medium
- Checked: in-article dated check "Streamlit 1.65.0 (released 2026-10-02) and NiceGUI 3.17.1 (2026-09-18), checked 2026-10-07" verified for those versions via PyPI JSON on 2026-12-11 (both require Python >=3.10 at those versions). Current registry state on 2026-12-11: Streamlit 1.68.0 and NiceGUI 4.2.0 (PyPI), NiceGUI 4.0.0 shipped 2026-11-04 dropping Python 3.10 (`<4,>=3.11`, PyPI) and removing 3.x-deprecated APIs (GitHub release notes).
- Wrong/outdated: unqualified present-tense advice "Both frameworks require Python >= 3.10" and version table are superseded for a reader installing latest today (NiceGUI 4.x and Streamlit latest require >=3.11 per PyPI, 2026-12-11); star counts dated 2026-10-07 will drift. Article partially hedges via "Pin your versions" notice.
- Missing: mechanically 0 internal links (two absolute bitdoze.com URLs present but uncounted; several sibling posts could be linked contextually); FAQ 5 items not last (Quick start H2 follows); 0 inline images but an inline SVG execution-model diagram is present.
- Fix needed: bump version/Python claims to current majors (or hard-pin examples to checked versions), add internal links, move/expand FAQ to last H2 6-8.

### zoxide (backlog #252)
- Verdict: minor
- Priority: low
- Checked: "covers v0.10.0 (released 2026-07-04)" and "commands run against 0.10.0 binary on 2026-10-07" vs `git ls-remote --tags https://github.com/ajeetdsouza/zoxide` (v0.10.0 exists) on 2026-12-11; breaking `zoxide import` subcommand syntax (no `--from`) consistent with 0.10.0 notes as written. fzf v0.74.4 date claim in-article is dated.
- Wrong/outdated: zoxide v0.11.0 released 2026-12-03 (GitHub releases page, checked 2026-12-11; adds release attestations, Nushell fix) postdates the article; core commands in the tutorial are unaffected as far as release notes show, but "covers v0.10.0" is now one minor behind.
- Missing: FAQ 4 items (below 6-8) with Conclusion H2 after; tested-on statement exists mid-article (line 187) rather than near top.
- Fix needed: add "0.11.0 (2026-12-03) adds attestations only; tutorial unchanged" note or re-verify on 0.11.0, expand/move FAQ last.

### bun-update-packages (backlog #253)
- Verdict: minor
- Priority: low
- Checked: "Bun is at 1.4.x, bun.sh moved to bun.com" vs `git ls-remote --tags https://github.com/oven-sh/bun` on 2026-12-11 (latest tag bun-v1.4.5) confirmed; `bun audit fix`, `bun dedupe`, `bun prune` as 1.4 features vs https://bun.com/blog/bun-v1.4 (2026-12-11) confirmed; text `bun.lock` replacing `bun.lockb` since 1.2 consistent with release history.
- Wrong/outdated: none found. meta_title carries "(2026)" while title does not; inconsistent but article is genuinely version-dated (1.4.x).
- Missing: FAQ 5 items (below 6-8) with Conclusions H2 after; 0 inline images (terminal guide, acceptable; one `bun outdated` output screenshot would help but code blocks carry it); no tested-on block at top beyond version targets in prerequisites.
- Fix needed: expand FAQ to 6-8 and move last; add tested-on line (Bun 1.4.x, OS, date).

### nicegui-get-started (backlog #254)
- Verdict: refresh
- Priority: medium
- Checked: "NiceGUI 3.18.0 (released 2026-10-07), Python 3.10+, snippets run on 3.18.0" verified for that version via PyPI JSON on 2026-12-11 (3.18.0 requires `>=3.10,<4`). Current state 2026-12-11: NiceGUI 4.2.0 latest, 4.0.0 (2026-11-04) requires Python >=3.11 and removes APIs deprecated in 3.x (PyPI metadata + GitHub release notes).
- Wrong/outdated: tutorial tells readers to `pip install nicegui` (unpinned, gets 4.2.x today) while prerequisites say "Python 3.10 or newer" and "Updated for 3.x"; a Python 3.10 reader installing latest fails the resolver, and 3.x snippets are untested on the 4.x line the install now delivers.
- Missing: FAQ is 3 accordions buried in the "What Changed" section (no last-H2 FAQ, below 6-8); 0 inline images and no screenshot of the finished app at :8080 despite it being a GUI tutorial; no front tested-on block (version stated mid-intro instead).
- Fix needed: pin install to checked version or re-verify snippets on 4.x and update Python floor to 3.11, add app screenshot, add last-H2 FAQ 6-8.

### clean-docker-overlay2-dir (backlog #255)
- Verdict: minor
- Priority: low
- Checked: "Docker Engine 29.0 made containerd image store default on fresh installs, userns-remap excluded" vs https://docs.docker.com/engine/release-notes/29 (2026-12-11) confirmed; "`docker volume prune` removes anonymous only since Engine 23/API 1.42" and json-file log default unlimited (`max-size -1`, logs under /var/lib/docker/containers not overlay2) are documented Docker behaviour spot-checked 2026-12-11; buildx `--max-used-space` as current capacity flag vs https://docs.docker.com/reference/cli/docker/buildx/prune confirmed, article correctly hedges "run --help on your host".
- Wrong/outdated: none found. (Note: `docker builder prune` docs still list legacy `--keep-storage`; article's buildx-specific guidance and hedge are the correct framing.)
- Missing: FAQ 5 items (below 6-8) with Summary H2 after; only 1 internal link; year "(2026)" in title of an evergreen cleanup guide, justified only by the buildx v0.38 "as of 2026-10" check cited in-article.
- Fix needed: expand/move FAQ last (6-8), add internal links (dockge/docker-env-vars siblings), keep year only if re-checked at refresh.

### Shard 18 findings

# Shard 18 findings (checked 2026-12-11)

### flowiseai-install (backlog #256)
- Verdict: refresh
- Priority: medium
- Checked: EOL timeline (final release flowise@3.1.4 Jul 29 2026, repo archived Aug 13 2026) verified via GitHub releases page search result and `git ls-remote --tags FlowiseAI/Flowise` (latest tag 3.1.4), 2026-12-11. Pin `flowiseai/flowise:3.1.4` and Postgres sidecar consistent with article. n8n/Langflow star claims (200k+/150k+) consistent with live comparison data (n8n 211,873, Langflow 156,890, opensourcedex.com), 2026-12-11.
- Wrong/outdated: none found. Year (2026) in title justified: post re-checked Oct 2026 with dated EOL sources.
- Missing: No FAQ H2 as last section (6 troubleshooting accordions exist, article ends with Conclusion/Alternatives); no tested-on block near top (tool/version/OS/date) despite being a hands-on install guide.
- Fix needed: Add tested block (Flowise 3.1.4, Docker/Compose versions, date tested) and move/expand accordions into a final FAQ H2 with 6-8 items.

### langflow-docker-install (backlog #257)
- Verdict: refresh
- Priority: medium
- Checked: Version 1.12.5 (2026-10-06) and star counts (Langflow 155,451, Flowise 55,495 as of 2026-10-10) are dated in-article; live tags checked 2026-12-11 show latest stable v1.14.0 (released 2026-12-08, marked breaking at vibecodingturkey.com/releases/langflow) via `git ls-remote --tags langflow-ai/langflow`. CVE list (CVE-2026-33017, CVE-2026-33873, CVE-2026-55255, CVE-2026-105740, etc.) not spot-verified against NVD in this pass: unverified in article, settle via nvd.nist.gov lookups.
- Wrong/outdated: Pin `langflowai/langflow:1.12.5` superseded: 1.14.0 shipped 2026-12-08 as breaking release; article still frames 1.13.x as "in development" and upgrade section uses 1.12.5 -> 1.12.6 example. Dated claim was accurate Oct 2026, now stale.
- Missing: No FAQ H2 last (8 troubleshooting accordions, ends "Wrapping up"); no tested-on block. Only 3 internal links for a hub install guide.
- Fix needed: Bump pin with breaking-change notes for 1.14.0 (or justify staying on 1.12.5 with CVE exposure dates), verify each CVE ID against NVD, add tested block + final FAQ, add inbound/outbound links (Flowise article already links here).

### langfuse-docker-install (backlog #258)
- Verdict: refresh
- Priority: medium
- Checked: ClickHouse minimum for v4 (25.12) verified at langfuse.com/handbook/product-engineering/infrastructure/clickhouse, 2026-12-11. Pricing table re-checked live 2026-12-11: langfuse.com/pricing still Hobby free/50k units, Core $29/mo, Pro $199/mo; langchain.com/pricing Developer $0, up to 5k base traces/mo. Matches article's 2026-10-10 table. Latest tags via `git ls-remote` are v4.97.0 (article cited pinned 4.56.0 as current on 2026-10-10).
- Wrong/outdated: "current 2026-10-10" pin 4.56.0 dated-stale (now v4.97.0); compose defaults to floating `:4` for langfuse/langfuse-worker, acceptable but pin example outdated. No wrong load-bearing claim found.
- Missing: No FAQ H2 at all (6 troubleshooting accordions, ends Conclusion); no tested-on block. Otherwise complete: sizing, secrets, verify endpoints, backup, upgrade path.
- Fix needed: Add tested block (Langfuse v4 pin, service versions, date) and final FAQ H2 (6-8), refresh example pin to current v4.9x.

### multiple-postgres-databases-docker (backlog #259)
- Verdict: minor
- Priority: low
- Checked: Postgres 18 volume change verified live 2026-12-11 at hub.docker.com/_/postgres: "The defined VOLUME was changed in 18 and above to /var/lib/postgresql." Article's mount table (`/var/lib/postgresql/18/docker` PGDATA on 18+, old path on 17-) and init-script-only-once behavior correct.
- Wrong/outdated: none found. Meta title carries (2026) while main title does not; post checked Oct 2026, acceptable.
- Missing: FAQ exists but only 5 items and is not last (`## Next steps` follows); 1 em/en dash in prose; no inline images (topic is command-line driven, a small init-script flow SVG would help but not required); no tested-on block (postgres:18.6-alpine named in compose, no OS/Docker versions/date).
- Fix needed: Move FAQ to last H2 and expand to 6-8, remove the dash, add tested-on line.

### ollama-docker-install (backlog #260)
- Verdict: refresh
- Priority: medium
- Checked: Pins dated Oct 2026 (`ollama/ollama:0.40.3`, Open WebUI v0.12.0). Live tags 2026-12-11: Ollama latest stable v0.40.22, Open WebUI v0.14.0 (`git ls-remote --tags`). Compose defaults to `:latest`/`main` with pin comments, internally consistent.
- Wrong/outdated: Suggested prod pins (0.40.3 / v0.12.0) now two minor lines behind; Open WebUI `:main` recommended in compose body contradicts its own pin-for-prod comment. No false claim found for Oct 2026.
- Missing: No FAQ H2 last (8 troubleshooting accordions, ends Conclusions); no tested-on block despite CPU/NVIDIA/AMD variants being version-sensitive (driver/toolkit compat not dated). Has quickAnswer frontmatter, good verify steps and backup-before-update.
- Fix needed: Add tested block per GPU variant, refresh pin suggestions to current stables, add final FAQ H2.

### litellm-docker-install (backlog #261)
- Verdict: refresh
- Priority: medium
- Checked: `v1.105.0` verified as real stable via docs.litellm.ai/release_notes/v1.105.0 (and 1.105.1/1.105.2 patch notes), article's "published 2026-10-11" framing consistent, checked 2026-12-11. Live tags now reach v1.113.2 stable. Salt-key/master-key requirements and Postgres-for-virtual-keys guidance match current LiteLLM docs pattern. Model examples `openai/gpt-5.6-terra`, `anthropic/claude-sonnet-5` not independently verified in this pass (GPT-6 family existence corroborated by Freebuff lander and OpenRouter coverage, 2026-12-11).
- Wrong/outdated: Pin v1.105.0 presented as "current stable" is dated-stale (now v1.113.2); dated Oct 2026 check, not a falsehood at publish.
- Missing: No FAQ H2 last (9 troubleshooting accordions, ends Conclusions); no tested-on block. Has strong pin/cosign, verify, backup/rollback, troubleshooting sections.
- Fix needed: Add tested block (LiteLLM pin, Postgres version, date), refresh pin to current stable, add final FAQ H2 (6-8 from existing accordions).

### tmux-basics (backlog #262)
- Verdict: minor
- Priority: low
- Checked: tmux 3.8 existence and features (floating panes, fuzzy switcher, built-in themes) verified via linuxiac.com tmux 3.8 coverage (Oct 8, 2026) and `git ls-remote --tags tmux/tmux` (3.8, 3.8a), 2026-12-11. Homebrew install path current.
- Wrong/outdated: none found.
- Missing: FAQ has 5 items and is not last (Conclusion follows); only 1 internal link (missed inbound/outbound opportunities to Ghostty/Zellij/SSH guides beyond the two external bitdoze.com URLs in prose); no tested-on block (macOS version, tmux 3.8 stated in description only); 2 inline images present, adequate.
- Fix needed: Expand FAQ to 6-8 and move last (or fold Conclusion), add tested-on line (macOS version + `tmux -V` output), add 2-4 relevant internal links.

### docker-containers-business (backlog #263)
- Verdict: wrong-facts
- Priority: high
- Checked: Flowise EOL status cross-checked: GitHub shows Flowise repo archived Aug 13, 2026, final release 3.1.4 Jul 29, 2026 (see flowiseai-install audit, #256); this article updated 2026-10-13 claims "Versions and licenses verified against GitHub releases and LICENSE files on 2026-10-13" yet lists Flowise AI as a current pick.
- Wrong/outdated: "Flowise AI" section (and catalog table row) recommends installing an end-of-life product with no security patches since Aug 31, 2026, presents "v3.x line is current", and links to the install tutorial as a live recommendation. Directly contradicts the site's own Flowise guide. Also: 2 em/en dashes in prose.
- Missing: No FAQ H2 (0 FAQ items counted; 5 troubleshooting accordions only); ends with Conclusion.
- Fix needed: Remove or quarantine Flowise AI entry with EOL warning and migrate-to pointer (n8n/Langflow), re-check other picks' release recency (Dockge warning already present is the right pattern), fix dashes, add final FAQ.

### ghostty-terminal (backlog #264)
- Verdict: minor
- Priority: low
- Checked: Ghostty 1.4.0 release date (October 27, 2026) verified at ghostty.org/docs/install/release-notes/1-4-0 via search, 2026-12-11; `git ls-remote --tags ghostty-org/ghostty` shows v1.4.0 as latest release tag. CVE-2026-26982 and OSC 7501 claims are dated in-article (Mar/Oct 2026) and internally consistent; not independently NVD-checked in this pass.
- Wrong/outdated: Title/meta say "(2027)" but lastmod is 2026-12-07 and content is checked as of December 2026: year-in-title policy violation (year must be the year actually checked). No factual errors found in spot-checks.
- Missing: No tested-on block (macOS version/Ghostty 1.4.0 build not stated near top as a tested line, though status block exists). FAQ 8 items last: compliant. Visuals present (2 diagrams).
- Fix needed: Change title year to 2026 (or hold 2027 until a Jan 2027 re-check), add tested-on line.

### docker-containers-home-server (backlog #265)
- Verdict: minor
- Priority: low
- Checked: Watchtower archived Dec 17, 2025 verified at github.com/containrrr/watchtower, 2026-12-11. Plex Lifetime Pass increase verified at plex.tv/blog/new-lifetime-plex-pass-pricing: $749.99 USD from July 1, 2026. Mechanical flag `brokenLinks:/self-hosted/` is a false positive: `src/pages/self-hosted.astro` exists, route is valid.
- Wrong/outdated: Recommends Jellyseerr as current default without noting the Feb 2026 merger: Jellyseerr + Overseerr teams merged into Seerr, Jellyseerr repo transferred/renamed to Seerr, Overseerr archived (docs.seerr.dev Feb 10, 2026; electronicenzo.com guide). Title says 2027 but version data checked October 2026 (in-article note) with lastmod 2026-12-07: premature year.
- Missing: FAQ 8 items last: compliant. Only 1 inline image for a 125+ catalog (acceptable, link-rich); version-data note is dated Oct 2026 while title claims 2027.
- Fix needed: Retitle to 2026 until re-checked in 2027, update Jellyseerr entry to Seerr merger, optionally add the $749.99 figure or keep "check plex.tv" wording (current wording is safe).

### nixpacks-vs-railpack (backlog #266)
- Verdict: minor
- Priority: low
- Checked: Nixpacks maintenance-mode banner verified verbatim at nixpacks.com/docs, 2026-12-11; latest Nixpacks tag v1.41.0 via `git ls-remote` (matches article). Railpack article claim v0.41.0 on 2026-10-13 was current then; live tags now v0.46.1, 2026-12-11.
- Wrong/outdated: none load-bearing; Railpack version/star counts dated Oct 2026 and now stale (expected for a dated check, but "current state" wording should be refreshed).
- Missing: FAQ has 5 items and is not last (Final Verdict follows); no tested-on block (comparison is docs-based, acceptable, but build-size/cache claims are presented without a dated test environment).
- Fix needed: Expand FAQ to 6-8 and place last or merge Final Verdict above it, refresh Railpack version line.

### build-astro-blog-free (backlog #267)
- Verdict: minor
- Priority: low
- Checked: Cloudflare Pages free limits verified at developers.cloudflare.com/pages/platform/limits (500 builds/month, 1 concurrent), 2026-12-11: matches article. Astro 7.3.8 (Oct 8, 2026) verified at gitclear.com release listing; live tags now astro@7.5.1 (`git ls-remote --tags withastro/astro`), 2026-12-11. Article itself flags video/screenshots predate Astro 7 and the Workers & Pages rename.
- Wrong/outdated: "current release is 7.3.8" dated-stale (now 7.5.1); no false claim at publish date. Inline image is an external Giphy GIF, not a UI screenshot: reader gets no dated Cloudflare dashboard visual despite UI-rename caveat.
- Missing: Quick FAQ only 5 items and not last ("You did it!" follows); no tested-on block (Node 22.12 floor stated, but no OS/tested date line near top beyond version timeline).
- Fix needed: Update Astro version line, add tested-on block, replace/augment GIF with a dated Cloudflare Pages screenshot, expand FAQ to 6-8 last.

### best-open-source-llms-claude-alternative (backlog #268)
- Verdict: minor
- Priority: low
- Checked: Claude Opus 5.5 pricing $4/$20 per million tokens corroborated by launch coverage (emergentwire.com analysis, Oct 27, 2026), 2026-12-11. GLM-5.3 and MiMo-V2.6-Pro existence/open-weights status corroborated (modelcompare.ai comparison page, HN discussion Sep 2026). In-article pricing verification dates are explicit (DeepSeek docs checked Oct 16, 2026; OpenRouter GLM anomaly flagged as unverified).
- Wrong/outdated: none confirmed. Caveat: several price rows rely on Oct 16, 2026 checks inside a post lastmod 2026-12-04; GLM-5.4 (Dec 2) inclusion is recent but its AA/Arena scores were not independently spot-checked here.
- Missing: FAQ 7 items last: compliant. One inline chart (alt dated October 2026) in a 10,224-word pricing/benchmark post; no newer chart after Dec updates. No tested-on block (not hands-on, acceptable).
- Fix needed: Re-date/refresh the October pricing verification notes or add a Dec 2026 re-check line; update chart alt/data after next model-tier change. Title year 2026 justified by Dec 4, 2026 check.

### freebuff-free-ai-coding-agent (backlog #269)
- Verdict: wrong-facts
- Priority: high
- Checked: Live lander fetched 2026-12-11 (freebuff.com/lander): "30 hours every day"; model hours listed as Unlimited Solar Mini 4.5 and Solar Pro 4, 30hrs DeepSeek V4.1 Flash Efficient, 15hrs MiMo v2.6 Flash Fast, 10hrs DeepSeek V4.1 Flash 10/17, 10hrs Muse Spark 1.3; GPT-6 Luna and GPT-6.1 Terra included with a paid plan.
- Wrong/outdated: Article model table and free-tier section state GLM 5.3 Flash, DeepSeek V4.1 Flash, and MiMo Fast are "unmetered at full access" and Muse Spark 1.3 is "Paid plans" only; live lander shows DeepSeek V4.1 Flash variants metered (30h/10h), MiMo v2.6 Flash Fast metered (15h), Muse Spark 1.3 in the free-hours list (10h), and Solar Mini upgraded to 4.5 (article: Solar Mini 4). Paid-plan prices ($8/$25/$60 tiers) not found on lander: unverified in article. 19 em/en dashes in prose; title 73 chars over length.
- Missing: No inline images (review with zero screenshots of CLI/Desktop/test output); FAQ only 5 items and not last (Wrapping up follows); only 2 internal links; first-person test narrative presented without dated tested-on block (Freebuff version/OS/date).
- Fix needed: Rewrite model/free-tier tables from current lander, verify or remove paid-plan prices, replace dashes, shorten title, add screenshots + tested block, expand FAQ to 6-8 last.

### google-adk-openrouter-models (backlog #270)
- Verdict: refresh
- Priority: medium
- Checked: LiteLLM supply-chain incident verified at docs.litellm.ai/blog/security-update-march-2026: v1.82.7 pushed Mar 24, 2026 10:39 UTC, v1.82.8 soon after, live ~40 minutes before PyPI quarantine. `litellm>=1.84` pin advice sound. Live ADK tags now v2.16.1 (`git ls-remote --tags google/adk-python`); article's v2.12.0 (2026-10-13) was accurate at publish.
- Wrong/outdated: "462 models in the API as of October 2026" stale: OpenRouter docs (Dec 2, 2026) say "400+ models" and homepage markets "700+ models"; exact API count needs a fresh `/api/v1/models` count, headline number should be re-pulled or removed. Example model IDs (e.g. `openai/gpt-5.6-luna`) not verified against live catalog in this pass.
- Missing: 0 internal links (worst in shard; series siblings and LiteLLM install guide should link in/out); no FAQ H2 (5 troubleshooting accordions, ends Conclusion); no tested-on block (ADK/LiteLLM/Python versions + date near top).
- Fix needed: Re-pull OpenRouter model count, add tested block, final FAQ H2, and 3-5 internal links.

### Shard 19 findings

# Shard 19 audit findings (checked 2026-12-11)

### hetzner-cloud-review (backlog #271)
- Verdict: refresh
- Priority: medium
- Checked: CX23 €5.49/month EU and sold-out status confirmed (trackvps/kiavaro Dec 2026 reporting Hetzner's 2026-11-28 unavailable notice for all CX/CAX cost-optimized plans; hetzner.com/cloud); 15 June 2026 adjustment date consistent across sources. Benchmarks in article are the post's own October 2026 runs, taken as stated.
- Wrong/outdated: Line ~59 note says the linked cost-optimized post "still frames the increase as April 2026"; that post now frames June 2026 throughout (updated 2026-10-20). Stale cross-reference.
- Missing: No FAQ section at all (0 items, last H2 is Conclusion); 9,205-word review with 0 inline images while covering the Console/interface section (line 266) where screenshots would help; no explicit tested block near top beyond prose mention of October 2026 runs.
- Fix needed: Add FAQ (6-8 items) as last H2, add 2-3 Console/pricing screenshots, fix the stale April-2026 cross-ref sentence.

### muse-tinyfish-search-fetch (backlog #272)
- Verdict: refresh
- Priority: medium
- Checked: TinyFish free allowances behind the post confirmed in TinyFish docs (TinySearch 12,000/day, TinyFetch 1,000/day, docs.tinyfish.ai, accessed 2026-12-11). Composio's own counts checked: docs.composio.dev lists 1,841 toolkits, composio.dev/toolkits advertises 20,000+ tools.
- Wrong/outdated: "1,600+ tools" conflates toolkits with tools; current vendor numbers are 1,841 toolkits / 20,000+ tools (composio.dev, 2026-12-11). "~100,000 requests/month free tier" for Composio not confirmed on any live Composio page in this check; unverified in article.
- Missing: 42 em dashes in prose (hard style rule); FAQ has 5 items and is not last (Bottom line and Related articles follow); no tested-on block for a hands-on connector walkthrough; 0 inline images, though the Muse connector-card form is exactly the screen a reader must recognize.
- Fix needed: Replace all em dashes, fix Composio counts or cite dated source, verify/remove the 100k/mo claim, expand FAQ to 6-8 and move it last, add connector-card screenshot.

### opencode-go-plan (backlog #273)
- Verdict: refresh
- Priority: medium
- Checked: Official Go docs (opencode.ai/docs/console/go, accessed 2026-12-11): Go $10/month, Go Plus $40/month, Go Teams $20/member; opencode.ai/console/go lists "31 models" for Go Plus, matching the article. Model names in the roster (GPT 6 Luna, Kimi K3, GLM-5.x) appear in the official model list.
- Wrong/outdated: none found on price/model-count claims.
- Missing: No FAQ section (no FAQ H2; the piece ends with Related articles); no tested/checked block near top for a review built on dated limit tables (GLM-5.4 row is dated 2026-12-04 in-body, but no top-of-post checked-on/version line); 0 inline images.
- Fix needed: Add checked-on block (date + plan pages checked), add FAQ as last H2 with 6-8 specific limit/retention answers, trim title (67ch).

### tinyfish-ai-agents-web-search (backlog #274)
- Verdict: refresh
- Priority: medium
- Checked: TinyFish docs (docs.tinyfish.ai, 2026-12-11): TinySearch free 12,000 requests/day at 30/min; TinyFetch free 150 URLs/min and 1,000 URLs/day (tinyfish.ai/pricing snippets agree; pricing page's "500/hour" search figure is the discrepancy the article itself flags). Article's limit claims match.
- Wrong/outdated: none found on limits. Note heavy overlap with #275 (same product, same setup, same lastmod 2026-11-27): cannibalization risk, not a factual error.
- Missing: No FAQ section; no tested block near top ("using for months" prose only, no tool versions/dates); only follow-on sections after setup without verify/failure-mode coverage for the 402/429 paths beyond the intro warning box.
- Fix needed: Add tested block and last-H2 FAQ (6-8), merge or sharply differentiate from tinyfish-free-search-coding-agents.

### tinyfish-free-search-coding-agents (backlog #275)
- Verdict: refresh
- Priority: medium
- Checked: Same live TinyFish docs check as #274 (2026-12-11): 12,000 searches/day and 1,000 fetch URLs/day free allowances confirmed; article's numbers match.
- Wrong/outdated: none found on limits. meta_title is truncated mid-word ("TinyFish Search +"), title 73ch and description 148ch over limits.
- Missing: No FAQ section at all; no tested block near top; largely duplicates #274 (same day lastmod), so a reader/search engine sees two near-identical setup guides.
- Fix needed: Fix meta_title length, add tested block + FAQ last, then merge with #274 or split by intent (review vs setup) with cross-links.

### best-thunderbolt-5-docks-guide (backlog #276)
- Verdict: minor
- Priority: low
- Checked: CalDigit TS5 Plus $499.99 confirmed on caldigit.com and us.caldigit.com (accessed 2026-12-11), matching the article's 2026-10-17 verified prices. Kensington SD5000T5 EQ $299.99 confirmed on kensington.com/CDW/Macworld review price (2026-12-11).
- Wrong/outdated: Kensington's own SD5000T5 EQ page now carries "Discontinued. Backordered" (kensington.com, 2026-12-11) while the article presents it as the certified budget anchor under $350. Retail stock remains, but the vendor status changed.
- Missing: FAQ has 9 items (over the 8 max) and is not last (Final recommendations and Where to buy follow it).
- Fix needed: Add discontinued/backordered note to SD5000T5 EQ pick, cut FAQ to 8 and move it to last H2.

### hetzner-cloud-cost-optimized-plans (backlog #277)
- Verdict: minor
- Priority: low
- Checked: CX23 €5.49 (up from €3.99 pre-June) and "currently unavailable" status confirmed by Dec 2026 sources citing Hetzner's 2026-11-28 notice (kiavaro.com, cloudtally.eu, trackvps.com, accessed 2026-12-11); hetzner.com/cloud still lists cost-optimized from €1.60. Article's dated checks (2026-09-02 through 2026-10-20) are consistent.
- Wrong/outdated: none found on prices/availability.
- Missing: FAQ (6 items) is not last (Conclusion follows); title 77ch over limit. Tested block present ("Checked October 20, 2026" notice), visuals adequate (2 inline).
- Fix needed: Move FAQ to last H2, shorten title.

### tern-terminal (backlog #278)
- Verdict: minor
- Priority: low
- Checked: stencil.so/tern (accessed 2026-12-11) confirms "CLOSED BETA", Rust-native positioning, daemon-held sessions across Mac/iOS/WebGPU browser tab, git/SQLite/Jupyter/kanban blocks; matches article claims. 17 inline images present.
- Wrong/outdated: none found. Performance figures (151 ms p95 etc.) are vendor claims the article attributes to Stencil; keep attribution clear on refresh.
- Missing: FAQ (6 items) is not last (Verdict follows); no explicit tested-on date or beta build/version near top for a hands-on review, though intro says "after a few hours inside it".
- Fix needed: Add tested-on line (date, platforms tried, beta build if shown in app), move FAQ after Verdict or retitle Verdict so FAQ is last.

### use-claude-sonnet-4-5-gpt-5-free (backlog #279)
- Verdict: wrong-facts
- Priority: high
- Checked: Antigravity model lineup changed 2026-12-01: Gemini 3.8 Flash and Claude Sonnet 4.6 (plus Opus 4.6, GPT-OSS-120b) removed from personal plans/selector (9to5google 2026-12-01; discuss.ai.google.dev threads 2026-11-30/12-02; sessionwatcher 2026-12-02). Copilot Free claims verified correct (github.com/features/copilot/plans and docs.github.com: 2,000 completions/month, auto model selection only, unpublished AI-credit allowance). Gemini 3.1 Pro live pricing Dec 2026 is $2/$12 per 1M (≤200k tokens), $4/$18 above (litellm/cutoffreport, 2026-12-06 to 08).
- Wrong/outdated: Method 3 / intro promise "Google Antigravity $0 Individuals plan with Gemini 3.8 Flash, Claude Sonnet/Opus 4.6 thinking, and GPT-OSS-120b" — all three removed from individual plans on 2026-12-01; 3.8 Flash is Enterprise-only now. Article's Gemini 3.1 Pro line "API preview pricing is $2/$10 ... only through 2026-11-30, then it doubles to $4/$20 on 2026-12-01" misstates the live tiered pricing ($2/$12 ≤200k, $4/$18 >200k per Dec 2026 sources).
- Missing: No FAQ section; "Last verified: October 2026" box (2026-10-20) now predates the December model removals, so the verification stamp itself misleads.
- Fix needed: Rewrite Method 3 to the post-2026-12-01 Antigravity lineup (or drop the method and renumber/re-title from "5 ways"), correct Gemini 3.1 Pro pricing, re-date the verified box only after re-checking every method, add FAQ last.

### convex-self-host (backlog #280)
- Verdict: minor
- Priority: low
- Checked: Convex pricing (convex.dev/pricing and docs.convex.dev production limits, accessed 2026-12-11): Free/Starter 1M function calls/month, Professional $25/developer/month; article's Free 0.5GB/1M and $25 Professional claims match. npm `convex` latest is 1.51.2 (registry.npmjs.org, 2026-12-11).
- Wrong/outdated: "npm convex package is at 1.47.0" (stated as October 2026) is superseded by 1.51.2; the in-body "1.47.0 as of October 2026" advice should be bumped or de-pinned. GitHub star count (~12,700) not re-verified in this pass; unverified for Dec.
- Missing: 0 inline images for a two-path deploy guide (Dokploy dashboard, first-run/verify screens would carry it); no tested-on block near top (versions appear late, line ~650/911). FAQ 8 items and last: correct. Prereqs, backups, troubleshooting present.
- Fix needed: Update npm version (or drop the pin and say "latest at check date"), add tested block + 2-3 screenshots (Convex dashboard/self-host admin).

### vibeproxy-ai-subscriptions-guide (backlog #281)
- Verdict: refresh
- Priority: medium
- Checked: automazeio/vibeproxy releases (github.com, accessed 2026-12-11): changelog shows 1.8.378 on 2026-11-24; README lists providers Claude Code, ChatGPT, Gemini, Kimi, Qwen, Antigravity, Z.AI GLM. Copilot multiplier table in the article not re-verified against current Copilot AI Credits docs in this pass.
- Wrong/outdated: Article pins v1.8.341 (2026-10-21) with DMG size/SHA-256/notarization details for that build; latest is at least 1.8.378, so checksum/size instructions now describe a superseded download. Provider list omits Antigravity, which upstream README now lists.
- Missing: No tested-on block near top (macOS/tool versions tested unstated); only 2 internal links in 5,853 words (both absolute bitdoze.com URLs, lines 96/252; no related-articles routing); FAQ 9 items and not last (Conclusion follows).
- Fix needed: Re-date version/download section to current release (or make checks version-relative), add Antigravity provider note, add tested block, trim FAQ to 8 and move last, add internal links to/from related AI-tool guides.

### carrd-countdown-styling (backlog #282)
- Verdict: refresh
- Priority: medium
- Checked: Carrd Pro Standard $19/year confirmed (carrd.co/pro via carrd.com/pro search snippet, 2026-12-11; $9 Lite / $49 Plus framing consistent). Embed-gating claim (free trial excludes Embed) is the article's own check, taken as stated.
- Wrong/outdated: none found on pricing. 1 em dash in prose.
- Missing: 0 inline images across five visual countdown designs (card, dark strip, rings, flip clock, inline): the reader cannot see any design before pasting code, which is the core decision in this post. FAQ (8 items) is bundled as "Troubleshooting and FAQ" and is not last (Conclusion follows). Internal links mostly absolute URLs in the intro list; only 1 relative internal link counted.
- Fix needed: Add a rendered screenshot/preview per design (5), remove the em dash, restructure so FAQ is its own last H2 with 6-8 items.

### zerobyte-restic-gui (backlog #283)
- Verdict: minor
- Priority: low
- Checked: Git tags for nicotsx/zerobyte (git ls-remote, 2026-12-11): latest plain release tags reach v0.46.0, past the article's v0.43.2 (2026-10-03). Article correctly discloses screenshots are from the December 2025 UI and flags required APP_SECRET (since v0.23.0) / BASE_URL (since v0.24.0) for upgraders from v0.19.
- Wrong/outdated: "current stable line is v0.43.2" and the compose/Dokploy pins (`ghcr.io/nicotsx/zerobyte:v0.43`) are two-to-three releases behind as of 2026-12-11; upgrade guidance stops at v0.43.
- Missing: FAQ (6 items) not last (Final thoughts follows); screenshots predate the v0.43 sidebar/Activity-page UI the article itself mentions.
- Fix needed: Bump pins/upgrade section to current release after checking its changelog for new required vars, refresh 1-2 screenshots, move FAQ last. Year in title is justified by the October 2026 re-check.

### best-10-inch-mini-rack (backlog #284)
- Verdict: minor
- Priority: low
- Checked: DeskPi RackMate T1 (GeeekPi 8U) $119.99 on Amazon.com matches the article's 2026-10-23 price (accessed 2026-12-11); DeskPi RackMate wiki (wiki.deskpi.com/rackmate) confirms the T1 model line the depth figures cite.
- Wrong/outdated: none found on the spot-checked price. Other parts-list prices taken from the article's dated 2026-10-23 check.
- Missing: 0 inline images in a hardware buying guide (no rack/product photos beyond cover; AmazonProduct widgets embed remotely but no in-article visuals); title 72ch, description 139ch over limits. FAQ 6 items and last: correct. Year in title justified by Oct 2026 price check.
- Fix needed: Add product photos (T1 front/rails, cable-depth shot), shorten title/description. No factual rewrite needed.

### best-home-assistant-hardware (backlog #285)
- Verdict: minor
- Priority: low
- Checked: Home Assistant Green official price $199/€179 (home-assistant.io/green, accessed 2026-12-11); article's $219 is the Amazon price and it explicitly notes "$219 vs $199 MSRP; check the official store too", so no correction needed beyond keeping that note. Pi 5 16GB "$385 after November 2026 hike" and Beelink EQ14 $369 not independently re-verified in this pass; unverified in article for Dec.
- Wrong/outdated: none confirmed. 2 em dashes in prose.
- Missing: 0 inline images for a hardware comparison (Green/mini PC/Pi photos would help); title 71ch, description 148ch over limits. FAQ 6 items and last: correct. Year justified by 2026-10-23 dated price check.
- Fix needed: Remove 2 em dashes, shorten title/description, add 1-2 hardware photos, re-verify Pi 5/EQ14 prices on next touch.

### Shard 20 findings

# Shard 20 findings (audit date: 2026-12-11)

### best-mac-mini-for-openclaw (backlog #286)
- Verdict: minor
- Priority: low
- Checked: Apple Newsroom (apple.com/newsroom/2026/09/the-new-mac-mini-and-mac-studio-are-available-today, checked 2026-12-11): Mac mini M6 starts $899, M5 Pro starts $1,699, matches the article's Apple prices and the Oct 23, 2026 price-check date. Title year 2026 is legitimate (models launched Sep 2026, checked Oct 2026).
- Wrong/outdated: none proven. Memory-bandwidth figures (153/170GB/s M6, 307GB/s M5 Pro) and Amazon prices ($779 M6, $1,599 M5 Pro) are unverified in the article beyond the dated price note; Apple tech specs and Amazon listing settle them.
- Missing: no inline visuals (0), no tested-on block naming OS/OpenClaw version near top; title 64ch and description 134ch over guideline lengths.
- Fix needed: shorten title/description, cite Apple specs for bandwidth with check date, add a tested/version block.

### best-mini-pc-plex-jellyfin (backlog #287)
- Verdict: minor
- Priority: low
- Checked: Beelink official EQ14 page (bee-link.com/products/beelink-eq14-n150, checked 2026-12-11): N150 up to 3.6GHz, 16GB DDR4, 500GB SSD, dual M.2 PCIe 3.0, dual 2.5G LAN, matches article. Transcode counts are explicitly labelled estimates extrapolated from N100 tests, which is honest. Year 2026 in title matches the Oct 23, 2026 price check.
- Wrong/outdated: none found. Two em dashes in prose (line 144 area) violate the dash rule.
- Missing: no inline visuals (0); no tested-on block (machine/OS/Plex version); description 148ch too long.
- Fix needed: remove the two em dashes, shorten description, add tested-on block with the author's actual Plex box.

### best-rack-mount-ups-homelab (backlog #288)
- Verdict: minor
- Priority: low
- Checked: CyberPower official CP1500PFCRM2U page (cyberpowersystems.com/product/ups/pfc-sinewave/cp1500pfcrm2u/, checked 2026-12-11): 1500VA/1000W, sine wave, 2U, matches article table. Runtime figures are labelled estimates. Prices dated Oct 23, 2026; title year 2026 legitimate for that check.
- Wrong/outdated: none found for the lead pick's specs. Other models' VA/W and waveform (Tripp Lite PWM sine, APC SMT1500RM2UC $909.89) unverified in article beyond dated prices.
- Missing: no inline visuals (0); only 4 internal article links; title 66ch, description 139ch over length.
- Fix needed: shorten title/description, add battery-replacement cost note, link more strongly to the UPS-for-home-server guide already referenced.

### clawdbot-setup-guide (backlog #289)
- Verdict: refresh
- Priority: medium
- Checked: OpenClaw docs Node page (docs.openclaw.ai/install/node, checked 2026-12-11): Node 24.22.1+ LTS or 26.12.1+ recommended, Node 22 unsupported, matches the article's "Node 22 is done" notice exactly. Docker image names from ghcr.io/openclaw/openclaw unverified live.
- Wrong/outdated: none proven on load-bearing claims. Model-provider section is generic ("strongest latest-generation model") so it ages without becoming false.
- Missing: no FAQ as last H2 (single "Frequently asked questions" accordion mid/end, article ends with "What's next"); no tested-on block with OpenClaw version, Node version, OS and date near top despite first-person setup claims ("running since start of 2026"); 6,790-word guide with only 2 inline images.
- Fix needed: add tested-on/version block at top, convert to a last-H2 FAQ with 6-8 items, date-stamp provider/model recommendations.

### cloudreve-docker-setup (backlog #290)
- Verdict: minor
- Priority: low
- Checked: Cloudreve GitHub advisory GHSA-f8xp-wvcx-p6f4 and release 4.13.0 (checked 2026-12-11): CVE-2026-25726 weak PRNG fixed in 4.13.0, affected <=4.12.4, matches article. GitHub API latest release (checked 2026-12-11): Cloudreve 4.20.0 published 2026-12-11.
- Wrong/outdated: article version table calls 4.19.1 (2026-09-18) the "Current release"; superseded by 4.20.0 on 2026-12-11. Compose text says pin tags but the main stack uses floating cloudreve/cloudreve:v4 (postgres:17 and redis:8-alpine also floating majors).
- Missing: FAQ exists only as troubleshooting accordions under "Troubleshooting", no FAQ H2 as last section; only 2 internal links; tested-on block absent.
- Fix needed: update version table to 4.20.0, pin exact Cloudreve tag (or fix the pinning text), add last-H2 FAQ and internal links to Dockge/backup guides.

### create-your-own-ai-agent (backlog #291)
- Verdict: minor
- Priority: low
- Checked: PyPI Agno project page (checked 2026-12-11): latest agno is 3.3.2 (2026-12-08). Article's dated claim "PyPI ships Agno 3.1.10" was correct for its Oct 24, 2026 pass and is presented as a snapshot.
- Wrong/outdated: the 3.1.10 figure is now stale (3.3.2). Repo pin "Agno 2.5.10 via uv.lock" unverified in this audit; the repo lockfile settles it.
- Missing: FAQ is not the last H2 ("Related" follows it) and has only 4 items (guideline 6-8); no explicit tested-on block, though the version warning at top partially covers it.
- Fix needed: refresh the Agno version line with a new check date, move FAQ last and expand to 6 items.

### dokploy-update-docker-compose (backlog #292)
- Verdict: wrong-facts
- Priority: high
- Checked: GitHub API release tags for Dokploy/dokploy (checked 2026-12-11): the "pull latest images on deploy" toggle (PR #5410) shipped in v0.31.0, published 2026-11-05; latest is v0.31.3 (2026-11-16). v0.31.1 (2026-11-12) fixed CVE-2026-129991. Article (lastmod 2026-10-24) tells readers the toggle lives in "current v0.30.x" releases and makes v0.30.x the prerequisite.
- Wrong/outdated: "Dokploy v0.30.x releases ship a native Pull-latest toggle" is false for v0.30.x; it arrived in v0.31.0. Readers at v0.30.x (the version the article recommends) will not find the toggle, and miss the v0.31.1 security fix entirely. Also a literal TODO screenshot-pending comment remains at line 88 (editing-process leakage, rendered invisible but still in source).
- Missing: FAQ (5 items) is not last ("Final thoughts" and "Related guides" follow); 0 internal links (absolute bitdoze.com URLs used instead); the pending toggle screenshot is missing, which is the one screen the reader must recognise.
- Fix needed: correct prerequisite to Dokploy v0.31.0+, recommend v0.31.3 or later, fix the security/version history, add the toggle screenshot, move FAQ last with 6 items, convert absolute URLs to internal links.

### ai-docker-deploy-skill (backlog #293)
- Verdict: refresh
- Priority: medium
- Checked: claims spot-checked, none load-bearing found wrong. Docker/Caddy workflow is generic and conservative (pin tags, validation step, backup-before-destroy notice present). The OpenClaw curl install one-liner and skill paths (~/.claude/skills/, .opencode/skills/) unverified live in this audit.
- Wrong/outdated: none proven. First-person claims ("deployed dozens of apps", "30 seconds") are unverifiable experience, not sourced.
- Missing: no FAQ H2 at all (one accordion holding several Q&A at the very end); no tested-on block (VPS specs, Docker/Caddy versions, date) for a hands-on server guide; only 2 inline images.
- Fix needed: add tested-on block with versions/date, convert the closing accordion into a last-H2 FAQ with 6-8 items, label first-person speed claims as anecdote or drop them.

### arcane-docker-install (backlog #294)
- Verdict: refresh
- Priority: medium
- Checked: GitHub API latest release for getarcaneapp/arcane (checked 2026-12-11): v3.3.1 published 2026-12-11. Container package listing shows v2.17.3 exists on the v2 line the article pins (ghcr.io/getarcaneapp/manager:v2).
- Wrong/outdated: "A v3 beta exists on Docker Hub, stay on v2 tags" (Oct 2026) is outdated now that v3.3.1 is a current release; the guide never tells readers v2 is now the old line. The :v2 floating pin advice is otherwise still coherent.
- Missing: no FAQ as last H2 (troubleshooting accordions instead, ends with Related articles); only 1 inline image for a UI-heavy install guide; no tested-on block beyond the "updated 2026-10-26 for Arcane 2.17" line.
- Fix needed: state the v2-vs-v3 situation explicitly with check date, add tested-on block (Arcane version, Docker version, OS), last-H2 FAQ, and verify-step screenshots.

### arcane-vs-dockhand (backlog #295)
- Verdict: refresh
- Priority: medium
- Checked: dockhand.pro pricing and license page (checked 2026-12-11): SMB $499/host/yr, Enterprise $1,499/host/yr, BSL 1.1, matches article. GitHub API latest releases (checked 2026-12-11): Arcane v3.3.1 (2026-12-11), Dockhand v1.0.61 (2026-12-10). Article pins Arcane v2.17.1 / Dockhand v1.0.55 with 8,082 vs 6,881 stars and 110 vs 42 releases, all dated 2026-10-26.
- Wrong/outdated: every latest-version, release-count and star figure in the comparison table is superseded within seven weeks; Arcane has also moved a major version (v3), which can change feature parity claims (Podman, Swarm, telemetry rows). The Feb 2026 performance impressions are honestly dated.
- Missing: no FAQ at all; no inline visuals beyond cover/comparison cards (mech says 2 images).
- Fix needed: decide v2-vs-v3 scope, re-pull stars/releases/latest versions with a new check date, add FAQ last. Title year 2026 stays legitimate only if re-checked in 2026.

### best-tech-gadgets-2027 (backlog #296)
- Verdict: wrong-facts
- Priority: high
- Checked: DJI official Neo 2 announcement (dji.com/media-center, 2025-11-13): Neo 2 is the successor to the 2024 Neo. JBL official Flip 6 vs Flip 7 comparison (jbl.com/stories, checked 2026-12-11): Flip 7 is the current model superseding Flip 6. Article prices were checked on Amazon Oct 24-26, 2026 per its own note.
- Wrong/outdated: the list presents DJI Neo (Oct 2026) as the self-flying drone pick eleven months after Neo 2 launched, and JBL Flip 6 as the default speaker after Flip 7 superseded it. Bambu Lab P1S rating claims (4.3 stars, 900+ ratings) are unverified in article and stale-prone. Meta title claims "Best Tech Gadgets 2027" though checks were Oct 2026.
- Missing: no inline visuals (0; AmazonProduct cards only); FAQ has 5 items and is not last ("Bottom line" follows); title 70ch, meta 61ch; one em dash in prose.
- Fix needed: replace Neo with Neo 2 and Flip 6 with Flip 7 (or label them budget picks with successor note), re-check prices/ratings with date, fix meta year claim, move FAQ last with 6 items.

### dockhand-docker-install (backlog #297)
- Verdict: minor
- Priority: low
- Checked: dockhand.pro and its license page (checked 2026-12-11): BSL 1.1, SMB $499/host/yr, Enterprise $1,499/host/yr, homelab/personal free, matches article's corrected license section. GitHub API latest Dockhand release (checked 2026-12-11): v1.0.61 (2026-12-10); article pins v1.0.55 (Oct 2026) in every compose block.
- Wrong/outdated: pinned versions are six releases behind but correctly date-stamped ("Updated 2026-10-26 for Dockhand v1.0.55 and Hawser v0.2.52"), so this is staleness, not falsehood. Hawser v0.2.52 unverified live.
- Missing: no FAQ as last H2 (7 troubleshooting accordions instead; ends with Related articles); only 1 inline image; no tested-on block with OS/Docker version.
- Fix needed: bump pinned tags to a current v1.0.x with check date, add last-H2 FAQ and tested-on block.

### fluidvoice-mac-dictation (backlog #298)
- Verdict: minor
- Priority: low
- Checked: GitHub API for altic-dev/FluidVoice (checked 2026-12-11): 13,543 stars, GPL-3.0, actively pushed. Article's "12,400+ stars" (Oct 2026) remains true as a floor. A separate altic-dev/FluidVoice-Desktop repo exists for Windows/Linux.
- Wrong/outdated: none proven. "350,000+ downloads" is unverified in the article (no source given); Windows install path ("grab it from fluidvoice.com") sits awkwardly beside the separate Desktop repo and needs a date-stamped check.
- Missing: no FAQ H2 (2 accordions scattered mid-article); no tested-on block (macOS version, app version, date) despite hands-on setup steps. The two SVG diagrams (architecture, cost) are good coverage.
- Fix needed: date-stamp star/download numbers with source, clarify Windows repo vs website download, add tested-on block and last-H2 FAQ.

### smart-tv-custom-home-screen-remove-ads (backlog #299)
- Verdict: refresh
- Priority: medium
- Checked: Gathin23/cleanyourtv GitHub repo and PROMPT.md (checked 2026-12-11): exists, renamed from tv-vibehack, paste-prompt-into-coding-agent flow matches article. Repo README reports 59K stars by 2026-11-20.
- Wrong/outdated: star table (cleanyourtv 36.7k, aerial-tv 5.6k, free-my-tv 4.7k, etc.) was a snapshot from 2026-10-26 and is already badly stale for cleanyourtv (59K a month later); other repos (dumbtv, Tigris, CleanFrame, tv-detox) unverified in this audit, their GitHub pages settle current stars/status.
- Missing: 0 internal links and no FAQ H2 (4 accordions after the last section with no heading); title 76ch, description 149ch. Safety coverage is good (stock-launcher boot-loop warning, restore-first advice). 12 inline screenshots is the strongest visual coverage in this shard.
- Fix needed: date-stamp the star table as of-when or drop star counts, add last-H2 FAQ, add internal links (Android TV/ADB guides), shorten title/description.

### youtube-promotions-subscribers (backlog #300)
- Verdict: wrong-facts
- Priority: high
- Checked: Google support "Create and manage promotions on YouTube" (support.google.com/youtube/answer/16869935, checked 2026-12-11): public/unlisted, at least 10 seconds, labelled ads, matches article. BNR archive for 2026-10-26 (checked 2026-12-11): USD/RON 4.7745 on Oct 26 (4.7770 was Oct 23); article uses 4.777 "today's rate", a negligible difference that does not change the ~$98 total.
- Wrong/outdated: the caveat "Subscribers and watch time earned through Promote do not count toward YouTube Partner Program eligibility" is at minimum oversimplified against Google's own Promote documentation, which states follow-on views from Audience Growth promotions count toward YPP eligibility (support.google.com/youtube/answer/12199105 "Get started with YouTube Promote", checked 2026-12-11). The subscriber/watch-time split needs re-verification against that page before advising readers. Three em dashes in the goals list plus an em dash as a table cell (should be n/a).
- Missing: no FAQ as last H2 (one mid-article accordion, ends with Related articles); thin at 1,569 words for a data-led claim; only 3 internal links, all off-topic embed articles; title 77ch, meta 61ch.
- Fix needed: correct/qualify the YPP caveat against the official Promote page with check date, remove em dashes, add last-H2 FAQ, shorten title/meta.

## Counts
- ok: 0
- minor: 7 (best-mac-mini-for-openclaw, best-mini-pc-plex-jellyfin, best-rack-mount-ups-homelab, cloudreve-docker-setup, create-your-own-ai-agent, dockhand-docker-install, fluidvoice-mac-dictation)
- refresh: 5 (clawdbot-setup-guide, ai-docker-deploy-skill, arcane-docker-install, arcane-vs-dockhand, smart-tv-custom-home-screen-remove-ads)
- wrong-facts: 3 (dokploy-update-docker-compose, best-tech-gadgets-2027, youtube-promotions-subscribers)
- retire-candidate: 0
- Total: 15

### Shard 21 findings

# Shard 21 findings (audit date 2026-12-11)

### openclaw-alternatives (backlog #301)
- Verdict: refresh
- Priority: medium
- Checked: Table explicitly dated "verified against GitHub API on October 27, 2026" (NanoClaw 31,024 stars, OpenClaw 257k). Live GitHub API 2026-12-11: openclaw/openclaw 396,011 stars, latest v2026.12.8 (2026-12-10); nanocoai/nanoclaw 31,255 stars, latest v2026.11.0 (2026-11-20). Dated figures were accurate when taken, now materially stale.
- Wrong/outdated: Star counts and "last release" dates (e.g. OpenClaw 257k, Hermes Agent 257k column, ZeroClaw release 2026-10-18) superseded within 6 weeks; ZeroClaw latest is now v0.9.0 (2026-11-12, GitHub API). OpenFang correctly flagged dormant, good.
- Missing: No FAQ section (single accordion group at end, not 6-8 items as last H2); no inline images/SVGs; no tested-on block near top despite "I've looked at all ten in depth" first-person claim.
- Fix needed: Re-pull stars/releases with new date, add tested block, FAQ as last H2 with 6-8 items, 1-2 architecture/comparison SVGs.

### portainer-alternatives (backlog #302)
- Verdict: minor
- Priority: low
- Checked: Portainer pricing vs official portainer.io/pricing and docs.portainer.io 2026-12-11: Home & Student $155/yr, Starter from $1,045/yr confirmed. Article has "How this update was tested (October 2026)" block, 9 inline images, 7 FAQ items.
- Wrong/outdated: none found on load-bearing pricing. Repo star/release figures (e.g. Sencho 497 stars, v0.98.1 on 2026-10-27; Arcane v2.17.1) are dated in text, will drift; recheck on next touch.
- Missing: FAQ is not last H2 (Verdict and Related articles follow it, per AGENTS.md FAQ-last rule).
- Fix needed: Move FAQ to last H2; refresh dated star/release figures when touched.

### usulnet-docker-install (backlog #303)
- Verdict: refresh
- Priority: medium
- Checked: GitHub fran-olivares/usulnet releases 2026-12-11: v26.5.2 is still latest (2026-05-21), AGPL-3.0-or-later, one AGPL build all features (v26.5.0/v26.5.1 moved 11 Business modules in). Article's licensing section matches, including honest caveat that usulnet.com/pricing still sells gated features. $499/host/yr in comparison table is the Dockhand column, not UsulNet. Good stall warning (no commits since May 2026).
- Wrong/outdated: none found on version/license. Project still stalled as of audit date, which article already states.
- Missing: No FAQ section (0 FAQ items; troubleshooting accordions exist but are not a last-H2 FAQ); no tested-on block near top (honest "I have not tested every feature" caveat appears mid-article instead).
- Fix needed: Add tested/status block near top, add FAQ last H2 (6-8 items: stall risk, pinning, AGPL obligations, rollback/migrate-down); consider retire-candidate flag for owner if still stalled at next review, but article currently warns correctly so not retiring now.

### best-opensource-models-for-openclaw (backlog #304)
- Verdict: minor
- Priority: low
- Checked: Z.AI official pricing docs (docs.z.ai/guides/overview/pricing.md, fetched 2026-12-11): GLM-5.3 and GLM-5.4 both $1.40/$4.40 per M input/output, cached $0.26; GLM-5.3-Flash $0.15/$0.50, cached $0.03. Matches article tables exactly. MiniMax official pricing (platform.minimax.io/docs/pricing/overview, 2026-12-11): M4 $0.80/$3.10 cache $0.05, M3.1-Flash $0.15/$0.60 cache $0.015. Matches.
- Wrong/outdated: none found on pricing. Monthly cost estimates ($20-45 combo etc.) are presented as estimates, acceptable.
- Missing: No FAQ section as last H2 (single accordion group only); no tested-on block near top (has "What I run" anecdote mid-article); subscription-ban risk section presents ToS/suspension claims without a dated source citation, label as vendor-policy risk with source.
- Fix needed: Add FAQ last H2 (6-8 items), add tested block (OpenClaw version, date, providers tested), cite Anthropic/Google policy pages for ban claims or soften to "reported".

### duckduckgo-openclaw-search (backlog #305)
- Verdict: minor
- Priority: low
- Checked: Official OpenClaw docs (docs.openclaw.ai/tools/duckduckgo-search, 2026-12-11): DuckDuckGo is a key-free web_search provider classified "experimental, unofficial", HTML-scraping based. Article line 52 states this correctly, but title/description/intro call it "the official plugin" (description: "with the official plugin", H2 "DuckDuckGo is now an official OpenClaw plugin", PR #52629, package @openclaw/duckduckgo-plugin, versioned 2026.10.8 as of 2026-10-27).
- Wrong/outdated: "Official plugin" wording contradicts the docs' "unofficial integration" classification the article itself quotes; current OpenClaw latest is v2026.12.8 (2026-12-10, GitHub API), so the 2026.10.8 package version cited is dated.
- Missing: FAQ exists as last H2 "Frequently asked questions" with 5 items (mechanical noFAQ flag is a false positive on heading name), but 5 is below the 6-8 standard. No tested-on block.
- Fix needed: Reword to "OpenClaw-bundled, experimental/unofficial DuckDuckGo provider" in description and H2, update plugin version, add 1-3 FAQ items, add tested block.

### opencode-vs-pi-agent (backlog #306)
- Verdict: minor
- Priority: low
- Checked: GitHub releases 2026-12-11: OpenCode latest v2.5.0 (2026-12-09), Pi latest 1.9.0 (2026-12-09); OpenCode 2.0 (Oct 2026, shared daemon) and Pi 1.0 + Pi Durable @earendil-works/pi-durable 1.0.0 (2026-10-01) confirmed real. Article (lastmod 2026-12-04) frames comparison as "OpenCode 2 vs Pi 1.0".
- Wrong/outdated: Version framing already 2 minor releases (OpenCode) and 9 minor releases (Pi) behind at audit date; install/feature claims may have moved in 2.1-2.5 / 1.1-1.9. Not load-bearing wrong, commands still target 2.x/1.x lines.
- Missing: No inline images; FAQ is 5 accordion items scattered/not last H2; title 64 chars (over limit); no tested-on block near top despite "Models I run" section.
- Fix needed: Retitle to 2.x vs 1.x (or update to 2.5/1.9 with re-check date), shorten title, add FAQ last H2 6-8 items, add 1 diagram (daemon vs harness), add tested block with exact versions/OS/date.

### nanobot-setup-guide (backlog #307)
- Verdict: refresh
- Priority: medium
- Checked: GitHub API 2026-12-11: HKUDS/nanobot 50,697 stars, latest v0.5.0 (2026-12-07); v0.4.2 (2026-11-21) retired standalone `nanobot serve` API server and /v1 endpoints, and warns legacy OpenAI apiType/api_type config must migrate to `api` field. Article (lastmod 2026-12-04) is a "v0.4.0" guide (description: "Nanobot v0.4 setup guide"). GLM-5.3 $1.40/$4.40 and MiniMax M3.1-Flash $0.15/$0.60 pricing verified vs official docs 2026-12-11, matches.
- Wrong/outdated: Guide version superseded 3 days after lastmod (v0.5.0, 2026-12-07); a reader cloning main today gets v0.5 config/install paths, not the v0.4.0 paths documented. Serve-endpoint retirement in v0.4.2 is not mentioned.
- Missing: No FAQ as last H2 (8 accordion troubleshooting items spread through body); no inline images/SVGs; no tested-on block near top.
- Fix needed: Re-verify install/config against v0.5.0, note v0.4.2 serve retirement and apiType migration, add tested block (version/OS/date), consolidate accordions into FAQ last H2, add 1-2 WebUI screenshots or SVG flow.

### zeroclaw-setup-guide (backlog #308)
- Verdict: wrong-facts
- Priority: high
- Checked: GitHub API 2026-12-11: zeroclaw-labs/zeroclaw 33,746 stars, latest release v0.9.0 published 2026-11-12; v0.8.7 (2026-10-27) is last 0.8.x. Article (lastmod 2026-12-04) presents v0.8 as current ("What's new in ZeroClaw v0.8 (October 2026)", meta "ZeroClaw Setup Guide (v0.8)"). MiniMax M4/M3.1-Flash and GLM-5.3/5.4 pricing in tables verified correct vs platform.minimax.io and docs.z.ai 2026-12-11.
- Wrong/outdated: "v0.8 / v0.8.7 is current" was already false at lastmod: v0.9.0 shipped 2026-11-12, three weeks before the 2026-12-04 update. Any v0.9 config/install changes are missing.
- Missing: No FAQ section (single accordion group); no tested-on block near top.
- Fix needed: Re-check against v0.9.0 release notes, update version framing/config diffs, add tested block and FAQ last H2 before keeping the 2026-12-04 lastmod.

### best-das-enclosure-homelab (backlog #309)
- Verdict: minor
- Priority: low
- Checked: TerraMaster D4-320 official store/product page and B&H listing 2026-12-11: 4-bay USB 3.2 Gen 2 10Gbps, no hardware RAID, $189.99 at B&H. Matches article's $189.99 headline pick, 10Gbps and JBOD/software-RAID guidance. FAQ is last H2 with 6 items.
- Wrong/outdated: none found on headline specs/price. Note newer listings support 32TB/drive (128TB total) vs older 22TB guides; article should state capacity cap it relies on if it cites one.
- Missing: No inline images (product photos would help a buying guide); title 46 chars (short, flagged); no tested-on/dated-check block near top for prices/specs.
- Fix needed: Add dated price/spec check line, 1-2 product/spec visuals, confirm max-drive-size claim against current terra-master.com listing.

### best-mac-mini-dock (backlog #310)
- Verdict: minor
- Priority: low
- Checked: Vendor listings 2026-12-11: UGREEN Mac mini dock with NVMe listed $59.99 (us.ugreen.com, list $89.99; DisplayPort variant $56.99-$63.99), iVANKY FusionDock 3 13-in-1 $59.99 (ivanky.com, was $129). Article headline UGREEN Revodok $54.99 was a sale price, now $5 above article at official store.
- Wrong/outdated: Headline prices drifted since 2026-10-30 (UGREEN $54.99 -> $59.99 official). Sale-price volatility, not a fabricated price.
- Missing: FAQ has 5 items (below 6-8); title 65 chars (over limit); no inline images; only 3 internal links (thin for this cluster); no dated-check block.
- Fix needed: Refresh prices with dated-check line or drop exact prices to ranges, extend FAQ to 6-8, shorten title, add product photos, add internal links to NVMe/SSD and Mac mini guides.

### best-mini-pc-opnsense (backlog #311)
- Verdict: minor
- Priority: low
- Checked: Beelink official store 2026-12-11: EQ14 N150 16GB/500GB $389 list (article $369 is sale/third-party pricing, plausible). Protectli official US site 2026-12-11: Vault FW4C starts at $319 (article says $299 direct / $369 Amazon). Core advice (Intel i226-V igc support, ZFS installer, PowerD) is standard and current.
- Wrong/outdated: FW4C direct price $299 -> $319 at protectli.com (+$20) since publication; EQ14 $369 is below current $389 list. Minor drift, both directional prices still roughly right.
- Missing: FAQ 5 items only; no inline images; only 4 internal links; year-in-title is fine (published/checked Oct 2026) but needs re-check date if prices refreshed.
- Fix needed: Update FW4C/EQ14 prices with dated check, add 6th+ FAQ item, add product/console visuals, strengthen internal links (OPNsense setup, Proxmox firewall guide).

### best-openclaw-dashboards (backlog #312)
- Verdict: minor
- Priority: low
- Checked: GitHub API 2026-12-11 spot-checks: crshdn/mission-control 2,164 stars latest v2.5.1 (article 2,155, v2.5.1, correct); grp06/openclaw-studio 2,039 stars (article 2,033). Article's archived/stalled-repo warnings (abhi1693/openclaw-mission-control archived 2026-08-06, Clawtrol abandoned) are a completeness strength.
- Wrong/outdated: none found on spot-checked star counts (small drift, dated table). Unverified-repo entries are honestly labelled "not independently verified" in text.
- Missing: No inline images (dashboard screenshots are exactly what readers must recognize here); FAQ is one accordion group, not a 6-8 item last-H2 FAQ; no tested-on block near top.
- Fix needed: Add dated screenshots of Control UI + top 2-3 dashboards, add FAQ last H2, add tested block or remove implied first-hand testing.

### best-travel-router-wireguard-tailscale (backlog #313)
- Verdict: minor
- Priority: low
- Checked: GL.iNet official US store 2026-12-11: Beryl AX GL-MT3000 $98.99, Slate 7 GL-BE3600 $159.99. Matches article headline prices ($98.99 / $159) exactly. Captive-portal/MTU/subnet-collision advice is standard and current.
- Wrong/outdated: none found on headline prices.
- Missing: FAQ 5 items only; title 64 chars and meta_title 61 chars (both over limits); no inline images; no dated-check block.
- Fix needed: Shorten title/meta, extend FAQ to 6-8, add 1-2 visuals (router ports/app screen), add dated price-check line.

### best-zigbee-coordinator-home-assistant (backlog #314)
- Verdict: minor
- Priority: low
- Checked: SONOFF official product page 2026-12-11: Dongle Plus MG24 EFR32MG24 $35.90 regular / $28.70 sale (article $35.90 correct). SMLIGHT official SLZB-06U page: CC2652P Ethernet/Wi-Fi/USB-C/PoE coordinator, current reseller pricing ~$70-75 (article ~$72 correct). Note SLZB-06U is CC2652P, not MG24; article's chipset section should be checked it does not imply otherwise (separate SLZB-06Mg24U exists).
- Wrong/outdated: none found on headline prices/chipsets spot-checked.
- Missing: FAQ 5 items only; no inline images (adapter/antenna and HA pairing screens would help); only 4 internal links; no dated-check block.
- Fix needed: Extend FAQ to 6-8, add visuals, add dated price-check, verify SLZB-06U chipset wording, add internal links (Zigbee2MQTT setup, Thread border router, HA hardware).

### pinchtab-browser-ai-agents (backlog #315)
- Verdict: minor
- Priority: low
- Checked: GitHub API 2026-12-11: pinchtab/pinchtab 10,647 stars (article context ~10.6k era correct), latest release still v0.15.2 (2026-08-26), 37 releases. Article's v0.15.2 framing remains current at audit date. FAQ is last H2.
- Wrong/outdated: Binary size claim "~30MB Go binary" (description/intro) is unverified against current release assets in this audit; a third-party skill listing describes ~12MB. Mark unverified, settle from GitHub release asset sizes.
- Missing: FAQ 5 items only; no inline images/SVG architecture diagram; no tested-on block near top (version pin v0.15.2 is stated mid-article).
- Fix needed: Verify binary size from v0.15.2 release assets and correct if needed, extend FAQ to 6-8, add tested block (v0.15.2, OS, date, Docker vs binary), add 1 architecture SVG.

### Shard 22 findings

# Shard 22 audit findings (checked 2026-12-11)

### fish-shell-macos-setup (backlog #316)
- Verdict: refresh
- Priority: medium
- Checked: Fish latest tag is 4.9.3 (github.com/fish-shell/fish-shell tags via git ls-remote, 2026-12-11); article's "4.9.x, Homebrew formula checked October 2026" and "4.6.0 through 4.9.3, March to September 2026" section are consistent with that. Homebrew install / /etc/shells / default-shell steps spot-checked, no command found wrong.
- Wrong/outdated: none found. Year 2026 in title and meta is legitimate (re-checked Oct 2026, lastmod 2026-10-31).
- Missing: No FAQ section at all (0 items, standard requires FAQ as last H2 with 6-8 items); no formal tested-on block (tool/version/OS/date) near top, only an inline "checked October 2026" phrase; no inline screenshots (acceptable for terminal prose, one Ghostty/fish_config shot would help).
- Fix needed: Add tested-on block (Fish 4.9.3, macOS version, date) and a 6-8 item FAQ as last H2; keep 2026 year.

### picoclaw-setup-guide (backlog #317)
- Verdict: minor
- Priority: low
- Checked: PicoClaw v0.3.1 is still the latest release tag (github.com/sipeed/picoclaw releases/tags, 2026-12-11; v0.3.1 dated Jun 30, 2026), matching the guide's pinned version. GLM-5.3 (shipped Aug 2026 per z.ai blog) and MiniMax M4 (shipped Dec 3, 2026, github.com/MiniMax-AI/MiniMax-M4) verified live 2026-12-11; article itself correctly notes GLM-5.4 (Coding Plan Nov 23, Model API Dec 2, 2026) and keeps GLM-5.3 for open weights, and notes M4 weights pending. Retired MiniMax-M2.5 / glm-4.7 migration notice is in place.
- Wrong/outdated: none load-bearing found.
- Missing: FAQ has 10 items (standard is 6-8, trim or merge two); no formal tested-on block despite hands-on scope; otherwise complete (prereqs, verify, troubleshooting, systemd hardening, 2 SVG diagrams).
- Fix needed: Trim FAQ to 8 items; add tested-on block (PicoClaw v0.3.1, Go version, OS/date tested).

### fish-shell-starship-prompt (backlog #318)
- Verdict: refresh
- Priority: medium
- Checked: Starship tags via git ls-remote (2026-12-11): v1.27.0 exists, but v1.28.0 is now the latest tag. Fish 4.9.3 latest confirmed as above. Install methods (brew/apt/cargo), `starship init fish`, preset and starship.toml sections spot-checked against starship.rs docs, no wrong command found.
- Wrong/outdated: Article pins "Updated for Starship v1.27.0, October 2026" and tells readers to upgrade to v1.27.0 or later ("you should see v1.27.0 or later"); latest is v1.28.0 (github.com/starship/starship tags, 2026-12-11). Minor staleness, advice still safe.
- Missing: No FAQ; no inline images (a prompt screenshot would directly help a prompt-setup guide); no tested-on block.
- Fix needed: Bump version note to v1.28.0, add tested-on block and 6-8 item FAQ as last H2, add one prompt screenshot.

### fish-shell-vs-zsh (backlog #319)
- Verdict: refresh
- Priority: medium
- Checked: Fish 4.9.3 (Sep 2026) is latest fish-shell tag; Zsh 5.9.2 is latest zsh tag (github.com/zsh-users/zsh, both via git ls-remote 2026-12-11). Article's stated versions (Fish 4.9.3, Zsh 5.9.2 July 2026) match live tags. POSIX-incompatibility and plugin-ecosystem claims are accurate; 2 inline SVGs present.
- Wrong/outdated: none found. Year 2026 in title is legitimate (re-checked Nov 2026, lastmod 2026-11-01).
- Missing: No FAQ section; performance section gives hyperfine/memory commands but no dated measured numbers tied to a machine (acceptable as "run it yourself", but a tested-on line would strengthen it).
- Fix needed: Add 6-8 item FAQ as last H2; add tested-on block (Fish 4.9.3 / Zsh 5.9.2, OS, date).

### best-fish-shell-plugins (backlog #320)
- Verdict: refresh
- Priority: medium
- Checked: Fisher latest tag 4.4.8, Tide latest v6.2.1, nvm.fish and fzf.fish references checked against GitHub repos (git ls-remote, 2026-12-11). Fish 4.x baseline framing (Rust rewrite Feb 2025) correct. fdfind/batcat symlink workaround and Fisher install commands spot-checked, no wrong command found.
- Wrong/outdated: none load-bearing found in spot-checks; individual plugin star/activity claims are unverified in article (no dated check stated).
- Missing: No FAQ; no inline images; no tested-on block (Fish version/OS/date).
- Fix needed: Add tested-on block, 6-8 item FAQ as last H2; date-stamp any star counts or drop them.

### best-open-source-grok-bot-alternatives (backlog #321)
- Verdict: refresh
- Priority: medium
- Checked: Grok Bot launched Aug 11, 2026 and Cursor plan inclusion verified (x.ai news, cursor.com/pricing, checked 2026-12-11): Cursor Pro $20, Pro+ $60, Ultra $200, Teams Standard $40/user match the article table. However xAI added The X Subscription on Oct 12, 2026 (grok.com/news/x-subscription): Premium $30/month is the cheapest plan including Grok Bot there, Super $100, Ultra $200, Plus $8 without Bot; Cursor Teams Premium ($120/user) is also missing from the table.
- Wrong/outdated: Cost section incomplete as of its Nov 27 rewrite: omits X Subscription tiers and Teams Premium (sources above). Star counts in the comparison table (e.g. Hermes 266.5k, OpenClaw 392.8k, OpenHuman 42.2k) are unverified in article and volatile; treat as unverified, dated source needed.
- Missing: FAQ is not the last H2 ("Final thoughts" follows it); title is 45ch per mechanical flags (short); no tested-on/date-checked note for the 10 projects.
- Fix needed: Add X Subscription + Teams Premium to cost table, move FAQ last, lengthen/dated-check the title and star counts or remove star counts.

### best-terminal-multiplexers (backlog #322)
- Verdict: minor
- Priority: low
- Checked: Zellij v0.46.1 is latest tag and Herdr v0.9.5 is latest tag (git ls-remote, 2026-12-11), matching article. tmux latest is now 3.8a (released Dec 9, 2026, github.com/tmux/tmux/releases), so "tmux 3.8 stable" is one patch release behind. FAQ (6 items) is last H2; 7 inline images present.
- Wrong/outdated: Title says "(2027)" and description says "in 2027" but article was checked Dec 2026 (stars labelled "Dec 2026", lastmod 2026-12-07); year-ahead violates the year-in-title-only-when-checked-that-year rule. tmux 3.8 superseded by 3.8a on 2026-12-09 (minor).
- Missing: none notable besides above.
- Fix needed: Change 2027 to 2026 in title/meta/description (or re-check in 2027); bump tmux to 3.8a.

### fish-shell-history-persistence (backlog #323)
- Verdict: minor
- Priority: low
- Checked: Fish 4.9.3 latest tag verified (git ls-remote, 2026-12-11); article's fish 4.9.3 (2026-09-08) dating is consistent. History file location, `history search/merge/clear`, private mode (`fish -P`, `fish_private_mode`), and `fish_should_add_to_history` claims spot-checked against fish docs behavior, no wrong command found.
- Wrong/outdated: Atuin version "v18.24.5 and is actively maintained" is stale: latest Atuin tag is v18.27.0 (github.com/atuinsh/atuin via git ls-remote, 2026-12-11). Non-load-bearing.
- Missing: FAQ (6 items, good) is not last, "Related guides" follows it; no inline images (low need for terminal guide); no tested-on block.
- Fix needed: Move FAQ to last H2, update Atuin version mention, add tested-on line.

### nanoclaw-deploy-guide (backlog #324)
- Verdict: minor
- Priority: medium
- Checked: Upstream repo is now nanocoai/nanoclaw; latest stable is NanoClaw 2026.11.0 and v1-to-v2 architecture (per-session Docker containers, central DB + per-session DB, channels as skills) confirmed at github.com/nanocoai/nanoclaw (releases and docs/v1-to-v2-changes.md, 2026-12-11). Article's container-isolation, OneCLI vault, WhatsApp-default-channel and Docker-only-runtime claims match that. FAQ is a single Accordion block at the end containing 6+ bold Q&As (mechanical "FAQcount1" understates it).
- Wrong/outdated: Version naming is generic "v2" while upstream now versions by date (2026.11.0 stable, 2026.10.1-rc in flight); not wrong, but readers cannot tell which release the guide was checked against. No tested-on block states the checked release/date.
- Missing: No inline visuals (a message-lifecycle/container diagram like PicoClaw's topology SVG would help); no tested-on block.
- Fix needed: State checked upstream release (2026.11.x) and date near top; convert FAQ accordion to standard 6-8 item FAQ H2 or keep but label clearly; add one architecture SVG.

### nullclaw-deploy-guide (backlog #325)
- Verdict: refresh
- Priority: medium
- Checked: Latest stable tag is v2026.5.29 (github.com/nullclaw/nullclaw via git ls-remote, 2026-12-11), matching article's pinned tag. Zig 0.16.0 requirement matches upstream docs (github.com/nullclaw/nullclaw/docs/en/installation.md: "use Zig 0.16.0", 2026-12-11), even though Zig latest is now 0.17.1 (ziglang.org/download); article correctly pins 0.16.0, its tarball URL zig-linux-x86_64-0.16.0.tar.xz is valid.
- Wrong/outdated: none proven wrong, but headline numbers (~8,200 stars, 5,300+ tests, 50+ providers, 19 channels, "978 KB / 1 MB binary", "boots in under 2 ms") are unverified in article with no dated check; article itself flags the 678 KB figure as hand-built vs ~4 MB official binaries.
- Missing: No FAQ H2 (answers exist as one mid-article Accordion before the comparison section, not last); no inline images; no tested-on block (NullClaw tag/Zig/OS/date).
- Fix needed: Promote FAQ to last H2 with 6-8 items, add tested-on block, date-stamp or drop unverified counts, add one gateway/channel SVG.

### nvm-fish-shell (backlog #326)
- Verdict: wrong-facts
- Priority: high
- Checked: nvm.fish releases page (github.com/jorgebucaran/nvm.fish/releases, read 2026-12-11): 3.0.0 released Nov 30 and 3.1.0 released Dec 3, 2026 are the latest; 3.0.0 fixed `.nvmrc` files with spaces or Windows line endings, added `nvm deactivate`, and changed status output/exit codes. Node 26 "Lithium" as current LTS verified (nodejs.org/about/previous-releases and Dec 9, 2026 security releases, v26.15.0 Latest LTS, checked 2026-12-11), so the Node version advice itself is fine.
- Wrong/outdated: Article (lastmod 2026-11-04) states "latest tagged release is 2.2.17 (2025-02-07)", "low-maintenance", and pins `fisher install jorgebucaran/nvm.fish@2.2.17`; line ~225 claims `.nvmrc` parsing is strict and "`22 # my project` will fail" and files with spaces fail. All superseded: 3.0.0/3.1.0 (Nov 30 / Dec 3, 2026) fix exactly the spaces/CRLF `.nvmrc` cases and tmux/VS Code subshell switching. Comparison table versions for nvm.fish (2.2.17) likewise stale.
- Missing: No FAQ; no inline images; no tested-on block.
- Fix needed: Update to nvm.fish 3.1.0 (install pin, version table, .nvmrc parsing section, exit-code/stderr behavior), add FAQ + tested-on block.

### best-free-dictation-apps (backlog #327)
- Verdict: wrong-facts
- Priority: high
- Checked: Wispr Flow Pro $15/month and Superwhisper Pro $84.99/year verified at official pricing (docs.wisprflow.ai, superwhisper.com, 2026-12-11), matching article intro. Handy verified free/MIT/offline (github.com/cjpais/Handy, 2026-12-11). VoiceInk vendor page read directly (voice-ink.com, 2026-12-11): title "Offline Speech-to-Text for Windows & macOS", pricing Free 15 live dictations/day, Pro $89/year, Lifetime $179 once, platforms Windows 10/11 and macOS.
- Wrong/outdated: Article lists VoiceInk as "Mac only" / "macOS 14.4+ on Apple silicon" and "Prebuilt binaries cost $29-69 one-time"; vendor now ships Windows + macOS with Pro $89/year or $179 lifetime (voice-ink.com, 2026-12-11). Also title says "10 Best" while description says "9 best free dictation apps"; description is 141ch.
- Missing: No FAQ H2 (mechanical count 1); last H2 "What should you know about final verdict?" reads like editing leakage, rename to "Final verdict"; no tested-on note (app versions/OS tested).
- Fix needed: Correct VoiceInk platform/pricing/limits from vendor page, reconcile 9 vs 10 count, add FAQ as last H2, rename closing heading.

### best-nas-for-plex (backlog #328)
- Verdict: wrong-facts
- Priority: high
- Checked: UGREEN DXP4800 Plus specs confirmed (Pentium Gold 8505, 4 bays, 2x M.2, 10GbE+2.5GbE) but official US price is $619.99 sale / $729.99 list diskless (ai.ugreen.com product page, 2026-12-11), not the article's $656.99/$657 (Amazon-dated Nov 5, now stale). DS225+ transcoding claim checked against Plex forum thread 931571 (forums.plex.tv, read 2026-12-11): Plex staff (ChuckPa, 2025-09-22) state Synology removed HW transcoding from 2025 x25+ products, "DSM 7 for the x25+ products does NOT support HW GPU access", Docker included, only an unofficial kernel module workaround exists.
- Wrong/outdated: Article repeatedly recommends the Synology DS225+ as "the cheapest Synology that still transcodes", "~1 (QSV) 4K transcode", "Plex hardware transcoding still works" (intro, table, section 3, Docker /dev/dri instructions). On stock DSM that is false for x25+ models; the J4125's UHD 600 exists in silicon but DSM does not expose it. DXP4800 Plus $657 price is stale vs official $619.99/$729.99. DS925+ "no iGPU" claim is correct.
- Missing: No inline images; description 135ch (short).
- Fix needed: Move DS225+ to the "can't transcode (stock)" section with the unofficial-module caveat, fix intro/table/FAQ/conclusion lines that call it a transcoder, re-date all prices against official/vendor pages.

### fish-shell-abbreviations-vs-aliases (backlog #329)
- Verdict: refresh
- Priority: medium
- Checked: Fish 4.9.3 latest tag verified (git ls-remote, 2026-12-11) supporting the fish 4.9 framing (abbr descriptions, `--command`, `--set-cursor`, regex abbrs). Core mechanism claims (abbr expands before execution, alias compiles to a `--wraps` function, abbrs do not expand in scripts) spot-checked against fish docs, no wrong claim found.
- Wrong/outdated: none found. Title carries no year (good); meta_title carries "2026 Update", acceptable at lastmod 2026-11-05.
- Missing: No FAQ H2 at all (5 answers exist as mid-article accordions; mechanical count comes from those); article ends with "My abbreviation setup" instead of FAQ; no inline images; no tested-on block.
- Fix needed: Add 6-8 item FAQ as last H2, add tested-on line (Fish 4.9.3, OS, date); visuals optional.

### fish-shell-autocomplete-suggestions (backlog #330)
- Verdict: minor
- Priority: low
- Checked: Fish 4.9.3 latest tag verified (git ls-remote, 2026-12-11). Autosuggestion ranking/accept keys, `complete --exclusive`/`-x` semantics, `fish_update_completions`, and custom completion file locations spot-checked against fish docs, no wrong command found. Year 2026 legitimate (lastmod 2026-11-05).
- Wrong/outdated: none found.
- Missing: FAQ is last H2 (good) but has only 5 items (standard 6-8); no inline images; no tested-on block.
- Fix needed: Add 1-2 FAQ items to reach 6-8; add tested-on line (Fish 4.9.3, OS, date).

Counts: ok 0, minor 5, refresh 7, wrong-facts 3, retire-candidate 0 (total 15).

### Shard 23 findings

# Shard 23 audit findings (checked 2026-12-11)

### fish-shell-functions-custom-commands (backlog #331)
- Verdict: minor
- Priority: low
- Checked: fish 4.9.3 is still the latest tag (`git ls-remote --tags fish-shell/fish-shell`, 2026-12-11); article's tested block ("Verified on fish 4.9.x, November 2026") and dated 4.6 to 4.9 changelog match the tag sequence 4.6.0 through 4.9.3; year in title is justified by the November 2026 re-check.
- Wrong/outdated: none found. 0 em/en dashes, 0 curly quotes in prose (mechanical scan).
- Missing: FAQ has only 4 items and is not the last H2 (a "Related guides" H2 follows it); standard is FAQ as last H2 with 6 to 8 items.
- Fix needed: expand FAQ to 6 to 8 items and move it after Related guides, or drop the Related guides H2.

### hex-dictation (backlog #332)
- Verdict: refresh
- Priority: medium
- Checked: repo `anomalyco/hex` exists, MIT license, created 2026-07-17, latest release v3.8.1 published 2026-12-11 (GitHub API, 2026-12-11); "team behind OpenCode" (Anomaly) and Rust/local claims corroborated by repo description "Local voice dictation for mac, windows and linux"; Wispr Flow Pro $15/month confirmed on wisprflow.ai/pricing (2026-12-11); FluidVoice $15/month framing consistent.
- Wrong/outdated: none proven wrong. Handy "~33k stars" and the ~731 MB recommended model size are unverified in this audit (Handy repo not located via GitHub search quickly); settle against the handy GitHub repo and Hex release notes.
- Missing: no tested block near the top (no version/OS/date tested for a hands-on install guide; post predates v3.8.x); FAQ exists (6 bold questions inside one Accordion) but is not the last H2 ("Final verdict" follows); only 1 inline image for an onboarding-heavy UI app (permissions/practice screens a reader must recognise are not shown); description is 141 chars (short but acceptable).
- Fix needed: add tested block (Hex version, OSes, date), move FAQ last, add 1 to 2 dated onboarding screenshots.

### openclaw-ollama-local-models (backlog #333)
- Verdict: refresh
- Priority: medium
- Checked: Ollama tags run to v0.40.22 (`git ls-remote --tags ollama/ollama`, 2026-12-11), consistent with "expect 0.40.x as of Nov 2026"; `qwen3.5`, `gemma4` and `gpt-oss` library pages return 200 on ollama.com (2026-12-11); Nanbeige4.2-3B tech report exists (arXiv:2607.22083, title verified 2026-12-11); OpenClaw current release is v2026.12.8 per docs.openclaw.ai/releases (Dec 2026), article targets v2026.11+ keys, correctly dated.
- Wrong/outdated: Nanbeige4.3-3B now appears in Ollama search (2026-12-11) while the article presents 4.2 as the current budget pick and says "Nanbeige4.5 is in training for late 2026": stale framing, not a false spec. "MLX is the default runtime on Apple Silicon since Ollama v0.40" and the "v0.32.0 deprecation warning on 2026-07-11" for qwen2.5-coder/llama3.3 are unverified in this audit; settle against Ollama release notes for v0.32.0 and v0.40.0.
- Missing: no tested block (no Ollama/OpenClaw version + OS + date tested near top); no `## FAQ` heading (10 bold questions in one Accordion at the end, more than the 6 to 8 standard); the 2 inline visuals are SVG diagrams (lines 75 and 637), so there is no screenshot of `ollama list` / OpenClaw `/status` output a reader must recognise; mechanical "noInlineImgs" flag is wrong about the SVGs.
- Fix needed: add tested block, add a real terminal screenshot, label or re-date the MLX/deprecation claims against Ollama release notes, update Nanbeige 4.2 to 4.3 note, trim FAQ to 8.

### openclaw-security-guide (backlog #334)
- Verdict: refresh
- Priority: medium
- Checked: CVE-2026-25253 exists (OpenCVE and SecurityWeek Feb 2026 coverage, found 2026-12-11); Node.js targets exist (nodejs.org/dist/index.json, 2026-12-11: v24.22.1 through v24.24.0 and v26.12.1 through v26.15.0 are published, so "24.22.1+ or 26.12.1+" is attainable); OpenClaw tags through v2026.9.9 in git plus docs/releases showing v2026.12.8 (Dec 2026).
- Wrong/outdated: version guidance is one cycle stale against its own rule: article recommends "current stable (v2026.11.1 as of November 2026)" and minimum v2026.8.1, but current stable on 2026-12-11 is v2026.12.8 (docs.openclaw.ai/releases); the CVSS figure 8.8 differs from OpenCVE's CVSS 4.0 score of 8.7 (scoring-version difference, worth one clarifying word). The 341-of-2,857 malicious-skills count and the 300+/153-per-wave advisory counts rest solely on the cited GitHub issue #16052 and release notes; not independently re-verified in this audit.
- Missing: no tested block stating the version the hardening steps were run against; no `## FAQ` heading (11 bold questions in one Accordion, over the 8 maximum); 0 inline images, so audit-label and `security audit --deep` output screens are undescribed visually for a security checklist readers must execute.
- Fix needed: bump "current stable" to v2026.12.8 with a December 2026 check date, add tested/verified block, add ## FAQ heading trimmed to 8, add one audit-output screenshot.

### fish-shell-syntax-highlighting (backlog #335)
- Verdict: refresh
- Priority: medium
- Checked: fish 4.8.1 tag exists (`git ls-remote`, 2026-12-11) and 4.9.3 remains latest, so the `fish_color_builtin`/`fish_color_function` (4.8.1+) and adaptive-theme (4.3.0+) version gates are plausible and internally consistent with two sibling posts in this shard; distro claims (Ubuntu 24.04 fish 3.7.0, 25.10 fish 4.0.6) match the install post in this shard.
- Wrong/outdated: none found.
- Missing: no explicit tested block (prerequisite line says "ideally 4.8.1 or later" but no version/OS/date tested); the 5 troubleshooting Accordions are not an FAQ and are not the last H2 ("Related guides" follows); year sits in meta_title ("Guide 2026") not the H1 title, and the post was last modified 2026-11-07 with no stated November re-check, so the meta year is weakly supported.
- Fix needed: add tested block with a real check date or remove 2026 from meta_title, convert/add a 6 to 8 item ## FAQ as last H2.

### fish-shell-themes-prompts (backlog #336)
- Verdict: refresh
- Priority: medium
- Checked: tested block present and dated ("Tested with Fish 4.9.3, Tide 6.2.1, Starship 1.27.0, Pure 4.19.2 (November 2026)"); git tags 2026-12-11 confirm Tide v6.2.1 and Pure v4.19.2 exist; Starship 61,290 stars on GitHub API (2026-12-11) supports "60k+ stars"; year in title justified by the November 2026 test block.
- Wrong/outdated: tested versions already superseded: Starship v1.28.0 and Pure v4.19.4 tags exist (2026-12-11), and the install step says "should be >= 1.27.0" (still satisfiable, so not wrong, just a month behind). Oh My Posh "23k+ stars" unverified in this audit.
- Missing: no FAQ at all (0 FAQ items; only troubleshooting Accordions); 1 inline image for a visual comparison of four prompts (Tide/Starship/Pure/Hydro side-by-side screenshot is the obvious reader need).
- Fix needed: add 6 to 8 item ## FAQ last, add prompt comparison screenshot, bump tested versions to Starship 1.28/Pure 4.19.4 on next touch.

### best-free-ai-meeting-notetakers (backlog #337)
- Verdict: minor
- Priority: low
- Checked: official pricing pages 2026-12-11: Fathom free plan includes unlimited recordings/transcripts (fathom.ai/pricing), paid Team from $15/mo; Granola Business $14/user/month with 30-day history on Basic (granola.ai/pricing); Circleback Pro $15/user/month, Free unlimited meetings (circleback.ai/pricing); Fireflies free 400 mins/team storage and Pro $10/seat annual (fireflies.ai/pricing); Otter Basic 300 transcription minutes/month corroborated by two Nov 2026 comparisons found via search.
- Wrong/outdated: Fathom paid price stated as "$16/user/month (annual)" in two places (intro and Fathom section) vs official Team $15/mo annual billing (was $19) on fathom.ai/pricing, 2026-12-11: off by $1 and mislabels the tier. tl;dv "Pro is $18/seat/month annually" is EUR 18/seat on tldv.io/pricing (structured data, 2026-12-11), currency unstated in article. The "85 to 95% accuracy band" claim is unverified in article (no source).
- Missing: FAQ has 6 questions but sits before a "What should you know about final verdict?" H2, so FAQ is not last; H1 title 65 chars and description 137 chars (both outside the usual limits); no tested/install verification block for the Meetily local install steps.
- Fix needed: correct Fathom to $15 Team annual (Business $25 annual), mark tl;dv price as EUR, source or soften the accuracy band, move FAQ last, shorten title/description.

### fish-shell-vs-bash-vs-zsh (backlog #338)
- Verdict: refresh
- Priority: medium
- Checked: fish latest stable 4.9.3 (`git ls-remote`, 2026-12-11) matches "4.9.3 (Sep 2026)"; Oh My Zsh 191,241 stars (GitHub API, 2026-12-11) supports "over 190,000"; Fisher 9,486 stars supports "about 9,500 as of November 2026"; Atuin article figure ~32,000 vs live 32,996 (2026-12-11) is close; plugins folder count 381 via GitHub API supports "roughly 370 plugins".
- Wrong/outdated: none proven wrong. Bash 5.3 (Jul 2025) and Zsh 5.9 still being latest stable are unverified in this audit (tag listing via git ls-remote was inconclusive for both mirrors); settle against gnu.org/software/bash and zsh.sourceforge.io releases pages.
- Missing: no FAQ at all; no tested block (comparison claims about startup feel are first-person impressions with no dated versions/OS stated near the top, though the November 2026 fish version is stated mid-article); title year 2026 is supported by the November 2026 stable-version check.
- Fix needed: add 6 to 8 item ## FAQ as last H2 and a short tested/dated block (fish/bash/zsh versions checked, OS, November 2026).

### install-fish-shell-ubuntu (backlog #339)
- Verdict: refresh
- Priority: medium
- Checked: fish 4.9.3 is still latest (`git ls-remote`, 2026-12-11), consistent with the PPA table (LTS releases 4.9.3, 25.10 gets 4.8.0); article honestly states the standalone-tarball layout is untested. Launchpad PPA page fetch returned no usable version data in this audit, so `ppa:fish-shell/release-4` and the "4.9.3-1 as of September 2026" build claims are unverified here; settle against launchpad.net/~fish-shell/+archive/ubuntu/release-stable.
- Wrong/outdated: none proven wrong. The PPA support list includes EOL series (20.04, 24.10, 25.04) with lagging builds; by December 2026 interim-series status may have changed (unverified). Ubuntu 26.04 shipping fish 4.2.1 unverified in this audit.
- Missing: no FAQ (troubleshooting Accordions exist but no ## FAQ); 0 inline images in a step-by-step install guide (no terminal screenshot of `apt policy fish` candidate line the article tells readers to verify); no tested block with Ubuntu version + date (expected-output lines exist but are not a dated tested-on statement).
- Fix needed: add tested block (Ubuntu 24.04/26.04, date), add `apt policy fish` screenshot, add 6 to 8 item ## FAQ last, re-verify PPA series list on Launchpad.

### arm-vs-x86-vps-server-benchmarks (backlog #340)
- Verdict: minor
- Priority: medium
- Checked: benchmarks are labelled historical (measured 2025 on Ubuntu 22.04.3 LTS) with pricing checked to Oct/Nov 2026, which is the honest structure; CAX unorderable status corroborated 2026-12-11: servermarket.dev (2026-11-27) shows Hetzner CAX21 "Orderable in 0 of 3 locations", matching the article's June 26 capacity notice and repeated-checks claim. Hetzner.com/cloud is JS-rendered, so official prices could not be read directly in this audit.
- Wrong/outdated: CAX21 price "EUR 10.49/month (15 June 2026 EU list)" vs EUR 10.99/month shown 2026-11-27 on servermarket.dev (2026-12-11 check): the load-bearing cost table and the 3.4x-cheaper math are built on the June price. CX33 EUR 8.49 and CPX32 EUR 35.49 unverified against official Hetzner pages in this audit.
- Missing: FAQ has 3 items only and sits mid-article (Conclusion H2 follows); meta_title carries 2026 while benchmarks are 2025, defensible only because pricing was re-checked, but the H1 does not say that.
- Fix needed: re-check Hetzner EU prices and CAX availability with a December 2026 date, rebuild the cost table if €10.99 holds, expand FAQ to 6 to 8 and move last.

### best-free-wordpress-backup-plugins (backlog #341)
- Verdict: minor
- Priority: low
- Checked: WordPress.org plugin API 2026-12-11: WPvivid (wpvivid-backuprestore) v0.9.140, rating 98, 1,582 ratings, updated 2026-11-09, and UpdraftPlus v1.26.17, rating 96, 8,764 ratings, 4,000,000 active-install bucket, updated 2026-12-08: article figures (v0.9.140 Nov 2026, 98/100, 4M installs) match. Duplicator 1,000,000 installs and 98 rating match; vendor-list prices for Duplicator Pro ($79/$199/$399/$599), WPvivid Pro from $49/yr and Duplicator Cloud from $29/yr could not be confirmed from the JS pricing pages in this audit and remain unverified.
- Wrong/outdated: Duplicator version "v5.1.1, updated Nov 2026" vs live v5.3.0 updated 2026-12-08 (WordPress.org API, 2026-12-11): two minor versions behind within a month; features described (encryption, 1-click restore) are not shown wrong by the version bump.
- Missing: FAQ is correctly the last H2 but has only 5 items (standard 6 to 8); year in title is justified (plugin data checked November 2026).
- Fix needed: bump Duplicator to 5.3.0 with December check date, verify the three vendor list prices on live pricing pages, add 1 to 3 FAQ items.

### best-web-scraping-plugins-for-wordpress (backlog #342)
- Verdict: minor
- Priority: low
- Checked: WordPress.org plugin API 2026-12-11: WP Scraper v5.8.2, last updated 2025-11-18, tested to WP 6.9.12, matches article exactly; FeedWordPress live is v2026.1127 (2026-12-03, tested 7.1.5) vs article v2026.1030/tested 7.1.4. Article transparently dates its weak data (Scraper $29 "as of May 2023, verify", WP Content Crawler "last archived price $25 July 2023", Crawlomatic $29 "last verified 2025-11", WordPress Automatic $39 "verified 2025-07-31"), so the stale figures are labelled, not hidden.
- Wrong/outdated: FeedWordPress version/tested-to line is one cycle stale (see above). Bright Data "residential from $2.50/GB, datacenter from $0.90/IP" unverified in this audit. Two of seven picks (Scraper, WP Content Crawler) have had no release since spring 2023 by the article's own dates; recommending them in a 2026 "best" list without a stronger warning is a completeness problem, mitigated by the per-plugin maintenance notes.
- Missing: FAQ correctly last H2 but 5 items only; no tested block (not applicable in full to a CodeCanyon roundup, but no dated check statement per plugin either); title year 2026 rests on November 2026 checks for only part of the table.
- Fix needed: re-verify CodeCanyon prices/dates for all paid picks with a December 2026 date or drop the two unmaintained plugins, bump FeedWordPress line, add FAQ items to reach 6 to 8.

### best-woocommerce-barcode-and-qr-code-plugins (backlog #343)
- Verdict: minor
- Priority: low
- Checked: WordPress.org plugin API 2026-12-11: ratings/counts in article match live for A4 Barcode Generator (90%, 74), Barcode Scanner lite (100%, 52), UPI QR (96%, 256), Kaya QR (88%, 38), EAN (98%, 56); YITH at $89.99/yr corroborated by an Apr 2026 secondary source and the live yithemes.com product page exists, but the official price was not readable in the fetched page, so YITH $89.99/yr and WooCommerce Order Barcodes approx EUR 90/yr remain secondarily supported only.
- Wrong/outdated: version lines bumped in December after the November check: UPI QR v1.7.0 (article) vs live v1.8.1 (2026-12-10), Kaya QR v1.7.2 vs live v1.8.0 (2026-12-09), A4 v4.0.3 (2026-11-04) vs live v4.0.4 (2026-11-19), Barcode Scanner v1.13.6 vs live v1.13.8 (2026-12-09), EAN v5.6.0 vs live v5.6.1. All are dated "as of Nov 2026" in the article, so this is staleness, not falsehood.
- Missing: 0 internal links (the only post in the shard with none; HPOS/WooCommerce guides in the same site are not linked); FAQ correctly last but only 4 items; no tested block.
- Fix needed: bump the five version lines with verified ratings, add 2 to 4 relevant internal links (WooCommerce HPOS, barcode inventory workflow), expand FAQ to 6 items.

### breakdance-builder-review (backlog #344)
- Verdict: minor
- Priority: low
- Checked: breakdance.com/pricing fetched 2026-12-11 confirms exactly: Free $0/yr unlimited sites 80 elements, Pro 1 website $99.99/yr 145 elements, Pro Unlimited $199.99/yr marked "Soon to be $399.99, Save $200/year"; 60-day money-back guarantee on breakdance.com homepage (2026-12-11); Elementor plan names Essential, Advanced Solo, Expert (25 sites) and One Agency on elementor.com/pricing (2026-12-11) match the article. Author honestly labels MCP material as from official demos/docs, not hands-on ("I haven't wired an agent into a production site yet").
- Wrong/outdated: none proven wrong. Oxygen "now at version 6.2" and Bricks "now at 2.4.5" unverified in this audit; settle against oxygenbuilder.com and bricksbuilder.io release pages. "First mainstream WordPress builder with first-party MCP agent building" is an unsourced primacy claim.
- Missing: FAQ has 7 items (within standard) but is not the last H2 (Verdict H2 follows); no dated tested block for the non-MCP builder claims (title year 2026 is supported by the November 2026 pricing/version check and re-verified above).
- Fix needed: move FAQ after Verdict or drop the separate Verdict H2, add a short tested-on line (Breakdance 3.0.1, WordPress version, date) or soften primacy claim, verify Oxygen/Bricks versions.

### breakdance-kinsta-static-site (backlog #345)
- Verdict: wrong-facts
- Priority: high
- Checked: docs.sevalla.com/platform/limits and docs.sevalla.com/billing/pricing fetched 2026-12-11: free static-site allowance is 100 GB bandwidth and 600 build minutes per company per billing period (matches article), build overage $0.05/minute (matches), but bandwidth overage is $0.05 per GB on both official pages. Sevalla blog (sevalla.com/blog/static-sites, 2026-11-25 snapshot) confirms 100 static sites, 1 GB site size, 600 build minutes, 100 GB bandwidth free.
- Wrong/outdated: bandwidth overage stated as "$0.10 per GB" in the limits table, the verify checklist and the closing cost paragraph vs official $0.05/GB (docs.sevalla.com/billing/pricing and /platform/limits, checked 2026-12-11): the article doubles the overage price readers would budget with. Simply Static "v3.8.24 as of November 9, 2026" vs live v3.9.4 updated 2026-12-09 (WordPress.org API, 2026-12-11): minor staleness. Formspree free 50 submissions/month unverified in this audit.
- Missing: no FAQ at all; no tested block (workflow steps given with expected states, but no Simply Static/Sevalla check date near the top beyond the November 2026 limits note).
- Fix needed: correct $0.10/GB to $0.05/GB in all three places today, bump Simply Static version, add small ## FAQ (6 items) and a tested-on line.

### Shard 24 findings

# Shard 24 audit findings (checked 2026-12-11)

### oh-my-fish-install-themes-plugins (backlog #346)
- Verdict: minor
- Priority: low
- Checked: OMF v8 release date 2026-04-06 and Fish 4 support vs github.com/oh-my-fish/oh-my-fish/releases (tag v8, 2026-04-06); Fish 4.9.3 released 2026-09-08 vs github.com/fish-shell/fish-shell releases. Both match the article.
- Wrong/outdated: none found. Year in title is justified: v8 shipped April 2026 and the Nov 2026 maintenance notice shows a real re-check.
- Missing: no tested-on block near the top (Fish version, OS, date tested) for a hands-on install guide; FAQ has 4 items and is not the last H2 ("Related guides" follows it); standard is FAQ last with 6-8 items.
- Fix needed: add tested-on line (Fish/OMF versions, OS, Nov 2026), expand FAQ to 6+ and move it last.

### self-hosted-apps-cloudflare-workers (backlog #347)
- Verdict: refresh
- Priority: medium
- Checked: app count (exactly 64 `###` entries with star counts, category subtotals sum to 64); free-tier limits vs developers.cloudflare.com/workers/platform/pricing and cloudflare.com/plans/developer-platform (2026-12-11): 100k requests/day, D1 5 GB, KV 1 GB, R2 10 GB free all match the article.
- Wrong/outdated: none load-bearing. GitHub star counts in every heading are undated and will drift daily; no "stars checked on" date is given.
- Missing: no FAQ section at all (AGENTS.md requires FAQ as last H2, 6-8 specific answers); no dated check line for the star counts; entries flagged as needing Workers Paid (HQBase, OpenSEO, Company Brain) are disclosed, which is good.
- Fix needed: add FAQ (6-8: free-tier limits per primitive, Paid triggers, data portability, security caveats for password manager on Workers), add "star counts checked <date>" line.

### stop-wasting-time-free-ai-tools (backlog #348)
- Verdict: minor
- Priority: low
- Checked: OpenCode Go $10/month vs opencode.ai/docs/console/go and opencode.ai/go (2026-12-11); TinyFish free limits 30 searches/min, 150 fetches/min, 1,000 fetches/day vs tinyfish.ai/pricing (matches FAQ exactly); Hex MIT license and local-first dictation vs github.com/anomalyco/hex. All match.
- Wrong/outdated: none found. Note OpenCode removed its explicit "200 requests/day" free-cap line around 2026-10-22 per third-party trackers, but opencode.ai/go still advertises a 200 requests/day quota for the free/promo models, so "~200 calls/day" remains defensible; keep the tilde.
- Missing: FAQ has 4 items and is not last ("What should you know about where to go next?" follows it); T3 Code MIT claim not independently verified in this audit (unverified in article; settle via the T3 Code repo LICENSE on GitHub).
- Fix needed: expand FAQ to 6+, move FAQ last.

### best-cameras-frigate-home-assistant (backlog #349)
- Verdict: minor
- Priority: low
- Checked: RLC-810A $99.99 corroborated (Reolink store listings, Oct 2026 secondary sources); prices/ratings carry a dated "checked on November 4, 2026" notice, so the 2026 in the title is earned. RLC-510A $62.99, Duo 3 PoE $229.99 and Amcrest IP5M-T1179EW price not independently re-verified 2026-12-11.
- Wrong/outdated: none found.
- Missing: FAQ 5 items (needs 6-8); no inline screenshots/diagrams (0 inline images; only cover plus Amazon widgets and one YouTube embed) where the reader must recognize Frigate stream settings (main/sub, H.264 sub-stream) - a settings screenshot or stream-routing SVG would help; YAML config is present, which partially covers the gap.
- Fix needed: add 1-2 FAQ items, add one Frigate camera-config screenshot/SVG diagram.

### best-poe-doorbell-home-assistant (backlog #350)
- Verdict: minor
- Priority: low
- Checked: Aqara G400 $99.99 and PoE-or-8-24V-transformer power vs aqara.com/us/product/doorbell-camera-g400-wired and The Verge ($100, RTSP, HomeKit Secure Video), 2026-12-11; Reolink doorbell pricing carries dated "checked on November 11, 2026" notice, so 2026 title is earned.
- Wrong/outdated: none found.
- Missing: FAQ 5 items; no inline images or video embed at all (0 inline imgs, no YouTube), so wiring/PoE-vs-transformer choice gets no visual; one banned-ish AI word ("actually") in prose.
- Fix needed: expand FAQ to 6+, add one wiring diagram SVG (PoE run vs 2-wire transformer) and remove "actually".

### best-zigbee-sensors-home-assistant (backlog #351)
- Verdict: minor
- Priority: low
- Checked: SONOFF SNZB-03P exists and is supported in ZHA and Zigbee2MQTT vs zigbee2mqtt.io/devices/SNZB-03P and sonoff.tech (2026-12-11); prices carry dated "checked on November 4, 2026" notice, so 2026 title is earned. SNZB-02D/01P/05P, Aqara FP1E and the ~$131 starter-kit total not independently re-priced in this audit.
- Wrong/outdated: none found.
- Missing: FAQ 5 items; only 2 internal (non-affiliate) links, thin for a hub-style buyer's guide; no inline visuals (no coordinator-pairing screenshot, which is where readers actually fail).
- Fix needed: expand FAQ to 6+, add ZHA pairing/Zigbee2MQTT screenshot, add 2-3 relevant internal links (coordinator guide already linked; add HA hardware/automations posts).

### ugreen-vs-synology (backlog #352)
- Verdict: minor
- Priority: low
- Checked: Synology DS225+ has no M.2 NVMe slots, 2 GB DDR4 stock, 6 GB max vs synology.com/en-us/products/DS225+ (2026-12-11) - matches article; UGREEN DXP4800 Plus $656.99 corroborated by B&H listing. Prices carry "checked in October and November 2026" notice, so 2026 title is earned.
- Wrong/outdated: DS925+ at $742.62 could not be corroborated 2026-12-11 (B&H lists $889.99); Amazon prices move, so treat as unverified rather than wrong, but it is the article's most load-bearing price gap vs UGREEN.
- Missing: FAQ 5 items; no inline images (Amazon widgets only), no DSM-vs-UGOS UI screenshot where the software comparison is the deciding factor.
- Fix needed: re-verify DS925+ checked price at next edit, expand FAQ to 6+, add one DSM/UGOS screenshot pair.

### create-a-sticky-block-in-gutenberg (backlog #353)
- Verdict: minor
- Priority: medium
- Checked: native Position > Sticky on Group blocks landed in WordPress 6.2, top-level Groups only, vs make.wordpress.org/core/2023/03/07/sticky-position-block-support and wordpress.org/plugins/sticky-block (2026-12-11) - matches article; Sticky Block plugin (slug `sticky-block`, Senff) exists.
- Wrong/outdated: "tested up to WordPress 7.1.4 as of November 2026" is already drifted: WordPress 7.1.5 shipped 2026-11-18 and 7.2 shipped 2026-12-08 (wordpress.org/download/releases, checked 2026-12-11). The 7,000+ installs and 92/100 rating figures were not independently re-verified (settle on the wordpress.org plugin page).
- Missing: FAQ only 3 items; 0 internal links in relative form (only absolute bitdoze.com Carrd URLs, which are tangential to a Gutenberg post); meta_title carries (2026) while the H1 title does not.
- Fix needed: update tested-up-to version, expand FAQ to 6, replace tangential Carrd absolute links with relevant relative internal links (WordPress/Gutenberg posts).

### modern-web-guidance-legacy-scan (backlog #354)
- Verdict: refresh
- Priority: medium
- Checked: project, `legacy-scan`/`search`/`retrieve` CLI and Chrome/Firefox/Edge/MDN stewardship vs github.com/GoogleChrome/modern-web-guidance and developer.chrome.com/docs/modern-web-guidance (2026-12-11); Node >=22 requirement consistent with the article's tested Node 24.17. Frontmatter testedOn block present (Linux, Node.js 24.17, Astro 7.4, modern-web-guidance 1.0) - good.
- Wrong/outdated: none at publish; version drift now applies - npm `modern-web-guidance` latest is 1.0.4 (registry.npmjs.org, checked 2026-12-11), article tested 1.0.
- Missing: no FAQ section at all; the four applied fixes cite repo file/line references rather than dated screenshots, so a re-scan result after fixes is only partially shown.
- Fix needed: add FAQ (6-8: Node prerequisite, offline behavior, false positives on Astro/Vue SFCs, when to skip), bump testedOn to the 1.0.x actually re-run.

### rex-use-cases (backlog #355)
- Verdict: minor
- Priority: low
- Checked: rex-cloud pricing table vs Vercel Sandbox pricing (5 CPU-hours and 420 GB-hours and 15 GB included; $0.128/vCPU-hour active CPU, $0.0212/GB-hour memory, $0.08/GB-month snapshot storage) via vercel.com/pricing and github.com/vercel-labs/rex-cloud (2026-12-11) - matches the article's table exactly.
- Wrong/outdated: none found. OSC 7501 claim is sourced in-article to superlogical.com/rex/docs/build/program-status and the iPhone-over-Tailscale workflow is attributed to beta testers, so first-person claims are framed as reports, not invented testing.
- Missing: no tested-on/version/date block (fast-moving beta product; guidance is version-sensitive); FAQ 5 items and not last (trailing H2 after FAQ).
- Fix needed: add "Rex build/commit and date observed" line near top, expand FAQ to 6+ and move it last.

### superlogical-rex (backlog #356)
- Verdict: minor
- Priority: low
- Checked: "Rex is and will always be free", no account, self-hostable servers vs superlogical.com/rex and superlogical.com/updates/public-testing-beginning (2026-12-11); rex-cloud is the separate MIT-licensed vercel-labs/rex-cloud launcher on Vercel Sandbox, not a Superlogical paid tier - consistent with the article.
- Wrong/outdated: none found. Per-platform availability (Linux/FreeBSD servers for testers; macOS/iOS clients in testing; Linux/Windows clients internal) rests on Superlogical's own pages as cited in-article; not independently confirmed beyond those pages in this audit.
- Missing: FAQ 4 items and not last (trailing "short version" H2 after FAQ); no tested-on block or Rex version/date, and the post is a beta-era snapshot that will date quickly.
- Fix needed: expand FAQ to 6+, move FAQ last, add a dated "status as of <date>" line for platform availability.

### deindexed-in-bing-and-duckduckgo-now-what (backlog #357)
- Verdict: minor
- Priority: low
- Checked: DuckDuckGo "largely sources" traditional links from Bing and also runs DuckDuckBot vs duckduckgo.com/duckduckgo-help-pages/results/sources (2026-12-11) - matches "fixing Bing mostly fixes DuckDuckGo"; IndexNow participants are Bing, Yandex, Seznam, Naver, Yep and Google does not participate vs indexnow.org/searchengines - matches FAQ. The ticket timeline (submitted July 25, answered August 9) is the author's own-site case study and cannot be externally verified.
- Wrong/outdated: none found.
- Missing: FAQ 4 items and not last ("Summary" H2 follows FAQ); no cost/next-step gaps otherwise - $0 process and 1-3 week expectation are stated plainly.
- Fix needed: expand FAQ to 6+, move FAQ after the summary checklist (or fold summary into FAQ intro).

### digitalocean-vs-vultr-vs-hetzner (backlog #358)
- Verdict: wrong-facts
- Priority: high
- Checked: DigitalOcean Basic 2 vCPU/2 GB at $18/mo and per-second billing from 2026-01-01 with 60-second/$0.01 minimum vs digitalocean.com/pricing/droplets and the per-second billing announcement (2026-12-11) - article correct; Hetzner EU CX23 €5.99/mo incl. IPv4 (€5.49 excl.) vs hetzner.com/cloud/cost-optimized - article correct.
- Wrong/outdated: Vultr "2 vCPU / 2 GB Regular $15/mo" (same-tier table, "what changed" list and FAQ) - no such SKU exists: Vultr Cloud Compute tiers are 1 vCPU/2 GB at $10/mo and 2 vCPU/4 GB at $20/mo (vc2-1c-2gb, vc2-2c-4gb; vultr.com/pricing via docs.vultr.com, checked 2026-12-11). The article's own next row lists 2/4 GB Regular at $20, so the $15 interpolation contradicts the real ladder. The paired "High Frequency $18/mo" for 2/2 is likewise unverified against any listed HF tier.
- Missing: benchmark stack (Ubuntu 22.04, PHP 8.0, MariaDB 10.9, CloudPanel) belongs to an old run but no run date is stated near the test setup, so readers cannot tell how old the yabs/WordPress scores are; pricing tables themselves are correctly split into "price when tested" vs current 2026 pricing. FAQ is 6 items and last - compliant.
- Fix needed: correct every Vultr 2/2 row/FAQ line to the real SKUs (1/2 $10 or 2/4 $20 Regular), add the benchmark run date to the test-setup section.

### export-wordpress-post-urls-titles (backlog #359)
- Verdict: minor
- Priority: medium
- Checked: Export All URLs 6.0 features (snapshots, CSV/JSON, field selector) vs wordpress.org/plugins/export-all-urls (2026-12-11) - matches; the phpMyAdmin SQL `home + '/' + post_name` construction is correctly caveated in-article as Post-name-permalinks-only, with WP-CLI `url` field (permalink-aware via get_permalink) given as the exact alternative - technically sound.
- Wrong/outdated: none found in the methods. The (2026) sits only in meta_title; the post is an evergreen how-to with lastmod 2026-11-13 and no dated tested-on/version block (WordPress/PHP versions for the screenshots undated).
- Missing: FAQ only 3 items (needs 6-8); no tested-on line despite dated phpMyAdmin/plugin screenshots.
- Fix needed: expand FAQ to 6+ (multisite prefixes, draft/attachment exclusion, very large sites, CSV quoting of titles with commas), add tested-on versions line.

### hetzner-oracle-arm-performance (backlog #360)
- Verdict: minor
- Priority: low
- Checked: Oracle Always Free Ampere A1 cut to 1,500 OCPU-hours + 9,000 GB-hours/month (2 OCPU/12 GB) vs docs.oracle.com Always Free Resources (2026-12-11) - matches FAQ; Hetzner price adjustment effective 2026-06-15 with CAX11 at €5.99 excl. IPv4 / €6.49 incl. vs docs.hetzner.com/general/infrastructure-and-availability/price-adjustment and hetzner.com/cloud/cost-optimized - matches the article's 2026 history table. The €3.29-11.99 lineup table is explicitly labeled "2025 EU price" with a 2025-screenshot caption, so it is historical context, not a stale current-price claim.
- Wrong/outdated: none found. Benchmark commands are dated February 2026 in-article and the PAYG-vs-free A1 question is honestly marked unresolved/unverified.
- Missing: FAQ 5 items and not last (verdict H2 follows FAQ); CAX41 "~€23.99" is the only 2025-row price not carried into a 2026 figure.
- Fix needed: expand FAQ to 6+, move FAQ last, fill in CAX41's June 2026 price or drop the approximation.

### Shard 25 findings

# Shard 25 findings (checked 2026-12-11)

### holyarrs-docker-guide (backlog #361)
- Verdict: minor
- Priority: low
- Checked: 15 MB image / 140 MiB RAM / port 6262 claims against github.com/HolyArrs/HolyArrs (release assets ~14.5-15 MB, latest tag v1.3.32 on 2026-12-11; repo 3,605 stars today, consistent with "cleared 1,000 shortly after Show HN"); AGPL-3.0; 1.0 in November 2026 as stated.
- Wrong/outdated: none found. 14.9 MB table figure is within rounding of current 14.5 MB asset.
- Missing: FAQ has 5 items and is not the last H2 (Verdict and Related articles follow); no testedOn/version block near top even though guide pins a fast-moving 1.x image.
- Fix needed: Move FAQ to last H2 and add 1-2 questions; add testedOn line (image tag/version + date tested).

### home-assistant-2026-11-marketplace-truenas (backlog #362)
- Verdict: minor
- Priority: low
- Checked: HA 2026.11 release and built-in Marketplace (Settings > Marketplace, HACS folded in) against home-assistant.io/blog/2026/11/04/release-202611/ and hacs.xyz/docs/marketplace/ (2026-12-11); TrueNAS deprecation 2026-08-26 with catalog removal 2026-11-26 against apps.truenas.com/catalog/home-assistant_stable/ (2026-12-11). Article correctly warns that .tar backups skip external PostgreSQL.
- Wrong/outdated: none found. "2026" in title is the 2026.11 release version, not a calendar-year claim. meta_title 62ch and description 134ch are inside validator limits (65/160).
- Missing: FAQ has 5 items and is not last (Verdict, then related-articles H2 follow); zero inline images for a VM-creation walkthrough (TrueNAS Virtual Machines > Add, UEFI/br0, USB passthrough screens the reader must find); no testedOn.
- Fix needed: Make FAQ last with 6-8 items; add 1-2 real TrueNAS VM screenshots or an SVG flow diagram; add testedOn (HAOS version, TrueNAS version, date).

### how-to-setup-smtp-relay-email-on-zeptomail (backlog #363)
- Verdict: minor
- Priority: low
- Checked: Zoho CPaaS rebrand and unchanged SMTP endpoint smtp.zeptomail.com:465/587, username emailapikey, 15 MB ceiling against zoho.com/cpaas/help/smtp-home.html and zoho.com/cpaas/pricing.html (fetched 2026-12-11: 1 credit = 10,000 emails, first credit free, credits valid 6 months). Pricing-page wording matches the article.
- Wrong/outdated: Free-credit terms are incomplete: Zoho help FAQ states the free signup credit has 1-month validity and a 100 emails/day cap, while the article implies the free 10,000-email pack shares the 6-month paid-credit validity and never mentions the daily cap (zoho.com/cpaas/help/subscription.html, checked 2026-12-11). Competitor prices in "alternatives" (SES ~$0.10/1,000, Postmark ~$15/10k, Resend ~$20/mo, Brevo ~$9/mo) carry no check date or source in the article.
- Missing: Year (2026) in the title of an evergreen setup guide; zero inline images for the CPaaS Agent/DKIM-CNAME dashboard screens the reader must complete; no testedOn block.
- Fix needed: Drop (2026) from title; state free-credit 1-month/100-per-day limits with source and date; date-stamp or remove competitor prices; add dashboard/DNS screenshots.

### immich-self-hosted-jpeg-xl (backlog #364)
- Verdict: minor
- Priority: low
- Checked: Immich v3.4.0 released 2026-11-10 with JPEG XL server/mobile support against immich.app/blog/2026-november-recap and github.com/immich-app/immich/releases (2026-12-11); current tags run v3.4.2 and v4.0.0-rc.1, so the pinned v3.4.0 install instruction is one patch series behind.
- Wrong/outdated: quickAnswer frontmatter uses an en dash ("20–50%"), violating the no-en-dash-in-frontmatter rule and tripping the mechanical dash scan (only hit in file). Title "Save 20-50%" vs FAQ's own honest split (20-40% photos, 30-50% videos) slightly overstates photos.
- Missing: FAQ has 5 items and is not last (Verdict + related H2 follow); Picture/immichUi are imported but never rendered, so the guide has no inline UI screenshot despite a library-UI image existing on disk; immich-convert-originals savings are presented without a dated check on the reader's own library beyond the dry-run advice.
- Fix needed: Replace en dash with hyphen; move FAQ last with 6-8 items; render the imported immichUi screenshot or delete the dead import; note v3.4.2 availability alongside the v3.4.0 pin.

### install-uptime-kuma (backlog #365)
- Verdict: refresh
- Priority: medium
- Checked: Current stable release against github.com/louislam/uptime-kuma/releases (2026-12-11): latest stable listed is 2.5.13 (3.0.0-beta.4 is beta), and repo has 95,426 stars. Article's "current release is 2.5.11 (November 2026)" was correct at lastmod 2026-11-13 and is now two patches behind. Image/variant guidance (2 vs 2-slim, ~590 MB vs ~176 MB) and the WebSocket reverse-proxy warning are consistent with upstream docs.
- Wrong/outdated: 2.5.11 presented as current; now 2.5.13.
- Missing: No FAQ at all (page ends with Conclusion H2; imported Accordion unused). Title/most headings use Title Case ("How To Install Uptime Kuma Self Hosted Monitoring Tool") instead of sentence case. No testedOn block (Ubuntu/Docker/Uptime Kuma versions + date) on a hands-on install guide.
- Fix needed: Add ## FAQ as last H2 with 6-8 specific items (update/rollback, MariaDB vs SQLite, alert failures); bump version claim with check date; sentence-case title; add testedOn.

### raspberry-pi-5-vs-mini-pc (backlog #366)
- Verdict: minor
- Priority: low
- Checked: 16GB Pi 5 raised $80 to $385, Compute Module 5 16GB up $40, DRAM-shortage rationale against cnx-software.com 2026-11-03 and linuxiac.com coverage (checked 2026-12-11; the hike took effect Nov 2, reported Nov 3, so the article's "On November 3" is the reporting date, off by one from effectivity). meta 61ch and description 136ch are within validator limits.
- Wrong/outdated: none load-bearing found. Orange Pi 5 Plus "~$150-200" and used ThinkCentre "~$100-180" street prices are unsourced/undated in the article; treat as unverified.
- Missing: FAQ has 5 items and is not last (Verdict + Related follow); zero inline images on a hardware comparison (Pi 5 HAT stack vs mini-PC photos would help recognition); no dated price-check line per row beyond the "(Nov 2026)" table header.
- Fix needed: Move FAQ last with 6-8 items; add dated sources for the Orange Pi/ThinkCentre rows or label them unverified; optional product visuals.

### serveros-panel-review (backlog #367)
- Verdict: wrong-facts
- Priority: high
- Checked: Repo github.com/serveroshq/panel (1,371 stars on 2026-12-11, AGPL-3.0, Laravel; "passed 600 stars" was true at lastmod) and current hosted pricing at serveros.com/pricing plus docs.serveros.com/reference/plans-and-limits (checked 2026-12-11).
- Wrong/outdated: Hosted plans "from £5/£12 mo" and "£5/month single machine, £12/month multi-machine" are legacy prices retained only for grandfathered workspaces. Current public pricing for new accounts is Free $0 (1 server), Essential $24/mo (2 machines), Pro $59/mo (10), Scale $249/mo (25); Enterprise is sales-priced. A reader budgeting from £5/£12 today is misled by roughly 5x.
- Missing: FAQ has 5 items and is not last (Verdict + related H2 follow); no dated pricing check in the editions table.
- Fix needed: Replace £5/£12 hosted rows with current $0/$24/$59/$249 tiers (serveros.com/pricing, checked 2026-12-11) and note legacy grandfathering in one line; move FAQ last with 6-8 items.

### zcode-ai-review (backlog #368)
- Verdict: wrong-facts
- Priority: high
- Checked: Release tags on github.com/zai-org/ZCode and zcode.z.ai/en/changelog (checked 2026-12-11): v3.17.2 shipped 2026-11-03, v3.18.2 followed, and v4.0.0 released 2026-11-23. Repo has 9,170 stars today (article's 8,638 mid-November figure is fine). GLM Coding Plan starting at $18/mo Lite matches zcode.z.ai pricing (Lite $18, Pro $80, Max $168 standard).
- Wrong/outdated: The Dec 4, 2026 refresh still presents v3.17.2 as the current app ("The app itself is at v3.17.2", closing section "covers the app as of v3.17.2") although v4.0.0 shipped November 23, eleven days before lastmod. Version-specific claims (updater behaviour, model presets, macOS 13 requirement source) are anchored to the superseded release.
- Missing: FAQ exists but under "## Frequently asked questions" with 8 items and is not the last H2 ("Wrapping up" follows); ~6,064 words vs the 1,500-2,500-word review guideline, with substantial v3.15-v3.17 changelog archaeology that now reads as history, not review. Inline images are actually present (12 Image uses; mechanical 0 counts only markdown syntax), so visuals are not missing.
- Fix needed: Re-check against v4.0.0, update version claims and "What's new" FAQ with check date, or explicitly scope the review to v3.17.2; rename to ## FAQ as last H2; trim superseded changelog sections.

### install-wordpress-on-ubuntu-arm (backlog #369)
- Verdict: minor
- Priority: low
- Checked: Hetzner CAX11 €5.99/mo and CX23 €5.49/mo (2 vCPU/4 GB) against docs.hetzner.com/general/infrastructure-and-availability/price-adjustment/ (increase effective 2026-06-15, checked 2026-12-11); Oracle Always Free A1 ceiling 2 OCPU/12 GB; CloudPanel v2.5.4 and NGINX 1.30 stack against cloudpanel.io/docs/v2/technology-stack/ (2026-12-11).
- Wrong/outdated: none found on prices/stack. PHP 8.4 instruction is fine (CloudPanel supports 7.1-8.5).
- Missing: FAQ is last but has only 4 items (standard is 6-8); (2026) sits in meta_title of an evergreen install guide; tested evidence is a single "refreshed in November 2026" note, no testedOn with OS/CloudPanel/PHP versions.
- Fix needed: Add 2 FAQ items; drop year from meta_title; add testedOn block.

### open-orange-cloudflare-workers (backlog #370)
- Verdict: minor
- Priority: low
- Checked: Launch by Rivet 2026-11-12 (rivet.dev/changelog/2026-11-12-introducing-openorange) and repo github.com/rivet-dev/open-orange (947 stars, latest tag v1.0.9 on 2026-12-11 vs testedOn open-orange 1.0.1). Cloudflare limits cross-checked at developers.cloudflare.com/workers/platform/limits/ and durable-objects/platform/pricing/ (2026-12-11): 128 MB per isolate, paid CPU default 30s (configurable to 5 min; free 10 ms), SQLite DO storage $0.20/GB-mo, DO compute $12.50 per million GB-s (~$0.045/GB-hour), matching the article's table.
- Wrong/outdated: "30 seconds of CPU per request" omits that 30s is the paid default (raisable to 300s) and free is 10 ms; oversimplification, not a wrong number. testedOn pins 1.0.1 while 1.0.9 is current.
- Missing: FAQ has 5 items and is not last (closing H2 follows). Otherwise the strongest file in the shard: testedOn frontmatter, quickAnswer, 4 images, cost table, migration caveats.
- Fix needed: Move FAQ last with 6-8 items (add one on upgrading from 1.0.x); qualify the 30s CPU claim (paid default, up to 5 min); note 1.0.9 exists.

### safely-update-cloudpanel (backlog #371)
- Verdict: minor
- Priority: low
- Checked: CloudPanel v2.5.4 (2026-07-01, Node 24 LTS, MariaDB 12.3, Ubuntu 26.04) and v2.5.3 PHP 8.5 against cloudpanel.io/docs/v2/changelog/ (2026-12-11); v3 expected Q1 2027 per maintainer in cloudpanel-io/cloudpanel-ce issue #727, as cited.
- Wrong/outdated: none found on commands/versions.
- Missing: FAQ is last but has 5 items (add 1); (2026) in the title of an evergreen update guide; no testedOn block (panel version/OS/date).
- Fix needed: Drop (2026) from title; add one FAQ item (e.g. apt upgrade vs clp-update ordering); add testedOn.

### secure-cloudpanel (backlog #372)
- Verdict: refresh
- Priority: medium
- Checked: CloudPanel CE v2.5.4 stack claims (Node 24 LTS, MariaDB 12.3, Ubuntu 26.04, version floor 2.5.2, v2.5.3 adding PHP 8.5) against cloudpanel.io/docs/v2/changelog/ and technology-stack (2026-12-11): correct. CloudPanel states its target versions/dates near the top (v2.5.4, verified against docs November 2026), which satisfies the checked-block intent. LMD v2 claims are correctly attributed in-text to the vendor.
- Wrong/outdated: none verified wrong; the "Recent CloudPanel CVEs (checked against NVD, Nov 2026)" list is dated in-text and should be re-dated at refresh, not treated as evergreen.
- Missing: No "## FAQ" as last H2: the 4 questions sit under H3 "Common questions" inside the verify H2. (2026) in title of an evergreen hardening guide. Eight screenshots/diagrams present, good.
- Fix needed: Promote FAQ to last H2 with 6-8 items; drop (2026) from title; re-date the CVE/NVD check line.

### secure-wordpress-2fa (backlog #373)
- Verdict: wrong-facts
- Priority: high
- Checked: Melapress pricing and releases pages (melapress.com/wordpress-2fa/pricing/ and /releases/, checked 2026-12-11): Premium is $79/yr for 1 site (matches article), passkeys are a Premium feature, and WP 2FA 4.3.0 (2026-11-04) added Application Password hardening without making passkeys free. WordPress core timeline at wordpress.org/download/releases/ (2026-12-11): 7.1.4 released 2026-10-28, 7.1.5 on 2026-11-18, 7.2 on 2026-12-08.
- Wrong/outdated: (1) "Free covers one passkey per user" / "Passkey support (likely one passkey per user)" / FAQ "passkey support are in the free tier" / closing "TOTP plus passkeys... zero-recurring-cost path" mislead free-tier readers: passkeys require Premium per Melapress's own pricing comparison. The in-article hedge ("plugin readme lists... pricing page groups under Premium") resolves in the wrong direction. (2) "Core (7.1.4 as of November 2026)" is doubly stale: 7.1.5 superseded it Nov 18, and 7.2 shipped Dec 8.
- Missing: Questions sit under "## Common questions" (5 items), not a last-H2 ## FAQ; "What should you know about wrapping up?" follows.
- Fix needed: Correct passkey tier to Premium everywhere (passkeys section, cost tabs, FAQ answer, closing line) or prove a free single-passkey allowance from the current pricing page with check date; update core version to 7.2 (2026-12-08) or drop the concrete version; promote FAQ to last H2 with 6-8 items.

### send-emails-in-wordpress-zoho-smtp-fluentsmtp (backlog #374)
- Verdict: minor
- Priority: low
- Checked: Zoho Mail pricing (Mail Lite $1/user/mo annual 5 GB, $1.25 10 GB, Forever Free 5 users/5 GB, no IMAP/POP) at zoho.com/mail/zohomail-pricing.html; sending limits page updated 2026-11-02 (external 50-500/hr dynamic, 150 recipients paid / 100 free); smtp.zoho.com vs smtppro.zoho.com split by plan at zoho.com/mail/help/zoho-smtp.html (all checked 2026-12-11): article matches. FluentSMTP 2.4.5 was current on 2026-11-04; WordPress.org now lists 2.5.0 released 2026-12-07.
- Wrong/outdated: Version claim "v2.4.5 as of Nov 2026" is now superseded by 2.5.0 (dated, minor). No load-bearing errors.
- Missing: FAQ is last but has 5 items (add 1); (2026) in both title and meta_title of an evergreen setup guide; only 1 inline image (FluentSMTP settings) for a multi-screen SMTP/DNS walkthrough. No testedOn.
- Fix needed: Drop (2026) from title/meta; bump FluentSMTP version with check date; add 1 FAQ item and a Zoho app-password/DNS screenshot.

### speed-up-wordpress-with-cloudflare-varnish-and-redis (backlog #375)
- Verdict: minor
- Priority: low
- Checked: CloudPanel technology stack page (cloudpanel.io/docs/v2/technology-stack/, 2026-12-11): NGINX 1.30 HTTP/3+PageSpeed, Varnish 7.7 + Redis 8 on Ubuntu 26.04/Debian 13, Varnish 7.5 + Redis 7 on Ubuntu 24.04/22.04: article matches. Cloudflare APO $5/mo on Free plan (included in Pro $20/mo annual) at cloudflare.com/plans (2026-12-11): article's pricing table matches. "Don't install both APO and Super Page Cache" warning is correct per Cloudflare/plugin docs.
- Wrong/outdated: none found.
- Missing: FAQ is last but has only 4 items. No testedOn block (CloudPanel/PHP/WordPress versions + date). Mechanical inline-image count (1) understates visuals imported as components, so visuals are adequate.
- Fix needed: Add 2 FAQ items (purge failures, WooCommerce exclusions already in body can become FAQs); add testedOn line.

### Shard 26 findings

# Audit findings shard 26 (checked 2026-12-11)

### carrd-black-friday-2026 (backlog #376)
- Verdict: wrong-facts
- Priority: high
- Checked: 40% off math and base prices verified: Pro Lite $9/yr, Pro Standard $19/yr, Pro Plus $49/yr, so $5.40/$11.40/$29.40 at 40% off (carrd.co pricing via search, 2026-12-11). Code BF2026 reported ended December 6, 2026 midnight UTC (woollydeals.com deal page, 2026-12-11).
- Wrong/outdated: Intro presents the sale as live ("Carrd's Black Friday sale is live", redeem steps, "Check price" CTA) on 2026-12-11, after the BF2026 code ended 2026-12-06. The article's own end section guesses Nov 27 to Nov 30 plus "usually kills the code shortly after", which is vaguer than the actual Dec 6 end and still leaves a live-deal frame after expiry.
- Missing: FAQ has only 3 items (standard is 6 to 8); no inline screenshots (1075 words, time-sensitive deal page).
- Fix needed: Mark deal expired with end date, remove live CTA/code redemption framing, or convert to an evergreen Carrd pricing guide; expand FAQ if kept.

### copaw-setup-guide (backlog #377)
- Verdict: minor
- Priority: low
- Checked: Version block "Written against QwenPaw v2.3.0 (2026-11-11)" verified: GitHub release v2.3.0 published 2026-11-11 with Piccolo 4B/9B/27B decision models (github.com/agentscope-ai/QwenPaw/releases, checked 2026-12-11). Rename to QwenPaw at v1.1.0 claimed in article, not independently re-verified.
- Wrong/outdated: Latest release is now v2.3.0.post1 (2026-11-18), so the pinned `--version 2.3.0` install is one patch behind; functionally still installable, so low impact.
- Missing: No inline screenshots, but an inline SVG architecture diagram is present, so visuals are adequate. FAQ is one accordion wrapper containing 7 bold questions (mechanically counted as 1), which deviates from the one-question-per-item format but answers are present. No tested-on block beyond the Written-against line.
- Fix needed: Bump version note to v2.3.0.post1 or note pin is deliberate, split FAQ into individual items if schema extraction needs it.

### openfang-setup-guide (backlog #378)
- Verdict: refresh
- Priority: medium
- Checked: Latest OpenFang tag is still v0.6.9 (`git ls-remote --tags RightNow-AI/openfang`, 2026-12-11), matching the article's "updated for v0.6.9"; GitHub releases page confirms v0.6.9 security-patch release. MiniMax M2.5 Lightning $0.30/M in, $2.40/M out matches secondary pricing listings (anotherwrapper/OpenRouter, Nov 27 2026). GLM-5.3 and MiniMax M3.1 Flash already listed on Nous Portal (portal.nousresearch.com/models, 2026-12-11), consistent with the article's own "newer names already show up" caveat.
- Wrong/outdated: None proven false. SWE-Bench Verified 77.8% (GLM-5) and 80.2% (M2.5), "16 security layers", "40 chat channel adapters", and the $5 VPS + $5-25/mo cost estimate are unverified in the article (no vendor page cited); settled by Zhipu/MiniMax model cards and the OpenFang repo README/docs.
- Missing: No FAQ section at all (last H2 is a comparison heading); version block says v0.6.9 "(May 2026)" while lastmod is 2026-12-04, so the re-check date is unclear; Discord/dashboard setup steps have only 2 inline images total.
- Fix needed: Add FAQ (6-8 items) as last H2, refresh the version/date line to the December re-check, cite or soften benchmark and cost claims.

### surecart-review (backlog #379)
- Verdict: minor
- Priority: low
- Checked: Official pricing page confirms Launch free at $0 with 2.9% per-transaction fee on top of processor fees, Pro $199/yr (1 store), Pro 5 $299/yr, Pro Unlimited $499/yr, no SureCart fee on Pro (surecart.com/pricing, checked 2026-12-11). Fee math on $30 sale ($0.87 SureCart + $1.17 Stripe US) is correct. Year 2026 in title is legitimate: prices stated as of November 2026 with lastmod 2026-11-15.
- Wrong/outdated: Lifetime prices ($699 / $1,199 / $1,999) and the "fee rose 1.9% to 2.9% between Sep 15 and Oct 20 2026" bracket were not confirmed on the live pricing page fetch; main annual prices and 2.9% fee are confirmed.
- Missing: None notable; FAQ is last with 6 items, 6 inline screenshots, breakeven and data-portability sections present.
- Fix needed: Re-verify lifetime tier prices against surecart.com/pricing and date-stamp that line.

### upload-vcard-vcf-files-to-wordpress (backlog #380)
- Verdict: minor
- Priority: low
- Checked: WordPress 7.1.4 was a real security release (wordpress.org/news/2026/10/wordpress-7-1-4, October 28 2026), matching the article's "current stable (7.1.4, November 2026)". The vCard plugin "Enable virtual card upload (vcf,vcard)" exists at v2.3.1 with 7K active installs (wordpress.org plugin page, checked 2026-12-11).
- Wrong/outdated: Plugin "tested up to" is now 6.9.12 on wordpress.org, not 6.9.1 as printed; WordPress releases page already lists a 7.1.5 tarball, so "7.1.4 current" is one patch stale. Neither changes the method.
- Missing: FAQ has only 4 items (standard 6 to 8). Otherwise complete: finfo diagnosis, verify via curl, rollback, multisite notes.
- Fix needed: Expand FAQ to 6-8 items, update WP/plugin tested-up-to numbers with a fresh dated check.

### woocommerce-admin-dashboard (backlog #381)
- Verdict: refresh
- Priority: medium
- Checked: wc/v3 is still "the current and recommended version" of the WooCommerce REST API (developer.woocommerce.com/docs/apis/rest-api/v3, checked 2026-12-11), matching the article. The linked repo github.com/bitdoze/woo-admin exists (git ls-remote HEAD resolved, 2026-12-11).
- Wrong/outdated: None proven false; the article honestly states no formal compatibility matrix against every WooCommerce 11.x point release, and the $5-10/mo CX22-class sizing is an estimate. Version-sensitive deploy steps (env.js, nginx proxy) are unverified beyond repo existence.
- Missing: Zero internal links (site standard expects relevant internal linking both ways); FAQ heading is "Frequently asked questions" and is not last ("What is next?" follows it); no tested-on/version-plus-date block near the top for a hands-on deploy guide.
- Fix needed: Add tested-on block (WooCommerce/WP versions, date), add internal links to related WooCommerce/self-hosting posts, move FAQ last.

### wordpress-to-astro-migration (backlog #382)
- Verdict: minor
- Priority: low
- Checked: Nov 2026 update notice claims (Astro 5+ content loaders in `src/content.config.ts`, Astro 7 current, Cloudflare Page Rules deprecated in favour of Redirect Rules, Astro build-time Sharp image encoding) are consistent with current Astro/Cloudflare behaviour and the repo's own Astro 7 setup; not re-verified against vendor docs today. First-person migration narrative (50+ posts, about a day) is presented as personal history, not a benchmark.
- Wrong/outdated: None found.
- Missing: FAQ present with 8 items but under "Frequently asked questions" heading and not last (wrapping-up H2 follows); no explicit tested-on block (WordPress version, Astro version, date) near the top, though the Nov 2026 notice partially covers it.
- Fix needed: Rename/move FAQ to last H2 named FAQ, add a short tested-with line (WP/Astro versions, date).

### bunny-storage-vs-s3-vs-backblaze (backlog #383)
- Verdict: minor
- Priority: low
- Checked: Backblaze B2 $6.95/TB-month from May 1 2026, up from $6.00, with Class A/B/C calls made free, free egress to 3x average storage then $0.01/GB, first 10 GB free (backblaze.com/cloud-storage/pricing and SEC filing exhibit, checked 2026-12-11). Bunny Storage $0.01/GB Standard per region, Edge SSD $0.02, Standard-network delivery EU/NA $0.01, Asia/Oceania $0.03, SA $0.045, MEA $0.06, Volume from $0.005/GB, $1/month minimum (bunny.net/pricing, 2026-12-11). S3 US East Standard $0.023 first 50 TB / $0.022 / $0.021, PUT $0.005/1K, GET $0.0004/1K, egress $0.09/GB first 10 TB (AWS pricing summaries, 2026-12-11). Article scenario tables are arithmetically consistent with these rates.
- Wrong/outdated: None found in the three main providers. "R2 IA at $0.01/GB + retrieval, 30-day minimum" and B2 Overdrive $15/TB / B2 Reserve ~$6.50/TB figures in the contenders/verdict sections were not independently verified today.
- Missing: FAQ has 9 items (over the 6-8 range) and is not last (verdict H2 follows).
- Fix needed: Trim FAQ to 8 and move it last; re-verify R2 IA and Overdrive/Reserve lines or date them.

### cmux-terminal (backlog #384)
- Verdict: minor
- Priority: low
- Checked: Official pricing matches the article exactly: Free $0, Plus $15/mo, Pro $50/mo ($40/mo yearly), Max $200/mo ($160/mo yearly), Team $60/user/mo, with the same VM pool specs (cmux.com/pricing, checked 2026-12-11). Article states sources checked November 2026, supporting the 2026 meta year.
- Wrong/outdated: None proven false. "0.65.2.2 (2026-10-27)" latest-version claim and "7,084 open issues on 2026-11-16" were not re-verified today (fast-moving repo; settled by github.com/manaflow-ai/cmux releases/issues count).
- Missing: FAQ (6 items) is not last, "Final thoughts" follows it. Otherwise complete with pricing, license split (GPL-3.0 app vs BUSL-1.1 server), and failure-mode table.
- Fix needed: Move FAQ last; optionally refresh version/issue-count line with a dated check.

### hyperframes-studio-review (backlog #385)
- Verdict: wrong-facts
- Priority: high
- Checked: Official pricing page (hyperframes.studio/pricing, fetched 2026-12-11): Free $0 with 5,000 starter credits, 3 AI video clips/month, unlimited local exports, cloud exports "Not included"; Pro $25/month with 25,000 credits/month, unlimited cloud exports, inspiration library "All 1066+", Free inspiration library 15.
- Wrong/outdated: Article pricing table says Free includes "Cloud exports 5 / month" (official: not included on Free, unlimited only on Pro), and "full 918+ library unlocked on Pro" (official: 1066+). A reader joining Free expecting 5 cloud exports will hit a paywall.
- Missing: FAQ has only 4 items and is not last (verdict and related-articles sections follow). Testing claims are backed by 8 screenshots and a named workflow, which is good.
- Fix needed: Correct the Free/Pro table (cloud exports, inspiration counts) with a dated check, move and expand FAQ to 6-8 items last.

### memoh-ai-agent-deploy (backlog #386)
- Verdict: minor
- Priority: low
- Checked: Upstream main docker-compose.yml confirms the article's load-bearing specs: `mem_limit: 8g` default, `GOMEMLIMIT: 7GiB` default with the 85% guidance, a dedicated `pgvector/pgvector:pg18` service, `memohai/server` and `memohai/web` images, postgres:18-alpine (raw.githubusercontent.com/memohai/Memoh/main/docker-compose.yml, checked 2026-12-11). Product listings show last release v1.0.2 on Nov 8 2026, matching the article's pin.
- Wrong/outdated: A v1.0.3 tag exists in the repo (`git ls-remote --tags memohai/Memoh`, 2026-12-11) but no v1.0.3 release object/date could be confirmed; the v1.0.2 pin may be one tag behind. Hetzner CX42/CPX31 "8 to 15 EUR/mo" sizing is an estimate, labelled as such.
- Missing: FAQ (8 items) is not last ("Wrapping up" follows). Otherwise complete: three deploy options, secrets generation, production checklist, troubleshooting.
- Fix needed: Move FAQ last; check whether v1.0.3 is a real release and update the pin/date line if so.

### bunny-stream-guide (backlog #387)
- Verdict: refresh
- Priority: medium
- Checked: Bunny Stream pricing structure matches bunny.net/pricing/stream (from $0.01/GB-month storage; Standard delivery EU/NA $0.01/GB, Asia/Oceania $0.03, SA $0.045, MEA $0.06; Volume from $0.005/GB tiered to 500 TB / 1 PB / 2 PB, checked 2026-12-11). MediaCage Enterprise DRM $99/month base per library plus per-license fees ($0.005 to 20k/mo, then $0.004, $0.003) confirmed on docs.bunny.net/stream/pricing (2026-12-11).
- Wrong/outdated: None proven false. Intro "$0.01/GB delivery in EU/NA" is the Standard-network price and omits the cheaper Volume tier (covered later in the article), so it is incomplete rather than wrong. "Replication region cannot be removed" and geo-blocking upgrade claims were not verified against Bunny docs today.
- Missing: Only 1 inline image for a 6-step dashboard setup (create library, upload, embed, player customisation, security tabs) where the reader must recognise screens; FAQ heading is "Frequently asked questions" and is not last (a closing H2 follows).
- Fix needed: Add dated dashboard screenshots for the setup steps, rename/move FAQ last, verify replication-removal claim against Bunny docs.

### hermes-agent-mimo-v2-pro (backlog #388)
- Verdict: wrong-facts
- Priority: high
- Checked: Live Nous Portal models page (portal.nousresearch.com/models?f=free, fetched 2026-12-11) lists exactly one free model: Upstage Solar Mini 4.5 (`upstage/solar-mini-4-5:free`, FREE). Step 3.7 Flash now lists paid at $0.20 in / $1.15 out per 1M (same as the article's paid variant), and Tencent Hy4 flash lists paid at $0.07/$0.28. Article's Nov 27 2026 snapshot (346 models) is close to today's 345, and its dated-check practice is good.
- Wrong/outdated: The article's core table ("three models under Free Models: Step 3.7 Flash, Hy4 flash, Solar Mini 4") and the Step 3 free-default setup pinning `stepfun/step-3.7-flash:free` no longer hold: two of the three `:free` IDs are paid today. A reader following the pin will be billed or fail. The article does warn the roster rotates, but presents the pinned IDs as current instructions.
- Missing: None structural; FAQ is last with 8 items, dated checks throughout, which is why this is a facts fix, not a rewrite.
- Fix needed: Re-check the free roster today, replace the table and Step 3 pin (Solar Mini 4.5 free), keep the rotation warning with the new check date.

### best-desk-setup-gadgets-2027 (backlog #389)
- Verdict: minor
- Priority: medium
- Checked: Logitech MX Master 4 is $119.99 at logitech.com (matches article ~$119, checked 2026-12-11). Sony WH-1000XM6 launch price is $449.99 with street prices reported around $298-299 at Amazon/Best Buy (Android Police, 2026), which does not corroborate the article's "~$378 verified on Amazon Nov 18 2026"; Amazon prices move, so this is unverified rather than proven false. Article does state "Prices were verified on Amazon on November 18, 2026".
- Wrong/outdated: Title and meta carry the year 2027 on a post published and price-checked in November 2026, which breaks the year-in-title rule (year only when checked that year). Star counts (e.g. HUANUO 4.6 stars, 2,992 ratings; Govee 4.6 stars, 7,400+ ratings) are presented without a verifiable dated source.
- Missing: FAQ has only 4 items and is not last ("Bottom line" follows); title 62 chars / meta 61 chars run long.
- Fix needed: Remove 2027 from title/meta (keep dated Nov 2026 price check), re-verify XM6 and star-count lines or drop the counts, expand/move FAQ last.

### best-hard-drives-for-nas (backlog #390)
- Verdict: wrong-facts
- Priority: high
- Checked: Official Backblaze Q2 2026 drive stats press release (ir.backblaze.com, Sep 29 2026): quarterly AFR was 1.73% (up from 1.24% in Q1 2026), lifetime rate 1.41%, across 354,415 data drives. Article's $/TB table is internally consistent and dated "checked November 18, 2026", supporting the 2026 title year.
- Wrong/outdated: Article states "Failure rates (Backblaze, Q2 2026). The fleet-wide annualized failure rate (AFR) was 1.36%." Neither official figure is 1.36% (quarterly 1.73%, lifetime 1.41%). The Toshiba MG07 "~1% multi-year AFR" line is also unverified in the article against the Q2 2026 model table.
- Missing: No inline product images (cover plus YouTube embed only) for a buying guide; description is 149 chars (short). FAQ is last with 6 items, and the price-volatility disclosure is good practice.
- Fix needed: Correct AFR to 1.73% quarterly / 1.41% lifetime with the Sep 2026 Backblaze source, verify or soften the MG07 line, add product visuals if available.

### Shard 27 findings

# Shard 27 findings (checked 2026-12-11)

### best-nas-homelab-docker-proxmox (backlog #391)
- Verdict: minor
- Priority: low
- Checked: Synology DS925+ specs (Ryzen V1500B, 4GB DDR4 ECC, 32GB max, 2x2.5GbE) against Synology product manual/spec PDF, 2026-12-11: matches. UGREEN DXP4800 Plus specs (Pentium Gold 8505 5C, 8GB DDR5 to 64GB, 10GbE+2.5GbE) against UGREEN/Newegg listings, 2026-12-11: matches. Prices in table are dated "checked Nov 18", acceptable at 23 days.
- Wrong/outdated: none found in specs spot-checked. Prices/star counts (e.g. DXP2800 $379.98, 4.6 stars 1,170) are as of 2026-11-18 and will drift; dated in article, so not misleading yet.
- Missing: no testedOn block near top despite a "Power draw and noise: measured numbers" section (no device/date/method stated); description 159ch overlong; title 43ch/meta 62ch short. 2 em dashes, both in imageAlt line 8 only (prose clean).
- Fix needed: add tested/checked block, trim description, replace em dashes in imageAlt.

### deploy-astro-bunny-net (backlog #392)
- Verdict: minor
- Priority: low
- Checked: Bunny.net pricing page, 2026-12-11: EU/NA $0.01/GB, Volume Network first 500TB $0.005/GB, $1/mo minimum, 14-day free trial: all match the article table. Astro latest on npm registry, 2026-12-11: 7.5.1, so "targets Astro v7.x" is current.
- Wrong/outdated: none found. Year appears only in meta_title "(2026)"; post rechecked 2026-11-18, so defensible.
- Missing: no testedOn/quickAnswer block for a hands-on guide (Astro version, OS, date tested unstated near top); FAQ (7 items, "Frequently asked questions") is not the last H2, a "What should you know about wrapping up?" section follows it.
- Fix needed: add testedOn block; move FAQ last.

### gifts-for-programmers (backlog #393)
- Verdict: minor
- Priority: low
- Checked: pricing/stock claims are dated "audited live US pricing ... November 14, 2026" in-article; no price re-verified live on 2026-12-11 in this audit (Amazon listings rotate), so Nov 14 prices are unverified today and should be re-spot-checked before relying on them.
- Wrong/outdated: none proven wrong; prices are 27 days old and dated as Nov 2026.
- Missing: FAQ (6 items) is not last, "Bottom Line" follows it; title 62ch and description 141ch overlong. No testedOn (acceptable for a gift roundup, but the "verified" audit date should stay prominent).
- Fix needed: move FAQ last, trim title/description, re-spot-check a sample of prices.

### migrate-synology-to-ugreen-nas (backlog #394)
- Verdict: minor
- Priority: low
- Checked: claims spot-checked, none load-bearing found wrong. SHR-vs-UGOS incompatibility and rsync exclude flags (@eaDir, #recycle, #snapshot) are consistent with DSM/UGOS behaviour; testedOn lists "Synology DSM 7.2" and "UGREEN UGOS Pro" with no UGOS version number.
- Wrong/outdated: none found. Hard-drive price claim (~$38-44/TB) is undated in that sentence and unverified in article.
- Missing: FAQ has only 4 items and is not last ("bottom line" H2 follows); title 64ch truncates; only 1 inline image for a migration guide (no UGOS share/rsync screen to recognize); testedOn lacks UGOS Pro version.
- Fix needed: expand FAQ to 6-8 and move last, add UGOS version to testedOn, trim title.

### nas-build-under-500 (backlog #395)
- Verdict: refresh
- Priority: medium
- Checked: Unraid pricing page, 2026-12-11: Starter $49 one-time/6 devices, matching article's "starts at $49 for 6 attached devices". Parts table is dated "checked Nov 18, 2026" (~$478.49 diskless).
- Wrong/outdated: none proven wrong, but idle/load power figures (12-15W spin-down, 32W+ with drives) are presented as real-world measurements with no testedOn block, test date, or meter/method anywhere in the article: unverified in article.
- Missing: no testedOn despite measured power/noise/throughput claims; FAQ only 4 items and not last (bottom-line H2 after); title 64ch; only 1 inline image for a build guide.
- Fix needed: add testedOn with measurement method/date or label figures unverified, expand/move FAQ, trim title.

### sell-digital-products-payhip (backlog #396)
- Verdict: minor
- Priority: low
- Checked: Payhip pricing page and help article 102, via web search 2026-12-11: Free Forever $0 + 5% fee, Plus $29/mo + 2%, Pro $99/mo + 0%: matches article table and FAQ. Break-even math ($970 Free-to-Plus, $3,500 Plus-to-Pro) arithmetically correct from those fees.
- Wrong/outdated: none found for plan fees. Unverified in article: "$5/month video hosting, 16 hours, powered by Cloudflare Stream" and "3 download attempts / 5GB per-file limit" defaults (no source/date given); settlement source would be Payhip help docs on video hosting and download limits.
- Missing: FAQ is last with 8 items (good); no testedOn block for a step-by-step hands-on guide, and "Tips from my own experience" carries no date/version. Year only in meta_title area, post updated 2026-11-18.
- Fix needed: add testedOn/dated store setup note; source or date the video-hosting and download-limit claims.

### tech-gifts-homelab-owners (backlog #397)
- Verdict: minor
- Priority: low
- Checked: prices dated "live Amazon pricing checked on November 18, 2026" in-article; not re-verified live 2026-12-11 (Amazon rotation), so treat the 14 prices as dated Nov 18, unverified today.
- Wrong/outdated: none proven wrong.
- Missing: FAQ only 3 items and not last ("Bottom line" follows); description 141ch; only 1 inline image across 14 product picks (no product shots to recognize in hand).
- Fix needed: expand FAQ to 6-8 and move last, trim description, re-spot-check prices.

### headscale-self-hosted-tailscale-setup (backlog #398)
- Verdict: minor
- Priority: low
- Checked: `git ls-remote --tags` juanfont/headscale, 2026-12-11: latest v0.29.8. Article says "Headscale v0.27+" and testedOn "Headscale 0.27", so the pinned tested version is two minor series behind current. Tailscale Personal limits asserted (6 users, 50 tagged) verified correct against tailscale.com/pricing 2026-12-11.
- Wrong/outdated: testedOn version stale (0.27 vs current 0.29.8); config keys shown (database/noise/dns) are post-0.25 style and the article's "v0.27+" floor is not wrong, but the tested claim should be refreshed. Compose uses image tags that should be checked against 0.29 config changes before republication.
- Missing: FAQ only 4 items (mechanical "faq=0" is a group-name artifact; accordions use group="headscale-faq"), though FAQ is last H2. Title 62ch, description 149ch overlong.
- Fix needed: retest on current Headscale, update testedOn, expand FAQ to 6-8, trim title/description.

### ivanky-fusiondock-ultra-review (backlog #399)
- Verdict: refresh
- Priority: medium
- Checked: iVANKY official FusionDock Ultra store page, 2026-12-11: $749.99 list / $649.99 sale, extra $50 off = $599.99 at checkout, 24-month warranty, 14-day money-back, macOS 15.1 or later: all match article. Black Friday price framing ($599.99, list $749.99, everyday $649.99) still matches that page on 2026-12-11.
- Wrong/outdated: none proven wrong. "macOS 26.3 or later for Studio Display XDR 120Hz" unverified against Apple/iVANKY docs in article.
- Missing: zero inline images in a hardware review that depends on port layout, two-cable connection, and fan/vent recognition (cover image and YouTube embed only, no product/port photos); FAQ heading is the opaque "What should you know about frequently Asked Questions?" with 9 items (over the 6-8 range); no testedOn block despite two-week hands-on claims (noise 44-46dBA at 1cm, dual-monitor tests).
- Fix needed: add inline product/port-layout photos and testedOn block, rename FAQ heading to "FAQ" and trim to 8 items.

### netbird-self-hosted-setup (backlog #400)
- Verdict: minor
- Priority: low
- Checked: `git ls-remote --tags` netbirdio/netbird, 2026-12-11: latest v0.85.0; article testedOn says "NetBird 0.76+", so tested version is stale. NetBird pricing page 2026-12-11 confirms cloud free tier (5 users/100 machines) used elsewhere in the shard, consistent with this guide's embedded-IdP/unified-server description.
- Wrong/outdated: testedOn 0.76+ is behind current 0.85.0 (not a false floor, but the tested claim is stale). "install went from an afternoon project to about 15 minutes" is first-person and untested elsewhere.
- Missing: FAQ only 4 items (group="netbird-faq", FAQ is last H2); quickstart script behavior (embedded IdP, Traefik TLS) not re-run in this audit.
- Fix needed: retest/update testedOn to current release, expand FAQ to 6-8.

### netbird-vs-headscale-vs-tailscale (backlog #401)
- Verdict: ok
- Priority: low
- Checked: Tailscale pricing page, 2026-12-11: Personal $0, up to 6 users, unlimited user devices, 50 tagged resources; Standard $8/user/mo: matches article cost table and FAQ ("checked on 2026-12-11" in article). NetBird pricing page, 2026-12-11: Free €0, up to 5 users, 100 machines: matches. Lastmod is 2026-12-11 (today), FAQ 7 items and last, 4 inline images, no mechanical flags.
- Wrong/outdated: none found.
- Missing: none notable. No testedOn, acceptable for a comparison (not an install guide).
- Fix needed: none.

### tailscale-setup-guide (backlog #402)
- Verdict: minor
- Priority: low
- Checked: Tailscale pricing page, 2026-12-11: Personal $0 up to 6 users, Standard $8/user/mo: matches the article's "$8/user/month on Standard" and free-plan FAQ. testedOn present (Ubuntu 24.04, macOS 15, Docker 27.3) but no Tailscale client version.
- Wrong/outdated: none proven wrong. "Node keys expire every 180 days by default" is a load-bearing default that is stateable but was not re-verified against current Tailscale docs in this audit; source would be tailscale.com/kb key-expiry docs.
- Missing: FAQ only 4 items (group="tailscale-faq"), though FAQ is last H2; add client version to testedOn.
- Fix needed: expand FAQ to 6-8, add Tailscale version to testedOn, re-verify 180-day key-expiry default.

### vps-ai-coding-setup (backlog #403)
- Verdict: refresh
- Priority: medium
- Checked: opencode V2 installer URL https://opencode.ai/v2/install returns HTTP 200 on 2026-12-11, and `git ls-remote --tags` anomalyco/opencode shows current v2.5.1 releases, so the V2 framing is current. "OpenCode Go $10/month" and "300+ providers via models.dev" not verified against vendor pages in this audit.
- Wrong/outdated: none proven wrong on versions. Unverified in article: OpenCode Go price and provider count (no dated source).
- Missing: no FAQ section at all (article ends with a "How long does the setup take?" H2); no testedOn block for a hands-on hardening guide (no OS/agent versions near top); zero inline images (no terminal/CrowdSec/opencode screens to recognize); meta_title carries "(2026)" while title does not.
- Fix needed: add testedOn, FAQ (6-8) as last H2, and 2-3 real terminal screenshots; source the OpenCode Go price.

### best-docker-desktop-alternatives (backlog #404)
- Verdict: minor
- Priority: low
- Checked: OrbStack pricing page, 2026-12-11: Pro/Business $8 per user per month ($96 billed annually), free for personal use: matches article. runkiri.com, 2026-12-11: current Kiri release is 0.3.2 (site banner "New Kiri 0.3.2", Windows 0.3.0/0.3.1 update bug notice); the 22ms `docker run` claim still appears on the site.
- Wrong/outdated: article presents "Kiri (0.2.2 beta)" as current; live version on 2026-12-11 is 0.3.2, and its benchmarks (22ms vs 152ms Colima etc.) are attributed to the 0.2.2-era 2CPU/8GB test, now superseded.
- Missing: FAQ only 4 items (FAQ is last H2); title/meta 61ch each, description 147ch overlong; no testedOn.
- Fix needed: update Kiri to 0.3.2 with current benchmarks or label 0.2.2 figures as dated, expand FAQ to 6-8, trim title/meta/description.

### black-friday-home-server-deals (backlog #405)
- Verdict: wrong-facts
- Priority: high
- Checked: article's own update line says prices rechecked "every three hours through Cyber Monday", most recent check "November 28 at 06:15 UTC", 92 products. Today is 2026-12-11: Black Friday/Cyber Monday 2026 are over, so the "Verified price (Nov 28)" tables and Deal badges no longer describe current Amazon prices/listings.
- Wrong/outdated: presented deal prices (e.g. Beelink Mini S13 $349, GMKtec K15 $664.99 Black Friday Deal, MINISFORUM MS-01 $1,295) are expired-event prices shown as a live deals page on 2026-12-11. Individual current prices not re-verified; the defect is expiry, not any single number.
- Missing: FAQ only 5 items; zero inline images (acceptable for deal tables, but no product thumbnails to disambiguate merged listings the article itself warns about).
- Fix needed: retire/archive the page or convert to a dated post-event roundup with fully rechecked prices; do not leave Nov 28 deal prices live as current.

### Shard 28 findings

# Shard 28 audit findings (2026-12-11)

### block-ads-malware-dns-protection (backlog #406)
- Verdict: refresh
- Priority: medium
- Checked: NextDNS Pro EUR 1.99/mo and 300,000-query free tier against nextdns.io/pricing (2026-12-11, matches article); Control D Some Control $3/mo ($30/yr) and Full Control $6/mo ($60/yr) against controld.com/pricing and official blog (2026-12-11, matches); AdGuard Home v1.0.0 tag exists on GitHub (git ls-remote, 2026-12-11).
- Wrong/outdated: AdGuard Home presented as v1.0.0 current; upstream now at v1.0.2 (v1.1.0 betas also tagged), git ls-remote github.com/AdguardTeam/AdGuardHome 2026-12-11. "84 maintained blocklists" and 11.2 MiB idle RAM unverified in article (no dated source or testedOn block).
- Missing: testedOn block near top (hands-on setup guide, none present); 0 inline images in 3,420 words (reader never sees NextDNS profile or AdGuard dashboard); FAQ has 5 items under "Frequently asked questions" (below 6-8 standard).
- Fix needed: Add testedOn block and one dashboard screenshot, expand FAQ to 6-8 and end on it, update AdGuard version reference, shorten title/description.

### forgejo-vs-gitea-self-hosted (backlog #407)
- Verdict: minor
- Priority: medium
- Checked: Forgejo v17.0.2 and v15.0.x tags and Gitea v28.3.0 tag exist (git ls-remote codeberg.org/forgejo/forgejo and github.com/go-gitea/gitea, 2026-12-11); GPL-3.0 vs MIT license split and testedOn (Docker 29.2, Forgejo 17.0.2) present in frontmatter, year title justified by 2026-11-20 test date.
- Wrong/outdated: Table lists Gitea v28.3.0 as current line; upstream now at v28.4.0 (2026-12-11). Forgejo tested 17.0.2, now v17.0.3 tagged (acceptable as dated testedOn). LTS end date "v15.0.x through July 2027" and 2026 selfh.st survey claim unverified in article.
- Missing: FAQ is last but only 4 items (standard 6-8).
- Fix needed: Bump Gitea version in table, expand FAQ to 6-8, date-stamp the survey claim.

### github-copilot-alternatives-2026 (backlog #408)
- Verdict: minor
- Priority: medium
- Checked: Copilot plans and credit allotments (Pro $10/1,500 credits, Pro+ $39/7,000, Max $100/20,000, 1 credit = $0.01) against docs.github.com usage-based billing (2026-12-11, exact match with article table); OpenCode Go $10/mo, Go Plus $40/mo against opencode.ai/go (2026-12-11).
- Wrong/outdated: OpenCode cited as v2.3.2 (Nov 18, 2026); upstream tags now reach v2.5.1 (git ls-remote anomalyco/opencode, 2026-12-11). Aider v0.86.2 dated Feb 12, 2026 presented without a checkable source; unverified in article.
- Missing: 0 inline images in 4,115 words (no screenshot of Copilot credit dashboard or budget screen); no testedOn block.
- Fix needed: Refresh OpenCode version line, verify or drop the Aider version, add one pricing-dashboard screenshot.

### nextdns-review (backlog #409)
- Verdict: refresh
- Priority: medium
- Checked: NextDNS pricing EUR 1.99/mo, EUR 19.90/yr, 300,000-query free tier against nextdns.io/pricing (2026-12-11, matches); Control D $3/$6 tiers as above; no load-bearing pricing claim found wrong.
- Wrong/outdated: CLI "v1.50.2 in November 2026" and iOS 3.x changelog claims unverified in article (no link to release notes); AdGuard Home comparison still anchored to v1.0.0 while upstream is at v1.0.2 (2026-12-11).
- Missing: No testedOn block despite "after two years" hands-on framing; FAQ (5 items) sits before "Final verdict", so FAQ is not the last H2; only 1 inline image.
- Fix needed: Add testedOn block with test date, move/expand FAQ to last with 6-8 items, link CLI release notes or drop version pin.

### p7y-mastra-factory-self-hosted-agent-sandboxes (backlog #410)
- Verdict: minor
- Priority: low
- Checked: Purgatorium p9m exists under csakaszamok/p9m with Sysbox/Kata runtimes, sleep-on-idle and sandbox CPU/memory caps documented at csakaszamok.github.io/p9m (2026-12-11, matches article defaults SANDBOX_MEMORY=4g etc.); p7y rename consistent with docs.
- Wrong/outdated: "238 agent PRs vs 630 human-merged PRs" Mastra Factory figure unverified in article (no dated source); Mastra Factory template repo status not independently confirmed 2026-12-11.
- Missing: No testedOn block; FAQ is last but only 4 items.
- Fix needed: Date-stamp or source the PR counts, expand FAQ to 6-8.

### peakcut-self-hosted-ai-video-clipper (backlog #411)
- Verdict: wrong-facts
- Priority: high
- Checked: PeakCut repo haziqahmedqasmi/PeakCut live, sherpa-onnx/Parakeet local transcription and Docker+Caddy deploy confirmed on GitHub (2026-12-11); stars now 2,306 (article "1,400+ in first week" is a dated historical claim, still true).
- Wrong/outdated: Comparison table says hardware needed is "Any modern laptop or 2-4 vCPU VPS"; upstream DEPLOY.md (fetched 2026-12-11) says plan on 8+ CPU cores, 16 GB RAM and 200+ GB disk for shared use, transcription roughly 10x real time on 4 cores. The article understates server sizing several-fold and will mislead small-VPS buyers.
- Missing: No testedOn block or version; FAQ only 4 items; no minimum-spec example workload.
- Fix needed: Correct the sizing row and small-VPS section to upstream figures (8+ cores/16 GB/200 GB for shared, 4-core transcription speed), expand FAQ to 6-8.

### pihole-vs-adguard-home-docker (backlog #412)
- Verdict: minor
- Priority: low
- Checked: testedOn block present (Docker 29.2, Pi-hole v6.6/FTL v6.9, AdGuard Home v1.0.0, Unbound 1.22.0), year in meta title justified by 2026-11-20 test; AdGuard Home v1.0.0 tag confirmed on GitHub (2026-12-11).
- Wrong/outdated: AdGuard Home now at v1.0.2 upstream (2026-12-11); tested v1.0.0 is fine as a dated claim but body text presents it as the current release. Measured RAM figures (11.2 MiB idle) are the author's own numbers with no dated raw output linked.
- Missing: FAQ is last but only 4 items; description 149 chars.
- Fix needed: Expand FAQ to 6-8, note v1.0.2 exists, trim description.

### postgresql-19-whats-new (backlog #413)
- Verdict: minor
- Priority: low
- Checked: PostgreSQL 19.0 released Nov 19, 2026 with REPACK (CONCURRENTLY), pg_plan_advice/pg_stash_advice and JIT off by default against postgresql.org/docs/release/19.0 and the official 19.0 release announcement (2026-12-11, matches article); testedOn block present (Docker 29.2, postgres:19-alpine).
- Wrong/outdated: none found on load-bearing claims (REPACK identity-index and 2x disk caveats consistent with release notes).
- Missing: FAQ is last but only 4 items (standard 6-8); description 145 chars.
- Fix needed: Expand FAQ to 6-8, trim description.

### best-herdr-clients (backlog #414)
- Verdict: minor
- Priority: medium
- Checked: Herdr TUI latest tag v0.9.5 (Oct 14, 2026) and 55,206 stars via git ls-remote and GitHub API herdrdev/herdr (2026-12-11, article "52K+ stars" still true); Moshi Pro web pricing $7.99/mo and $69.99/yr corroborated by current web-pricing reporting (2026-12-11).
- Wrong/outdated: Moshi yearly price differs by channel (App Store lists $89.99/yr); article states $69.99/yr without noting store variance. herdr-core v0.1.21 / Desktop v0.1.16 not re-verified tag-by-tag 2026-12-11.
- Missing: FAQ (4 items) is followed by a Verdict H2, so FAQ is not last; no testedOn block (acceptable for a listicle, but setup claims would benefit).
- Fix needed: Move FAQ last and expand to 6-8, footnote Moshi store pricing variance.

### best-herdr-plugins (backlog #415)
- Verdict: minor
- Priority: medium
- Checked: Herdr v0.9.5 is still the latest stable TUI tag (git ls-remote herdrdev/herdr, 2026-12-11), and `herdr plugin update` arriving in v0.9.4/v0.9.5 is consistent with the release line; 15 inline images present.
- Wrong/outdated: Individual plugin repos/star counts not re-checked 2026-12-11 (dated Nov 21, 2026 in article); treat star counts as stale by now.
- Missing: FAQ (4 items) followed by "Minimal recommended stack", so FAQ is not last; title 62 chars.
- Fix needed: Move FAQ last, expand to 6-8, trim title, re-date plugin star counts at next pass.

### control-ai-agents-from-phone-moshi-herdr (backlog #416)
- Verdict: minor
- Priority: medium
- Checked: Herdr TUI v0.9.5 latest tag and Moshi + moshi-hook pairing model corroborated (2026-12-11); Moshi Pro $7.99/mo matches web pricing, $69.99/yr is the web yearly price (App Store lists $89.99/yr, see #414).
- Wrong/outdated: Yearly Moshi price stated without channel qualifier; no error on versions.
- Missing: FAQ (4 items) followed by "Next steps", so FAQ is not last and below 6-8 count.
- Fix needed: Move FAQ last, expand to 6-8, qualify Moshi yearly pricing by channel.

### herdr-agent-multiplexer (backlog #417)
- Verdict: refresh
- Priority: medium
- Checked: Herdr TUI v0.9.5 (Oct 14, 2026) latest tag, 55,206 stars (article "52K+" true) via git ls-remote and GitHub API (2026-12-11); Desktop v0.1.16 / herdr-core v0.1.21 pairing consistent across Herdr changelogs.
- Wrong/outdated: "$6M seed led by Bessemer Venture Partners, relicensed to Apache-2.0" funding claim unverified in article (no source link); settlement source would be Herdr's own announcement. No other load-bearing claim found wrong.
- Missing: No testedOn block for a hands-on review with a "How I use Herdr day to day" section; FAQ (5 items) followed by Verdict, not last; title 61 chars.
- Fix needed: Add testedOn block, move/expand FAQ to last with 6-8, source or drop the funding claim.

### herdr-app-layouts-mods (backlog #418)
- Verdict: minor
- Priority: low
- Checked: Herdr Desktop v0.1.16 and herdr-core v0.1.21 dates (Nov 12-14, 2026) consistent internally and with Herdr changelog reporting (2026-12-11); 26 inline images, strong gallery coverage.
- Wrong/outdated: Headline counts "312+ layouts, 576+ mods" and community star counts (skillshare 2,994, Shepherdr 1,113) are dated Nov 21, 2026 in body but presented undated in title/description; live gallery page (herdr.dev/gallery, fetched 2026-12-11) is JS-rendered so counts could not be re-verified quickly, mark unverified as current figures.
- Missing: FAQ (4 items) followed by Verdict, not last.
- Fix needed: Date-stamp the counts/stars in title and description, move FAQ last and expand to 6-8.

### hermes-kanban-setup-guide (backlog #419)
- Verdict: minor
- Priority: low
- Checked: Hermes Agent v0.23.4 released Nov 23, 2026 against github.com/NousResearch/hermes-agent releases (2026-12-11, matches article); canary v0.23.5 already exists (Nov 29, 2026) so "current" framing is days stale. Prerequisites, verify step and CLI surface present; FAQ is last.
- Wrong/outdated: none load-bearing found; version references (v2026.5.7 "Tenacity", GHSA fix in v0.23.2+) not individually re-verified 2026-12-11.
- Missing: FAQ has 12 items (standard is 6-8, trim/merge); no testedOn frontmatter despite setup-guide form.
- Fix needed: Trim/merge FAQ to 8, add testedOn block, note v0.23.5 canary in version note.

### opencode-setup-guide (backlog #420)
- Verdict: minor
- Priority: medium
- Checked: OpenCode Go $10/mo, Go Plus $40/mo and per-model allowances for GLM-5.4 ($15 Go) and MiniMax M4 ($15 Go) against opencode.ai/go (fetched 2026-12-11, matches); FAQ is last with 8 items; install script path current.
- Wrong/outdated: "31 models" on OpenCode Go; live Go page says "30 models" (2026-12-11), count has drifted. Release cited as v2.3.2 (Nov 2026); upstream tags now at v2.5.1 (git ls-remote anomalyco/opencode, 2026-12-11). Stars "228K+" now 232,479 (still true as a floor).
- Missing: 0 inline images in 4,551 words (no terminal or Go-limits screenshot); no testedOn block.
- Fix needed: Update model count and version line, add testedOn block and one terminal screenshot.

### Shard 29 findings

# Shard 29 audit findings (checked 2026-12-11)

### qwen36-ai-coding-agents (backlog #421)
- Verdict: wrong-facts
- Priority: high
- Checked: OpenRouter public models API 2026-12-11: qwen/qwen3.6-plus $0.325/$1.95 per 1M matches article; qwen3.6-flash $0.1875/$1.125 matches; Alibaba 78.8% SWE-bench Verified claim matches OpenRouter page.
- Wrong/outdated: Qwen 3.6 27B listed $0.32/$3.20 vs live $0.249/$2.43; 3.6 35B-A3B listed $0.10/$0.90 vs live $0.12/$0.90; Qwen 3.7 Plus listed $0.32/$1.28 vs live $0.2208/$0.8808 (cut 2026-12-09); Qwen 3.8 27B listed $0.06/$1.96 vs live $0.04/$1.35; Qwen 3.8 Flash listed $0.15/$0.47 vs live $0.113/$0.382 (all OpenRouter API, 2026-12-11). Monthly cost table built on the stale numbers.
- Missing: no tested-on block for a hands-on setup guide; 0 inline images (no agent-config screenshot or pricing-tier visual); pricing table carries an "accessed 2026-07-15" note in a post lastmod 2026-12-04.
- Fix needed: re-pull all OpenRouter prices, rebuild cost table, add tested-on block and one pricing visual.

### mirage-virtual-filesystem-ai-agents (backlog #422)
- Verdict: refresh
- Priority: medium
- Checked: git ls-remote tags strukto-ai/mirage 2026-12-11: v0.0.8 exists, superseded by v0.1.0 (2026-11-24) and v0.1.1 (2026-12-05); GitHub org page shows ~3.9k stars vs article 3,800 (close).
- Wrong/outdated: guide pinned to v0.0.8 ("Expect 0.0.8", mirage-ai==0.0.8) two releases behind as of today; (2026) in title/meta_title on an evergreen tutorial lastmod 2026-11-22.
- Missing: no FAQ H2 at all (mechanical noFAQ correct; 7 accordions are scattered, FAQ is not the last H2, "What's next" is); breaking-change risk understated for a 0.0.x/0.1.x pin.
- Fix needed: re-verify against v0.1.1, add closing FAQ with 6-8 items, drop or justify title year.

### assemblyai-review (backlog #423)
- Verdict: minor
- Priority: low
- Checked: AssemblyAI pricing page and STT-3.7 launch post 2026-12-11: $0.21/hr for assemblyai-stt-3-7, +$0.02 speaker labels, $50 no-card credit (~238 hrs), realtime $0.30/hr all match article.
- Wrong/outdated: none found in load-bearing prices. Meta_title carries 2026 but post was tested 2026-11-23 (testedOn present), so year is defensible. LeMUR deprecation 2026-03-31 and $50,000 self-hosted commitment not independently re-verified this pass.
- Missing: FAQ is not the last H2 ("Related articles" follows it); description is 149ch per mechanical flag (borderline length only).
- Fix needed: move Related articles above FAQ so FAQ closes the post.

### assemblyai-vs-deepgram (backlog #424)
- Verdict: minor
- Priority: medium
- Checked: Deepgram pricing page and docs 2026-12-11: $200 no-card credit confirmed; main pricing page lists Nova-3 monolingual streaming at $0.0048/min promotional (= $0.288/hr), multilingual $0.0058/min. AssemblyAI prices as in #423.
- Wrong/outdated: article tables price Deepgram Nova-3 files at $0.26/hr ($0.0043/min) "list price" while its own note says promo is $0.0048/min down from $0.0077; the $0.26 figure traces to Deepgram's SageMaker table, not the main pricing page. $200 credit covers ~694 hrs at $0.288/hr, not ~775 hrs at $0.26/hr. Comparison direction (AssemblyAI cheaper on list) still holds.
- Missing: FAQ not last H2 (Related articles after); title 62ch (over 60).
- Fix needed: reconcile Deepgram rate to the main pricing page ($0.0048/min promo), recompute credit-hours math, move FAQ last.

### coolify-v5-self-hosted-paas-review (backlog #425)
- Verdict: refresh
- Priority: medium
- Checked: Coolify pricing/docs 2026-12-11: Cloud $5/mo base for 2 servers + $3/additional server matches article; 2026-12-11 service catalog shows 359 of 359 services vs article 354+; git ls-remote shows v4.8.0 released 2026-11-28 and v4.7.10 after the article's lastmod.
- Wrong/outdated: title and meta_title sell a "Coolify v5 Review" while the body correctly says v5 is unreleased and latest stable at writing was v4.7.6 (2026-11-19); readers landing for v5 get a v4 review. Version coverage now behind (v4.8.0/, v4.7.7-4.7.10 shipped after lastmod 2026-11-23).
- Missing: no tested-on block; 0 inline images in a dashboard-driven review (install/UI/diff visuals absent); FAQcount0 mechanical flag is a miscount (6 accordions under a closing ## FAQ are present).
- Fix needed: retitle to the v4 line actually reviewed, cover v4.8 changes, add tested-on block and dashboard/install screenshots.

### forgejo-woodpecker-ci-cicd (backlog #426)
- Verdict: minor
- Priority: low
- Checked: Forgejo official release schedule 2026-12-11: 15.0 LTS supported until 15 July 2027 matches article; 17.0 exists; Gitea v28.x confirmed (28.3.0 listed by third-party comparison citing releases).
- Wrong/outdated: none found in pinned versions (Forgejo 15 LTS, Woodpecker v3, node:24-alpine, alpine:3.22 notice dated November 2026).
- Missing: FAQ has 5 items (standard is 6-8); 0 inline images where the Forgejo OAuth-app creation and Woodpecker UI screens would help a first-time reader; no testedOn frontmatter (version-pin notice partly covers it).
- Fix needed: add 1-3 FAQ items and OAuth/UI screenshots.

### openai-whisper-alternatives (backlog #427)
- Verdict: minor
- Priority: low
- Checked: OpenAI deprecations page 2026-12-11: whisper-1, gpt-4o-transcribe, gpt-4o-mini-transcribe and gpt-4o-transcribe-diarize all shut down 2027-02-26; gpt-transcribe $0.0045/min, gpt-live-transcribe $0.017/min, gpt-realtime-translate $0.034/min match article tables. Fish Audio transcribe-2-pro $0.16/hr ($0.06 launch to 2026-12-31) confirmed on fish.audio.
- Wrong/outdated: none found in load-bearing shutdown dates or prices.
- Missing: FAQ accordions exist but there is no closing FAQ H2 ("Related articles" is last); 0 inline images (a cost/accuracy chart would carry the comparison); meta_title year 2026 is fine given testedOn 2026-12-02.
- Fix needed: close with a proper FAQ H2 and add one comparison chart.

### traceway-self-host-guide (backlog #428)
- Verdict: refresh
- Priority: medium
- Checked: git ls-remote tags tracewayapp/traceway 2026-12-11: repo exists (HTTP 200) with backend/v2.1.x and cli/v2.1.x tags beyond the article's backend/v2.0.16; GitHub API was rate-limited this pass so the 1,786-star and MIT claims could not be re-counted live.
- Wrong/outdated: "latest as of this writing: backend/v2.0.16" and ~1,786 stars (late Nov 2026) are superseded by the v2.1 tag lines; guide gives no date-stamp a reader can judge that against beyond lastmod.
- Missing: no tested-on block; 0 inline images (dashboard, project-token screen, first-traces view never shown); FAQ is not last ("Wrapping up" follows it).
- Fix needed: add tested-on block with exact image tags, dashboard screenshots, move FAQ last, refresh version/star claims with a check date.

### transcribe-youtube-video-srt-assemblyai (backlog #429)
- Verdict: minor
- Priority: low
- Checked: AssemblyAI $0.21/hr + $0.02 speaker labels + $0.02 summarization = $0.25/hr matches article cost table (assemblyai.com pricing, 2026-12-11); PyPI yt-dlp latest is 2026.12.6 vs article tested pin 2026.08.19 (honestly framed as "I ran release...").
- Wrong/outdated: none load-bearing; yt-dlp pin is dated but presented as the tested version, not current.
- Missing: FAQ not last H2 (Related articles follows); only 2 inline images for a terminal-output-heavy tutorial (no SRT timing or speaker-SRT output capture).
- Fix needed: move FAQ last; optionally add one terminal-output screenshot.

### fish-audio-api (backlog #430)
- Verdict: minor
- Priority: low
- Checked: fish.audio official TTS API and Transcribe 2 pages 2026-12-11: s3-pro-free free to call (no uptime guarantee), transcribe-2-pro $0.06/audio hr through 2026-12-31 then $0.16, s1 retires 2026-12-31 all match article.
- Wrong/outdated: article states retired s1 is "then served and billed as s3-pro"; Fish's own developers dashboard currently says s1 requests will be served by S2.1 Pro instead. Official pages conflict, so the replacement claim is unverified either way today.
- Missing: FAQ has 10 items (standard 6-8); drama-3 launch price ends 2026-12-14, three days after today, so that row ages immediately.
- Fix needed: trim FAQ to 8, flag the s1 replacement as per TTS pricing page pending Fish clarification, date-stamp launch prices.

### komodo-docker-install (backlog #431)
- Verdict: ok
- Priority: low
- Checked: git ls-remote moghtech/komodo 2026-12-11: v2.3.4 tag exists (release page datetime 2026-10-22) and matches the article's pinned COMPOSE_KOMODO_IMAGE_TAG="2.3.4"; v2.4.0 also exists, released today 2026-12-11T15:34Z, after the article's dated "current as of November 26, 2026" claim.
- Wrong/outdated: none at time of writing; the "latest release" FAQ line goes stale with today's v2.4.0 but is explicitly date-scoped.
- Missing: none notable (FAQ 8 items last, 7 inline screenshots, prerequisites/verify/backup/update sections present; no testedOn frontmatter but body pins version and shows real UI).
- Fix needed: none required; bump pin at next natural edit.

### crafty-controller-docker-install (backlog #432)
- Verdict: ok
- Priority: low
- Checked: GitLab API crafty-controller/crafty-4 releases 2026-12-11: v4.11.1 released 2026-11-18T22:54Z is the newest release returned, matching the article's pinned image registry.gitlab.com/crafty-controller/crafty-4:4.11.1 and dated star/fork counts taken 2026-11-26.
- Wrong/outdated: none found.
- Missing: none notable (FAQ 8 items last, 8 inline images including creation wizard, prerequisites, port-planning and backup sections present).
- Fix needed: none.

### ghostty-themes (backlog #433)
- Verdict: minor
- Priority: low
- Checked: Ghostty 1.4.0 release notes (ghostty.org, 2026-12-11): 100% complete Kitty graphics implementation and 2026-10-27 release corroborate the version frame used for theme/shader claims; exact built-in theme count could not be reproduced from the repo tree this pass (themes are not a plain counted directory in the sparse checkout), so 819 (637 dark + 182 light) is unverified in this audit beyond the article's stated ghostty +list-themes counting method.
- Wrong/outdated: none confirmed wrong.
- Missing: no tested-on/version block near the top for a hands-on config guide (version only appears deep in the FAQ); otherwise complete (FAQ 8 last, 9 images including config-resolution diagram).
- Fix needed: add a "verified on Ghostty 1.4.0" tested-on line near the top; re-count themes at next edit.

### ghostty-vs-kitty (backlog #434)
- Verdict: minor
- Priority: medium
- Checked: git ls-remote tags 2026-12-11: ghostty v1.4.0 and kitty v0.51.1 tags exist, matching the comparison table; Ghostty 1.4.0 release notes confirm full Kitty graphics support. Alacritty 0.17.0 and WezTerm stable-tag claims not re-verified this pass.
- Wrong/outdated: title and meta_title carry "2027" and a "Platform support in 2027" heading, but lastmod is 2026-11-30 and nothing was checked in 2027; violates the year-in-title-only-when-checked rule.
- Missing: dated star chart (2026-11-26) will age silently; no tested-on block for the benchmark claims.
- Fix needed: drop 2027 from title/meta/headings (or retitle without year); keep the dated-stars caveat prominent.

### best-open-source-tts (backlog #435)
- Verdict: minor
- Priority: medium
- Checked: cross-source license checks 2026-12-11: Kokoro-82M Apache-2.0, Chatterbox MIT, Piper OHF fork GPL-3.0, Fish Speech community/research licensing for S2-Pro weights, Qwen3-TTS as the permissive cloning pick all corroborate the article table; VibeVoice-TTS removal (Sep 2025) with Realtime-0.5B MIT rerelease is stated consistently in body and FAQ.
- Wrong/outdated: title and meta_title carry "2027" with lastmod 2026-12-02; nothing was checked in 2027, same year-rule breach as #434.
- Missing: star chart is dated 2026-11-26 (acceptable, but will age); decision flowchart and comparison table already present, FAQ 8 last.
- Fix needed: remove 2027 from title/meta; re-date star counts at next edit.

### Shard 30 findings

# Shard 30 audit findings (checked 2026-12-11)

### pterodactyl-vs-pelican (backlog #436)
- Verdict: wrong-facts
- Priority: high
- Checked: Pelican v1.0.0-rc.4 (Nov 19, 2026) and Pterodactyl v1.15.2/v2.0.0-beta.3 against pelican.dev and pterodactyl.io, 2026-12-11
- Wrong/outdated: "Latest panel release Pelican v1.0.0-rc.4" and "remains a release candidate rather than final 1.0.0" -> Pelican 1.0.0 shipped 9 December 2026 (pelican.dev homepage "Latest release 1.0.0, 9 December 2026", checked 2026-12-11); Pterodactyl panel v1.15.3 (30 Nov 2026), Wings v1.13.6 (1 Dec 2026) and panel v2.0.0 (9 Dec 2026) also supersede the release table (pterodactyl.io updates list, 2026-12-11). 2027 in title/meta although checked 26 Nov 2026.
- Missing: updated production-ready verdict for stable 1.0.0; current release/star/issue numbers
- Fix needed: rewrite release table and "Is Pelican production ready?" for 1.0.0 stable, drop 2027 from title/meta or re-check in 2027

### pterodactyl-docker-install (backlog #437)
- Verdict: minor
- Priority: medium
- Checked: tested panel v1.15.2 / Wings v1.13.5 against pterodactyl.io updates and docs.pterodactyl.io, 2026-12-11; FAQ 8 last, 9 images, prereqs/verify/EULA failure mode present
- Wrong/outdated: guide pins ghcr.io/pterodactyl/panel:v1.15.2 -> v1.15.3 released 30 Nov 2026 was "recommended for all installs" and Wings v1.13.6 followed 1 Dec 2026 (pterodactyl.io, 2026-12-11); pinned version still works but is no longer the current security line
- Missing: tested block lacks OS and test date (versions only, no testedOn frontmatter)
- Fix needed: note 1.15.3/1.13.6 supersede the tested pins and add OS/date to the tested statement

### best-speech-to-speech-models (backlog #438)
- Verdict: minor
- Priority: low
- Checked: GPT-Live-1 $0.05/min active (developers.openai.com model page, 2026-12-11); Gemini 3.8 Live $3/$12 per M audio tokens = $0.005/$0.018 per min (Google AI Studio pricing snippet, 2026-12-11); Telos-Live-1 Full-Duplex-Bench 4.5 vs 8.5 and 2.0 vs 28.0 rows match teloslab.com announcement and Telos X post, 2026-12-11
- Wrong/outdated: none load-bearing found; remaining vendor prices (Qwen, Grok Voice 3.0, ElevenLabs, Amazon Nova) unverified in this audit beyond the three above, each dated 28/30 Nov 2026 in the article and labelled vendor numbers (author states "I did not run any of them")
- Missing: 2027 in title/meta although docs read 28-30 Nov 2026; no hands-on test (disclosed in text)
- Fix needed: remove 2027 from title/meta until re-checked in 2027; keep Nov 2026 price dates

### ladybird-browser-alpha-review (backlog #439)
- Verdict: minor
- Priority: low
- Checked: first alpha 23 Nov 2026 for macOS/Linux (ladybird.org newsletter 30 Nov 2026 and Simon Willison 23 Nov 2026, checked 2026-12-11); Apple-silicon-only, no Windows/Intel Mac in alpha confirmed against lda reports 2026-12-11; FAQ 7 last, 5 images
- Wrong/outdated: none found
- Missing: tested block gives M1 Pro MacBook, 4 tabs and Activity Monitor timing but no macOS version, alpha build number, or explicit test date
- Fix needed: add alpha build/version, macOS version and date to the "How I tested" notice

### orca-vs-t3-code (backlog #440)
- Verdict: wrong-facts
- Priority: high
- Checked: tested versions Orca 1.4.272 / T3 Code 0.1.11 dated 24-25 Nov 2026 in text; T3 Code releases page checked 2026-12-11 (v0.1.14 released 5 Dec 2026, nightly 0.1.16 on 11 Dec 2026); ComputingForgeGeeks December 2026 install of stable 0.1.13 reports the telemetry opt-out stopping both telemetry hosts
- Wrong/outdated: "latest stable is 0.1.11" and FAQ "fix is in nightlies only... Stable 0.1.11 still reads ~/.codex/auth.json and ~/.claude.json" -> stable line moved to 0.1.14 by 5 Dec 2026 (github.com/pingdotgg/t3code/releases/tag/v0.1.14) and December stable builds ship the telemetry fixes, so the nightly-only warning no longer describes what a new install downloads
- Missing: 8 FAQ accordions exist but there is no ## FAQ heading; last H2 is "Which one should you run?", breaking the FAQ-last rule
- Fix needed: update T3 Code version and telemetry-fix status to the current stable, and put the accordions under a final ## FAQ heading

### best-gpu-for-local-llm (backlog #441)
- Verdict: minor
- Priority: medium
- Checked: Arc Pro B60 24GB on 192-bit bus and Radeon AI PRO R9700 32GB on 256-bit bus (ASRock/AMD pages via search, 2026-12-11); R9700 MSRP $1,299 as stated; Amazon prices dated 26 Nov 2026 in article
- Wrong/outdated: Quick picks lists R9700 at $2,359.99 / $73.75 per GB (ASUS Turbo listing) while the ranked table and body use $1,899.99 / $59.37 (PowerColor listing), so the $/GB ranking disagrees with itself; 2027 in title although prices checked 26 Nov 2026
- Missing: 2027 re-check; no hands-on benchmark on this machine (llama.cpp discussion figures are linked and attributed)
- Fix needed: use one R9700 listing consistently in both tables (or label both), drop 2027 until re-checked

### best-home-server-rack (backlog #442)
- Verdict: minor
- Priority: low
- Checked: StarTech 4POSTRACK12U adjustable 22-40 inch depth, 1200 lb capacity (startech.com product page, 2026-12-11); prices dated 26 Nov 2026 in article
- Wrong/outdated: none load-bearing found; Tecmojo/StarTech Amazon prices unverified in this audit beyond the dated in-article check
- Missing: 2027 in title although checked 26 Nov 2026; title 63 chars
- Fix needed: drop 2027 (or re-check in 2027) and trim the title to 60 chars or fewer

### best-poe-switch-for-cameras (backlog #443)
- Verdict: minor
- Priority: low
- Checked: TL-SG1218MP 16 PoE+ ports, 250 W budget (TP-Link datasheet tp-link.com, 2026-12-11); Reolink RLA-PS1 8 PoE+ ports, 120 W (reolink.com, 2026-12-11); 802.3af/at/bt per-port watts in the table match the standards
- Wrong/outdated: none load-bearing found
- Missing: 2027 in title although checked 26 Nov 2026; title 61 chars
- Fix needed: drop 2027 (or re-check in 2027) and trim the title to 60 chars or fewer

### best-smart-glasses (backlog #444)
- Verdict: minor
- Priority: low
- Checked: Ray-Ban Meta Gen 3 launched 23 Sep 2026 at $449, 9 hour battery, same 12 MP/3K camera as Gen 2 (9to5Google 23-24 Sep 2026 and meta.com, checked 2026-12-11); prices dated 26 Nov 2026 in article
- Wrong/outdated: none load-bearing found
- Missing: 2027 in title/meta although checked 26 Nov 2026; title 63 chars; only 3 internal links
- Fix needed: drop 2027 (or re-check in 2027), trim title, add internal links from related posts

### best-ssd-for-nas (backlog #445)
- Verdict: minor
- Priority: low
- Checked: Samsung 990 1TB MZ-V9V1T0B/AM is the budget model with 400 TBW and 3-year warranty, distinct from the 990 Pro 1TB at 600 TBW (B&H spec page and Samsung datasheet via search, 2026-12-11), matching the article; WD Red SN700 2500 TBW/5yr per WD brief cited in article; 870 EVO 2TB 1200 TBW per Samsung
- Wrong/outdated: none load-bearing found; prices dated 26 Nov 2026
- Missing: 2027 in title (2026 in description) although checked 26 Nov 2026
- Fix needed: drop 2027 from title/meta until re-checked in 2027

### best-thunderbolt-5-cables (backlog #446)
- Verdict: minor
- Priority: low
- Checked: OWC 2.0 m active Thunderbolt 5 cable exists (MacRumors 5 Jan 2026 launch at $80; article Amazon price $94.99 dated 26 Nov 2026); passive 0.8 m / active 2 m rule as stated in article, with disclosure that nobody on the site measured throughput
- Wrong/outdated: none load-bearing found
- Missing: 2027 in title although checked 26 Nov 2026; title 64 chars, longest in shard
- Fix needed: drop 2027 (or re-check in 2027) and trim the title to 60 chars or fewer

### geeekpi-vs-tecmojo-10-inch-rack (backlog #447)
- Verdict: minor
- Priority: low
- Checked: DeskPi RackMate T1 is 8U with 200 mm usable depth (DeskPi wiki and printableracks.com, 2026-12-11), matching the article; prices dated 26 Nov 2026, article itself notes every GeeekPi listing carried a Black Friday Deal badge that day
- Wrong/outdated: none load-bearing found, but the 26 Nov 2026 prices were Black Friday prices and will not hold on 2026-12-11
- Missing: 2027 in title although checked 26 Nov 2026; title 62 chars
- Fix needed: re-check prices post-Black-Friday, drop 2027 (or re-check in 2027), trim title

### unifi-travel-router-review (backlog #448)
- Verdict: wrong-facts
- Priority: high
- Checked: UTR is dual-radio Wi-Fi 5 with Teleport binding to a UniFi gateway (Ubiquiti tech specs and store, 2026-12-11); Beryl 7 (GL-MT3600BE) is dual-band Wi-Fi 7 with two 2.5G ports (GL.iNet store, 2026-12-11) but priced $129.99 at GL.iNet official store and on Amazon, verified $129.99 on 17 Nov 2026 (Dealectric), launch $139.99 on 3 Feb 2026 (GL.iNet blog)
- Wrong/outdated: Beryl 7 at $90.99 on 26 Nov 2026 and "within $7 of the UTR / about $7 more than the Beryl AX / for about the same price as a UTR" -> $129.99 official/Amazon price on 2026-12-11 breaks the price-parity verdict; the $90.99 figure is corroborated by no other Nov/Dec source found (settling source: Amazon price history for that listing around 26 Nov 2026). UTR official US store price is $79 (store.ui.com, 2026-12-11) vs the article's dated Amazon $90.59. 2027 in title although checked 26 Nov 2026
- Missing: re-dated prices for UTR, Beryl AX, Beryl 7 and Slate 7; the comparison chart inherits the stale Beryl 7 price
- Fix needed: re-price all four routers, rewrite the price-parity passages and chart, drop 2027 or re-check in 2027

### openbot-review (backlog #449)
- Verdict: minor
- Priority: medium
- Checked: OpenBot personal/noncommercial use free with no locked features, commercial licence and hosted servers paid (openbot.run pricing and download pages, 2026-12-11), matching the article; repository stats dated 27 Nov 2026 in article (11,491 stars, releases to 0.80.0 on 26 Nov 2026) will drift quickly with near-daily releases; FAQ 8 last, 7 images, invite-link disclosure present
- Wrong/outdated: none load-bearing found in pricing/model claims spot-checked
- Missing: testedOn frontmatter says only "macOS on Apple M4 Pro" with no app version or test date, although the review rests on a month of use; title 62 chars
- Fix needed: state the installed OpenBot version and test period in testedOn/near the top, trim title to 60 chars or fewer

### check-post-quantum-tls-ssh (backlog #450)
- Verdict: minor
- Priority: low
- Checked: NSA advisory of 2 Dec 2026 to NSS owners/operators/vendors (nsa.gov press release, 2026-12-11); OpenSSH 10.6 enables hybrid ML-DSA-44 signatures by default and builds on post-quantum kex since 9.x (openssh.org/pq.html and December 2026 guides, 2026-12-11); OpenSSL 3.5 puts X25519MLKEM768 first in the default TLS 1.3 group list (December 2026 guides, 2026-12-11); testedOn complete (Ubuntu 24.04, OpenSSH 10.6p1, OpenSSL 4.0.3, Docker 29.2); CDN/origin split and classical-certificate caveats stated in text
- Wrong/outdated: none load-bearing found
- Missing: meta_title 61 chars, one over the 60-char limit
- Fix needed: shorten meta_title by a few characters only

### Shard 31 findings

### faster-astro-builds-cloudflare-pages (backlog #451)
- Verdict: minor
- Priority: low
- Checked: testedOn Astro 7.4.13 / Node 26.14.0 / Bun 1.3.14 against npm registry 2026-12-11 (astro latest 7.5.1, @astrojs/cloudflare latest 15.0.0); Node 26 matches repo .nvmrc; build-phase timings and cacheKey behavior are the author's dated lab measurements (2026-12-04), internally consistent except the intro line.
- Wrong/outdated: none load-bearing. Intro says the cache cut the build "from 5 min 27 s to 1 min 27 s", while the description, quickAnswer, and phase table say 6 min 8 s cold and 1 min 41 s warm total (1m27s appears to be a subtotal). Align the intro numbers with the table.
- Missing: FAQ is last H2 but has 5 items (standard is 6-8); meta_title is 62 chars (over the 60-char limit).
- Fix needed: add 1-3 FAQ items, trim meta_title to ≤60 chars, reconcile intro timings (5:27/1:27 vs 6:08/1:41).
