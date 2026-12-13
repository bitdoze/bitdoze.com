# Shard 02 audit report (backlog rows 16-30)

Audit date: 2026-12-11. Auditor: Audit02. Method: every article read in full (frontmatter, body, tables, code blocks, FAQ, widgets), mechanical measurements recomputed locally, load-bearing claims checked against live primary sources dated 2026-12-11 (npm registry, OpenRouter models API, vendor pricing/docs pages, GitHub releases and tags, nodejs.org dist index, ICANN board minutes, Chrome for Developers, W3C webextensions tracker). Prior audit entries in `docs/article-audit.md` treated as unverified leads and re-checked independently. No article was edited.

## Shard summary

| # | Slug | Verdict | Priority | Prior verdict | Prior audit |
|---:|---|---|---|---|---|
| 16 | asus-rog-strix-oled-xg32ucwg-review | ok | low | ok | confirmed (ok -> ok) |
| 17 | choose-domain-name | minor | low | ok | corrected (ok -> minor) |
| 18 | cloudpanel-varnish-cache | minor | low | minor | confirmed (minor -> minor) |
| 19 | pangolin-cloudflare-tunnels-alternative | minor | low | minor | confirmed (minor -> minor) |
| 20 | coolify-vs-dokploy-vs-kamal-2 | minor | low | minor | confirmed (minor -> minor) |
| 21 | best-cheap-models-hermes-agent | wrong-facts | high | wrong-facts | partially confirmed (wrong-facts -> wrong-facts) |
| 22 | codex-app-any-model | minor | low | ok | corrected (ok -> minor) |
| 23 | hermes-dashboard-guide | refresh | medium | refresh | confirmed (refresh -> refresh) |
| 24 | s3-bucket-filesystem-vps | ok | low | ok | confirmed (ok -> ok) |
| 25 | block-ads-manifest-v3-nextdns | ok | low | ok | confirmed (ok -> ok) |
| 26 | tanstack-start-bunny-database-drizzle | ok | low | ok | confirmed (ok -> ok) |
| 27 | astro-db-bunny-database | ok | low | ok | confirmed (ok -> ok) |
| 28 | vercel-eve-ai-agent | refresh | medium | refresh | confirmed (refresh -> refresh) |
| 29 | monitor-cpu-usage-and-send-email-alerts-in-linux | minor | low | ok | corrected (ok -> minor) |
| 30 | install-nodejs-using-nvm-macos-ubuntu | ok | low | ok | confirmed (ok -> ok) |

Shard totals: 6 ok, 6 minor, 2 refresh, 1 wrong-facts, 0 retire-candidate. Prior shard totals were 9 ok, 3 minor, 2 refresh, 1 wrong-facts; three posts move from ok to minor, all on Title Case titles the prior audit did not flag.

Cross-cutting findings:

- Title Case titles violating the sentence-case hard constraint (AGENTS.md) appear on choose-domain-name, codex-app-any-model and monitor-cpu-usage-and-send-email-alerts-in-linux (full Title Case, verdict-driving), and in milder form on cloudpanel-varnish-cache ("Setup Guide"), coolify-vs-dokploy-vs-kamal-2 ("Pick Your Self-Hosted PaaS"), best-cheap-models-hermes-agent ("Models", "Tokens"), hermes-dashboard-guide, tanstack-start-bunny-database-drizzle ("Todo App") and vercel-eve-ai-agent.
- All 15 posts pass the mechanical pre-pass: FAQ is the last H2 with 6-8 questions everywhere, zero broken internal links, zero prose em/en dashes or curly quotes outside code, no missing image files.
- None of the 15 posts sets the optional `testedOn`, `quickAnswer` or `timeToComplete` frontmatter. The hands-on guides do state versions and check dates in prose near the top, so this is an enhancement gap, not a defect.
- Two posts keep legacy JPEG covers predating the SVG-to-WebP cover system: monitor-cpu-usage-and-send-email-alerts-in-linux (`cpu_monitoring.jpeg`) and install-nodejs-using-nvm-macos-ubuntu (`2210/nodejs_install.jpeg`). Optional cleanups, not verdict-driving.

## Per-article findings

