import { start } from "../main";
import sections, { topologyPicture } from "../tours/demo-sp";

start({
  name: "demo-sp",
  startsAfter: '[data-testid="authenticated-menu-trigger"]',
  sections,
  picture: topologyPicture,
});
