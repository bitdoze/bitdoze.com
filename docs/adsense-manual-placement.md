# Manual Google AdSense Placements: Implementation Plan

Status: proposed, not implemented. Bitdoze has an AdSense account; the goal is ad
revenue without Auto ads, layout shift, affiliate cannibalization, or clutter on a
static Astro site.

## Rules

- Manual placements only. Keep Auto ads, anchor ads, vignettes, and in-feed units
  disabled in AdSense. Auto ads break code-heavy tutorials, inject between commands,
  and collide with `#mobile-toc` (`fixed bottom-6 right-6`).
- Maximum 2 units per article. No ads on home, listings, news, privacy, contact,
  or other static pages.
- Per-post opt-out via frontmatter (`ads: false`) so high-converting affiliate
  posts (hardware buying guides, hosting reviews/comparisons) are never cannibalized
  by low-CPC display banners.
- No sidebar ads in Phase 1 (the desktop rail is `16rem` at `xl` / `18rem` at
  `2xl`, 12px shy of `300px`). Revisit as a Phase 2 test (sticky `300x250` with a
  slight `2xl` rail bump, or `160x600`/`250x250`).
- Ads disabled by default. Empty client or slot IDs produce no script, no meta tag,
  no `<ins>` markup, and no extra JS in the build.
- Slots must not create blank space when ads are blocked or unfilled, and must
  never push requests while hidden (`availableWidth=0`).

## 1. AdSense account setup

1. Keep **Auto ads off** for `www.bitdoze.com`.
2. Create two ad units and record both slot IDs:
   - `inArticle`: prefer an **In-article** native unit
     (`data-ad-layout="in-article"`, `data-ad-format="fluid"`) or a size-capped
     responsive display unit so mobile does not receive giant 600px vertical blocks
     mid-tutorial.
   - `postEnd` (or `preFaq`): **Display -> Responsive** (height-constrained via
     CSS/format).
3. Open **Privacy & messaging**:
   - **European regulations**: publish a Google-certified consent message for the
     EEA, UK, and Switzerland. Set the privacy policy URL to
     `https://www.bitdoze.com/privacy/`. Allow accept, decline, and manage options.
   - **US state regulations**: enable if US traffic is significant.
   - Google serves these through the AdSense tag on pages that carry the tag; no
     separate CMP script is required. Check after rollout that Google's floating
     privacy revocation icon does not overlap `#mobile-toc` on mobile.
4. Add `public/ads.txt`:
   ```text
   google.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f08c47fec0942fa0
   ```
   Use `pub-` here and `ca-pub-` everywhere in config and HTML.
5. Site verification: the layout emits
   `<meta name="google-adsense-account" content="ca-pub-...">` when a client ID is
   configured.

## 2. Config, schema, and normalization

Add an empty block to `src/config/config.json`:

```json
"ads": {
  "client": "",
  "slots": {
    "inArticle": "",
    "postEnd": ""
  }
}
```

Expose it from `src/config/site.ts` with trimmed strings:

```ts
ads: {
  client: (config.ads?.client ?? "").trim(),
  slots: {
    inArticle: (config.ads?.slots?.inArticle ?? "").trim(),
    postEnd: (config.ads?.slots?.postEnd ?? "").trim(),
  },
},
```

Add an optional per-post switch to `postsCollection` in `src/content.config.ts`:

```ts
/** Set false to disable display ads on high-value affiliate/money posts. */
ads: z.boolean().optional(),
```

Treat `client` and a slot ID as an all-or-nothing switch: if either is empty (or
`post.data.ads === false`), do not render that placement or load `adsbygoogle.js`.

## 3. Placements

### 3.1 In-article (build-time Markdown plugin)

Add `inArticleAd(siteConfig.ads)` in `src/utils/markdown-plugins.mjs` and register
it in `astro.config.mjs` under `markdown.processor.hastPlugins`. It returns `false`
when the client or `inArticle` slot is empty.

Behavior:

- Only run when `ctx.fileURL.pathname` contains `/src/content/posts/`. Skip news,
  pages, and `/md/` mirrors (note: `/md/` reads raw `post.body` anyway).
- Skip the post when `ctx.data?.astro?.frontmatter?.ads === false` (Satteri
  populates `ctx.data.astro.frontmatter` for both `.md` and `.mdx`).
