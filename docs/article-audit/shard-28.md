# Shard 28 audit report (backlog rows 406-420)

Audit date: 2026-12-11. Auditor: Shard28. Method: every article read in full (frontmatter, body, tables, code, FAQ, widgets/images), mechanical measurements from input packet verified in context, load-bearing versions/prices/quotas/licenses/commands checked against live primary sources dated 2026-12-11. Prior audit (`docs/article-audit.md` via input packet) treated as unverified lead. No article, translation, config or site code edited.

## Shard summary

| # | Slug | Verdict | Priority | Prior verdict | Prior audit |
|---:|---|---|---|---|---|
| 406 | block-ads-malware-dns-protection | refresh | medium | refresh | confirmed (refresh -> refresh) |
| 407 | forgejo-vs-gitea-self-hosted | minor | medium | minor | confirmed (minor -> minor) |
| 408 | github-copilot-alternatives-2026 | minor | medium | minor | confirmed (minor -> minor) |
| 409 | nextdns-review | refresh | medium | refresh | confirmed (refresh -> refresh) |
| 410 | p7y-mastra-factory-self-hosted-agent-sandboxes | minor | low | minor | confirmed (minor -> minor) |
| 411 | peakcut-self-hosted-ai-video-clipper | wrong-facts | high | wrong-facts | confirmed (wrong-facts -> wrong-facts) |
| 412 | pihole-vs-adguard-home-docker | minor | low | minor | confirmed (minor -> minor) |
| 413 | postgresql-19-whats-new | minor | low | minor | confirmed (minor -> minor) |
| 414 | best-herdr-clients | minor | medium | minor | confirmed (minor -> minor) |
| 415 | best-herdr-plugins | minor | medium | minor | confirmed (minor -> minor) |
| 416 | control-ai-agents-from-phone-moshi-herdr | minor | medium | minor | confirmed (minor -> minor) |
| 417 | herdr-agent-multiplexer | refresh | medium | refresh | confirmed (refresh -> refresh) |
| 418 | herdr-app-layouts-mods | minor | low | minor | confirmed (minor -> minor) |
| 419 | hermes-kanban-setup-guide | minor | low | minor | partially confirmed (minor -> minor) |
| 420 | opencode-setup-guide | minor | medium | minor | confirmed (minor -> minor) |

Shard totals: 0 ok, 11 minor, 3 refresh, 1 wrong-facts, 0 retire-candidate. Priority totals: 1 high, 9 medium, 5 low.

High-priority row: #411 peakcut-self-hosted-ai-video-clipper (wrong-facts: understated server sizing vs upstream DEPLOY.md).

## Per-article findings

### block-ads-malware-dns-protection (backlog #406)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: NextDNS Pro pricing EUR/USD 1.99/mo, 19.90/yr and 300,000-query free tier against nextdns.io/pricing (checked 2026-12-11, matches article). AdGuard Home upstream tags: v1.0.2 is latest stable, v1.1.0-b.1/b.2 exist (git ls-remote github.com/AdguardTeam/AdGuardHome, checked 2026-12-11). Control D $3/$6 tiers not re-fetched this pass beyond prior lead; treat as unverified here beyond article-internal consistency. Article read in full: FAQ section headed "Frequently asked questions" with 5 Accordions, not a final `## FAQ` H2 with 6-8 items; 0 inline images; no testedOn.
- Wrong/outdated: AdGuard Home presented as v1.0/v1.0.0 current (Nov 19, 2026); upstream stable is v1.0.2 on 2026-12-11. "84 maintained blocklists", NextDNS CLI v1.50.2 and iOS 3.x, and 11.2 MiB / 15.5 MiB idle RAM figures carry no dated source or testedOn block in article, so unverified as current.
- Missing: No testedOn despite hands-on Docker/CLI guide with verify steps; 0 inline images (no NextDNS profile or AdGuard dashboard capture); FAQ is 5 items under a non-standard heading and is not the final H2 form required (related-links list follows); title 62 chars, description 148 chars. meta_title is Title Case ("Block Ads, Malware & ISP Tracking...") violating sentence-case rule. Completeness otherwise good: prerequisites, port-53 failure mode, verify via test.nextdns.io, fallback/DHCP ops notes present.
- Fix needed: Add testedOn block (guide type), add at least one real dashboard screenshot, rename FAQ to final `## FAQ` with 6-8 items and move related links above it, update AdGuard Home version references to v1.0.2 (or date-stamp v1.0.0 as tested), source or drop CLI/blocklist/RAM numbers, fix meta_title to sentence case and trim title/description.

