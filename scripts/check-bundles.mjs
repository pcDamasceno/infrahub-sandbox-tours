import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import test from "node:test";
import { Script } from "node:vm";

test("each app loads a standalone script with only its own steps", async () => {
  const infrahub = await readFile("dist/demo-sp/latest.js", "utf8");
  const portal = await readFile("dist/portal-demo-sp/latest.js", "utf8");
  for (const script of [infrahub, portal]) new Script(script);
  assert.match(infrahub, /authenticated-menu-trigger/);
  assert.doesNotMatch(portal, /authenticated-menu-trigger/);
  assert.match(portal, /stSidebarNav/);
  assert.doesNotMatch(infrahub, /stSidebarNav/);
});