- Locale from path: `/src/content/posts/es/` -> `es`, `/de/` -> `de`, else `en`.
- Inspect top-level H2 headings. Exclude FAQ headings matching
  `/^(faq|preguntas frecuentes|h[aä]ufig gestellte fragen)\b/i`.
- Require at least 2 content H2 headings. Never place an ad before the first one
  (directly after the intro).
- Compute total text length of all top-level content nodes. Choose the first
  content H2 after the first whose cumulative preceding weight is at least 25% of
  the total; fall back to the second content H2.
- **Avoid double section dividers:** `src/styles/global.css` hides `h2`'s top
  border via `[data-post-body] > hr + h2:not(:first-child)`. If the node
  immediately before the target H2 (ignoring whitespace text nodes) is an `<hr>`,
  insert the ad slot **before the `<hr>`** so `hr + h2` stays intact even when ads
  are hidden.
- Emit localized label: `Advertisement` / `Publicidad` / `Anzeige`.
- Optional second-slot improvement for viewability: if a post has an FAQ H2, placing
  the second unit **before the FAQ H2** (instead of below the FAQ, where many
  DevOps readers stop after copying commands) gets much higher viewability. On long
  guides (1,800+ words / 5+ content H2s), a second in-article unit around ~60-65%
  is also a stronger performer than a post-FAQ slot. Keep `AdSlot.astro` at post
  end as the fallback when no FAQ exists.

Markup inserted before the target H2 (use HAST camelCase property keys such as
`className`, `ariaLabel`, `dataPagefindIgnore`, `dataAdClient`, `dataAdSlot`,
`dataAdLayout`, `dataAdFormat` when building the node):

```html
<aside class="ad-slot not-prose" aria-label="Advertisement" data-pagefind-ignore>
  <span class="ad-slot-label">Advertisement</span>
  <ins
    class="adsbygoogle"
    style="display:block; text-align:center;"
    data-ad-layout="in-article"
    data-ad-format="fluid"
    data-ad-client="ca-pub-..."
    data-ad-slot="..."
  ></ins>
</aside>
```

(If using a standard display unit instead of native in-article, use
`data-ad-format="horizontal"` or responsive with CSS height constraints rather than
unbounded `auto`.)

Important Satteri gotcha: `hastPlugins` entries use the visitor API
(`element: { filter: ["h2"], visit(node, ctx) }`, `ctx.insertBefore(node, adNode)`).
A `root()` hook is only valid on Shiki transformers and is silently ignored in
Satteri hast plugins. Use the parent's children and `ctx.indexOf(node)` to compare
the current H2 with the chosen target index.

Compact reference for the visitor logic:

```js
export function inArticleAd(ads) {
  const client = String(ads?.client ?? "").trim();
  const slot = String(ads?.slots?.inArticle ?? "").trim();
  if (!client || !slot) return false;

  return (ctx) => {
    const path = ctx.fileURL?.pathname ?? "";
    if (!path.includes("/src/content/posts/")) return false;
    if (ctx.data?.astro?.frontmatter?.ads === false) return false;

    const locale = path.includes("/src/content/posts/es/")
      ? "es"
      : path.includes("/src/content/posts/de/")
        ? "de"
        : "en";
    const labels = { en: "Advertisement", es: "Publicidad", de: "Anzeige" };
    let inserted = false;
    let targetIndex; // undefined = not computed, null = skip this post

    return {
      name: "bitdoze:in-article-ad",
      element: {
        filter: ["h2"],
        visit(node, visitCtx) {
          if (inserted) return;
          const parent = visitCtx.parent(node);
          if (!parent || parent.type !== "root") return;
          const children = parent.children;
          if (targetIndex === undefined) {
            const contentH2s = children.filter(
              (child) =>
                child.type === "element" &&
                child.tagName === "h2" &&
                !FAQ_HEADING.test(visitCtx.textContent(child).trim())
            );
            if (contentH2s.length < 2) { targetIndex = null; return; }
            const total = children.reduce(
              (sum, child) => sum + visitCtx.textContent(child).length,
              0
            );
            if (!total) { targetIndex = null; return; }
            const set = new Set(contentH2s);
            let target = contentH2s[1];
            let weight = 0;
            for (const child of children) {
              if (set.has(child) && child !== contentH2s[0] && weight >= total * 0.25) {
                target = child;
                break;
              }
              weight += visitCtx.textContent(child).length;
            }
            targetIndex = children.indexOf(target);
          }
          if (targetIndex === null || visitCtx.indexOf(node) !== targetIndex) return;
          inserted = true;

          // Keep `hr + h2` intact when the author placed `---` before this heading.
          let anchor = node;
          for (let i = targetIndex - 1; i >= 0; i--) {
            const prev = children[i];
            if (prev.type === "text" && prev.value.trim() === "") continue;
            if (prev.type === "element" && prev.tagName === "hr") anchor = prev;
            break;
          }
          visitCtx.insertBefore(anchor, buildAdAsideNode(client, slot, labels[locale]));
        },
      },
    };
  };
}
```

