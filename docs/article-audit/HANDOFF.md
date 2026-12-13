# EN article audit handoff

Handoff written: 2026-12-13 07:15 UTC. This file is intended to let another AI or a fresh Devin session continue the audit without reconstructing state from the conversation.

## Mission

Independently fact-check and completeness-check all **451 English posts** in `src/content/posts/`, following the backlog order in `docs/to-do-update-posts.md`. The existing `docs/article-audit.md` is the **prior unverified audit input**, not the final answer. The end state should be a consolidated, validated replacement audit plus detailed shard reports and a coverage log.

## Hard constraints

- **Do not edit articles** under `src/content/posts/`. Do not edit translations, config, or site code.
- Only audit artifacts under `docs/article-audit/` may be written. Final consolidation may eventually replace `docs/article-audit.md`, but only after all 451 entries validate.
- Treat `docs/article-audit.md` as an unverified lead until final consolidation.
- Live-source checks are labeled **2026-12-11** by the audit contract, even though work continued on 2026-12-12/13. Keep that convention for consistency.
- Maximum **2 concurrent audit subagents**. Do not fan out further.
- If a Devin subagent rate-limits or fails, **resume the same agent id** after reset instead of starting a duplicate, unless the agent context is truly unusable.
- Do not touch unrelated work in the shared checkout. In particular, `src/content/news/2026-12-12.mdx` was created by another agent and is unrelated.
- No commits were requested. `docs/article-audit.md` and `docs/article-audit/` are currently untracked.

## Read first

1. `docs/article-audit/audit-instructions.md` — binding auditor contract and exact report format.
2. `docs/article-audit/README.md` and `docs/article-audit/shards.json` — shard assignments.
3. `docs/article-audit/provenance.md` — execution log, mechanical corrections, rate-limit notes.
4. `docs/article-audit/mechanical-prepass.md/.json` and `docs/article-audit/mechanical-supplement.md/.json` — reusable mechanical evidence.
5. `AGENTS.md` and the backlog/update rules in `docs/to-do-update-posts.md`.
6. The matching `docs/article-audit/input-shard-XX.md` before auditing a shard. These packets consolidate prior-audit leads, mechanical measurements, supplemental scan hits, and internal-link corrections for rows 241-451.

## Current state at handoff

- Completed and validated: **shards 01-16**, rows **1-240**, **240/451 posts**.
- Partial shard 17: row **241** complete; rows **242-255** remain.
- Partial shard 18: rows **256-262** complete; rows **263-270** remain.
- Partial shard 19: rows **271-275** complete; rows **276-285** remain.
- Not started: shards **20-31**, rows **286-451**. Shard 31 has only row 451.
- No known audit subagent is currently active. The last free-model rate-limit reset was reported as **2026-12-13 07:01 UTC**; at handoff time that reset had passed, but no post-reset resume had yet succeeded.

Rows 1-240 aggregate: **18 ok / 93 minor / 54 refresh / 74 wrong-facts / 1 retire-candidate**. Priorities: **65 high / 79 medium / 96 low**.

## Shard status

| Shard | Rows | State | Verdicts ok/minor/refresh/wrong/retire |
|---:|---|---|---|
| 01 | 1-15 | complete | 5/10/0/0/0 |
| 02 | 16-30 | complete | 6/6/2/1/0 |
| 03 | 31-45 | complete | 1/8/3/3/0 |
| 04 | 46-60 | complete | 0/10/4/1/0 |
| 05 | 61-75 | complete | 1/14/0/0/0 |
| 06 | 76-90 | complete | 0/5/1/9/0 |
| 07 | 91-105 | complete | 3/4/3/5/0 |
| 08 | 106-120 | complete | 0/1/2/12/0 |
| 09 | 121-135 | complete | 0/4/7/4/0 |
| 10 | 136-150 | complete | 0/4/4/7/0 |
| 11 | 151-165 | complete | 0/3/9/3/0 |
| 12 | 166-180 | complete | 0/1/1/12/1 |
| 13 | 181-195 | complete | 0/5/2/8/0 |
| 14 | 196-210 | complete | 1/4/6/4/0 |
| 15 | 211-225 | complete | 1/9/4/1/0 |
| 16 | 226-240 | complete | 0/5/6/4/0 |
| 17 | 241-255 | partial: 1/15 entries through row 241 | 0/0/1/0/0 |
| 18 | 256-270 | partial: 7/15 entries through row 262 | 0/2/5/0/0 |
| 19 | 271-285 | partial: 5/15 entries through row 275 | 0/0/4/1/0 |
| 20 | 286-300 | not started | n/a |
| 21 | 301-315 | not started | n/a |
| 22 | 316-330 | not started | n/a |
| 23 | 331-345 | not started | n/a |
| 24 | 346-360 | not started | n/a |
| 25 | 361-375 | not started | n/a |
| 26 | 376-390 | not started | n/a |
| 27 | 391-405 | not started | n/a |
| 28 | 406-420 | not started | n/a |
| 29 | 421-435 | not started | n/a |
| 30 | 436-450 | not started | n/a |
| 31 | 451-451 | not started | n/a |

