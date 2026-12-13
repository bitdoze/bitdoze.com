# Shard 23 audit (rows 331-345)

Live checks dated 2026-12-11.

## Shard summary

| Backlog # | Slug | Verdict | Priority |
|---|---|---|---|
| 331 | `fish-shell-functions-custom-commands` | minor | low |
| 332 | `hex-dictation` | refresh | medium |
| 333 | `openclaw-ollama-local-models` | refresh | medium |
| 334 | `openclaw-security-guide` | refresh | medium |
| 335 | `fish-shell-syntax-highlighting` | refresh | medium |
| 336 | `fish-shell-themes-prompts` | refresh | medium |
| 337 | `best-free-ai-meeting-notetakers` | minor | low |
| 338 | `fish-shell-vs-bash-vs-zsh` | refresh | medium |
| 339 | `install-fish-shell-ubuntu` | refresh | medium |
| 340 | `arm-vs-x86-vps-server-benchmarks` | minor | medium |
| 341 | `best-free-wordpress-backup-plugins` | minor | low |
| 342 | `best-web-scraping-plugins-for-wordpress` | minor | low |
| 343 | `best-woocommerce-barcode-and-qr-code-plugins` | minor | low |
| 344 | `breakdance-builder-review` | minor | low |
| 345 | `breakdance-kinsta-static-site` | wrong-facts | high |

Counts: ok 0, minor 7, refresh 7, wrong-facts 1, retire-candidate 0 (total 15). High priority: #345.

## Per-article findings

### fish-shell-functions-custom-commands (backlog #331)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Fish latest tag 4.9.3 via `git ls-remote --tags https://github.com/fish-shell/fish-shell` (2026-12-11), matching the article's verified block "Verified on fish 4.9.x (November 2026)" and its 4.6 to 4.9 changelog; full read of functions, argparse, event-handler, scope and troubleshooting sections, no wrong command found; structural grep 2026-12-11: title 58 chars, meta_title 51, description 159, 2 inline SVG visuals, 0 prose em/en dashes, 0 curly quotes, FAQ is the 15th of 16 H2s with 4 items.
- Wrong/outdated: none found. 2026 in title/meta is justified by the dated November 2026 check.
- Missing: FAQ has only 4 items and is not the last H2 ("Related guides" follows it); standard is an exact `## FAQ` as last H2 with 6 to 8 items. No `testedOn`/`quickAnswer` frontmatter, but the in-text verified block covers version and date, so this is cosmetic.
- Fix needed: Expand FAQ to 6 to 8 items and move it after "Related guides" (or demote Related guides below FAQ level).

### hex-dictation (backlog #332)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: Repo `anomalyco/hex` exists on GitHub with description "Local voice dictation for mac, windows and linux" (github.com/anomalyco/hex, 2026-12-11); GitHub API was rate-limited in this pass, so the MIT license, v3.8.1 latest release (2026-12-11) and "team behind OpenCode" (Anomaly) claims rest on the prior pass's GitHub API check and are marked unverified here; Wispr Flow Pro $15/month framing was corroborated in the prior pass against wisprflow.ai/pricing (2026-12-11), not re-fetched here; structural grep 2026-12-11: no `## FAQ` heading (6 bold questions inside one Accordion), FAQ not last ("Final verdict" H2 follows), 1 inline image, description 141 chars, 0 prose dashes/curly quotes.
- Wrong/outdated: none proven wrong. Handy "~33k stars" and the ~731 MB recommended model size remain unverified (no Handy repo located via GitHub search in either pass).
- Missing: No tested block near the top (no Hex version, OSes or date for a hands-on install guide; post predates v3.8.x); no `## FAQ` H2 and FAQ is not last; only 1 inline image for an onboarding-heavy UI app (permission and practice screens a reader must recognise are not shown).
- Fix needed: Add a tested block (Hex version, macOS/Windows/Linux versions, check date), promote the Accordion to a proper `## FAQ` as last H2 with 6 to 8 items, add 1 to 2 dated onboarding screenshots, and settle the Handy star count and model size against primary sources.

