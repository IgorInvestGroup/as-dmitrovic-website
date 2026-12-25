import { defineConfig } from "vite";

export default defineConfig({
  // Relative base so the same build works at a domain root
  // (Vercel, Netlify) and in a GitHub Pages project subdirectory.
  base: "./",
  build: {
    sourcemap: false,
  },
  server: {
    host: true,
    port: 4173,
  },
  preview: {
    host: true,
    port: 4173,
  },
});
