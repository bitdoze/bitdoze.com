# Agents Guide for bitdoze.com

Date: 06 October 2025

## Design Context

Before any UI/design work, read **PRODUCT.md** (strategy: brand register, web platform, audience, positioning, principles) and **DESIGN.md** (visual system: Terminal Blue palette, all-native type (system sans headings/chrome, Georgia/ui-serif article body, ui-monospace code — zero webfonts), lift-on-intent elevation, component specs). Quick summary:

- **Register/platform:** brand (content publication) on web. Astro 7 SSG blog, EN + ES.
- **Audience:** developers & DevOps engineers arriving from search, mid-task.
- **Positioning:** "Guides that actually work" — tested, copy-paste-ready.
- **Personality:** practical, direct, trustworthy; reference feel is DigitalOcean tutorials.
- **Anti-references:** ad-cluttered tutorial farms, generic AI-blog aesthetic (purple gradients, glassmorphism, glow), corporate docs portals, Medium/Substack clones.
- **Accessibility:** WCAG AA (4.5:1 body contrast both themes, focus states, reduced motion).

## Commands

- **dev**: `bun run dev` - Start development server on localhost:4322
- **build**: `bun run build:ci` - Build for production
- **preview**: `bun run preview` - Preview production build
- **no tests**: No test scripts configured in package.json

## Architecture

- **Astro 7** blog site with MDX, RSS, sitemap generation
- **Content Collections**: posts/, authors/, pages/, about/ in src/content/
- **Config**: site.ts, menu.json, social.json in src/config/
- **Layouts**: Layout.astro (main), PostLayout.astro (blog posts)
- **Styling**: Tailwind CSS v4 with @tailwindcss/typography
- **Search**: Client-side with Pagefind
- **Assets**: Images in src/assets/, public/ for static files

## Build & Deploy (Cloudflare Pages)

- **Verify before pushing**: `bun run build:ci`, `bun run lint`, `bun run check`, `node --test scripts/*.test.mjs`.
- **Runtime**: Cloudflare builds with the Node version in `.nvmrc` (`26`, fastest in an A/B: 22 → 26 cut `astro build` 16%). Keep `NODE_VERSION` out of the Pages variables: Cloudflare's docs don't say whether it or `.nvmrc` wins when both are set.
- **Pages build cache must stay enabled** (Settings → Build → Build cache). It restores `node_modules/.astro`: the optimized-image cache (~9.9k transforms), the content-layer store and the incremental page cache. On an 8-core machine a cold build takes ~5.5 min (image encoding is about two thirds of it), a warm one ~1.5 min. Cloudflare's build machines are likely smaller (Workers Builds documents 2–4 vCPU), and builds time out at 20 minutes. The cache is purged after 7 days without a build.
- **Incremental post cache** (`experimental.incrementalBuild`): the `cacheKey` in `src/pages/[...slug].astro` hashes every published post (id, frontmatter, body), every author, the build year and that post's promo flags. Any post or author change re-renders all post pages; news-only and non-content builds reuse them. Don't narrow it back to a per-post key (`lastmod ?? date`): post pages render other posts (related cards with reading time, footer "Latest posts", hreflang twins, tag chips, series/next links), and the per-post key served stale HTML. If a post page starts reading new build-time data, add it to the key.
- **Deliberately off**: `experimental.parallelPrerender`. With 7 workers the routes phase only went 58s → 48s, peak RSS went 5.2 → 12.7 GB and it shipped 451 unreferenced original images.
- **File cap**: Pages Free allows 20,000 files per deploy (15,582 after dropping the 750px width, 17,257 before). Image `breakpoints` and the cover `widths` in PostLayout are the biggest lever; Pagefind `max_fragments` is the next.
- **Dependency updates**: install with `--minimum-release-age=604800` (7-day cooldown, CLI flag only). TypeScript stays on 6.x until typescript-eslint and @astrojs/check accept 7. After a satori bump, look at `/og-default.png`: 0.6x uses browser box sizing, which is why the root needs `boxSizing: "border-box"`.

## Code Style