### asus-rog-strix-oled-xg32ucwg-review (backlog #16)
- Verdict: ok
- Priority: low
- Prior audit: confirmed (ok -> ok)
- Checked: ASUS official spec page (rog.asus.com/monitors/27-to-31-5-inches/rog-strix-oled-xg32ucwg/spec/, checked 2026-12-11) independently confirms the article's load-bearing specs: 31.5in WOLED panel, 3840x2160, refresh rate max 165Hz at UHD and 48-330Hz at FHD in dual mode (signal-frequency table), TrueBlack Glossy surface, 0.03ms GTG, 1,300 cd/m2 HDR peak, 99% DCI-P3, 10-bit, USB-C Power Delivery 15W, DisplayPort 1.4 DSC x1 plus HDMI 2.1 x2, KVM switch, Neo Proximity Sensor, DisplayHDR 400 True Black (product page). ASUS press release (press.asus.com, May 14 2025) confirms the dual-mode 4K@165Hz / FHD@330Hz positioning. Hands-on framing in the article is dated (first weeks before 2025-09-26, MacBook Pro M1), ratings table present, no invented prices. Title 57 chars, meta_title 53, both sentence case. FAQ is the last H2 with 6 items.
- Wrong/outdated: none found.
- Missing: none notable. One inline photo plus an embedded video review; thin for a hardware review but consistent with what can be captured for a monitor, and the cover is a .jpg, which is allowed for gadgets posts.
- Fix needed: none.

### choose-domain-name (backlog #17)
- Verdict: minor
- Priority: low
- Prior audit: corrected (ok -> minor)
- Checked: the article's most specific load-bearing claim is verbatim accurate: ICANN Board resolution 2026.06.07.04 at the 7 June 2026 regular meeting "adopts the Recommendations" of the Transfer Policy Review Working Group and "directs ICANN's President and CEO ... to implement the Recommendations" (icann.org approved-resolutions page for 07-06-2026, checked 2026-12-11). The article's framing (60-day rules still from the current Transfer Policy, registrars rolling changes out over time) matches the resolution's implementation language. Registrar comparison table is qualitative (no prices), dated 2026-11-23 in the article, and consistent with the stable documented positions of Cloudflare Registrar (at-cost, must use Cloudflare nameservers), Porkbun (free WHOIS privacy except TLDs that disallow it) and Namecheap (promo vs renewal pricing). EPP/auth-code five-calendar-day rule, 60-day transfer-lock rules, registrant verification and the gTLD lifecycle day counts are attributed to ICANN pages and unchanged. RDAP expiry-check script, transfer walkthrough, failure modes (reseller vanishes, shared account, redemption fees) all present. FAQ last with 8, 4 inline images including a lifecycle diagram.
- Wrong/outdated: none found.
- Missing: title and meta_title are full Title Case ("How to Choose a Domain Name and Register It the Right Way"), violating the sentence-case hard constraint; this is the only defect and the reason for minor.
- Fix needed: rewrite title and meta_title in sentence case (for example "How to choose a domain name and register it the right way"). No content work needed.

### cloudpanel-varnish-cache (backlog #18)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: CloudPanel changelog (cloudpanel.io/docs/v2/changelog, checked 2026-12-11): v2.5.4 (2026-07-01) is still the latest release, matching the article's "current release is 2.5.4 (July 2026)". The changelog also shows v2.5.3 added PHP 8.5 support, so the PHP line has moved on since the article's migration snippet was written. CloudPanel docs still document the turn-key Varnish integration, the per-site settings page and `/etc/varnish/default.vcl`. Guide covers prerequisites, hit/miss verification with curl, failure modes and rollback. FAQ last with the required count, 3 inline images.
- Wrong/outdated: the pre-2.1 legacy migration one-liner runs `php8.1 /tmp/enable-varnish.php`; whether a `php8.1` binary exists on a current 2.5.x install is unverified (no primary source either way; CloudPanel ships multiple PHP versions side by side, so it is plausible but unproven). The prior audit flagged exactly this and it stands.
- Missing: no dated tested-on line near the top and no `testedOn` frontmatter on a hands-on guide (versions are stated in text, OS and test date are not). Title-case nits: "Varnish Cache", "Setup Guide".
- Fix needed: verify or fix the php binary name in the migration snippet on a fresh 2.5.4 box (`ls /usr/bin/php*`); add a one-line tested-on note (OS, CloudPanel version, date); sentence-case the title.

