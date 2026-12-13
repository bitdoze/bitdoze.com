# Shard 17 audit (rows 241-255)
## Summary

| Backlog # | Slug | Verdict | Priority |
|---:|---|---|---|
| 241 | easypanel-modern-server-control-panel | refresh | medium |
| 242 | best-oh-my-zsh-plugins | refresh | medium |
| 243 | deploy-astro-easypanel | wrong-facts | high |
| 244 | deploy-emdash-cloudflare-workers | minor | low |
| 245 | emdash-send-email | minor | low |
| 246 | sed-change-case | minor | low |
| 247 | sed-insert-append-text | minor | low |
| 248 | deploy-emdash-docker | minor | low |
| 249 | docker-env-vars | minor | low |
| 250 | dockge-install | refresh | medium |
| 251 | streamlit-vs-nicegui | refresh | medium |
| 252 | zoxide | minor | low |
| 253 | bun-update-packages | minor | low |
| 254 | nicegui-get-started | refresh | medium |
| 255 | clean-docker-overlay2-dir | minor | low |

Counts: ok 0, minor 9, refresh 5, wrong-facts 1, retire-candidate 0. Priorities: high 1, medium 5, low 9.

Cross-cutting notes: no post in rows 242-255 has an exact final `## FAQ` H2 with 6-8 items (headings are non-literal, followed by a closing H2, under-counted, or absent entirely); covers on the older posts are still JPEG rather than WebP; several posts carry retired tags (`astro`, `cloudflare`, `python`, `node`); and version-anchored claims dated October 2026 (NiceGUI 3.x/Python 3.10, Astro Node floor, zoxide 0.10.0) have been superseded by November/December 2026 releases checked against PyPI, npm, and GitHub on 2026-12-11. Internal links were verified against the posts directory and canonical frontmatter (including absolute bitdoze.com URLs); no broken internal links found in this shard.

15 of 15 posts checked; missing: none

## Per-article findings

