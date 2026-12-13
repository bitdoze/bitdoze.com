# Shard 19 audit: rows 271-285

Audit date: 2026-12-11. Method: every article read in full (frontmatter, body, tables, code blocks, imports, FAQ, widgets), mechanical prepass/supplement findings re-verified in the MDX source, load-bearing claims checked against live primary sources dated 2026-12-11. Prior audit entries in `docs/article-audit.md` treated as unverified leads and re-checked independently. No article was edited.

## Shard summary

| Backlog # | Slug | Verdict | Priority |
|---|---|---|---|
| 271 | `hetzner-cloud-review` | wrong-facts | high |
| 272 | `muse-tinyfish-search-fetch` | refresh | medium |
| 273 | `opencode-go-plan` | refresh | medium |
| 274 | `tinyfish-ai-agents-web-search` | refresh | medium |
| 275 | `tinyfish-free-search-coding-agents` | refresh | medium |
| 276 | `best-thunderbolt-5-docks-guide` | refresh | medium |
| 277 | `hetzner-cloud-cost-optimized-plans` | minor | low |
| 278 | `tern-terminal` | minor | low |
| 279 | `use-claude-sonnet-4-5-gpt-5-free` | wrong-facts | high |
| 280 | `convex-self-host` | minor | low |
| 281 | `vibeproxy-ai-subscriptions-guide` | refresh | medium |
| 282 | `carrd-countdown-styling` | refresh | medium |
| 283 | `zerobyte-restic-gui` | minor | low |
| 284 | `best-10-inch-mini-rack` | minor | low |
| 285 | `best-home-assistant-hardware` | minor | low |

Counts: wrong-facts 2, refresh 7, minor 6, ok 0, retire-candidate 0. High priority: #271, #279.

## Per-article findings