### 3.2 Post-end (component) and safe lazy-push boot

Create `src/components/ads/AdSlot.astro` with props `slot`, `locale = "en"`, and
`className = ""`. Render nothing unless both `siteConfig.ads.client` and `slot` are
set. Render the same `aside > span + ins` structure as above, using
`t(locale, "advertisement")` for the label and `data-pagefind-ignore` on the aside.

In `src/layouts/PostLayout.astro`:

- `const adsEnabled = post.data.ads !== false && Boolean(siteConfig.ads.client && (siteConfig.ads.slots.inArticle || siteConfig.ads.slots.postEnd));`
- Pass `ads={adsEnabled}` to `<Layout>`.
- Render `<AdSlot slot={siteConfig.ads.slots.postEnd} locale={locale} />` only when
  `adsEnabled` is true (either before FAQ via plugin or directly after
  `data-post-body`, before the `data-pagefind-ignore` boilerplate wrapper).
- **Do not push `{}` while `.ad-slot` is `display: none`.** If an independent
  module script calls `window.adsbygoogle.push({})` before `adsbygoogle.js`'s
  `onload` adds `html.ads-ready`, `adsbygoogle.js` drains the queue while
  `offsetWidth === 0`, throws `No slot size for availableWidth=0`, and leaves an
  empty box after `onload` fires.
- Instead, wait for the AdSense loader to finish, reveal `.ad-slot` first, and then
  push each slot lazily with `IntersectionObserver` (better viewability/RPM, no
  race condition, and below-the-fold expansion stays out of visible CLS):

```js
(() => {
  const units = [...document.querySelectorAll("ins.adsbygoogle")];
  if (units.length === 0) return;

  const pushUnit = (ins) => {
    if (ins.dataset.adPushed) return;
    ins.dataset.adPushed = "1";
    try {
      (window.adsbygoogle = window.adsbygoogle || []).push({});
    } catch {
      /* blocked or already initialized */
    }
  };

  const boot = () => {
    document.documentElement.classList.add("ads-ready");
    if (!("IntersectionObserver" in window)) {
      units.forEach(pushUnit);
      return;
    }
    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (!entry.isIntersecting) continue;
          observer.unobserve(entry.target);
          pushUnit(entry.target);
        }
      },
      { rootMargin: "300px 0px" }
    );
    units.forEach((ins) => observer.observe(ins));
  };

  const loader = document.querySelector("script[data-adsense-loader]");
  if (!loader) return;
  if (loader.dataset.loaded === "1") {
    boot();
  } else {
    window.addEventListener("bitdoze:ads-loaded", boot, { once: true });
  }
})();
```

## 4. Layout, loader, and CSS

### `src/layouts/Layout.astro`

- Add prop `ads?: boolean` (default `false`).
- Emit the verification meta tag on all pages when `siteConfig.ads.client` is set.
- Emit the AdSense loader only when `ads && siteConfig.ads.client`, so non-post
  pages and `ads: false` posts never load it:

```astro
<script
  is:inline
  async
  data-adsense-loader
  src={`https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=${siteConfig.ads.client}`}
  crossorigin="anonymous"
  onload="this.dataset.loaded='1';window.dispatchEvent(new Event('bitdoze:ads-loaded'))"
></script>
```

### `src/styles/global.css`

