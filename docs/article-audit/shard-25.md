# Shard 25 audit (rows 361-375)

Live checks dated 2026-12-11.

## Shard summary

| Backlog # | Slug | Verdict | Priority |
|---|---|---|---|
| 361 | `holyarrs-docker-guide` | minor | low |
| 362 | `home-assistant-2026-11-marketplace-truenas` | minor | low |
| 363 | `how-to-setup-smtp-relay-email-on-zeptomail` | minor | low |
| 364 | `immich-self-hosted-jpeg-xl` | minor | low |
| 365 | `install-uptime-kuma` | refresh | medium |
| 366 | `raspberry-pi-5-vs-mini-pc` | minor | low |
| 367 | `serveros-panel-review` | wrong-facts | high |
| 368 | `zcode-ai-review` | wrong-facts | high |
| 369 | `install-wordpress-on-ubuntu-arm` | minor | low |
| 370 | `open-orange-cloudflare-workers` | minor | low |
| 371 | `safely-update-cloudpanel` | minor | low |
| 372 | `secure-cloudpanel` | refresh | medium |
| 373 | `secure-wordpress-2fa` | wrong-facts | high |
| 374 | `send-emails-in-wordpress-zoho-smtp-fluentsmtp` | minor | low |
| 375 | `speed-up-wordpress-with-cloudflare-varnish-and-redis` | minor | low |

Counts: ok 0, minor 10, refresh 2, wrong-facts 3, retire-candidate 0 (total 15). High priority: 367 `serveros-panel-review`, 368 `zcode-ai-review`, 373 `secure-wordpress-2fa`.

## Per-article findings

### holyarrs-docker-guide (backlog #361)
- Verdict: minor
- Priority: low
- Prior audit: partially confirmed (minor -> minor)
- Checked: latest HolyArrs release 1.2.0 (2026-11-17) and 1.0-in-November-2026 framing vs https://github.com/HolyArrs/HolyArrs/releases (2026-12-11); AGPL-3.0 / single-maintainer / external metadata service statements are in-article and consistent with the repo positioning. The prior packet's "v1.3.32" tag was not corroborated on the releases page (1.2.0 is listed Latest): corrected, non-load-bearing. The 15 MB image and 140 MiB RAM figures are the author's benchmark claims: unverified independently.
- Wrong/outdated: none load-bearing found in the guide itself.
- Missing: FAQ has 5 items and is not the last H2 (Verdict and Related articles follow); no testedOn/version block near the top for a fast-moving 1.x image; YouTubeEmbed used without an import line (injected globally, style drift only). Title 54, meta_title 56, description 140 chars; no prose dashes/curly quotes; 1 inline Picture visual.
- Fix needed: move FAQ to last H2 and expand to 6-8 items; add a testedOn line (image tag/version + date tested); import YouTubeEmbed per house style.

### home-assistant-2026-11-marketplace-truenas (backlog #362)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: HA 2026.11 built-in Marketplace replacing HACS as the default community store vs https://www.home-assistant.io/blog/2026/11/04/release-202611/ (2026-12-11); TrueNAS catalog lists Home Assistant as "(Deprecated)", app version 2026.11.2 vs https://apps.truenas.com/catalog/home-assistant_stable/ (2026-12-11). The "2026" in the title is the 2026.11 release version, justified.
- Wrong/outdated: none found.
- Missing: FAQ has 5 items and is not last (Verdict, then related-articles H2 follow); zero inline images for a VM-creation walkthrough (TrueNAS Virtual Machines > Add, UEFI/br0, USB passthrough screens); no testedOn (HAOS/TrueNAS versions, date) despite quickAnswer absent on a migration guide that ends in a verifiable VM boot. Title 55, meta_title 62, description 134 chars, within validator limits; no dashes/curly quotes.
- Fix needed: make FAQ the last H2 with 6-8 items; add 1-2 real TrueNAS VM screenshots or an SVG flow diagram; add testedOn.