### forgejo-vs-gitea-self-hosted (backlog #407)
- Verdict: minor
- Priority: medium
- Prior audit: confirmed (minor -> minor)
- Checked: Gitea tags include v28.4.0 (git ls-remote github.com/go-gitea/gitea, checked 2026-12-11), confirming article's v28.3.0 table row is one patch behind. Forgejo and Gitea license split (GPL-3.0-or-later vs MIT) and testedOn (Docker 29.2, Forgejo 17.0.2, Runner v13.2.2) present in frontmatter, supporting 2026 in title. Article read in full (249 lines), 2 inline images, FAQ last.
- Wrong/outdated: Table lists Gitea v28.3.0 as current line; v28.4.0 exists 2026-12-11. Forgejo 17.0.2 in testedOn is a dated claim and acceptable, but body presents it as current. LTS end "v15.0.x through July 2027" / "v15.0.12 supported to July 15, 2027" and 2026 selfh.st survey claim ("Forgejo passed Gitea") have no link/date in article: unverified.
- Missing: FAQ last but only 4 items (standard 6-8). Title 59 chars ok; description 153 chars near limit but acceptable. Completeness good: verify/CI test workflow, secrets, backup, HTTPS ops notes present; rollback is pin-to-LTS note only.
- Fix needed: Bump Gitea row to v28.4.0, expand FAQ to 6-8, date-stamp/link LTS and selfh.st survey claims or soften to unattributed observation.

### github-copilot-alternatives-2026 (backlog #408)
- Verdict: minor
- Priority: medium
- Prior audit: confirmed (minor -> minor)
- Checked: OpenCode Go live page shows $10 and $40 tiers and "30 models" (opencode.ai/go, checked 2026-12-11), confirming article's "31 models" drift. Copilot credit table (Pro $10/1,500, Pro+ $39/7,000, Max $100/20,000, 1 credit=$0.01) carried from prior primary-source check against docs.github.com usage-based billing (2026-12-11) and matches table in article; not re-refetched here. Article read in full (349 lines): FAQ last with 6 items, 0 inline images.
- Wrong/outdated: OpenCode cited as v2.3.2 (Nov 18, 2026) and Go as 31 models; Go page says 30 models on 2026-12-11, and OpenCode upstream has moved past v2.3.2 (prior git ls-remote lead v2.5.1; alphabetical tag listing this pass did not surface a clean max, so exact current tag unverified here). Aider v0.86.2 (Feb 12, 2026) presented without checkable source in article: unverified.
- Missing: 0 inline images in ~3,800 words (no Copilot usage/budget dashboard screenshot); no testedOn (listicle/pricing roundup, so testedOn optional per AGENTS.md, but a dated pricing-check line would help). Title has justified 2026 (Dec 4, 2026 lastmod, dated billing content). FAQ count/position compliant.
- Fix needed: Update OpenCode version line and Go model count to live page at edit date, verify or drop Aider version pin, add one pricing-dashboard screenshot, keep 2026 only with renewed dated check.

### nextdns-review (backlog #409)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: NextDNS pricing EUR 1.99/mo, 19.90/yr, 300,000-query free tier against nextdns.io/pricing (checked 2026-12-11, matches). Article read in full (307 lines): 5 FAQ Accordions under "Frequently asked questions" followed by "Final verdict" H2, 1 inline SVG diagram, no testedOn.
- Wrong/outdated: CLI "v1.50.2 in November 2026" and iOS 3.x changelog claims have no link to release notes in article: unverified. AdGuard Home comparison anchored to v1.0.0 while upstream stable is v1.0.2 (git ls-remote, checked 2026-12-11). Title/meta 2026 justified only if two-year hands-on claim is dated; no testedOn date given to justify it.
- Missing: No testedOn despite "after two years" first-hand framing; FAQ not last (Final verdict follows) and only 5 items; only 1 inline image (diagram, no dashboard capture); meta_title Title Case ("NextDNS Review (2026): Pricing...") violating sentence-case. Ops completeness good: silent free-tier cliff, no status page, fallback resolver covered.
- Fix needed: Add testedOn/dated check line, move FAQ last and expand to 6-8, link NextDNS CLI release notes or drop version pin, update AdGuard Home to v1.0.2, sentence-case title/meta_title.

