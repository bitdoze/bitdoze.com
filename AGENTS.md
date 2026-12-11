# Agents Guide for bitdoze.com

Single source of truth for every agent working in this repo. Task-specific contracts live next to their data and are listed under Read first.

## Read first

Open the document that matches the task before you start:

- **Refresh or rewrite an existing post**: `docs/to-do-update-posts.md` (the update pipeline prompt and the backlog list, which is the only pipeline state).
- **Translate a post or sync an ES/DE twin**: `translations/HANDOVER.md` (rules and the subagent prompt) and `translations/index.json` (the EN to ES map).
- **Write a news digest**: `docs/news-digest.md`.
- **Writing passes**: the repo's skills are in `.agents/skills/` (`humanizer`, `unslop-seo`, `internal-linking`, `seo-blog-images`, `intro` and the rest).

## Design Context

Before any UI/design work, read **PRODUCT.md** (strategy: brand register, web platform, audience, positioning, principles) and **DESIGN.md** (visual system: Terminal Blue palette, all-native type (system sans headings/chrome, Georgia/ui-serif article body, ui-monospace code — zero webfonts), lift-on-intent elevation, component specs). Quick summary:

- **Register/platform:** brand (content publication) on web. Astro 7 SSG blog, EN + ES, plus a partial DE set (see Translations).
- **Audience:** developers & DevOps engineers arriving from search, mid-task.
- **Positioning:** "Guides that actually work" — tested, copy-paste-ready.
- **Personality:** practical, direct, trustworthy; reference feel is DigitalOcean tutorials.
- **Anti-references:** ad-cluttered tutorial farms, generic AI-blog aesthetic (purple gradients, glassmorphism, glow), corporate docs portals, Medium/Substack clones.
- **Accessibility:** WCAG AA (4.5:1 body contrast both themes, focus states, reduced motion).

## Commands

- **dev**: `bun run dev` - Start development server on localhost:4321. When that port is taken Astro picks the next free one, so read the URL it prints. The server keeps running in the background; stop it with `bun run astro dev stop`.
- **build**: `bun run build:ci` - Build for production (every validator, the Astro build and the Pagefind index)
- **preview**: `bun run preview` - Preview production build
- **static checks**: `bun run check` (astro check), `bun run lint` (eslint), `bun run format` (prettier; content, docs and root markdown are ignored)
- **tests**: no `test` script. Run `node --test scripts/*.test.mjs`.

## Architecture

- **Astro 7** blog site with MDX, RSS, sitemap generation
- **Content Collections**: posts/, authors/, pages/, about/, news/ in src/content/ (schemas in `src/content.config.ts`)
- **Locales**: EN posts sit at the root of `src/content/posts/`, ES in `es/`, DE in `de/`, and `src/pages/[...slug].astro` renders all three from the file path. The ES and DE site chrome (blog listing, tags, categories, static pages) is mirrored by hand under `src/pages/es/` and `src/pages/de/`; UI strings are in `src/i18n/ui.ts`.
- **Config**: site.ts, menu.json, social.json, config.json, categories.ts, redirects.mjs in src/config/
- **Layouts**: Layout.astro (main), PostLayout.astro (blog posts)
- **Styling**: Tailwind CSS v4 with @tailwindcss/typography
- **Search**: Client-side with Pagefind
- **Assets**: Images in src/assets/, public/ for static files
- **Generated at build time, never edited by hand**: `public/_redirects` (from `src/config/redirects.mjs`, through `scripts/sync-redirects.mjs`) and the markdown mirrors of the posts under `/md/` and `/llms.txt`

## Build & Deploy (Cloudflare Pages)