- **TypeScript**: Strict mode via astro/tsconfigs/strict
- **Path aliases**: @components/_, @layouts/_, @config/_, @utils/_, @styles/_, @assets/_
- **Content schema**: Zod validation in src/content.config.ts (enforces allowed categories + tag normalization)
- **Naming**: kebab-case for files, camelCase for variables, PascalCase for components
- **Imports**: Use path aliases, group by external/internal
- **Types**: Define schema with Zod for content collections
- **Frontmatter**: Required title, description, image, authors[]; optional meta_title; **exactly one** `categories` value from the allowed list, 1–3 `tags`
- **quickAnswer** (optional): 1–2 line command/result shown as a green "Quick result" box above the article body — gives the DevOps reader the answer in 3s. Use **only** on install/config/fix guides that end in a verifiable terminal result (e.g. `quickAnswer: "docker compose up -d → all 3 containers healthy on :3000"`). Never on reviews, comparisons, or listicles — leave it unset there.
- **testedOn** (optional, ≤4 entries): environments the guide was verified on (e.g. `testedOn: ["Ubuntu 24.04", "Docker 27.3"]`) — renders as a mono "Tested on" line in the post meta. Hand-filled only, never auto-generated.
- **timeToComplete** (optional): real-world time the guide takes (e.g. `"15 min"`) — replaces reading time in the meta line when set.

## Dates & Refresh Policy

- `date:` = original publish date, restored from git history (`node scripts/restore-post-dates.mjs`). Never bump it on refresh.
- Refresh = edit `lastmod:` only. `date` staying put is what keeps `datePublished` honest.

## Content Guidelines for Bitdoze Articles

- **Focus**: Informative, practical content about devops and programming.
- **Structure**: Use clear headings, bullet points, step-by-step instructions where applicable, tables.
- **SEO**: Include relevant keywords naturally in titles and content
- **Helpful tone**: Write as an expert guide helping readers make informed decisions
- **Product reviews**: Include pros/cons, specifications, comparison tables
- **Categories / Tags**: Follow **Categories & Tags Taxonomy** below (schema will reject invalid categories).
- **Widgets**: Include in article the widgets created under widget section, don't use to much to not make the article not readable.
- **Image**: Create an SVG cover image for the mdx article following the **SVG Creation Guidelines** below, then **convert it to WebP** (see the WebP conversion step at the end of that section) and reference the `.webp` file in the frontmatter `image:` field. Store it under `src/assets/images/`. Keep it simple and nice with a short, large text (max 5 words) readable on any device, on a light 16:9 background.
  - After creating the `.svg`, run `node scripts/svg-to-webp.mjs` (or convert just that file) to render it to `.webp` via resvg + sharp, update the frontmatter to point at the `.webp`, and remove the source `.svg` once it is no longer referenced.
- **Amazon Products**: You add the amazon products with the needed details for the box: `<AmazonProduct productName="Blender Name" productDescription="Description" productFeatures={["Feature 1", "Feature 2"]} productLink="/go/<slug>/" productImage="https://example.com/image.jpg" productRating={4.5} importantConsiderations={["Note 1", "Note 2"]} pros={["Pro 1", "Pro 2"]} cons={["Con 1", "Con 2"]} />` the image is the one from Amazon; the link must be a `/go/` affiliate redirect (see "Affiliate Links" above), not a raw amazon.com URL

## Affiliate Links (`/go/` redirects)

Affiliate outbound links go through first-party redirect pages, never raw affiliate URLs in articles.

- **Product map**: `src/data/affiliate-links.json` — `"slug": { "name": "Display Name", "url": "https://amzn.to/..." }`. To add/update a product, edit the JSON only; slugs are kebab-case.
- **Pages**: `src/pages/go/[product].astro` emits `dist/go/<slug>/index.html` per JSON entry at build time. Unknown slugs 404. `/go/` (`src/pages/go/index.astro`) lists all slugs for verification.
- **Link in articles** as `/go/<slug>/` (e.g. `<Button text="Check Price" link="/go/anker-prime-tb5/" />` or markdown `[Check price](/go/anker-prime-tb5/)`).
- **Tracking**: each page fires a Plausible `affiliate_click` custom event (`props: {product: "<slug>"}`), then redirects via `location.replace` (~400ms); meta refresh + visible link are fallbacks. Redirect pages are `noindex,nofollow` and `data-pagefind-ignore` (excluded from search index automatically).
- **Compliance**: the redirect page shows the real retailer name ("Continue to Amazon") — do not mask the destination. Keep the `Affiliate Disclosure` Notice above the first affiliate link in every article that has one.
- **Not** `public/_redirects`: that file is for Cloudflare edge 301s (legacy URL moves). `/go/` must stay a page so the Plausible event can fire — an edge redirect would lose tracking.
- Existing legacy `amzn.to` links in articles can be migrated to `/go/` slugs over time; the JSON was seeded with all of them.

