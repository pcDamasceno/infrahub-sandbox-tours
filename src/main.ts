import { type Driver, driver, type PopoverDOM } from "driver.js";
import driverCss from "driver.js/dist/driver.css?inline";

import { addKapaWidget } from "./kapa";
import { openPage, type Section, type TourStep } from "./tour";
import { tourNameFromHost } from "./tour-name";
import demoSp, { portalLink as demoSpPortalLink, topologyPicture as demoSpTopology } from "./tours/demo-sp";
import portalDemoSp from "./tours/portal-demo-sp";
import { track } from "./track";

// A tour starts once its first element exists: Infrahub tours point at the logged-in interface, and visitors arrive on the login page.
const INFRAHUB_LOGGED_IN = '[data-testid="authenticated-menu-trigger"]';
const PORTAL_LOADED = '[data-testid="stSidebarNav"]';
// Streamlit opens the options of a select field at the end of the page, outside the field a step highlights, and a click outside it ends the tour.
const STREAMLIT_OPTIONS = '[data-testid="stSelectboxVirtualDropdown"], [data-testid="stMultiSelectDropdown"]';

const ELEMENT_WAIT_MS = 10_000;

// A portal host, such as portal-demo-sp.opsmill.app, matches its "portal-" tour before the Infrahub tour of the same demo.
// The picture of a tour in parts, such as the topology of its demo, shows beside the menu of its parts, and its intro, such as a link to the service portal of the demo, above them.
const tours: Record<string, { title: string; startsAfter: string; sections: Section[]; picture?: string; intro?: string }> = {
  "demo-sp": {
    title: "Service Provider Sandbox",
    startsAfter: INFRAHUB_LOGGED_IN,
    sections: demoSp,
    picture: demoSpTopology,
    intro: demoSpPortalLink,
  },
  "portal-demo-sp": { title: "Service Provider Sandbox", startsAfter: PORTAL_LOADED, sections: portalDemoSp },
};

