import { defineConfig } from "vite";

export default defineConfig({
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