### openclaw-ollama-local-models (backlog #333)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: Ollama tags run to v0.40.22 via `git ls-remote --tags https://github.com/ollama/ollama` (2026-12-11), consistent with the article's "expect 0.40.x as of Nov 2026"; library pages for `qwen3.5`, `gemma4` and `gpt-oss` return 200 on ollama.com (2026-12-11); Nanbeige4.3-3B now appears in Ollama search results while 4.2 library slugs return 404 (community uploads under `ndavat/`, ollama.com/search, 2026-12-11); OpenClaw tags run past v2026.12.8 and docs.openclaw.ai/releases lists December 2026 releases (2026-12-11), so the article's v2026.11+ targeting is correctly dated, one cycle behind; structural grep 2026-12-11: no `## FAQ` heading (10 bold questions in one Accordion, over the 8 maximum), last H2 is "Related Guides", 2 inline SVG diagrams, 0 prose dashes/curly quotes.
- Wrong/outdated: Stale framing, not false specs: Nanbeige4.2-3B is presented as the current budget pick and the article says "Nanbeige4.5 is in training for late 2026", but Nanbeige4.3-3B already appears in Ollama search (2026-12-11). The claims "MLX is the default runtime on Apple Silicon since Ollama v0.40" and a "v0.32.0 deprecation warning on 2026-07-11" for qwen2.5-coder/llama3.3 are unverified in both passes; settle against Ollama release notes for v0.32.0 and v0.40.0.
- Missing: No tested block (no Ollama/OpenClaw version, OS or date near the top); no `## FAQ` heading and 10 questions exceed the 6 to 8 standard; the 2 inline visuals are SVG diagrams, so there is no terminal screenshot of `ollama list` or OpenClaw `/status` output a reader must recognise.
- Fix needed: Add a tested block, add a real terminal capture, label or re-date the MLX/deprecation claims against Ollama release notes, update the Nanbeige pick to note 4.3, convert the Accordion to a `## FAQ` trimmed to 8 items as last H2.

### openclaw-security-guide (backlog #334)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: CVE-2026-25253 existence and OpenClaw December 2026 releases corroborated in the prior pass (OpenCVE, SecurityWeek Feb 2026; docs.openclaw.ai/releases, 2026-12-11) and re-confirmed here via OpenClaw git tags running past v2026.12.8 (2026-12-11); Node targets (v24.22.1+, v26.12.1+) corroborated in the prior pass against nodejs.org/dist/index.json (2026-12-11), not re-fetched here; structural grep 2026-12-11: no `## FAQ` heading (11 bold questions in one Accordion, over the 8 maximum), 0 inline images, retired tag `security` still in frontmatter, 0 prose dashes/curly quotes.
- Wrong/outdated: Version guidance is stale against its own rule: the article recommends "current stable (v2026.11.1 as of November 2026)" and minimum v2026.8.1 (lines 250 and 804), but current stable in December 2026 is the v2026.12.x line (docs.openclaw.ai/releases, 2026-12-11). The CVSS figure 8.8 differs from OpenCVE's CVSS 4.0 score of 8.7 (scoring-version difference, worth one clarifying word). The 341-of-2,857 malicious-skills count and the 300+/153-per-wave advisory counts rest on the cited GitHub issue #16052 and release notes; not independently re-verified.
- Missing: No tested/verified block stating the version the hardening steps were run against; no `## FAQ` heading and 11 questions exceed the maximum; 0 inline images, so audit-label and `security audit --deep` output screens are undescribed visually for a checklist readers must execute; retired `security` tag should be replaced.
- Fix needed: Bump "current stable" to the December 2026 v2026.12.x release with a check date, add a verified block (OpenClaw version, OS, date), add a `## FAQ` heading trimmed to 8 as last H2, add one audit-output screenshot, swap the retired tag.