### pangolin-cloudflare-tunnels-alternative (backlog #19)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: `git ls-remote --tags` (2026-12-11) confirms latest Pangolin release 1.28.3, with 1.28.2/1.28.1/1.28.0 in between, versus the article's "Version 1.27.1" dated 2026-11-27; GitHub stars 24,209 versus the article's 24,016 (GitHub API, checked 2026-12-11). The Cloudflare limits table is accurate against the current official source: Free/Pro 100 MB, Business 200 MB, Enterprise up to 5 GB max upload (developers.cloudflare.com/support/troubleshooting/http-status-codes/4xx-client-error/error-413/, checked 2026-12-11). The Enterprise licensing claims are verbatim accurate: Enterprise Edition free for personal use and organizations under 100,000 USD gross annual revenue, personal license up to 25 users and 25 sites, license key required (docs.pangolin.net/self-host/enterprise-edition and /personal-use, pangolin.net/fcl, checked 2026-12-11). One nuance the article does not mention: the free license must be applied for on app.pangolin.net and shows a permanent "Personal Use Only" watermark. Installer, DNS, firewall, backup/update and VPS-down sections all present; FAQ last with 7.
- Wrong/outdated: "Version 1.27.1 runs three containers" and the 24,016-star count are superseded by 1.28.3 / 24,209 (drift across two weeks; the article dates its check, so drift, not fabrication).
- Missing: none notable beyond the drift. Title and meta are sentence case; 5 inline images including an architecture diagram.
- Fix needed: bump the version and star figures to a fresh dated check (or re-pin the wording to "tested on 1.27.1"), and optionally add one sentence on the license application step and the "Personal Use Only" watermark so readers are not surprised by it.

### coolify-vs-dokploy-vs-kamal-2 (backlog #20)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: GitHub API and `git ls-remote` (2026-12-11): Coolify 68,184 stars and v4.7.10 latest release with a v4.8.0-rc.1 tag, Dokploy 39,030 stars and v0.31.11, Kamal 14,803 stars and v2.12.0, versus the article's ~67,000 / ~38,800 dated 2026-11-28. Ordering unchanged. The article's VPS cost anchor is accurate: Hetzner cloud page (hetzner.com/cloud, checked 2026-12-11) shows Regular Performance shared vCPU from EUR 5.49/mo excl. VAT and Cost-Optimized from EUR 5.99/mo, matching both the "from EUR 5.49 a month" line and the "EUR 5.99 tier is the next step" claim. Year in meta_title justified: the stats table is dated 2026-11-28 against the GitHub API. Comparison table near the top, per-tool sections, cost table, FAQ last with 6.
- Wrong/outdated: star counts in prose and the stats chart have drifted by roughly 1,000-1,200 stars in two weeks; no load-bearing reversal. Nothing false.
- Missing: idle-RAM figures are author-measured and unverifiable from primary sources (labeled as measurements in the article, which is the right handling). Title-case nit: "Pick Your Self-Hosted PaaS".
- Fix needed: refresh the star numbers and the stats chart on the next touch; sentence-case the title tail. No urgent work.