## Devin subagent state

Existing interrupted agents, if continuing in this same Devin session/installation:

- Shard 17, rows 241-255: agent `bb029773`; row 241 written. Resume this id.
- Shard 18, rows 256-270: agent `de8b195b`; rows 256-262 written. Resume this id.
- Shard 19, rows 271-285: agent `b0b16291`; rows 271-275 written. Resume this id only after one of the first two finishes, because of the max-2 cap.

The last attempted resumes failed before starting because the free-model rate limit had not yet reset. They did not create duplicate state. If resumed now, tell each agent exactly which rows are already complete and which remain, and point it to the corresponding input packet.

### Model/quota note

This session uses `swe-2-1-max`; `subagent_general` inherits the parent model. The repeated message “Upgrade to Max” refers to the account/free-model rate limit, not evidence that the wrong SWE model was selected. `devin models` shows `swe-2-1-max` as a free model.

Devin CLI documentation in this installation says custom subagent profiles can pin a model. If the owner explicitly authorizes paid usage, a write-capable custom profile could pin `swe-2-1-max-priority` to avoid the free-pool throttling. Do **not** do that silently: it incurs metered cost. A profile would live in `.devin/agents/`, for example `audit-writer.md`, with frontmatter containing `model: swe-2-1-max-priority`. The safer default is to wait for free resets and resume the original agents.

## Resume/prompt template for partial shards

Use a prompt like this when resuming an existing Devin agent:

```text
The rate-limit reset has passed. Resume your shard XX audit exactly where you stopped. Do not restart or duplicate completed work. docs/article-audit/shard-XX.md currently has complete blocks for rows <done>. Continue in exact order with rows <remaining>.

Read docs/article-audit/input-shard-XX.md first for consolidated prior-audit leads, mechanical measurements, and internal-link corrections. Continue to follow docs/article-audit/audit-instructions.md exactly. Append each complete block immediately after finishing that article, all seven required fields, exact row order. At completion insert the summary table, verdict counts/cross-cutting notes, and coverage line "15 of 15 posts checked; missing: none". Write only docs/article-audit/shard-XX.md; never edit articles or site code. Use 2026-12-11 as the date label for every live-source check per contract.
```

## New shard prompt template

For shards 20-31, launch at most two total audit agents. Use `subagent_general` in Devin if continuing there, or equivalent write-capable workers in another AI system. A complete prompt should include:

```text
You are auditing shard XX of the EN content audit for /home/dragos/projects/bitdoze.com. Work independently and thoroughly. Do not edit any article or site code. Write only docs/article-audit/shard-XX.md.

First read docs/article-audit/audit-instructions.md, AGENTS.md, docs/to-do-update-posts.md, and docs/article-audit/input-shard-XX.md. Treat docs/article-audit.md as unverified prior-audit leads only.

Audit the assigned posts in mandatory exact backlog order as listed in input-shard-XX.md. Read every article completely. Fact-check load-bearing versions, prices, quotas, licenses, deprecations, commands, image tags, model identifiers and product status against live primary sources wherever possible. Mark unverified claims explicitly. Use 2026-12-11 as the live-check date label.

Check structure: sentence-case title/meta consistency and lengths, description length, justified years, exact final `## FAQ` with 6-8 questions, adequate real screenshots/terminal captures/rendered diagrams, internal links, prose dashes/curly quotes, testedOn/quickAnswer/timeToComplete where appropriate, and completeness/ops/failure/rollback/cost coverage.

