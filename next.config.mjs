/** @type {import('next').NextConfig} */
const nextConfig = {
  reactStrictMode: true,
  // Statischer Export für netcup-Webhosting (Apache + PHP, kein Node).
  // `npm run build` erzeugt out/, das 1:1 nach httpdocs/ geht.
  output: "export",
  // /notgroschen -> out/notgroschen/index.html (Apache: DirectoryIndex)
  trailingSlash: true,
  images: {
    // Ohne Node-Server gibt es keinen Image-Optimizer.
    unoptimized: true,
  },
};

export default nextConfig;
