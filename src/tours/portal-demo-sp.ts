import l3vpnFormResult from "../images/l3vpn-form-result.svg?raw";
import l3vpnFormRouting from "../images/l3vpn-form-routing.svg?raw";
import l3vpnFormSites from "../images/l3vpn-form-sites.svg?raw";
import l3vpnFormSubnet from "../images/l3vpn-form-subnet.svg?raw";
import peFormResult from "../images/pe-form-result.svg?raw";
import peFormRouter from "../images/pe-form-router.svg?raw";
import peFormUplinks from "../images/pe-form-uplinks.svg?raw";
import serviceRequest from "../images/service-request.svg?raw";
import { picture } from "../picture";
import type { Section } from "../tour";

// The service portal is a Streamlit app: its elements carry Streamlit's own data-testid attributes.
// Every form has the same data-testid, so a step finds a form by the key class Streamlit gives its submit button.
const L3VPN_SUBMIT = ".st-key-FormSubmitter-create_l3vpn-Create-L3VPN";
const ADD_PE_SUBMIT = ".st-key-FormSubmitter-add_pe-Add-PE";
const L3VPN_FORM = `[data-testid="stForm"]:has(${L3VPN_SUBMIT})`;
const ADD_PE_FORM = `[data-testid="stForm"]:has(${ADD_PE_SUBMIT})`;
// Streamlit gives a field a key class only when the portal names a key, as it does for the fields of each site, so the other fields are found by their label.
const field = (scope: string, label: string) => `${scope} [data-testid="stElementContainer"]:has([aria-label="${label}"])`;
const firstSite = (key: string) => `${L3VPN_FORM} .st-key-${key}_0`;
const WIDE = "sandbox-tour-wide";
// A popover with a picture is taller than the space above or below a field in the middle of the window, so the field scrolls to the top and the popover opens below it.
const fieldAtTop = (element?: Element) => element?.scrollIntoView({ block: "start" });