Internal-link caution: `/self-hosted/`, `/services/`, `/courses/` are real pages. `/astro-vs-nextjs-vs-tanstack-start-which-wins-2026/` is valid because canonical frontmatter controls the published URL. Verify route/canonical behavior before reporting a broken link.

Incrementally create docs/article-audit/shard-XX.md with the shard header and `## Per-article findings`; append each article block as soon as complete. At the end insert the summary table and coverage line. Use exactly the seven fields required by audit-instructions.md. Self-validate exact rows/order, fields, table consistency, valid prior-audit labels, and no unfinished placeholders.
```

## Validation workflow after every shard

1. Check row count/order and fields:

```bash
python3 docs/article-audit/tools/validate_shard_reports.py
```

2. Regenerate the draft consolidation:

```bash
python3 docs/article-audit/tools/generate_consolidated_audit.py
```

Incomplete shards will produce expected validation errors for missing coverage. For a completed shard, verify: exact expected slug order, all seven fields in every block, summary-table rows match block verdicts/priorities, valid prior-audit relation labels only (`confirmed`, `partially confirmed`, `corrected`, `contradicted`), no unfinished template placeholder, and a final coverage line.

3. Append a short note to `docs/article-audit/provenance.md`.

4. Only after all **451** entries parse cleanly with zero errors, run:

```bash
python3 docs/article-audit/tools/generate_consolidated_audit.py --final
```

That command writes the consolidated replacement to `docs/article-audit.md`. Do not run `--final` early: the existing file is the preserved prior-audit input during the audit.

## Important validation caveats

- Shards 18 and 19 legitimately contain `(Summary table inserted at completion.)` because they are partial. Remove/replace only when the agents finalize.
- The earlier concern about a shard 12 “placeholder” appears to be a false positive from the literal word “placeholder” in evidence text, not an unfinished template. Shard 12 has all 15 blocks, summary table, and coverage. Before final consolidation, grep anyway and judge context rather than deleting evidence.
- Shard 12 prior-audit labels were mechanically normalized earlier; verdicts/evidence unchanged. The consolidated draft then had zero prior-audit arrow mismatches.
- Shard 06 had four explicit live-check date labels saying 2026-12-12; they were normalized to the contract date 2026-12-11. Source event timestamps were not altered.
- `docs/article-audit/input-shard-17.md` through `input-shard-31.md` are inputs, not reports. They were deliberately renamed from `shard-input-*` so globbing `shard-*.md` only finds reports.

## Mechanical evidence already established

- Corrected broken internal-link count: **zero**. Earlier `/astro-vs-nextjs-vs-tanstack-start-which-wins-2026/` hits were false positives because canonical frontmatter determines the published URL. `/self-hosted/`, `/services/`, `/courses/` are real pages.
- `/go/` scan: **71 posts, 1,321 links, zero unknown slugs, zero missing disclosures** after manual review.
- Raw Amazon/amzn.to links outside code: **zero**.
- Absolute internal `https://www.bitdoze.com/...` body links: **85 posts / 1,134 occurrences**.
- Widget imports: **30 posts** missing imports (build still passes because widgets are injected); **80 posts** use legacy relative imports.
- Buttons: **9 posts / 16 button instances** have no effective `link`/`url` and render as `#`; three unsupported `<Button href=...>` instances are all in `tinyfish-free-firecrawl-alternative`.
- Parser-aware widget validation: **9,334 usages**, zero missing required props, zero invalid enum values, only those three unsupported `href` props.
- Retired taxonomy labels remain in **89 posts**.
- Canonical scan: one missing canonical (`pinchtab-browser-ai-agents`), one intentional mismatch (`astro-vs-nextjs-vs-tanstack-start-which-wins`), no duplicate canonicals.
- Images: no missing cover files and no missing rendered inline image files; **165 posts** still use raster covers; `dokploy-update-docker-compose` has 3 screenshot TODOs.
- SVG surface scan: **122 posts / 214 SVG surfaces** (149 markdown refs, 26 imported SVG assets, 39 inline SVG blocks). Treat as format debt/lead, not automatically a defect.
- Carrd expired repeated `BF2026` promo aside: **16 posts**.
- Self-link scan: `fasthtml-multiple-pages`, `fasthtml-start`, `fasthtml-complex-ai-tools`, `fasthtml-pydenticai-tools`, `sed-delete-lines`, `nicegui-get-started`.
- Sentence-case lower-bound scan: **117 posts** have at least one capitalized function/stopword after the first word in title/meta. This is a lower bound; real violations are broader.

