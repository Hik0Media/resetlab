// Wandelt pins/png/*.png (1000x1500) in public/img/pins/*.webp um.
// Aufruf: npm run pins
import fs from "node:fs";
import path from "node:path";
import sharp from "sharp";

const quelle = path.join(process.cwd(), "pins", "png");
const ziel = path.join(process.cwd(), "public", "img", "pins");
fs.mkdirSync(ziel, { recursive: true });

for (const datei of fs.readdirSync(quelle).filter((f) => f.endsWith(".png"))) {
  const aus = path.join(ziel, datei.replace(/\.png$/, ".webp"));
  await sharp(path.join(quelle, datei)).webp({ quality: 82 }).toFile(aus);
  console.log("→", path.relative(process.cwd(), aus));
}
