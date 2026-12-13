# Shard 22 audit (rows 316-330)

Live checks dated 2026-12-11.

## Shard summary

| Backlog # | Slug | Verdict | Priority |
|---|---|---|---|
| 316 | `fish-shell-macos-setup` | refresh | medium |
| 317 | `picoclaw-setup-guide` | minor | low |
| 318 | `fish-shell-starship-prompt` | refresh | medium |
| 319 | `fish-shell-vs-zsh` | refresh | medium |
| 320 | `best-fish-shell-plugins` | refresh | medium |
| 321 | `best-open-source-grok-bot-alternatives` | refresh | medium |
| 322 | `best-terminal-multiplexers` | minor | low |
| 323 | `fish-shell-history-persistence` | minor | low |
| 324 | `nanoclaw-deploy-guide` | minor | medium |
| 325 | `nullclaw-deploy-guide` | refresh | medium |
| 326 | `nvm-fish-shell` | wrong-facts | high |
| 327 | `best-free-dictation-apps` | wrong-facts | high |
| 328 | `best-nas-for-plex` | wrong-facts | high |
| 329 | `fish-shell-abbreviations-vs-aliases` | refresh | medium |
| 330 | `fish-shell-autocomplete-suggestions` | minor | low |

Counts: ok 0, minor 5, refresh 7, wrong-facts 3, retire-candidate 0 (total 15). High priority: #326, #327, #328.

## Per-article findings

### fish-shell-macos-setup (backlog #316)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: Fish latest 4.9.x tag 4.9.3 via git ls-remote github.com/fish-shell/fish-shell tags 2026-12-11, matching article "4.9.x, Homebrew formula checked October 2026" and 4.9.3 examples; Homebrew install, /etc/shells, chsh/dscl verify and rollback steps read in full, no wrong command found; structural grep 2026-12-11: last H2 "Related guides", 0 FAQ accordions, 0 inline images, no testedOn/quickAnswer/timeToComplete, 0 prose dashes/curly quotes.
- Wrong/outdated: none found. Year 2026 in title/meta is justified by the dated October 2026 check and lastmod 2026-10-31.
- Missing: No FAQ H2 at all (standard requires FAQ as last H2 with 6-8 items); no testedOn block near top (tool/version/OS/date), only an inline "checked October 2026" phrase; no inline screenshot (optional for terminal prose, one Ghostty/fish_config capture would help). Otherwise complete: prereqs, verify, troubleshooting, rollback/uninstall, health check. quickAnswer/timeToComplete could suit an install guide but are not mandatory.
- Fix needed: Add testedOn block (Fish 4.9.3, macOS version tested, date) and a 6-8 item FAQ as last H2; keep 2026 year.

### picoclaw-setup-guide (backlog #317)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: PicoClaw latest tag v0.3.1 via git ls-remote github.com/sipeed/picoclaw 2026-12-11, matching pinned version; article's GLM-5.4 (Coding Plan Nov 23, Model API Dec 2, 2026) keeping GLM-5.3 for open weights and MiniMax M4 shipped Dec 3, 2026 read in full (model pricing figures $1.40/$4.40, $0.15/$0.50, M4 $0.80/$3.10 marked unverified here, no live vendor pricing page fetched in this pass); retired MiniMax-M2.5/glm-4.7 migration notice present with 2026-11-18 stop date; structural grep: FAQ last H2 with 10 group="faq" accordions, 2 inline SVG visuals, no testedOn, 0 dashes/curly quotes; tags include retired "vps".
- Wrong/outdated: none load-bearing proven. Tag "vps" is retired taxonomy (replace with specific tag).
- Missing: FAQ has 10 items, standard is 6-8; no formal testedOn block despite hands-on scope. Otherwise complete: prereqs, install variants, verify, troubleshooting, systemd hardening, backup/teardown, rollback, cost notes.
- Fix needed: Trim/merge FAQ to 8 items; add testedOn (PicoClaw v0.3.1, Go version, OS, date tested); replace retired "vps" tag.