## High-priority findings already established (not exhaustive)

- Shard 08 is severe: **12/15 wrong-facts**. Examples: unsafe Postfix client security guidance in `postfix-external-smtp`; withdrawn Kie.ai `veo3_fast`/`veo3` identifiers in `kie-ai-video-generation`; operationally wrong Sink Workers deployment flow in `sink-install`.
- Shard 11: `kimi-k2-ai-model` delisting/pricing errors; `uv-url-checker-script` pins a nonexistent `actions/checkout` SHA, so copy-paste CI fails; `setup-webdav-nginx` has hacdias/webdav v6 breaking config and invented settings; `stirling-pdf-self-host-manipulation` has licensing/pricing/SSO errors.
- Shard 12: **12 wrong-facts + 1 retire-candidate**. `google-opal-ai-app-builder` is the retire candidate. Astro/Convex/n8n/Bright Data/Dokploy/scraping workflows contain obsolete or dangerous operational guidance, including dangerous Amazon affiliate compliance advice.
- Shard 14: `starship-ghostty-terminal` recommends invalid `starship preset list` instead of `starship preset --list`; `best-tb5-nvme-enclosures` has a false OWC warranty claim; `termix-self-host` pins ancient 2.8.0; `caldigit-ts5-vs-anker-prime-tb5` falsely claims Anker excludes TB4 Windows hosts.
- Shard 15: `best-mini-pc-home-server` central “10GbE from $669” claim understates real price by about $500. `coolify-install-heroku-alternative` is stale on v4.3.23 vs v4.7.10 and other counts.
- Shard 16: rows **229** and **235** are security-critical because they steer readers to vulnerable pins: `deploy-uptime-kuma` pins 2.5.5 despite later RCE/cache-poisoning fixes; `install-plausible-analytics` pins CE v3.2.1, itself vulnerable to the RCE fixed in v3.2.2. `muse-ai-meta-agent` and `shots-so-mockups` have major availability/plan/pricing errors.
- Partial shard 19 row 271 `hetzner-cloud-review` is already marked wrong-facts/high: the article’s price-change timeline is false, existing-server legacy-price advice is wrong, and CX/CAX plans are currently unavailable for new orders.

## Remaining work queue

### Finish partial shard 17, rows 242-255

242 `best-oh-my-zsh-plugins`, 243 `deploy-astro-easypanel`, 244 `deploy-emdash-cloudflare-workers`, 245 `emdash-send-email`, 246 `sed-change-case`, 247 `sed-insert-append-text`, 248 `deploy-emdash-docker`, 249 `docker-env-vars`, 250 `dockge-install`, 251 `streamlit-vs-nicegui`, 252 `zoxide`, 253 `bun-update-packages`, 254 `nicegui-get-started`, 255 `clean-docker-overlay2-dir`

### Finish partial shard 18, rows 263-270

263 `docker-containers-business`, 264 `ghostty-terminal`, 265 `docker-containers-home-server`, 266 `nixpacks-vs-railpack`, 267 `build-astro-blog-free`, 268 `best-open-source-llms-claude-alternative`, 269 `freebuff-free-ai-coding-agent`, 270 `google-adk-openrouter-models`

### Finish partial shard 19, rows 276-285

276 `best-thunderbolt-5-docks-guide`, 277 `hetzner-cloud-cost-optimized-plans`, 278 `tern-terminal`, 279 `use-claude-sonnet-4-5-gpt-5-free`, 280 `convex-self-host`, 281 `vibeproxy-ai-subscriptions-guide`, 282 `carrd-countdown-styling`, 283 `zerobyte-restic-gui`, 284 `best-10-inch-mini-rack`, 285 `best-home-assistant-hardware`

### Shard 20, rows 286-300

