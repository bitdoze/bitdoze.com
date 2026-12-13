# Shard 01 audit report (backlog rows 1-15)

Audit date: 2026-12-11. Auditor: Audit01. Method: every article read in full (frontmatter, body, tables, code blocks, FAQ, widgets), mechanical measurements recomputed locally, load-bearing claims checked against live primary sources dated 2026-12-11. Prior audit entries in `docs/article-audit.md` treated as unverified leads and re-checked independently. No article was edited.

## Shard summary

| # | Slug | Verdict | Priority | Prior verdict | Prior audit |
|---:|---|---|---|---|---|
| 1 | plausible-tool | minor | low | ok | corrected (ok -> minor) |
| 2 | screen-studio-review | minor | low | minor | partially confirmed (minor -> minor) |
| 3 | upload-directory-oci-bucket-python | minor | low | minor | partially confirmed (minor -> minor) |
| 4 | fix-kernel-panic-unable-mount-root-fs | minor | low | minor | partially confirmed (minor -> minor) |
| 5 | updating-container-docker-compose | minor | low | minor | partially confirmed (minor -> minor) |
| 6 | fix-ssh-too-many-authentication-failures | ok | low | ok | confirmed (ok -> ok) |
| 7 | cleanup-all-docker-things | ok | low | ok | confirmed (ok -> ok) |
| 8 | opnform-open-source | minor | low | minor | partially confirmed (minor -> minor) |
| 9 | install-docker-ubuntu-arm | minor | low | minor | partially confirmed (minor -> minor) |
| 10 | compare-folders-content-differences | minor | low | ok | corrected (ok -> minor) |
| 11 | fix-rpmdb-error-bdb0087-db_runrecovery | ok | low | ok | confirmed (ok -> ok) |
| 12 | oha-website-load-testing | ok | low | ok | confirmed (ok -> ok) |
| 13 | agno-squad | minor | medium | minor | confirmed (minor -> minor) |
| 14 | google-adk-start | minor | low | minor | confirmed (minor -> minor) |
| 15 | fix-rpm-transaction-lock-waiting | ok | low | ok | confirmed (ok -> ok) |

Shard totals: 5 ok, 10 minor, 0 refresh, 0 wrong-facts, 0 retire-candidate. Prior shard totals were 7 ok, 8 minor; two posts move from ok to minor.

Cross-cutting finding the prior audit missed: six posts carry Title Case titles, which violates the repo hard constraint "`title` and `meta_title` in sentence case" (AGENTS.md): plausible-tool, screen-studio-review, upload-directory-oci-bucket-python, fix-kernel-panic-unable-mount-root-fs, updating-container-docker-compose, compare-folders-content-differences. The nine refreshed-in-late-2026 posts with sentence-case titles show this is a fixable legacy leftover, not a convention. All 15 posts otherwise pass the mechanical pre-pass: no prose em/en dashes or curly quotes outside code, FAQ is the last H2 everywhere, no broken internal links, no missing images.

## Per-article findings

### plausible-tool (backlog #1)
- Verdict: minor
- Priority: low
- Prior audit: corrected (ok -> minor)
- Checked: CE v3.2.2 (2026-11-23) is still the latest Community Edition tag, and the community-edition repo publishes versions as tags, not releases (github.com/plausible/community-edition/tags, checked 2026-12-11). Cloud plan structure matches the article: Starter, Growth, Business, Enterprise; 30-day trial with all Business features and no card; tiers count pageviews plus custom events (outbound clicks, file downloads, form submissions, 404s, manual events); Stats API is a Business feature; SSO, Sites API, managed proxy and raw exports are Enterprise-only (plausible.io/docs/subscription-plans, checked 2026-12-11). The article's CE install flow, SECRET_KEY_BASE/BASE_URL details, DISABLE_REGISTRATION=invite_only default and Stats API v2 behavior are first-person lab evidence on CE v3.2.2 with dated screenshots; nothing in them conflicts with current sources.
- Wrong/outdated: no false claim. New drift since the article's 2026-11-23 check: the subscription docs (page updated 2026-12-01) now document an AI integration (MCP) on all Cloud plans, with API requests and MCP tool calls sharing a team-wide allowance of 300 requests/hour on Starter and Growth and 600 on Business. The article's framing "the docs give the default limit as 600 requests per hour" is now incomplete, and the feature inventory has no MCP row (plausible.io/docs/subscription-plans, checked 2026-12-11).
- Missing: `meta_title` is absent entirely (title is 59 chars, so the bare title still fits, but every sibling post sets one). Title "Plausible Analytics Review: Features, Pricing, Self-Hosting" is Title Case, violating the sentence-case hard constraint. FAQ last with 8, 7 inline images, tested-on CE v3.2.2 disclosure near the top: all present and good.
- Fix needed: rewrite title and meta_title in sentence case (for example "Plausible Analytics review: features, pricing, self-hosting") and add the missing meta_title. Add one dated line to the API section covering the MCP integration and the shared 300/600 per-hour team allowance. No other work needed.

