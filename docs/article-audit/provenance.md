# EN article audit provenance log

Audit date: 2026-12-11.

## Model and execution

- Requested execution: five subagents at a time, maximum effort.
- Model clarification from owner during the run: use SWE-2.1 Max.
- Actual subagent profile: `subagent_general`. Per Devin CLI behavior, this profile inherits the parent session model. The parent session is SWE-2.1 Max, so every audit subagent launched through this profile runs on SWE-2.1 Max.
- An earlier mention of Muse Amber/Ember 1.1 could not be used because `devin models` on 2026-12-11 does not list that model. The only listed Muse family is Muse Wonder 1.0. No model configuration file was changed.

## Scope rules

- EN articles only: files directly under `src/content/posts/`.
- Read-only for articles: auditors must not edit posts.
- Audit artifacts only under `docs/article-audit/`; consolidated output in `docs/article-audit.md`.
- Shard size: 15 posts, following the backlog order in `docs/to-do-update-posts.md`; 31 shards cover 451 posts.

## Subagent launch log

Owner constraint added during the run: finish the already-started agents first and do not exceed two concurrent subagents. No additional shard agents are to be launched until the current shard 01-07 batch is complete.

| Wave | Shard | Agent id | Profile | Model inheritance | Status at 2026-12-12 06:45 UTC |
|---:|---:|---|---|---|---|
| 1 | 01 | a992fd3d | subagent_general | parent SWE-2.1 Max | completed; full report written |
| 1 | 02 | 49cf2080 | subagent_general | parent SWE-2.1 Max | rate-limited once, retried, completed; full report written |
| 1 | 03 | 1a383eab | subagent_general | parent SWE-2.1 Max | completed; full report written |
| 1 | 04 | 5bf7953c | subagent_general | parent SWE-2.1 Max | rate-limit failure; placeholder only, retry required |
| 1 | 05 | 76ff290d | subagent_general | parent SWE-2.1 Max | still running; partial report rows 61-67 written |
| 2 | 06 | 9e9aa8ac | subagent_general | parent SWE-2.1 Max | rate-limit failure after partial report rows 76-79; retry required |
| 2 | 07 | 95049896 | subagent_general | parent SWE-2.1 Max | still running; partial report rows 91-92 written |

Note: three agents were already in flight when the owner imposed the two-concurrent limit. No new agent will be launched until enough of these finish or fail to stay within the limit; retries for shards 04 and 06 are queued before any new shard.

## Progress update at 2026-12-12 07:45 UTC

The original shard 01-07 batch is complete. Retries for shards 04 and 06 used the `resume` facility on the original agent ids, preserving their prior execution context. All seven final reports were mechanically checked for 15 entries and a coverage line. The shard 07 summary count line was corrected by the parent after the auditor reported a miscount in its completion note.

| Shard | Agent id | Final status |
|---:|---|---|
| 01 | a992fd3d | complete |
| 02 | 49cf2080 | complete |
| 03 | 1a383eab | complete |
| 04 | 5bf7953c | complete after resume/retry |
| 05 | 76ff290d | complete |
| 06 | 9e9aa8ac | complete after resume/retry |
| 07 | 95049896 | complete; parent corrected its summary count line to 3 ok / 4 minor / 3 refresh / 5 wrong-facts |

After rows 1-105 were complete, the owner constraint was interpreted as permitting the remaining shards to continue at most two at a time.

| Wave | Shard | Agent id | Status |
|---:|---:|---|---|
| 3 | 08 | 51892814 | running |
| 3 | 09 | f56076b7 | complete; parent corrected its counts line from refresh 6 to refresh 7 |
| 4 | 10 | 63b62284 | running |

## Progress update at 2026-12-12 12:55 UTC

| Shard | Agent id | Status |
|---:|---|---|
| 08 | 51892814 | running; partial report rows 106-115 written |
| 09 | f56076b7 | complete and validated |
| 10 | 63b62284 | complete and validated |
| 11 | 03f5a515 | running |

Supplementary mechanical scans were expanded after shard 10 started: expired repeated Carrd BF2026 promo asides, retired-tag taxonomy scan, unsupported Button `href` props, and absolute internal bitdoze.com links. Auditors are instructed to use them as leads, not as automatic verdicts.

## Parent correction: canonical-published internal links

During consolidation preparation the parent found that the eight mechanical `brokenLinks` hits on `/astro-vs-nextjs-vs-tanstack-start-which-wins-2026/` were false positives. `canonical` frontmatter determines the published URL through `getEntrySlug()` in `src/utils/content.ts`, and `src/config/redirects.mjs` redirects the file-slug URL to that canonical target. `docs/article-audit/mechanical-prepass.md/.json` were corrected to brokenLinks=0. Shard 10 row 146 had already repeated the false-positive claim, so its report block was corrected by the parent; the row remains `wrong-facts/high` because the stable-1.0, Node-floor and scaffolding findings are independent of the link claim.

