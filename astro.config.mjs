// @ts-check
import { defineConfig, svgoOptimizer } from "astro/config";
import tailwindcss from "@tailwindcss/vite";
import mdx from "@astrojs/mdx";
import { satteri } from "@astrojs/markdown-satteri";
import icon from "astro-icon";
import {
  affiliateLinkRel,
  articleImageSizes,
  codeBlockHeader,
  imageCaptions,
  tableScrollWrapper,
  taskListLabels,
  trimTokenStyles,
} from "./src/utils/markdown-plugins.mjs";
import { redirects } from "./src/config/redirects.mjs";
import { siteConfig } from "./src/config/site.ts";
// Sitemap handled by custom sitemap-en.xml.ts, sitemap-es.xml.ts and sitemap-de.xml.ts
import path from "path";

// EventEmitter.defaultMaxListeners is raised in scripts/node-bootstrap.mjs,
// loaded via NODE_OPTIONS in the build scripts so it propagates to workers.

// https://astro.build/config
export default defineConfig({
  // Site URL — single source is src/config/site.ts (from config.json base_url)
  site: siteConfig.url,
  // Match generated paths (dist/.../index.html) and avoid /foo vs /foo/ redirect collisions.
  trailingSlash: "always",
  i18n: {
    defaultLocale: "en",
    locales: ["en", "es"],
    routing: {
      prefixDefaultLocale: false,
    },
  },
  // Single source: src/config/redirects.mjs (also generates public/_redirects
  // via scripts/sync-redirects.mjs). Only trailing-slash keys — defining both
  // "/path" and "/path/" collides in Astro 7 and becomes a hard error.
  redirects,
  // Base path (set to '/' for most sites)
  base: "/",

  // MDX extends this config, so posts get the same code headers and image captions.
  markdown: {
    processor: satteri({
      hastPlugins: [
        affiliateLinkRel,
        taskListLabels,
        tableScrollWrapper,
        articleImageSizes,
        imageCaptions,
      ],
    }),
    shikiConfig: {
      langAlias: {
        env: "dotenv",
        caddy: "nginx",
        caddyfile: "nginx",
        tmux: "shellscript",
        cron: "shellscript",
        fstab: "ini",
        gitignore: "ini",
        tcsh: "shellscript",
      },
      transformers: [trimTokenStyles(), codeBlockHeader()],
    },
  },

  experimental: {
    // Skip re-rendering pages whose cacheKey + dependency graph are unchanged.
    // Post routes return a cacheKey that hashes every post and author from getStaticPaths.
    incrementalBuild: true,
    // Optimize imported SVGs at build time (~165 SVGs ship under _astro).
    svgOptimizer: svgoOptimizer(),
  },

  build: {
    // "auto": stylesheets under Vite's assetsInlineLimit (4 KB) inline into the
    // HTML — ~10 per-component sheets of 1.6-2.6 KB each were chaining as
    // render-blocking requests. Layout.css (~22 KB) stays external + cached.
    inlineStylesheets: "auto",
  },

  // No webfonts: every role maps to a native system stack in global.css
  // (@theme --font-*). Zero font downloads, zero preloads, zero @font-face.

  // Class-scoped styles drop the ~7 MB of data-astro-cid attributes sitewide.
  scopedStyleStrategy: "class",

  // Configure Vite plugins and server settings
  vite: {
    plugins: [tailwindcss()],
    server: {
      fs: {
        allow: [
          // Allow the project root (default)
          ".",
          // Allow the src/assets directory to fix the Vite serving error
          path.resolve("./src/assets"),
        ],
      },
    },
    // Keep native sharp out of Vite's transform pipeline (fixes MissingSharp on /_image in dev)
    optimizeDeps: {
      exclude: ["sharp"],
    },
    ssr: {
      external: ["sharp", "detect-libc", "semver"],
    },
  },

  // Configure image settings for external domains
  image: {
    // Explicit sharp service (default, but makes intent clear + avoids mis-resolution)
    service: {
      entrypoint: "astro/assets/services/sharp",
    },
    // Responsive images: every <Image>/<Picture> without its own layout emits a
    // srcset on this shared breakpoint ladder (consolidates variant explosion).
    layout: "constrained",
    breakpoints: [480, 768, 1024, 1440],
    responsiveStyles: true,
    remotePatterns: [
      {
        protocol: "https",
        hostname: "i.ytimg.com",
      },
      {
        protocol: "https",
        hostname: "i3.ytimg.com",
      },
      {
        protocol: "https",
        hostname: "img.youtube.com",
      },
    ],
  },

  // Configure Astro integrations
  integrations: [mdx(), icon()],
});
