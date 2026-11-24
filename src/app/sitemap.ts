import type { MetadataRoute } from "next";
import { themaLesen, themenSlugs } from "@/lib/themen";

// Statischer Export: wird beim Build als /sitemap.xml geschrieben.
export const dynamic = "force-static";

const BASIS = "https://roadmapforyourfuture.de";

export default function sitemap(): MetadataRoute.Sitemap {
  const themen = themenSlugs().map((slug) => ({
    url: `${BASIS}/${slug}/`,
    lastModified: themaLesen(slug).stand,
  }));
  // /danke/ und /bestaetigt/ sind noindex und fehlen hier bewusst.
  return [
    { url: `${BASIS}/` },
    ...themen,
    { url: `${BASIS}/impressum/` },
    { url: `${BASIS}/datenschutz/` },
  ];
}