### fish-shell-starship-prompt (backlog #318)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: Starship latest tag v1.28.0 via git ls-remote github.com/starship/starship 2026-12-11 (v1.27.0 also present); Fish 4.9.3 latest as #316; install methods, `starship init fish`, preset/-f behaviour and starship.toml sections read in full, no wrong command found; structural grep: no FAQ, last H2 "Further reading", 0 inline images, no testedOn, 0 dashes.
- Wrong/outdated: Article pins "Updated for Starship v1.27.0, October 2026" and "you should see v1.27.0 or later"; latest tag is v1.28.0, so the pin is one release behind (advice still safe). Title/meta 2026 year is justified by the October 2026 check.
- Missing: No FAQ; no inline prompt screenshot (directly useful for a prompt-setup guide); no testedOn block.
- Fix needed: Bump version note to v1.28.0 (or "v1.27.0 checked, latest v1.28.0"); add testedOn block and 6-8 item FAQ as last H2; add one prompt screenshot.

### fish-shell-vs-zsh (backlog #319)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: Fish 4.9.3 and Zsh 5.9.2 latest tags via git ls-remote github.com/fish-shell/fish-shell and github.com/zsh-users/zsh 2026-12-11, matching article's stated Fish 4.9.3 (Sep 2026) / Zsh 5.9.2 (Jul 2026); POSIX-incompatibility and plugin-ecosystem claims read in full; 2 inline SVG visuals present; structural grep: no FAQ, last H2 "So which one should you pick?", no testedOn, 0 dashes.
- Wrong/outdated: none found. Year 2026 in title is legitimate (re-checked Nov 2026, lastmod 2026-11-01). Title/meta are Title Case ("Which Should You Choose?"), not sentence case per AGENTS.md.
- Missing: No FAQ section; performance table gives ballpark numbers with hyperfine commands but no dated measured numbers/machine (acceptable as "run it yourself", a testedOn line would strengthen it).
- Fix needed: Add 6-8 item FAQ as last H2; add testedOn (Fish 4.9.3 / Zsh 5.9.2, OS, date); put title/meta in sentence case.

### best-fish-shell-plugins (backlog #320)
- Verdict: refresh
- Priority: medium
- Prior audit: corrected (refresh -> refresh)
- Checked: Fisher latest tag 4.4.8 and Tide latest v6.2.1 via git ls-remote 2026-12-11, matching article; Fish 4.9.3 baseline confirmed as #316; fdfind/batcat symlink workaround and Fisher install commands read in full, no wrong command; BUT nvm.fish latest tag is now 3.1.0 via git ls-remote github.com/jorgebucaran/nvm.fish 2026-12-11 (see #326), while article states "The current release is 2.2.17"; structural grep: no FAQ, last H2 "Where to find more plugins", 0 inline images, no testedOn, 0 dashes. Title/meta Title Case, not sentence case.
- Wrong/outdated: nvm.fish "current release is 2.2.17" is superseded by 3.0.0/3.1.0 (Nov 30 / Dec 3, 2026). Individual plugin star/activity claims carry no dated check in article (unverified).
- Missing: No FAQ; no inline images; no testedOn block (Fish version/OS/date).
- Fix needed: Update nvm.fish release line to 3.1.0; add testedOn block and 6-8 item FAQ as last H2; date-stamp or drop star counts; sentence-case title/meta.

### best-open-source-grok-bot-alternatives (backlog #321)
- Verdict: refresh
- Priority: medium
- Prior audit: partially confirmed (refresh -> refresh)
- Checked: X Subscription pricing at primary source docs.grok.com/x-subscription/pricing fetched 2026-12-11: Free $0, Plus $8/mo (no Grok Bot), Premium $30/mo, Super $100/mo, Ultra $200/mo, Grok Bot included on Premium/Super/Ultra; article cost table lists only Cursor plans ($20/$60/$200, Teams $40/user - Cursor figures unverified in this pass, no Cursor page fetched) and omits X Subscription tiers; article does date its star checks (Oct 23 / Nov 4 / Nov 27, 2026 in the "How I picked" notice and Hermes 266.5k on Nov 27), correcting the prior "unverified" blanket; 10 inline images, 2 video embeds read in full; structural grep: FAQ has 6 items but is not last H2 ("Final thoughts" follows), title 45 chars (short of 50-60), 0 dashes.
- Wrong/outdated: Cost section incomplete as of its Nov 27 rewrite: omits The X Subscription (Premium $30 is now a Grok Bot route, Plus $8 has none) per docs.grok.com/x-subscription/pricing 2026-12-11. Star counts are dated in text but Oct/Nov-dated and volatile (unverified at 2026-12-11).
- Missing: FAQ not last H2; title below length target; no testedOn/date-checked block per project beyond the selection notice.
- Fix needed: Add X Subscription tiers (and check Cursor Teams Premium) to the cost table; move FAQ to last H2 (or merge "Final thoughts" before it); lengthen title toward 50-60 chars; re-date star counts or drop them.