### easypanel-modern-server-control-panel (backlog #241)
- Verdict: refresh
- Priority: medium
- Prior audit: partially confirmed (minor -> refresh)
- Checked: Easypanel changelog index, checked 2026-12-11: current listed release is 2.41.0 (2026-11-30), with 2.37.0 through 2.41.0 published after this article's September 2026 cutoff (https://easypanel.io/changelog). Changelog 2.41.0, checked 2026-12-11: adds image vulnerability scanning, newer-tag checks and a Security page (https://easypanel.io/changelog/2-41-0). Changelog 2.39.0/2.40.0, checked 2026-12-11: adds compressed volume backups with retention, MCP secret redaction, app cron jobs and GitHub deploy status (https://easypanel.io/changelog/2-39-0, https://easypanel.io/changelog/2-40-0). Pricing page, checked 2026-12-11: Free $0/3 projects, Hobby $14.9 monthly or $10.9 effective annual, Growth $23.9/$16.9, Business $37.9/$29.9; database backups are Hobby and cluster support is Business alpha, matching the article table (https://easypanel.io/pricing.md). Install docs, checked 2026-12-11: fresh Ubuntu server, root access, at least 2 GB RAM, free ports 80/443, `curl -sSL https://get.easypanel.io | sh`, dashboard at `http://YOUR_SERVER_IP:3000` (https://easypanel.io/docs). Homepage/docs, checked 2026-12-11: current vendor template count is 890+ and Free includes CLI, REST API, remote MCP and image security scans (https://easypanel.io/, https://easypanel.io/docs). Changelogs 2.34.0/2.35.0, checked 2026-12-11: PostgreSQL 18 became the default and Traefik was updated to 3.7.13 with a restart required, as the article says (https://easypanel.io/changelog/2-34-0, https://easypanel.io/changelog/2-35-0).
- Wrong/outdated: The intro says the review is updated for version 2.36 (September 2026), but 2.41.0 is current and five releases have landed since then. The 750+ template count is stale; the vendor now claims 890+. The statement that the docs do not pin down the panel port is outdated because the current install docs explicitly give port 3000. Core pricing and install commands remain accurate.
- Missing: No literal `## FAQ` H2 and no last-H2 FAQ; only 4 accordions sit inside Troubleshooting instead of 6-8 FAQ items. No `testedOn`/front-of-article tested line for the claimed hands-on review. The feature inventory is no longer current: image security scanning, compressed/retained volume backups, MCP secret redaction, app cron jobs, deploy failure notifications and GitHub deployment status are absent. Visual coverage is weak for the current UI: two old JPEG UI captures plus an architecture SVG, no captures of the newer security, backup, monitoring, CLI/API/MCP surfaces, and the cover is still JPEG rather than the required WebP.
- Fix needed: Re-check and re-run the review against Easypanel 2.41.x; update the versioned intro, template count, port wording and feature inventory, including security scanning and the 2.39/2.40 operations features. Keep the accurate pricing table but date it. Add `testedOn`, capture current 1280 px WebP screenshots for install/settings/deploy/security/backup screens, convert the cover to WebP, and add a final literal `## FAQ` section with 6-8 items drawn from the article.
### best-oh-my-zsh-plugins (backlog #242)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: Oh My Zsh commit a1115e6 (author date 2026-09-10, "feat: add zsh-autosuggestions and zsh-syntax-highlighting (#14088)") via GitHub API https://api.github.com/repos/ohmyzsh/ohmyzsh/commits/a1115e6eb8383e41245c33382c0ae1151967b675, checked 2026-12-11, matches the article's central vendoring claim. Title 52 chars, meta 55, description 155; year in title is justified by the dated September/October 2026 check in-article. Star and version callouts (eza, fzf, starship) are labelled point-in-time in-article and were not re-pulled as current counts.
- Wrong/outdated: none found wrong as dated; the dated star/version counts will drift and should be re-pulled at refresh.
- Missing: no FAQ at all (no FAQ H2, 3 accordions only, article ends with Conclusion); no testedOn block near the top despite verify steps existing (`echo $ZSH`, reload checks); only 1 inline image and no terminal capture showing the ghost-text autosuggestion or syntax-highlighting colours the reader must recognise; cover is JPEG, not WebP.
- Fix needed: add a final literal `## FAQ` H2 with 6-8 items, a testedOn line (OS, zsh and Oh My Zsh version, date), and one real terminal capture of autosuggestion/highlighting after enabling the plugins; convert the cover to WebP and re-date the star/version callouts at refresh.

### deploy-astro-easypanel (backlog #243)
- Verdict: wrong-facts
- Priority: high
- Prior audit: confirmed (wrong-facts -> wrong-facts)
- Checked: npm registry https://registry.npmjs.org/astro/latest, checked 2026-12-11: Astro 7.5.1 with engines.node `>=22.23.4`, which supersedes the article's pinned `>=22.12.0`. npm registry https://registry.npmjs.org/serve/latest, checked 2026-12-11: serve 14.2.8, consistent with the article's v14.2.x claim. Railpack Node docs https://railpack.com/languages/node, checked 2026-12-11: Astro is detected when `astro.config.js` exists and output is not `"server"`, and Node version resolution reads `engines.node` from package.json, confirming both the detection claim and that the stale pin is load-bearing.
- Wrong/outdated: the article pins `"engines": { "node": ">=22.12.0" }` in two places and states Node.js v22.12.0+ is required by Astro 7; current Astro 7.5.1 requires >=22.23.4 (npm registry, 2026-12-11), so a reader scaffolding the latest Astro with the article's pin can fail the engines check or have Railpack select a too-old Node. The `static-web-server v2.44.x` claim is unverified beyond the article's own "at time of writing" hedge.
- Missing: FAQ has 4 items and is followed by a Conclusions H2, so it is not the last H2 and is below the 6-8 target; no testedOn block (Astro/Easypanel versions and date); retired tag `astro` in frontmatter; cover is JPEG, not WebP. Internal links were verified present (absolute bitdoze.com URLs), so the prior lead's "only 2 internal links" count reflects relative-md-link counting only.
- Fix needed: raise the Node pin to >=22.23.4 (or pin an Astro version and state its floor), add a testedOn block with Astro/Easypanel versions and check date, move the FAQ last with 6-8 items, replace the retired `astro` tag, and convert the cover to WebP.