### fish-shell-syntax-highlighting (backlog #335)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: Fish tags 4.8.1 and 4.9.3 both exist via `git ls-remote --tags https://github.com/fish-shell/fish-shell` (2026-12-11), so the `fish_color_builtin`/`fish_color_function` (4.8.1+) and adaptive-theme (4.3.0+) version gates are internally consistent; distro claims (Ubuntu 24.04 fish 3.7.0, 25.10 fish 4.0.6) match the sibling install post; structural grep 2026-12-11: no `## FAQ` (5 troubleshooting Accordions only), last H2 is "Related guides", 2 inline SVG visuals, title 55 chars with no year but meta_title carries "Guide 2026", 0 prose dashes/curly quotes.
- Wrong/outdated: none found.
- Missing: No explicit tested block (prerequisite line says "ideally 4.8.1 or later" but no version/OS/date tested); no FAQ at all and troubleshooting Accordions are not the last H2; the 2026 in meta_title is weakly supported (lastmod 2026-11-07 with no stated November re-check).
- Fix needed: Add a tested block with a real check date or remove 2026 from meta_title; add a 6 to 8 item `## FAQ` as last H2.

### fish-shell-themes-prompts (backlog #336)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: Tested block present and dated ("Tested with Fish 4.9.3, Tide 6.2.1, Starship 1.27.0, Pure 4.19.2 (November 2026)", line 24); Tide v6.2.1 tag and Starship v1.28.0 tag confirmed via git ls-remote (2026-12-11), so the tested Starship 1.27.0 is already superseded while the ">= 1.27.0" install step remains satisfiable; Pure v4.19.4 existence rests on the prior pass's tag check (2026-12-11), not re-confirmed here (GitHub API rate-limited); Starship "60k+ stars" corroborated in the prior pass via GitHub API (2026-12-11); structural grep 2026-12-11: no FAQ at all (0 FAQ accordions), 1 inline SVG image, last H2 "Related guides", 0 prose dashes/curly quotes, year in title justified by the November 2026 test block.
- Wrong/outdated: Tested versions one cycle behind (Starship 1.28.0 exists, 2026-12-11); not false, just a month stale. Oh My Posh "23k+ stars" unverified in both passes.
- Missing: No FAQ at all; only 1 inline image for a visual comparison of four prompts (a Tide/Starship/Pure/Hydro side-by-side capture is the obvious reader need).
- Fix needed: Add a 6 to 8 item `## FAQ` as last H2, add a prompt comparison screenshot, bump tested versions to Starship 1.28.0 (and Pure 4.19.4 if confirmed) on next touch.

### best-free-ai-meeting-notetakers (backlog #337)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Fathom official pricing structured data on fathom.ai/pricing shows Team annual billing at $15/user/month USD (2026-12-11), against the article's "$16/user/month (annual)" in two places; Fathom free plan (unlimited recordings/transcripts) and Granola Business $14, Circleback Pro $15, Fireflies free 400 mins / Pro $10 and Otter Basic 300 mins/month corroborated in the prior pass against official pricing pages (2026-12-11), not all re-fetched here; tl;dv price is EUR 18/seat on tldv.io/pricing per the prior pass (2026-12-11), currency unstated in the article; structural grep 2026-12-11: title 65 chars, description 137 chars, 6 FAQ questions inside one Accordion under the final-verdict H2 (no `## FAQ` heading, FAQ not last), 10 inline images, 0 prose dashes/curly quotes.
- Wrong/outdated: Fathom paid price "$16/user/month (annual)" is off by $1 and mislabels the tier vs official Team $15/mo annual (fathom.ai/pricing, 2026-12-11). tl;dv "Pro $18/seat/month annually" is EUR 18 with the currency unstated. The "85 to 95% accuracy band" claim has no source in the article and is unverified.
- Missing: FAQ sits before the final-verdict H2, so it is not last and has no `## FAQ` heading; H1 title at 65 chars and description at 137 chars are outside the usual limits; no tested/install verification block for the Meetily local install steps.
- Fix needed: Correct Fathom to $15 Team annual (Business $25 annual per prior pass), mark tl;dv price as EUR, source or soften the accuracy band, move FAQ last under its own heading, shorten title/description.

