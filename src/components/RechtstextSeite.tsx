import { MDXRemote } from "next-mdx-remote/rsc";
import remarkBreaks from "remark-breaks";
import remarkGfm from "remark-gfm";
import { rechtstext } from "@/lib/rechtliches";

// Impressum und Datenschutz aus content/rechtliches/*.md – Text unverändert übernehmen.
// remark-breaks: einzelne Zeilenumbrüche (z. B. Anschrift) bleiben erhalten.
export default function RechtstextSeite({ name }: { name: "impressum" | "datenschutz" }) {
  const t = rechtstext(name);
  return (
    <article className="thema">
      <div className="wrap schmal">
        <h1>{t.titel}</h1>
        <div className="text">
          <MDXRemote
            source={t.inhalt}
            options={{ mdxOptions: { remarkPlugins: [remarkGfm, remarkBreaks] } }}
          />
        </div>
      </div>
    </article>
  );
}
