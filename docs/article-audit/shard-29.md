# Shard 29 audit report (backlog rows 421-435)

Audit date: 2026-12-11. Auditor: Shard29. Method: every article read in full (frontmatter, body, tables, code, FAQ, widgets/images), mechanical measurements from input packet verified in context, load-bearing versions/prices/quotas/licenses/commands checked against live primary sources dated 2026-12-11. Prior audit (`docs/article-audit.md` via input packet) treated as unverified lead. No article, translation, config or site code edited.

| Backlog # | Slug | Verdict | Priority |
|---|---|---|---|
| 421 | qwen36-ai-coding-agents | wrong-facts | high |
| 422 | mirage-virtual-filesystem-ai-agents | refresh | medium |
| 423 | assemblyai-review | minor | low |
| 424 | assemblyai-vs-deepgram | minor | medium |
| 425 | coolify-v5-self-hosted-paas-review | refresh | medium |
| 426 | forgejo-woodpecker-ci-cicd | minor | low |
| 427 | openai-whisper-alternatives | minor | low |
| 428 | traceway-self-host-guide | refresh | medium |
| 429 | transcribe-youtube-video-srt-assemblyai | minor | low |
| 430 | fish-audio-api | minor | low |
| 431 | komodo-docker-install | ok | low |
| 432 | crafty-controller-docker-install | ok | low |
| 433 | ghostty-themes | minor | low |
| 434 | ghostty-vs-kitty | minor | medium |
| 435 | best-open-source-tts | minor | medium |

Counts: ok 2, minor 9, refresh 3, wrong-facts 1, retire-candidate 0. Priority: high 1, medium 6, low 8.

## Per-article findings
### qwen36-ai-coding-agents (backlog #421)
- Verdict: wrong-facts
- Priority: high
- Prior audit: partially confirmed (wrong-facts -> wrong-facts)
- Checked: OpenRouter public models API (openrouter.ai/api/v1/models, checked 2026-12-11): qwen/qwen3.6-plus $0.325/$1.95 and qwen3.6-flash $0.1875/$1.125 match article; qwen3.6-27b live $0.249/$2.43 vs article $0.32/$3.20; qwen3.6-35b-a3b live $0.12/$0.90 vs article $0.10/$0.90; qwen3.7-plus live $0.2208/$0.8808 vs article $0.32/$1.28. Article read in full (454 lines): FAQ last H2 with 7 items, 0 inline images, no testedOn/quickAnswer/timeToComplete, title 58ch, description 154ch, 0 prose dashes/curly quotes.
- Wrong/outdated: 27B, 35B-A3B and 3.7 Plus prices above are stale and the monthly cost table is built on them (3.7 Plus row uses $0.32/$1.28). Pricing tables carry "accessed 2026-07-15" notes in a post with lastmod 2026-12-04. Correction to prior lead: qwen3.8-27b ($0.06/$1.96) and qwen3.8-flash ($0.15/$0.47) on the live API at this check match the article, so those two rows are not stale today; the prior $0.04/$1.35 and $0.113/$0.382 figures were not reproduced.
- Missing: No testedOn block for a hands-on agent setup guide (Hermes/OpenCode/OpenClaw/Ollama configs); 0 inline images (no agent-config screenshot or pricing-tier visual); quickAnswer/timeToComplete unset (acceptable for a comparison, but testedOn is appropriate).
- Fix needed: Re-pull all OpenRouter prices, rebuild the pricing and monthly-cost tables, drop the 2026-07-15 accessed notes or re-date them to the re-check date, add a testedOn block and one pricing/agent-config visual.

### mirage-virtual-filesystem-ai-agents (backlog #422)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: git ls-remote tags strukto-ai/mirage (checked 2026-12-11): v0.0.8 exists, superseded by v0.1.0 and v0.1.1, confirming the prior lead. Article read in full (827 lines): no ## FAQ H2 (last H2 is "What's next"), 7 scattered Accordions, 3 inline images, title 56ch with (2026), description 160ch, lastmod 2026-11-22, no testedOn, 0 prose dashes/curly quotes. Body pins mirage-ai==0.0.8 in install, VPS and tips sections and carries a "Tested against Mirage v0.0.8" notice.
- Wrong/outdated: Guide is pinned to v0.0.8, two releases behind v0.1.1 at check date; "(2026)" in title/meta_title on an evergreen tutorial lastmod 2026-11-22 with no dated re-check justifying the year.
- Missing: No closing FAQ H2 with 6-8 items as required (final H2 is "What's next"); no testedOn frontmatter (the version notice partly covers it); breaking-change risk for a 0.0.x/0.1.x pin is stated but the upgrade path from 0.0.8 to 0.1.x is not covered. Completeness otherwise strong: prerequisites, verify (--version), write-mode failure modes, VPS production, troubleshooting present.
- Fix needed: Re-verify the walkthrough against v0.1.1 (or date-stamp 0.0.8 as the tested version in title-adjacent text), add a closing ## FAQ with 6-8 items moved last, drop or justify the title year, note 0.0.8 to 0.1.x breaking changes.