### fish-shell-vs-bash-vs-zsh (backlog #338)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: Fish latest stable 4.9.3 via git ls-remote (2026-12-11) matches "4.9.3 (Sep 2026)"; Bash 5.3 tarball listed on ftp.gnu.org/gnu/bash (2026-12-11) confirms "5.3 (Jul 2025)" still latest stable, upgrading this from the prior pass's unverified status; Zsh 5.9 still being latest stable remains unverified (mirror listings inconclusive, 2026-12-11); Oh My Zsh 190k+, Fisher ~9,500 and plugin-folder counts corroborated in the prior pass via GitHub API (2026-12-11), API rate-limited here so not re-fetched; structural grep 2026-12-11: no FAQ at all, no tested block, title not sentence case ("Complete Comparison 2026"), 2 inline SVG visuals, 0 prose dashes/curly quotes.
- Wrong/outdated: none proven wrong. Zsh 5.9 latest-stable claim unverified against a primary release page.
- Missing: No FAQ at all; no tested/dated block near the top (startup/performance claims are first-person impressions with no versions/OS stated, though the November 2026 fish version appears mid-article); title year 2026 is supported by that November 2026 check.
- Fix needed: Add a 6 to 8 item `## FAQ` as last H2 and a short dated block (fish/bash/zsh versions checked, OS, November 2026); sentence-case the title; settle the Zsh 5.9 claim against zsh.sourceforge.io.

### install-fish-shell-ubuntu (backlog #339)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: Fish 4.9.3 still latest via git ls-remote (2026-12-11), consistent with the PPA table (LTS 4.9.3, 25.10 gets 4.8.0); article honestly states the standalone-tarball layout is untested (line 162); Launchpad PPA version data (`ppa:fish-shell/release-4`, "4.9.3-1 as of September 2026") was not readable in the prior pass and not re-fetched here, so it remains unverified; structural grep 2026-12-11: no FAQ (troubleshooting/common-issues sections only), 0 inline images, no tested block, 0 prose dashes/curly quotes, year in title supported by dated version claims.
- Wrong/outdated: none proven wrong. The PPA support list includes EOL series (20.04, 24.10, 25.04) whose status by December 2026 is unverified; Ubuntu 26.04 shipping fish 4.2.1 unverified.
- Missing: No FAQ; 0 inline images in a step-by-step install guide (no terminal capture of the `apt policy fish` candidate line the article tells readers to verify); no tested block with Ubuntu version + date (expected-output lines exist but are not a dated tested-on statement). Completeness otherwise good: verify steps, default-shell switch, rollback via chsh, server/VPS notes.
- Fix needed: Add a tested block (Ubuntu 24.04/26.04, date), add an `apt policy fish` terminal capture, add a 6 to 8 item `## FAQ` last (good candidates: PPA vs apt, removing fish as default shell, missing shared libraries), re-verify the PPA series list on Launchpad.

### arm-vs-x86-vps-server-benchmarks (backlog #340)
- Verdict: minor
- Priority: medium
- Prior audit: confirmed (minor -> minor)
- Checked: Benchmarks are honestly labelled historical (measured 2025 on Ubuntu 22.04.3 LTS, lines 31 and 39) with pricing checked to Oct/Nov 2026; CAX unorderable status corroborated in the prior pass via servermarket.dev (2026-11-27 snapshot, checked 2026-12-11), not re-fetched here (Hetzner pages are JS-rendered); structural grep 2026-12-11: FAQ is 3 Accordion items mid-article ("Conclusion" H2 follows), no `## FAQ` heading, meta_title carries 2026 while benchmarks are 2025, retired tag `vps` in frontmatter, 0 prose dashes/curly quotes (inline image count differs by method: 4 Picture components in body).
- Wrong/outdated: CAX21 price "EUR 10.49/month (15 June 2026 EU list)" vs EUR 10.99/month shown 2026-11-27 on servermarket.dev (prior pass, 2026-12-11): the load-bearing cost table and the 3.4x-cheaper math (lines 156, 174-177) are built on the June price. CX33 EUR 8.49 and CPX32 EUR 35.49 remain unverified against official Hetzner pages.
- Missing: FAQ has only 3 items and is not last; meta_title year 2026 rests on the pricing re-check, which the H1 does not say; retired `vps` tag.
- Fix needed: Re-check Hetzner EU prices and CAX availability with a December 2026 date, rebuild the cost table if EUR 10.99 holds, expand FAQ to 6 to 8 items as last H2, replace the retired tag.

