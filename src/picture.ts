/** Returns an `<img>` of an SVG imported with `?raw`, described for screen readers by the `<desc>` of the SVG, under a link that hides it. */
export function picture(svg: string): string {
  const desc = new DOMParser().parseFromString(svg, "image/svg+xml").querySelector("desc")?.textContent ?? "";
  const alt = desc.replaceAll("&", "&amp;").replaceAll('"', "&quot;").replaceAll("<", "&lt;");
  const img = `<img src="data:image/svg+xml,${encodeURIComponent(svg)}" alt="${alt}">`;
  return `<details class="sandbox-tour-picture" open><summary><span>Hide the picture</span><span>Show the picture</span></summary>${img}</details>`;
}