### how-to-setup-smtp-relay-email-on-zeptomail (backlog #363)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Zoho CPaaS pricing "10,000 emails per credit, credits valid 6 months, first credit free" vs https://www.zoho.com/cpaas/pricing.html (2026-12-11); free signup credit terms "1 month validity, cap of 100 emails per day" vs https://help.zoho.com/portal/en/kb/zoho-cpaas/faqs/getting-started/articles/can-i-immediately-start-sending-out-emails-once-i-create-my-account (2026-12-11).
- Wrong/outdated: the article's "free credit pack (10,000 emails)" plus "credits are valid for 6 months" implies the free pack shares paid-credit validity; the free credit actually has 1-month validity and a 100/day cap, which the article never states. Competitor prices (SES ~$0.10/1,000, Postmark ~$15/10k, Resend ~$20/mo, Brevo ~$9/mo) carry no check date or source in the article: unverified.
- Missing: (2026) in the title of an evergreen setup guide; zero inline images for the CPaaS Agent/DKIM-CNAME dashboard and Postfix screens; no testedOn/timeToComplete on a hands-on relay guide. FAQ is last with 6 items; no dashes/curly quotes; lengths within limits.
- Fix needed: drop (2026) from title; state the free-credit 1-month/100-per-day limits with source and date; date-stamp or remove competitor prices; add dashboard/DNS screenshots and a testedOn line.

### immich-self-hosted-jpeg-xl (backlog #364)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: Immich v3.4.0 JPEG XL server/mobile support (2026-11-10) vs https://immich.app/blog/2026-november-recap (2026-12-11); releases page shows v4.0.0-rc.1 pre-release (2026-12-07) and the 3.4.x stable line has moved past the pinned v3.4.0 (v3.4.2 maintenance release reported 2026-11-18) vs https://github.com/immich-app/immich/releases (2026-12-11).
- Wrong/outdated: quickAnswer frontmatter uses an en dash ("20–50%"), the only dash/curly hit in the file, breaching the no-en-dash-in-frontmatter rule. Title "Save 20-50%" vs the FAQ's own split (20-40% photos) slightly overstates photos. The v3.4.0 pin is one patch series behind stable.
- Missing: FAQ has 5 items and is not last (Verdict + related H2 follow); no rendered inline UI screenshot for the library/convert flow; no testedOn. Title 50, meta_title 60, description 138 chars.
- Fix needed: replace the en dash with a hyphen; move FAQ last with 6-8 items; note v3.4.2 availability alongside the v3.4.0 pin; render an immich UI screenshot or drop dead imports.

### install-uptime-kuma (backlog #365)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: latest stable vs https://github.com/louislam/uptime-kuma/releases (2026-12-11): 2.5.13 marked Latest (2026-12-01), 3.0.0-beta.4 is pre-release. The article's `:2` image tag, MariaDB-vs-SQLite guidance, and WebSocket reverse-proxy warning are consistent with upstream docs.
- Wrong/outdated: "The current release is 2.5.11 (November 2026)" is now two patches behind: current stable is 2.5.13.
- Missing: no `## FAQ` as last H2 at all (page ends with Conclusion; Accordions exist elsewhere but not as the closing FAQ); title and most headings are Title Case instead of sentence case; no testedOn (Ubuntu/Docker/Uptime Kuma versions + date) and no quickAnswer on a hands-on install guide. 4 inline visuals present; no dashes/curly quotes.
- Fix needed: add `## FAQ` as last H2 with 6-8 specific items (update/rollback, MariaDB vs SQLite, alert failures); bump the version claim to 2.5.13 with check date; sentence-case the title; add testedOn and quickAnswer.

### raspberry-pi-5-vs-mini-pc (backlog #366)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: 16GB Pi 5 raised $80 to $385, CM5 16GB up $40, DRAM-shortage rationale vs https://linuxiac.com/raspberry-pi-5-16gb-price-jumps-to-385-amid-memory-shortages/ and https://cnx-software.com/2026/11/03/when-will-this-stop-the-raspberry-pi-5-16gb-sbc-now-sells-for-385 (2026-12-11). The hike took effect Nov 2 and was reported Nov 3, so the article's "On November 3" is the reporting date, off by one from effectivity; non-load-bearing.
- Wrong/outdated: none load-bearing. Orange Pi 5 Plus "~$150-200" and used ThinkCentre "~$100-180" street prices are unsourced/undated in the article: unverified.
- Missing: FAQ has 5 items and is not last (Verdict + Related follow); zero inline images on a hardware comparison; no dated price-check line per row beyond the "(Nov 2026)" table header. Title 52, meta_title 61, description 136 chars, within limits (the 2026 in meta_title matches the Nov 2026 price check); no dashes/curly quotes.
- Fix needed: move FAQ last with 6-8 items; add dated sources for the Orange Pi/ThinkCentre rows or label them unverified; optional product visuals.

