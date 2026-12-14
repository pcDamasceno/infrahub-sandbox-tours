import { start } from "../main";
import steps from "../tours/portal-demo-sp";

start({
  name: "portal-demo-sp",
  startsAfter: '[data-testid="stSidebarNav"]',
  sections: [{ id: "tour", title: "", summary: "", steps }],
});