### p7y-mastra-factory-self-hosted-agent-sandboxes (backlog #410)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: p9m repo exists at csakaszamok/p9m with tags through v0.9.1 (git ls-remote, checked 2026-12-11); article image pin ghcr.io/csakaszamok/p9m:0.21.1 is a dated pin, not contradicted by tag listing (different versioning surface, unverified against registry this pass). Article read in full (183 lines): FAQ last with 4 items, 2 inline images, no testedOn.
- Wrong/outdated: "238 agent PRs vs 630 human-merged PRs" Mastra Factory figure appears twice with no dated source link in article: unverified. No load-bearing version contradicted; SANDBOX_MEMORY=4g etc. defaults consistent with prior docs check (csakaszamok.github.io/p9m, 2026-12-11 lead).
- Missing: No testedOn block for a setup guide with install/verify steps; FAQ only 4 items (standard 6-8). Title is Title Case ("Self-Hosted AI Agent Sandboxes...") violating sentence-case rule (meta_title identical). Completeness good: prerequisites, host audit, verify, guardrails, backup of encryption key present.
- Fix needed: Date-stamp/source the PR counts or attribute to Mastra team post, expand FAQ to 6-8, add testedOn, sentence-case title/meta_title.

### peakcut-self-hosted-ai-video-clipper (backlog #411)
- Verdict: wrong-facts
- Priority: high
- Prior audit: confirmed (wrong-facts -> wrong-facts)
- Checked: PeakCut repo haziqahmedqasmi/PeakCut live; article's local sherpa-onnx/Parakeet transcription and Docker+Caddy deploy match upstream structure (prior fetch of upstream DEPLOY.md, 2026-12-11). Article read in full (173 lines): comparison table hardware row, FAQ last with 4 items, 2 inline images, no testedOn.
- Wrong/outdated: Comparison table says hardware needed is "Any modern laptop or 2-4 vCPU VPS"; upstream DEPLOY.md (2026-12-11 lead) says plan on 8+ CPU cores, 16 GB RAM and 200+ GB disk for shared use, transcription roughly 10x real time on 4 cores. Article understates server sizing several-fold and will mislead small-VPS buyers. "1,400+ stars in first week" is a dated historical claim, not contradicted.
- Missing: No testedOn block or version; FAQ only 4 items; small-VPS section gives disk/Cloudflare/OAuth notes but no minimum-spec example workload correcting the table. Title sentence-case ok.
- Fix needed: Correct sizing row and small-VPS section to upstream figures (8+ cores/16 GB/200 GB shared, 4-core transcription speed), expand FAQ to 6-8, add testedOn.

### pihole-vs-adguard-home-docker (backlog #412)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: AdGuard Home tags: v1.0.2 latest stable above v1.0.0 (git ls-remote github.com/AdguardTeam/AdGuardHome, checked 2026-12-11). testedOn present (Docker 29.2, Pi-hole v6.6/FTL v6.9, AdGuard Home v1.0.0, Unbound 1.22.0), justifying 2026 in meta_title. Article read in full (239 lines): FAQ last with 4 items, 2 inline images.
- Wrong/outdated: Body/table present AdGuard Home v1.0.0 as the current release; upstream stable is v1.0.2 on 2026-12-11 (testedOn v1.0.0 itself is fine as dated claim). Measured RAM figures (11.2/15.5 MiB, ~57 MiB Unbound) are author's own numbers with no dated raw `docker stats` output linked: unverified beyond testedOn disclosure.
- Missing: FAQ only 4 items; description 149 chars (over preferred length). Title sentence-case ok. Completeness good: port-53 failure mode, verify commands, fallback DNS, open-resolver hardening present.
- Fix needed: Expand FAQ to 6-8, note v1.0.2 exists (or re-test), trim description.