### best-free-wordpress-backup-plugins (backlog #341)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: WordPress.org plugin API (api.wordpress.org/plugins/info/1.0, 2026-12-11): WPvivid v0.9.140 rating 98 updated 2026-11-09 and UpdraftPlus v1.26.17 rating 96 updated 2026-12-08 match the article; Duplicator live is v5.3.0 updated 2026-12-08 rating 98, against the article's "v5.1.1, updated Nov 2026"; Duplicator Pro ($79/$199/$399/$599), WPvivid Pro from $49/yr and Duplicator Cloud from $29/yr vendor list prices could not be confirmed from JS pricing pages in the prior pass and remain unverified; structural grep 2026-12-11: `## FAQ` is last H2 with 5 items, year in title justified by the November 2026 plugin-data check, 0 prose dashes/curly quotes.
- Wrong/outdated: Duplicator version line is two minor versions behind within a month (5.1.1 vs live 5.3.0, 2026-12-11); described features (encryption, 1-click restore) are not shown wrong by the bump.
- Missing: FAQ has 5 items, one short of the 6 to 8 standard. Otherwise complete: restore testing, cost ladder, hardening notes.
- Fix needed: Bump Duplicator to 5.3.0 with a December 2026 check date, verify the three vendor list prices on live pricing pages, add 1 to 3 FAQ items.

### best-web-scraping-plugins-for-wordpress (backlog #342)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: WordPress.org plugin API (2026-12-11): WP Scraper v5.8.2 last updated 2025-11-18 matches the article exactly; FeedWordPress live is v2026.1127 (2026-12-03, tested 7.1.5) vs article v2026.1030/tested 7.1.4; the article transparently dates its weak data (Scraper $29 "as of May 2023, verify", WP Content Crawler "last archived price $25 July 2023", Crawlomatic $29 "last verified 2025-11", WordPress Automatic $39 "verified 2025-07-31", lines 154-179), corroborated by direct read; Bright Data "residential from $2.50/GB, datacenter from $0.90/IP" unverified in both passes; structural grep 2026-12-11: `## FAQ` correctly last with 5 items, 4 inline images plus 2 SVG surfaces, 0 prose dashes/curly quotes.
- Wrong/outdated: FeedWordPress version/tested-to line is one cycle stale (2026-12-11). Two of seven picks (Scraper, WP Content Crawler) have had no release since spring 2023 by the article's own dates; recommending them in a 2026 "best" list without a stronger warning is a completeness problem, mitigated by the per-plugin maintenance notes.
- Missing: FAQ has 5 items, one short of standard; no per-plugin dated check statement beyond the November 2026 verification note (line 179), and the 2026 title year rests on checks covering only part of the table.
- Fix needed: Re-verify CodeCanyon prices/dates for all paid picks with a December 2026 date or drop the two unmaintained plugins, bump the FeedWordPress line, add FAQ items to reach 6 to 8.