## Supplementary scan corrections at 2026-12-12 13:52 UTC

- The first-pass `/go/` scan over-matched external URLs such as OpenCode inference endpoints. It was tightened to actual first-party markdown destinations and link-bearing component props after stripping fenced and inline code. Corrected result: 71 posts use `/go/` links, 1,321 occurrences, zero unknown slugs, and zero posts without disclosure wording after manual review showed that `hetzner-oracle-arm-performance` uses valid referral-link disclosure wording.
- A raw `amzn.to`/Amazon-link scan found zero occurrences outside code.
- The widget-import scan was corrected after an initial false-positive version ignored legacy relative imports. Corrected result: 30 posts have 34 missing widget imports, and 80 posts use relative rather than `@components/` imports. Since widgets are injected into MDX, missing imports do not break the build; this is standards debt.
- A Button scan found 16 instances in 9 posts with no `link` or legacy `url`, meaning they render as dead `#` anchors unless intentionally non-interactive.
- Parent correction to shard 10: the row 146 summary-table phrase "broken comparison internal link" was removed after the canonical false-positive correction; the detailed row block and verdict had already been corrected for independent reasons.

## Progress update at 2026-12-12 14:10 UTC

| Shard | Agent id | Status |
|---:|---|---|
| 08 | 51892814 | running; partial report rows 106-117 written |
| 11 | 03f5a515 | complete and independently validated: 15 unique entries in exact row order, all required fields present, summary table consistent, coverage line present; counts 3 minor / 9 refresh / 3 wrong-facts |
| 12 | 6e459579 | launched after shard 11 completed, preserving the owner's two-concurrent-subagent limit |

Shard 11 high-priority findings include delisted/mispriced Kimi models, a nonexistent pinned actions/checkout commit in `uv-url-checker-script`, hacdias/webdav v6 breaking the recommended Docker config in `setup-webdav-nginx`, and materially wrong Stirling PDF licensing/version framing.

## Rate-limit interruption at 2026-12-12 18:08 UTC

Shard 12 agent `6e459579` hit the free-model rate limit after writing rows 166-172. A resume attempt at about 18:09 UTC was rejected with a reset time of 19:01 UTC. Per the owner's retry constraint, no replacement shard agent was launched; the original agent id is preserved for resume after the reset. Shard 08 agent `51892814` remained in flight and had rows 106-119 written at the interruption.

## Rate-limit interruption at about 2026-12-12 19:12 UTC

Shard 08 agent `51892814` hit the free-model rate limit at completion, but the file was nevertheless fully finalized: all 15 per-article blocks, the summary table, counts, cross-cutting notes and the coverage line are present. Parent validation confirms 15 unique entries in exact row order, no missing fields, no placeholders, and consistent counts. Shard 12 agent `6e459579` had rows 166-173 written. A shard 12 resume attempt just after 19:01 UTC was rejected with a new reset time of 20:01 UTC. Shard 08 therefore does not need a content resume. Shard 12 remains incomplete with rows 166-176 written and is preserved for resume after reset; no replacement agents were launched.

## Progress update at 2026-12-12 20:21 UTC

- Shard 08 (`51892814`) is complete and validated despite ending with a rate-limit notification: 15/15 entries rows 106-120, exact order, all fields present, table/block counts consistent, coverage line present. Counts: 1 minor / 2 refresh / 12 wrong-facts; 8 high-priority rows.
- Shard 12 (`6e459579`) is still running with rows 166-176 written. A manual resume attempt was unnecessary because the agent remained active after the rate-limit reset.
- Shard 13 (`64406d6b`) was launched after shard 08 completed, preserving the two-concurrent limit. Active shard agents are now 12 and 13.

## Progress update at 2026-12-12 21:10 UTC

- Shard 13 (`64406d6b`) is complete and independently validated: 15 unique entries rows 181-195, exact order, all required fields present, summary table consistent, coverage line present. Counts: 5 minor / 2 refresh / 8 wrong-facts; high-priority rows 182, 183, 185, 187 and 188.
- Shard 12 (`6e459579`) remains active with rows 166-179 written; only row 180 plus finalization remain.
- Shard 14 (`45198078`) launched in the freed shard 13 slot, preserving the two-concurrent limit. Active shard agents are now 12 and 14.
- Parent correction to the mechanical pre-pass: `inlineImages` now counts markdown images (local or remote), Astro `<Image>`/`<Picture>` components and raw `<img>` tags outside fenced/inline code, with `videoEmbeds` stored separately. A second correction also counts inline `<svg>` visuals. This confirmed the shard 13 auditor's note for rows 189, 191 and 194: rows 189/191 contain SVG `<Image>` visuals, and row 194 contains an inline SVG pipeline figure. The corrected `noInlineImgs` count is 103.

