declare global {
  interface Window {
    Kapa?: { open(options?: { mode?: "ai" | "search" }): void };
  }
}

const KAPA_SCRIPT_URL = "https://widget.kapa.ai/kapa-widget.bundle.js";
const INFRAHUB_LOGO_URL = "https://avatars.githubusercontent.com/u/118297816?s=200&v=4";

// The settings of the widget on docs.infrahub.app (docs/docusaurus.config.ts in infrahub-docs), with the font, dark mode and link target of the Infrahub interface.
const KAPA_ATTRIBUTES: Record<string, string> = {
  "data-website-id": "296dff8a-e375-4941-82ae-1d95f1effa44",
  "data-project-name": "Infrahub",
  "data-project-logo": INFRAHUB_LOGO_URL,
  "data-modal-title": "Infrahub AI",
  "data-modal-title-search": "Search Infrahub docs",
  "data-font-family": "InterVariable, Inter, system-ui, -apple-system, sans-serif",
  "data-color-scheme-selector": "html.dark",
  "data-project-color": "#426DB1",
  "data-anchor-color": "#426DB1",
  "data-anchor-color-dark": "#8EA7D0",
  "data-surface-color": "#FFFFFF",
  "data-surface-elevated-color": "#F9F9F9",
  "data-surface-hover-color": "#ECF0F7",
  "data-text-color": "#130D30",
  "data-text-muted-color": "#655B89",
  "data-border-color": "#E5E7EB",
  "data-surface-color-dark": "#1E2327",
  "data-surface-elevated-color-dark": "#151A1C",
  "data-surface-hover-color-dark": "#2A3035",
  "data-text-color-dark": "#E9E8EE",
  "data-text-muted-color-dark": "#A1A8B0",
  "data-border-color-dark": "#3A4045",
  "data-launcher-button-hidden": "true",
  "data-modal-border-radius": "14px",
  "data-modal-header-background-color": "#FFFFFF",
  "data-modal-header-background-color-dark": "#1E2327",
  "data-modal-header-border-bottom": "1px solid #E5E7EB",
  "data-modal-header-border-bottom-dark": "1px solid #3A4045",
  "data-modal-title-color": "#231556",
  "data-modal-title-color-dark": "#E9E8EE",
  "data-modal-title-font-weight": "600",
  "data-query-input-border-radius": "10px",
  "data-query-input-focus-border-color": "#426DB1",
  "data-query-input-focus-border-color-dark": "#8EA7D0",
  "data-submit-button-background-color": "#426DB1",
  "data-submit-button-hover-background-color": "#231556",
  "data-submit-button-hover-background-color-dark": "#557CB9",
  "data-example-question-button-hover-border-color": "#426DB1",
  "data-source-link-hover-border-color": "#426DB1",
  "data-search-mode-enabled": "true",
  "data-search-input-placeholder": "Search the documentation...",
  // A documentation page opens in a new tab, so the visitor keeps the sandbox open.
  "data-search-result-target": "_blank",
  "data-search-result-badge-background-color": "#ECF0F7",
  "data-search-result-badge-color": "#426DB1",
  "data-search-result-badge-background-color-dark": "#2A3035",
  "data-search-result-badge-color-dark": "#8EA7D0",
};

// The "Ask AI" button of docs.infrahub.app (docs/src/css/custom.css in infrahub-docs); Kapa's own button cannot be restyled into it.
const LAUNCHER_CSS = `
.kapa-launcher {
  position: fixed; right: 20px; bottom: 20px; z-index: 199;
  display: inline-flex; align-items: center; gap: 8px;
  height: 44px; padding: 0 18px 0 12px;
  border: none; border-radius: 999px;
  background-color: #231556; color: #fff;
  font-family: InterVariable, Inter, system-ui, -apple-system, sans-serif; font-size: 14px; font-weight: 600;
  cursor: pointer;
  box-shadow: 0 4px 14px rgb(19 13 48 / 0.25);
  transition: background-color 200ms, transform 200ms;
}
.kapa-launcher:hover { background-color: #426db1; transform: translateY(-1px); }
.kapa-launcher:focus-visible { outline: 2px solid #63cdd4; outline-offset: 2px; }
.kapa-launcher__logo { border-radius: 6px; }
.dark .kapa-launcher { background-color: #426db1; box-shadow: 0 4px 14px rgb(0 0 0 / 0.4); }
.dark .kapa-launcher:hover { background-color: #557cb9; }
`;

export function addKapaWidget() {
  if (document.querySelector(`script[src="${KAPA_SCRIPT_URL}"]`)) return;
  const script = document.createElement("script");
  script.src = KAPA_SCRIPT_URL;
  script.async = true;
  for (const [name, value] of Object.entries(KAPA_ATTRIBUTES)) script.setAttribute(name, value);
  // The button appears only once the widget has loaded, so it never shows when a blocker stops kapa.ai.
  script.addEventListener("load", () => {
    if (document.body) document.body.append(createLauncher());
    else document.addEventListener("DOMContentLoaded", () => document.body.append(createLauncher()));
  });
  document.head.append(script);
}

function createLauncher() {
  document.head.append(Object.assign(document.createElement("style"), { textContent: LAUNCHER_CSS }));
  const button = document.createElement("button");
  button.type = "button";
  button.className = "kapa-launcher";
  button.innerHTML = `<img class="kapa-launcher__logo" src="${INFRAHUB_LOGO_URL}" alt="" width="22" height="22"><span>Ask AI</span>`;
  button.addEventListener("click", () => window.Kapa?.open({ mode: "ai" }));
  return button;
}