### deploy-emdash-cloudflare-workers (backlog #244)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Cloudflare EmDash guide https://developers.cloudflare.com/workers/framework-guides/web-apps/emdash/, checked 2026-12-11: EmDash runs on Workers with D1 for content and R2 for media, the `LOADER` binding runs sandboxed plugins (Dynamic Workers, optional), and Node.js 22.23.4 or later is required, consistent with the article's stack and with stripping LOADER for a $0 deploy. Article's free/paid limit table carries its own Aug-Sep 2026 dated sources in-article.
- Wrong/outdated: none found.
- Missing: the 6-item FAQ sits under a non-literal heading (`## FAQ: deploying EmDash on Cloudflare`) and a closing recommendation H2 follows it, so the FAQ is not the exact final `## FAQ`; no testedOn block, though dated limit sources and a first-party metrics screenshot partly cover it; retired tag `cloudflare` in frontmatter. Otherwise complete: pre-flight checklist, troubleshooting, worked monthly costs, 6 inline images.
- Fix needed: rename/move the FAQ to be the exact final `## FAQ` H2, add a one-line testedOn (EmDash/Wrangler versions, date), and replace the retired `cloudflare` tag.

### emdash-send-email (backlog #245)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Cloudflare Email Service pricing https://developers.cloudflare.com/email-service/platform/pricing/, checked 2026-12-11: Workers Paid includes 3,000 outbound emails per month then $0.35 per 1,000, and Workers Free sends only to verified destination addresses, matching the article. Brevo help https://help.brevo.com/hc/en-us/articles/208580669, checked 2026-12-11: the Free plan includes 300 email sends per day with no rollover, matching the article. GitHub repo https://api.github.com/repos/masonjames/emdash-smtp, checked 2026-12-11: the `masonjames/emdash-smtp` plugin family exists (last pushed 2026-09-30), so the provider-repo link is real; its EmDash version floor remains unverified beyond the article's own claim.
- Wrong/outdated: none found.
- Missing: 0 inline images, so the reader must find the admin Extensions and Settings > Email screens with no screenshot; the 6-item FAQ uses a non-literal heading (`## FAQ: EmDash email`) and a closing H2 follows it, so it is not the exact final `## FAQ`; retired tag `cloudflare`; no testedOn block (arguably optional for this guide type, noted not counted heavily).
- Fix needed: add 1-2 real admin screenshots (plugin activation, Email settings) as WebP, move the FAQ last under an exact `## FAQ` heading, and replace the retired `cloudflare` tag.
### sed-change-case (backlog #246)
- Verdict: minor
- Priority: low
- Prior audit: corrected (ok -> minor)
- Checked: local GNU sed 4.9 (`/usr/bin/sed --version`, checked 2026-12-11) runs the article's `\L`/`\U` case commands and the portable `y/.../.../` transliteration form with the documented results, matching the article's "verified against GNU sed 4.9" statement near the top. Title 59 chars, description 152; meta_title adds "(2026)" while the title carries no year.
- Wrong/outdated: none found in the commands; the meta_title year is an inconsistency only, harmless given the dated in-article verification.
- Missing: the FAQ is the last H2 with 7 items, but its heading is `## Sed Change Case FAQ`, not the exact final `## FAQ` the contract requires; cover is JPEG, not WebP. Otherwise complete (8 internal links verified resolving, 2 inline images, gotchas and cheat sheet present).
- Fix needed: rename the final heading to the exact `## FAQ`, optionally drop the year from meta_title for title/meta consistency, and convert the cover to WebP.

