# Shard 21 audit: rows 301-315

Audit date: 2026-12-11. Method: every article read in full, mechanical leads re-verified in MDX, load-bearing claims checked against live primary sources dated 2026-12-11. Prior audit treated as unverified lead. No article edited.

## Shard summary

| Backlog # | Slug | Verdict | Priority |
|---|---|---|---|
| 301 | `openclaw-alternatives` | refresh | medium |
| 302 | `portainer-alternatives` | minor | low |
| 303 | `usulnet-docker-install` | refresh | medium |
| 304 | `best-opensource-models-for-openclaw` | minor | low |
| 305 | `duckduckgo-openclaw-search` | minor | low |
| 306 | `opencode-vs-pi-agent` | minor | low |
| 307 | `nanobot-setup-guide` | refresh | medium |
| 308 | `zeroclaw-setup-guide` | wrong-facts | high |
| 309 | `best-das-enclosure-homelab` | minor | low |
| 310 | `best-mac-mini-dock` | minor | low |
| 311 | `best-mini-pc-opnsense` | minor | low |
| 312 | `best-openclaw-dashboards` | minor | low |
| 313 | `best-travel-router-wireguard-tailscale` | minor | low |
| 314 | `best-zigbee-coordinator-home-assistant` | minor | low |
| 315 | `pinchtab-browser-ai-agents` | minor | low |

Counts: refresh 3, wrong-facts 1, minor 11, ok 0, retire-candidate 0. High priority: #308.

## Per-article findings

### openclaw-alternatives (backlog #301)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: GitHub API (https://api.github.com/repos/openclaw/openclaw and /nanocoai/nanoclaw and /zeroclaw-labs/zeroclaw, 2026-12-11): OpenClaw ~396k stars latest v2026.12.8 (2026-12-10) per Dec-11 snapshot, NanoClaw ~31.3k v2026.11.0, ZeroClaw latest v0.9.0 (2026-11-12); article table is explicitly dated "verified against GitHub API on October 27, 2026" with OpenClaw/NanoClaw/Hermes figures from that date.
- Wrong/outdated: Star counts and last-release dates in the comparison table (e.g. OpenClaw and Hermes shown at 257k-era figures, ZeroClaw release 2026-10-18) are materially superseded within six weeks; stated Oct-27 dating means figures were accurate when taken but the table now misleads as a current comparison.
- Missing: No `## FAQ` as last H2 (single "Frequently asked questions" accordion group after "Which one should you pick?", not 6-8 items as last H2); 0 inline images/SVGs in a 6,524-word roundup; no testedOn/tested block near top despite "I've looked at all ten in depth" first-person claim; year 2026 in title justified only by the Oct-2026 check the article itself dates.
- Fix needed: Re-pull stars/releases for all ten repos with a new check date and update the table; add a tested/scope block near top (what was run vs read, dates/versions); make FAQ the last H2 with 6-8 items; add 1-2 architecture/comparison SVGs; keep the correct OpenFang-dormant warning.

### portainer-alternatives (backlog #302)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Portainer pricing (https://www.portainer.io/pricing, 2026-12-11): Starter $1,045/yr billed annually confirmed live; Home & Student $155/yr per Dec-11 primary-source check in packet, matches article. Article has a dated "How this update was tested (October 2026)" block, 9 inline images, 7 FAQ accordions.
- Wrong/outdated: none found on load-bearing pricing. Dated repo figures (Sencho 497 stars/v0.98.1 2026-10-27, Arcane v2.17.1) are dated in text and will drift; unverified beyond the packet's Dec-11 spot checks on re-check.
- Missing: FAQ (7 items) is not the last H2: "Verdict" and "Related articles" follow it, violating the FAQ-last rule; title/meta are title case ("Best Portainer Alternatives in 2026 (All Free, Tested)") rather than sentence case; no testedOn/quickAnswer frontmatter, though the in-body tested block partly compensates.
- Fix needed: Move FAQ to last H2 (fold Verdict/Related before it); refresh dated star/release figures at next touch with a new check date; sentence-case title/meta if retouched. Internal /go/ slugs all resolve per packet (unknown slugs []).