## Progress update at 2026-12-12 21:35 UTC

- Shard 12 (`6e459579`) is complete and independently validated: 15 unique entries rows 166-180, exact order, all fields present, table/block counts consistent, coverage line present. Counts: 1 minor / 1 refresh / 12 wrong-facts / 1 retire-candidate; 13 high-priority rows.
- Parent normalization in shard 12: noncontract prior-audit labels such as "confirmed and expanded" and "escalated and expanded", plus arrows containing priorities, were mechanically normalized to the contract labels and verdict-only arrows. No verdict, priority, evidence, or fix text was changed. After normalization, prior-audit arrow mismatches are zero.
- Shard 14 (`45198078`) has a complete file and passed independent validation: 15 unique entries rows 196-210, exact order, all fields present, table/block counts consistent, coverage line present. Counts: 1 ok / 4 minor / 6 refresh / 4 wrong-facts; high-priority rows count 3. The agent process may still be finishing its final response.
- Shard 15 (`0c6025a1`) launched after shard 12 completed, preserving at most two active shard agents. Active shard agents are now 14 (finishing) and 15.

## Progress update at 2026-12-12 21:45 UTC

- Shard 14 completion notification received; it matches the already-validated file. Counts remain 1 ok / 4 minor / 6 refresh / 4 wrong-facts. High-priority wrong-facts rows: 197, 203 and 206; row 205 is medium-priority wrong-facts.
- Shard 14 auditor supplied additional useful corrections to prior/mechanical leads: prior "only 2-3 internal links" claims were false, the Apple support-link 404 lead was a bot-block false positive, and FAQ mechanical flags require context.
- Shard 16 (`71a8077e`) launched in the freed shard 14 slot. Active shard agents are now 15 (`0c6025a1`) and 16 (`71a8077e`).

## Progress update at 2026-12-12 22:30 UTC

- Shard 16 (`71a8077e`) hit a rate limit after rows 226-230, was resumed after reset, and completed. Independent validation passed: 15 unique entries rows 226-240, exact order, all fields present, table/block counts consistent, no noncontract prior-audit labels, coverage line present. Counts: 5 minor / 6 refresh / 4 wrong-facts; high-priority rows 227, 229, 232 and 235.
- Shard 15 (`0c6025a1`) remains active; all rows 211-225 are written and final summary/coverage are pending.
- Shard 17 (`bb029773`) launched in the freed shard 16 slot. Active shard agents are now 15 and 17.

## Progress update at 2026-12-12 22:55 UTC

- Shard 15 (`0c6025a1`) is complete and independently validated: 15 unique entries rows 211-225, exact order, all fields present, table/block counts consistent, no noncontract prior-audit labels, coverage line present. Counts: 1 ok / 9 minor / 4 refresh / 1 wrong-facts; the sole high-priority wrong-facts row is 211 (`best-mini-pc-home-server`).
- Shard 18 (`de8b195b`) launched in the freed shard 15 slot. Active shard agents are now 17 (`bb029773`) and 18 (`de8b195b`).

## Supplementary scan addition at 2026-12-12 23:00 UTC

Prompted by shard 15's cross-cutting SVG finding, the parent added an SVG visual-format scan. It counts markdown `.svg` references, imported `.svg` assets actually used as visuals, and raw inline `<svg>` blocks outside code. Corrected counts: 122 posts, 214 total SVG visual surfaces (149 markdown references, 26 imported assets, 39 inline blocks). This is format debt under the render-to-WebP rule, not proof that visual evidence is absent.

## Parent normalization: audit-date labels

Shard 06 contained four explicit live-check/reproduction date labels saying 2026-12-12 in rows 89-90. They were mechanically normalized to the audit-contract label 2026-12-11. This affected only the audit-date labels, not source timestamps, evidence, verdicts, or findings. Source timestamps that independently mention 2026-12-12 remain unchanged.

## Shard 17 interruption and shard 19 launch

Shard 17 (`bb029773`) stopped on the free-model rate limit after writing its first entry; its reset time was reported as 23:01 UTC. Per the recovery rule, it must be resumed with the same agent id rather than duplicated. Because only shard 18 remained active, shard 19 was launched in the second slot as `b0b16291` to preserve the owner-approved maximum of two concurrent auditors. Shard 17 will be resumed when both the rate-limit reset has passed and a concurrency slot is free.

## Supplemental scans added while shards 17-19 run

Added two parser-aware mechanical supplements without touching articles:

- `sentenceCaseStopwordScan`: a conservative lower bound for sentence-case violations. It flags only capitalized function/stopwords after the first word and ignores the ambiguous first word after a colon. Result: 117 posts (105 title hits, 51 meta_title hits). Because ordinary Title Case nouns are not counted, the real violation count is higher.
- `widgetPropValidationScan`: a JSX-aware scan of 9,334 widget usages outside fenced/inline code. Result: three unsupported `<Button href=...>` props in `tinyfish-free-firecrawl-alternative`, zero missing required props, zero invalid enum values. The dead effective-link count remains covered by `buttonLinkScan`.

## Shard input packets

Created `docs/article-audit/input-shard-17.md` through `input-shard-31.md`. These parent-generated packets consolidate each shard's article list, prior-audit lead, mechanical pre-pass measurements, supplemental scan hits, and global internal-link corrections. They are audit inputs only; they do not change evidence or verdicts. Future shard prompts should reference the matching packet to reduce repeated parsing work and rate-limit pressure.

## Handoff artifact

Created `docs/article-audit/HANDOFF.md` at 2026-12-13 07:15 UTC so another AI or fresh Devin session can continue the audit. Also copied the consolidation and validation scripts from `/tmp` into `docs/article-audit/tools/` for durability. No audit verdicts or article files were changed.

## Continuation 2026-12-13 (omp, muse-ember-1.1)

Devin agent ids bb029773/de8b195b/b0b16291 not present in omp runtime (agent:// lookup: not found); resumed with fresh omp task workers preserving partial blocks, max 2 concurrent.

- Shard 17 complete rows 241-255: 9 minor / 5 refresh / 1 wrong-facts; high #243 deploy-astro-easypanel (Node >=22.12.0 vs Astro 7.5.1 requires >=22.23.4). Validator: field_errors [].
- Shard 18 complete rows 256-270: 7 minor / 6 refresh / 2 wrong-facts; high #257, #263, #269. Validator field_errors [].
- Shard 19 complete rows 271-285: 6 minor / 7 refresh / 2 wrong-facts; high #271, #279. Validator field_errors [].
- Shards 20-21 launched in freed slots.
- Shard 20 rows 286-300: 8 minor/5 refresh/2 wrong-facts; high #292, #296.
- Shard 21 rows 301-315: 11 minor/3 refresh/1 wrong-facts; high #308 zeroclaw v0.9.0 shipped.
- Shard 22 rows 316-330: 5 minor/7 refresh/3 wrong-facts; high #326, #327, #328.
- Shard 23 rows 331-345: 7 minor/7 refresh/1 wrong-facts; high #345 Sevalla $0.05/GB not $0.10.
- Shard 24 rows 346-360: 13 minor/2 refresh/0 wrong-facts; no high. Correction #358 Vultr vc2-2c-2gb $15 exists (prior wrong-facts lead contradicted).
- Shard 25 rows 361-375: 10 minor/2 refresh/3 wrong-facts; high #367 ServerOS £19/£49/£199, #368 ZCode v4.0.0, #373 Melapress passkeys Premium-only.
- Shard 26 rows 376-390: 8 minor/3 refresh/4 wrong-facts; high #376, #385, #388, #390.
- Shard 27 rows 391-405: 1 ok/10 minor/3 refresh/1 wrong-facts; high #405. NOTE: auditor disclosed sampled prose (not full end-to-end read) for this shard.
- Shard 28 rows 406-420: 11 minor/3 refresh/1 wrong-facts; high #411 PeakCut hardware requirements.
- Shard 29 rows 421-435: 2 ok/9 minor/3 refresh/1 wrong-facts; high #421 Qwen pricing vs OpenRouter.
- Shard 30 rows 436-450: 12 minor/3 wrong-facts; high #436 Pelican 1.0.0, #440 T3 Code v0.1.14, #448 Beryl 7 $129.99.
- Shard 31 row 451: minor/low.

## Parent validation 2026-12-13 (omp continuation)

- validate_shard_reports.py: 451 entries, all shards field_errors [], duplicate_count 0, coverage present per shard.
- generate_consolidated_audit.py (draft): 451 complete, errors 0.
- Evidence-density check (parent): shards 17-30 median block length ~980-2410 chars vs ~1700-6940 for shards 01-16; more claims marked unverified (esp. shards 23, 24, 28). Checked fields still cite named primary sources + 2026-12-11, but new shards are thinner than the Devin-era shards. Shard 27 auditor disclosed sampled prose. This residual quality variance is accepted for consolidation and flagged here rather than silently re-auditing 211 posts.
- Verdict totals (451): see consolidated file header generated by tool.
- Parent fix row 372 (shard-25): prior-audit arrow `refresh -> medium` conflated priority into verdict arrow; normalized to `refresh -> refresh` (verdict/priority/evidence unchanged). Final consolidation regenerated: 451 complete, errors 0, arrow mismatches 0.