- **Verify before pushing**. No CI exists, so nothing runs these for you: `bun run build:ci`, `bun run lint`, `bun run check`, `node --test scripts/*.test.mjs`.
- **Runtime**: Cloudflare builds with the Node version in `.nvmrc` (`26`, fastest in an A/B: 22 → 26 cut `astro build` 16%). Keep `NODE_VERSION` out of the Pages variables: Cloudflare's docs don't say whether it or `.nvmrc` wins when both are set.
- **Pages build cache must stay enabled** (Settings → Build → Build cache). It restores `node_modules/.astro`: the optimized-image cache (~9.9k transforms), the content-layer store and the incremental page cache. On an 8-core machine a cold build takes ~5.5 min (image encoding is about two thirds of it), a warm one ~1.5 min. Cloudflare's build machines are likely smaller (Workers Builds documents 2–4 vCPU), and builds time out at 20 minutes. The cache is purged after 7 days without a build.
- **Incremental post cache** (`experimental.incrementalBuild`): the `cacheKey` in `src/pages/[...slug].astro` hashes every published post (id, frontmatter, body), every author and the build year. Any post or author change re-renders all post pages; news-only and non-content builds reuse them. Don't narrow it back to a per-post key (`lastmod ?? date`): post pages render other posts (related cards with reading time, footer "Latest posts", hreflang twins, tag chips, series/next links), and the per-post key served stale HTML. If a post page starts reading new build-time data, add it to the key.
- **Deliberately off**: `experimental.parallelPrerender`. With 7 workers the routes phase only went 58s → 48s, peak RSS went 5.2 → 12.7 GB and it shipped 451 unreferenced original images.
- **File cap**: Pages Free allows 20,000 files per deploy (15,582 after dropping the 750px width, 17,257 before). Image `breakpoints` and the cover `widths` in PostLayout are the biggest lever; Pagefind `max_fragments` is the next. Each inline image adds about four files.
- **Dependency updates**: install with `--minimum-release-age=604800` (7-day cooldown, CLI flag only). TypeScript stays on 6.x until typescript-eslint and @astrojs/check accept 7. After a satori bump, look at `/og-default.png`: 0.6x uses browser box sizing, which is why the root needs `boxSizing: "border-box"`.
- **Shared checkout**: other agents may be editing this tree at the same time. To verify only your own changes, build a clean copy: `mkdir -p /tmp/x && git archive HEAD | tar -x -C /tmp/x`, copy your changed and new files in, `cp -a node_modules` (about 1 GB), then run `bun run build:ci` there. Fix errors in the files you touched and report errors in other files; do not edit someone else's in-flight work. Commit and push only when the owner asks for that batch.

## Code Style

- **TypeScript**: Strict mode via astro/tsconfigs/strict
- **Path aliases**: @components/_, @layouts/_, @config/_, @utils/_, @styles/_, @assets/_, @images/_, @i18n/_
- **Content schema**: Zod validation in src/content.config.ts (enforces allowed categories + tag normalization)
- **Naming**: kebab-case for files, camelCase for variables, PascalCase for components
- **Imports**: Use path aliases, group by external/internal

## Content Guidelines for Bitdoze Articles

### Frontmatter

The schema is `postsCollection` in `src/content.config.ts`.