### best-woocommerce-barcode-and-qr-code-plugins (backlog #343)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: WordPress.org plugin API (2026-12-11) against the article's November 2026 lines: A4 Barcode Generator live v4.0.4 rating 90 (74 ratings) vs article v4.0.3; Barcode Scanner lite live v1.13.8 rating 100 (52) vs v1.13.6; UPI QR live v1.8.1 rating 96 (256) vs v1.7.0; Kaya QR live v1.8.0 rating 88 (38) vs v1.7.2; EAN live v5.6.1 rating 98 (56) vs v5.6.0; QR Payment live v1.0.17 matches; YITH at $89.99/yr and WooCommerce Order Barcodes approx EUR 90/yr remain secondarily supported only (official prices not readable in fetched pages, prior pass); structural grep 2026-12-11: `## FAQ` correctly last with 4 items, 0 relative internal links but 6 absolute bitdoze.com body links present, retired `woocommerce` tag, 0 prose dashes/curly quotes.
- Wrong/outdated: Five version lines bumped in November/December after the article's check (see Checked); all are dated "as of Nov 2026" in the article, so this is staleness, not falsehood.
- Missing: FAQ has only 4 items; no tested block; relative internal links are zero (the 6 absolute bitdoze.com links work but break the site's relative-link convention, and no HPOS/WooCommerce workflow guides are linked relatively); retired `woocommerce` tag.
- Fix needed: Bump the five version lines with verified ratings, convert absolute links to relative `/slug/` form and add 2 to 4 relevant internal links (WooCommerce HPOS, barcode inventory workflow), expand FAQ to 6 items, swap the retired tag.

### breakdance-builder-review (backlog #344)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: breakdance.com/pricing fetched 2026-12-11 confirms Pro 1 website $99.99/yr with 145 elements and Pro Unlimited $199.99/yr marked "Soon to be $399.99, Save $200/year", matching the article; Elementor plan names and the 60-day money-back guarantee corroborated in the prior pass against elementor.com/pricing and breakdance.com (2026-12-11), not all re-fetched here; the author honestly labels MCP material as from official demos/docs, not hands-on (line 325); structural grep 2026-12-11: FAQ is a "Breakdance FAQ" H2 with 7 Accordion items but "Verdict" H2 follows it, title/meta sentence-case lower-bound hits on "It"/"After" (proper-noun reading aside, "Is It Still Worth It" is title case), 7 inline images, 0 prose dashes/curly quotes.
- Wrong/outdated: none proven wrong. Oxygen "now at version 6.2" and Bricks "now at 2.4.5" unverified in both passes (release pages not readable); settle against oxygenbuilder.com and bricksbuilder.io. The "first mainstream WordPress builder with first-party MCP agent building" primacy claim (line 355) is unsourced.
- Missing: FAQ is not the last H2 (Verdict follows) and is titled "Breakdance FAQ" rather than `## FAQ`; no dated tested block for the non-MCP builder claims (title year 2026 is supported by the November 2026 pricing check, line 189); title is not sentence case.
- Fix needed: Move FAQ after Verdict (or fold Verdict into the FAQ section) under an exact `## FAQ` heading, add a short tested-on line (Breakdance 3.0.1, WordPress version, date) or soften the primacy claim, verify Oxygen/Bricks versions, sentence-case the title.

### breakdance-kinsta-static-site (backlog #345)
- Verdict: wrong-facts
- Priority: high
- Prior audit: confirmed (wrong-facts -> wrong-facts)
- Checked: Sevalla official pricing page (docs.sevalla.com/billing/pricing, 2026-12-11) states bandwidth costs $0.00000000005 per byte, i.e. $0.05/GB, with the 100 GB bandwidth and 600 build-minute free allowances and $0.05/minute build overage matching the article (prior pass also confirmed the same figures on docs.sevalla.com/platform/limits and the 100-sites/1 GB site-size limits on sevalla.com/blog/static-sites, 2026-12-11); Simply Static live version on the WordPress.org API is v3.9.x (v3.9.5, updated 2026-12-12 in API data; checked 2026-12-11) vs article "v3.8.24 as of November 9, 2026" (line 71); Formspree free 50 submissions/month unverified in both passes; structural grep 2026-12-11: no FAQ at all, no tested block, 2 inline SVG visuals, 0 prose dashes/curly quotes.
- Wrong/outdated: Bandwidth overage is stated as "$0.10 per GB" in three places: the limits table (line 222), the verify checklist (line 274) and the closing cost paragraph (line 318), vs official $0.05/GB (docs.sevalla.com/billing/pricing, 2026-12-11). The article doubles the overage price readers would budget with; this is the load-bearing cost claim of a "deploy free" guide. Simply Static version line is also stale (minor).
- Missing: No FAQ at all; no tested block (workflow steps give expected states, but no Simply Static/Sevalla check date near the top beyond the November 2026 limits note, line 212).
- Fix needed: Correct $0.10/GB to $0.05/GB in all three places today, bump the Simply Static version, verify the Formspree free-tier limit, add a small `## FAQ` (6 items) as last H2 and a tested-on line.

15 of 15 posts checked; missing: none
