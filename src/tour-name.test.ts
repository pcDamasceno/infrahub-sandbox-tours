import { expect, test } from "vitest";

import { tourNameFromHost } from "./tour-name";

const tours = ["demo-sp", "portal-demo-sp"];

test("finds the demo after the service name", () => {
  expect(tourNameFromHost("infrahub-demo-sp.opsmill.app", tours)).toBe("demo-sp");
});

test("prefers the portal tour on a portal host", () => {
  expect(tourNameFromHost("portal-demo-sp.opsmill.app", tours)).toBe("portal-demo-sp");
});

test("ignores case", () => {
  expect(tourNameFromHost("Infrahub-Demo-SP.opsmill.app", tours)).toBe("demo-sp");
});

test("returns nothing for a host without a tour", () => {
  expect(tourNameFromHost("localhost", tours)).toBeUndefined();
  expect(tourNameFromHost("infrahub-demo-dc.opsmill.app", tours)).toBeUndefined();
});