### best-cheap-models-hermes-agent (backlog #21)
- Verdict: wrong-facts
- Priority: high
- Prior audit: partially confirmed (wrong-facts -> wrong-facts)
- Checked: OpenRouter models API (openrouter.ai/api/v1/models, pulled 2026-12-11) against the article's table dated 2026-11-27 (M4 row 2026-12-04). Still exact: GLM 5.3 $0.07/$1.40, MiMo V2.6 Pro $0.435/$0.87, MiniMax M4 $0.80/$3.10, MiniMax M3 $0.30/$1.20, Kimi K3 $0.19/$16, GLM 5.4 $1.40/$4.40, GLM 5.3 FlashX $0.37/$1.25, MiMo V2.6 Flash $0.14/$0.28. Vendor-direct pricing in the article is accurate today: DeepSeek direct deepseek-flash peak $0.30/$1.20, off-peak $0.15/$0.60, cache hit $0.006, 384K max output, and deepseek-v4-pro peak $1.32/$3.96 off-peak $0.66/$1.98 (api-docs.deepseek.com/quick_start/pricing, checked 2026-12-11); MiniMax M3.1 Flash $0.15/$0.60 with $0.015 cache read and M3 permanent 50% off at $0.30/$1.20 (platform.minimax.io/docs/guides/pricing, checked 2026-12-11); GLM 5.3 Flash $0.15/$0.50 and GLM 5.4 $1.40/$4.40 on Z.AI direct (docs.z.ai, checked 2026-12-11). OpenCode Go still $10/month with the nine models on the roster (opencode.ai/console/go, checked 2026-12-11).
- Wrong/outdated: live OpenRouter prices on 2026-12-11 contradict the table's central picks. (1) The intro, both tables and the FAQ lead with "DeepSeek V4.1 Flash at $0.05/M input and $0.20/M output"; input is still $0.05 but output is now $0.48/M, 2.4x the quoted price. (2) The article warns readers off the sibling snapshot because it "lists at $0.15/$0.60, three times the price"; the snapshot `deepseek/deepseek-v4.1-flash-1017` now lists at $0.045/$0.25, cheaper than the main ID on both sides, so the pinning advice is inverted. (3) DeepSeek V4 Pro input is now $0.593/M versus the table's $0.88, and the `deepseek-v4-pro-0813` snapshot is $0.55/$2.00, not "$0.10 input, $5/M output". (4) GLM 5.3 Flash is $0.105/$0.34 on OpenRouter, not the $0.15/$0.50 the article says OpenRouter "matches". (5) Qwen 3.8 Flash $0.113/$0.382 versus $0.15/$0.47, MiniMax M3.1 Flash $0.075/$0.30 base versus "OpenRouter charges the same" as the vendor's $0.15/$0.60. Most drift is price-down (reader-friendly), but the V4.1 Flash output increase and the inverted snapshot advice are load-bearing and misleading for a cost-driven decision, which is the article's entire purpose. Note the prior audit's verdict was right but its numbers were wrong: it claimed input had risen to $0.09 and that GLM 5.3 now undercuts V4.1 Flash on input; neither is true (input is still $0.05, still the cheapest input of the nine main IDs).
- Missing: no inline images at all in a 6,000-word article (the pricing tables carry the visuals; flagged, not fatal). Title is 63 chars and Title Case in parts ("Models", "Tokens"). About 1,200 chars of trailing link-list prose sit after the final FAQ accordion (FAQ is still the last H2, so this is a structural nit).
- Fix needed: re-pull all nine OpenRouter IDs plus the two snapshots, recompute the cheapest/best-value picks (the -1017 snapshot is now the cheapest way to run V4.1 Flash), and update the intro, both tables, the per-model sections and the FAQ together so they cannot drift apart. Move the trailing link paragraph above the FAQ or into a "Related reads" notice. While there, shorten the title under 60 chars and sentence-case it.

### codex-app-any-model (backlog #22)
- Verdict: minor
- Priority: low
- Prior audit: corrected (ok -> minor)
- Checked: every load-bearing price and endpoint verified live on 2026-12-11. OpenCode Go is $10/month, Go Plus $40/month, and the per-model limits the article quotes are exact: GLM-5.3 at 2,640 requests per 5 hours and $200/month, Kimi K3 at 98 requests and $15 (opencode.ai/console/go, checked 2026-12-11). GLM Coding Plan starts at $18/month and all tiers include GLM-5.4, 5.3 and 5.3-Flash (docs.z.ai, checked 2026-12-11). MiniMax M Plan: Go $22, Explore $55, Build $132 monthly with annual billing at 10 months for 12, which reproduces the article's $220/$550/$1,320 yearly figures exactly (platform.minimax.io/docs/m-plan FAQ and monthly-offer page, checked 2026-12-11); the MiniMax Codex guide confirms `MiniMax-M4` on `https://api.minimax.io/v1` with `wire_api = "responses"` and the mmx-cli wizard. Xiaomi Token Plan Lite is $6/month, and the annual Lite price of $63.36 is exactly 12% off the $72 monthly equivalent, matching the article's "12% off on annual billing" (mimo.mi.com/docs/en-US/price/token-plan, checked 2026-12-11); MiMo pay-as-you-go $0.435/$0.87 confirmed on OpenRouter. `@openai/codex` latest is 0.177.1 (npm registry, 2026-12-11) versus the article's dated 0.170.0 terminal capture from 2026-11-28: normal drift, capture is dated. The model-picker image is honestly captioned as a mockup.
- Wrong/outdated: nothing false. Minor drift: the Go roster now shows 30 models against the article's dated "31 models" count.
- Missing: nothing structural; broken-setup section, feature limits versus an OpenAI account and FAQ (7, last H2) all present. The only defect is the Title Case title and meta_title ("Codex App With Any Model"), which violates the sentence-case hard constraint and drives the minor verdict.
- Fix needed: sentence-case title and meta_title (for example "Codex app with any model: GLM, MiniMax, MiMo and Go"). Optionally refresh the roster count on the next touch. No content correction needed.

