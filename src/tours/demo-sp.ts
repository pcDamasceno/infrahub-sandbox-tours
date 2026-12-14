import addPeRequest from "../images/add-pe-request.svg?raw";
import artifactGroups from "../images/artifact-groups.svg?raw";
import backboneModel from "../images/backbone-model.svg?raw";
import branches from "../images/branches.svg?raw";
import configExample from "../images/config-example.svg?raw";
import configPipeline from "../images/config-pipeline.svg?raw";
// The picture of the documentation in infrahub-sandbox-pipelines, with the service portal above it; bundled because the documentation serves its picture under a name that changes with its content.
import topology from "../images/demo-sp.svg?raw";
import generatorDefinition from "../images/generator-definition.svg?raw";
import generatorFlow from "../images/generator-flow.svg?raw";
import intentLevels from "../images/intent-levels.svg?raw";
import l3vpnRequest from "../images/l3vpn-request.svg?raw";
import menuSchema from "../images/menu-schema.svg?raw";
import resourceManager from "../images/resource-manager.svg?raw";
import tradingFloorVpn from "../images/l3vpn-trading-floor.svg?raw";
import serviceRequest from "../images/service-request.svg?raw";
import topoAs from "../images/topo-as.svg?raw";
import topoBackbone from "../images/topo-backbone.svg?raw";
import topoIpam from "../images/topo-ipam.svg?raw";
import topoIsis from "../images/topo-isis.svg?raw";
import topoLdp from "../images/topo-ldp.svg?raw";
import topoMpbgp from "../images/topo-mpbgp.svg?raw";
import topoPools from "../images/topo-pools.svg?raw";
import topoSessions from "../images/topo-sessions.svg?raw";
import triggerRules from "../images/trigger-rules.svg?raw";
import { picture } from "../picture";
import { infrahubOverview } from "../steps";
import { linkOn, type Section, type TourStep } from "../tour";

const PORTAL_URL = "https://portal-demo-sp.opsmill.app";
const REPOSITORY_URL = "https://github.com/opsmill/infrahub-demo-sp";
const WIDE = "sandbox-tour-wide";
const WIDER = "sandbox-tour-wide sandbox-tour-wider";
const inRepository = (path: string, label: string) =>
  `<a href="${REPOSITORY_URL}/blob/main/${path}" target="_blank" rel="noopener">${label}</a>`;

export const topologyPicture = picture(topology);
export const portalLink = `<div class="sandbox-tour-link">Service portal: <a href="${PORTAL_URL}" target="_blank" rel="noopener">${new URL(PORTAL_URL).host}</a></div>`;

// Every list page of Infrahub reuses the same elements, so the selector finds the page of a kind by the link to its schema.
const onListOf = (kind: string, testid = "object-items") =>
  `body:has([data-testid="object-header"] a[href="/schema?kind=${kind}"]) [data-testid="${testid}"]`;
const listOf = (kind: string) => ({ page: `/objects/${kind}`, element: onListOf(kind) });
// A row of an Infrahub list has no box of its own (display: contents), so a step highlights its first cell, which holds the link to the node.
const rowOf = (name: string) =>
  `[data-testid="data-table-row"]:has([data-testid="actions-cell-${name}"]) [data-testid="identifier-cell"]`;
// The SDK names the group of a Generator run after the Generator and the MD5 of its parameters, here the name of the L3VPN, so every sandbox has the same name.
const L3VPN_GROUP = "generate_l3vpn-1656b0efd79f836df69ce5232ce9eed6";
const groupLink = (name: string) => `${rowOf(name)} a[href^="/objects/CoreGeneratorGroup/"]`;
// The members tab of a group has no test ID of its own: its table is the innermost panel that holds a Kind column.
const GROUP_MEMBERS =
  'body:has([data-testid="object-details-tabs"]) .rounded-2xl:has([data-testid="kind-header-cell"]):not(:has(.rounded-2xl))';

const welcome: TourStep = {
  popover: {
    title: "Welcome to the service provider sandbox",
    description: `Explore an MPLS backbone of eight PE routers and the L3VPN and SD-WAN services of its customers. Request a service in the <a href="${PORTAL_URL}" target="_blank" rel="noopener">service portal</a>, then review here what the request created before you merge it.${portalLink}${topologyPicture}`,
    popoverClass: WIDE,
  },
};