### assemblyai-review (backlog #423)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: AssemblyAI pricing page (assemblyai.com/pricing, checked 2026-12-11): $0.21/hr file rate for assemblyai-stt-3-7 and $50 free credit confirmed on the live page. Article read in full (390 lines): testedOn present (Ubuntu 24.04, AssemblyAI STT-3.7), 3 inline images, FAQ accordions under a "Frequently asked questions" H2 followed by ## Related articles as the last H2, description 149ch, meta_title carries 2026 supported by the 2026-11-23 test date, 0 prose dashes/curly quotes.
- Wrong/outdated: none found in load-bearing prices ($0.21/hr, +$0.02 speaker labels, ~238 hrs on $50, realtime $0.30/hr). LeMUR deprecation 2026-03-31 and the $50,000 self-hosted commitment are stated without a linked primary source in the article: unverified this pass.
- Missing: FAQ is not the last H2 ("Related articles" follows it) and the heading is "Frequently asked questions" rather than the required ## FAQ form; description is 149ch, just under the 150-160 target (borderline only). Completeness good: verify steps, polling limits, failure modes, HIPAA/data-retention ops notes present.
- Fix needed: Move Related articles above the FAQ and rename the heading to ## FAQ so the FAQ closes the post; optionally lengthen description into the 150-160 range and link sources for the LeMUR and self-hosted-commitment claims.

### assemblyai-vs-deepgram (backlog #424)
- Verdict: minor
- Priority: medium
- Prior audit: confirmed (minor -> minor)
- Checked: Deepgram pricing page (deepgram.com/pricing, checked 2026-12-11): Nova-3 monolingual streaming listed at $0.0048/min promotional (was $0.0077) and a $200 free credit ("Roughly 43,000 minutes"), confirming the prior lead; AssemblyAI $0.21/hr confirmed as in #423. Article read in full (454 lines): testedOn present, 3 inline images, "Frequently asked questions" H2 followed by ## Related articles, title 62ch, 0 prose dashes/curly quotes.
- Wrong/outdated: Article tables price Deepgram Nova-3 files at $0.26/hr ($0.0043/min) as list price while its own note cites the $0.0048/min promo; the $0.26 figure does not match the main pricing page. The "$200 credit covers about 775 hours" math inherits the error (about 694 hrs at $0.288/hr). Comparison direction still holds.
- Missing: FAQ not last H2 and not in ## FAQ form; title 62ch over the 60ch target. Completeness otherwise good: accuracy/latency tests, diarization, HIPAA, cost tables with stated assumptions.
- Fix needed: Reconcile the Deepgram file rate to the main pricing page (state promo $0.0048/min explicitly vs list), recompute credit-hours math, trim title to 60ch or fewer, move/rename FAQ to close the post as ## FAQ.

### coolify-v5-self-hosted-paas-review (backlog #425)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: Coolify pricing page (coolify.io/pricing, checked 2026-12-11): Cloud $5/mo base for 2 servers + $3/additional server confirmed, matching the article. GitHub tag listing could not be fetched this pass (auth prompt / API 404), so the prior lead's v4.8.0 tag date is unverified here. Article read in full (432 lines): title/meta_title sell "Coolify v5 Review" while the body correctly states v5 is unreleased and the latest stable at writing was v4.7.6 (2026-11-19); FAQ last H2 with 6 items (mechanical faqExists correct here); 0 inline images; no testedOn; 0 prose dashes/curly quotes.
- Wrong/outdated: Title/meta_title promise a v5 review of a v4 product; version coverage ends at v4.7.6 with lastmod 2026-11-23, so any v4.7.7+ / v4.8.x changes are uncovered (exact current tag unverified this pass). "354+ services" count is undated in the body as a current claim.
- Missing: No testedOn block and 0 inline images in a dashboard-driven review (no install/UI screenshots); no dated check line for the service count or star count (66.4k). Completeness otherwise good: install, multi-server, backups/security ops section, alternatives table.
- Fix needed: Retitle to the v4 line actually reviewed (or keep v5 only in a clearly-labelled preview section), cover post-v4.7.6 releases after a fresh tag check, add testedOn and real dashboard/install screenshots, date-stamp the service/star counts.