### hermes-dashboard-guide (backlog #23)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: NousResearch/hermes-agent has shipped the 1.0.x line, with v1.0.2 tags dated 2026-12-10/11 (`git ls-remote --tags`, checked 2026-12-11; earlier GitHub API check same day: latest release v1.0.2). The article pins itself to v0.23.4 (November 2026) throughout: the machine-level panel behavior, the profile switcher, the sign-in gate matrix, ports 9119/9120, the `hermes gateway migrate --backends --apply` move and the `--insecure` no-op are all "as of v0.23.4". The repository layout on main has changed massively since (new `apps/`, `bots/`, `web/` top-level trees, no root `docs/` folder), so even the docs paths the setup refers to need re-verification. Whether the dashboard flags, auth providers, ports and the gateway Webapp behave identically on 1.0.x is unverified anywhere. The sign-in gate hardening story itself is internally consistent and dated.
- Wrong/outdated: nothing provably false today, but every behavioral claim is pinned to a version three minor-lines behind current, across a project that restructured its repo for 1.0. The "(2026)" in the title was legitimate at the 2026-11-27 re-check but now overstates currency.
- Missing: no `testedOn` frontmatter (version stated in text only). Title is 66 chars, over 60, carries "(2026)" on what the repo title-year policy treats as an evergreen setup guide, and the meta_title drops the year so the two do not match. Title-case nit: "Dashboard Setup".
- Fix needed: re-run the dashboard flow on Hermes 1.0.x: confirm the port-9119 bind rules, the sign-in provider matrix (basic/Nous Portal/self-hosted OIDC), the profile switcher, the gateway Webapp on 9120 and the migration command; update the version pin and any changed flags; then either justify or drop the title year, shorten the title under 60 chars, sentence-case it, and add `testedOn`.

### s3-bucket-filesystem-vps (backlog #24)
- Verdict: ok
- Priority: low
- Prior audit: confirmed (ok -> ok)
- Checked: the comparison table's version pins are still exactly current: ZeroFS v2.3.7 (2026-11-14) and JuiceFS v1.4.2 (2026-10-22) are the latest tags of both repos (`git ls-remote --tags`, checked 2026-12-11). Licenses match upstream: ZeroFS AGPL-3.0/commercial, JuiceFS Apache-2.0 (GitHub repos, checked 2026-12-11). Star counts in the same range as the repos show (ZeroFS ~3.2k, JuiceFS ~14.8k). The load-bearing Bunny limitation (S3 API returns no ETag on PUT, so ZeroFS fails at startup on Bunny Storage) is linked to bunny.net/docs/storage/s3 and consistent with the article's own dated lab runs on MinIO (2026-11-28), which are honestly framed as a local lab rather than Bunny measurements. Both mount paths, systemd units, cache sizing, troubleshooting and FAQ (8, last H2) present; 6 inline images including the architecture diagram.
- Wrong/outdated: none found.
- Missing: none notable.
- Fix needed: none.