const basics: TourStep[] = [
  welcome,
  infrahubOverview,
  {
    popover: {
      title: "Three levels of intent",
      description: `You request a service, a Generator turns it into network data, such as VRFs, addresses and BGP sessions, and a transform renders that data into the configuration of each router.${picture(intentLevels)}`,
      popoverClass: WIDE,
    },
  },
  {
    element: '[data-testid="sidebar"]',
    popover: {
      title: "Menu",
      description: `Each item of this menu lists the nodes of one kind, such as L3 VPNs. You define each kind in a ${inRepository("schemas/sp/service_l3vpn.yml", "schema file")} in YAML, to model your own network, and Infrahub generates the pages and the GraphQL API from it.${picture(menuSchema)}`,
      side: "right",
      popoverClass: WIDE,
    },
  },
  {
    // The menu groups have no data-testid, so the step finds this one by its label.
    element: () =>
      [...document.querySelectorAll('[data-testid="sidebar"] button')].find(
        (button) => button.textContent?.trim() === "Service Catalog",
      ) ?? document.body,
    popover: {
      title: "Service Catalog",
      description:
        "The services that customers request, such as L3VPNs: the top level of intent. A service requested in the service portal stays on its own branch until someone merges it.",
      side: "right",
    },
  },
  {
    element: '[data-testid="search-anywhere-trigger"]',
    popover: {
      title: "Search",
      description: "Search for a node by name, such as a PE router or an L3VPN.",
      side: "right",
    },
  },
  {
    element: '[data-testid="branch-selector-trigger"]',
    popover: {
      title: "Branches",
      description: `Each request from the service portal creates a branch, such as <code>service/l3vpn-…</code>, and saves its changes there. Select a branch here to view its data. Its changes reach main only when someone merges its proposed change.${picture(branches)}`,
      side: "bottom",
      popoverClass: WIDE,
    },
  },
  {
    element: '[data-testid="authenticated-menu-trigger"]',
    popover: {
      title: "Your account",
      description:
        "Visitors share the sandbox accounts. To approve and merge a proposed change, log out here and log in as admin-guest.",
      side: "right",
    },
  },
];

const backbone: TourStep[] = [
  {
    popover: {
      title: "The backbone is stored as nodes",
      description: `Each part of the backbone is a node: the IS-IS, LDP and MP-BGP process of each PE router, the BGP sessions between them, their addresses and the AS. Transforms render the configuration of each router from these nodes.${picture(backboneModel)}`,
      popoverClass: WIDE,
    },
  },
  {
    ...listOf("TopologyMplsBackbone"),
    popover: {
      title: "The backbone",
      description: `mpls-backbone-1 holds the settings its PE routers share: the AS 65000, the IS-IS area 49.0001 and level 2, and the list of its eight PE routers. Open it to view them.${picture(topoBackbone)}`,
      popoverClass: WIDE,
    },
  },
  {
    ...listOf("MplsIsisProcess"),
    popover: {
      title: "IS-IS",
      description: `One IS-IS process on each PE router, with its area, its level and its NET, such as 49.0001.0100.0000.0001.00 on pe-01.${picture(topoIsis)}`,
      popoverClass: WIDE,
    },
  },
  {
    ...listOf("MplsLdpProcess"),
    popover: {
      title: "LDP",
      description: `One LDP process on each PE router, with its router ID: the address of its Loopback0, such as 10.0.0.1 on pe-01.${picture(topoLdp)}`,
      popoverClass: WIDE,
    },
  },
  {
    ...listOf("MplsBgpProcess"),
    popover: {
      title: "MP-BGP",
      description: `One MP-BGP process on each PE router, with its router ID and its address families, VPNv4 and VPNv6, which carry the routes of the L3VPNs.${picture(topoMpbgp)}`,
      popoverClass: WIDE,
    },
  },
  {
    ...listOf("RoutingBGPSession"),
    popover: {
      title: "BGP sessions",
      description: `Infrahub stores each session once for each end. Each PE router has an iBGP session with each of the seven others, 56 for the eight PE routers, and each L3VPN site adds an eBGP session with the customer router.${picture(topoSessions)}`,
      popoverClass: WIDE,
    },
  },
  {
    ...listOf("RoutingAutonomousSystem"),
    popover: {
      title: "Autonomous systems",
      description: `The AS 65000 of the backbone, and the AS of each L3VPN customer, which the L3VPN Generator allocates from a pool.${picture(topoAs)}`,
      popoverClass: WIDE,
    },
  },
];