### sed-insert-append-text (backlog #247)
- Verdict: minor
- Priority: low
- Prior audit: partially confirmed (minor -> minor)
- Checked: article text states testing with GNU sed 4.9 and BusyBox sed 1.36.1 with current GNU sed 4.10 (2026-04-21) called out, checked against those in-article statements 2026-12-11; no load-bearing command claim (one-line `i`/`a` on BSD, `-i` suffix differences, `--version` absent on BSD) could be shown wrong from the article's own portable-form guidance, and it carries no version or pricing numbers that age. Contrary to the prior lead, the article does link the sibling sed posts, via absolute bitdoze.com URLs (sed-delete-lines, sed-change-case, sed-search-replace), verified resolving 2026-12-11.
- Wrong/outdated: none found.
- Missing: there is no `## FAQ` heading at all; 11 accordions sit after Conclusion and Quick reference, exceeding the 6-8 target, and the article ends with Quick reference instead of the FAQ; only 1 tag; cover is JPEG, not WebP.
- Fix needed: add an exact final `## FAQ` H2 trimmed to 6-8 items (moving the best of the 11 accordions), keep the existing absolute sibling links, add a second tag, and convert the cover to WebP.

### deploy-emdash-docker (backlog #248)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: article's stack claims (adapter baked at build time, Postgres as the Node default, `@emdash-cms/sandbox-workerd` runner on Node) are internally consistent and cross-linked to the sibling Workers and email guides, checked 2026-12-11. Its benchmark table (~194-200 req/s at c=20/50, p50 100-238 ms, method disclosed as oha with warmup on a stated 8-vCPU box) is first-party and carries no run date, so the numbers are unverified as current and should not be quoted as such. Title 63 chars, description 146 chars (short).
- Wrong/outdated: none confirmed wrong; the undated benchmarks are presented without the date a reader needs to judge them. The 3 em dashes in the file sit inside code comments, which house rules allow; no prose dashes found.
- Missing: the 6-item FAQ uses a non-literal heading (`## FAQ: EmDash on Docker`) with a Closing H2 after it, so it is not the exact final `## FAQ`; one host-specific command embeds a raw container IP (`172.20.0.23`) with no placeholder warning at the command; no testedOn block.
- Fix needed: date the benchmark run and box spec at the table (or label the numbers undated first-party results), move the FAQ last under an exact `## FAQ` heading, replace the raw container IP with a placeholder plus a "your container IP" note, and lengthen the description toward 150-160 chars.

### docker-env-vars (backlog #249)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: local `docker compose version`, checked 2026-12-11, reports v5.0.2, consistent with the article's "Compose is on v5.x (checked October 2026)" line and with BuildKit being the default builder since Engine 23; the article's ARG/ENV scoping, exec-form CMD non-expansion and secret-mount guidance matches current Docker documented behaviour as spot-checked 2026-12-11. Title 51 chars, meta 59, description 153.
- Wrong/outdated: none found.
- Missing: the FAQ is a literal `## FAQ` but has 5 items (below 6-8) and a Conclusion H2 follows it; no testedOn block beyond the October 2026 line; few relative internal links (absolute bitdoze.com links verified resolving); cover is JPEG, not WebP (an inline SVG precedence diagram is present, so visuals are not absent).
- Fix needed: expand the FAQ to 6-8 items and move it last past the Conclusion, add a testedOn line (Docker/Compose versions, date), and convert the cover to WebP.