### forgejo-woodpecker-ci-cicd (backlog #426)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Forgejo release schedule (forgejo.org/docs/latest/admin/release-schedule/, checked 2026-12-11): 15.0 LTS supported until 15 July 2027 confirmed; docs site shows v17.0.3 as latest and v15.0.13 as LTS, consistent with the article's 15 LTS / 17 stable framing and its 17.0.2 security notice. Article read in full (593 lines): FAQ last H2 with 5 items, 0 inline images, no testedOn frontmatter (dated version-pin notice in body instead), title 55ch, description 153ch, 0 prose dashes/curly quotes. Sentence-case: title "Self-Host Your" is a minor casing deviation.
- Wrong/outdated: none found in pinned versions (Forgejo 15 LTS to 2027-07-15, Woodpecker v3, node:24-alpine, alpine:3.22 notice dated November 2026).
- Missing: FAQ has 5 items, below the 6-8 standard; 0 inline images where Forgejo OAuth-app creation and Woodpecker UI screens would help a first-time reader; no testedOn frontmatter (version-pin notice partly covers it). Completeness good: prerequisites, OAuth exact-redirect failure mode, verify step, backup section, troubleshooting.
- Fix needed: Add 1-3 FAQ items to reach 6-8, add OAuth-app and Woodpecker UI screenshots, add testedOn entries, sentence-case the title ("Self-host your Git and CI/CD").

### openai-whisper-alternatives (backlog #427)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: OpenAI pricing docs (developers.openai.com/api/docs/pricing, checked 2026-12-11): gpt-live-transcribe $0.017/min and gpt-realtime-translate $0.034/min confirmed matching the article tables; gpt-transcribe $0.0045/min is carried from the article's dated (2026-11-23) check. The Feb 26, 2027 shutdown date for whisper-1/gpt-4o-transcribe family is stated in the article with a link to the OpenAI deprecations page; that date was not cleanly re-fetched this pass (JS-rendered table), so it is unverified here beyond the prior lead. Article read in full (430 lines): testedOn 2026-12-02 justifies meta_title 2026, 9 Accordions but no closing ## FAQ H2 ("Related articles" is last), 0 inline images, 0 prose dashes/curly quotes.
- Wrong/outdated: none confirmed in load-bearing prices or the shutdown framing; Fish Audio transcribe-2-pro $0.16/hr ($0.06 launch to 2026-12-31) matches the Fish pricing page checked via #430.
- Missing: No closing FAQ H2 in required ## FAQ form (accordions are scattered/early); 0 inline images (a cost/accuracy chart would carry the comparison). Completeness good: local alternatives, cost-per-month section, how-to transcribe section.
- Fix needed: Add a closing ## FAQ (6-8 items) as the last H2, add one comparison chart visual, re-verify the 2027-02-26 shutdown date against the deprecations page at edit time and date-stamp it.

### traceway-self-host-guide (backlog #428)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: git ls-remote tags tracewayapp/traceway (checked 2026-12-11): cli/v2.1.x tag line extends well beyond the article's backend/v2.0.16, confirming the prior lead that the version frame is superseded; star count (~1,786) and MIT license could not be re-counted live this pass (previously rate-limited), so unverified here. Article read in full (539 lines): claims "latest as of this writing: backend/v2.0.16" and ~1,786 stars (late Nov 2026); FAQ H2 present with 7 items but followed by ## Wrapping up; 0 inline images; no testedOn; 0 prose dashes/curly quotes.
- Wrong/outdated: "Latest as of this writing: backend/v2.0.16" is superseded by the v2.1 tag lines at check date; star count is presented without a check date a reader can judge it against beyond lastmod (2026-11-23).
- Missing: No testedOn block with exact image tags for a hands-on self-host guide; 0 inline images (dashboard, project-token screen, first-traces view never shown); FAQ not last. Completeness otherwise good: prerequisites, OTel instrumentation, session replay, production hardening checklist, 2.x migration notes, Cloud pricing tiers stated.
- Fix needed: Add testedOn with exact image tags, add dashboard/token/first-traces screenshots, refresh version and star claims with an explicit check date, move FAQ last (after Wrapping up or fold Wrapping up above it).