### screen-studio-review (backlog #2)
- Verdict: minor
- Priority: low
- Prior audit: partially confirmed (minor -> minor)
- Checked: subscription-only model for new buyers at $29/month monthly or $9/month billed yearly, 40% student discount, no free plan (screen.studio pricing page, checked 2026-12-11) matches the article's pricing section, which deliberately omits exact prices and links to the pricing page. System requirements (macOS 13.1+, Apple silicon recommended, Intel MacBook Pro 2018/MacBook Air 2020, 8 GB RAM) match the article's table (screen.studio, checked 2026-12-11). The changelog now runs through 4.2.1 (2026-12-01), which adds an MCP server, Intelligence settings, team presets, a YouTube Shorts reel mode and 192 kb/s system audio; the article is rebuilt from official sources through 4.1.0 (screen.studio/changelog, checked 2026-12-11).
- Wrong/outdated: nothing false; the review openly says it was rebuilt from the official site, guide and changelog rather than a fresh hands-on run, and labels the export wall and several 4.x behaviors as not re-tested. Coverage stops at 4.1.0 while 4.2.1 is current, a dated gap rather than an error.
- Missing: title and meta_title are Title Case ("Screen Studio Review: Is It Worth It for Mac Demos?"), violating the sentence-case rule. Visual evidence for the current version is thin: one workflow diagram, one editor mockup that is honestly labeled as a mockup, and two real screenshots that are from the 2023 first release. FAQ last with 8.
- Fix needed: rewrite title and meta_title in sentence case. Add a dated 4.2.x note covering the MCP server and Intelligence settings, or re-check the changelog and bump the coverage line. If a Mac is available, replace the mockup and the 2023 captures with real 4.x screenshots; the mockup labeling is already correct if not.

### upload-directory-oci-bucket-python (backlog #3)
- Verdict: minor
- Priority: low
- Prior audit: partially confirmed (minor -> minor)
- Checked: PyPI now lists oci 2.194.0 (released 2026-12-08) against the article's pin `oci==2.192.0`, which was newest on 2026-11-23 as claimed (pypi.org/pypi/oci/json, checked 2026-12-11). The pin is exact and deliberate, so a reader following the guide installs the tested version; this is not drift exposure. UploadManager defaults verified in the v2.194.0 source: `part_size` default 128 MiB, `allow_parallel_uploads` default True, parallel processes effectively 3, unknown kwargs silently ignored (github.com/oracle/oci-python-sdk, checked 2026-12-11), all matching the article's tables. Retry defaults (8 attempts, 600 s total, retries on 429 and 5xx except 501) match the article (same source, 2026-12-11). Service limits match the FAQ: max object size 10 TiB, max part 50 GiB, 10,000 parts, PutObject ceiling 50 GiB (docs.oracle.com Object Storage limits, checked 2026-12-11). `oci os object bulk-delete --prefix` exists (OCI CLI docs, checked 2026-12-11). Always Free nuance confirmed: accounts whose trial has expired get 20 GB combined across Standard, Infrequent Access and Archive, while paid and in-trial accounts get 10 GB per tier (docs.oracle.com Free Tier, checked 2026-12-11).
- Wrong/outdated: nothing false. The cost section presents the 10 GB per-tier allowances without the lapsed-trial combined cap, so a reader whose trial expired reads an incomplete picture; the prior audit called this correctly.
- Missing: title "Upload a Directory Tree to an OCI Bucket With Python" is Title Case, violating the sentence-case rule. Otherwise complete: tested-on disclosure honest about the fake Object Storage API and the missing real-tenancy run, dry-run, verify, failure modes, rollback and cost sections all present, FAQ last with 8, quickAnswer present.
- Fix needed: rewrite title and meta_title in sentence case. Add one sentence on the 20 GB combined Always Free cap for lapsed-trial accounts. Optionally bump the pin to 2.194.0 after re-running the fake-API test suite; not urgent because the pin is exact.

