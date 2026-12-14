import overview from "./images/infrahub-overview.svg?raw";
import { picture } from "./picture";
import type { TourStep } from "./tour";

/** The step that shows what Infrahub holds, which every tour of an Infrahub demo shows, so it names nothing of a demo. */
export const infrahubOverview: TourStep = {
  popover: {
    title: "What is in Infrahub",
    description: `Store the data of your network in Infrahub and turn it into configurations. A schema defines the kinds of node. Generators and resource managers create data, and transforms render it into artifacts.${picture(overview)}`,
    popoverClass: "sandbox-tour-wide",
  },
};