286 `best-mac-mini-for-openclaw`, 287 `best-mini-pc-plex-jellyfin`, 288 `best-rack-mount-ups-homelab`, 289 `clawdbot-setup-guide`, 290 `cloudreve-docker-setup`, 291 `create-your-own-ai-agent`, 292 `dokploy-update-docker-compose`, 293 `ai-docker-deploy-skill`, 294 `arcane-docker-install`, 295 `arcane-vs-dockhand`, 296 `best-tech-gadgets-2027`, 297 `dockhand-docker-install`, 298 `fluidvoice-mac-dictation`, 299 `smart-tv-custom-home-screen-remove-ads`, 300 `youtube-promotions-subscribers`

### Shard 21, rows 301-315

301 `openclaw-alternatives`, 302 `portainer-alternatives`, 303 `usulnet-docker-install`, 304 `best-opensource-models-for-openclaw`, 305 `duckduckgo-openclaw-search`, 306 `opencode-vs-pi-agent`, 307 `nanobot-setup-guide`, 308 `zeroclaw-setup-guide`, 309 `best-das-enclosure-homelab`, 310 `best-mac-mini-dock`, 311 `best-mini-pc-opnsense`, 312 `best-openclaw-dashboards`, 313 `best-travel-router-wireguard-tailscale`, 314 `best-zigbee-coordinator-home-assistant`, 315 `pinchtab-browser-ai-agents`

### Shard 22, rows 316-330

316 `fish-shell-macos-setup`, 317 `picoclaw-setup-guide`, 318 `fish-shell-starship-prompt`, 319 `fish-shell-vs-zsh`, 320 `best-fish-shell-plugins`, 321 `best-open-source-grok-bot-alternatives`, 322 `best-terminal-multiplexers`, 323 `fish-shell-history-persistence`, 324 `nanoclaw-deploy-guide`, 325 `nullclaw-deploy-guide`, 326 `nvm-fish-shell`, 327 `best-free-dictation-apps`, 328 `best-nas-for-plex`, 329 `fish-shell-abbreviations-vs-aliases`, 330 `fish-shell-autocomplete-suggestions`

### Shard 23, rows 331-345

331 `fish-shell-functions-custom-commands`, 332 `hex-dictation`, 333 `openclaw-ollama-local-models`, 334 `openclaw-security-guide`, 335 `fish-shell-syntax-highlighting`, 336 `fish-shell-themes-prompts`, 337 `best-free-ai-meeting-notetakers`, 338 `fish-shell-vs-bash-vs-zsh`, 339 `install-fish-shell-ubuntu`, 340 `arm-vs-x86-vps-server-benchmarks`, 341 `best-free-wordpress-backup-plugins`, 342 `best-web-scraping-plugins-for-wordpress`, 343 `best-woocommerce-barcode-and-qr-code-plugins`, 344 `breakdance-builder-review`, 345 `breakdance-kinsta-static-site`

### Shard 24, rows 346-360

346 `oh-my-fish-install-themes-plugins`, 347 `self-hosted-apps-cloudflare-workers`, 348 `stop-wasting-time-free-ai-tools`, 349 `best-cameras-frigate-home-assistant`, 350 `best-poe-doorbell-home-assistant`, 351 `best-zigbee-sensors-home-assistant`, 352 `ugreen-vs-synology`, 353 `create-a-sticky-block-in-gutenberg`, 354 `modern-web-guidance-legacy-scan`, 355 `rex-use-cases`, 356 `superlogical-rex`, 357 `deindexed-in-bing-and-duckduckgo-now-what`, 358 `digitalocean-vs-vultr-vs-hetzner`, 359 `export-wordpress-post-urls-titles`, 360 `hetzner-oracle-arm-performance`

### Shard 25, rows 361-375

361 `holyarrs-docker-guide`, 362 `home-assistant-2026-11-marketplace-truenas`, 363 `how-to-setup-smtp-relay-email-on-zeptomail`, 364 `immich-self-hosted-jpeg-xl`, 365 `install-uptime-kuma`, 366 `raspberry-pi-5-vs-mini-pc`, 367 `serveros-panel-review`, 368 `zcode-ai-review`, 369 `install-wordpress-on-ubuntu-arm`, 370 `open-orange-cloudflare-workers`, 371 `safely-update-cloudpanel`, 372 `secure-cloudpanel`, 373 `secure-wordpress-2fa`, 374 `send-emails-in-wordpress-zoho-smtp-fluentsmtp`, 375 `speed-up-wordpress-with-cloudflare-varnish-and-redis`

### Shard 26, rows 376-390