### transcribe-youtube-video-srt-assemblyai (backlog #429)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: AssemblyAI pricing (assemblyai.com/pricing, checked 2026-12-11): $0.21/hr + $0.02 speaker labels + $0.02 summarization = $0.25/hr matches the article cost table. Article read in full (393 lines): quickAnswer and testedOn present (yt-dlp 2026.08.19 honestly framed as the tested release, not current), timeToComplete present, 2 inline images, FAQ accordions under "Frequently asked questions" followed by ## Related articles, 0 prose dashes/curly quotes. The guide honestly marks YouTube-only steps it could not run (bot check) rather than inventing runs.
- Wrong/outdated: none load-bearing; yt-dlp pin 2026.08.19 is dated but presented as the tested version.
- Missing: FAQ not last H2 and not in ## FAQ form; only 2 inline images for a terminal-output-heavy tutorial (no SRT timing or speaker-SRT output capture). Completeness good for its length: prerequisites, per-step verify expectations, troubleshooting (bot check, --print simulate mode), cost section.
- Fix needed: Move FAQ last as ## FAQ, optionally add one terminal-output screenshot showing SRT/speaker-SRT output; bump the yt-dlp tested pin at next natural edit.

### fish-audio-api (backlog #430)
- Verdict: minor
- Priority: low
- Prior audit: partially confirmed (minor -> minor)
- Checked: Fish Audio docs pricing page (docs.fish.audio/developer-guide/models-pricing/pricing-and-rate-limits, checked 2026-12-11): s3-pro-free $0, s3-pro/s2.1-pro $15 per 1M UTF-8 bytes, s1 "deprecated, retiring December 31, 2026" with requests after that date "served by s3-pro and billed as s3-pro", consistent with the article. Article read in full (520 lines): quickAnswer present, testedOn absent (article honestly states several calls were not run by the author), FAQ last H2 with 10 items, 5 inline images including captured pricing page, 0 prose dashes/curly quotes.
- Wrong/outdated: Correction to prior lead: on the docs pricing page fetched at this check, Fish states s1 requests are served and billed as s3-pro, which matches the article; the prior lead's claim that the developers dashboard says S2.1 Pro was not reproduced from this primary page, so the replacement claim rests on a single official page and should be treated as Fish-stated, not independently confirmed. Drama-3 launch price ($10 through 2026-12-14) and transcribe-2-pro launch ($0.06 through 2026-12-31) are date-stamped in the article and age immediately after those dates.
- Missing: FAQ has 10 items, over the 6-8 standard; no testedOn frontmatter (partly mitigated by explicit "I have not run this" notes). Completeness good: streaming, cloning, ASR, production notes, error/402 failure modes.
- Fix needed: Trim FAQ to 8 items, keep the s1 replacement wording tied to the Fish pricing page with a check date (note any dashboard conflict if it persists at edit time), refresh launch-price rows after 2026-12-14 / 2026-12-31.

### komodo-docker-install (backlog #431)
- Verdict: ok
- Priority: low
- Prior audit: confirmed (ok -> ok)
- Checked: git ls-remote tags moghtech/komodo (checked 2026-12-11): v2.3.4 exists matching the article pin COMPOSE_KOMODO_IMAGE_TAG="2.3.4", and v2.4.0 also exists, consistent with the prior lead; the article date-scopes its "latest release" FAQ line to 2026-11-26. Article read in full (292 lines): quickAnswer and timeToComplete present, FAQ last H2 with 8 items, 7 inline screenshots, no testedOn frontmatter but body pins version and date, 0 prose dashes/curly quotes.
- Wrong/outdated: none at time of writing; the v2.4.0 release makes the date-scoped "latest" line stale but it is explicitly dated, so no misleading claim.
- Missing: none notable (prerequisites, verify via server page, backup/rollback via version bump, Fernet/AVX failure modes, update procedure present).
- Fix needed: none required; bump the pin to v2.4.0 at the next natural edit and re-date the FAQ line.

### crafty-controller-docker-install (backlog #432)
- Verdict: ok
- Priority: low
- Prior audit: confirmed (ok -> ok)
- Checked: GitLab API releases for crafty-controller/crafty-4 (checked 2026-12-11): v4.11.1 released 2026-11-18 is the newest release returned, matching the article pin registry.gitlab.com/crafty-controller/crafty-4:4.11.1 and its dated 2026-11-26 star/fork counts. Article read in full (389 lines): quickAnswer and timeToComplete present, FAQ last H2 with 8 items, 8 inline images including creation wizard, 0 prose dashes/curly quotes.
- Wrong/outdated: none found.
- Missing: none notable (prerequisites, port planning, credential failure modes, backup section, Docker socket security note with source in image all present). No testedOn frontmatter, but body states every step was run in a throwaway container with the pinned image; acceptable.
- Fix needed: none.