const portal: Section = {
  id: "portal",
  title: "The portal",
  summary: "Its forms, and the services of each branch.",
  steps: [
    {
      popover: {
        title: "Welcome to the service portal",
        description: `In this portal you request customer services on the MPLS backbone of the service provider sandbox. Each request opens a branch and a proposed change in Infrahub, where you review it before it is merged.${picture(serviceRequest)}`,
        popoverClass: WIDE,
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
  ],
};

const l3vpn: Section = {
  id: "l3vpn",
  title: "Request an L3VPN",
  summary: "Fill in Create L3VPN field by field, and view what each field adds to the backbone.",
  steps: [
    {
      element: '[data-testid="stSidebarNav"] a[href$="/Create_L3VPN"]',
      popover: {
        title: "Request an L3VPN",
        description:
          "An L3VPN connects two to four sites of a customer across the backbone. Next opens the form: fill in each field as the tour reaches it.",
        side: "right",
      },
    },
    {
      page: "/Create_L3VPN",
      element: field(L3VPN_FORM, "Name"),
      popover: {
        title: "Name the L3VPN",
        description:
          "Type a name, such as acme-prod. The VRF of the L3VPN takes this name, and the portal creates the IPAM namespace vrf-acme-prod for the subnets of its sites. The description below is optional.",
      },
    },
    {
      page: "/Create_L3VPN",
      element: field(L3VPN_FORM, "Tenant"),
      popover: {
        title: "Tenant",
        description: "Choose the tenant the L3VPN is for: in this sandbox, a division of the bank, such as markets-trading.",
      },
    },
    {
      page: "/Create_L3VPN",
      element: field(L3VPN_FORM, "Address family"),
      popover: {
        title: "Address family",
        description: "Choose ipv4, or ipv4_ipv6 for an L3VPN that also carries IPv6.",
      },
    },
    {
      page: "/Create_L3VPN",
      element: firstSite("sname"),
      popover: {
        title: "Site 1",
        description:
          "Name the first site, such as acme-lon. The form opens with two sites, the fewest an L3VPN can have, and the next steps fill in the first one.",
      },
    },
    {
      page: "/Create_L3VPN",
      element: firstSite("pe"),
      onHighlightStarted: fieldAtTop,
      popover: {
        title: "The PE router of the site",
        description: `Choose the PE router the site connects to, such as pe-01 in London. Each site needs a PE router of its own.${picture(l3vpnFormSites)}`,
        side: "bottom",
        popoverClass: WIDE,
      },
    },
    {
      page: "/Create_L3VPN",
      element: firstSite("sub"),
      onHighlightStarted: fieldAtTop,
      popover: {
        title: "Customer subnet",
        description: `Type the subnet of the LAN of the site, such as 192.168.10.0/24.${picture(l3vpnFormSubnet)}`,
        side: "bottom",
        popoverClass: WIDE,
      },
    },
    {
      page: "/Create_L3VPN",
      element: firstSite("proto"),
      onHighlightStarted: fieldAtTop,
      popover: {
        title: "PE-CE routing",
        description: `Choose how the PE router and the router of the site exchange routes: eBGP, static routes that you list, or connected.${picture(l3vpnFormRouting)}`,
        side: "bottom",
        popoverClass: WIDE,
      },
    },
    {
      page: "/Create_L3VPN",
      element: firstSite("asn"),
      popover: {
        title: "BGP peer ASN",
        description:
          "For eBGP, leave 0 to have the L3VPN Generator take the customer AS from customer_asn_pool, or enter the AS the customer already uses. Then fill in site 2 the same way, on another PE router, such as pe-08 in Zurich.",
      },
    },
    {
      page: "/Create_L3VPN",
      element: `${L3VPN_SUBMIT} button`,
      onHighlightStarted: fieldAtTop,
      popover: {
        title: "Create the L3VPN",
        description: `Create L3VPN opens a branch with the L3VPN and its sites, and the L3VPN Generator builds the service on it. The portal then links to the proposed change: review and merge it in Infrahub.${picture(l3vpnFormResult)}`,
        side: "bottom",
        popoverClass: WIDE,
      },
    },
  ],
};

const addPe: Section = {
  id: "add-pe",
  title: "Add a PE router",
  summary: "Fill in Add PE field by field, and view the new router join the backbone.",
  steps: [
    {
      element: '[data-testid="stSidebarNav"] a[href$="/Add_PE"]',
      popover: {
        title: "Add a PE router",
        description: "Add PE adds a router to the backbone. Next opens the form: fill in each field as the tour reaches it.",
        side: "right",
      },
    },
    {
      page: "/Add_PE",
      element: field('[data-testid="stMain"]', "Backbone"),
      popover: {
        title: "Backbone",
        description:
          "Choose the backbone of the new router: this sandbox has one, mpls-backbone-1. The list of uplinks, below, offers its PE routers.",
      },
    },
    {
      page: "/Add_PE",
      element: field(ADD_PE_FORM, "Name"),
      onHighlightStarted: fieldAtTop,
      popover: {
        title: "Name the router",
        description: `Type a name that no device has yet, in lowercase letters, digits and hyphens, such as pe-09. The description below is optional.${picture(peFormRouter)}`,
        side: "bottom",
        popoverClass: WIDE,
      },
    },
    {
      page: "/Add_PE",
      element: field(ADD_PE_FORM, "Site"),
      popover: {
        title: "Site",
        description: "Choose the site of the router, such as Dublin.",
      },
    },
    {
      page: "/Add_PE",
      element: field(ADD_PE_FORM, "Platform"),
      popover: {
        title: "Platform",
        description:
          "Choose the operating system of the router. Each choice says whether the lab has an image to boot it.",
      },
    },
    {
      page: "/Add_PE",
      element: field(ADD_PE_FORM, "Device type"),
      popover: {
        title: "Device type",
        description: "Choose the model of the router, one that runs the platform you chose, such as 7280R3 for arista_eos.",
      },
    },
    {
      page: "/Add_PE",
      element: field(ADD_PE_FORM, "Existing PEs to link to (at least two)"),
      onHighlightStarted: fieldAtTop,
      popover: {
        title: "Uplinks",
        description: `Pick two to four PE routers of the backbone to link the new router to, such as pe-07 and pe-08.${picture(peFormUplinks)}`,
        side: "bottom",
        popoverClass: WIDE,
      },
    },
    {
      page: "/Add_PE",
      element: `${ADD_PE_SUBMIT} button`,
      onHighlightStarted: fieldAtTop,
      popover: {
        title: "Add the router",
        description: `Add PE opens a branch with an onboarding request, and the PE Generator builds the router on it. The portal then links to the proposed change: review and merge it in Infrahub.${picture(peFormResult)}`,
        side: "bottom",
        popoverClass: WIDE,
      },
    },
  ],
};

export default [portal, l3vpn, addPe];