const services: TourStep[] = [
  {
    popover: {
      title: "Resource managers",
      description: `A resource manager is a pool of IP prefixes, IP addresses or numbers. It allocates the next free value to each new link, router or service.${picture(resourceManager)}`,
      popoverClass: WIDE,
    },
  },
  {
    page: "/resource-manager",
    element: onListOf("CoreResourcePool"),
    popover: {
      title: "Resource pools",
      description: `The pools of this sandbox, and where the backbone uses their values.${picture(topoPools)}`,
      popoverClass: WIDE,
    },
  },
  {
    page: "/ipam",
    element: '[data-testid="ip-prefix-table"]',
    popover: {
      title: "IPAM",
      description: `The prefixes and addresses of the sandbox: the loopbacks of the routers, a /31 for each core link, a /30 for each PE-CE link, and the LANs of the L3VPNs, each in a namespace of its own. Select a prefix in the tree to view its child prefixes and addresses.${picture(topoIpam)}`,
      popoverClass: WIDE,
    },
  },
  {
    ...listOf("ServiceL3Vpn"),
    popover: {
      title: "L3VPNs",
      description: `Each L3VPN of a customer, with its VPN ID, tenant, VRF and customer AS. Open one to view its sites: trading-floor-vpn joins London and Zurich.${picture(tradingFloorVpn)}`,
      popoverClass: WIDE,
    },
  },
];

const PE01_ROW = rowOf("pe-01");
const ARTIFACT_ROW = rowOf("pe-arista-eos");
const configurations: TourStep[] = [
  {
    popover: {
      title: "From data to configurations",
      description: `Infrahub renders the configuration of each device from its data, and stores it as an artifact.${picture(configPipeline)}`,
      popoverClass: WIDE,
    },
  },
  {
    page: "/objects/DcimDevice",
    element: PE01_ROW,
    popover: {
      title: "pe-01",
      description: "pe-01, the PE router in London. Next opens its artifacts.",
    },
  },
  {
    page: linkOn(`${PE01_ROW} a[href^="/objects/DcimDevice/"]`, "/artifacts"),
    element: ARTIFACT_ROW,
    popover: {
      title: "Artifacts of pe-01",
      description: "The files Infrahub generates for pe-01: pe-arista-eos, its Arista EOS configuration. Next opens it.",
    },
  },
  {
    page: linkOn(`${ARTIFACT_ROW} a[href^="/objects/CoreArtifact/"]`),
    // The configuration is too long to highlight, and only the artifact page shows it.
    element: 'body:has(pre) a[href^="/objects/CoreArtifactDefinition/"]',
    popover: {
      title: "The configuration of pe-01",
      description:
        "The preview below shows the configuration, with the interfaces, IS-IS, LDP, MP-BGP and the BGP sessions from the other parts of this tour. Re-generate renders it again from the current data. In a proposed change, you view the diff of each configuration.",
      side: "right",
      align: "start",
    },
  },
  {
    popover: {
      title: "The query and the template",
      description: `Read the full ${inRepository("queries/config/pe.gql", "query")} and ${inRepository("templates/pe_arista_eos.j2", "template")} in the Git repository of the demo.${picture(configExample)}`,
      popoverClass: WIDER,
    },
  },
  {
    ...listOf("CoreTransformation"),
    popover: {
      title: "Transformations",
      description: `One for each platform. Each is a Python transform from the Git repository of the demo that renders a Jinja2 template, such as ${inRepository("templates/pe_arista_eos.j2", "pe_arista_eos.j2")}.`,
    },
  },
  {
    ...listOf("CoreArtifactDefinition"),
    popover: {
      title: "Artifact definitions",
      description: `Each definition runs a transformation for every device of a group. pe-arista-eos-config renders the configuration of each PE router in the group pe_arista_eos:${picture(artifactGroups)}`,
      popoverClass: WIDE,
    },
  },
  {
    page: "/objects/CoreStandardGroup",
    element: rowOf("pe_arista_eos"),
    popover: {
      title: "The group pe_arista_eos",
      description:
        "Artifact definitions, Generators and checks each run for the members of a group. pe_arista_eos holds the eight PE routers. Open it to view its members.",
    },
  },
];

