# EN article audit instructions (2026-12-11)

These instructions are the contract for every shard auditor.

## Non-negotiables

- Do not edit, rename, or delete any article under `src/content/posts/`.
- Do not edit translations, config, or site code.
- Write only your assigned shard report: `docs/article-audit/shard-XX.md`.
- Treat `docs/article-audit.md` as an unverified prior audit. Use it as a lead, but confirm or correct it independently.
- Do not invent verification. If a claim cannot be checked from an official or primary source, mark it `unverified` rather than guessing.
- Today is 2026-12-11. Date every live-source check with that date.

## Inputs

- Shard assignments: `docs/article-audit/shards.json` and human-readable `docs/article-audit/README.md`.
- Prior audit to double-check: `docs/article-audit.md`.
- Content requirements: `AGENTS.md` and the update-pipeline requirements in `docs/to-do-update-posts.md`.

## What to check for every assigned article

1. Read the complete EN article, including frontmatter, body, tables, code blocks, imports, image references, FAQ, and widgets.
2. Mechanical/structural checks:
   - title and `meta_title` length and sentence-case consistency; description length;
   - whether any year in title/meta is justified by a real dated check in the article;
   - FAQ exists, is the last H2, and has 6-8 questions;
   - inline screenshots/terminal captures/diagrams adequate for the task;
   - internal links point to existing same-locale slugs;
   - prose em/en dashes or curly quotes outside code;
   - missing/weak `testedOn`, `quickAnswer`, or `timeToComplete` only when appropriate to the article type.
3. Completeness against the repo definition of done:
   - current feature coverage grouped by user job where applicable;
   - prerequisites, install/setup, verification steps, failure modes, rollback/hardening/cost/ops notes;
   - no tutorial stops at install;
   - direct answer near the top and question/answer structure where appropriate.
4. Fact-check the load-bearing claims with live primary sources wherever possible:
   - current version/release status and breaking changes;
   - pricing, quotas, limits, free tiers, license/edition gates;
   - system requirements and deprecations/EOL;
   - commands, package names, image tags, and model identifiers when they are central;
   - product existence/shutdown/supersession.
   Prefer vendor docs/pricing/changelogs, package registries, GitHub releases/tags, official specifications. Use dated third-party sources only when no primary source exists. Record URL + exact checked fact.
5. Compare your verdict with the prior audit entry for the same slug. Say whether the prior entry is confirmed, partially confirmed, corrected, or contradicted.

## Verdict scale

- `ok`: accurate and complete enough; no action required beyond normal drift.
- `minor`: small fixes such as lengths, dashes, one stale non-critical number, FAQ count.
- `refresh`: structurally behind (missing FAQ/tested evidence/operator pieces/visuals) or several stale facts, but the topic remains valid.
- `wrong-facts`: a load-bearing claim is false or outdated today and can mislead a reader.
- `retire-candidate`: product/service dead or superseded; owner decision needed.


## Incremental write requirement

Do not hold the whole report in memory until the end. After your initial scan, create `docs/article-audit/shard-XX.md` with the shard title and a `## Per-article findings` heading. Append each article's completed block as soon as you finish that article. At the end, insert or rewrite the summary table at the top and append the coverage line. This keeps progress durable across context compaction and prevents a blank report if the run is interrupted.

## Required report format

Start with a shard summary table covering every assigned post. Then use exactly this per-article shape:

```markdown
### <slug> (backlog #<n>)
- Verdict: <ok|minor|refresh|wrong-facts|retire-candidate>
- Priority: <low|medium|high>
- Prior audit: <confirmed|partially confirmed|corrected|contradicted> (<old verdict> -> <new verdict>)
- Checked: <facts checked, each with source URL and 2026-12-11>
- Wrong/outdated: <specific false/stale claim(s), or none found>
- Missing: <specific structural/completeness gaps, or none notable>
- Fix needed: <concrete corrective work; be specific enough for a writer to act without re-running the audit>
```

Keep findings evidence-based and concise, but include enough detail that the consolidated audit can quote them. Finish the shard file with a coverage line: `<n> of <n> posts checked; missing: none` (or list anything not checked and why).