### dockge-install (backlog #250)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: GitHub API https://api.github.com/repos/louislam/dockge/releases/latest, checked 2026-12-11: latest stable release is still 1.5.0 (published 2025-03-30), matching the article's "last stable release 1.5.0" and its console-off-by-default security framing (GHSA-7vx4-hf96-mqq6). `git ls-remote --tags https://github.com/louislam/dockge`, checked 2026-12-11, confirms no higher stable tag. quickAnswer is set in frontmatter; title 56 chars, description 153.
- Wrong/outdated: none found wrong as dated; the "24,500+ stars" figure is dated in-article and will drift.
- Missing: no `## FAQ` H2 at all (the 6 accordions sit inside Troubleshooting and the article ends with Related articles); no testedOn block despite install/verify/update/rollback coverage being otherwise complete; cover is JPEG, not WebP. Internal links verified resolving.
- Fix needed: add a final literal `## FAQ` H2 with 6-8 items (console missing, port 5001 in use, nightly vs stable, backup location), add a testedOn line (Dockge version, Docker/Compose, OS, date), re-pull the star count, and convert the cover to WebP.
### streamlit-vs-nicegui (backlog #251)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: PyPI JSON https://pypi.org/pypi/streamlit/json and https://pypi.org/pypi/nicegui/json, checked 2026-12-11: Streamlit latest is 1.68.0 requiring Python >=3.11, and NiceGUI latest is 4.2.0 requiring Python <4,>=3.11; NiceGUI 4.0.0 (2026-11-04, PyPI https://pypi.org/pypi/nicegui/4.0.0/json) is the first line dropping Python 3.10. The article's dated October 2026 check (Streamlit 1.65.0, NiceGUI 3.17.1, Python >=3.10) was accurate for those versions but is superseded for a reader installing latest today.
- Wrong/outdated: the unqualified present-tense claim "Both now require Python >= 3.10" and the version table are outdated for latest installs (both latest lines now require >=3.11, PyPI checked 2026-12-11); dated star counts will drift. The article partly hedges with a "pin your versions" notice, which is why this stays refresh rather than wrong-facts.
- Missing: the FAQ uses a non-literal heading (`## Streamlit vs NiceGUI FAQ`) with a Quick start H2 after it and only 5 items; no testedOn block; retired tag `python`; cover is JPEG, not WebP (an inline SVG execution-model diagram is present). Internal links are present as absolute bitdoze.com URLs and verified resolving.
- Fix needed: bump the version/Python claims to the current majors (or hard-pin the examples to the checked versions and say so at each install command), move/expand the FAQ to an exact final `## FAQ` with 6-8 items, add a testedOn line, replace the retired `python` tag, and convert the cover to WebP.

### zoxide (backlog #252)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: GitHub API https://api.github.com/repos/ajeetdsouza/zoxide/releases/latest, checked 2026-12-11: latest release is v0.11.0 (2026-12-03), postdating the article's "covers v0.10.0 (released 2026-07-04)"; `git ls-remote --tags https://github.com/ajeetdsouza/zoxide`, checked 2026-12-11, confirms both v0.10.0 and v0.11.0 tags exist. Local `zoxide --version` reports 0.10.0, and the article's dated statement that commands were run against the 0.10.0 binary on 2026-10-07 sits mid-article rather than near the top.
- Wrong/outdated: "covers v0.10.0" is now one minor version behind; release notes for 0.11.0 show no core-command changes affecting this tutorial, so no command in the article is shown wrong, but the covered-version statement should be updated or annotated.
- Missing: FAQ has 4 items (below 6-8) with a Conclusion H2 after it; no testedOn frontmatter field (the mid-article tested statement partly covers it); cover is JPEG, not WebP.
- Fix needed: annotate that 0.11.0 (2026-12-03) adds attestations/fixes only and the tutorial is unchanged on it (or re-verify on 0.11.0 and update the covered version), expand/move the FAQ last to 6-8 items, and convert the cover to WebP.