### serveros-panel-review (backlog #367)
- Verdict: wrong-facts
- Priority: high
- Prior audit: confirmed (wrong-facts -> wrong-facts)
- Checked: current hosted pricing vs https://serveros.com/pricing and https://docs.serveros.com/reference/plans-and-limits (2026-12-11): Essential £19/mo (up to 2 machines), Pro £49/mo (up to 10), Scale £199/mo (up to 25), every workspace starts with a 14-day Pro trial. Note the prior packet quoted US-dollar tiers ($24/$59/$249); the live pages served pound tiers, so the exact replacement figures differ by locale, but the verdict stands. Repo identity (AGPL-3.0, Laravel) is consistent with the article.
- Wrong/outdated: hosted plans "from £5/£12 mo" and "£5/month single machine, £12/month multi-machine" are legacy prices. Current public pricing for new accounts is roughly 4x that (£19/£49/£199). A reader budgeting from £5/£12 today is misled.
- Missing: FAQ has 5 items and is not last (Verdict + related H2 follow); no dated pricing check in the editions table; retired tag `vps` in frontmatter. Title 54, meta_title 63, description 140 chars.
- Fix needed: replace the £5/£12 hosted rows with the current tiers from serveros.com/pricing (checked 2026-12-11, noting locale) and note any grandfathering in one line; move FAQ last with 6-8 items; fix the retired tag.

### zcode-ai-review (backlog #368)
- Verdict: wrong-facts
- Priority: high
- Prior audit: confirmed (wrong-facts -> wrong-facts)
- Checked: release tags vs https://github.com/zai-org/ZCode/releases (2026-12-11): v3.17.2 (2026-11-04), v3.18.2 (2026-11-16), v4.0.0 marked Latest (2026-11-23). GLM Coding Plan from $18/mo matches the article's pricing section.
- Wrong/outdated: the Dec 4, 2026 refresh still presents v3.17.2 as current ("The app itself is at v3.17.2", closing "covers the app as of v3.17.2") although v4.0.0 shipped November 23, before lastmod. Version-specific claims (updater behaviour, model presets, macOS 13 requirement source) are anchored to the superseded release.
- Missing: FAQ sits under "## Frequently asked questions" (8 items) and is not the last H2 ("Wrapping up" follows); the prose runs roughly double the 1,500-2,500-word review guideline with v3.15-v3.17 changelog archaeology that now reads as history. 12 inline images present, so visuals are not missing; no dashes/curly quotes. ("2026" in the title is justified by the dated re-checks in the article, but only for the version actually checked.)
- Fix needed: re-check against v4.0.0 and update version claims and the "What's new" FAQ with a check date, or explicitly scope the review to v3.17.2; rename to `## FAQ` as last H2; trim superseded changelog sections.

### install-wordpress-on-ubuntu-arm (backlog #369)
- Verdict: minor
- Priority: low
- Prior audit: partially confirmed (minor -> minor)
- Checked: CloudPanel v2.5.4 stack (NGINX 1.30, PHP 7.1-8.5, MariaDB 12.3/11.8) vs https://www.cloudpanel.io/docs/v2/technology-stack/ and https://cloudpanel.io/docs/v2/changelog/ (2026-12-11), matching the article. WordPress release line vs https://wordpress.org/download/releases/ (2026-12-11): the 7.2 branch is the only actively maintained series, with 7.1.5 (2026-11-18) the last 7.1.x. Hetzner CAX11 €5.99 / CX23 €5.49 and Oracle A1 2 OCPU/12 GB ceilings were not re-priced in this pass: unverified.
- Wrong/outdated: "CloudPanel installs WordPress (currently 7.1.x)" is stale after 7.2 shipped (2026-12-08 per the prior packet; wordpress.org now lists 7.2 as the maintained branch). Minor, since the installer pulls the current release at install time.
- Missing: FAQ is last but has only 4 items (standard is 6-8); (2026) sits in meta_title of an evergreen install guide; tested evidence is a single "verified 2026-11-14" checksum note, no testedOn with OS/CloudPanel/PHP versions. 6 inline visuals; no dashes/curly quotes.
- Fix needed: add 2 FAQ items; drop the year from meta_title; add a testedOn block; update the WordPress version line.