// Driver.js limits popovers to 300 px, too narrow for a picture.
// Streamlit's sidebar (z-index 999991) sits above the overlay Driver.js sets inline (10000), so the overlay would not dim it.
// The banner comes first in the page, and the app below it loses its height: Infrahub fills the window with #root > .h-screen, Streamlit with stApp and with its main column.
// A Streamlit field that a step scrolls to the top stops below the header of the page, which is 60 px high, and during a tour the page gets room below its last field to scroll it there.
// The options of a Streamlit select field open below it, where the popover of its step is, so they go above the popover (1000000000).
const BANNER_HEIGHT = "40px";
const tourCss = `
${STREAMLIT_OPTIONS} { z-index: 1000000001 !important; }
.driver-popover.sandbox-tour-wide { width: min(560px, 90vw); max-width: none; }
.driver-popover.sandbox-tour-wide img { display: block; width: 100%; height: auto; margin-top: 8px; }
.driver-popover.sandbox-tour-wider { width: min(780px, 94vw); }
.driver-overlay { z-index: 999992 !important; }
.driver-popover.sandbox-tour-menu { width: min(440px, 90vw); max-width: none; }
.sandbox-tour-parts { display: grid; gap: 6px; margin-top: 12px; }
.driver-popover .sandbox-tour-parts button {
  all: unset; display: block; box-sizing: border-box; width: 100%; padding: 8px 12px; cursor: pointer;
  border: 1px solid #d5dbe3; border-radius: 8px; font-size: 13px; line-height: 1.4; color: #264d59;
}
.driver-popover .sandbox-tour-parts button:hover { border-color: #426db1; background: #ecf0f7; }
.driver-popover .sandbox-tour-parts button:focus-visible { outline: 2px solid #426db1; outline-offset: 1px; }
.driver-popover .sandbox-tour-parts b { display: block; font-size: 14px; color: #0b1828; }
.driver-popover.sandbox-tour-menu-picture { width: min(920px, 94vw); }
.sandbox-tour-menu-body {
  display: grid; grid-template-columns: minmax(0, 1.3fr) minmax(0, 1fr); gap: 16px; align-items: center; margin-top: 12px;
}
.sandbox-tour-menu-body img { display: block; width: 100%; height: auto; }
.sandbox-tour-menu-body .sandbox-tour-parts { margin-top: 0; }
@media (max-width: 760px) { .sandbox-tour-menu-body { grid-template-columns: minmax(0, 1fr); } }
.sandbox-tour-link { margin-top: 8px; font-weight: 600; }
.sandbox-tour-link a { color: #426db1; text-decoration: underline; }
.sandbox-tour-picture > summary {
  display: inline-block; margin-top: 8px; cursor: pointer; list-style: none; font-size: 12px; font-weight: 500; color: #426db1;
}
.sandbox-tour-picture > summary::-webkit-details-marker { display: none; }
.sandbox-tour-picture > summary:hover { text-decoration: underline; }
.sandbox-tour-picture > summary:focus-visible { outline: 2px solid #426db1; outline-offset: 2px; border-radius: 2px; }
.sandbox-tour-picture[open] > summary > span:last-child, .sandbox-tour-picture:not([open]) > summary > span:first-child { display: none; }
.driver-popover.sandbox-tour-wide:has(.sandbox-tour-picture:not([open])) { width: min(360px, 90vw); }
.driver-popover.sandbox-tour-menu-picture:has(.sandbox-tour-picture:not([open])) { width: min(440px, 90vw); }
.sandbox-tour-menu-body:has(> .sandbox-tour-picture:not([open])) { grid-template-columns: minmax(0, 1fr); }
.sandbox-tour-banner {
  height: ${BANNER_HEIGHT}; box-sizing: border-box;
  display: flex; align-items: center; justify-content: center; gap: 16px; padding: 0 16px;
  background: #231556; color: #fff; font: 500 14px InterVariable, Inter, system-ui, -apple-system, sans-serif;
}
.sandbox-tour-banner span { overflow: hidden; white-space: nowrap; text-overflow: ellipsis; }
.sandbox-tour-banner button {
  all: unset; flex-shrink: 0; height: 28px; padding: 0 14px; border-radius: 999px; cursor: pointer;
  background: #fff; color: #231556; font-size: 13px; font-weight: 600; line-height: 28px;
}
.sandbox-tour-banner button:hover { background: #ecf0f7; }
.sandbox-tour-banner button:focus-visible { outline: 2px solid #63cdd4; outline-offset: 2px; }
.dark .sandbox-tour-banner { background: #426db1; }
#root > .h-screen { height: calc(100vh - ${BANNER_HEIGHT}); }
[data-testid="stApp"] { top: ${BANNER_HEIGHT} !important; }
[data-testid="stAppViewContainer"] > div:has(> [data-testid="stMain"]), [data-testid="stMain"] { height: 100% !important; }
[data-testid="stMain"] [data-testid="stElementContainer"] { scroll-margin-top: 76px; }
.driver-active [data-testid="stMainBlockContainer"] { padding-bottom: 70vh !important; }
`;

addKapaWidget();

// ?sandbox-tour=<name> starts a tour on any host, even if it was already seen: used to test on a local Infrahub.
const forcedName = new URLSearchParams(location.search).get("sandbox-tour");
const name = forcedName ?? tourNameFromHost(location.hostname, Object.keys(tours));
const tour = name ? tours[name] : undefined;

if (name && tour) {
  waitFor(tour.startsAfter).then(() => {
    document.head.append(Object.assign(document.createElement("style"), { textContent: driverCss + tourCss }));
    document.body.prepend(createBanner(() => openMenu(name, tour.sections)));
    if (forcedName || !localStorage.getItem(seenKey(name))) openMenu(name, tour.sections);
  });
}

// The menu or the part on screen: opening another one ends it.
let active: Driver | undefined;

/** Shows the menu of the parts of a tour, or starts the tour when it has one part. */
function openMenu(name: string, sections: Section[]) {
  if (sections.length === 1) return run(name, sections, sections[0]);
  active?.destroy();
  const buttons = sections
    .map((section, i) => `<button type="button" data-section="${i}"><b>${section.title}</b>${section.summary}</button>`)
    .join("");
  const parts = `<div class="sandbox-tour-parts">${buttons}</div>`;
  const { title, picture, intro = "" } = tours[name] ?? {};
  const menu = driver({
    popoverClass: picture ? "sandbox-tour-menu sandbox-tour-menu-picture" : "sandbox-tour-menu",
    showButtons: ["close"],
    steps: [
      {
        popover: {
          title,
          description: `Pick a part. Each one takes a few steps, and <b>Start the tour</b>, at the top of the page, opens this list again.${intro}${picture ? `<div class="sandbox-tour-menu-body">${picture}${parts}</div>` : parts}`,
          onPopoverRender: (popover) => {
            rememberPictures(popover, menu);
            for (const button of popover.description.querySelectorAll<HTMLButtonElement>("button[data-section]")) {
              button.addEventListener("click", () => run(name, sections, sections[Number(button.dataset.section)]));
            }
          },
        },
      },
    ],
    onDestroyed: () => {
      if (active === menu) active = undefined;
      localStorage.setItem(seenKey(name), "1");
    },
  });
  active = menu;
  track(name, "tour_menu_opened");
  menu.drive();
}

