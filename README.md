# Infrahub sandbox tours

Guided tours for the public Infrahub sandboxes, built with [Driver.js](https://driverjs.com). Requirements: [INFP-783](https://opsmill.atlassian.net/browse/INFP-783).

The build is one script, `dist/sandbox-tours.js`, with the Driver.js styles included. On a sandbox page, the script reads the host name, picks the tour of that sandbox and starts it once the visitor is logged in. A tour in several parts starts with a menu of its parts, and the menu opens again at the end of each part. The tour starts by itself once per browser; a banner at the top of the page, with a **Start the tour** button, starts it again at any time. The banner pushes the page down, so it covers none of it.

The script also adds the kapa.ai "Ask AI" button of docs.infrahub.app to every sandbox page, so visitors can ask questions about Infrahub from the documentation.

## Run it locally

```bash
pnpm install
pnpm dev        # serves the script at http://localhost:5173/src/main.ts
pnpm test
pnpm build      # writes dist/sandbox-tours.js
```

To load the script into a page, add this bookmarklet to your browser and click it on the page:

```text
javascript:(()=>{const s=document.createElement("script");s.type="module";s.src="http://localhost:5173/src/main.ts?"+Date.now();document.head.append(s)})()
```

- On a local Infrahub, log in, open `http://localhost:8000/?sandbox-tour=demo-sp`, then click the bookmarklet. The `sandbox-tour` parameter picks the tour, because `localhost` names no sandbox, and starts it even if you have already viewed it.
- On a local service portal, such as the one of infrahub-demo-sp at `http://localhost:8501`, open `http://localhost:8501/?sandbox-tour=portal-demo-sp`, then click the bookmarklet.
- On a live sandbox, such as `infrahub-demo-sp.opsmill.app`, click the bookmarklet. The host name picks the tour. Add `?sandbox-tour=demo-sp` to the address to view it again. Chrome may ask to allow access to your local network; this was not tested.

The browser console shows each event with the prefix `[sandbox-tours]`.

## Events

| Event | Properties |
|---|---|
| `tour_menu_opened` | `tour` |
| `tour_started` | `tour`, `section` |
| `tour_step_viewed` | `tour`, `section`, `step` (counted from 1) |
| `tour_ended` | `tour`, `section`, `step`, `reason`: `done` when the visitor finished, `close`, `escape` or `overlay` when they left early, `api` when they opened the menu during a part |

`section` is the `id` of the part, and only the events of a tour in several parts have it. `tour_ended` can come after the `tour_started` of the next part, because Driver.js reports the end of a part after it has closed it.

The completion rate of a part is the share of its `tour_ended` events with `reason: "done"`. The `step` of the other `tour_ended` events is where visitors leave. Events go to the browser console only until PostHog is set up.

## Add a tour

1. Create `src/tours/<demo>.ts` with a list of parts (`Section` in `src/tour.ts`), each with an `id`, a title, a one-line summary and its steps. A tour of one part starts without a menu. The first part of the tour of an Infrahub demo shows the step `infrahubOverview` of `src/steps.ts`, the same in every demo. `<demo>` is the part of the host name after the service name, for example `demo-sp` in `infrahub-demo-sp.opsmill.app`. The tour of a service portal is named `portal-<demo>`, for example `portal-demo-sp` for `portal-demo-sp.opsmill.app`: on that host, it is picked before the Infrahub tour of the same demo.
2. Add it to `tours` in `src/main.ts`, with the element the tour waits for before it starts: the logged-in interface for Infrahub, the menu for a service portal. A tour in parts can also have a `picture`, which shows beside the menu of its parts, as the topology of demo-sp does, and an `intro` above them, as the link to the service portal of demo-sp does.

Point each step at a `data-testid` attribute of the interface when one exists. The service portals are Streamlit apps, whose elements have Streamlit's own `data-testid` attributes, such as `stSidebarNav`. To show a step on another page, set its `page` to the path of the page, such as `page: "/objects/DcimDevice"`. Next and Previous open that page without reloading it, then wait up to 10 seconds for the element of the step. The address of that page keeps only the `branch`, `at` and `sandbox-tour` parameters of the page before: the filters, sorting and other settings of an Infrahub list belong to that list; `src/tours/demo-sp.ts` has examples. Infrahub opens a node by its ID, which differs between deployments, so for the page of one node use `linkOn()` from `src/tour.ts`: it reads the link to the node on the page of the step before, as the configurations part of the demo-sp tour does for pe-01. Give a step on a page an element that only that page has. The list pages of Infrahub share their elements, so `src/tours/demo-sp.ts` finds the list of a kind by the link to its schema in the page header.

On a form of a service portal, a step can point at one field: the visitor fills it in while the tour stays open, and can pick from the options of a select field, which Streamlit opens outside the field. Streamlit names a field by a key only when the portal gives it one, so `src/tours/portal-demo-sp.ts` finds the other fields by their label. A popover with a picture is taller than the space above or below a field in the middle of the window, so the steps with a picture scroll their field to the top of the page first; during a tour, the page has room at its end for its last field to scroll there.

To show a picture, put the SVG in `src/images/`, import it with `?raw`, add `picture(svg)` from `src/picture.ts` to the description of the step, and set `popoverClass: "sandbox-tour-wide"` on the step, or `"sandbox-tour-wide sandbox-tour-wider"` for a picture 760 px wide, such as one that shows code; `src/tours/demo-sp.ts` has examples. `picture()` takes the alternative text for screen readers from the `<desc>` of the SVG, so give every SVG a `<desc>` that says what it shows. Above each picture, **Hide the picture** lets a visitor fold it away when it covers the page; the pictures of the next steps stay hidden until they show one again or close the tab, and a popover narrows while its picture is hidden. Do not link to a picture of the documentation site: its address changes whenever the picture changes.

The pictures of the demo-sp tours:

- `scripts/demo-sp.svg` is a copy of `docs/docs/img/demo-sp.svg` in infrahub-sandbox-pipelines. `scripts/make_diagrams.py` draws the service portal above it and writes `src/images/demo-sp.svg`, the picture of the menu of the demo-sp tour. Copy it again when that picture changes, then run the script.
- `scripts/make_diagrams.py` writes all the others, including one picture of the backbone of the financial dataset for each layer (`topo-*.svg`): run `python3 scripts/make_diagrams.py src/images` after you change it, and do not edit those SVGs by hand. Their labels describe the schema, pools, transforms, Generators and service portal of infrahub-demo-sp, and values of the financial dataset, such as the loopbacks of the PE routers and trading-floor-vpn; check them when that repository changes. Some pictures quote files of infrahub-demo-sp, so check those quotes too: `config-example.svg` quotes `queries/config/pe.gql` and `templates/pe_arista_eos.j2`, `artifact-groups.svg` and `generator-definition.svg` the definitions `pe-arista-eos-config` and `generate_l3vpn` of `.infrahub.yml`, `trigger-rules.svg` the rules of `objects/events/00_triggers.yml`, `topo-ipam.svg` the prefixes of `objects/datasets/financial`, with its customer loopbacks from `65_ce.yml` and its LANs from `80_l3vpn.yml`, and `menu-schema.svg` the node L3Vpn of `schemas/sp/service_l3vpn.yml` and the labels of `menus/menu.yml`. `infrahub-overview.svg`, the picture of the step `infrahubOverview` of `src/steps.ts`, names nothing of a demo, so that every tour of an Infrahub demo can show it. `resource-manager.svg` names nothing of a demo either; `topo-pools.svg` shows the pools of demo-sp. The Generators part also names the group `generate_l3vpn-…` of trading-floor-vpn: the SDK names it after the Generator and the MD5 of its parameters, so it changes only when the name of the L3VPN changes. They show no value that the demo allocates from a pool, such as a customer AS or a /30, because it can differ from one deployment to another. The pictures of the forms of the service portal (`l3vpn-form-*.svg` and `pe-form-*.svg`) draw on that backbone an example that a visitor could enter, the L3VPN acme-prod and the PE router pe-09: check them when the fields of the forms or the Generators change.

## Not done yet

- Send the events to PostHog, with the sandbox name on every event.
- Decide where the built script is hosted, and add its `<script>` tag to the Cloudflare Worker that adds the trackers to the sandbox pages (`sandbox-request-handler` in `opsmill/terraform-config`).
- Decide whether the sandboxes need a consent banner. INFP-783 requires one, and the sandboxes have none today.
- Write the tours of the other sandboxes, and have the tour text reviewed.
- Add the sandbox domains to the allowed domains of the kapa.ai integration `296dff8a-e375-4941-82ae-1d95f1effa44`, for example `^https://[\w-]+\.opsmill\.app$`. kapa.ai allows `http://localhost` by default.