### best-terminal-multiplexers (backlog #322)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Zellij v0.46.1 and Herdr v0.9.5 latest tags via git ls-remote 2026-12-11, matching article; tmux latest tag is now 3.8a via git ls-remote github.com/tmux/tmux 2026-12-11, so "tmux 3.8 stable" is one patch behind; frontmatter read direct: title/meta/description/imageAlt all say 2027 while body says versions/stars verified 2026-12-07 and lastmod 2026-12-07; structural grep: FAQ last H2 with 6 items, 7 inline images, 3 video embeds, 0 dashes, no testedOn field (dated verify line in body substitutes).
- Wrong/outdated: Year-ahead 2027 in title/meta/description violates the year-only-when-checked-that-year rule (checked Dec 2026); tmux 3.8 superseded by 3.8a.
- Missing: none notable besides above.
- Fix needed: Change 2027 to 2026 in title/meta/description/imageAlt (or re-check in 2027 and bump lastmod); bump tmux references to 3.8a.

### fish-shell-history-persistence (backlog #323)
- Verdict: minor
- Priority: low
- Prior audit: partially confirmed (minor -> minor)
- Checked: Fish 4.9.3 latest tag via git ls-remote 2026-12-11, matching article dating (2026-09-08); history file location, `history search/merge/clear`, private mode (`fish -P`, `set fish_history ""`), leading-space rule and `fish_should_add_to_history` read in full, no wrong command found; Atuin latest tag is now v18.28.0 via git ls-remote github.com/atuinsh/atuin 2026-12-11 (prior audit cited v18.27.0, already superseded); structural grep: FAQ (6 items) followed by "## Related guides", 0 inline images, no testedOn, 0 dashes. Title carries 2026, justified by Nov 2026 lastmod.
- Wrong/outdated: Atuin "v18.24.5 and is actively maintained" (Nov 2026 wording) is stale vs v18.28.0 latest. Non-load-bearing.
- Missing: FAQ is not the last H2; no inline images (low need for terminal guide); no testedOn block.
- Fix needed: Move FAQ to last H2 (after Related guides or fold links in); update Atuin version mention to v18.28.0 or drop the pin; add testedOn line (Fish 4.9.3, OS, date).

### nanoclaw-deploy-guide (backlog #324)
- Verdict: minor
- Priority: medium
- Prior audit: confirmed (minor -> minor)
- Checked: Upstream latest stable tag v2026.11.0 via git ls-remote github.com/nanocoai/nanoclaw 2026-12-11; article's v2 architecture (per-session Docker containers, `bash nanoclaw.sh` installer, OneCLI vault, WhatsApp default channel, Docker-only runtime) read in full and consistent with that repo lineage; article intro does name CalVer `v2026.10.x`; FAQ is a single Accordion at the end (last H2 "FAQ") containing 7 bold Q&As, so mechanical FAQcount=1 understates it; 0 inline visuals, no testedOn, 0 dashes; tags include retired "vps".
- Wrong/outdated: Version framing is generic "v2"/"v2026.10.x" while upstream stable is 2026.11.0; not false, but readers cannot tell which release was checked. No load-bearing claim proven wrong.
- Missing: No inline visuals (message-lifecycle/container diagram would help, as in PicoClaw guide); no testedOn block stating checked release/date; FAQ single-accordion shape deviates from standard 6-8 Accordion items under the FAQ H2.
- Fix needed: State checked upstream release (2026.11.x) and date near top in testedOn; convert FAQ accordion to standard 6-8 items or keep labelled clearly; add one architecture SVG diagram; replace retired "vps" tag.

