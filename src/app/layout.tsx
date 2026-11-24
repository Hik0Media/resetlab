import type { Metadata } from "next";
import type { ReactNode } from "react";
import Kopf from "@/components/Kopf";
import Fuss from "@/components/Fuss";
import "./globals.css";

export const metadata: Metadata = {
  metadataBase: new URL("https://roadmapforyourfuture.de"),
  title: "RESET LAB – So bleibt am Monatsende endlich was übrig",
  description:
    "Mit 1 € anfangen, nach einem Jahr 1.378 € haben. Spar-Challenges und einfache Systeme – mit kostenlosem Tracker für die 52-Wochen-Challenge.",
  icons: { icon: "/img/logo.png" },
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="de">
      <body>
        <Kopf />
        <main>{children}</main>
        <Fuss />
      </body>
    </html>
  );
}