| Field | Rule |
|---|---|
| `title`, `description`, `date`, `image`, `authors[]` | Required. |
| `categories` | Exactly one value from the list under Categories & Tags Taxonomy. |
| `tags` | 1 to 3. The schema normalizes them to lowercase kebab-case and fails the build on a 4th tag. |
| `meta_title` | Optional. Overrides `title` in the `<title>` tag and the social meta. Never cut it mid-word. |
| `lastmod` | Date of the last refresh, and the only date a refresh edits (see Dates & Refresh Policy). |
| `imageAlt` | Optional alt text for the cover. Defaults to `title`. |
| `canonical` | Optional, and it decides the published URL, so a typo moves the page. It must be the file's own URL (`https://www.bitdoze.com/<slug>/`, locale prefix on a twin) or the target of a redirect in `src/config/redirects.mjs`. |
| `translationKey` | The EN slug. Set on every ES and DE twin (see Translations). |
| `series` | Optional `[name, position]` (e.g. `["Agno Agents Tutorials", "1"]`). Posts of one series link to each other through SeriesNav and the series index. |
| `draft` | Optional. `true` keeps the post out of the build. |
| `related` | Optional, max 3. Same-locale post slugs pinned to the top of "Related" in the given order (a twin's slug carries its locale prefix, e.g. `es/<slug>`). Unknown slugs fail the build. |
| `next` | Optional. Same-locale slug for the "Next step" card; else the next position in the post's `series`, else the next Self-Hosted Journey link (EN). Unknown slugs fail the build. |
| `quickAnswer` | Optional. 1-2 line command/result shown as a green "Quick result" box above the article body — gives the DevOps reader the answer in 3s. Use **only** on install/config/fix guides that end in a verifiable terminal result (e.g. `quickAnswer: "docker compose up -d → all 3 containers healthy on :3000"`). Never on reviews, comparisons, or listicles — leave it unset there. |
| `testedOn` | Optional, ≤4 entries. Environments the guide was verified on (e.g. `testedOn: ["Ubuntu 24.04", "Docker 27.3"]`) — renders as a mono "Tested on" line in the post meta. Hand-filled only, never auto-generated. |
| `timeToComplete` | Optional. Real-world time the guide takes (e.g. `"15 min"`) — replaces reading time in the meta line when set. |

### Definition of done

A new post, and every refresh of an existing one, is complete only when all of this holds. The full pipeline (research, SEO spec, outline, draft, review, write back, log) is in `docs/to-do-update-posts.md`.

- A feature section built from the official docs or changelog: every feature of the current version, grouped by the job it does, with when to use it and its default setting. Settings and comparisons go in tables.
- A real screenshot for every screen the reader must find, fill or read and that can be captured; a terminal capture for output they must recognize (see Inline visuals).
- An SVG diagram, rendered to WebP, for every workflow or architecture with three or more steps or two or more interacting components.
- An FAQ as the last H2 (see FAQ).
- No tutorial stops at install: prerequisites, verify steps, failure modes, cost and ops notes. 1,500 to 2,500 words for a how-to or a review.

### Facts and voice

- **Focus**: Informative, practical content about devops and programming.
- **Structure**: Use clear headings, bullet points, step-by-step instructions where applicable, tables.
- **SEO**: Include relevant keywords naturally in titles and content
- **Helpful tone**: Write as an expert guide helping readers make informed decisions
- **Product reviews**: Include pros/cons, specifications, comparison tables
- **Proof**: every version, price, star count and command output comes from a real run or a named official source, checked on the day of the edit and dated in the text. No invented benchmarks, anecdotes or first-person experience.
- **Internal links**: only to slugs that exist (`ls src/content/posts | grep <slug>`), with anchors that say what the reader will find.

### Style hard constraints

Posts only. Digests follow their own template.

- No em dash (—), en dash (–) or curly quote in prose, headings, frontmatter text or widget props. Use a period, comma, colon or parentheses instead, and straight quotes. Code blocks and inline code keep their dashes. An empty table cell is `n/a`, not a dash.
- Final scan, which must print 0 for the file: `grep -c '—\|–\|“\|”\|‘\|’' <file>`
- Run the `humanizer` pass on every paragraph you write or rewrite (`.agents/skills/humanizer/SKILL.md`): plain facts over inflated significance, no hype words or AI vocabulary, active voice, sentence-case headings, no emojis in headings.
- Answer-engine structure (`.agents/skills/unslop-seo/SKILL.md`, run its check script before and after): the direct answer in the first 40 words, at least one H2 phrased as the reader's question followed by a one or two sentence answer before any code or table, comparisons as tables whose rows stand alone, no sentence over 30 words.
- `title` and `meta_title` in sentence case, matching each other.

### FAQ

Every post ends with an FAQ.

- It is the last H2: `## FAQ` in EN, `## Preguntas frecuentes` in ES.
- 6 to 8 questions, none repeating a heading word for word. Each answer is 2 to 4 sentences carrying a command, number or fact from the article.
- The opening tag and `</Accordion>` each sit on their own line. A closing tag at the end of the answer line fails the build with `mdx-jsx:unexpected-character`, and the build stops at the first such file, so the same defect may sit in sibling files.

```mdx
<Accordion label="Does the setup survive a reboot?" group="faq">
Yes. `docker compose up -d` recreates the three containers, and the volumes keep the data.
</Accordion>
```

## Google search quality
- Put a year in a title only when the post was tested or checked in that year. Remove the year when it is not.
- Change the updated date only after checking the content and making real changes. Never bump dates by script.
- Near the top of hands-on guides, state what was tested: tool name, version, operating system, and date.
- Mark older guides clearly when they were written for older versions. Say which version they cover.
- For multi-part searches, answer each part. Use a short comparison table near the top when the post compares tools.
- When a search has two common needs, cover both and label them. Example: best quality, and best free self-hosted option.
- Separate tested facts from opinion. Label unverified claims as unverified.
- Keep screenshots and examples dated or versioned when the interface changes often.

## SVG Creation Guidelines

Every post has a cover: author it as an SVG by the rules below, convert it to WebP (see WebP conversion), reference the `.webp` in the frontmatter `image:` field and store it under `src/assets/images/`. Keep it simple and nice with a short, large text (max 5 words) readable on any device, on a light 16:9 background. Flat SVG covers are the system for guides; photo covers are allowed for `gadgets` posts and buying guides.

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

1. Render it to WebP with the project converter: `node scripts/svg-to-webp.mjs` (batch — converts every frontmatter `image:` SVG, rewrites the frontmatter to `.webp`, and deletes SVGs no longer referenced). For a single file: `node scripts/svg-diagram-to-webp.mjs cover.svg cover.webp 1920 85`.
2. Make sure the frontmatter `image:` points at the `.webp` (e.g. `image: "../../assets/images/26/07/my-cover.webp"`), not the `.svg`.
3. Delete the source `.svg` unless it is also embedded inline in the article body (the batch script keeps such shared SVGs automatically).

Text in the SVG must render correctly in the rasterized WebP — keep using `font-family="system-ui, -apple-system, sans-serif"` so the converter can fall back to an installed sans-serif (DejaVu/Noto).

### Inline visuals (screenshots, terminal captures, diagrams)

- **Real captures only.** A screenshot shows the app running locally (Docker Compose in a throwaway project, unique ports, `docker compose down -v` afterwards), a public demo, or a public page the reader will open. A terminal picture shows commands that really ran. Never a vendor's marketing or docs image without a license note in the caption, never an invented screenshot. If the UI cannot be captured, draw an SVG mockup and call it a mockup in the alt text and the caption.
- **File rule.** 1280 px viewport, cropped to the panel the text talks about, anything personal blurred (email, domain, token, IP), WebP quality 85, saved as `<imageDir>/<slug>-<screen>.webp` (`imageDir` is the frontmatter `image:` path minus the file name). No `.svg` lands in the repo.
- **Diagrams.** Self-contained SVG: viewBox 800 to 960 px wide, `font-family="system-ui, -apple-system, sans-serif"`, labels 14 to 16 px (sub-labels 12 px minimum), flat `#F8FAFC` background, rounded boxes, arrows, one accent `#2563EB` plus ink `#0F172A`, no gradients or glow. `python3 scripts/check-svg-labels.py <file>.svg` must report 0 problems, then `node scripts/svg-diagram-to-webp.mjs <file>.svg <imageDir>/<slug>-<name>.webp 1920 85` renders it. Read the WebP back: every label legible, nothing clipped.
- **Embed.** EN: `![what the reader should look at](<imageDir>/<file>.webp)`, then a one-line italic caption. ES and DE embed the same file as `![alt](@assets/images/<dir>/<file>.webp)`.
- Old images an EN post no longer uses stay on disk: the ES and DE twins still reference them.

## Available Widgets

These eight are injected into every MDX post by `src/components/mdx-components.ts`, so a missing import does not fail the build. Import the ones you use anyway, as the existing posts do (`import Notice from "@components/widgets/Notice.astro";`). Use them sparingly: too many widgets make an article unreadable.

- **Accordion**: `<Accordion label="Question" group="faq">` with the answer between the tags (see FAQ for the shape that builds). `group` is the `name` of the underlying `<details>` element, so items with the same group open one at a time. `expanded="true"` opens an item by default.
- **Button**: `<Button text="Click Here" link="/url" variant="solid" color="blue" size="md" icon="arrow-right" />`
- **Notice**: `<Notice type="info|success|warning|error" title="Important">content</Notice>`
- **ListCheck**: `<ListCheck><ul><li>Checkmark item 1</li><li>Item 2</li></ul></ListCheck>`
- **YouTubeEmbed**: `<YouTubeEmbed url="https://youtube.com/embed/VIDEO_ID" label="Video Title" />` (lazy-loading facade - shows thumbnail, loads iframe on click. Supports all YouTube URL formats: youtube.com/watch?v=, youtu.be/, /embed/, /shorts/, /live/). The `VideoObject` upload date comes from the optional `uploadDate` prop, then `src/data/youtube-meta.json`, then the post's publish date.
- **Tabs/Tab**: `<Tabs><Tab name="Tab 1">content</Tab><Tab name="Tab 2">content</Tab></Tabs>`
- **AmazonProduct**: `<AmazonProduct productName="Blender Name" productDescription="Description" productFeatures={["Feature 1", "Feature 2"]} productLink="/go/<slug>/" productImage="https://example.com/image.jpg" productRating={4.5} importantConsiderations={["Note 1", "Note 2"]} pros={["Pro 1", "Pro 2"]} cons={["Con 1", "Con 2"]} />` with the retailer's image. `productLink` must be a `/go/` slug from `src/data/affiliate-links.json`, never a raw amazon.com URL.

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

Retired labels (do not use): `vps`, `cms`, `AI` (use `ai`), `Gadgets`, `dev-tools`, `tips`, `node`, `python`, `astro`, `woocommerce`, `security`, `cloudflare`, `blog`, `Personal`. Archives for several of these redirect in `src/config/redirects.mjs`.

### Tags (1–3 per post)

- Lowercase kebab-case only (e.g. `fish-shell`, `openclaw`, `dokploy`).
- Prefer specific tech/product names over category echoes.
- Do not repeat the post’s category as a tag when a better specific tag exists.
- Avoid vague tags: `tutorials`, `tips`, `reviews`, `coding`, `development`, `comparison`, `free-tools`, `developer-tools`.
- Schema normalizes casing/kebab; more than 3 tags fails the build instead of being cut silently.

Example: `tags: ["docker", "dokploy", "self-hosted"]`

### Bulk rewrite helper

If taxonomy drifts again, dry-run then apply with:

```bash
node scripts/restructure-taxonomy.mjs --dry-run
node scripts/restructure-taxonomy.mjs
```

## Dates & Refresh Policy

- `date:` = original publish date, restored from git history (`node scripts/restore-post-dates.mjs`). Never bump it on refresh.
- Refresh = edit `lastmod:` only. `date` staying put is what keeps `datePublished` honest.

## Affiliate Links (`/go/` redirects)

Affiliate outbound links go through first-party redirect pages, never raw affiliate URLs in articles.

- **Product map**: `src/data/affiliate-links.json` — `"slug": { "name": "Display Name", "url": "https://amzn.to/..." }`. To add/update a product, edit the JSON only; slugs are kebab-case.
- **Pages**: `src/pages/go/[product].astro` emits `dist/go/<slug>/index.html` per JSON entry at build time. Unknown slugs 404. `/go/` (`src/pages/go/index.astro`) lists all slugs for verification.
- **Link in articles** as `/go/<slug>/` (e.g. `<Button text="Check Price" link="/go/anker-prime-tb5/" />` or markdown `[Check price](/go/anker-prime-tb5/)`).
- **Tracking**: each page fires a Plausible `affiliate_click` custom event (`props: {product: "<slug>"}`), then redirects via `location.replace` (~400ms); meta refresh + visible link are fallbacks. Redirect pages are `noindex,nofollow` and `data-pagefind-ignore` (excluded from search index automatically).
- **Compliance**: the redirect page shows the real retailer name ("Continue to Amazon") — do not mask the destination. Keep the `Affiliate Disclosure` Notice above the first affiliate link in every article that has one.
- **Not** `public/_redirects`: that file is for Cloudflare edge 301s (legacy URL moves). `/go/` must stay a page so the Plausible event can fire — an edge redirect would lose tracking.
- Existing legacy `amzn.to` links in articles can be migrated to `/go/` slugs over time; the JSON was seeded with all of them.

## Article Mechanics (shipped)

- **Reading time:** 220 words/minute plus a flat 10 seconds per fenced code block; `import` lines, code fences, JSX/HTML tags, image syntax and link URLs are stripped before counting.
- **Image titles:** `![alt](src "nocaption")` renders without a caption and drops the title attribute — use for decorative scene images.
- **Title-year policy:** evergreen install/setup/fix guides carry no year in the title. Reviews, pricing and roundups may keep a year, changed only together with a real re-check and a `lastmod` bump.
- **Newsletter:** `newsletter` key in `src/config/config.json` (`action`, `email_field`, `hidden_fields`); FollowBox renders the form only when `action` is non-empty.

## Tailwind CSS v4

- Configuration is CSS-first in `src/styles/global.css`: `@theme` tokens, `@custom-variant dark`, `@plugin "@tailwindcss/typography"`. There is no `tailwind.config.js`; extend with `@utility` and `@variant` there.
- Fonts are native system stacks (`--font-sans`, `--font-serif`, `--font-mono`, `--font-display`). Never add a webfont.
- Do not remap `--color-white`, `--color-gray-900` or the numbered grays to the semantic variables. The comments in `global.css` explain how each one breaks dark mode; use the semantic utilities instead (`text-(--color-text-muted)`, `bg-(--color-bg-muted)`, `border-(--color-border-base)`).
- Renames that bite in older markup: `bg-opacity-*` is `bg-black/50`, `shadow-sm` is `shadow-xs`, `outline-none` is `outline-hidden`, `bg-[--var]` is `bg-(--var)`.

## Translations (ES, DE)

ES twins live in `src/content/posts/es/`, DE twins in `src/content/posts/de/`. Almost every EN post has an ES twin, fewer a DE twin; `translations/index.json` is the EN to ES map. The rules and the subagent prompt for a translation run are in `translations/HANDOVER.md`.

A twin is a 1:1 mirror of its English file:

- **Identity**: `translationKey: "<en-slug>"` ties it to the EN post. The file path is the slug; a frontmatter `slug:` without its `es/` prefix shadows the English twin and fails the build.
- **Frontmatter**: same `date`, `categories` and `tags`; `title`, `meta_title`, `description` and `imageAlt` translated; `lastmod` is the day of the last sync; `canonical` is `https://www.bitdoze.com/<locale>/<slug>/`; `image` is the EN path with `../../assets/` replaced by `@assets/` (a twin sits one level deeper).
- **Body**: same sections, headings, code blocks, images, widgets and FAQ. Code, commands, captured output, paths, URLs and product names stay as in English; comments inside fences stay English.
- **Links**: an internal link goes to `/<locale>/<slug>/` when the target has a twin (map `translationKey` to slug), otherwise the English path stays. `/go/` and external links are unchanged. In-article `#anchors` come from the translated heading text.
- **Language**: ES is informal `tú` with accents. DE translates the FAQ heading (existing files use `## FAQ` or `## Häufig gestellte Fragen`). German `„…“` and Spanish `«…»` become ASCII quotes.
- **After a refresh of the EN file, sync its twins**: same visuals (through the `@assets/` alias), same FAQ, `lastmod` set to the sync day. The ES and DE cells of the post's row in `docs/to-do-update-posts.md` record whether a twin is behind.

Check each pair before the build: counts of H2, H3, code fences, images, widget tags and table rows equal the EN file; the commands inside fences are the same; every version, price, port, percentage and external URL of the EN body appears in the twin; every `/<locale>/<slug>/` target exists.

## Verification

`bun run build:ci` runs the validators, the Astro build and Pagefind, and stops at the first invalid file. What the validators reject:

- `validate-internal-links.mjs`: every `dist/**/*.html` anchor must resolve to a file, an index dir, or a `_redirects` source; directory links need the trailing slash. It fails while an ES twin does not exist yet, so build after both files are written.
- `validate-content-meta.mjs`: errors on a 4-digit year in `title`/`meta_title` below the `lastmod ?? date` year (allowlist `scripts/title-year-allowlist.json`) and on `lastmod` earlier than `date`; warns on titles >65 chars and descriptions >160.
- `validate-news.mjs`: digests with import/export statements, `<script>` tags, `{ }` JSX expressions outside code fences, `javascript:`/`data:` URLs or images; warns over 1,800 words and on a missing "Why it matters".
- `validate-affiliate-links.mjs` and `validate-canonicals.mjs`: the `/go/` map and its rendered links, and each post's `canonical` (see Frontmatter).

After an agent rewrote a post, re-check it before the build. Each of these was a real defect:

- Frontmatter keeps every key it had (`image:` and `title:` have been dropped); `lastmod` is today in the line's existing format; `date` is untouched.
- Every `<YouTubeEmbed>` of the previous version is still there, with the same video ID in the EN, ES and DE files.
- `meta_title` is not cut mid-word; `title` and `meta_title` are sentence case.
- No invented first person (a sentence with ` I `, `my` or `we` that did not exist before and is not an opinion) and no editing-process leakage ("the previous revision of this article said...").
- Code samples match the current vendor docs; versions and prices carry their check date.
- `<Tag` and `</Tag>` counts match for every widget and for `<ul>`/`<li>`.
- A diff against the pre-edit copy shows no paragraph dropped by accident.

Per-article pre-check scripts (`mdx-check.mjs`, `es-pair-check.py`) live in `/tmp/bitdoze-refresh/`, outside the repo, and are gone after a reboot. They only mechanize the lists here and under Translations: when they are missing, check by hand.

## Daily News Digest (src/content/news/)

The contract is in **docs/news-digest.md**; read it before writing a digest. Summary: one English file per day (`YYYY-MM-DD.mdx`, no images ever), a fixed six-section body whose item and heading formats the layout depends on, a rolling window of 10 files (append the pruned date to `scripts/expired-news.json`), real URLs only, and `bun run build:ci` must pass.

## Video Courses (/courses/, EN only)

Video courses are driven entirely by **`src/data/courses.json`** — no content collection. To add a video, append to a course's `lessons`; to add a course, append a course object. Routes appear on the next build.

- **Schema**: `slug` (kebab-case, unique), `title`, `description`, optional `badge`/`level`/`playlist` (YouTube playlist URL), `relatedPosts` (post slugs — linked from the overview's "Matching written guides"); each lesson: `title`, `video` (any YouTube watch/share URL — the ID is extracted), optional `slug` (else slugified title), `description`, `duration` (`"12:34"`), `relatedPosts` (post slugs — "Written guide(s)" links under the player). Unknown slugs throw at build (`resolveRelatedPosts`).
- **Routes**: `/courses/` (hub) → `/courses/<slug>/` (overview + curriculum) → `/courses/<slug>/<lesson>/` (player: chapter sidebar on desktop, slide-over drawer + Prev/Next on mobile).
- **Helpers**: `src/utils/courses.ts` (`getCourses`, `courseHref`, `lessonHref`, `getLessonNav`, `lessonOgImage`, `resolveRelatedPosts`) validates at build time — duplicate slugs or unparseable video URLs throw.
- **Progress**: `src/utils/course-progress.ts` + `data-*` hooks mark visited lessons in localStorage (checkmarks in the chapter list / "Watched" chips on the overview).
- Menu/footer entries use `locales: ["en"]` (no ES routes yet — Header + Footer both honor that filter). Lessons are in `sitemap-en.xml` and `video-sitemap.xml`; each player page gets a `VideoObject` via `YouTubeEmbed`, the overview a `Course` schema (`hasPart` LearningResources), the hub an `ItemList` of `Course` items. og:image is the lesson's `maxresdefault` (1280×720).

## Scripts

| Command | When |
|---|---|
| `node scripts/svg-to-webp.mjs` | After authoring a cover SVG. `--dry-run` writes nothing, `--no-delete` keeps the SVGs. |
| `node scripts/svg-diagram-to-webp.mjs in.svg out.webp [1920] [85]` | Renders one SVG (a diagram, a mockup, a single cover) to WebP. |
| `python3 scripts/check-svg-labels.py file.svg` | Before rendering a diagram: every label must fit its box (0 problems). Needs Pillow. |
| `node scripts/build-translation-index.mjs` | After adding or renaming a post. Regenerates `translations/index.json`. |
| `bun scripts/fetch-youtube-meta.mjs` | After embedding a new video. Fills `src/data/youtube-meta.json`; YouTube rate-limits datacenter IPs, so run it from a residential connection when everything fails. |
| `bun scripts/import-youtube-csv.mjs export.csv` | Imports a YouTube Studio export of the channel's own videos into the same file. |
| `node scripts/restore-post-dates.mjs --dry-run` | Restores `date:` from git history (see Dates & Refresh Policy). |
| `node scripts/restructure-taxonomy.mjs --dry-run` | When taxonomy drifts (see Categories & Tags Taxonomy). |
| `node scripts/fix-disclosure-order.mjs --dry-run` | Moves the affiliate disclosure above the first affiliate link. |
| `sync-redirects.mjs`, `fix-redirect-html.mjs`, `validate-*.mjs` | Run inside `bun run build:ci`. No need to run them by hand. |
