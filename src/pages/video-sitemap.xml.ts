import type { APIContext } from "astro";
import { siteConfig } from "@config/site";
import { getEntryHref } from "@utils/content";
import { extractYoutubeVideoId, getYoutubeMeta, getYoutubeThumbnailSync } from "@utils/youtube";
import { getAllPublishedPosts } from "@utils/postsCache";
import { getCourses, lessonHref, lessonVideoId } from "@utils/courses";

type VideoEntry = {
  title: string;
  description: string;
  thumbnail: string;
  playerUrl: string;
  publicationDate?: string;
  durationSeconds?: number;
};

const isoDurationToSeconds = (iso: string | undefined): number | undefined => {
  if (!iso) return undefined;
  const match = iso.match(/^PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?$/i);
  if (!match) return undefined;
  const hours = Number(match[1] || 0);
  const minutes = Number(match[2] || 0);
  const seconds = Number(match[3] || 0);
  const total = hours * 3600 + minutes * 60 + seconds;
  return total > 0 ? total : undefined;
};

const isDefined = <T>(value: T | null): value is T => value !== null;

const YOUTUBE_EMBED_REGEX = /<YouTubeEmbed[\s\S]*?\/>/g;
const ATTRIBUTE_REGEX = (name: string) => new RegExp(`${name}=("|')(.*?)\\1`);

const escapeXml = (value: string): string =>
  value
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&apos;");

const buildAbsoluteUrl = (path: string, base: string | URL): string =>
  new URL(path, base).toString();

const extractVideosFromBody = (
  body: string,
  fallbackTitle: string,
  fallbackDescription: string | undefined,
  site: string | URL,
  publicationDate?: Date
): VideoEntry[] => {
  const matches = body.match(YOUTUBE_EMBED_REGEX) || [];
  return matches
    .map((block) => {
      const urlMatch = block.match(ATTRIBUTE_REGEX("url"));
      const labelMatch = block.match(ATTRIBUTE_REGEX("label"));
      const rawUrl = urlMatch?.[2];
      const label = labelMatch?.[2] || fallbackTitle;
      if (!rawUrl) return null;

      const videoId = extractYoutubeVideoId(rawUrl);
      if (!videoId || videoId === "videoseries") return null;

      const playerUrl = `https://www.youtube.com/embed/${videoId}`;
      const thumbnail = buildAbsoluteUrl(getYoutubeThumbnailSync(rawUrl), site);
      const description = fallbackDescription || label;
      // Match the on-page VideoObject: the real YouTube upload date and duration
      // from youtube-meta.json win; the post date is only a fallback.
      const meta = getYoutubeMeta(videoId);
      const uploadDate = meta.uploadDate ?? publicationDate;
      const durationSeconds = isoDurationToSeconds(meta.duration);

      return {
        title: label,
        description,
        thumbnail,
        playerUrl,
        publicationDate: uploadDate ? new Date(uploadDate).toISOString() : undefined,
        durationSeconds,
      };
    })
    .filter(isDefined);
};

export async function GET(context: APIContext) {
  const posts = await getAllPublishedPosts();
  const site = context.site || siteConfig.url;

  const urlEntries = posts
    .map((post) => {
      const body = post.body || "";
      if (!body.includes("<YouTubeEmbed")) return null;

      const videos = extractVideosFromBody(
        body,
        post.data.title,
        post.data.description,
        site,
        post.data.date
      );

      if (!videos.length) return null;

      const loc = buildAbsoluteUrl(getEntryHref(post), site);
      return { loc, videos };
    })
    .filter(Boolean) as Array<{ loc: string; videos: VideoEntry[] }>;

  // Course lesson pages each embed exactly one video — list them all.
  const courseEntries = getCourses().flatMap((course) =>
    course.lessons
      .map((lesson) => {
        const videoId = lessonVideoId(lesson);
        if (!videoId) return null;
        const meta = getYoutubeMeta(videoId);
        const uploadDate = lesson.date ?? meta.uploadDate;
        const durationSeconds = isoDurationToSeconds(meta.duration);
        const video: VideoEntry = {
          title: lesson.title,
          description: lesson.description || course.description,
          thumbnail: buildAbsoluteUrl(getYoutubeThumbnailSync(lesson.video), site),
          playerUrl: `https://www.youtube.com/embed/${videoId}`,
          publicationDate: uploadDate ? new Date(uploadDate).toISOString() : undefined,
          durationSeconds,
        };
        return {
          loc: buildAbsoluteUrl(lessonHref(course, lesson), site),
          videos: [video],
        };
      })
      .filter(isDefined)
  );

  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">
${[...urlEntries, ...courseEntries]
  .map(({ loc, videos }) => {
    const videoXml = videos
      .map((video) => {
        const extraTags = [
          video.durationSeconds !== undefined
            ? `      <video:duration>${video.durationSeconds}</video:duration>`
            : "",
          video.publicationDate
            ? `      <video:publication_date>${escapeXml(video.publicationDate)}</video:publication_date>`
            : "",
        ]
          .filter(Boolean)
          .join("\n");
        return `    <video:video>
      <video:thumbnail_loc>${escapeXml(video.thumbnail)}</video:thumbnail_loc>
      <video:title>${escapeXml(video.title)}</video:title>
      <video:description>${escapeXml(video.description)}</video:description>
      <video:player_loc allow_embed="yes">${escapeXml(video.playerUrl)}</video:player_loc>${extraTags ? `\n${extraTags}` : ""}
    </video:video>`;
      })
      .join("\n");

    return `  <url>
    <loc>${escapeXml(loc)}</loc>
${videoXml}
  </url>`;
  })
  .join("\n")}
</urlset>`;

  return new Response(xml, {
    headers: {
      "Content-Type": "application/xml; charset=utf-8",
    },
  });
}