### ghostty-themes (backlog #433)
- Verdict: minor
- Priority: low
- Prior audit: partially confirmed (minor -> minor)
- Checked: Ghostty 1.4.0 release notes (ghostty.org/docs/install/release-notes/1-4-0, checked 2026-12-11): 1.4.0 released October 27, 2026 confirmed, corroborating the article's version frame. Article read in full (340 lines): quickAnswer present, FAQ last H2 with 8 items, 9 inline images, and the intro does state "Everything here was verified on Ghostty 1.4.0" with a link (correcting the prior lead's "no version line near the top"); 819 themes (637 dark + 182 light) given with the +list-themes counting method. 0 prose dashes/curly quotes.
- Wrong/outdated: none confirmed wrong; the exact 819 count was not reproduced this pass (themes are not a plain counted directory in a sparse checkout), so unverified beyond the article's stated counting method.
- Missing: No testedOn frontmatter for a hands-on config guide (the intro verified-on sentence partly covers it); no timeToComplete (optional). Completeness good: config paths, light/dark switching failure mode (XDG portal), custom themes, shaders, troubleshooting, validate-config step.
- Fix needed: Add testedOn entries (Ghostty 1.4.0 + OS) to frontmatter, re-count themes at next edit and re-date the count.

### ghostty-vs-kitty (backlog #434)
- Verdict: minor
- Priority: medium
- Prior audit: confirmed (minor -> minor)
- Checked: git ls-remote tags (checked 2026-12-11): ghostty v1.4.0 and kitty v0.51.1 exist, matching the comparison table; Ghostty 1.4.0 release notes (ghostty.org, checked 2026-12-11) corroborate the version frame. Alacritty 0.17.0 and WezTerm stable-tag claims not re-verified this pass: unverified. Article read in full (261 lines): FAQ last H2 with 8 items, 6 inline images, title/meta_title carry "2027" and a "Platform support in 2027" heading with lastmod 2026-11-30, 0 prose dashes/curly quotes.
- Wrong/outdated: Title, meta_title and section heading use 2027, but nothing was checked in 2027 (lastmod 2026-11-30); violates the year-in-title-only-when-checked rule. Star chart is dated 2026-11-26 in the caption (acceptable, will age).
- Missing: No testedOn block for the benchmark claims (idle memory/latency figures rest on cited third-party write-ups); quickAnswer correctly unset for a comparison. Structure otherwise compliant.
- Fix needed: Drop 2027 from title/meta_title/heading (retitle without year or to the checked 2026), add a testedOn/dated-check line for benchmark figures, keep the dated-stars caveat prominent.

### best-open-source-tts (backlog #435)
- Verdict: minor
- Priority: medium
- Prior audit: confirmed (minor -> minor)
- Checked: Article read in full (268 lines): license table (Kokoro-82M Apache-2.0, Chatterbox MIT, Piper OHF fork GPL-3.0, Fish Speech community/research weights, Qwen3-TTS Apache-2.0) is consistent with the prior cross-source license checks (2026-12-11 lead) and internally dated to the 2026-11-26 README/license check stated in the body; VibeVoice removal (Sep 2025) with Realtime-0.5B MIT rerelease stated consistently in body and FAQ. FAQ last H2 with 8 items, 4 inline images (decision flowchart and dated star chart), title/meta_title carry "2027" with lastmod 2026-12-02, 0 prose dashes/curly quotes. Individual repo licenses were not each re-fetched this pass beyond the prior lead: treat as unverified here.
- Wrong/outdated: Title and meta_title carry "2027" with lastmod 2026-12-02; nothing was checked in 2027, same year-rule breach as #434. Star counts dated 2026-11-26 will age silently.
- Missing: No testedOn block (only Kokoro CPU build was run by the author, stated honestly in the body; other rows are README-sourced and labelled as such). Listicle, so quickAnswer correctly unset.
- Fix needed: Remove 2027 from title/meta_title (or retitle without year), re-date star counts and license checks at next edit, keep the "read the license" framing for Fish Speech.


15 of 15 posts checked; missing: none