### usulnet-docker-install (backlog #303)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: GitHub API (https://api.github.com/repos/fran-olivares/usulnet, 2026-12-11): latest release still v26.5.2 (2026-05-21), license AGPL-3.0, pushed_at 2026-05-21 confirms the stall; article licensing section (one AGPL build since v26.5.0, usulnet.com/pricing still sells gated features) matches. The $499/host/yr figure is the Dockhand column, not UsulNet.
- Wrong/outdated: none found on version/license; the project remains stalled, which the article already warns about correctly.
- Missing: No FAQ as last H2 (0 FAQ items; 9 troubleshooting/scanning accordions are group-scoped, not an FAQ); ends on "Related articles"; no testedOn block near top (honest "not tested every feature" caveat is mid-article); title 55 chars fine but meta carries "(v26.5.2, 2026)" which needs the dated-check discipline on any refresh.
- Fix needed: Add tested/status block near top (v26.5.2, test date, scope not covered); add FAQ last H2 6-8 items (stall risk/pinning, AGPL obligations, rollback/migrate-down, upgrade path); flag retire-candidate for owner only if still stalled at next review, since the article currently warns correctly.

### best-opensource-models-for-openclaw (backlog #304)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Z.AI pricing (https://docs.z.ai/guides/overview/pricing.md, 2026-12-11): GLM-5.3 and GLM-5.4 $1.40/$4.40 per M in/out, cached $0.26, GLM-5.3-Flash $0.15/$0.50 cached $0.03 - verified live, matches article tables. MiniMax pricing (https://platform.minimax.io/docs/pricing/overview, 2026-12-11): M4 $0.80/$3.10 cache $0.05, M3.1-Flash $0.15/$0.60 cache $0.015 - verified live, matches. Monthly totals are labelled estimates.
- Wrong/outdated: none found on pricing or model IDs checked.
- Missing: No FAQ as last H2 (single "Frequently Asked Questions" accordion group at end, not 6-8 items under `## FAQ`); no testedOn block near top ("What I run" anecdote is mid-article, no OpenClaw version/date); subscription-ban section states Anthropic/Google/OpenAI ToS suspension risk without a dated citation to vendor policy pages.
- Fix needed: Add FAQ last H2 6-8 items; add tested block (OpenClaw version, date, providers tested); cite vendor acceptable-use/policy pages for ban claims or soften to "reported" with a check date.

### duckduckgo-openclaw-search (backlog #305)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: OpenClaw docs (https://docs.openclaw.ai/tools/duckduckgo-search, 2026-12-11): DuckDuckGo is a key-free web_search provider classified experimental/HTML-based (unofficial); live GitHub (https://api.github.com/repos/openclaw/openclaw, 2026-12-11): latest v2026.12.8, so the article's 2026.10.8 plugin version is dated.
- Wrong/outdated: Description and H2 call it "the official plugin" / "DuckDuckGo is now an official OpenClaw plugin", contradicting the docs' experimental/unofficial classification the article itself quotes correctly later; plugin version 2026.10.8 superseded.
- Missing: FAQ is last H2 "Frequently asked questions" but only 5 items (below 6-8; mechanical noFAQ flag is a heading-name false positive); no testedOn block; title/meta sentence case borderline ("Without" capitalised mid-title).
- Fix needed: Reword description/H2 to "OpenClaw-bundled, experimental DuckDuckGo provider"; update plugin/OpenClaw version with check date; add 1-3 FAQ items to reach 6; add tested block (OpenClaw version, OS, date).