### block-ads-manifest-v3-nextdns (backlog #25)
- Verdict: ok
- Priority: low
- Prior audit: confirmed (ok -> ok)
- Checked: NextDNS pricing confirmed exact: Free 300,000 queries/month, Pro 1.99 EUR/month or 19.90/year, and the free tier keeps resolving like a plain DNS past the quota (nextdns.io/pricing, checked 2026-12-11). The Chrome end-state claims verify against the official sources: the MV2 deprecation timeline page confirms all remaining MV2 extensions were removed from the Chrome Web Store on August 31, 2026 (developer.chrome.com/docs/extensions/develop/migrate/mv2-deprecation-timeline, checked 2026-12-11). The flag-removal sequence the article describes (Chrome 150 dropped `ExtensionManifestV2Disabled`, Chrome 151 dropped `ExtensionManifestV2Unsupported`, `ExtensionManifestV2Availability` and `AllowLegacyMV2Extensions`) matches W3C webextensions issue #1000, which tracks the exact Chromium commits (github.com/w3c/webextensions/issues/1000, checked 2026-12-11); the June/July 2026 stable-month attribution is consistent with the 4-week Chromium cycle counting from Chrome 138 in late July 2025. Chrome stable is now 159.0.8154.58 (versionhistory.googleapis.com, checked 2026-12-11) versus the article's dated "158 on November 28": correct as dated. The guaranteed 30,000 static rules figure matches Chrome's content-filtering docs (30,000 per extension plus a shared 300,000 pool); the "5,000 session rules" figure matches. uBlock Origin Lite release drift: article cites 2026.1127.1828 (dated), current is 2026.1210.1510 (github.com/uBlockOrigin/uBOL-home releases, checked 2026-12-11). Firefox and Brave claims are sourced to Mozilla/Brave posts. Per-device setup, test.nextdns.io verification, YouTube-ads honesty section, FAQ (8, last H2) all present; 8 inline images with honestly labeled mockups.
- Wrong/outdated: none found in load-bearing claims. One imprecision: "at least 5,000 dynamic rules" understates the documented dynamic allowance (up to 30,000 safe dynamic rules per extension, 5,000 for unsafe ones); the error is conservative and does not change the article's point, but the number is not what the linked API reference says.
- Missing: none notable.
- Fix needed: none required; optionally correct the dynamic-rules figure to the documented 30,000 safe / 5,000 unsafe split and re-date the uBOL release line.

### tanstack-start-bunny-database-drizzle (backlog #26)
- Verdict: ok
- Priority: low
- Prior audit: confirmed (ok -> ok)
- Checked: npm registry (2026-12-11): @tanstack/react-start latest is 1.170.1 versus the article's dated 1.169.7 run (2026-11-28), one minor of drift with the date disclosed; drizzle-kit 0.31.11 is still the latest stable exactly as used in the article (a 1.0.0-rc.6 rc exists but the article does not depend on it); @libsql/client 0.18.0 matches. Bunny Database facts verified live: public preview with a cap of 50 databases and 1 GB each (bunny.net/docs/database/limits, checked 2026-12-11), and the post-preview pricing units are verbatim accurate: reads $0.30 per billion rows, writes $0.30 per million rows, storage $0.10 per GB per active region per month (bunny.net/database, checked 2026-12-11). The article honestly discloses that migration commands were re-run against a local libSQL server standing in for Bunny, with dashboard steps from Bunny's docs. Prerequisites (Bun 1.3.14, Node 24.17.0, and why both runtimes matter), verification over the HTTP API, VPS deploy section, troubleshooting and FAQ (8, last H2) all present; 9 inline images.
- Wrong/outdated: none found.
- Missing: none notable. Title-case nit: "Todo App".
- Fix needed: none.

### astro-db-bunny-database (backlog #27)
- Verdict: ok
- Priority: low
- Prior audit: confirmed (ok -> ok)
- Checked: npm registry (2026-12-11) confirms the article's central fact exactly: `@astrojs/db` is deprecated on npm with the warning text the article quotes verbatim ("This package is deprecated. Use a database client (Drizzle, Kysely, etc.) directly instead."), and 0.21.3 remains the last release. Astro latest is 7.5.1 with node >=22.23.4 engines, versus the article's dated Astro 7.4.14 failure capture from 2026-12-06: patch-level drift, capture dated. The article's two-path structure is honest and correct: steps run on Astro 6.4.8 (the last 6.x, pinned) and are shown failing on Astro 7 with the exact `esbuild` load error and the missing `astro db` CLI command. Bunny public-preview limits match bunny.net/docs/database/limits (50 databases, 1 GB each, checked 2026-12-11). The Drizzle-on-Astro-7 path uses current packages (drizzle-orm 0.45.4, @libsql/client 0.18.0 as of 2026-12-11). FAQ last with 8; 9 inline images including the decision-flow diagram; Astro-7-first advice is the right call for new projects.
- Wrong/outdated: none found.
- Missing: none notable.
- Fix needed: none.