## Categories & Tags Taxonomy

Posts use a fixed taxonomy enforced in `src/content.config.ts`. Do not invent new categories. Prefer topic intent over deploy surface (e.g. n8n install → `self-hosting`, fish shell → `linux`, Hetzner review → `hosting`, Astro i18n → `web-development`).

### Categories (exactly one per post)

| Category | Use for |
|---|---|
| `ai` | Agents, LLMs, MCP, coding assistants, voice AI |
| `self-hosting` | Docker apps, panels (Dokploy/Coolify), Traefik, monitoring, home lab |
| `linux` | CLI, shell (fish/zsh), SSH, sysadmin |
| `web-development` | Astro, Carrd, FastHTML, frameworks, static sites |
| `wordpress` | WordPress + WooCommerce |
| `hosting` | VPS providers, CDN, CloudPanel hosting |
| `tools` | Mac/productivity apps, screenshots, SEO utilities, package managers |
| `gadgets` | Hardware reviews (monitors, docks, audio) |

Example: `categories: ["self-hosting"]`

Retired labels (do not use): `vps`, `cms`, `AI` (use `ai`), `Gadgets`, `dev-tools`, `tips`, `node`, `python`, `astro`, `woocommerce`, `security`, `cloudflare`, `blog`, `Personal`. Archives for several of these redirect in `astro.config.mjs`.

### Tags (1–3 per post)

- Lowercase kebab-case only (e.g. `fish-shell`, `openclaw`, `dokploy`).
- Prefer specific tech/product names over category echoes.
- Do not repeat the post’s category as a tag when a better specific tag exists.
- Avoid vague tags: `tutorials`, `tips`, `reviews`, `coding`, `development`, `comparison`, `free-tools`, `developer-tools`.
- Schema normalizes casing/kebab and keeps at most 3 tags.

Example: `tags: ["docker", "dokploy", "self-hosted"]`

### Bulk rewrite helper

If taxonomy drifts again, dry-run then apply with:

```bash
node scripts/restructure-taxonomy.mjs --dry-run
node scripts/restructure-taxonomy.mjs
```

## Daily News Digest (src/content/news/)

Daily AI & tech news digests live in the `news` content collection. An external AI-agent workflow researches and writes them; this documents the file contract the site expects.

### File rules

- One file per day: `src/content/news/YYYY-MM-DD.mdx` (e.g. `2026-08-20.mdx`) → published at `/news/YYYY-MM-DD/`.
- **Rolling window of 10**: only the newest 10 digests exist site-wide — when adding a new file, delete the oldest so `src/content/news/` holds at most 10 files AND append the pruned date to `scripts/expired-news.json` so its `/news/<date>/` URL keeps 301ing to `/news/` via `sync-redirects.mjs` (files past the window on disk get the same treatment automatically).
- English only. Never edit past digests except factual corrections.
- **No images** — no cover image, no inline images. Ever.
- Frontmatter (schema-enforced, see `newsCollection` in `src/content.config.ts`):

  ```yaml
  ---
  title: "AI & Tech News Digest — August 20, 2026"
  description: "One or two sentences naming the biggest story of the day (feeds cards, RSS, and SEO; keep under ~200 chars)."
  date: 2026-08-20
  draft: false   # omit or set true to hold back an unfinished digest
  ---
  ```

### Body structure (fixed six sections, in this order)

1. `## 1. AI News (Top 5)` — bold lead with date + 2-3 source links, then a fact-dense paragraph.
2. `## 2. Developer & DevOps News (Top 5)` — same item format, each with a *Why it matters:* line.
3. `## 3. Self-Hosting & Homelab (Top 4)` — GitHub project, stars/language/license, what it does and who it's for.
4. `## 4. Trending GitHub Repositories (Top 10, last 7 days)` — markdown table: `# | Repo | Stars | Lang | One-line`.
5. `## 5. Hacker News Top Stories` — numbered list with points/comments and links.
6. `## 6. Reddit Highlights (Top 5)` — subreddit, thread title, link, one-line takeaway.