### fix-kernel-panic-unable-mount-root-fs (backlog #4)
- Verdict: minor
- Priority: low
- Prior audit: partially confirmed (minor -> minor)
- Checked: the worked example's kernel is real: linux 5.15.0-71.78 was the Ubuntu 22.04 (jammy) kernel uploaded 2023-04-18/19, consistent with the article's May 2023 incident timeline (launchpad.net/ubuntu/+source/linux/5.15.0-71.78, ubuntu.com/security/notices/USN-6044-1, checked 2026-12-11). The recovery commands (`update-initramfs -c/-u -k`, `update-grub`, `lsinitramfs`, chroot layout, `apt-mark hold`) are evergreen initramfs-tools and grub operations with manpage links in the article; nothing versioned has superseded them.
- Wrong/outdated: none found. The article is a dated 2023 case study plus evergreen commands, and it says so.
- Missing: no near-top tested-on or re-checked-on block for the 2026-11-23 refresh; a reader cannot tell the commands were re-verified recently. Description is 144 chars, slightly under the length band the other posts hit (150-158). Title "Fix Kernel Panic: VFS Unable to Mount Root FS on Ubuntu" is Title Case, violating the sentence-case rule. FAQ last with 8, real GRUB/console output present, quickAnswer present.
- Fix needed: rewrite title and meta_title in sentence case. Add a short note near the top stating the commands were re-checked against current initramfs-tools/grub documentation on the lastmod date (or re-run them in a current Ubuntu VM and say that). Lengthen the description past 150 chars.

### updating-container-docker-compose (backlog #5)
- Verdict: minor
- Priority: low
- Prior audit: partially confirmed (minor -> minor)
- Checked: Docker Compose v5.8.1 (2026-11-27) is still the latest release, so nothing in the workflow is superseded (github.com/docker/compose/releases, checked 2026-12-11); the article's lab versions (Docker 29.2.1, Compose v5.0.2) are disclosed as lab versions with real output, not latest claims. The example image line is valid: `nginx:1.29-alpine` exists and the 1.29 line is at 1.29.8 (hub.docker.com/v2/repositories/library/nginx, checked 2026-12-11). `docker compose down -v` removing named and anonymous volumes matches the linked CLI reference and is independently lab-verified in the cleanup-all-docker-things article (docs.docker.com/reference/cli/docker/compose/down/, checked 2026-12-11). The core teaching (pull does not recreate, up -d recreates only changed containers, restart picks up nothing, --wait as a health gate, volume backup before update, digest rollback) matches current Compose behavior.
- Wrong/outdated: none found.
- Missing: FAQ has 9 items, one over the 6-8 standard (prior audit caught this). Title and meta_title are Title Case ("How to Update Docker Compose Containers (With Rollback)"), which the prior audit missed. Otherwise complete: backups, verify steps, rollback including the data-migration caveat, locally built images, Postgres major-version warning, quickAnswer, 2 inline diagrams.
- Fix needed: rewrite title and meta_title in sentence case. Merge or drop one FAQ item to reach 8 (the `docker compose pull` restart question and the "old image after pull" question overlap enough to merge). No factual work needed.