### vercel-eve-ai-agent (backlog #28)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: npm registry (2026-12-11): eve latest is 1.11.0 (2026-12-10, engines node >=24), six releases past the article's tested 1.5.0 pin (2026-11-25): 1.7.0, 1.8.0, 1.9.0, 1.10.0 and 1.11.0 all landed within two weeks. The 1.11.0 changelog (unpkg.com/eve@1.11.0/CHANGELOG.md, checked 2026-12-11) shows the API surface is still moving at feature level: new `data.emitted` custom events, `Session.reply()`, `eve add channel/web` no longer asking the `web-hosting` question and always deploying as Vercel services, SQLite storage moving to `@eve/core/sqlite`, subagent approval relay changes. The repository is active and Apache-2.0 as the article says (github.com/vercel/eve, ~6.2k stars, checked 2026-12-11). The article's pin notice itself is honest and prominent.
- Wrong/outdated: the structural problem the prior audit identified stands and is worse now: the body repeatedly instructs `npx eve@latest init`, `npm install eve@latest ai zod` and even hands readers an agent prompt that scaffolds with `@latest` (lines around 21, 93, 113, 143, 512), which today installs 1.11.0, six releases past the tested 1.5.0, across a framework whose 1.0 already renamed most session events and whose changelogs since 1.5.0 keep changing behavior. A reader following the commands verbatim is not running the tutorial that was tested.
- Missing: re-verification of the scaffold output, the session-stream field names, the Slack/Discord channel setup and the `eve deploy` flow on current 1.x. Title-case nits: "Tutorial", "Durable AI Agent".
- Fix needed: either pin every command and the agent prompt to the tested version (`npx eve@1.5.0 init`, `npm install eve@1.5.0`) or, better, re-run the tutorial on current eve 1.11.x and update the pin notice, the scaffold capture, the stream-event names and the channel/deploy sections together; then re-check the Node engines note. Sentence-case the title while there.

### monitor-cpu-usage-and-send-email-alerts-in-linux (backlog #29)
- Verdict: minor
- Priority: low
- Prior audit: corrected (ok -> minor)
- Checked: upstream ps_mem latest tag is v3.14 (`git ls-remote --tags` pixelb/ps_mem, checked 2026-12-11), matching the article's "version 3.14" claim; the "last commit 2022-05-28" note is consistent with the project's dormant state. The article's evidence is strong and honest: a re-run dated 2026-12-06 on Ubuntu 24.04 (bash 5.2, procps-ng 4.0.4, Python 3.12, ps_mem 3.14) with the three-run capture sequence (alert at 99%, cooldown silence, recovery mail), open disclosure of the stand-in sendmail and the isolated namespace, and the correct real-relay caveat. Failure modes, the systemd-timer alternative, memory-per-program section and FAQ (8, last H2) all present; internal links resolve.
- Wrong/outdated: none found.
- Missing: title and meta_title are full Title Case ("Monitor CPU Usage and Send Email Alerts in Linux via Cron"), violating the sentence-case hard constraint; this drives the minor verdict. The cover is a legacy JPEG (`cpu_monitoring.jpeg`) predating the SVG-to-WebP cover system, an optional cleanup the prior audit also noted.
- Fix needed: sentence-case title and meta_title (for example "Monitor CPU usage and send email alerts in Linux via cron"). Optionally swap the legacy JPEG cover for a WebP. No content correction needed.

### install-nodejs-using-nvm-macos-ubuntu (backlog #30)
- Verdict: ok
- Priority: low
- Prior audit: confirmed (ok -> ok)
- Checked: nodejs.org dist index (checked 2026-12-11): Node 26 "Lithium" is the current LTS line, latest v26.15.0 released 2026-12-07, fully consistent with the article's dated 2026-12-06 run that installed v26.14.0 and with the "Node 26 LTS" framing; v27 is only in alpha, so no newer LTS exists. nvm v0.41.0 is still the latest tag (github.com/nvm-sh/nvm, `git ls-remote`, checked 2026-12-11), so the install-script URLs in the article are current. Ubuntu package table is dated 2026-12-06 from packages.ubuntu.com. Captures are dated and were run in a throwaway home folder, which is disclosed. Version switching, `.nvmrc`, shell-startup cost, troubleshooting and FAQ (8, last H2) all present; 6 inline images.
- Wrong/outdated: none found.
- Missing: none notable. The cover is a legacy JPEG (`2210/nodejs_install.jpeg`) predating the WebP cover system; optional cleanup only.
- Fix needed: none required; optionally swap the legacy JPEG cover for a WebP on the next refresh.

15 of 15 posts checked; missing: none