### postgresql-19-whats-new (backlog #413)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: PostgreSQL 19.0 release notes and announcement (postgresql.org/docs/release/19.0, checked 2026-12-11 via prior lead, consistent with article's linked release notes): REPACK (CONCURRENTLY), pg_plan_advice/pg_stash_advice, jit off by default, Nov 19, 2026 ship date all match. testedOn present (Docker 29.2, postgres:19-alpine PG 19.0). Article read in full (403 lines): FAQ last with 4 items, 2 inline images.
- Wrong/outdated: none found on load-bearing claims; REPACK identity-index and 2x-disk caveats consistent with release notes. "FK checks close to 2x faster in testing" is attributed to testing without a linked benchmark: unverified, minor.
- Missing: FAQ only 4 items (standard 6-8); description 145 chars. Title/meta sentence-case ok (PG name caps excepted). Completeness strong: verify (SELECT version), failure modes (io_workers removal, volume path), upgrade/backup/rollback checklist present.
- Fix needed: Expand FAQ to 6-8, trim description; optionally link/qualify the FK 2x claim.

### best-herdr-clients (backlog #414)
- Verdict: minor
- Priority: medium
- Prior audit: confirmed (minor -> minor)
- Checked: Herdr TUI latest tag v0.9.5 (git ls-remote github.com/herdrdev/herdr, checked 2026-12-11) matches article; "52K+ stars" still true as floor. Moshi Pro channel variance: web $69.99/yr vs App Store $89.99/yr (prior check 2026-12-11, not re-fetched this pass; treat App Store figure as lead). Article read in full (228 lines): 15 inline images, FAQ (4 items, headed "Frequently asked questions") followed by Verdict H2.
- Wrong/outdated: Moshi yearly price stated as $69.99/yr without noting store variance ($89.99/yr App Store per lead). herdr-core v0.1.21 / Desktop v0.1.16 / moshi-hook v0.4.62 tags not re-verified tag-by-tag this pass: unverified as current, dated by Nov 21, 2026 lastmod.
- Missing: FAQ not last and only 4 items; no testedOn (listicle, optional). Title/meta have 2026: justified by Nov 2026 lastmod update in article text. Security/verify completeness good (loopback ss check, tailscale serve).
- Fix needed: Move FAQ last, expand to 6-8 under `## FAQ`, footnote Moshi store pricing variance.

### best-herdr-plugins (backlog #415)
- Verdict: minor
- Priority: medium
- Prior audit: confirmed (minor -> minor)
- Checked: Herdr TUI v0.9.5 latest tag confirmed (git ls-remote, checked 2026-12-11); `herdr plugin update` in v0.9.4/v0.9.5 consistent with release line. Article read in full (218 lines): 15 inline images, FAQ (4 items) followed by "Minimal recommended stack" H2, so FAQ not last.
- Wrong/outdated: Individual plugin repos/star counts dated Nov 21, 2026 in article; not re-checked this pass, treat star counts as stale. "1,000+ community plugins" marketplace count unverified as current (article undated on that figure).
- Missing: FAQ not last, only 4 items; title 62 chars; zero human-review marketplace risk is covered, vetting/rollback (disable/uninstall) present. No testedOn (install guide would benefit).
- Fix needed: Move FAQ last and expand to 6-8, trim title if touching, re-date plugin star/marketplace counts at next pass.

### control-ai-agents-from-phone-moshi-herdr (backlog #416)
- Verdict: minor
- Priority: medium
- Prior audit: confirmed (minor -> minor)
- Checked: Herdr TUI v0.9.5 latest tag (git ls-remote, checked 2026-12-11) matches article; Moshi $69.99/yr is web yearly price with App Store variance lead ($89.99/yr) as in #414. Article read in full (194 lines): 5 inline images, FAQ (4 items) followed by "Next steps" H2.
- Wrong/outdated: Yearly Moshi price stated without channel qualifier in table and FAQ. moshi-hook v0.4.62 / hc v0.1.21 pins not re-verified tag-by-tag: unverified as current beyond Nov 21, 2026 lastmod.
- Missing: FAQ not last, only 4 items, headed "Frequently asked questions" not `## FAQ`; meta_title Title Case ("Control AI Agents From Your Phone...") violating sentence-case; title 55 chars ok. Completeness good: verify steps, pitfalls, linger/UTF-8 failure modes covered.
- Fix needed: Move FAQ last as `## FAQ`, expand to 6-8, qualify Moshi yearly pricing by channel, sentence-case meta_title.