### hetzner-cloud-review (backlog #271)
- Verdict: wrong-facts
- Priority: high
- Prior audit: partially confirmed (refresh -> wrong-facts)
- Checked: Live Hetzner cost-optimized page (https://www.hetzner.com/cloud/cost-optimized, 2026-12-11): every CX/CAX plan flagged "not available" / "This product is currently unavailable"; displayed prices are "Price incl. IPv4" (CX23 €5.99 = article's €5.49 + €0.50 IPv4, CX33 €8.99 = €8.49 + 0.50, CAX11 €6.49 = €5.99 + 0.50), so article server prices still match modulo the IPv4-inclusive display. Regular-performance page (https://www.hetzner.com/cloud/regular-performance, 2026-12-11): per-location pricing now — CPX22 NBG1 €19.99 (= article's €19.49 + IPv4) but HEL1 €16.99; CPX02 FSN1/NBG1 €6.49, HEL1 €5.49. Pressroom sidebar (https://www.hetzner.com/pressroom/statement-price-adjustment/, 2026-12-11) lists "Price Reduction: Cloud Servers in Helsinki now 15 percent cheaper, 10th November 2026", explaining the HEL1 delta. Archived Hetzner docs price-adjustment table (web.archive.org capture 2026-05-13 of https://docs.hetzner.com/general/infrastructure-and-availability/price-adjustment/, read 2026-12-11): the April 1 adjustment really happened — CX23 €2.99 -> €3.99, CPX22 €5.99 -> €7.99, CAX11 €3.29 -> €4.49, LB11 €5.39 -> €7.49, Object Storage base €4.99 -> €6.49; the article's own pre-June "Was" column (CX23 €3.99, CPX22 €7.99) is exactly the post-April price set. Feb 23 statement live and says changes hit "both existing products and new orders" starting 1 April 2026. May 27 statement live (200), matches article's June 15 details and exemption list. The docs price-adjustment page itself now returns 404 (curl, 2026-12-11). hcloud CLI latest v1.72.1 and terraform-provider-hcloud latest v1.71.0 (api.github.com/repos/hetznercloud/cli and /terraform-provider-hcloud releases/latest, 2026-12-11) vs article's v1.70.x/v1.70.0 (accurate for October 2026). DigitalOcean Basic 2 vCPU/4GB $24/mo and $4 entry confirmed (digitalocean.com/pricing/droplets, 2026-12-11; per-second billing since 2026-01-01). Em-dash/curly-quote scan prints 0; internal links all resolve per mechanical prepass.
- Wrong/outdated: Central timeline is false: the article says the April 1 increase was "rescheduled" and "the server price adjustment actually took effect on 15 June 2026" — in fact two rounds happened (1 April: CX23 €2.99 -> €3.99 including existing products per Hetzner's Feb statement; 15 June: €3.99 -> €5.49), so the CX line rose ~85% across 2026, not the +30-38% the article repeatedly headlines ("The honest headline is not 'up to 37%'"). Existing servers did NOT fully keep legacy pricing (April round hit existing products). The operator advice "your legacy prices are intact as long as you do not rescale" and the line-59 cross-reference "(That post still frames the increase as 'April 2026' - the date moved to 15 June 2026...)" are both wrong. Load-bearing recommendation is unactionable today: "Buy Cost-Optimized (CX / CAX) without hesitation" — all CX/CAX plans have been unavailable for new orders since at least late Nov 2026 (intermittently since the 26 June 2026 availability notice), unmentioned anywhere in the review. Missing the 10 Nov 2026 Helsinki 15% price cut (CPX22 HEL1 €16.99 vs NBG1 €19.99 incl. IPv4) and the IPv4-inclusive price display change. Dead external link: the GE-D9256 docs page now 404s.
- Missing: No `## FAQ` H2 at all (ends on "## Conclusion" then button/notice); 0 inline images in a 5,300-word review with a console/interface section; no tested-on block near top naming benchmark dates/versions (the Oct 2026 dating is buried mid-article); cover is legacy JPEG not WebP; hcloud CLI/Terraform pins stale (v1.72.1/v1.71.0 current).
- Fix needed: Rewrite the timeline to the two real rounds (1 Apr: cloud €2.99->€3.99 CX23 including existing products, also LBs/Object Storage; 15 Jun: ->€5.49 new orders/rescales) and drop the "rescheduled" framing and the line-59 cross-ref; recompute the percentage headlines across both rounds; add a prominent availability warning that CX/CAX are unorderable as of the re-check date with the API/15-minute-restock workaround, and re-point the recommendation (cheapest orderable EU shared plan, Helsinki pricing); add the Helsinki -15% (Nov 10) and price-includes-IPv4 notes; replace or remove the dead GE-D9256 docs link; bump hcloud/Terraform versions or de-pin; add FAQ (6-8) as last H2 and 2-3 console/pricing screenshots; convert cover to WebP.

### muse-tinyfish-search-fetch (backlog #272)
- Verdict: refresh
- Priority: medium
- Prior audit: partially confirmed (refresh -> refresh)
- Checked: TinyFish docs (https://docs.tinyfish.ai/tinysearch/reference.md and /tinyfetch/reference.md, 2026-12-11): Search free Hobby 30 req/min + 12,000/day, Fetch free 150 URLs/min + 1,000 URLs/day, fetch batches up to 10 URLs — all match the article. TinyFish now ships seven products (TinySet added since the article; docs.tinyfish.ai index, 2026-12-11). Composio free tier confirmed: composio.dev/pricing/platform (2026-12-11) Hobby $0 includes "2,000+ app toolkits" and 100,000 tool calls/mo — so the article's "~100,000 requests/month" IS correct for the platform/SDK surface (prior audit's "unverified" is corrected), though the consumer surface composio.dev/pricing/for-you shows Free at only 10,000 tool calls/month, so the unqualified claim depends on which plan surface a Muse signup lands on. Tool catalog size: composio.dev/toolkits (2026-12-11) shows "All toolkits 2225" and markets "20,000+ tools" — the article's "1,600+ tools" understates the current catalog. Muse premise confirmed: Meta Help Center (meta.com/help/superintelligence/1687253048996149, updated within 2 weeks of 2026-12-11) documents Muse Connectors; third-party coverage (parallel.ai/articles/meta-muse-custom-integrations, 2026-11-22) confirms custom connectors, secure credential storage and the ask-to-connect flow the article describes. Em-dash scan: 35 lines contain em dashes in prose (grep, 2026-12-11). Monitor "$0.005/run" price not verified against a live TinyFish Monitor pricing page; unverified.
- Wrong/outdated: "roughly 1,600 tools"/"1,600-tool catalog" (x4 incl. Bottom line and Related articles) is stale — Composio now advertises 2,000+ toolkits (2,225 listed) and 20,000+ tools. The free-tier claim needs the plan-surface caveat (100k platform SDK vs 10k "for you"). Settings path "Settings → Connections → Connected" does not match Meta's documented "Settings → Connectors" naming; unverified which the app shows.
- Missing: 42 em dashes in prose per prepass (35 lines, hard style rule); FAQ has only 5 items and is not last (## Bottom line and ## Related articles follow it); no tested-on block (Muse build/date, connector versions) for a hands-on walkthrough; 0 inline images although the connector card/secure form is exactly the screen a reader must recognize; title uses title case ("Extend Muse AI With Custom MCPs") rather than sentence case; TinySet addition missing from the TinyFish feature picture (minor drift).
- Fix needed: Replace all em dashes; update Composio numbers to vendor-current (2,000+ toolkits/20,000+ tools) with a check date and add the 100k-vs-10k plan-surface caveat; expand FAQ to 6-8 items and make it the last H2 (move Bottom line/Related articles before it or fold them); add a tested/dated block (Muse connector flow tried on date X); capture 2-3 connector-card/settings screenshots; sentence-case the title; correct the settings path if the app indeed says Connectors.

### opencode-go-plan (backlog #273)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: OpenCode Go docs (https://opencode.ai/docs/go/, 2026-12-11): Go $10/month, Go Plus $40/month, Go Teams $20/member — match article; 5-hour limit 20% of monthly allowance, weekly 50% — match; validated-client list (Hermes v0.21.6+ PR #101864, Claude Code, Codex, ZCode, Pi, jcode, OpenClaw) consistent with the article. Live model list (curl https://opencode.ai/inference/go/v1/models, 2026-12-11): 37 entries of which 31 chat models, so the "31 models" headline is still numerically right, but composition turned over — present now but missing from the article: Kimi K3.1 Pro, Qwen4 Max, MiniMax M3.1 Flash, Beam Contributor, Iceman Contributor Free, SubQ Savant 1.4 Free, Muse Ember 1.1 Free, Hy4 flash; absent now but still in the article's roster/request table: Cat Jam Free, Space Bunny, Hy3, GLM-5.2, MiMo-V2.5/V2.5-Pro, Kimi K2.7 Code, Kimi K2.6, LongCat-2.0 (superseded by LongCat-2.5), MiniMax M2.7. Retention table in the same docs (2026-12-11): Gemini 4 Argon keeps requests 55 days (not mentioned in the article), Beam Contributor and Muse Ember 1.1 Free retain 30 days; no Cat Jam entry exists anymore. New since the article: 3/6/12-month Go terms at 5/7.5/10% discount and gift-Go (docs Billing cycles section, 2026-12-11). Weekly cap resets Monday 00:00 UTC per docs, not "every 7 days" as the FAQ accordion says.
- Wrong/outdated: Roster table and request-count table contain rows for at least 9 dropped models (incl. MiniMax M2.7, which the article recommends as "my default for day-to-day agent work" in three places, and Cat Jam Free, cited as a fallback that "still works" when paid caps hit) while missing 8+ current models — the tables are the core value of the review and now mislead. "Grok 4.7/4.6" — 4.6 no longer listed. Weekly-reset description wrong in detail. The retention sentence omits Gemini 4 Argon's 55-day retention.
- Missing: No `## FAQ` H2 (4 faq accordions sit inside "## How it compares to managing your own keys"; article ends on Related articles) and only 4 questions vs 6-8; 0 inline images for a review of a Console-driven subscription product; no checked-on/tested block near top despite dated in-body checks (GLM-5.4 row dated 2026-12-04); title 67ch over 65 and title case ("Review ... Limits & Models" capitals); multi-month billing terms and gift-Go not covered; verified-client versions drift (article says Hermes "PR #101864 merged after v0.21.0", docs now say update to v0.21.6+).
- Fix needed: Re-pull the live roster from https://opencode.ai/inference/go/v1/models and rebuild both tables (drop the 9 dead rows, add Kimi K3.1 Pro/Qwen4 Max/MiniMax M3.1 Flash/Beam/Iceman/SubQ/Muse Ember/Hy4 flash), re-date the check; fix the recommendation paragraphs that point at MiniMax M2.7 and Cat Jam Free; correct weekly reset to Monday 00:00 UTC and add Gemini 4 Argon 55-day retention; add the 3/6/12-month pricing table and gift-Go note; promote the accordions into a proper last-H2 FAQ with 6-8 questions; add a checked-on block near the top; trim title under 65ch in sentence case; add 1-2 Console screenshots.

### tinyfish-ai-agents-web-search (backlog #274)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: TinyFish docs (https://docs.tinyfish.ai/choose-a-product.md and /tinysearch/reference.md + /tinyfetch/reference.md, 2026-12-11): Search free 30/min + 12,000/day, Fetch free 150 URLs/min + 1,000 URLs/day, 10 URLs/request, TinyAgent $0.016/step, TinyBrowser $0.002/browser-minute, TinyMonitor $0.005/completed run + underlying call, TinyResearch $2 deep/$3 max, TinySet $0.10/row — every price in the article matches the vendor docs. Product count drifted: docs now list SEVEN products (TinyAgent, TinyResearch, TinySearch, TinyFetch, TinyBrowser, TinyMonitor, TinySet per docs.tinyfish.ai index, 2026-12-11) vs the article's "eight products" — TinyAnswer is absent from the entire docs index, though the endpoint api.answer.tinyfish.ai still responds (HTTP 401 MISSING_API_KEY probe, 2026-12-11), so it exists but is undocumented/de-emphasized. Packages live: @tiny-fish/cli 0.59.0, @tiny-fish/sdk 0.11.1, pi-tinyfish 0.1.1 on npm, tinyfish 0.11.1 on PyPI, tinyfish-io/tinyfish-cookbook repo HTTP 200 (registries and github.com, 2026-12-11). New undocumented-in-article surface: TinyVault/TinyProfile password-manager logins, Machine Payments Protocol agent self-top-up, Organizations, and a Google Custom Search migration guide (docs index, 2026-12-11). New accounts start with $8 wallet and student/startup program claims not re-verified (not in public docs); unverified.
- Wrong/outdated: "TinyFish now ships eight products" — the vendor's own docs now present seven; the TinyAnswer section describes a product the vendor no longer documents (endpoint still live). Everything else checked was accurate.
- Missing: No `## FAQ` H2 at all (article ends with Related articles / Next steps); no tested-on block near top ("using for months" prose, no versions/dates); title 67ch over 65 and meta_title is a cut-down variant ("...for AI"); heavy overlap with tinyfish-free-search-coding-agents (#275, same product, same setup, same lastmod 2026-11-27) — cannibalization risk; wallet $8/programs claims undated and unsourced; no coverage of Vault/TinyProfile (the current headline feature for login-walled automation) or MPP.
- Fix needed: Add `## FAQ` as last H2 with 6-8 items (402/429 behavior, reset time, batching, MCP vs CLI, key safety); correct the product count to seven and either drop TinyAnswer or label it undocumented/legacy; add tested-on block (agents + versions + date); trim title under 65ch and rewrite meta_title so it is not a truncated clone; decide the merge/differentiation plan with #275 (this one as the review, the other as the setup guide) and cross-link accordingly; consider a Vault/TinyProfile subsection on refresh.

### tinyfish-free-search-coding-agents (backlog #275)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: Same TinyFish docs verification as #274 (docs.tinyfish.ai reference pages, 2026-12-11): 30 search/min, 12,000/day, 150 fetch URLs/min, 1,000 URLs/day free allowances all match; TinyAgent/TinyBrowser/TinyMonitor/TinyResearch/TinySet prices in the tables match vendor docs exactly. TinyAnswer again present in the article but absent from the vendor's docs index (endpoint live, HTTP 401 without key, 2026-12-11). pi-tinyfish 0.1.1, @tiny-fish/cli 0.59.0, @tiny-fish/sdk 0.11.1, pypi tinyfish 0.11.1 all live (registries, 2026-12-11). tinyfish.ai/pricing live (308 to current pricing, 2026-12-11). Brave Search API comparison checked: current Brave pricing (api-dashboard.search.brave.com/documentation/pricing, 2026-12-11) is prepaid $5/1,000 requests with $5 free monthly credits — the article's "free tier (2,000 queries/month)" reflects Brave's older plan (brave.com blog updated Oct 2025) and is at best stale. MCP server URL claim ("the old https://mcp.tinyfish.ai URL is stale") not independently testable; the agent.tinyfish.ai/mcp URL matches vendor docs.
- Wrong/outdated: Brave Search API free-tier figure outdated (now $5 monthly credit prepay model, not 2,000 free queries/month). TinyAnswer described as a current product though TinyFish de-documented it. meta_title "Free Web Search for AI Coding Agents: TinyFish Search +" is literally truncated mid-phrase on a dangling "+" — an explicit frontmatter rule violation.
- Missing: No `## FAQ` H2 at all — the four Q&A accordions use `group="alternatives"` inside the comparison section and the article ends on Related articles; title 73ch over 65; no tested-on block; near-total overlap with #274 (same dashboard-stat images, same comparison table, same CLI instructions, same Monitor/Research numbers, same lastmod 2026-11-27) — the two posts cannibalize each other; no Vault/TinyProfile coverage.
- Fix needed: Rewrite meta_title to a complete, non-truncated sentence-case string; convert the alternatives accordions into a real last-H2 FAQ with 6-8 questions; update or remove the Brave comparison numbers with a check date; label TinyAnswer undocumented/legacy or drop it; trim title under 65ch; execute the merge/differentiation decision with #274 (keep this one as the pure setup guide, strip the review-style "what I like" duplication, or consolidate into one canonical post with a redirect); add a tested-on block.


### best-thunderbolt-5-docks-guide (backlog #276)
- Verdict: refresh
- Priority: medium
- Prior audit: partially confirmed (minor -> refresh)
- Checked: CalDigit TS5 Plus $499.99 confirmed (https://www.caldigit.com/introducing-the-caldigit-ts5-ts5-plus/, 2026-12-11); Kensington SD5000T5 EQ page (https://www.kensington.com/p/products/device-docking-connectivity-products/laptop-docks-usb-accessories/sd5000t5-eq-thunderbolt-5-triple-4k-docking-station-with-140w-pd-windowsmacos/, 2026-12-11) now reads "This product is no longer available. Price $299.99 Discontinued. Expected in stock 02/10/2027"; article prices verified notice dated 2026-10-17 in body; internal links spot-checked against src/content/posts and canonical map, none broken (2026-12-11).
- Wrong/outdated: Budget anchor Kensington SD5000T5 EQ is vendor-discontinued/backordered while article presents it as the certified under-$350 anchor and "lowest price with TB5 certification" pick. At least 11 `{/* VERIFY: ... */}` editorial comments remain in published MDX (lines 145, 217, 312, 330, 422, 439, 460, 476, 496, 511, 547, 583, 598), including an iVANKY 96W vs 140W host-charge discrepancy and unconfirmed street prices (OWC ~$320, Anker ~$390, ~€420/$460) presented in tables. Cover is legacy JPG not WebP.
- Missing: FAQ heading is "Thunderbolt 5 dock FAQ" not exact `## FAQ`, has 9 items (over 8 max) and is not last (Final recommendations and Where to buy follow); title 58ch and description 152ch are within limits but title year 2026 rests on the 2026-10-17 price check only; no testedOn (listicle, correctly no quickAnswer); visuals otherwise adequate (12 inline images).
- Fix needed: Add discontinued/backordered note to SD5000T5 EQ or replace the budget anchor, repoint /go/kensington-sd5000t5/ once EQ SKU is confirmed (article's own line-145 note says redirect lands on non-EQ K35201NA); resolve or remove every VERIFY comment and confirm iVANKY host charging, OWC/Anker/Dell prices before republishing them; cut FAQ to 8, retitle to `## FAQ` and move it last; convert cover to WebP.

### hetzner-cloud-cost-optimized-plans (backlog #277)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Hetzner cost-optimized page (https://www.hetzner.com/cloud/cost-optimized, 2026-12-11): CX/CAX rows flagged "not available"/"currently unavailable", consistent with article's October 2026 unorderable status and CX23 EUR5.49 excl. IPv4; article's dated "Checked October 20, 2026" notice and June 2026 two-hike framing verified in body; internal links checked against posts/canonical map, none broken (2026-12-11).
- Wrong/outdated: none found on prices/availability at check date.
- Missing: FAQ (6 group="faq" items under "Frequently asked questions") is not last (Conclusion follows) and heading is not exact `## FAQ`; title 77ch over 65 limit; retired `vps` tag in frontmatter; 2 inline images adequate for a pricing post; no testedOn/quickAnswer (pricing guide, acceptable); description 157ch within limit.
- Fix needed: Move FAQ to last H2 and retitle to `## FAQ`; shorten title under 65ch in sentence case; replace retired `vps` tag with a specific tag (e.g. hetzner/cloud); keep the availability warning dated on next touch.

### tern-terminal (backlog #278)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Stencil Tern page (https://stencil.so/tern, 2026-12-11) confirms "CLOSED BETA", waitlist, Rust-native, WebGPU browser client; article claims (daemon sessions, git/SQLite/Jupyter/kanban blocks, `tern remote serve`/`web serve`, 151 ms p95 attributed to Stencil) match vendor positioning; 17 inline screenshots present and captioned; internal links verified, none broken (2026-12-11).
- Wrong/outdated: none found. Performance figures (151 ms p95, 153 ms reopen) are vendor claims the article attributes to Stencil; MiniMax M4 pricing aside is dated in-body (2026-12-03).
- Missing: FAQ (6 items) is not last (Verdict follows); no testedOn block or beta build/version/date near top for a hands-on review ("after a few hours inside it" only); title 61ch but capitalised "Is" mid-title departs from sentence case; description 155ch acceptable.
- Fix needed: Add tested-on line (date, platforms, beta build if shown in app); move FAQ after Verdict or retitle Verdict so FAQ is last `## FAQ`; sentence-case the title on refresh.

### use-claude-sonnet-4-5-gpt-5-free (backlog #279)
- Verdict: wrong-facts
- Priority: high
- Prior audit: confirmed (wrong-facts -> wrong-facts)
- Checked: Antigravity model removal 2026-12-01 (https://9to5google.com/2026/12/01/google-antigravity-argon-flash, 2026-12-11; https://antigravity.google/docs/models/, 2026-12-11): Gemini 3.8 Flash/Gemini 4 Argon and GPT-OSS leave personal plans, Claude access narrowed to Sonnet/Opus 5.5 on paid tiers. GitHub Copilot Free (https://docs.github.com/en/copilot/get-started/plans and https://github.com/features/copilot/plans, 2026-12-11): 2,000 completions/month, auto selection, AI-credit pool, matches article. Gemini 3.1 Pro pricing (https://models.litellm.ai/models/gemini-3.1-pro-preview, 2026-12-11): $2/$12 per 1M tokens up to 200k, higher above, third-party listing of Google AI Studio pricing.
- Wrong/outdated: Method 4 and the opening promise "Google Antigravity $0 Individuals plan with Gemini 3.8 Flash, Claude Sonnet/Opus 4.6 thinking, and GPT-OSS-120b" (table lines ~330-345 and Notice) are false after 2026-12-01: those models were removed from personal/Individuals plans (3.8 Flash Enterprise-only). Gemini 3.1 Pro line "API preview pricing is $2/$10 only through 2026-11-30, then it doubles to $4/$20 on 2026-12-01" misstates live tiered $2/$12 (<=200k) / $4/$18 (>200k) pricing. "Last verified: October 2026" (2026-10-20) stamp now predates and hides the December removals.
- Missing: No `## FAQ` H2 at all (3 accordions inside other sections, ends on Conclusion); title model names (Sonnet 5.5, GPT-6, Gemini 3.1) and "5 ways" count depend on the dead Method 4; 2 inline images only; AgentRouter ~$200 claim labelled unverified in article, still unverified.
- Fix needed: Rewrite or drop Method 4 to the post-2026-12-01 Antigravity lineup and update intro/comparison table/console copy everywhere the free model list repeats; correct Gemini 3.1 Pro pricing to tiered $2/$12 and $4/$18 with check date; re-date the verified box only after re-checking every method (Droid, Devin, AgentRouter, Copilot); add last-H2 `## FAQ` with 6-8 items; consider retitling if a method is dropped.

### convex-self-host (backlog #280)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: npm `convex` latest 1.51.2 (https://registry.npmjs.org/convex/latest, 2026-12-11) vs article's "1.47.0 as of October 2026"; Convex pricing (https://www.convex.dev/pricing, 2026-12-11): Professional $25/developer/month present, article Free 0.5GB/1M function calls consistent with prior Dec check; FAQ is 8 group="faq" items under "Frequently Asked Questions" and is last H2; prerequisites, backups, troubleshooting and security sections present in body; internal links verified, none broken (2026-12-11).
- Wrong/outdated: npm pin "1.47.0 as of October 2026" (intro and line ~650 "npm install convex@latest (1.47.0 as of October 2026)") superseded by 1.51.2. "~12,700 GitHub stars" and "~1.1M weekly downloads" unverified at 2026-12-11 check.
- Missing: No testedOn block near top (versions appear late, ~line 650 of 1130); 0 markdown inline images (2 inline SVG diagrams only) for a two-path Dokploy/Compose deploy where dashboard/first-run screens would help; title year 2026 justified by October 2026 check but will stale; heading is "Frequently Asked Questions" not exact `## FAQ`; description 154ch, title 56ch acceptable. No quickAnswer/timeToComplete though a hands-on guide could carry them.
- Fix needed: Bump npm pin to current at re-check or de-pin to "latest at check date"; re-verify or drop star/download counts; add testedOn block; add 2-3 real screenshots (Dokploy deploy, Convex dashboard/self-host admin); retitle FAQ heading to `## FAQ`.

### vibeproxy-ai-subscriptions-guide (backlog #281)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: automazeio/vibeproxy tags (git ls-remote, 2026-12-11) reach v1.8.396, GitHub latest release v1.8.358 on 2026-11-05 (https://api.github.com/repos/automazeio/vibeproxy/releases/latest, 2026-12-11), both past article's v1.8.341 (2026-10-21); upstream README (https://raw.githubusercontent.com/automazeio/vibeproxy/main/README.md, 2026-12-11) lists providers Claude Code, ChatGPT, Gemini, Kimi, Qwen, Antigravity, Z.AI GLM; Copilot multiplier table not re-verified against current Copilot AI Credits docs (unverified).
- Wrong/outdated: Article pins v1.8.341 with DMG ~34MB, SHA-256 and notarization details for that superseded build; install/verify instructions now describe an old download. Provider list omits Antigravity, which upstream README includes. Settings/provider wording dated 2026-10-21.
- Missing: No testedOn block (macOS/tool versions tested unstated); FAQ 9 group="faq" items (over 8) and not last (Conclusion follows, heading "Frequently asked questions"); only 1 inline markdown image in ~5,900 words; 30 absolute bitdoze.com body links instead of relative same-locale links (all targets resolve, verified 2026-12-11, but style drift); no timeToComplete for a setup guide.
- Fix needed: Re-date version/download section to current release or make checksum/size checks version-relative ("download latest, verify its .sha256"); add Antigravity provider; add testedOn block (macOS versions, VibeProxy build, tool versions); trim FAQ to 8, retitle `## FAQ`, move last; convert absolute bitdoze.com links to relative; re-verify Copilot multiplier table or label undated.

### carrd-countdown-styling (backlog #282)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: Carrd Pro pricing (https://carrd.co/pro, 2026-12-11): $19/year Standard present, matches article's Pro Standard embed gate; article code designs (card, dark, circular, flip clock, inline) read in full, UTC-safe date handling explained; internal link targets (incl. absolute bitdoze.com URLs) verified against posts/canonical map, none broken (2026-12-11).
- Wrong/outdated: Expired promo aside at line 48 "*Black Friday 2026: Carrd Pro is 40% off with code BF2026*" still shown on 2026-12-11, and that line carries the post's 1 prose em dash. No pricing error found on $19/year.
- Missing: 0 rendered previews/screenshots of the five visual designs (2 inline SVG diagrams only): reader cannot see card/rings/flip-clock designs before pasting code, the core decision of the post. FAQ (8 items) bundled under "Troubleshooting and FAQ" and not last (Conclusion follows). 28 absolute bitdoze.com links vs 1 relative counted in prepass. No testedOn (browser/Carrd plan tested unstated; acceptable for code post but a check date exists only in prose).
- Fix needed: Add a rendered screenshot/preview per design (5); remove BF2026 aside and the em dash; split FAQ into its own last `## FAQ` H2 with 6-8 items; convert absolute links to relative same-locale paths.

### zerobyte-restic-gui (backlog #283)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: nicotsx/zerobyte tags (git ls-remote, 2026-12-11): latest plain release v0.46.0 (also v0.45.1), past article's v0.43.2 (2026-10-03); article correctly discloses screenshots are December 2025 UI and flags APP_SECRET (since v0.23.0) / BASE_URL (since v0.24.0); prerequisites, restore verification (`diff -r` check), upgrade and hardening sections present; internal links verified, none broken (2026-12-11).
- Wrong/outdated: "current stable line is v0.43.2" and all compose/Dokploy pins `ghcr.io/nicotsx/zerobyte:v0.43` are two-to-three releases behind at check date; upgrade guidance stops at v0.43.
- Missing: FAQ (6 items) not last (Final thoughts follows); screenshots predate v0.43 sidebar/Activity UI the article itself mentions (4 inline images, otherwise adequate); no testedOn block despite Docker/Dokploy versions being testable; title year 2026 justified by October 2026 re-check.
- Fix needed: Bump pins/upgrade section to current release after checking its changelog for new required vars or breaking changes; refresh 1-2 screenshots to current UI; move FAQ last as `## FAQ`; add testedOn line.

### best-10-inch-mini-rack (backlog #284)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: DeskPi RackMate wiki (https://wiki.deskpi.com/rackmate, 2026-12-11) confirms RackMate T1/T2/T0 model line the depth figures cite (T1 ~210mm internal, T2/T0 Plus 260mm frames); article prices dated 2026-10-23 in body (T1 $119.99, T2 $149.99, T0 Plus $71.99, Tecmojo 9U $119.90/4U $59.90); build totals arithmetic spot-checked ($127.97/$773.44/$832.43); internal and /go/ links verified, no unknown /go/ slugs (2026-12-11). Amazon spot price for T1 not independently re-fetched (prior Dec check only).
- Wrong/outdated: none found on spot-checked specs/prices as dated.
- Missing: 0 inline images in a hardware buying guide (no rack/product photos beyond cover; AmazonProduct widgets embed remotely but no in-article visuals); title 72ch over 65, description 139ch is fine but meta_title diverges from title; FAQ 6 items and last: correct; year justified by Oct 2026 price check; no testedOn (buying guide, correctly no quickAnswer); first-person "What I'd buy" section is opinion, acceptable.
- Fix needed: Add product photos (T1 front/rails, cable-depth/clearance shot); shorten title under 65ch; re-check Amazon prices on next touch and keep the dated-price notice.

### best-home-assistant-hardware (backlog #285)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Home Assistant Green official page (https://www.home-assistant.io/green/, 2026-12-11) is the article's cited source for the $199 MSRP vs $219 Amazon framing (article explicitly notes the gap, so no correction); Frigate detector guidance and HA voice tiers as cited in body (docs.frigate.video, home-assistant.io); internal and /go/ links verified, no unknown slugs, none broken (2026-12-11). Pi 5 16GB "$385 after November 2026 hike" and Beelink EQ14 $369 not independently re-verified 2026-12-11 (unverified in article for Dec).
- Wrong/outdated: none confirmed. 2 prose em dashes in file (hard style rule).
- Missing: 0 inline images for a hardware comparison (Green/mini PC/Pi photos would help; AmazonProduct images remote only); title 71ch over 65, description 148ch within the 160 limit; FAQ 6 items and last: correct; year justified by 2026-10-23 dated price check; no testedOn (buying guide, acceptable).
- Fix needed: Remove 2 em dashes; shorten title under 65ch; add 1-2 hardware photos; re-verify Pi 5 and EQ14 prices on next touch and keep dated-price notice.

15 of 15 posts checked; missing: none