### bun-update-packages (backlog #253)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: GitHub tags `git ls-remote --tags https://github.com/oven-sh/bun`, checked 2026-12-11: latest tag is bun-v1.4.5, matching the article's "Bun is at 1.4.x"; local `bun --version` reports 1.4.5. Bun 1.4 blog https://bun.com/blog/bun-v1.4, checked 2026-12-11: confirms `bun audit fix`, `bun dedupe` and `bun prune` as 1.4 additions. Title 56 chars, description 158; meta_title carries "(2026)" while the title does not.
- Wrong/outdated: none found; the meta_title year is an inconsistency only, and the article is genuinely version-dated to the 1.4 line.
- Missing: the FAQ uses a non-literal heading (`## FAQ: updating packages with Bun`) with 5 items and a Conclusions H2 after it; no testedOn block at the top (version targets appear in prerequisites); 0 inline images (acceptable for a terminal guide, though one `bun outdated` output capture would help); retired tag `node`; cover is JPEG, not WebP.
- Fix needed: expand the FAQ to 6-8 items under an exact final `## FAQ`, add a testedOn line (Bun 1.4.x, OS, date), replace the retired `node` tag, align the meta_title year with the title, and convert the cover to WebP.

### nicegui-get-started (backlog #254)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: PyPI JSON https://pypi.org/pypi/nicegui/json, checked 2026-12-11: NiceGUI latest is 4.2.0 requiring Python <4,>=3.11; https://pypi.org/pypi/nicegui/4.0.0/json, checked 2026-12-11: 4.0.0 (2026-11-04) first requires Python >=3.11; https://pypi.org/pypi/nicegui/3.18.0/json, checked 2026-12-11: the article's checked version 3.18.0 requires >=3.10,<4, so its October 2026 dating was accurate for that version.
- Wrong/outdated: the tutorial's unpinned `pip install nicegui` now delivers the 4.2.x line, while prerequisites still say "Python 3.10 or newer" and "Updated for 3.x"; a Python 3.10 reader installing latest fails the resolver, and the 3.18.0-verified snippets are unverified on the 4.x line the install command now gives. Whether the snippets actually break on 4.x is unverified (not tested here); the Python-floor break is proven by the PyPI metadata above.
- Missing: no FAQ H2 at all (8 accordions sit inside earlier sections and the article ends with Conclusions); 0 inline images and no screenshot of the finished app at :8080 despite this being a GUI tutorial; no front testedOn block (version stated mid-intro instead); retired tag `python`; cover is JPEG, not WebP. One self-link to the production section is present and resolves to an existing heading anchor in-article.
- Fix needed: either pin the install to the checked 3.18.x line or re-verify the snippets on NiceGUI 4.x and raise the Python floor to 3.11 everywhere (prerequisites, install, troubleshooting); add a real screenshot of the finished app, a final literal `## FAQ` with 6-8 items, a testedOn line, replace the retired `python` tag, and convert the cover to WebP.

### clean-docker-overlay2-dir (backlog #255)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Docker buildx prune reference https://docs.docker.com/reference/cli/docker/buildx/prune/, checked 2026-12-11: `--max-used-space` is the current capacity flag (Maximum amount of disk space allowed to keep for cache), matching the article's buildx guidance and its "run --help on your host" hedge. Docker Engine 29 release notes https://docs.docker.com/engine/release-notes/29, checked 2026-12-11, confirm the Engine 29 line the article's containerd-store checkpoint is built on; the article's dated "buildx v0.38.0 as of 2026-10" check justifies the "(2026)" in the title. Local `docker compose version` v5.0.2, checked 2026-12-11, is consistent with the article's current-Docker framing.
- Wrong/outdated: none found.
- Missing: the FAQ uses a non-literal heading (`## FAQ: Docker Overlay2 Cleanup Questions`) with 5 items (below 6-8) and a Summary H2 after it; few internal links (absolute bitdoze.com links verified resolving, one relative link); the decision-flow visual is referenced as an SVG file rather than the required WebP; cover is JPEG, not WebP.
- Fix needed: expand/move the FAQ last under an exact `## FAQ` with 6-8 items, add internal links to sibling Docker posts (dockge-install, docker-env-vars), render the decision-flow SVG to WebP, convert the cover to WebP, and keep the title year only with a fresh dated check at refresh.