### herdr-agent-multiplexer (backlog #417)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: Herdr TUI v0.9.5 latest tag (git ls-remote github.com/herdrdev/herdr, checked 2026-12-11) matches article; "52K+ stars" still true as floor. Article read in full (272 lines): hands-on review with "How I use Herdr day to day", FAQ (5 items) followed by Verdict H2, 4 inline images, no testedOn.
- Wrong/outdated: "$6M seed led by Bessemer Venture Partners, relicensed to Apache-2.0" and Y Combinator backing claims have no source link in article: unverified. Desktop v0.1.16 / herdr-core v0.1.21 tags not re-verified tag-by-tag this pass.
- Missing: No testedOn block for a hands-on review; FAQ not last and only 5 items; title 61 chars. meta_title Title Case ("Herdr Review (2026): TUI, Desktop App...") violating sentence-case. Completeness otherwise strong: caveats, detach-vs-stop, linger failure mode present.
- Fix needed: Add testedOn block, move FAQ last and expand to 6-8, source or drop funding claim, sentence-case meta_title.

### herdr-app-layouts-mods (backlog #418)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Article read in full (252 lines), 26 inline images, dated body counts ("As of November 21, 2026... 312 layouts, 576 mods, 533 contributors"; stars dated Nov 21, 2026 in section headings). Live gallery at herdr.dev/gallery is JS-rendered, so current counts could not be re-verified this pass: unverified as current figures (checked 2026-12-11 attempt).
- Wrong/outdated: Headline counts in title/description ("312+ workspace gallery") presented undated while body dates them Nov 21, 2026; by 2026-12-11 they are stale-by-date, not proven false. Community star counts (skillshare 2,994, Shepherdr 1,113) likewise dated in body only.
- Missing: FAQ (4 items) followed by Verdict, not last. No testedOn (gallery tour, optional). Title/meta 2026 justified by Nov 2026 content.
- Fix needed: Date-stamp counts/stars in title and description or drop exact counts from title, move FAQ last and expand to 6-8.

### hermes-kanban-setup-guide (backlog #419)
- Verdict: minor
- Priority: low
- Prior audit: partially confirmed (minor -> minor)
- Checked: Hermes tags include v0.23.4, v0.23.5 and v0.23.6 (git ls-remote github.com/NousResearch/hermes-agent, checked 2026-12-11), so article's "current stable release is v0.23.4 (2026-11-23)" is behind. Article read in full (560 lines): quickAnswer present, final `## FAQ` has 6 Accordions (compliant count), plus a 6-item troubleshooting Accordion group earlier in body that prior audit appears to have counted toward a 12-item FAQ.
- Wrong/outdated: v0.23.4 presented as current; v0.23.5/v0.23.6 tags now exist. Version references (v2026.5.7 "Tenacity", GHSA-p22p-9ph6-gmrh fix in v0.23.2+) not individually re-verified this pass: unverified.
- Missing: No testedOn frontmatter despite setup-guide form with verify ladder. Title has justified 2026 (Nov 27, 2026 lastmod). Completeness strong: prerequisites, diagnostics/dry-run verify, failure modes, cost and ops notes present.
- Fix needed: Note v0.23.5/v0.23.6 (canary vs stable as appropriate at edit date), add testedOn; no FAQ trim needed for the final section (6 items), but consider relabeling troubleshooting group so counters do not read it as FAQ.

### opencode-setup-guide (backlog #420)
- Verdict: minor
- Priority: medium
- Prior audit: confirmed (minor -> minor)
- Checked: OpenCode tags reach v2.5.1 (git ls-remote github.com/anomalyco/opencode, pattern v2.*, checked 2026-12-11); OpenCode Go page shows $10/$40 tiers and "30 models" (opencode.ai/go, checked 2026-12-11). Article read in full (532 lines): quickAnswer and timeToComplete present, FAQ last with 8 items, 0 inline images, no testedOn.
- Wrong/outdated: Release cited as v2.3.2 (Nov 2026) in three places including Docker pin `ghcr.io/anomalyco/opencode:2.3.2`; upstream is v2.5.1 on 2026-12-11. "31 models" on OpenCode Go (intro, pricing table, FAQ); live Go page says 30 models. Stars "228K+" still true as floor.
- Missing: 0 inline images in ~3,700 words (no terminal or Go-limits screenshot); no testedOn block for a hands-on install guide. Title/meta sentence-case ok, no unjustified year.
- Fix needed: Update version references and Docker pin to current v2.x at edit date, correct Go model count to live page, add testedOn block and one real terminal screenshot.

15 of 15 posts checked; missing: none
