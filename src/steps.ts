import overview from "./images/infrahub-overview.svg?raw";
import { picture } from "./picture";
import type { TourStep } from "./tour";

/** The step that shows what Infrahub holds, which every tour of an Infrahub demo shows, so it names nothing of a demo. */
export const infrahubOverview: TourStep = {
  popover: {
    title: "What is in Infrahub",
    description: `Infrahub holds the data of your network and turns it into configurations. A schema defines the types of node. Generators and resource managers create data for you, and transforms render it into artifacts.${picture(overview)}`,
    popoverClass: "sandbox-tour-wide",
  },
};