Frame slots cleanly in both light and dark console themes (AdSense creatives are
usually bright white, so a subtle container prevents harsh edges against `#111827`),
reserve predictable height, and hide blocked/unfilled units:

```css
.ad-slot {
  display: none;
}
html.ads-ready .ad-slot {
  display: block;
  margin: 2rem 0;
  padding: 0.75rem 1rem 1rem;
  border-top: 1px solid var(--color-border-base);
  border-bottom: 1px solid var(--color-border-base);
  background-color: var(--color-bg-muted);
  border-radius: 0.5rem;
  overflow: hidden;
}
html.ads-ready .ad-slot:has(ins.adsbygoogle[data-ad-status="unfilled"]) {
  display: none;
}
.ad-slot-label {
  display: block;
  margin-bottom: 0.5rem;
  font-family: var(--font-mono);
  font-size: 0.6875rem;
  line-height: 1.5;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--color-text-muted);
}
.ad-slot .adsbygoogle {
  min-height: 250px;
}
@media (min-width: 768px) {
  .ad-slot .adsbygoogle {
    min-height: 280px;
  }
}
```

Add `.ad-slot` to the `@media print` hide list. Because `html.ads-ready` is only
added after the loader succeeds, ad blockers leave zero gap, and because slots are
pushed lazily below the fold, expansion does not shift the active reading viewport.

## 5. Cache invalidation

`src/pages/[...slug].astro` uses a custom `cacheKey` for incremental builds. Add
`JSON.stringify(siteConfig.ads)` to the hash in `getStaticPaths` so changing pub or
slot IDs re-renders post pages. Per-post `ads: false` is already covered because
`p.data` is hashed into `siteKey`. Confirm posts re-render after editing ad IDs.

## 6. Existing copy and privacy updates

The site currently claims it uses no tracking cookies and needs no consent banner.
Those claims must change before ads go live:

- `src/content/pages/privacy.md`: update description, last-updated date, intro
  claim, analytics bullet list, and add an Advertising (Google AdSense) section
  covering Google data/cookies, EEA/UK/CH (and US state, if enabled) consent, legal
  bases, pages without ads not loading the script, and the My Ad Center link.
  Renumber following sections.
- `src/pages/es/privacy.astro` and `src/pages/de/privacy.astro`: same changes in
  Spanish and German, with updated dates.
- `src/i18n/ui.ts`: add `advertisement` label for en/es/de and update
  `noTrackingCookies` footer copy to be truthful, e.g.
  - EN: `Cookieless analytics by Plausible. Ads are served by Google on article pages.`
  - ES: `Analíticas sin cookies de Plausible. Los anuncios los sirve Google en las páginas de artículo.`
  - DE: `Cookielose Analytik von Plausible. Anzeigen werden auf Artikelseiten von Google ausgeliefert.`

Coordinate rollout: publish the AdSense consent message before or with the release
that enables ad IDs, so the privacy text, live tags, and CMP state all match.

## 7. CSP

`public/_headers` sets a `Content-Security-Policy-Report-Only` header; it reports
rather than blocks, but add the AdSense and Google CMP (Funding Choices) domains so
reports stay clean:

- `script-src`: `https://*.googlesyndication.com https://*.doubleclick.net https://*.google.com https://*.googleadservices.com https://*.gstatic.com https://*.adtrafficquality.google https://fundingchoicesmessages.google.com`
- `img-src`: same plus `https://*.googleusercontent.com`
- `frame-src`: same as script list plus existing YouTube origins
- `connect-src`: same as script list
- (Side note: `https://cloud.umami.is` loaded in `Layout.astro` is also currently
  missing from `script-src`/`connect-src` in `public/_headers`.)

## 8. Verification

Unit test (`scripts/adsense-in-article.test.mjs`) should use the real Satteri
compiler, not a fake context:

```js
import { markdownToHtml } from "satteri";
const { html } = await markdownToHtml(source, {
  hastPlugins: [inArticleAd(ads)],
  fileURL: new URL("file:///repo/src/content/posts/es/guia.mdx"),
  data: { astro: { frontmatter: {} } },
});
```

Cases to cover:

- returns `false` when client or slot is missing;
- non-post file URLs produce no `<ins class="adsbygoogle">`;
- post with `frontmatter.ads === false` produces no ad markup;
- post inserts one `.ad-slot` before the expected content H2, after the intro,
  before FAQ, with localized label and slot attributes;
