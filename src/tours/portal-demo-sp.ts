import addPeRequest from "../images/add-pe-request.svg?raw";
import l3vpnRequest from "../images/l3vpn-request.svg?raw";
import serviceRequest from "../images/service-request.svg?raw";
import type { TourStep } from "../tour";
import { picture } from "../picture";

// The service portal is a Streamlit app: its elements carry Streamlit's own data-testid attributes.
// Every form has the same data-testid, so a step finds a form by the key class Streamlit gives its submit button.
const L3VPN_SUBMIT = ".st-key-FormSubmitter-create_l3vpn-Create-L3VPN";
const ADD_PE_SUBMIT = ".st-key-FormSubmitter-add_pe-Add-PE";

const steps: TourStep[] = [
  {
    popover: {
      title: "Welcome to the service portal",
      description: `In this portal you request customer services on the MPLS backbone of the service provider sandbox. Each request opens a branch and a proposed change in Infrahub, where you review it before it is merged.${picture(serviceRequest)}`,
      popoverClass: "sandbox-tour-wide",
    },
  },
  {
    element: '[data-testid="stSidebarNav"]',
    popover: {
      title: "Forms",
      description:
        "Create L3VPN and Create SD-WAN request a customer service. Add PE adds a PE router to the backbone. Batfish Check validates the configuration of the backbone.",
      side: "right",
    },
  },
  {
    page: "/",
    element: '[data-testid="stMain"] [data-testid="stSelectbox"]',
    popover: {
      title: "Branch",
      description:
        "The dashboard lists the services of the branch you select. A new service is on its own branch until its proposed change is merged into main.",
    },
  },
  {
    page: "/",
    element: '[data-testid="stMain"] [data-testid="stDataFrame"]',
    popover: {
      title: "L3VPN services",
      description: "Each L3VPN, with its tenant, VPN ID, route distinguisher, number of sites and status.",
      side: "top",
    },
  },
  {
    element: '[data-testid="stSidebarNav"] a[href$="/Create_L3VPN"]',
    popover: {
      title: "Request an L3VPN",
      description: "Request an L3VPN that connects two to four customer sites. Next opens the form.",
      side: "right",
    },
  },
  {
    page: "/Create_L3VPN",
    element: `[data-testid="stForm"]:has(${L3VPN_SUBMIT})`,
    popover: {
      title: "Describe the service",
      description:
        "Name the L3VPN and choose its tenant. For each site, choose the PE router it connects to, the customer subnet and the routing between the PE router and the customer router.",
      side: "left",
    },
  },
  {
    page: "/Create_L3VPN",
    element: `${L3VPN_SUBMIT} button`,
    popover: {
      title: "Submit the request",
      description: `The portal opens a branch with the L3VPN and its sites, and the L3VPN Generator creates the network data on it. The portal then opens a proposed change and links to it: review and merge it in Infrahub. Next opens Add PE.${picture(l3vpnRequest)}`,
      popoverClass: "sandbox-tour-wide",
    },
  },
  {
    page: "/Add_PE",
    element: `${ADD_PE_SUBMIT} button`,
    popover: {
      title: "Add a PE router",
      description: `Add PE adds a router to the backbone. Choose its name, site, platform and device type, and two to four existing PE routers to link it to. The request opens a branch and a proposed change in the same way.${picture(addPeRequest)}`,
      popoverClass: "sandbox-tour-wide",
    },
  },
];

export default steps;
