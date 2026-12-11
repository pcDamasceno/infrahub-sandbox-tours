import { defineConfig } from "vite";

export default defineConfig({
  build: {
    lib: {
      entry: "src/main.ts",
      formats: ["iife"],
      name: "SandboxTours",
      fileName: () => "sandbox-tours.js",
    },
  },
  server: {
    // The development script is loaded into sandbox pages and a local Infrahub, which are other origins.
    cors: { origin: [/^https:\/\/[a-z0-9-]+\.opsmill\.app$/, /^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/] },
  },
});