const generators: TourStep[] = [
  {
    popover: {
      title: "Generators",
      description: `A Generator turns a request into network data, on the branch of the request.${picture(generatorFlow)}`,
      popoverClass: WIDE,
    },
  },
  {
    popover: {
      title: "What the L3VPN Generator creates",
      description: `For a request of the Create L3VPN form of the service portal:${picture(l3vpnRequest)}`,
      popoverClass: WIDE,
    },
  },
  {
    page: "/objects/CoreGeneratorGroup",
    element: rowOf(L3VPN_GROUP),
    popover: {
      title: "The group of trading-floor-vpn",
      description:
        "Infrahub adds the nodes that a Generator creates for a service to a group of its own, named after the Generator and a hash of the name of the service. This group is for the L3VPN trading-floor-vpn. Each run deletes the nodes of the group that it no longer creates.",
    },
  },
  {
    page: linkOn(groupLink(L3VPN_GROUP), "/members"),
    element: GROUP_MEMBERS,
    popover: {
      title: "What the L3VPN Generator created for trading-floor-vpn",
      description:
        "The VRF and its route target, the customer AS, a port on each PE, a /30 and its two addresses for each site, and the eBGP sessions in both directions. On each customer router, it also created a VLAN subinterface with the gateway of the customer subnet. The list also holds the L3VPN, its sites and the customer routers, which the Generator updates.",
    },
  },
  {
    page: "/objects/TopologyPeOnboarding",
    element: onListOf("TopologyPeOnboarding", "object-header"),
    popover: {
      title: "What the PE Generator creates",
      description: `The Add PE form of the service portal saves a PE onboarding request on a new branch, and the PE Generator runs on that branch. Until someone merges the request, select its branch to view the router the Generator created:${picture(addPeRequest)}`,
      popoverClass: WIDE,
    },
  },
  {
    ...listOf("CoreGeneratorDefinition"),
    popover: {
      title: "Generator definitions",
      description: `Each definition names the group it targets, the GraphQL query it reads and its Python class. Their code is in the <a href="${REPOSITORY_URL}/tree/main/generators" target="_blank" rel="noopener">Git repository of the demo</a>.${picture(generatorDefinition)}`,
      popoverClass: WIDER,
    },
  },
  {
    ...listOf("CoreTriggerRule"),
    popover: {
      title: "Trigger rules",
      description: `Each rule runs an action when an event happens on the branch of a request, and the action runs a Generator:${picture(triggerRules)}`,
      popoverClass: WIDER,
    },
  },
];

const review: TourStep[] = [
  {
    element: '[data-testid="sidebar"] a[href*="/proposed-changes"]',
    popover: {
      title: "Proposed changes",
      description: "A proposed change is a request to merge a branch into main. Next opens the proposed changes.",
      side: "right",
    },
  },
  {
    page: "/proposed-changes",
    element: onListOf("CoreProposedChange", "object-header"),
    popover: {
      title: "Review a request",
      description: `Each request from the service portal creates a proposed change here. Open it to view the data the request created, the configuration of each PE router that changed and the results of the checks.${picture(serviceRequest)}`,
      popoverClass: WIDE,
    },
  },
  {
    ...listOf("CoreCheckDefinition"),
    popover: {
      title: "Checks",
      description:
        "Nine checks run on each proposed change, such as l3vpn_overlap and backbone_session_count. batfish_backbone validates the generated configurations of the backbone with Batfish.",
    },
  },
  {
    element: '[data-testid="authenticated-menu-trigger"]',
    popover: {
      title: "Merge",
      description:
        "To approve and merge a proposed change, log out here and log in as admin-guest.",
      side: "right",
    },
  },
];

const sections: Section[] = [
  {
    id: "basics",
    title: "Navigate Infrahub",
    summary: "What is in Infrahub, the three levels of intent, the menu, the service catalog and branches.",
    steps: basics,
  },
  {
    id: "backbone",
    title: "The backbone",
    summary: "IS-IS, LDP, MP-BGP, the BGP sessions and the AS, stored as nodes in Infrahub.",
    steps: backbone,
  },
  {
    id: "services",
    title: "Resources and services",
    summary: "The pools that allocate addresses, AS numbers and VLANs, and the L3VPNs that use them.",
    steps: services,
  },
  {
    id: "configurations",
    title: "Configurations",
    summary: "The query, the template and the artifact definition behind the configuration of each router.",
    steps: configurations,
  },
  {
    id: "generators",
    title: "Generators",
    summary: "How a Generator turns a request of the service portal into network data.",
    steps: generators,
  },
  { id: "review", title: "Review and merge", summary: "Proposed changes, their checks, and merging.", steps: review },
];

export default sections;