- when `<hr>` (`---`) directly precedes the target H2, `.ad-slot` is inserted
  before the `<hr>` so no double border appears;
- post with only an FAQ or fewer than two content sections gets no ad.

Repo checks:

- `node --test scripts/*.test.mjs`
- `bun run lint`
- `bun run check`
- `bun run build:ci`

Dev smoke test with temporary dummy IDs (then revert to empty):

- EN and ES posts: 2 `<aside class="ad-slot` units and 2 `<ins class="adsbygoogle">`;
  in-article unit is before the chosen content H2 (or its preceding `<hr>`), not
  before intro or FAQ; labels are localized.
- A post with `ads: false`: 0 ad slots and no `adsbygoogle.js`.
- `/` and `/news/`: 0 ad slots and no `adsbygoogle.js`.
- DevTools console on an uncached load (throttle to Fast 3G): zero
  `No slot size for availableWidth=0` errors, and no CLS jump on initial viewport.
- Final build with empty ads config: 0 `<aside class="ad-slot` and 0
  `<ins class="adsbygoogle` in `dist/`.
- Live after rollout: post source has 2 slots and one AdSense loader, home has none,
  `/ads.txt` returns the expected line, EEA consent message appears before ad
  cookies, Google's privacy revocation button does not collide with `#mobile-toc`,
  and AdSense policy center is green.

## 9. Risks and gotchas

- `ca-pub-` vs `pub-` prefix in client ID vs `ads.txt`.
- Satteri `root()` hooks are a silent no-op; use `element` visitors.
- Never call `adsbygoogle.push({})` while `.ad-slot` is `display: none`; reveal
  first (`ads-ready`) after loader `onload`, then push via `IntersectionObserver`.
- Auto ads must stay off or they override the fixed placements and reintroduce
  layout shift, interstitials, and `#mobile-toc` overlap.
- Do not place an ad right after the intro or inside/around FAQ navigation; prefer
  ~25% of reading and either before the FAQ or at the end of the article.
- Adding AdSense introduces a GDPR consent popup for every EEA/UK/CH article
  visitor (the site currently has none).
- Do not add sidebar placements in Phase 1 without widening the `2xl` rail slightly
  for `300x250` (or explicitly targeting `160x600`/`250x250`).
- CSP is report-only; it will not break ads today, but incomplete directives would
  show up as console violations.

## 10. Rollout measurement and higher-RPM alternatives

Display ads on a DevOps audience face high ad-blocker rates (often 40-60%+) and
modest AdSense RPMs, so treat this as a measured experiment rather than assuming it
beats existing monetization:

- **Protect affiliate revenue first:** record a 30-day Plausible baseline for
  `affiliate_click` on your top 20-30 pages before enabling AdSense. Mark
  high-converting buying guides and hosting comparisons (`src/data/affiliate-links.json`)
  with `ads: false`, or roll AdSense out on pure informational/troubleshooting
  tutorials first.
- **Evaluate after 30 days:** compare net AdSense earnings against any drop in
  affiliate clicks and the UX cost of the EU consent banner.
- **Phase 2 placement test:** if AdSense earns enough to keep, test a sticky desktop
  right-rail unit (`2xl` rail widened slightly from `18rem` to `19rem`/`300px` for
  a `300x250`, or `160x600`) — typically less disruptive than in-article units and
  higher viewability.
- **Developer-focused ad networks:** if traffic reaches ~50k+ monthly dev pageviews,
  evaluate **EthicalAds** (or **Carbon Ads** at higher traffic). Both are
  contextual/cookieless (no GDPR consent banner), fit the Workshop Manual design,
  have lower ad-block loss on developer traffic, and carry relevant DevOps/cloud
  advertisers.
- **Higher-RPM owned levers already in the repo:**
  - Contextual VPS/tool callouts on high-traffic self-hosting guides (one VPS
    referral can equal 5,000-15,000 AdSense views, with no cookie banner or
    ad-blocker loss).
  - Direct sponsorships in the right rail or daily `/news/` digest.
  - Turning on the newsletter (`src/config/config.json` already has the `newsletter`
    config block wired, currently empty) to capture returning readers directly.