### fix-ssh-too-many-authentication-failures (backlog #6)
- Verdict: ok
- Priority: low
- Prior audit: confirmed (ok -> ok)
- Checked: `MaxAuthTries` default 6, first-obtained-value config semantics, `MaxStartups` default 10:30:100, `LoginGraceTime` default 120, `PerSourceNetBlockSize` default 32:128, `PerSourcePenalties` enabled by default with authfail:5s, min:15s enforcement threshold and max:10m, and `PerSourcePenaltyExemptList` accepting comma-separated addresses all match the article's tables and FAQ (man.openbsd.org/sshd_config, checked 2026-12-11). OpenSSH 9.8 introduced PerSourcePenalties on by default, as the article states (openssh.com/txt/release-9.8, linked in article, cross-checked 2026-12-11). The four-symptom comparison table (Too many authentication failures vs connection closed before banner vs MaxStartups vs LoginGraceTime) matches the documented behavior of each knob. Lab disclosure is thorough: OpenSSH 9.6p1 client on Ubuntu 24.04, 10.0p2 server in a Debian 13 container, seven agent keys, outputs real.
- Wrong/outdated: none found.
- Missing: zero inline images, but the dense real `ssh -v` and server log captures are the right evidence for this topic and nothing visual is missing in practice. Sentence-case title, FAQ last with 8, quickAnswer, server-side and client-side fixes, rollback warning (keep a second session open) all present.
- Fix needed: none.

### cleanup-all-docker-things (backlog #7)
- Verdict: ok
- Priority: low
- Prior audit: confirmed (ok -> ok)
- Checked: the containerd image store is the default for fresh installs since Engine 29.0.0, as the article's `--filter until=24h` discussion assumes (docs.docker.com/engine/release-notes/29.0/, checked 2026-12-11). The anonymous-only default of `docker volume prune` dates to Engine 23.0, with `all=true` for named volumes, exactly as the article teaches (docs.docker.com 23.0 release notes, moby/moby#44259, checked 2026-12-11). Engine 29.10.2 (a 2026-12-10 security release) is now current against the lab's 29.10.1, and Compose v5.8.1 against the lab's v5.8.0; both are disclosed lab versions with real output, not latest claims (docs.docker.com/engine/release-notes/29.0/, github.com/docker/compose/releases, checked 2026-12-11). The central teaching (system df first, one prune per type, named volumes need `docker volume prune -a` because `system prune -a --volumes` leaves them, never delete /var/lib/docker under a running daemon) matches documented behavior and is backed by real lab output throughout, including the broken-daemon evidence.
- Wrong/outdated: none found.
- Missing: none notable. FAQ last with 8, backup step before any removal, data-loss matrix by command, one inline diagram, sentence-case title, quickAnswer.
- Fix needed: none. Normal drift only: the lab version strings will age, but they are framed as lab captures.

