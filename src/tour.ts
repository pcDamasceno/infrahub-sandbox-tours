import type { DriveStep } from "driver.js";

/** The path of a page, or a function that finds it when the visitor clicks Next or Previous. */
type Page = string | (() => string | undefined);

/** A tour step, with the page it shows, when it belongs to one page. */
export type TourStep = DriveStep & { page?: Page };

/** A part of a tour that a visitor picks from the menu of the tour. */
export type Section = { id: string; title: string; summary: string; steps: TourStep[] };

/**
 * Opens a page of the interface without reloading it, since a reload would end the tour.
 *
 * Infrahub and Streamlit follow the address on a popstate event, as they do for the back button of the browser.
 */
export function openPage(page: Page) {
  const path = typeof page === "function" ? page() : page;
  if (!path || location.pathname === path) return;
  history.pushState(null, "", path + keptQuery(location.search));
  dispatchEvent(new PopStateEvent("popstate"));
}

// Infrahub keeps the selected branch and time in the address; its other parameters, such as the filters of a list, belong to the page that set them.
const KEPT_PARAMETERS = ["branch", "at", "sandbox-tour"];

/** Returns the part of a query string that carries over to another page, with its "?", or an empty string. */
export function keptQuery(search: string): string {
  const current = new URLSearchParams(search);
  const kept = new URLSearchParams();
  for (const name of KEPT_PARAMETERS) {
    const value = current.get(name);
    if (value !== null) kept.set(name, value);
  }
  const query = kept.toString();
  return query && `?${query}`;
}

/**
 * Returns a page function that reads the path of a link on the current page once, then keeps it.
 *
 * Infrahub opens a node by its ID, which differs between deployments, so a step finds the link on the page before it.
 */
export function linkOn(selector: string, suffix = ""): () => string | undefined {
  let path: string | undefined;
  return () => {
    const href = document.querySelector(selector)?.getAttribute("href")?.split("?")[0];
    path ??= href && href + suffix;
    return path;
  };
}