### nullclaw-deploy-guide (backlog #325)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: NullClaw latest stable tag v2026.5.29 via git ls-remote github.com/nullclaw/nullclaw 2026-12-11, matching pinned tag; Zig latest is 0.17.1 via ziglang.org/download/index.json fetched 2026-12-11, but article correctly pins Zig 0.16.0 for the build (upstream requirement, unchanged); install paths (Homebrew/Docker/Compose/prebuilt/source), providers/channels/memory/sandbox/systemd sections read in full via headings and body; structural grep: no FAQ H2 (one mid/end Accordion block after "NullClaw vs ZeroClaw..." comparison H2, containing 9 bold Q&As), 0 inline images, no testedOn, 0 dashes; tags include retired "vps"; 2 absolute bitdoze.com body links (secure-ssh guide) resolve to a real slug.
- Wrong/outdated: none proven wrong, but headline numbers (~8,200 stars, 5,300+ tests, 50+ providers, 19 channels, "978 KB / 1 MB binary", "boots in under 2 ms") are project-claimed with no dated check in article; article itself flags 678 KB hand-built vs ~4-6.5 MB official binaries and attributes benchmarks to NullClaw's Feb-2026 snapshot.
- Missing: No FAQ H2 as last H2 with 6-8 items; no inline images; no testedOn block (NullClaw tag/Zig/OS/date).
- Fix needed: Promote FAQ to last H2 with 6-8 items; add testedOn block; date-stamp or drop unverified counts; add one gateway/channel SVG; replace retired "vps" tag.

### nvm-fish-shell (backlog #326)
- Verdict: wrong-facts
- Priority: high
- Prior audit: confirmed (wrong-facts -> wrong-facts)
- Checked: nvm.fish latest tags 3.1.0 and 3.0.0 via git ls-remote github.com/jorgebucaran/nvm.fish 2026-12-11; 3.0.0 release page fetched 2026-12-11 lists "Fix `.nvmrc` files with spaces or Windows line endings" and "Add `nvm deactivate`"; article (lastmod 2026-11-04) read in full states latest tagged release 2.2.17 (2025-02-07), "low-maintenance", pins `fisher install jorgebucaran/nvm.fish@2.2.17`, and claims strict `.nvmrc` parsing ("`22 # my project` will fail"); Node LTS table (22 Jod / 24 Krypton / 26 Lithium) unverified in this pass beyond prior check; structural grep: no FAQ, last H2 "Related guides", 0 inline images, no testedOn, 0 dashes, retired "node" tag.
- Wrong/outdated: Load-bearing staleness: 2.2.17 pin and "low-maintenance" framing superseded by 3.0.0 (Nov 30) / 3.1.0 (Dec 3, 2026); the strict `.nvmrc` spaces/CRLF failure claim is exactly what 3.0.0 fixed. Troubleshooting advice repeating strict parsing is likewise outdated.
- Missing: No FAQ; no inline images; no testedOn block.
- Fix needed: Update to nvm.fish 3.1.0 throughout (install pin, status notice, comparison tables, .nvmrc parsing section, exit-code/deactivate behaviour, troubleshooting); add FAQ + testedOn; replace retired "node" tag.

### best-free-dictation-apps (backlog #327)
- Verdict: wrong-facts
- Priority: high
- Prior audit: confirmed (wrong-facts -> wrong-facts)
- Checked: VoiceInk vendor page voice-ink.com fetched via search 2026-12-11: "Offline Speech-to-Text for Windows & macOS", Pro $89/yr, Lifetime $179, free tier 15 live dictations/day; Wispr Flow Pro $15/mo and Superwhisper Pro $84.99/yr in intro marked unverified in this pass (no vendor page fetched); Handy free/MIT/offline unverified in this pass; article read in full: VoiceInk row says "Mac only", section says "macOS 14.4+ on Apple silicon" and "Prebuilt binaries cost $29-69 one-time"; title says "10 Best", description (141 chars) says "9 best free dictation apps"; structural grep: no FAQ H2 (one FAQ accordion block mid-article with 5 bold Q&As, followed by "## What should you know about final verdict?"), 9 inline images, no testedOn, 0 dashes.
- Wrong/outdated: VoiceInk platform and pricing are wrong vs vendor page: now Windows + macOS, Pro $89/year or $179 lifetime, not Mac-only $29-69 one-time. Count mismatch 10 (title) vs 9 (description).
- Missing: No FAQ as last H2 with 6-8 items; closing heading "What should you know about final verdict?" reads like editing leakage; no testedOn note (app versions/OS tested); description short at 141 chars.
- Fix needed: Correct VoiceInk platform/pricing/limits from vendor page (table, section, mobile mentions); reconcile 9 vs 10 count and lengthen description to 150-160; add FAQ as last H2; rename closing heading to "Final verdict"; add testedOn/date-checked note.