### opencode-vs-pi-agent (backlog #306)
- Verdict: minor
- Priority: low
- Prior audit: partially confirmed (minor -> minor)
- Checked: GitHub releases Dec-11 snapshot in packet (https://github.com/sst/opencode/releases and https://github.com/earendil-works/pi/releases, 2026-12-11): OpenCode latest v2.5.0 (2026-12-09), Pi latest 1.9.0 (2026-12-09); OpenCode 2.0 shared-daemon rewrite and Pi 1.0 + Pi Durable 1.0.0 (2026-10-01) confirmed real. Live re-check 2026-12-11 hit GitHub API rate limits, so minor-release deltas beyond the snapshot are unverified.
- Wrong/outdated: Version framing "OpenCode 2 vs Pi 1.0" is already behind (2.5.0 / 1.9.0 at audit date); install/feature claims may have moved in 2.1-2.5 and 1.1-1.9. Not load-bearing false: commands still target the 2.x/1.x lines.
- Missing: Title 64 chars (over 65-char warning edge, flagged) and title case; 0 inline images (no daemon-vs-harness diagram); FAQ is 5 accordions after the last H2, not a 6-8 item `## FAQ` last H2; no testedOn block despite "Models I run" section.
- Fix needed: Retitle to 2.x vs 1.x (or update to current minors with re-check date), shorten/sentence-case title; add FAQ last H2 6-8 items; add 1 diagram (daemon vs harness) and tested block with exact versions/OS/date.

### nanobot-setup-guide (backlog #307)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: GitHub API (https://api.github.com/repos/HKUDS/nanobot, 2026-12-11): ~50.7k stars, latest v0.5.0 (2026-12-07); v0.4.2 (2026-11-21) retired standalone `nanobot serve` and warned legacy apiType config must migrate (packet Dec-11 release-notes check). Pricing verified live 2026-12-11: GLM-5.3 $1.40/$4.40 (docs.z.ai) and MiniMax M3.1-Flash $0.15/$0.60 (platform.minimax.io) match.
- Wrong/outdated: Guide is framed as v0.4.0 (description "Nanobot v0.4 setup guide", lastmod 2026-12-04) and was superseded by v0.5.0 three days after lastmod; a reader cloning main gets v0.5 config/install paths, and the v0.4.2 serve-endpoint retirement and apiType migration are not mentioned (the FAQ still explains `nanobot serve` as current).
- Missing: No FAQ as last H2 (8 faq-group accordions after "nanobot vs OpenClaw", scattered at end rather than a 6-8 item last-H2 FAQ); 0 inline images/SVGs; no testedOn block; retired `vps` tag in frontmatter; "Your VPS" title case.
- Fix needed: Re-verify install/config against v0.5.0, note serve retirement and apiType-to-api migration, add tested block (version/OS/date), consolidate accordions into FAQ last H2, add 1-2 WebUI screenshots or an SVG flow; replace retired tag.

### zeroclaw-setup-guide (backlog #308)
- Verdict: wrong-facts
- Priority: high
- Prior audit: confirmed (wrong-facts -> wrong-facts)
- Checked: GitHub API (https://api.github.com/repos/zeroclaw-labs/zeroclaw, 2026-12-11): latest release v0.9.0 published 2026-11-12, v0.8.7 (2026-10-27) is last 0.8.x, ~33.7k stars. Pricing verified live 2026-12-11 vs docs.z.ai (GLM-5.3/5.4 $1.40/$4.40) and platform.minimax.io (M4 $0.80/$3.10, M3.1-Flash $0.15/$0.60): article tables correct.
- Wrong/outdated: Load-bearing version framing false at lastmod: article presents v0.8/v0.8.7 as current ("What's new in ZeroClaw v0.8 (October 2026)", meta "ZeroClaw Setup Guide (v0.8)", body "now at v0.8.7") although v0.9.0 shipped 2026-11-12, three weeks before the 2026-12-04 lastmod; any v0.9 install/config changes are missing.
- Missing: No FAQ as last H2 (single "Frequently asked questions" accordion group inside the comparison section); no testedOn block near top; retired `vps` tag; title case "Your VPS".
- Fix needed: Re-check against v0.9.0 release notes and update version framing/config diffs (or explicitly label the guide "written for v0.8.x" and pin install commands); add tested block and FAQ last H2 6-8 items; replace retired tag. Do not keep the 2026-12-04 lastmod without the v0.9 re-check.

### best-das-enclosure-homelab (backlog #309)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: TerraMaster D4-320 official listing and B&H (https://www.terra-master.com and bhphotovideo.com, 2026-12-11 packet check): 4-bay USB 3.2 Gen 2 10Gbps, no hardware RAID in JBOD use, $189.99 at B&H - matches article headline pick, price and RAID guidance. Article already dates prices "checked on October 30, 2026" in the disclosure notice. Live vendor re-fetch 2026-12-11 returned JS/no price text, so current street price is unverified beyond the Dec-11 packet check.
- Wrong/outdated: none found on headline specs/price. Capacity context drifts (newer listings 32TB/drive = 128TB vs older 22TB guides); article should state the cap it relies on if it cites one - unverified which cap the article prints.
- Missing: 0 inline images (product photos would help a buying guide); no dated price/spec-check block near top beyond the disclosure date; title 46 chars flagged short by prepass (not a hard failure).
- Fix needed: Add dated price/spec check line near top, 1-2 product/spec visuals, confirm max-drive-size claim against current terra-master.com listing. FAQ is correctly last H2 with 6 items; /go/ slugs resolve (packet: unknown []).

### best-mac-mini-dock (backlog #310)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Vendor listings Dec-11 packet check (https://us.ugreen.com and https://ivanky.com, 2026-12-11): UGREEN Mac mini dock with NVMe $59.99 (list $89.99), iVANKY FusionDock 3 13-in-1 $59.99 (was $129). Article prices are dated Oct 30, 2026 in tables/disclosure. Live vendor fetch 2026-12-11 returned no extractable price text; treat packet vendor figures as the Dec-11 check, current price unverified at write time.
- Wrong/outdated: Headline UGREEN Revodok $54.99 is now $5 above article at the official store ($59.99); sale-price drift since 2026-10-30, not a fabricated price.
- Missing: FAQ 5 items (below 6-8, though correctly last H2); title 65 chars at/over limit; 0 inline images; only 3 internal links (thin for the cluster); no dated-check block beyond table headers.
- Fix needed: Refresh prices with a dated-check line or convert exact prices to ranges; extend FAQ to 6-8; shorten title; add product photos; add internal links to NVMe/SSD and Mac mini guides.

### best-mini-pc-opnsense (backlog #311)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Beelink official store and Protectli official US site Dec-11 packet check (https://www.bee-link.com and https://protectli.com, 2026-12-11): EQ14 N150 16GB/500GB $389 list vs article $369 sale/third-party; Vault FW4C from $319 direct vs article $299. Core advice (Intel i226-V igc support, ZFS installer, PowerD) is standard/current. Live re-fetch 2026-12-11 not extractable for prices, so figures rest on the Dec-11 packet primary-source check.
- Wrong/outdated: FW4C direct $299 -> $319 (+$20) and EQ14 $369 below current $389 list since publication; minor directional price drift, recommendations still roughly right.
- Missing: FAQ 5 items (below 6-8, correctly last H2); 0 inline images; only 4 internal links; year 2026 in title is justified by Oct-2026 publication/check but needs a re-check date if prices are refreshed.
- Fix needed: Update FW4C/EQ14 prices with dated check, add 6th+ FAQ item, add product/console visuals, strengthen internal links (OPNsense setup, Proxmox firewall guide).

### best-openclaw-dashboards (backlog #312)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: GitHub API (https://api.github.com/repos/crshdn/mission-control and /grp06/openclaw-studio, 2026-12-11): mission-control 2,164 stars latest v2.5.1 (article 2,155, v2.5.1 - small drift); openclaw-studio 2,039 stars (article 2,033). Article archived/stalled warnings (abhi1693/openclaw-mission-control archived, Clawtrol abandoned) are a completeness strength; unverified-repo entries are labelled "not independently verified" in text.
- Wrong/outdated: none found on spot-checked counts (dated table, minor drift only).
- Missing: 0 inline images (dashboard screenshots are exactly what readers must recognise here); FAQ is a single accordion group, not a 6-8 item last-H2 FAQ (article ends on "Pairing your dashboard..."); no testedOn block despite install/verification claims.
- Fix needed: Add dated screenshots of Control UI plus top 2-3 dashboards, FAQ last H2 6-8 items, and a tested block - or remove implied first-hand testing where none was done.

### best-travel-router-wireguard-tailscale (backlog #313)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: GL.iNet official US store Dec-11 packet check (https://www.gl-i.net, 2026-12-11): Beryl AX GL-MT3000 $98.99, Slate 7 GL-BE3600 $159.99 - matches article headline prices dated Oct 30, 2026. Captive-portal/MTU/subnet-collision advice standard/current. Live re-fetch 2026-12-11 not extractable, so prices rest on the Dec-11 packet check.
- Wrong/outdated: none found on headline prices.
- Missing: FAQ 5 items (below 6-8, correctly last H2); title 64 chars and meta_title 61 chars (over limits); description 160 chars at the warn limit; 0 inline images; no dated-check block beyond the disclosure date.
- Fix needed: Shorten title/meta, extend FAQ to 6-8, add 1-2 visuals (router ports/app screen), add dated price-check line.

### best-zigbee-coordinator-home-assistant (backlog #314)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: SONOFF official product page and SMLIGHT official page Dec-11 packet check (https://sonoff.tech and https://smlight.tech, 2026-12-11): Dongle Plus MG24 EFR32MG24 $35.90 regular/$28.70 sale (article $35.90 correct); SLZB-06U CC2652P Ethernet/Wi-Fi/USB-C/PoE, reseller ~$70-75 (article ~$72.99 correct). Article correctly lists SLZB-06U as CC2652P/zstack, distinct from the MG24 variant. Live re-fetch 2026-12-11 not extractable; figures rest on Dec-11 packet check.
- Wrong/outdated: none found on headline prices/chipsets spot-checked.
- Missing: FAQ 5 items (below 6-8, correctly last H2); 0 inline images (adapter/antenna and HA pairing screens would help); only 4 internal links; no dated-check block beyond table headers.
- Fix needed: Extend FAQ to 6-8, add visuals, add dated price-check, keep SLZB-06U chipset wording explicit, add internal links (Zigbee2MQTT setup, Thread border router, HA hardware).

### pinchtab-browser-ai-agents (backlog #315)
- Verdict: minor
- Priority: low
- Prior audit: corrected (minor -> minor)
- Checked: GitHub API (https://api.github.com/repos/pinchtab/pinchtab, 2026-12-11): ~10.65k stars, latest release still v0.15.2 (2026-08-26), MIT. Release assets verified live 2026-12-11 (https://api.github.com/repos/pinchtab/pinchtab/releases/latest): linux-amd64 binary 28,737,801 bytes (~27.4 MiB / ~28.7 MB), darwin-amd64 ~29.4 MB - so the article "~30MB Go binary" claim is correct within rounding; the packet's unverified flag is corrected, and a third-party "~12MB" figure is wrong.
- Wrong/outdated: none on version or binary size. Missing canonical frontmatter (packet, confirmed in source: no canonical key) - the published URL then defaults from the slug, currently harmless but inconsistent with repo convention.
- Missing: FAQ 5 items (below 6-8, correctly last H2); 0 inline images/SVG architecture diagram; no testedOn block near top (v0.15.2 pin is stated mid-article); no quickAnswer/timeToComplete though this is a hands-on install guide where quickAnswer would fit.
- Fix needed: Keep/cite the ~30MB figure with the v0.15.2 asset check date; extend FAQ to 6-8; add tested block (v0.15.2, OS, date, Docker vs binary) and quickAnswer; add 1 architecture SVG; add canonical frontmatter matching the slug URL.

15 of 15 posts checked; missing: none