### open-orange-cloudflare-workers (backlog #370)
- Verdict: minor
- Priority: low
- Prior audit: partially confirmed (minor -> minor)
- Checked: Cloudflare Workers limits vs https://developers.cloudflare.com/workers/platform/limits/ (2026-12-11): 128 MB memory both tiers, CPU time 10 ms Free vs 5 min Paid max (30s is the paid default the article's body states). OpenOrange latest release on the releases page is 1.0.8 (2026-11-24) vs https://github.com/rivet-dev/open-orange/releases (2026-12-11); the prior packet's "1.0.9" was not corroborated and is corrected here.
- Wrong/outdated: the intro's flat "30 seconds of CPU per request" omits that 30s is the paid default (raisable to 5 min) and Free is 10 ms; the body later qualifies it correctly, so this is an oversimplification, not a wrong number. testedOn pins 1.0.1 while 1.0.8 is current.
- Missing: FAQ has 5 items and is not last (closing H2 follows). Otherwise the strongest file in the shard: testedOn, quickAnswer, 4 images, cost table, migration caveats all present. Title 54, meta_title 58, description 131 chars; no dashes/curly quotes.
- Fix needed: move FAQ last with 6-8 items (add one on upgrading from 1.0.x); qualify the 30s CPU claim in the intro (paid default, up to 5 min, Free 10 ms); note 1.0.8 exists.

### safely-update-cloudpanel (backlog #371)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: CloudPanel v2.5.4 (2026-07-01, Node 24 LTS, MariaDB 12.3, Ubuntu 26.04) and v2.5.3 PHP 8.5 vs https://cloudpanel.io/docs/v2/changelog/ (2026-12-11), matching the article. The clp-update/Ubuntu 26.04 breakage and v3 Q1 2027 expectation trace to the cited GitHub issues in the article.
- Wrong/outdated: none found on commands/versions.
- Missing: FAQ is last but has 5 items (add 1); (2026) in the title of an evergreen update guide; no testedOn block (panel version/OS/date) and no quickAnswer/timeToComplete for a procedure guide. 4 inline visuals; no dashes/curly quotes.
- Fix needed: drop (2026) from the title; add one FAQ item (e.g. apt upgrade vs clp-update ordering); add testedOn.

### secure-cloudpanel (backlog #372)
- Verdict: refresh
- Priority: medium
- Prior audit: confirmed (refresh -> refresh)
- Checked: CloudPanel CE v2.5.4 stack claims (Node 24 LTS, MariaDB 12.3, Ubuntu 26.04, version floor 2.5.2, v2.5.3 adding PHP 8.5) vs https://cloudpanel.io/docs/v2/changelog/ and https://www.cloudpanel.io/docs/v2/technology-stack/ (2026-12-11): correct. The article states its target versions/dates near the top (v2.5.4, verified against docs November 2026). LMD v2 claims are attributed in-text to the vendor.
- Wrong/outdated: none verified wrong. The "Recent CloudPanel CVEs (checked against NVD, Nov 2026)" list is dated in-text and should be re-dated at refresh, not treated as evergreen.
- Missing: no `## FAQ` as last H2: the 4 questions sit under H3 "Common questions" inside the verify H2, which is also the last H2. (2026) in the title of an evergreen hardening guide; title case ("How To Secure"); retired tag `security`. Eight screenshots/diagrams present, good; no dashes/curly quotes.
- Fix needed: promote the FAQ to last H2 `## FAQ` with 6-8 items; drop (2026); sentence-case the title; re-date the CVE/NVD check line; fix the retired tag.

