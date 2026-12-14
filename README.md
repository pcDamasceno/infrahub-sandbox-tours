# Infrahub sandbox tours

Guided tours for the public Infrahub sandboxes, built with [Driver.js](https://driverjs.com). Requirements: [INFP-783](https://opsmill.atlassian.net/browse/INFP-783).

Each application gets one script, `dist/<id>/latest.js`, with its steps, illustrations and Driver.js styles included. The sandbox Worker selects the script by exact hostname. The tour waits for the application, starts once per browser and can be reopened from the banner.

The third-party “Ask AI” widget is off by default. Only after approving `https://widget.kapa.ai/kapa-widget.bundle.js`, build with `VITE_ENABLE_KAPA=true` to load it once the authenticated Infrahub menu appears. The portal never loads it.

## Run it locally

```bash
pnpm install
pnpm dev        # serves the entries at http://localhost:5173/src/entries/
pnpm test
pnpm build
node --test scripts/check-bundles.mjs
```

To load the script into a page, add this bookmarklet to your browser and click it on the page:

```text
javascript:(()=>{const s=document.createElement("script");s.type="module";s.src="http://localhost:5173/src/entries/demo-sp.ts?"+Date.now();document.head.append(s)})()
```

Log in locally and click the bookmarklet. For the portal, replace `demo-sp.ts` with `portal-demo-sp.ts`. `?sandbox-tour=<id>` replays the loaded tour only.

## Publish

The workflow builds on pull requests. To publish from `main`, set `PUBLISH_TOURS=true`, configure `CLOUDFLARE_ACCOUNT_ID` and put bucket-scoped `R2_ACCESS_KEY_ID` and `R2_SECRET_ACCESS_KEY` in the `sandbox-tours` environment restricted to `main`. Enable this only in the trusted publishing repository. Each push or manual run uploads `<id>/<commit>.js` before `<id>/latest.js`. To roll back, copy a previous version to `latest.js` with `Content-Type: application/javascript` and `Cache-Control: public,max-age=60`. Clear the assignment before retiring a tour.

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

1. Create `src/tours/<id>.ts` with steps or sections. Use 1–63 lowercase letters, digits or hyphens, starting with a letter or digit.
2. Add `src/entries/<id>.ts` calling `start` with the same ID, the selector to wait for, sections and an optional menu picture. After publication assign the ID to the application in Infrahub.

Point each step at a `data-testid` attribute of the interface when one exists. The service portals are Streamlit apps, whose elements have Streamlit's own `data-testid` attributes, such as `stSidebarNav`. To show a step on another page, set its `page` to the path of the page, such as `page: "/objects/DcimDevice"`. Next and Previous open that page without reloading it, then wait up to 10 seconds for the element of the step. The address of that page keeps only the `branch`, `at` and `sandbox-tour` parameters of the page before: the filters, sorting and other settings of an Infrahub list belong to that list; `src/tours/demo-sp.ts` has examples. Infrahub opens a node by its ID, which differs between deployments, so for the page of one node use `linkOn()` from `src/tour.ts`: it reads the link to the node on the page of the step before, as the configurations part of the demo-sp tour does for pe-01. Give a step on a page an element that only that page has. The list pages of Infrahub share their elements, so `src/tours/demo-sp.ts` finds the list of a kind by the link to its schema in the page header.

To show a picture, put the SVG in `src/images/`, import it with `?raw`, add `picture(svg)` from `src/picture.ts` to the description of the step, and set `popoverClass: "sandbox-tour-wide"` on the step, or `"sandbox-tour-wide sandbox-tour-wider"` for a picture 760 px wide, such as one that shows code; `src/tours/demo-sp.ts` has examples. `picture()` takes the alternative text for screen readers from the `<desc>` of the SVG, so give every SVG a `<desc>` that says what it shows. Above each picture, **Hide the picture** lets a visitor fold it away when it covers the page; the pictures of the next steps stay hidden until they show one again or close the tab, and a popover narrows while its picture is hidden. Do not link to a picture of the documentation site: its address changes whenever the picture changes.

The pictures of the demo-sp tours:

- `src/images/demo-sp.svg` is a copy of `docs/docs/img/demo-sp.svg` in infrahub-sandbox-pipelines. Copy it again when that picture changes.
- `scripts/make_diagrams.py` writes all the others, including one picture of the backbone of the financial dataset for each layer (`topo-*.svg`): run `python3 scripts/make_diagrams.py src/images` after you change it, and do not edit those SVGs by hand. Their labels describe the schema, pools, transforms, Generators and service portal of infrahub-demo-sp, and values of the financial dataset, such as the loopbacks of the PE routers and trading-floor-vpn; check them when that repository changes. Some pictures quote files of infrahub-demo-sp, so check those quotes too: `config-example.svg` quotes `queries/config/pe.gql` and `templates/pe_arista_eos.j2`, `artifact-groups.svg` and `generator-definition.svg` the definitions `pe-arista-eos-config` and `generate_l3vpn` of `.infrahub.yml`, `trigger-rules.svg` the rules of `objects/events/00_triggers.yml`, and `topo-ipam.svg` the prefixes of `objects/datasets/financial`, with its customer loopbacks from `65_ce.yml` and its LANs from `80_l3vpn.yml`. The Generators part also names the group `generate_l3vpn-…` of trading-floor-vpn: the SDK names it after the Generator and the MD5 of its parameters, so it changes only when the name of the L3VPN changes. They show no value that the demo allocates from a pool, such as a customer AS or a /30, because it can differ from one deployment to another.

## Not done yet

- Send the events to PostHog, with the sandbox name on every event.
- Decide whether the sandboxes need a consent banner. INFP-783 requires one, and the sandboxes have none today.
- Write the tours of the other sandboxes, and have the tour text reviewed.
- Add the sandbox domains to the allowed domains of the kapa.ai integration `296dff8a-e375-4941-82ae-1d95f1effa44`, for example `^https://[\w-]+\.opsmill\.app$`. kapa.ai allows `http://localhost` by default.
