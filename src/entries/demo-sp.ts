import { addKapaWidget } from "../kapa";
import { start } from "../main";
import sections, { topologyPicture } from "../tours/demo-sp";

const ready = start({
  name: "demo-sp",
  startsAfter: '[data-testid="authenticated-menu-trigger"]',
  sections,
  picture: topologyPicture,
});

if (import.meta.env.VITE_ENABLE_KAPA === "true") ready.then(addKapaWidget);
