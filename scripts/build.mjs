import { readdir, rm } from "node:fs/promises";
import { build } from "vite";

await rm("dist", { recursive: true, force: true });
for (const file of await readdir("src/entries")) {
  if (!file.endsWith(".ts")) continue;
  const id = file.slice(0, -3);
  if (!/^[a-z0-9][a-z0-9-]{0,62}$/.test(id)) throw new Error(`Invalid tour ID: ${id}`);
  await build({
    build: {
      outDir: `dist/${id}`,
      lib: { entry: `src/entries/${file}`, formats: ["iife"], name: "SandboxTours", fileName: () => "latest.js" },
    },
  });
}