### secure-wordpress-2fa (backlog #373)
- Verdict: wrong-facts
- Priority: high
- Prior audit: confirmed (wrong-facts -> wrong-facts)
- Checked: Melapress pricing vs https://melapress.com/wordpress-2fa/pricing/ (2026-12-11): Premium from $79/yr for 1 site (matches the article), and "Passkeys (passwordless login)" plus Yubikey authentication appear under Premium "Everything in Free, and:", while the Free list contains TOTP, email HOTP, and backup codes only. WordPress core timeline vs https://wordpress.org/download/releases/ (2026-12-11): 7.1.5 (2026-11-18), 7.2 branch now the maintained series.
- Wrong/outdated: (1) "Free covers one passkey per user" / "Passkey support (likely one passkey per user)" / FAQ "passkey support are in the free tier" / closing "TOTP plus passkeys... zero-recurring-cost path" mislead free-tier readers: passkeys require Premium per Melapress's own pricing page. The in-article hedge resolves in the wrong direction. (2) "Core (7.1.4 as of November 2026)" is doubly stale: 7.1.5 superseded it Nov 18 and 7.2 shipped Dec 8.
- Missing: questions sit under "## Common questions" (5 items), not a last-H2 `## FAQ`; "What should you know about wrapping up?" follows. Retired tag `security`. Premium 10-site price in the article ($109) vs $119 on the live page is a further small drift. No dashes/curly quotes; 3 images.
- Fix needed: correct the passkey tier to Premium everywhere (passkeys section, cost tabs, FAQ answer, closing line); update the core version to 7.2 or drop the concrete version; fix the Premium 10-site price or date-stamp it; promote FAQ to last H2 with 6-8 items.

### send-emails-in-wordpress-zoho-smtp-fluentsmtp (backlog #374)
- Verdict: minor
- Priority: low
- Prior audit: partially confirmed (minor -> minor)
- Checked: Zoho Mail plans and smtp.zoho.com vs smtppro.zoho.com split per the article's sources; FluentSMTP version vs https://wordpress.org/plugins/fluent-smtp/ (2026-12-11): the changelog's latest entry shown is 2.4.5 (2026-11-04), matching the article's "v2.4.5 as of Nov 2026". The prior packet's "2.5.0 released 2026-12-07" lead was not corroborated on the wordpress.org page and is corrected here.
- Wrong/outdated: none load-bearing found; the FluentSMTP version claim still matches the live plugin page at check date.
- Missing: FAQ is last but has 5 items (add 1); (2026) in both title and meta_title of an evergreen setup guide; only 1 inline image (FluentSMTP settings) for a multi-screen SMTP/DNS walkthrough; no testedOn. Title 55, meta_title 50, description 158 chars; no dashes/curly quotes.
- Fix needed: drop (2026) from title/meta; add 1 FAQ item; add a Zoho app-password/DNS screenshot; add testedOn.

### speed-up-wordpress-with-cloudflare-varnish-and-redis (backlog #375)
- Verdict: minor
- Priority: low
- Prior audit: confirmed (minor -> minor)
- Checked: CloudPanel technology stack vs https://www.cloudpanel.io/docs/v2/technology-stack/ (2026-12-11): NGINX 1.30 HTTP/3+PageSpeed, Varnish 7.7 + Redis 8 on Ubuntu 26.04/Debian 13: article matches, as does current CloudPanel v2.5.4 vs https://cloudpanel.io/docs/v2/changelog/ (2026-12-11). Cloudflare APO $5/mo Free-plan pricing was not re-fetched in this pass: unverified (prior packet corroborated it). The "don't install both APO and Super Page Cache" warning is consistent with Cloudflare/plugin docs.
- Wrong/outdated: none found.
- Missing: FAQ is last but has only 4 items (add 2); no testedOn block (CloudPanel/PHP/WordPress versions + date); retired tag `cloudflare`. Title 53, meta_title 60, description 157 chars; no dashes/curly quotes; visuals adequate (imported Picture components beyond the markdown count).
- Fix needed: add 2 FAQ items (purge failures, WooCommerce exclusions already in the body can become FAQs); add a testedOn line; fix the retired tag.

15 of 15 posts checked; missing: none