376 `carrd-black-friday-2026`, 377 `copaw-setup-guide`, 378 `openfang-setup-guide`, 379 `surecart-review`, 380 `upload-vcard-vcf-files-to-wordpress`, 381 `woocommerce-admin-dashboard`, 382 `wordpress-to-astro-migration`, 383 `bunny-storage-vs-s3-vs-backblaze`, 384 `cmux-terminal`, 385 `hyperframes-studio-review`, 386 `memoh-ai-agent-deploy`, 387 `bunny-stream-guide`, 388 `hermes-agent-mimo-v2-pro`, 389 `best-desk-setup-gadgets-2027`, 390 `best-hard-drives-for-nas`

### Shard 27, rows 391-405

391 `best-nas-homelab-docker-proxmox`, 392 `deploy-astro-bunny-net`, 393 `gifts-for-programmers`, 394 `migrate-synology-to-ugreen-nas`, 395 `nas-build-under-500`, 396 `sell-digital-products-payhip`, 397 `tech-gifts-homelab-owners`, 398 `headscale-self-hosted-tailscale-setup`, 399 `ivanky-fusiondock-ultra-review`, 400 `netbird-self-hosted-setup`, 401 `netbird-vs-headscale-vs-tailscale`, 402 `tailscale-setup-guide`, 403 `vps-ai-coding-setup`, 404 `best-docker-desktop-alternatives`, 405 `black-friday-home-server-deals`

### Shard 28, rows 406-420

406 `block-ads-malware-dns-protection`, 407 `forgejo-vs-gitea-self-hosted`, 408 `github-copilot-alternatives-2026`, 409 `nextdns-review`, 410 `p7y-mastra-factory-self-hosted-agent-sandboxes`, 411 `peakcut-self-hosted-ai-video-clipper`, 412 `pihole-vs-adguard-home-docker`, 413 `postgresql-19-whats-new`, 414 `best-herdr-clients`, 415 `best-herdr-plugins`, 416 `control-ai-agents-from-phone-moshi-herdr`, 417 `herdr-agent-multiplexer`, 418 `herdr-app-layouts-mods`, 419 `hermes-kanban-setup-guide`, 420 `opencode-setup-guide`

### Shard 29, rows 421-435

421 `qwen36-ai-coding-agents`, 422 `mirage-virtual-filesystem-ai-agents`, 423 `assemblyai-review`, 424 `assemblyai-vs-deepgram`, 425 `coolify-v5-self-hosted-paas-review`, 426 `forgejo-woodpecker-ci-cicd`, 427 `openai-whisper-alternatives`, 428 `traceway-self-host-guide`, 429 `transcribe-youtube-video-srt-assemblyai`, 430 `fish-audio-api`, 431 `komodo-docker-install`, 432 `crafty-controller-docker-install`, 433 `ghostty-themes`, 434 `ghostty-vs-kitty`, 435 `best-open-source-tts`

### Shard 30, rows 436-450

436 `pterodactyl-vs-pelican`, 437 `pterodactyl-docker-install`, 438 `best-speech-to-speech-models`, 439 `ladybird-browser-alpha-review`, 440 `orca-vs-t3-code`, 441 `best-gpu-for-local-llm`, 442 `best-home-server-rack`, 443 `best-poe-switch-for-cameras`, 444 `best-smart-glasses`, 445 `best-ssd-for-nas`, 446 `best-thunderbolt-5-cables`, 447 `geeekpi-vs-tecmojo-10-inch-rack`, 448 `unifi-travel-router-review`, 449 `openbot-review`, 450 `check-post-quantum-tls-ssh`

### Shard 31, rows 451-451

451 `faster-astro-builds-cloudflare-pages`

## Suggested immediate continuation

If continuing in Devin now:

1. Resume `bb029773` for shard 17 and `de8b195b` for shard 18, pointing both to their input packets. Do not launch shard 20 yet.
2. When either finishes, resume `b0b16291` for shard 19 or launch shard 20 depending on which ordering you prefer; keep at most two active.
3. Validate each completed shard, update `provenance.md`, regenerate the draft, then continue shards in order.

If continuing outside Devin: use the input packets and new-shard prompt template above. The exact subagent ids are Devin-specific and not required; what matters is preserving completed rows and continuing row order without duplicating blocks.