### best-nas-for-plex (backlog #328)
- Verdict: wrong-facts
- Priority: high
- Prior audit: confirmed (wrong-facts -> wrong-facts)
- Checked: Plex forum thread 931571 fetched 2026-12-11 (forums.plex.tv/t/hardware-transcoding-not-working-on-a-ds225/931571.md): Plex staff ChuckPa (2025-09-22) states Synology removed HW transcoding from 2025 x25+ products and "DSM 7 for the x25+ products does NOT support HW GPU access", Docker included, only unofficial kernel-module workaround exists; UGREEN official store ai.ugreen.com fetched via search 2026-12-11: DXP4800 Plus $619.99 sale / $729.99 list diskless, not article's $656.99; DS925+ "no iGPU" claim correct as stated; article read in full repeatedly calls DS225+ "cheapest Synology that still transcodes" / "~1 (QSV) 4K transcode" / "Plex hardware transcoding still works" with /dev/dri Docker instructions; structural grep: FAQ last H2 with 7 items, 0 inline images, description 135 chars (short), 0 dashes, /go/ links present with disclosure.
- Wrong/outdated: Load-bearing: DS225+ hardware-transcoding recommendation is false on stock DSM for x25+ models (J4125 UHD 600 exists in silicon but DSM does not expose it). DXP4800 Plus $657 price stale vs official $619.99/$729.99. Other dated Amazon prices (Oct/Nov 2026) unverified in this pass.
- Missing: No inline images; description short at 135 chars. FAQ structure is otherwise correct.
- Fix needed: Move DS225+ to the "can't transcode (stock)" section with unofficial-module caveat; fix intro, quick-picks table, section 3, Docker /dev/dri instructions, transcode-tier table, FAQ and conclusion lines that call it a transcoder; re-date all prices against official/vendor pages; lengthen description.

### fish-shell-abbreviations-vs-aliases (backlog #329)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: Fish 4.9.3 latest tag via git ls-remote 2026-12-11 supporting fish 4.9 framing (abbr --description/--set-cursor/--regex/--command); core mechanism claims (abbr expands before execution and is interactive-only, alias compiles to a --wraps function, abbrs do not expand in scripts) read in full, no wrong claim found; 1 inline SVG visual present; structural grep: no FAQ H2 (5 gotcha accordions carry group="faq" mid-article), last H2 "My abbreviation setup", no testedOn, 0 dashes. Title carries no year (good); meta_title carries "2026 Update", acceptable at lastmod 2026-11-05.
- Wrong/outdated: none found.
- Missing: No FAQ H2 as last H2 with 6-8 items; article ends with personal setup instead of FAQ; no testedOn block (Fish 4.9.3/OS/date).
- Fix needed: Add 6-8 item FAQ as last H2 (gotcha accordions can be adapted); add testedOn line (Fish 4.9.3, OS, date); visuals optional (inline SVG already present).

### fish-shell-autocomplete-suggestions (backlog #330)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Fish 4.9.3 latest tag via git ls-remote 2026-12-11; autosuggestion ranking/accept keys, `complete --exclusive`/`-x` semantics, `fish_update_completions`, embedded-completions lookup order and custom completion locations read in full, no wrong command found; structural grep: FAQ last H2 with 5 group="faq" items, 0 inline images, no testedOn, 0 dashes. Year 2026 legitimate (lastmod 2026-11-05).
- Wrong/outdated: none found.
- Missing: FAQ has only 5 items (standard 6-8); no inline images; no testedOn block.
- Fix needed: Add 1-3 FAQ items to reach 6-8; add testedOn line (Fish 4.9.3, OS, date).


15 of 15 posts checked; missing: none