### Item line format (the digest design depends on this)

Sections 1–3 and 5–6 are list items. Each item is exactly two lines: a bold-lead line, then the summary indented by 2 spaces on the NEXT line (soft continuation of the same item — NOT a blank-line-separated paragraph; the styling targets `strong:first-child` inside the item's paragraph):

```markdown
- **Item title (Aug 19)** — [Primary source](https://example.com) | [Second source](https://example2.com)
  One fact-dense paragraph summarizing what happened, with numbers. Why it matters: one line for the reader.
```

- Section headings MUST keep the pattern `## N. Title (Qualifier)` — the layout parses the number and qualifier into chips.
- Section 4 table column order is fixed: `# | Repo | Stars | Lang | One-line` (the third column is mono-styled).
- Trailing italic asides (`*Also tracked: ...*`) go directly after a section's list.

Trailing italic `*Also tracked:...*` / `*Also hot:...*` lines after a section are fine. See `src/content/news/2026-08-20.mdx` for the reference digest.

### Writing rules for the agent

- Every link must be a real URL seen in search results — never invent or reconstruct URLs.
- Bitdoze voice: practical, direct, numbers over adjectives, zero hype words.
- Prefer primary sources (official blogs, changelogs, release notes) over aggregators; link 2-3 sources per top item.
- 5-8 minute read. Cut items rather than compressing summaries into mush.
- Before pushing, `bun run build:ci` must pass (it validates the frontmatter schema and renders `/news/`).

### SEO policy

Digest pages are `index, follow` and listed in `sitemap-en.xml` — the rolling 10-digest window keeps the indexable surface bounded. Digest distribution is RSS (`/news/rss.xml`) and social. Do not add noindex back.

## Video Courses (/courses/, EN only)

Video courses are driven entirely by **`src/data/courses.json`** — no content collection. To add a video, append to a course's `lessons`; to add a course, append a course object. Routes appear on the next build.

- **Schema**: `slug` (kebab-case, unique), `title`, `description`, optional `badge`/`level`/`playlist` (YouTube playlist URL), `relatedPosts` (post slugs — linked from the overview's "Matching written guides"); each lesson: `title`, `video` (any YouTube watch/share URL — the ID is extracted), optional `slug` (else slugified title), `description`, `duration` (`"12:34"`), `relatedPosts` (post slugs — "Written guide(s)" links under the player). Unknown slugs throw at build (`resolveRelatedPosts`).
- **Routes**: `/courses/` (hub) → `/courses/<slug>/` (overview + curriculum) → `/courses/<slug>/<lesson>/` (player: chapter sidebar on desktop, slide-over drawer + Prev/Next on mobile).
- **Helpers**: `src/utils/courses.ts` (`getCourses`, `courseHref`, `lessonHref`, `getLessonNav`, `lessonOgImage`, `resolveRelatedPosts`) validates at build time — duplicate slugs or unparseable video URLs throw.
- **Progress**: `src/utils/course-progress.ts` + `data-*` hooks mark visited lessons in localStorage (checkmarks in the chapter list / "Watched" chips on the overview).
- Menu/footer entries use `locales: ["en"]` (no ES routes yet — Header + Footer both honor that filter). Lessons are in `sitemap-en.xml` and `video-sitemap.xml`; each player page gets a `VideoObject` via `YouTubeEmbed`, the overview a `Course` schema (`hasPart` LearningResources), the hub an `ItemList` of `Course` items. og:image is the lesson's `maxresdefault` (1280×720).

## SVG Creation Guidelines

Covers follow DESIGN.md's Terminal Blue palette — flat, editorial, one accent color. No glassmorphism, no glow blobs, no off-palette gradients (that is the generic AI-blog look PRODUCT.md rules out). All article SVG covers must follow these guidelines:

- **Dimensions & Ratio**: Use exactly 16:9 aspect ratio, defined via `viewBox="0 0 1200 675"`.
- **Background**: Flat light fill (`#F8FAFC` or `#F1F5F9`). Optionally overlay a hairline grid `<pattern>` (width/height `60`, stroke `#CBD5E1`, `stroke-width="1"`, `opacity="0.25"`). No radial-gradient blobs or ambient glow.
- **Typography**:
  - Keep the total word count on the image to **5 words or fewer**.
  - Use modern, clean system fonts: `font-family="system-ui, -apple-system, sans-serif"`.
  - Title in solid ink (`#0F172A`); at most **one** accent word in solid `#2563EB` (blue-600). No gradient text fills.
  - Add an uppercase category badge in a blue capsule (`#2563EB` fill, white text, or `#DBEAFE` fill with `#1D4ED8` text) above the main title.
- **Central Icon/Graphic**: A simple, single-color icon in `#2563EB` (or `#0F172A`), centered near `y = 180`. Clean paths, rounded shapes — no multi-color illustrations.
- **Decorative Elements**: Optional small dots or a hairline divider in `#CBD5E1`/`#93C5FD`. Keep it restrained — nothing glowing.

### WebP conversion (required after authoring the SVG)

Article covers are served as **WebP**, not SVG. The SVG is an authoring format only. Once the `.svg` is created:

1. Render it to WebP with the project converter: `node scripts/svg-to-webp.mjs` (batch — converts every frontmatter `image:` SVG, rewrites the frontmatter to `.webp`, and deletes SVGs no longer referenced).
   - Convert a single file instead with `npx @resvg/resvg-js` + `sharp`, rendering at `fitTo width=1920`, system fonts loaded (`/usr/share/fonts`, `defaultFontFamily: DejaVu Sans`), then `sharp(...).webp({ quality: 85 }).toFile(out)`.
2. Make sure the frontmatter `image:` points at the `.webp` (e.g. `image: "../../assets/images/26/07/my-cover.webp"`), not the `.svg`.
3. Delete the source `.svg` unless it is also embedded inline in the article body (the batch script keeps such shared SVGs automatically).

Text in the SVG must render correctly in the rasterized WebP — keep using `font-family="system-ui, -apple-system, sans-serif"` so the converter can fall back to an installed sans-serif (DejaVu/Noto).

## Available Widgets (import from @components/widgets/)

- **Accordion**: `<Accordion label="FAQ Title" group="faq" expanded="true">content</Accordion>`
- **Button**: `<Button text="Click Here" link="/url" variant="solid" color="blue" size="md" icon="arrow-right" />`
- **Notice**: `<Notice type="info|success|warning|error" title="Important">content</Notice>`
- **ListCheck**: `<ListCheck><ul><li>Checkmark item 1</li><li>Item 2</li></ul></ListCheck>`
- **YouTubeEmbed**: `<YouTubeEmbed url="https://youtube.com/embed/VIDEO_ID" label="Video Title" />` (lazy-loading facade - shows thumbnail, loads iframe on click. Supports all YouTube URL formats: youtube.com/watch?v=, youtu.be/, /embed/, /shorts/, /live/)
- **Tabs/Tab**: `<Tabs><Tab name="Tab 1">content</Tab><Tab name="Tab 2">content</Tab></Tabs>`
- **AmazonProduct**: `<AmazonProduct productName="Blender Name" productDescription="Description" productFeatures={["Feature 1", "Feature 2"]} productLink="/go/<slug>/" productImage="https://example.com/image.jpg" productRating={4.5} importantConsiderations={["Note 1", "Note 2"]} pros={["Pro 1", "Pro 2"]} cons={["Con 1", "Con 2"]} />` — link must be a `/go/` slug from `src/data/affiliate-links.json`

# Tailwind CSS v4

## Core Changes

- **CSS-first configuration**: Configuration is now done in CSS instead of JavaScript
  - Use `@theme` directive in CSS instead of `tailwind.config.js`
  - Example:

    ```css
    @import 'tailwindcss';

    @theme {
    	--font-display: 'Satoshi', 'sans-serif';
    	--breakpoint-3xl: 1920px;
    	--color-avocado-500: oklch(0.84 0.18 117.33);
    	--ease-fluid: cubic-bezier(0.3, 0, 0, 1);
    }
    ```

- Legacy `tailwind.config.js` files can still be imported using the `@config` directive:
  ```css
  @import 'tailwindcss';
  @config "../../tailwind.config.js";
  ```
- **CSS import syntax**: Use `@import "tailwindcss"` instead of `@tailwind` directives
  - Old: `@tailwind base; @tailwind components; @tailwind utilities;`
  - New: `@import "tailwindcss";`

- **Package changes**:
  - PostCSS plugin is now `@tailwindcss/postcss` (not `tailwindcss`)
  - CLI is now `@tailwindcss/cli`
  - Vite plugin is `@tailwindcss/vite`
  - No need for `postcss-import` or `autoprefixer` anymore

- **Native CSS cascade layers**: Uses real CSS `@layer` instead of Tailwind's custom implementation

## Theme Configuration

- **CSS theme variables**: All design tokens are available as CSS variables
  - Namespace format: `--category-name` (e.g., `--color-blue-500`, `--font-sans`)
  - Access in CSS: `var(--color-blue-500)`
  - Available namespaces:
    - `--color-*` : Color utilities like `bg-red-500` and `text-sky-300`
    - `--font-*` : Font family utilities like `font-sans`
    - `--text-*` : Font size utilities like `text-xl`
    - `--font-weight-*` : Font weight utilities like `font-bold`
    - `--tracking-*` : Letter spacing utilities like `tracking-wide`
    - `--leading-*` : Line height utilities like `leading-tight`
    - `--breakpoint-*` : Responsive breakpoint variants like `sm:*`
    - `--container-*` : Container query variants like `@sm:*` and size utilities like `max-w-md`
    - `--spacing-*` : Spacing and sizing utilities like `px-4` and `max-h-16`
    - `--radius-*` : Border radius utilities like `rounded-sm`
    - `--shadow-*` : Box shadow utilities like `shadow-md`
    - `--inset-shadow-*` : Inset box shadow utilities like `inset-shadow-xs`
    - `--drop-shadow-*` : Drop shadow filter utilities like `drop-shadow-md`
    - `--blur-*` : Blur filter utilities like `blur-md`
    - `--perspective-*` : Perspective utilities like `perspective-near`
    - `--aspect-*` : Aspect ratio utilities like `aspect-video`
    - `--ease-*` : Transition timing function utilities like `ease-out`
    - `--animate-*` : Animation utilities like `animate-spin`

- **Simplified theme configuration**: Many utilities no longer need theme configuration
  - Utilities like `grid-cols-12`, `z-40`, and `opacity-70` work without configuration
  - Data attributes like `data-selected:opacity-100` don't need configuration

- **Dynamic spacing scale**: Derived from a single spacing value
  - Default: `--spacing: 0.25rem`
  - Every multiple of the base value is available (e.g., `mt-21` works automatically)

- **Overriding theme namespaces**:
  - Override entire namespace: `--font-*: initial;`
  - Override entire theme: `--*: initial;`

## New Features

- **Container query support**: Built-in now, no plugin needed
  - `@container` for container context
  - `@sm:`, `@md:`, etc. for container-based breakpoints
  - `@max-md:` for max-width container queries
  - Combine with `@min-md:@max-xl:hidden` for ranges

- **3D transforms**:
  - `transform-3d` enables 3D transforms
  - `rotate-x-*`, `rotate-y-*`, `rotate-z-*` for 3D rotation
  - `scale-z-*` for z-axis scaling
  - `translate-z-*` for z-axis translation
  - `perspective-*` utilities (`perspective-near`, `perspective-distant`, etc.)
  - `perspective-origin-*` utilities
  - `backface-visible` and `backface-hidden`

- **Gradient enhancements**:
  - Linear gradient angles: `bg-linear-45` (renamed from `bg-gradient-*`)
  - Gradient interpolation: `bg-linear-to-r/oklch`, `bg-linear-to-r/srgb`
  - Conic and radial gradients: `bg-conic`, `bg-radial-[at_25%_25%]`

- **Shadow enhancements**:
  - `inset-shadow-*` and `inset-ring-*` utilities
  - Can be composed with regular `shadow-*` and `ring-*`

- **New CSS property utilities**:
  - `field-sizing-content` for auto-resizing textareas
  - `scheme-light`, `scheme-dark` for `color-scheme` property
  - `font-stretch-*` utilities for variable fonts

## New Variants

- **Composable variants**: Chain variants together
  - Example: `group-has-data-potato:opacity-100`

- **New variants**:
  - `starting` variant for `@starting-style` transitions
  - `not-*` variant for `:not()` pseudo-class
  - `inert` variant for `inert` attribute
  - `nth-*` variants (`nth-3:`, `nth-last-5:`, `nth-of-type-4:`, `nth-last-of-type-6:`)
  - `in-*` variant (like `group-*` but without adding `group` class)
  - `open` variant now supports `:popover-open`
  - `**` variant for targeting all descendants

## Custom Extensions

- **Custom utilities**: Use `@utility` directive

  ```css
  @utility tab-4 {
  	tab-size: 4;
  }
  ```

- **Custom variants**: Use `@variant` directive

  ```css
  @variant pointer-coarse (@media (pointer: coarse));
  @variant theme-midnight (&:where([data-theme="midnight"] *));
  ```

- **Plugins**: Use `@plugin` directive
  ```css
  @plugin "@tailwindcss/typography";
  ```

## Breaking Changes

- **Removed deprecated utilities**:
  - `bg-opacity-*` → Use `bg-black/50` instead
  - `text-opacity-*` → Use `text-black/50` instead
  - And others: `border-opacity-*`, `divide-opacity-*`, etc.

- **Renamed utilities**:
  - `shadow-sm` → `shadow-xs` (and `shadow` → `shadow-sm`)
  - `drop-shadow-sm` → `drop-shadow-xs` (and `drop-shadow` → `drop-shadow-sm`)
  - `blur-sm` → `blur-xs` (and `blur` → `blur-sm`)
  - `rounded-sm` → `rounded-xs` (and `rounded` → `rounded-sm`)
  - `outline-none` → `outline-hidden` (for the old behavior)

- **Default style changes**:
  - Default border color is now `currentColor` (was `gray-200`)
  - Default `ring` width is now 1px (was 3px)
  - Placeholder text now uses current color at 50% opacity (was `gray-400`)
  - Hover styles only apply on devices that support hover (`@media (hover: hover)`)

- **Syntax changes**:
  - CSS variables in arbitrary values: `bg-(--brand-color)` instead of `bg-[--brand-color]`
  - Stacked variants now apply left-to-right (not right-to-left)
  - Use CSS variables instead of `theme()` function

## Article Mechanics (shipped)

- **Frontmatter `related`** (optional, max 3): same-locale post slugs pinned to the top of "Related" in the given order. **`next`** (optional): same-locale slug for the "Next step" card; else the next position in the post's `series`, else the next Self-Hosted Journey link (EN). Unknown slugs fail the build.
- **Reading time:** 220 words/minute plus a flat 10 seconds per fenced code block; `import` lines, code fences, JSX/HTML tags, image syntax and link URLs are stripped before counting.
- **Image titles:** `![alt](src "nocaption")` renders without a caption and drops the title attribute — use for decorative scene images.
- **Validators in `bun run build`:** `validate-internal-links.mjs` (every `dist/**/*.html` anchor must resolve to a file, an index dir, or a `_redirects` source; directory links need the trailing slash), `validate-content-meta.mjs` (errors: 4-digit year in `title`/`meta_title` below the `lastmod ?? date` year, allowlist `scripts/title-year-allowlist.json`; warns: titles >65 chars, descriptions >160), `validate-news.mjs` also warns over 1,800 words and missing "Why it matters".
- **Covers:** flat SVG system (see above) for guides; photo covers are allowed for `gadgets` posts and buying guides.
- **Title-year policy:** evergreen install/setup/fix guides carry no year in the title. Reviews, pricing and roundups may keep a year, changed only together with a real re-check and a `lastmod` bump.
- **Carrd promo:** `shouldShowCarrdPromo(tags, categories)` in `src/utils/promo.ts` — renders while the build date is before 2026-12-02 and the post is tagged `carrd` or categorized `web-development`; the aside carries `data-promo-end` so cached pages self-remove after the sale (Nov 27–30).
- **BF deals promo:** `shouldShowBFDealsPromo(translationKey, carrdPromoShowing)` in `src/utils/promo.ts` + `BFDealsPromo.astro` — site-wide homelab-deals box at the end of every post until 2026-12-02 (`BF_PROMO_END`; cached pages self-remove via `data-promo-end`). Suppressed on the two BF articles (translation keys `black-friday-home-server-deals`, `carrd-black-friday-2026`) and when the Carrd promo already renders (one promo per post). Copy and article links are per locale; the three deal rows are shared and hard-coded. Every deal shown must also be listed in the EN/ES/DE deals articles. Update the rows and the `asOf` date whenever the article prices are re-verified.
- **Newsletter:** `newsletter` key in `src/config/config.json` (`action`, `email_field`, `hidden_fields`); FollowBox renders the form only when `action` is non-empty.
