import { expect, test } from "vitest";

import { keptQuery } from "./tour";

test("keeps the branch, the time and the tour", () => {
  expect(keptQuery("?branch=service%2Fl3vpn-1&at=2026-12-11T10%3A00%3A00Z&sandbox-tour=demo-sp")).toBe(
    "?branch=service%2Fl3vpn-1&at=2026-12-11T10%3A00%3A00Z&sandbox-tour=demo-sp",
  );
});

test("drops the filters and other settings of the page", () => {
  const groupsPage = `?sandbox-tour=demo-sp&filters=${encodeURIComponent('[{"name":"group_type__value","value":"default"}]')}&sort=name`;
  expect(keptQuery(groupsPage)).toBe("?sandbox-tour=demo-sp");
});

test("returns nothing when nothing carries over", () => {
  expect(keptQuery("")).toBe("");
  expect(keptQuery("?filters=x")).toBe("");
});