function run(name: string, sections: Section[], section: Section) {
  active?.destroy();
  // The events of a tour in parts name the part.
  const part = sections.length > 1 ? { section: section.id } : {};
  const { steps } = section;
  const tour = driver({
    showProgress: true,
    steps,
    // A step can be on a page the tour has just opened, and Infrahub loads the data of a page after it opens it.
    waitForElement: ELEMENT_WAIT_MS,
    allowedElements: STREAMLIT_OPTIONS,
    onPopoverRender: (popover, { driver }) => rememberPictures(popover, driver),
    onNextClick: (_element, _step, { driver }) => show(driver, steps, (driver.getActiveIndex() ?? 0) + 1),
    onPrevClick: (_element, _step, { driver }) => show(driver, steps, (driver.getActiveIndex() ?? 0) - 1),
    onHighlighted: (_element, _step, { index }) => {
      track(name, "tour_step_viewed", { ...part, step: (index ?? 0) + 1 });
    },
    onDestroyed: (_element, _step, { reason, index }) => {
      if (active === tour) active = undefined;
      track(name, "tour_ended", { ...part, reason, step: (index ?? 0) + 1 });
      localStorage.setItem(seenKey(name), "1");
      // At the end of a part, the menu offers the other parts.
      if (reason === "done" && sections.length > 1) openMenu(name, sections);
    },
  });
  active = tour;
  track(name, "tour_started", part);
  tour.drive();
}

// Counts the moves, so that when a visitor clicks again while a page loads, only the last click moves the tour.
let moves = 0;

// Opens the page of the step before showing it, so Next and Previous move between pages.
async function show(tour: Driver, steps: TourStep[], index: number) {
  const move = ++moves;
  const step = steps[index];
  if (step?.page) openPage(step.page);
  // Driver.js looks for a missing element less and less often, so a page that loads in a second would show its step seconds later.
  if (typeof step?.element === "string") await waitFor(step.element, ELEMENT_WAIT_MS);
  if (move === moves) tour.moveTo(index);
}

// Hiding a picture hides those of the next steps too, until the visitor shows one again or closes the tab.
const PICTURES_HIDDEN_KEY = "sandbox-tour:pictures-hidden";

/** Opens or closes the pictures of a popover as the visitor last left them, and keeps the popover beside its element when they change. */
function rememberPictures(popover: PopoverDOM, tour: Driver) {
  for (const details of popover.description.querySelectorAll<HTMLDetailsElement>(".sandbox-tour-picture")) {
    details.open = sessionStorage.getItem(PICTURES_HIDDEN_KEY) !== "true";
    details.addEventListener("toggle", () => {
      sessionStorage.setItem(PICTURES_HIDDEN_KEY, String(!details.open));
      tour.refresh();
    });
  }
}

function createBanner(onClick: () => void) {
  const banner = document.createElement("div");
  banner.className = "sandbox-tour-banner";
  const text = Object.assign(document.createElement("span"), {
    textContent: "New to this sandbox? A guided tour shows its main parts in a few steps.",
  });
  const button = Object.assign(document.createElement("button"), { type: "button", textContent: "Start the tour" });
  button.addEventListener("click", onClick);
  banner.append(text, button);
  return banner;
}

function seenKey(name: string) {
  return `sandbox-tour:${name}:seen`;
}

/** Resolves once an element matches the selector, or after the timeout, when one is given. */
function waitFor(selector: string, timeout?: number): Promise<void> {
  return new Promise((resolve) => {
    const found = () => document.querySelector(selector) !== null;
    if (found()) return resolve();
    const observer = new MutationObserver(() => {
      if (!found()) return;
      observer.disconnect();
      resolve();
    });
    observer.observe(document.documentElement, { childList: true, subtree: true, attributes: true });
    if (timeout) {
      setTimeout(() => {
        observer.disconnect();
        resolve();
      }, timeout);
    }
  });
}