### opnform-open-source (backlog #8)
- Verdict: minor
- Priority: low
- Prior audit: partially confirmed (minor -> minor)
- Checked: every price in the article matches the primary source the vendor declares as its single source of truth: Pro $29 monthly/$25 billed yearly, Business $79/$67, Enterprise $250/$220, self-hosted Enterprise $1,999/year (or $199 monthly) per instance (github.com/OpnForm/OpnForm api/config/plans.php, checked 2026-12-11; consistent with opnform.com/pricing, checked 2026-12-11). The 2-user instance cap, public registration closing after the first admin, Community feature set (instance-wide SMTP, S3, OIDC SSO within the 2-user limit) and Enterprise feature split all match the vendor license docs (docs.opnform.com/deployment/self-hosted-license, checked 2026-12-11). v2.8.8 was released 2026-12-08: public-site localization in seven languages, a ChatGPT app and MCP setup page, single-submission API fetch, Docker ingress routing fixes for MCP and OAuth that require updating `docker/nginx.conf` on the bundled setup, and no new database migrations since v2.8.7 (github.com/OpnForm/OpnForm/releases, checked 2026-12-11). The MCP server itself shipped on 2026-08-20 (commit history, #1261 "Ship the complete guest-first OpnForm MCP and Agent Plugin", checked 2026-12-11), months before the v2.8.7 the article ran.
- Wrong/outdated: nothing false; the ran-version line (v2.8.7 latest on 2026-11-27) was correct on its date. The pinned-image upgrade advice (`jhumanj/opnform-api:2.8.7` + client, move them together, `git pull` for the Compose file) remains the right procedure for 2.8.8.
- Missing: the feature inventory has no row for the MCP server and agent plugin, a user-facing integration that shipped before the tested version and that v2.8.8 expands into a ChatGPT app; this is a real completeness gap against the repo's every-feature standard, and the prior audit missed it. Nothing in the article covers the v2.8.8 ingress/MCP routing caveat either. The rest is complete: FAQ last with 6 (inside the 6-8 band), 6 inline images, backups with test restore, upgrades, failure modes, telemetry and IP-location privacy notes.
- Fix needed: add MCP coverage to the inventory and the self-hosting sections (what the server exposes, the ChatGPT app, and the v2.8.8 nginx.conf routing update for the bundled Compose setup). Optionally re-run the smoke test on 2.8.8 and bump the version lines. No other factual work needed.

### install-docker-ubuntu-arm (backlog #9)
- Verdict: minor
- Priority: low
- Prior audit: partially confirmed (minor -> minor)
- Checked: the Docker apt repository now serves docker-ce 5:29.10.2-1 and containerd.io 2.4.3-1 for all four suites (jammy, noble, resolute, stonking) on both amd64 and arm64, against the article's dated 2026-11-27 table of 29.10.1 and 2.4.2-4 (download.docker.com/linux/ubuntu/dists/, checked 2026-12-11). 29.10.2 is a security release of 2026-12-10 (docs.docker.com/engine/release-notes/29.0/, checked 2026-12-11); this does not affect readers because the guide's install path tracks the repository's newest version and no step pins 29.10.1 (the only pinned example is a deliberate downgrade demonstration). Compose plugin 5.8.1 and buildx 0.39.1 in the article are still current (github.com/docker/compose/releases, checked 2026-12-11). The four supported Ubuntu versions in the article match the repository dists list, and the get.docker.com script still adds the docker-model-plugin for versions >= 28.2 as the FAQ states (get.docker.com, checked 2026-12-11).
- Wrong/outdated: the version tables are one patch behind the repository (dated claims, not false). Nothing else.
- Missing: no `quickAnswer` even though this is exactly the article type the field exists for (an install guide ending in a verifiable terminal result). The ARM honesty disclosure stands out as good practice: outputs are from x86_64 Ubuntu containers, with arm64 verified by URL checks, and the article says so. FAQ last with 8, NO_PUBKEY and wrong-suite failure table, upgrade/downgrade/hold section, no-matching-manifest section all present.
- Fix needed: refresh the version tables (docker-ce 29.10.2, containerd.io 2.4.3-1) with a new check date. Add a quickAnswer line, for example the five-package install plus `docker run hello-world` result. Ideally re-run on real ARM hardware; the current disclosure makes this a nice-to-have, not a defect.

### compare-folders-content-differences (backlog #10)
- Verdict: minor
- Priority: low
- Prior audit: corrected (ok -> minor)
- Checked: rsync's default timestamp comparison uses whole seconds unless `--modify-window` is changed, matching the article's claim (rsync manpage, checked 2026-12-11). macOS ships openrsync in place of rsync 2.6.9 since macOS 15.4, which is what the article's macOS notice warns about (Apple/press coverage of the Sequoia change, checked 2026-12-11). The lab versions (diffutils 3.10, git 2.43.0, rsync 3.5.1) are real releases and disclosed with real output. The embedded tree-diff.sh script was extracted and re-exercised in a shell during this audit; its diff/parse logic is correct. `git diff --no-index` exit codes and `diff -rq` behavior are stable documented semantics.
- Wrong/outdated: none found.
- Missing: title and meta_title are Title Case ("Compare Two Folders in the Terminal: diff, git and rsync"), violating the sentence-case rule; the prior audit missed this and rated the post ok. Zero inline images, but every step carries real terminal output, which is the right evidence here. FAQ last with 8, exit-status-in-scripts section, uutils/pi-uu-diff warning, quickAnswer all present.
- Fix needed: rewrite title and meta_title in sentence case (for example "Compare two folders in the terminal: diff, git and rsync"). No factual work needed.

### fix-rpmdb-error-bdb0087-db_runrecovery (backlog #11)
- Verdict: ok
- Priority: low
- Prior audit: confirmed (ok -> ok)
- Checked: RHEL 9 moved the rpm database to sqlite, as the linked 9.0 release notes say (docs.redhat.com RHEL 9.0 release notes, linked in article, cross-checked 2026-12-11). The backend table is consistent with rpm upstream history: the Berkeley DB write backend was removed upstream in rpm 4.17, and rpm 4.20 ships sqlite and ndb with only read-only BDB migration support, which is consistent with the article's "RHEL 10 dropped libdb" note (rpm.org/releases/4.17.0, rpm-software-management/rpm INSTALL on the 4.20 branch, checked 2026-12-11). The recovery ladder (`rm -f /var/lib/rpm/__db.*` then `rpm --rebuilddb`, then Packages verification/repair) is the documented Berkeley DB recovery path, and the article's evidence is first-person lab work across CentOS 7.9, RHEL 8.10, Rocky 9.9 and Amazon Linux 2023 with kill -9 experiments. The title's capitalization of "Fatal error, run database recovery" quotes the genuine Berkeley DB error string verbatim, so it is acceptable despite the sentence-case rule.
- Wrong/outdated: none found.
- Missing: none notable. FAQ last with 8, sqlite-era section, diagnosis table, rpm.org and Red Hat KCS citations, quickAnswer, one inline diagram, sentence-case-compliant title modulo the quoted error string.
- Fix needed: none.

### oha-website-load-testing (backlog #12)
- Verdict: ok
- Priority: low
- Prior audit: confirmed (ok -> ok)
- Checked: oha 1.17.0 (2026-11-14) is still the latest release, as the article states (github.com/hatoo/oha/releases, checked 2026-12-11). The k6 comparison column is current: k6 v2.4.0, released 2026-11-12 exactly as the article says, is still the latest k6 release, and its documented protocol support (HTTP/1.1, HTTP/2, WebSockets, gRPC) matches the table (github.com/grafana/k6/releases, grafana.com/docs/k6/latest/using-k6/protocols/, checked 2026-12-11). The AWS quotes match: the EC2 Testing Policy's network stress test definition and the explicit prohibition of DDoS tests are on the linked page (aws.amazon.com/ec2/testing/, checked 2026-12-11). The star count (10,758) is explicitly dated 2026-11-27; the repo shows about 10.9k now, normal drift on a dated number. Success-rate semantics, latency correction, the HTTP/3 build flag, the redirect default of 0 since 1.15.0 and the JSON/CI sections are backed by real 1.17.0 output in the article.
- Wrong/outdated: none found.
- Missing: none notable. FAQ last with 8, permissions/legal section, one inline diagram, extensive real captures, sentence-case title, quickAnswer.
- Fix needed: none.

### agno-squad (backlog #13)
- Verdict: minor
- Priority: medium
- Prior audit: confirmed (minor -> minor)
- Checked: PyPI now lists agno 3.3.3 (released 2026-12-11, the day of this audit) and streamlit 1.68.0 (2026-12-01), against the article's tested 3.2.1/1.67.0 (pypi.org/pypi/agno/json, pypi.org/pypi/streamlit/json, checked 2026-12-11). The tutorial's dependency line is `agno[sqlite]>=3.2.1`, so a fresh install today pulls the untested 3.3.3. The v3.3.0 breaking changes are confined to the Company/AgentOS surface (Product renamed to Goal, authorization semantics, Task context, DalleTools deprecation); none touch the tutorial's API (github.com/agno-agi/agno/releases, checked 2026-12-11). Independent source inspection of current master confirms the tutorial's surface is intact: `WebSearchTools` with `enable_search`, `enable_news` and `fixed_max_results`, the crawl4ai/hackernews/youtube/github/resend tool modules, `SqliteDb`, the OpenRouter model class, and the Team parameters `add_team_history_to_members`, `num_team_history_runs`, `share_member_interactions`, `tool_call_limit`, `stream_member_events` and `add_history_to_context` all still exist (github.com/agno-agi/agno master source, checked 2026-12-11). So the code very likely still runs, but that is inference from source, not a test run.
- Wrong/outdated: nothing false for the tested 3.2.1. The risk is drift, and it is real: Agno ships fast and has already renamed its parameter surface once (the article's own 1.x-to-2.x table demonstrates it).
- Missing: none structural. The no-model-call disclosure is exemplary (scripted stand-in model, real OpenRouter class for error paths), FAQ last with 8, six inline images, cost-in-model-calls analysis, failure-mode table.
- Fix needed: re-run the scripted stand-in test suite against agno 3.3.x and update the checked-against versions and any output that changed, or pin the install line to `agno[sqlite]==3.2.1` with a dated note. Medium priority because every new reader today installs an untested version of a fast-moving framework.

### google-adk-start (backlog #14)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: PyPI now lists google-adk 2.16.1 (released 2026-12-09/10) against the article's tested 2.15.1, and the tutorial's `google-adk>=2.15.1` pin pulls the untested version (pypi.org/pypi/google-adk/json, github.com/google/adk-python/releases, checked 2026-12-11). The 2.16.0 breaking changes (frozen Workflow.retry_config, bounded user-scoped A2A task store, remote sandbox path validation, live-run callback isolation) do not touch anything this tutorial uses; `create_session` is still a coroutine with `create_session_sync` alongside it in current source (github.com/google/adk-python, checked 2026-12-11). PyPI metadata confirms Python >=3.11, matching the FAQ (pypi.org, checked 2026-12-11). The model guidance is still accurate: `gemini-flash-latest` remains a documented alias that hot-swaps to the newest Flash release, and Gemini 2.0 Flash is listed as shut down (ai.google.dev/gemini-api/docs/models, checked 2026-12-11). Tavily costs match: free plan 1,000 credits/month with no card, basic search 1 credit, advanced 2 (docs.tavily.com/documentation/api-credits, checked 2026-12-11).
- Wrong/outdated: nothing false; the 2.15.1 version statements are explicitly dated.
- Missing: none notable. FAQ last with 8, four inline images including honestly labeled stand-in callback screenshots, failure-mode table, no-key check path, session-service comparison. Sentence-case title, quickAnswer.
- Fix needed: re-run the import check and the stand-in callback flow on 2.16.x and bump the version lines and pyproject excerpt, or pin `google-adk==2.15.1` with a dated note. Low priority because the 2.16 breaking changes verifiably miss the tutorial's surface.

### fix-rpm-transaction-lock-waiting (backlog #15)
- Verdict: ok
- Priority: low
- Prior audit: confirmed (ok -> ok)
- Checked: the Rocky 10 path claim is correct: the rpm database moved to `/usr/lib/sysimage/rpm` with `/var/lib/rpm` as a symlink on the RHEL 10 family, so the warning there names `/usr/lib/sysimage/rpm/.rpm.lock` (docs.oracle.com Oracle Linux 10 release notes; fedoraproject.org RelocateRPMToUsr change, checked 2026-12-11). `exit_on_lock` is documented in dnf.conf as "Should the dnf client exit immediately when something else has the lock. Default is False", matching the article verbatim (rpm-software-management/dnf conf_ref.rst, checked 2026-12-11). The lock semantics (fcntl on a 0-byte anchor file, kernel drops the lock when the holder dies, deleting the file frees nothing and lets a third transaction in) are demonstrated with first-person lab evidence on four systems, including `/proc/locks` captures before and after deletion. The never-delete-the-lock-file teaching is correct and well evidenced.
- Wrong/outdated: none found.
- Missing: none notable. FAQ last with 8, holder table with PackageKit/Ansible rows honestly marked as not run in the lab, dnf/yum PID file table, post-wait database check, quickAnswer, sentence-case title, one inline diagram.
- Fix needed: none.

15 of 15 posts checked; missing: none
