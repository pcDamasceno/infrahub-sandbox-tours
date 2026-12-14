"""Writes the diagrams of the demo-sp tours to the directory given as the argument, in the style of docs/docs/img/demo-sp.svg (infrahub-sandbox-pipelines)."""

import sys
from html import escape, unescape
from pathlib import Path

OUT = Path(sys.argv[1])

TEAL = "#08738f"
TEAL_BG = "#f2fcff"
INK = "#0B1828"
MUTED = "#264D59"
SLATE = "#5B6B7F"
SLATE_BG = "#F3F5F8"
ORANGE = "#D9692B"
ORANGE_BG = "#FDEEE4"
W = 560


def svg(height: int, title: str, desc: str, body: str, width: int = W) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
        f'role="img" aria-labelledby="title desc">\n'
        f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>\n'
        "<defs>"
        f'<marker id="arrow" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 Z" fill="{TEAL}"/></marker>'
        f'<marker id="arrow-slate" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 Z" fill="{SLATE}"/></marker>'
        + (f'<marker id="arrow-orange" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0 L7 3.5 L0 7 Z" fill="{ORANGE}"/></marker>' if "arrow-orange" in body else "")
        + "</defs>\n"
        f'<rect width="{width}" height="{height}" rx="12" fill="white"/>\n'
        f'<g font-family="Inter, Arial, sans-serif">{body}</g>\n</svg>\n'
    )


def text(x, y, s, size=12, weight=400, fill=INK, anchor="start", italic=False):
    style = ' font-style="italic"' if italic else ""
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{fill}"{style}>{escape(s)}</text>'


def lines(x, y, rows, size=11.5, fill=MUTED, gap=15, anchor="start", weight=400):
    return "".join(text(x, y + i * gap, r, size, weight, fill, anchor) for i, r in enumerate(rows))


def box(x, y, w, h, stroke=TEAL, fill="white", dash=False, rx=10, width=1.5):
    d = ' stroke-dasharray="5 4"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{d}/>'


def badge(cx, cy, n, color=TEAL, ink="white"):
    return f'<circle cx="{cx}" cy="{cy}" r="10" fill="{color}"/>' + text(cx, cy + 4, str(n), 11, 700, ink, "middle")


def path(d, stroke=TEAL, width=2, dash=False, marker=None):
    extra = ' stroke-dasharray="5 4"' if dash else ""
    if marker:
        extra += f' marker-end="url(#{marker})"'
    return f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'


def pe(cx, cy, r=17, stroke=TEAL, dash=False):
    """The PE router icon of the topology picture: a circle with two arrows."""
    k = r / 21
    a, b, c = 9.45 * k, 5 * k, 4.45 * k
    d = ' stroke-dasharray="4 3"' if dash else ""
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="white" stroke="{stroke}" stroke-width="2.5"{d}/>'
        + path(f"M{cx - a:.2f} {cy - b:.2f} H{cx + a:.2f} M{cx + c:.2f} {cy - 2 * b:.2f} L{cx + a:.2f} {cy - b:.2f} L{cx + c:.2f} {cy:.2f}", stroke, 2.2)
        + path(f"M{cx + a:.2f} {cy + b:.2f} H{cx - a:.2f} M{cx - c:.2f} {cy:.2f} L{cx - a:.2f} {cy + b:.2f} L{cx - c:.2f} {cy + 2 * b:.2f}", stroke, 2.2)
    )


def ce(cx, cy, stroke=ORANGE, fill=ORANGE_BG, dash=False):
    """The customer router icon of the topology picture, centred on (cx, cy)."""
    x, y = cx - 20, cy - 11
    d = ' stroke-dasharray="4 3"' if dash else ""
    out = f'<rect x="{x}" y="{y}" width="40" height="22" rx="5.5" fill="{fill}" stroke="{stroke}" stroke-width="2.5"{d}/>'
    for dx in (8, 15.2, 22.4):
        out += path(f"M{x + dx} {y + 7} v7.9", stroke, 2.2)
    return out + f'<circle cx="{x + 33.2}" cy="{y + 11}" r="2.4" fill="{stroke}"/>'


def write(name, height, title, desc, body, width=W):
    (OUT / name).write_text(svg(height, title, desc, body, width), encoding="utf-8")


# 1. What happens to a request ------------------------------------------------------------------
body = box(10, 10, 196, 330, stroke="none", fill=SLATE_BG, rx=12)
body += box(216, 10, 334, 330, stroke="none", fill=TEAL_BG, rx=12)
body += text(24, 34, "Service portal", 13, 700, SLATE)
body += text(230, 34, "Infrahub", 13, 700, TEAL)

body += box(22, 50, 172, 88, stroke=SLATE)
body += badge(40, 68, 1, SLATE) + text(56, 72, "Submit a form", 13, 600)
body += lines(36, 92, ["Create L3VPN,", "Create SD-WAN or Add PE"])

rows = [
    ("A branch for the request", ["The portal opens a branch, such as", "service/l3vpn-…, and saves the request on it"]),
    ("A Generator builds the network", ["It creates the network data on the branch:", "VRFs, ports, IP addresses, BGP sessions"]),
    ("A proposed change", ["The portal renders the router configurations", "again and opens a proposed change"]),
    ("Review and merge", ["View the data diff, the configurations and", "the checks, then merge into main"]),
]
top = 50
for i, (title, detail) in enumerate(rows):
    y = top + i * 74
    last = i == len(rows) - 1
    body += box(228, y, 310, 60, fill=TEAL if last else "white")
    body += badge(246, y + 18, i + 2, "white", TEAL) if last else badge(246, y + 18, i + 2)
    body += text(262, y + 22, title, 13, 600, "white" if last else INK)
    body += lines(246, y + 40, detail, fill="white" if last else MUTED)
    if not last:
        body += path(f"M383 {y + 61} V{y + 71}", width=2, marker="arrow")

body += path("M194 87 H226", stroke=SLATE, marker="arrow-slate")  # form -> branch
link_y = top + 2 * 74 + 30  # level with the middle of the proposed change box
body += box(22, link_y - 29, 172, 58, stroke=SLATE)
body += text(36, link_y - 7, "Open the link", 13, 600)
body += lines(36, link_y + 11, ["to the proposed change"])
body += path(f"M228 {link_y} H196", stroke=SLATE, marker="arrow-slate")  # proposed change -> link
body += path(f"M108 {link_y + 29} V{top + 3 * 74 + 30} H226", stroke=SLATE, marker="arrow-slate")  # link -> review

write(
    "service-request.svg",
    350,
    "What happens to a request of the service portal",
    "1. In the service portal, you submit a form: Create L3VPN, Create SD-WAN or Add PE. "
    "2. The portal opens a branch in Infrahub, such as service/l3vpn-…, and saves the request on it. "
    "3. A Generator creates the network data on the branch: VRFs, ports, IP addresses and BGP sessions. "
    "4. The portal renders the router configurations again and opens a proposed change, and shows a link to it. "
    "5. In Infrahub, you view the data diff, the configurations and the checks, then merge the proposed change into main.",
    body,
)


# Shared drawing of an L3VPN between two sites -----------------------------------------------------
def l3vpn_drawing(y, left, right, vrf_lines, managed_ce):
    """Customer router - PE - backbone - PE - customer router, with the VRF across the backbone."""
    out = box(108, y - 48, 344, 114, stroke=TEAL, fill=TEAL_BG, dash=True, rx=16, width=1.5)
    out += lines(280, y - 30, vrf_lines, size=11.5, fill=TEAL, anchor="middle", weight=600)
    out += box(200, y - 6, 160, 30, stroke="none", fill="white", rx=15)
    out += text(280, y + 13, "MPLS backbone", 11.5, 600, MUTED, "middle")
    out += path(f"M170 {y + 8} H198") + path(f"M362 {y + 8} H390")
    out += path(f"M62 {y + 8} H150", stroke=ORANGE, width=2.5) + path(f"M410 {y + 8} H498", stroke=ORANGE, width=2.5)
    out += pe(160, y + 8) + pe(400, y + 8)
    out += ce(42, y + 8, dash=not managed_ce) + ce(518, y + 8, dash=not managed_ce)
    for x, (pe_name, link, site, ce_name, subnet) in ((0, left), (1, right)):
        pe_x, ce_x = (160, 42) if x == 0 else (400, 518)
        link_x = 85 if x == 0 else 475
        out += lines(pe_x, y + 44, pe_name, size=11, fill=INK, anchor="middle", weight=600, gap=14)
        out += lines(link_x, y - 16, link, size=10.5, fill=ORANGE, anchor="middle", weight=600, gap=13)
        out += lines(ce_x, y + 36, [site], size=11, fill=INK, anchor="middle", weight=600)
        out += lines(ce_x, y + 50, ce_name + [subnet], size=10.5, fill=MUTED, anchor="middle", gap=13)
    return out


def column(x, y, heading, color, items, width=250):
    out = text(x, y, heading, 12, 700, color)
    for i, item in enumerate(items):
        row_y = y + 20 + i * 17
        if not item.startswith("  "):  # an indented item continues the one above it, without a bullet
            out += f'<circle cx="{x + 4}" cy="{row_y - 4}" r="3" fill="{color}"/>'
        out += text(x + 14, row_y, item.strip(), 11.5, 400, INK)
    return out


# 2. What creating an L3VPN does --------------------------------------------------------------------
body = text(20, 30, "Create L3VPN acme-prod", 14, 700)
body += text(20, 48, "Example: two sites, with eBGP between each PE and the customer router", 11.5, 400, MUTED)
body += l3vpn_drawing(
    122,
    (["PE of site 1", "a free port"], ["/30", "eBGP"], "Site 1", ["customer router"], "customer subnet"),
    (["PE of site 2", "a free port"], ["/30", "eBGP"], "Site 2", ["customer router"], "customer subnet"),
    ["VRF acme-prod", "RD and RT 65000:<VPN ID>"],
    managed_ce=False,
)
body += f'<line x1="20" y1="230" x2="540" y2="230" stroke="#E5E7EB"/>'
body += column(20, 254, "The portal saves, on a new branch", SLATE, ["the L3VPN, with a VPN ID from a pool", "each site, with its PE and subnet"])
body += column(286, 254, "The L3VPN Generator creates", TEAL, [
    "the VRF, its RD and route target",
    "a free port on each PE",
    "a /30 and its two addresses",
    "the customer AS, for eBGP sites",
    "the PE side of each eBGP session",
])
body += box(20, 320, 250, 46, stroke="none", fill=SLATE_BG, rx=8)
body += lines(32, 339, ["Then the portal renders the configurations", "and opens the proposed change"], size=11, fill=INK)
write(
    "l3vpn-request.svg",
    380,
    "What submitting Create L3VPN does",
    "An example L3VPN named acme-prod with two sites. The portal saves, on a new branch, the L3VPN, with a VPN ID from a pool, "
    "and each site, with its PE and customer subnet. The L3VPN Generator then creates the VRF acme-prod, with the route "
    "distinguisher and route target 65000 followed by the VPN ID, a free port on the PE of each site, a /30 with the PE and "
    "customer addresses, and for eBGP sites the customer AS and the PE side of the eBGP session. The customer routers are "
    "not part of the request. Then the portal renders the configurations again and opens the proposed change.",
    body,
)


# 3. What Add PE does ---------------------------------------------------------------------------
body = text(20, 30, "Add PE pe-09", 14, 700)
body += text(20, 48, "Example: two uplinks to existing PE routers", 11.5, 400, MUTED)
import math

new = (440, 167)
radius = 280
existing = []
for i in range(8):
    py = 76 + i * 26
    existing.append((new[0] - math.sqrt(radius**2 - (py - new[1]) ** 2), py, f"pe-0{i + 1}"))
body += box(20, 58, 186, 218, stroke=TEAL, fill=TEAL_BG, rx=16)
body += lines(34, 160, ["MPLS", "backbone"], size=11.5, fill=MUTED, weight=600)
uplinks = (existing[2], existing[5])
for x, yy, _ in existing:  # iBGP sessions to and from every other PE
    body += path(f"M{new[0]} {new[1]} L{x:.1f} {yy}", stroke=TEAL, width=1, dash=True)
for x, yy, _ in uplinks:
    body += path(f"M{new[0]} {new[1]} L{x:.1f} {yy}", stroke=ORANGE, width=3)
for x, yy, name in existing:
    body += pe(round(x, 1), yy, r=11)
    body += text(round(x - 17, 1), yy + 4, name, 10.5, 600, INK, "end")
body += f'<circle cx="{new[0]}" cy="{new[1]}" r="30" fill="{ORANGE_BG}"/>'
body += pe(new[0], new[1], r=19, stroke=ORANGE)
body += text(new[0], new[1] + 40, "pe-09", 12, 700, INK, "middle")
body += lines(new[0], new[1] + 55, ["Loopback0, address", "from a pool"], size=10.5, fill=MUTED, anchor="middle", gap=13)
body += lines(330, 92, ["core links", "on /31s"], size=10.5, fill=ORANGE, anchor="middle", weight=600, gap=13)
body += lines(330, 250, ["iBGP to and from", "every PE"], size=10.5, fill=TEAL, anchor="middle", weight=600, gap=13)
body += f'<line x1="20" y1="290" x2="540" y2="290" stroke="#E5E7EB"/>'
body += column(20, 314, "The portal saves, on a new branch", SLATE, ["an onboarding request: name, site,", "  platform, device type, 2 to 4 uplinks"])
body += column(286, 314, "The PE Generator creates", TEAL, [
    "the router, Loopback0 and its address",
    "a core link to each uplink, on a /31",
    "IS-IS, LDP and MP-BGP",
    "iBGP sessions to and from every PE",
])
body += box(20, 368, 250, 46, stroke="none", fill=SLATE_BG, rx=8)
body += lines(32, 387, ["Then the portal renders the configurations", "and opens the proposed change"], size=11, fill=INK)
write(
    "add-pe-request.svg",
    428,
    "What submitting Add PE does",
    "An example PE router named pe-09 with two uplinks to existing PE routers of the MPLS backbone. The portal saves, on a new "
    "branch, an onboarding request with the name, site, platform, device type and two to four uplinks. The PE Generator then "
    "creates the router, Loopback0 and its address from a pool, a core link to each uplink on a /31, IS-IS, LDP and MP-BGP, and "
    "iBGP sessions to and from every PE of the backbone. Then the portal renders the configurations again and opens the "
    "proposed change.",
    body,
)


# 4. The L3VPN trading-floor-vpn ------------------------------------------------------------------
body = text(20, 30, "L3VPN trading-floor-vpn", 14, 700)
body += text(20, 48, "Tenant markets-trading · VPN ID 100 · two sites, with eBGP", 11.5, 400, MUTED)
body += l3vpn_drawing(
    122,
    (["pe-01 · London", "Ethernet3"], ["/30", "eBGP"], "trading-london", ["ce-trading-lon"], "10.200.10.0/24"),
    (["pe-08 · Zurich", "Ethernet3"], ["/30", "eBGP"], "trading-zurich", ["ce-trading-zrh"], "10.200.20.0/24"),
    ["VRF trading-floor-vpn", "RD and RT 65000:100"],
    managed_ce=True,
)
write(
    "l3vpn-trading-floor.svg",
    200,
    "The L3VPN trading-floor-vpn",
    "The L3VPN trading-floor-vpn of the tenant markets-trading, with the VPN ID 100. Its VRF, trading-floor-vpn, has the route "
    "distinguisher and route target 65000:100 and spans the MPLS backbone. The site trading-london connects the customer router "
    "ce-trading-lon, with the subnet 10.200.10.0/24, to Ethernet3 of pe-01 in London. The site trading-zurich connects "
    "ce-trading-zrh, with the subnet 10.200.20.0/24, to Ethernet3 of pe-08 in Zurich. Each site has a /30 and an eBGP session "
    "between the PE and the customer router.",
    body,
)


MONO = "ui-monospace, SFMono-Regular, Menlo, monospace"


def kind(x, y, s, anchor="end"):
    """The Infrahub node kind of a part of the network, in the font of code."""
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="10.5" font-family="{MONO}" fill="{SLATE}">{escape(s)}</text>'


def router_column(x, name, loopback):
    out = box(x, 64, 84, 248, stroke=TEAL, rx=12)
    out += pe(x + 42, 150, r=20)
    out += text(x + 42, 194, name, 12.5, 700, INK, "middle")
    out += lines(x + 42, 214, ["Loopback0", loopback], size=10.5, fill=MUTED, anchor="middle", gap=14)
    return out


# 5. How the backbone is modelled ---------------------------------------------------------------
body = text(20, 28, "How the backbone is modelled", 14, 700)
body += text(20, 46, "Between two PE routers of the backbone. In grey, the kind of each node in Infrahub.", 11.5, 400, MUTED)
body += router_column(16, "pe-01", "10.0.0.1/32") + router_column(460, "pe-02", "10.0.0.2/32")
bands = [
    ("MP-BGP, iBGP between loopbacks", "VPNv4 and VPNv6, full mesh of all PEs", ["MplsBgpProcess", "RoutingBGPSession"]),
    ("LDP", "Labels for the paths between loopbacks", ["MplsLdpProcess"]),
    ("IS-IS, level 2, area 49.0001", "Routes to the loopback of every PE", ["MplsIsisProcess"]),
    ("Core link 10.1.0.0/31", "One /31 for each of the 15 links", ["InterfacePhysical", "IpamPrefix"]),
]
tints = ["#E3F4F8", "#EAF7FA", "#F1FAFC", "#F7FCFD"]
for i, (title, detail, kinds) in enumerate(bands):
    y = 64 + i * 64
    body += box(108, y, 344, 56, stroke=TEAL, fill=tints[i], rx=8, width=1)
    body += text(122, y + 23, title, 12.5, 600, INK)
    body += text(122, y + 41, detail, 11, 400, MUTED)
    body += "".join(kind(440, y + 23 + j * 16, k) for j, k in enumerate(kinds))
body += box(16, 326, 528, 34, stroke="none", fill=SLATE_BG, rx=8)
body += text(30, 348, "Backbone mpls-backbone-1, AS 65000, 8 PE routers", 12, 600, INK)
body += kind(530, 343, "TopologyMplsBackbone") + kind(530, 356, "RoutingAutonomousSystem")
write(
    "backbone-model.svg",
    372,
    "How the backbone is modelled in Infrahub",
    "Two PE routers of the backbone, pe-01 with the Loopback0 address 10.0.0.1/32 and pe-02 with 10.0.0.2/32, and the four layers "
    "between them, each with the kind of its nodes in Infrahub. MP-BGP, with iBGP sessions between the loopbacks, carries VPNv4 and "
    "VPNv6 in a full mesh of all PE routers: MplsBgpProcess and RoutingBGPSession. LDP distributes the labels for the paths between "
    "loopbacks: MplsLdpProcess. IS-IS, level 2 in the area 49.0001, carries the routes to the loopback of every PE: MplsIsisProcess. "
    "The core link uses the prefix 10.1.0.0/31, one /31 for each of the 15 links: InterfacePhysical and IpamPrefix. All of them belong "
    "to the backbone mpls-backbone-1, in AS 65000, with 8 PE routers: TopologyMplsBackbone and RoutingAutonomousSystem.",
    body,
)


# 7. How a configuration is generated -----------------------------------------------------------
body = text(20, 28, "How a configuration is generated", 14, 700)
body += text(20, 46, "Example: pe-01, an Arista EOS PE router", 11.5, 400, MUTED)
stages = [
    ("Data", ["pe-01 and its", "interfaces,", "addresses, IS-IS,", "LDP, MP-BGP,", "sessions, VRFs"], None),
    ("GraphQL query", ["Reads the data", "of one device"], "pe.gql"),
    ("Transform", ["Python that renders", "a Jinja2 template", "with the data"], "pe_arista_eos.j2"),
    ("Artifact", ["The EOS", "configuration", "of pe-01"], "pe-arista-eos"),
]
for i, (title, detail, code) in enumerate(stages):
    x = 20 + i * 134
    last = i == len(stages) - 1
    body += box(x, 62, 118, 126, stroke=TEAL, fill=TEAL if last else "white", rx=10)
    body += text(x + 12, 84, title, 12.5, 700, "white" if last else INK)
    body += lines(x + 12, 104, detail, size=11, fill="white" if last else MUTED, gap=15)
    if code:
        body += f'<text x="{x + 12}" y="177" font-size="10.5" font-family="{MONO}" fill="{"white" if last else SLATE}">{escape(code)}</text>'
    if not last:
        body += path(f"M{x + 120} 125 H{x + 132}", marker="arrow")
body += box(20, 204, 520, 58, stroke="none", fill=TEAL_BG, rx=8)
body += text(34, 225, "The artifact definition pe-arista-eos-config ties them together:", 12, 600, INK)
body += text(34, 243, "for each device of the group pe_arista_eos, run the transform pe_arista_eos.", 11.5, 400, MUTED)
body += lines(20, 284, [
    "One transform for each platform: Arista EOS, Cisco IOS XR, Juniper Junos, Nokia SR OS and SR Linux,",
    "the customer routers, the SD-WAN edges, and the containerlab topology of the backbone.",
], size=11, fill=MUTED)
write(
    "config-pipeline.svg",
    310,
    "How a configuration is generated",
    "Example: pe-01, an Arista EOS PE router. The data of pe-01 in Infrahub, its interfaces, addresses, IS-IS, LDP, MP-BGP, sessions "
    "and VRFs, is read by the GraphQL query pe.gql. The transform, Python that renders the Jinja2 template pe_arista_eos.j2 with that "
    "data, produces the artifact pe-arista-eos: the EOS configuration of pe-01. The artifact definition pe-arista-eos-config ties them "
    "together: for each device of the group pe_arista_eos, run the transform pe_arista_eos. There is one transform for each platform, "
    "Arista EOS, Cisco IOS XR, Juniper Junos, Nokia SR OS and SR Linux, and for the customer routers, the SD-WAN edges and the "
    "containerlab topology of the backbone.",
    body,
)


# 7a. One part of a configuration, from the query to the artifact ---------------------------------
# The query and the template are excerpts of queries/config/pe.gql and templates/pe_arista_eos.j2 of infrahub-demo-sp,
# and the values are those of pe-01 in objects/datasets/financial/60_backbone.yml.
NET = "#3B5BDB"
LEVEL = ORANGE


def code(x, y, rows, size=11, gap=16):
    """Lines of code; a row is a string, or a list of (text, colour) parts."""
    out = ""
    for i, row in enumerate(rows):
        parts = [(row, INK)] if isinstance(row, str) else row
        spans = "".join(f'<tspan fill="{fill}">{escape(s)}</tspan>' for s, fill in parts)
        out += f'<text x="{x}" y="{y + i * gap}" font-size="{size}" font-family="{MONO}" xml:space="preserve">{spans}</text>'
    return out


def panel(x, y, w, h, title, source):
    """A box with a title, and the file or node it shows in the font of code."""
    return box(x, y, w, h) + text(x + 14, y + 22, title, 12.5, 700) + kind(x + w - 14, y + 22, source)


CODE_W = 760
body = text(20, 28, "How pe-01 gets its IS-IS configuration", 14, 700)
body += text(20, 46, "The query reads the data of pe-01, and the template writes it as configuration lines. One colour for each value.", 11.5, 400, MUTED)
body += panel(16, 62, 420, 188, "GraphQL query", "queries/config/pe.gql")
body += code(30, 108, [
    "query PE($device: String!) {",
    [("  …", SLATE)],
    "  MplsIsisProcess(device__name__value: $device) {",
    "    edges {",
    "      node {",
    "        area_id { value }",
    [("        level { value }", LEVEL)],
    [("        net_id { value }", NET)],
    [("        …", SLATE)],
])
body += path("M438 156 H474", marker="arrow") + text(456, 148, "pe-01", 10.5, 600, MUTED, "middle")
body += panel(476, 62, 268, 188, "Result for pe-01", "shortened")
body += code(490, 108, [
    "area_id  49.0001",
    [("level    ", INK), ("level-2", LEVEL)],
    [("net_id   ", INK), ("49.0001.0100.0000.0001.00", NET)],
])
body += path("M610 252 V268 H226 V286", marker="arrow") + text(418, 263, "the result, as data", 10.5, 600, MUTED, "middle")
body += panel(16, 290, 420, 140, "Jinja2 template", "templates/pe_arista_eos.j2")
body += code(30, 336, [
    "{% set isis = data.MplsIsisProcess.edges[0].node %}",
    [("…", SLATE)],
    "router isis 1",
    [("   net ", INK), ("{{ isis.net_id.value }}", NET)],
    [("   is-type ", INK), ("{{ isis.level.value }}", LEVEL)],
    "   address-family ipv4 unicast",
])
body += path("M438 360 H474", marker="arrow")
body += panel(476, 290, 268, 140, "Configuration of pe-01", "pe-arista-eos")
body += code(490, 336, [
    "router isis 1",
    [("   net ", INK), ("49.0001.0100.0000.0001.00", NET)],
    [("   is-type ", INK), ("level-2", LEVEL)],
    "   address-family ipv4 unicast",
    "!",
])
body += text(16, 458, "The transform pe_arista_eos runs the query for one device, then renders the template with the result as data.", 11.5, 400, MUTED)
write(
    "config-example.svg",
    476,
    "How pe-01 gets its IS-IS configuration",
    "The GraphQL query PE, in queries/config/pe.gql, takes the variable device and reads MplsIsisProcess for that device: its area_id, "
    "level and net_id. For pe-01, the result is the area 49.0001, the level level-2 and the NET 49.0001.0100.0000.0001.00. The Jinja2 "
    "template templates/pe_arista_eos.j2 sets isis to the first MplsIsisProcess of the data, then writes router isis 1, net followed by "
    "isis.net_id.value, is-type followed by isis.level.value, and address-family ipv4 unicast. The configuration of pe-01, the artifact "
    "pe-arista-eos, reads: router isis 1, net 49.0001.0100.0000.0001.00, is-type level-2, address-family ipv4 unicast. The transform "
    "pe_arista_eos runs the query for one device, then renders the template with the result as data.",
    body,
    CODE_W,
)


# 7b. An artifact definition and its group ----------------------------------------------------------
def document(x, y):
    """A file icon, with its top left corner at (x, y)."""
    return path(f"M{x} {y} h7 l4 4 v10 h-11 Z M{x + 7} {y} v4 h4", stroke=TEAL, width=1.3)


body = text(20, 28, "One configuration for each router of the group", 14, 700)
body += text(20, 46, "Example: the artifact definition pe-arista-eos-config", 11.5, 400, MUTED)
body += box(16, 64, 136, 230)
body += text(30, 86, "Group", 12.5, 700)
body += f'<text x="30" y="103" font-size="10.5" font-family="{MONO}" fill="{TEAL}">pe_arista_eos</text>'
for i in range(8):
    cx, cy = 54 + (i % 2) * 60, 128 + (i // 2) * 42
    body += pe(cx, cy, r=11) + text(cx, cy + 25, f"pe-0{i + 1}", 10.5, 600, INK, "middle")
body += path("M154 179 H168", marker="arrow")
body += panel(170, 110, 250, 138, "Artifact definition", ".infrahub.yml")
body += code(184, 156, [
    "- name: pe-arista-eos-config",
    "  artifact_name: pe-arista-eos",
    "  content_type: text/plain",
    [("  targets: pe_arista_eos", TEAL)],
    "  transformation: pe_arista_eos",
    [("  parameters: {device: name__value}", ORANGE)],
], size=10, gap=15)
body += path("M422 179 H436", marker="arrow")
body += box(438, 64, 106, 230)
body += text(452, 86, "Artifacts", 12.5, 700)
body += f'<text x="452" y="103" font-size="10" font-family="{MONO}" fill="{SLATE}">pe-arista-eos</text>'
for i in range(8):
    y = 120 + i * 21
    body += document(454, y) + text(474, y + 11, f"pe-0{i + 1}", 11, 400, INK)
body += box(16, 310, 528, 66, stroke="none", fill=TEAL_BG, rx=8)
body += lines(30, 332, [
    "For each router of the group, Infrahub runs the transformation pe_arista_eos with",
    "device set to the name of the router, such as pe-01, and saves the result as the",
    "artifact pe-arista-eos of that router.",
], size=11.5, fill=INK)
body += lines(16, 400, [
    "The Add PE form of the service portal puts a new router in the group of its platform,",
    "so Infrahub generates its configuration as well. Other definitions work the same way, such",
    "as ce-arista-eos-config for the customer routers of the group ce_arista_eos.",
], size=11, fill=MUTED)
write(
    "artifact-groups.svg",
    450,
    "One configuration for each router of the group",
    "The group pe_arista_eos holds the eight PE routers pe-01 to pe-08. The artifact definition pe-arista-eos-config, in the file "
    ".infrahub.yml of the demo, reads: artifact_name pe-arista-eos, content_type text/plain, targets pe_arista_eos, transformation "
    "pe_arista_eos, parameters device set to name__value. The result is one artifact pe-arista-eos for each router, pe-01 to pe-08. "
    "For each router of the group, Infrahub runs the transformation pe_arista_eos with device set to the name of the router, such as "
    "pe-01, and saves the result as the artifact pe-arista-eos of that router. The Add PE form of the service portal puts a new router "
    "in the group of its platform, so Infrahub generates its configuration as well. Other definitions work the same way, such as "
    "ce-arista-eos-config for the customer routers of the group ce_arista_eos.",
    body,
)


# 8. How a Generator runs -------------------------------------------------------------------------
body = text(20, 28, "How a Generator runs", 14, 700)
body += text(20, 46, "Example: the L3VPN Generator, on the branch of a request", 11.5, 400, MUTED)
steps = [
    ("Event", ["An L3VPN joins", "the group l3vpns"]),
    ("Trigger rule", ["On any branch", "but main, runs", "the Generator"]),
    ("Generator", ["Runs the query", "l3vpn, then its", "Python code"]),
    ("Network data", ["VRF, customer AS,", "ports, addresses,", "BGP sessions"]),
]
for i, (title, detail) in enumerate(steps):
    x = 20 + i * 134
    last = i == len(steps) - 1
    body += box(x, 62, 118, 98, stroke=TEAL, fill=TEAL if last else "white", rx=10)
    body += text(x + 12, 84, title, 12.5, 700, "white" if last else INK)
    body += lines(x + 12, 104, detail, size=11, fill="white" if last else MUTED, gap=15)
    if not last:
        body += path(f"M{x + 120} 111 H{x + 132}", marker="arrow")
body += box(20, 174, 520, 44, stroke="none", fill=TEAL_BG, rx=8)
body += lines(34, 192, [
    "Each run saves everything the service needs and deletes what an earlier run created",
    "that the service no longer needs, so running it again gives the same result.",
], size=11.5, fill=INK)
body += text(20, 244, "The Generators that trigger rules run", 12, 700, INK)
generators = [
    ("generate_l3vpn", "group l3vpns", "trigger rules, on the branch of the request"),
    ("generate_pe", "group pe_onboardings", "a trigger rule, on the branch of the request"),
]
for i, (name, target, start) in enumerate(generators):
    y = 266 + i * 20
    body += f'<text x="20" y="{y}" font-size="11" font-weight="700" font-family="{MONO}" fill="{INK}">{escape(name)}</text>'
    body += text(140, y, target, 11, 400, MUTED)
    body += text(290, y, f"run by {start}", 11, 400, MUTED)
write(
    "generator-flow.svg",
    300,
    "How a Generator runs",
    "Example: the L3VPN Generator, on the branch of a request. An event: an L3VPN joins the group l3vpns. A trigger rule, on any "
    "branch but main, runs the Generator. The Generator runs the query l3vpn, then its Python code. It creates the network data: the "
    "VRF, the customer AS, ports, addresses and BGP sessions. Each run saves everything the service needs and deletes what an earlier "
    "run created that the service no longer needs, so running it again gives the same result. The Generators that trigger rules "
    "run: generate_l3vpn, for the group l3vpns, run by trigger rules on the branch of the request; generate_pe, for the group "
    "pe_onboardings, run by a trigger rule on the branch of the request.",
    body,
)


# The backbone of the financial dataset, one picture for each layer -------------------------------
ISIS = "#2E7D32"
LDP = "#B26B00"
BGP = "#3B5BDB"
PURPLE = "#7356C4"
PURPLE_BG = "#EEE9FA"
FAINT = "#C9D3D9"

# Position, city, and whether the labels go above the router.
ROUTERS = {
    "pe-01": (135, 165, "London", False),
    "pe-02": (205, 105, "Frankfurt", True),
    "pe-03": (205, 225, "Amsterdam", False),
    "pe-04": (280, 105, "Paris", True),
    "pe-05": (280, 225, "Madrid", False),
    "pe-06": (355, 105, "Milan", True),
    "pe-07": (355, 225, "Dublin", False),
    "pe-08": (425, 165, "Zurich", False),
}
# objects/datasets/financial/60_backbone.yml of infrahub-demo-sp
CORE_LINKS = [
    ("pe-01", "pe-02"), ("pe-01", "pe-03"), ("pe-02", "pe-03"), ("pe-02", "pe-04"), ("pe-02", "pe-05"),
    ("pe-03", "pe-04"), ("pe-03", "pe-05"), ("pe-04", "pe-05"), ("pe-04", "pe-06"), ("pe-04", "pe-07"),
    ("pe-05", "pe-06"), ("pe-05", "pe-07"), ("pe-06", "pe-07"), ("pe-06", "pe-08"), ("pe-07", "pe-08"),
]
# objects/datasets/financial/65_ce.yml: customer router, position, its PE, and its customer colours.
CUSTOMER_ROUTERS = [
    ("ce-trading-lon", 50, 120, "pe-01", ORANGE, ORANGE_BG, True),
    ("ce-ib-lon", 50, 210, "pe-01", PURPLE, PURPLE_BG, False),
    ("ce-trading-zrh", 510, 120, "pe-08", ORANGE, ORANGE_BG, True),
    ("ce-ib-zrh", 510, 210, "pe-08", PURPLE, PURPLE_BG, False),
]
LSP_EXAMPLE = ["pe-01", "pe-02", "pe-04", "pe-06", "pe-08"]


def xy(name):
    return ROUTERS[name][0], ROUTERS[name][1]


def router_labels(name, sub, sub_color=MUTED):
    x, y, _, above = ROUTERS[name]
    weight = 400 if sub_color == MUTED else 600
    if above:
        return text(x, y - 37, sub, 10, weight, sub_color, "middle") + text(x, y - 24, name, 11, 700, INK, "middle")
    return text(x, y + 30, name, 11, 700, INK, "middle") + text(x, y + 43, sub, 10, weight, sub_color, "middle")


def mesh_line(a, b, stroke, width, opacity):
    (x1, y1), (x2, y2) = xy(a), xy(b)
    # Routers in one row would hide a straight line behind the router between them, so those lines bend.
    if y1 == y2 and abs(x2 - x1) > 100 and a != "pe-01":
        bend = 40 if y1 < 165 else -45
        d = f"M{x1} {y1} Q{(x1 + x2) / 2} {y1 + bend} {x2} {y2}"
    else:
        d = f"M{x1} {y1} L{x2} {y2}"
    return f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{width}" stroke-dasharray="5 4" opacity="{opacity}"/>'


def legend(items, y):
    out, x = "", 20
    for stroke, label, dashed, width in items:
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        out += f'<line x1="{x}" y1="{y - 4}" x2="{x + 26}" y2="{y - 4}" stroke="{stroke}" stroke-width="{width}"{dash}/>'
        out += text(x + 32, y, label, 10.5, 400, INK)
        x += 44 + len(label) * 5.6
    return out


def topology(name, title, subtitle, layer, legend_rows, desc):
    body = text(20, 24, title, 14, 700) + text(20, 42, subtitle, 11, 400, MUTED)
    customers = layer in ("sessions", "as")
    if layer == "as":
        body += box(98, 52, 364, 230, stroke=TEAL, fill=TEAL_BG, rx=18, width=1.5)
        body += text(112, 72, "AS 65000", 12, 700, TEAL)
        for ce_name, x, y, _, stroke, fill, above in CUSTOMER_ROUTERS:
            body += box(x - 46, y - 44 if above else y - 22, 92, 66, stroke=stroke, fill=fill, dash=True, rx=12, width=1.2)
    link_color = {"backbone": TEAL, "isis": ISIS, "ldp": LDP}.get(layer, FAINT)
    link_width = 3 if layer in ("backbone", "isis") else 2.5 if layer == "ldp" else 2
    for a, b in CORE_LINKS:
        (x1, y1), (x2, y2) = xy(a), xy(b)
        body += path(f"M{x1} {y1} L{x2} {y2}", stroke=link_color, width=link_width)
    if layer == "backbone":
        body += path("M135 165 L205 105", stroke=ORANGE, width=3.5)
        body += text(163, 128, "10.1.0.0/31", 10, 600, ORANGE, "end")
    if layer == "ldp":
        points = " L".join(f"{xy(n)[0]} {xy(n)[1] - 9}" for n in LSP_EXAMPLE)
        body += f'<path d="M{points}" fill="none" stroke="{LDP}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" opacity="0.35"/>'
    if layer in ("mpbgp", "sessions", "as"):
        names = list(ROUTERS)
        strong = layer == "mpbgp"
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                body += mesh_line(a, b, BGP, 1.4 if strong else 1, 0.75 if strong else 0.35)
    if customers:
        for ce_name, x, y, pe_name, stroke, fill, above in CUSTOMER_ROUTERS:
            px, py = xy(pe_name)
            body += path(f"M{px} {py} L{x} {y}", stroke=stroke, width=3)
            body += ce(x, y, stroke=stroke, fill=fill)
            label_y = y - 18 if above else y + 26
            body += text(x, label_y, ce_name, 10, 700, INK, "middle")
    for router, (x, y, city, _) in ROUTERS.items():
        body += pe(x, y, r=14, stroke=TEAL)
        sub = f"10.0.0.{router[-1]}" if layer in ("backbone", "isis") else city
        body += router_labels(router, sub)
    for i, row in enumerate(legend_rows):
        body += legend(row, 300 + i * 18)
    write(name, 300 + len(legend_rows) * 18 + 6, title, desc, body)


topology(
    "topo-backbone.svg",
    "mpls-backbone-1: 8 PE routers, 15 core links",
    "Under each router, the address of its Loopback0. Each core link is a /31 from 10.1.0.0/16.",
    "backbone",
    [[(TEAL, "core link", False, 3), (ORANGE, "the core link 10.1.0.0/31, between pe-01 and pe-02", False, 3.5)]],
    "The backbone mpls-backbone-1: 8 PE routers and 15 core links. pe-01 in London, 10.0.0.1, links to pe-02 in Frankfurt "
    "and pe-03 in Amsterdam. pe-02 and pe-03 link to each other and to pe-04 in Paris and pe-05 in Madrid. pe-04 and pe-05 "
    "link to each other and to pe-06 in Milan and pe-07 in Dublin. pe-06 and pe-07 link to each other and to pe-08 in Zurich. "
    "Each router has a Loopback0 address from 10.0.0.1 to 10.0.0.8. Each core link is a /31 from 10.1.0.0/16, such as "
    "10.1.0.0/31 between pe-01 and pe-02.",
)
topology(
    "topo-isis.svg",
    "IS-IS: level 2, area 49.0001",
    "IS-IS runs on the 15 core links and on each Loopback0, so every PE router has a route to every loopback.",
    "isis",
    [[(ISIS, "IS-IS adjacency on a core link", False, 3)]],
    "IS-IS, level 2, in the area 49.0001. IS-IS runs on each of the 15 core links of the 8 PE routers and on each Loopback0, "
    "from 10.0.0.1 to 10.0.0.8, so every PE router has a route to the loopback of every other PE router.",
)
topology(
    "topo-ldp.svg",
    "LDP: labels for the paths between loopbacks",
    "LDP runs on the 15 core links, from the Loopback0 of each PE router.",
    "ldp",
    [[(LDP, "LDP on a core link", False, 2.5)],
     [(LDP, "for example, a path from pe-01 to pe-08 along shortest IS-IS paths", False, 7)]],
    "LDP runs on each of the 15 core links of the 8 PE routers, with the Loopback0 of each router as its transport "
    "address, and gives the labels of the paths between loopbacks. For example, a label-switched path from pe-01 in London "
    "to pe-08 in Zurich goes through pe-02, pe-04 and pe-06, one of the shortest IS-IS paths.",
)
topology(
    "topo-mpbgp.svg",
    "MP-BGP: iBGP between the loopbacks of every pair of PE routers",
    "28 pairs, stored as 56 sessions in Infrahub, one for each end. They carry VPNv4 and VPNv6 in AS 65000.",
    "mpbgp",
    [[(BGP, "iBGP session, VPNv4 and VPNv6", True, 1.4), (FAINT, "core link", False, 2)]],
    "MP-BGP: an iBGP session between the loopbacks of every pair of the 8 PE routers, 28 pairs, stored as 56 sessions in "
    "Infrahub, one for each end. The sessions carry VPNv4 and VPNv6, in AS 65000. The sessions do not follow the core links: "
    "IS-IS and LDP carry them between the loopbacks.",
)
topology(
    "topo-sessions.svg",
    "BGP sessions: iBGP in the backbone, eBGP to the customers",
    "Each session is stored once for each end: 56 iBGP sessions, and 8 eBGP sessions for the 4 L3VPN sites.",
    "sessions",
    [[(BGP, "iBGP between PE routers", True, 1), (ORANGE, "eBGP, trading-floor-vpn", False, 3),
      (PURPLE, "eBGP, ib-advisory-vpn", False, 3)]],
    "The BGP sessions of the sandbox. The 8 PE routers have iBGP sessions with each other, 56 when each end counts once. "
    "pe-01 in London has eBGP sessions with the customer routers ce-trading-lon, for trading-floor-vpn, and ce-ib-lon, for "
    "ib-advisory-vpn. pe-08 in Zurich has eBGP sessions with ce-trading-zrh and ce-ib-zrh. Each eBGP session is stored once "
    "for each end: 8 for the 4 L3VPN sites.",
)
topology(
    "topo-as.svg",
    "Autonomous systems",
    "The PE routers share AS 65000. The customer routers of an L3VPN share the customer AS of the L3VPN.",
    "as",
    [[(ORANGE, "customer AS of trading-floor-vpn", True, 1.2), (PURPLE, "customer AS of ib-advisory-vpn", True, 1.2)]],
    "The 8 PE routers share the AS 65000 of the backbone. The customer routers of trading-floor-vpn, ce-trading-lon and "
    "ce-trading-zrh, share the customer AS of that L3VPN, and the customer routers of ib-advisory-vpn, ce-ib-lon and "
    "ce-ib-zrh, share the customer AS of theirs. The L3VPN Generator takes each customer AS from customer_asn_pool. The "
    "eBGP sessions between the PE routers and the customer routers cross from one AS to the other.",
)


# Where the values of each pool go, on the backbone of the financial dataset --------------------
GREEN = ISIS
PINK = "#BE185D"
POOLS = [
    # number, colour, pool, its range, what it gives
    (1, GREEN, "pe_loopback_pool", "10.0.0.0/24", "the /32 of the Loopback0 of a new PE"),
    (2, TEAL, "backbone_p2p_pool", "10.1.0.0/16", "a /31 for each core link of a new PE"),
    (3, ORANGE, "pe_ce_pool", "10.100.0.0/16", "a /30 for each PE-CE link of an L3VPN"),
    (4, PURPLE, "customer_asn_pool", "65100 to 65199", "the customer AS of each L3VPN"),
    (5, LDP, "vpn_id_pool", "200 to 9999", "the VPN ID of a new L3VPN, in the RD of its VRF"),
    (6, PINK, "vlan_pool_<customer>", "100-199, 200-299", "a VLAN for the LAN port of each customer router"),
]
POOL_COLOR = {number: color for number, color, *_ in POOLS}


def pool_badge(number, x, y):
    return f'<circle cx="{x}" cy="{y}" r="8.5" fill="{POOL_COLOR[number]}" stroke="white" stroke-width="1.5"/>' + text(
        x, y + 3.8, str(number), 10, 700, "white", "middle"
    )


body = text(20, 24, "Where the values of each pool go", 14, 700)
body += text(20, 42, "Each number marks where a pool gives its values.", 11, 400, MUTED)
for ce_name, x, y, _, _, _, above in CUSTOMER_ROUTERS:  # (4) the customer AS of each customer router
    body += box(x - 46, y - 44 if above else y - 34, 92, 76, stroke=PURPLE, fill=PURPLE_BG, dash=True, rx=12, width=1.2)
for a, b in CORE_LINKS:  # (2) the core links
    (x1, y1), (x2, y2) = xy(a), xy(b)
    body += path(f"M{x1} {y1} L{x2} {y2}", stroke=TEAL, width=2.5)
for ce_name, x, y, pe_name, *_ in CUSTOMER_ROUTERS:  # (3) the PE-CE links
    px, py = xy(pe_name)
    body += path(f"M{px} {py} L{x} {y}", stroke=ORANGE, width=3)
    body += ce(x, y, stroke=SLATE, fill=SLATE_BG)
for ce_name, x, y, _, _, _, above in CUSTOMER_ROUTERS:
    body += text(x, y - 18 if above else y + 26, ce_name, 10, 700, INK, "middle")
    # (6) the VLAN of the LAN port, on the side of the router away from its name
    pill_y = y + 15 if above else y - 30
    body += box(x - 17, pill_y, 34, 15, stroke=PINK, fill="#FCE7F3", rx=7.5, width=1.2)
    body += text(x, pill_y + 11, "VLAN", 9, 700, PINK, "middle")
for router, (x, y, _, _) in ROUTERS.items():  # (1) the loopbacks
    body += pe(x, y, r=14, stroke=TEAL)
    body += router_labels(router, f"10.0.0.{router[-1]}", GREEN)
for router in ("pe-01", "pe-08"):  # (5) the VRFs of the L3VPNs, on the PE routers of the sites
    x, y = xy(router)
    body += box(x - 16, y - 37, 32, 16, stroke=LDP, fill="#FFF4E0", rx=8, width=1.2)
    body += text(x, y - 25.5, "VRF", 9.5, 700, LDP, "middle")
body += pool_badge(1, 171, 64) + pool_badge(2, 178, 118) + pool_badge(3, 92, 142)
body += pool_badge(4, 12, 80) + pool_badge(5, 453, 136) + pool_badge(6, 22, 187)
for i, (number, color, name, source, gives) in enumerate(POOLS):
    y = 300 + i * 19
    body += pool_badge(number, 28, y - 4)
    body += f'<text x="44" y="{y}" font-size="10.5" font-weight="700" font-family="{MONO}" fill="{INK}">{escape(name)}</text>'
    body += text(176, y, source, 10.5, 400, MUTED)
    body += text(270, y, gives, 10.5, 400, INK)
write(
    "topo-pools.svg",
    300 + len(POOLS) * 19 + 4,
    "Where the values of each pool go",
    "The backbone of 8 PE routers and its 4 customer routers, numbered where each resource pool gives its values. "
    "1, pe_loopback_pool, 10.0.0.0/24: the /32 of the Loopback0 of a new PE, under each router from 10.0.0.1 to 10.0.0.8. "
    "2, backbone_p2p_pool, 10.1.0.0/16: a /31 for each core link of a new PE. "
    "3, pe_ce_pool, 10.100.0.0/16: a /30 for each link between a PE router and a customer router of an L3VPN. "
    "4, customer_asn_pool, 65100 to 65199: the customer AS of each L3VPN, around the customer routers. "
    "5, vpn_id_pool, 200 to 9999: the VPN ID of a new L3VPN, in the route distinguisher of its VRF on pe-01 and pe-08. "
    "6, vlan_pool_markets_trading, 100 to 199, and vlan_pool_investment_banking, 200 to 299: a VLAN for the LAN port of "
    "each customer router of that customer.",
    body,
)


# 8a. A Generator definition and its group ------------------------------------------------------------
# The definition is generate_l3vpn of .infrahub.yml in infrahub-demo-sp; the members are those of the group l3vpns in the financial dataset.
body = text(20, 28, "What a Generator definition ties together", 14, 700)
body += text(20, 46, "Example: generate_l3vpn, from .infrahub.yml in the Git repository of the demo", 11.5, 400, MUTED)
body += box(16, 64, 170, 210)
body += text(30, 86, "Group", 12.5, 700)
body += f'<text x="30" y="104" font-size="10.5" font-family="{MONO}" fill="{TEAL}">l3vpns</text>'
for i, member in enumerate(["trading-floor-vpn", "ib-advisory-vpn"]):
    y = 120 + i * 36
    body += box(30, y, 142, 26, stroke=TEAL, fill=TEAL_BG, rx=6, width=1)
    body += f'<text x="40" y="{y + 17}" font-size="10.5" font-family="{MONO}" fill="{INK}">{member}</text>'
body += lines(30, 214, ["and each L3VPN that a", "request of the service", "portal adds"], size=11, fill=MUTED, gap=14)
body += path("M188 169 H204", marker="arrow")
body += panel(206, 64, 318, 210, "Generator definition", ".infrahub.yml")
body += code(220, 112, [
    "- name: generate_l3vpn",
    [("  file_path: generators/generate_l3vpn.py", PURPLE)],
    [("  targets: l3vpns", TEAL)],
    [("  query: l3vpn", NET)],
    [("  class_name: L3VpnGenerator", PURPLE)],
    "  execute_in_proposed_change: false",
    [("  parameters:", ORANGE)],
    [("    name: name__value", ORANGE)],
], size=10.5, gap=16)
body += path("M526 169 H542", marker="arrow")
body += box(544, 64, 200, 210)
body += text(558, 86, "For each member", 12.5, 700)
for n, color, y, rows in [
    (1, NET, 112, ["Runs the query l3vpn, with", "name set to the member,", "such as trading-floor-vpn"]),
    (2, PURPLE, 172, ["Runs the Python class", "L3VpnGenerator"]),
    (3, TEAL, 218, ["Saves the VRF, ports,", "addresses and BGP", "sessions on the branch"]),
]:
    body += badge(566, y - 4, n, color) + lines(584, y, rows, size=11, fill=INK, gap=14)
body += box(16, 290, 728, 48, stroke="none", fill=TEAL_BG, rx=8)
body += lines(30, 310, [
    "execute_in_proposed_change: false: a proposed change does not run generate_l3vpn. The trigger rules",
    "of the next step run it on the branch of the request instead.",
], size=11.5, fill=INK)
body += text(16, 362, "generate_pe works the same way for the group pe_onboardings.", 11, 400, MUTED)
write(
    "generator-definition.svg",
    380,
    "What a Generator definition ties together",
    "Example: the Generator definition generate_l3vpn, from .infrahub.yml in the Git repository of the demo. Its group, l3vpns, holds "
    "trading-floor-vpn, ib-advisory-vpn and each L3VPN that a request of the service portal adds. The definition reads: file_path "
    "generators/generate_l3vpn.py, targets l3vpns, query l3vpn, class_name L3VpnGenerator, execute_in_proposed_change false, and the "
    "parameter name set to name__value. For each member of the group, Infrahub runs the query l3vpn with name set to the member, such as "
    "trading-floor-vpn, then runs the Python class L3VpnGenerator, which saves the VRF, ports, addresses and BGP sessions on the branch. "
    "Because execute_in_proposed_change is false, a proposed change does not run generate_l3vpn; the trigger rules run it on the branch "
    "of the request instead. generate_pe works the same way for the group pe_onboardings.",
    body,
    CODE_W,
)


# 8b. The trigger rules -----------------------------------------------------------------------------------
# The rules and actions of objects/events/00_triggers.yml in infrahub-demo-sp.
body = text(20, 28, "What runs a Generator on the branch of a request", 14, 700)
body += text(20, 46, "The three trigger rules of the demo, from objects/events/00_triggers.yml", 11.5, 400, MUTED)
for x, heading in [(16, "Event"), (262, "Trigger rule"), (556, "Action")]:
    body += text(x, 72, heading, 11, 700, SLATE)
rules = [
    (84, ["An L3VPN joins", "the group l3vpns"], "trigger-l3vpn-generator", "CoreGroupTriggerRule", "group l3vpns, member added"),
    (168, ["A site is added to or", "removed from an L3VPN"], "trigger-l3vpn-generator-sites-changed", "CoreNodeTriggerRule", "ServiceL3Vpn updated, relationship sites"),
    (262, ["A PE request joins the", "group pe_onboardings"], "trigger-pe-generator", "CoreGroupTriggerRule", "group pe_onboardings, member added"),
]
for y, event, name, rule_kind, detail in rules:
    body += box(16, y, 220, 72, stroke=SLATE, fill=SLATE_BG)
    body += lines(30, y + 31, event, size=12, fill=INK, gap=16, weight=600)
    body += path(f"M238 {y + 36} H260", marker="arrow")
    body += box(262, y, 268, 72)
    body += f'<text x="276" y="{y + 23}" font-size="10.5" font-weight="700" font-family="{MONO}" fill="{INK}">{name}</text>'
    body += kind(276, y + 41, rule_kind, anchor="start")
    body += text(276, y + 59, detail, 11, 400, MUTED)
    body += path(f"M532 {y + 36} H554", marker="arrow")


def action(y, h, name, generator):
    out = box(556, y, 188, h, fill=TEAL_BG)
    mid = y + h / 2
    out += f'<text x="570" y="{mid - 14}" font-size="10.5" font-weight="700" font-family="{MONO}" fill="{INK}">{name}</text>'
    out += text(570, mid + 3, "runs the Generator", 11, 400, MUTED)
    out += f'<text x="570" y="{mid + 20}" font-size="11" font-weight="700" font-family="{MONO}" fill="{TEAL}">{generator}</text>'
    return out


body += action(84, 156, "run-l3vpn-generator", "generate_l3vpn")
body += action(262, 72, "run-pe-generator", "generate_pe")
body += box(16, 352, 728, 48, stroke="none", fill=TEAL_BG, rx=8)
body += lines(30, 372, [
    "branch_scope: other_branches: the rules fire on every branch but main, such as the service/… branch of a request.",
    "Infrahub runs the Generator for the node of the event, which must be a member of the group of the Generator.",
], size=11.5, fill=INK)
body += lines(16, 424, [
    "Two rules share one action: creating an L3VPN adds it to the group, but editing the sites of an L3VPN changes no",
    "membership, so a second rule watches its sites.",
], size=11, fill=MUTED)
write(
    "trigger-rules.svg",
    456,
    "What runs a Generator on the branch of a request",
    "The three trigger rules of the demo, from objects/events/00_triggers.yml. First: when an L3VPN joins the group l3vpns, the "
    "CoreGroupTriggerRule trigger-l3vpn-generator, for a member added to the group l3vpns, runs the action run-l3vpn-generator. "
    "Second: when a site is added to or removed from an L3VPN, the CoreNodeTriggerRule trigger-l3vpn-generator-sites-changed, for an "
    "update of the relationship sites of a ServiceL3Vpn, runs the same action, run-l3vpn-generator, which runs the Generator "
    "generate_l3vpn. Third: when a PE request joins the group pe_onboardings, the CoreGroupTriggerRule trigger-pe-generator runs the "
    "action run-pe-generator, which runs the Generator generate_pe. All three have branch_scope other_branches: they fire on every "
    "branch but main, such as the service/… branch of a request. Infrahub runs the Generator for the node of the event, which must be "
    "a member of the group of the Generator. Two rules share one action: creating an L3VPN adds it to the group, but editing the sites "
    "of an L3VPN changes no membership, so a second rule watches its sites.",
    body,
    CODE_W,
)


# Where the prefixes of the IPAM go, on the backbone of the financial dataset ----------------------
# The prefixes and addresses that objects/datasets/financial of infrahub-demo-sp sets; the /30s come from pe_ce_pool, so no /30 is named.
IPAM = [
    # number, colour, prefix or namespace, what it holds
    (1, GREEN, "10.0.0.0/24", "the Loopback0 of each PE router, 10.0.0.1 to 10.0.0.8"),
    (2, LDP, "10.0.1.0/24", "the Loopback0 of each customer router, 10.0.1.1 to 10.0.1.4"),
    (3, TEAL, "10.1.0.0/16", "a /31 for each core link, such as 10.1.0.0/31: pe-01 .0, pe-02 .1"),
    (4, BGP, "10.100.0.0/16", "a /30 for each PE-CE link: the PE takes its .1, the customer router its .2"),
    (5, ORANGE, "vrf-trading-floor-vpn", "the namespace of the LAN of each site of trading-floor-vpn"),
    (6, PURPLE, "vrf-ib-advisory-vpn", "the namespace of the LAN of each site of ib-advisory-vpn"),
]
IPAM_COLOR = {number: color for number, color, *_ in IPAM}
# The loopback of each customer router, from objects/datasets/financial/65_ce.yml, and its LAN, from 80_l3vpn.yml.
CUSTOMER_ADDRESSES = {
    "ce-trading-lon": ("10.0.1.1", "10.200.10.0/24"),
    "ce-ib-lon": ("10.0.1.2", "10.200.30.0/24"),
    "ce-trading-zrh": ("10.0.1.3", "10.200.20.0/24"),
    "ce-ib-zrh": ("10.0.1.4", "10.200.40.0/24"),
}


def ipam_badge(number, x, y):
    return f'<circle cx="{x}" cy="{y}" r="8.5" fill="{IPAM_COLOR[number]}" stroke="white" stroke-width="1.5"/>' + text(
        x, y + 3.8, str(number), 10, 700, "white", "middle"
    )


body = text(20, 24, "Where the prefixes of the IPAM go", 14, 700)
body += text(20, 42, "Each number marks where a prefix gives its addresses, as in the list below the drawing.", 11, 400, MUTED)
for a, b in CORE_LINKS:  # (3) the core links, one /31 each
    (x1, y1), (x2, y2) = xy(a), xy(b)
    body += path(f"M{x1} {y1} L{x2} {y2}", stroke=TEAL, width=2.5)
body += path("M135 165 L205 105", stroke=TEAL, width=4.5)
for ce_name, x, y, pe_name, stroke, fill, above in CUSTOMER_ROUTERS:  # (4) the PE-CE links, one /30 each
    px, py = xy(pe_name)
    body += path(f"M{px} {py} L{x} {y}", stroke=BGP, width=3)
for ce_name, x, y, _, stroke, fill, above in CUSTOMER_ROUTERS:
    loopback, lan = CUSTOMER_ADDRESSES[ce_name]
    body += ce(x, y, stroke=stroke, fill=fill)
    # (2) the loopback under the name, and (5) or (6) the LAN, in the namespace of its L3VPN, further out
    name_y, loopback_y, pill_y = (y - 30, y - 18, y - 60) if above else (y + 26, y + 39, y + 46)
    body += text(x, name_y, ce_name, 10, 700, INK, "middle")
    body += text(x, loopback_y, loopback, 10, 600, LDP, "middle")
    body += box(x - 41, pill_y, 82, 17, stroke=stroke, fill=fill, rx=8.5, width=1.2)
    body += text(x, pill_y + 12, lan, 9.5, 700, stroke, "middle")
for router, (x, y, _, _) in ROUTERS.items():  # (1) the loopbacks of the PE routers
    body += pe(x, y, r=14, stroke=TEAL)
    body += router_labels(router, f"10.0.0.{router[-1]}", GREEN)
body += ipam_badge(1, 171, 64) + ipam_badge(2, 92, 102) + ipam_badge(3, 182, 126) + ipam_badge(4, 92, 142)
body += ipam_badge(5, 457, 69) + ipam_badge(6, 457, 264)
for i, (number, color, name, holds) in enumerate(IPAM):
    y = 300 + i * 19
    body += ipam_badge(number, 28, y - 4)
    body += f'<text x="44" y="{y}" font-size="10.5" font-weight="700" font-family="{MONO}" fill="{INK}">{escape(name)}</text>'
    body += text(190, y, holds, 10.5, 400, INK)
body += lines(20, 300 + len(IPAM) * 19 + 8, [
    "1 to 4 are in the namespace default. Each L3VPN has a namespace of its own for its LANs, so two",
    "customers can use the same addresses. The gateway of each LAN, its .1, is on the customer router.",
], size=10.5, fill=MUTED, gap=14)
write(
    "topo-ipam.svg",
    300 + len(IPAM) * 19 + 34,
    "Where the prefixes of the IPAM go",
    "The backbone of 8 PE routers and its 4 customer routers, numbered where each prefix gives its addresses. "
    "1, 10.0.0.0/24: the Loopback0 of each PE router, 10.0.0.1 on pe-01 to 10.0.0.8 on pe-08. "
    "2, 10.0.1.0/24: the Loopback0 of each customer router: 10.0.1.1 on ce-trading-lon, 10.0.1.2 on ce-ib-lon, "
    "10.0.1.3 on ce-trading-zrh and 10.0.1.4 on ce-ib-zrh. "
    "3, 10.1.0.0/16: a /31 for each of the 15 core links, such as 10.1.0.0/31 between pe-01, with .0, and pe-02, with .1. "
    "4, 10.100.0.0/16: a /30 for each link between a PE router and a customer router; the PE router takes its .1 and the "
    "customer router its .2. "
    "5, the namespace vrf-trading-floor-vpn: the LANs of trading-floor-vpn, 10.200.10.0/24 on ce-trading-lon and "
    "10.200.20.0/24 on ce-trading-zrh. "
    "6, the namespace vrf-ib-advisory-vpn: the LANs of ib-advisory-vpn, 10.200.30.0/24 on ce-ib-lon and 10.200.40.0/24 on "
    "ce-ib-zrh. 1 to 4 are in the namespace default. Each L3VPN has a namespace of its own for its LANs, so two customers "
    "can use the same addresses. The gateway of each LAN, its .1, is on the customer router.",
    body,
)


# 9. What each field of the forms of the service portal adds to the backbone -----------------------------
# The examples are values a visitor could enter: no picture names a value that a pool gives, since it can differ between deployments.
SITES = [("pe-01", 50, 165, "acme-lon", "192.168.10.0/24"), ("pe-08", 510, 165, "acme-zrh", "192.168.20.0/24")]
NEW_PE = (505, 225)
UPLINKS = ["pe-07", "pe-08"]


def form_picture(name, title, subtitle, notes, desc, chosen=(), back="", under="", over=""):
    """The backbone of the financial dataset, its core links faint, with what a form adds drawn over it."""
    body = text(20, 24, title, 14, 700) + text(20, 42, subtitle, 11, 400, MUTED) + back
    for a, b in CORE_LINKS:
        (x1, y1), (x2, y2) = xy(a), xy(b)
        body += path(f"M{x1} {y1} L{x2} {y2}", stroke=FAINT, width=2)
    body += under
    for router, (x, y, city, _) in ROUTERS.items():
        if router in chosen:
            body += f'<circle cx="{x}" cy="{y}" r="22" fill="{ORANGE_BG}"/>'
        body += pe(x, y, r=14, stroke=TEAL)
        body += router_labels(router, city, ORANGE if router in chosen else MUTED)
    body += over
    body += lines(20, 304, notes, size=10.5, fill=MUTED, gap=14)
    write(name, 304 + len(notes) * 14 + 4, title, desc, body)


def l3vpn_sites(linked=False, subnets=False, labels=False):
    """The two customer sites of the example, dashed because the request does not create their routers."""
    out = ""
    for pe_name, x, y, site_name, subnet in SITES:
        px, py = xy(pe_name)
        out += path(f"M{px} {py} L{x} {y}", stroke=ORANGE, width=3 if linked else 2, dash=not linked)
        out += ce(x, y, dash=True)
        out += text(x, y - 20, site_name, 10, 700, INK, "middle")
        mid = (x + px) / 2
        if labels:
            out += text(mid, y - 6, "/30", 10, 700, ORANGE, "middle") + text(mid, y + 17, "eBGP", 10, 700, ORANGE, "middle")
        if subnets:
            out += box(x - 43, y + 21, 86, 17, stroke=ORANGE, fill=ORANGE_BG, rx=8.5, width=1.2)
            out += text(x, y + 33, subnet, 9.5, 700, ORANGE, "middle")
    return out


def autonomous_systems():
    out = box(110, 52, 340, 228, stroke=TEAL, fill=TEAL_BG, rx=18, width=1.5) + text(124, 72, "AS 65000", 12, 700, TEAL)
    for _, x, y, _, _ in SITES:
        out += box(x - 46, y - 34, 92, 78, stroke=ORANGE, fill="white", dash=True, rx=12, width=1.2)
        out += text(x, y - 40, "customer AS", 10, 600, ORANGE, "middle")
    return out


form_picture(
    "l3vpn-form-sites.svg",
    "Site 1 on pe-01, site 2 on pe-08",
    "Example: the L3VPN acme-prod. Each site connects to the PE router you choose for it.",
    ["Each site needs a PE router of its own. The customer routers, dashed, belong to the customer:",
     "the request does not create them in Infrahub."],
    "The backbone of 8 PE routers, with the two sites of an example L3VPN named acme-prod: the site acme-lon connects to "
    "pe-01 in London, and the site acme-zrh to pe-08 in Zurich. Each site needs a PE router of its own. The customer routers "
    "of the sites belong to the customer, and the request does not create them in Infrahub.",
    chosen=("pe-01", "pe-08"),
    under=l3vpn_sites(),
)
form_picture(
    "l3vpn-form-subnet.svg",
    "The customer subnet of each site",
    "Example: 192.168.10.0/24 behind acme-lon, 192.168.20.0/24 behind acme-zrh.",
    ["The portal saves both subnets in the IPAM namespace vrf-acme-prod, which it creates for the",
     "L3VPN, so they can overlap the addresses of other customers."],
    "The two sites of the example L3VPN acme-prod, with their customer subnets: 192.168.10.0/24 behind the site acme-lon, on "
    "pe-01 in London, and 192.168.20.0/24 behind the site acme-zrh, on pe-08 in Zurich. The portal saves both subnets in the "
    "IPAM namespace vrf-acme-prod, which it creates for the L3VPN, so they can overlap the addresses of other customers.",
    chosen=("pe-01", "pe-08"),
    under=l3vpn_sites(subnets=True),
)
form_picture(
    "l3vpn-form-routing.svg",
    "PE-CE routing: eBGP",
    "The Generator links each site to its PE router on a /30 from pe_ce_pool, and runs eBGP over it.",
    ["Solid orange: each PE-CE link, with eBGP between AS 65000 and the customer AS.",
     "The customer AS comes from customer_asn_pool, unless you enter a BGP peer ASN. A static or a",
     "connected site gets no BGP session: a static site keeps the routes you list."],
    "The two sites of the example L3VPN acme-prod with eBGP. The L3VPN Generator links the site acme-lon to pe-01 and the "
    "site acme-zrh to pe-08, each on a /30 from pe_ce_pool, and creates an eBGP session over each link, between the AS 65000 "
    "of the PE routers and the customer AS. The customer AS comes from customer_asn_pool, unless you enter a BGP peer ASN. "
    "A static or a connected site gets no BGP session: a static site keeps the routes you list.",
    chosen=("pe-01", "pe-08"),
    back=autonomous_systems(),
    under=l3vpn_sites(linked=True, subnets=True),
)
vrf = ""
for pe_name in ("pe-01", "pe-08"):
    px, py = xy(pe_name)
    vrf += box(px - 44, py - 42, 88, 17, stroke=TEAL, fill=TEAL_BG, rx=8.5, width=1.2)
    vrf += text(px, py - 30, "VRF acme-prod", 9.5, 700, TEAL, "middle")
mp_bgp = f'<path d="M135 165 L425 165" fill="none" stroke="{BGP}" stroke-width="2" stroke-dasharray="5 4"/>'
mp_bgp += box(212, 171, 136, 18, stroke="none", fill="white", rx=4) + text(280, 184, "MP-BGP, VPNv4", 10, 700, BGP, "middle")
form_picture(
    "l3vpn-form-result.svg",
    "What the L3VPN Generator adds to the backbone",
    "The VRF acme-prod on pe-01 and pe-08, with the route target 65000:<VPN ID>.",
    ["MP-BGP between the loopbacks of pe-01 and pe-08 carries the routes of the VRF, and LDP labels",
     "carry its traffic across the backbone. The VPN ID comes from vpn_id_pool."],
    "The example L3VPN acme-prod once the L3VPN Generator has run on the branch of the request. The VRF acme-prod is on "
    "pe-01 in London and pe-08 in Zurich, with the route target 65000 followed by the VPN ID, which comes from vpn_id_pool. "
    "Each site links to its PE router on a /30, with eBGP. MP-BGP between the loopbacks of pe-01 and pe-08 carries the "
    "routes of the VRF, and LDP labels carry its traffic across the backbone.",
    chosen=("pe-01", "pe-08"),
    under=l3vpn_sites(linked=True, subnets=True, labels=True) + mp_bgp,
    over=vrf,
)


def new_pe(dash=True):
    x, y = NEW_PE
    out = f'<circle cx="{x}" cy="{y}" r="22" fill="{ORANGE_BG}"/>' + pe(x, y, r=14, stroke=ORANGE, dash=dash)
    return out + text(x, y + 30, "pe-09", 11, 700, INK, "middle") + text(x, y + 43, "Dublin", 10, 600, ORANGE, "middle")


def uplinks(color=ORANGE, label=True):
    out = ""
    for router in UPLINKS:
        (x1, y1), (x2, y2) = NEW_PE, xy(router)
        out += path(f"M{x1} {y1} L{x2} {y2}", stroke=color, width=3)
    if label:
        out += text(472, 190, "/31", 10, 700, color) + text(430, 241, "/31", 10, 700, color, "middle")
    return out


form_picture(
    "pe-form-router.svg",
    "pe-09, a new PE router in Dublin",
    "Example: the name, site, platform and device type describe the router.",
    ["The Generator gives its Loopback0 a /32 from pe_loopback_pool. The router links to the backbone",
     "through the uplinks you pick next."],
    "The backbone of 8 PE routers, with an example new PE router named pe-09 in Dublin, not linked to the backbone yet. The "
    "PE Generator gives its Loopback0 a /32 from pe_loopback_pool. The router links to the backbone through the uplinks the "
    "visitor picks.",
    over=new_pe(),
)
form_picture(
    "pe-form-uplinks.svg",
    "Uplinks: a core link to each PE router you pick",
    "Example: pe-07 and pe-08. Each core link gets a /31 from backbone_p2p_pool.",
    ["Pick two to four PE routers of the backbone. Each core link has a port on each end."],
    "The example new PE router pe-09 in Dublin, with two uplinks: a core link to pe-07 in Dublin and one to pe-08 in Zurich. "
    "Each core link gets a /31 from backbone_p2p_pool, and a port on each end. The visitor picks two to four PE routers of "
    "the backbone.",
    chosen=UPLINKS,
    under=uplinks(),
    over=new_pe(),
)
ibgp = ""
for router in ROUTERS:
    (x1, y1), (x2, y2) = NEW_PE, xy(router)
    ibgp += f'<path d="M{x1} {y1} L{x2} {y2}" fill="none" stroke="{BGP}" stroke-width="1.2" stroke-dasharray="5 4" opacity="0.6"/>'
form_picture(
    "pe-form-result.svg",
    "What the PE Generator adds to the backbone",
    "IS-IS and LDP on the new core links, and iBGP between pe-09 and every PE router.",
    ["With MP-BGP to every PE router, pe-09 can carry L3VPNs. The portal then renders the configurations",
     "again, those of the other PE routers included, and opens the proposed change."],
    "The example new PE router pe-09 in Dublin once the PE Generator has run on the branch of the request. IS-IS and LDP run "
    "on its core links to pe-07 and pe-08, and pe-09 has iBGP sessions with every PE router of the backbone, which carry "
    "VPNv4 and VPNv6, so pe-09 can carry L3VPNs. The portal then renders the configurations again, those of the other PE "
    "routers included, and opens the proposed change.",
    chosen=UPLINKS,
    under=ibgp + uplinks(ISIS, label=False),
    over=new_pe(dash=False),
)


# 10. The main picture of the demo-sp tour: the picture of the documentation, with the service portal above it ----------
# scripts/demo-sp.svg is a copy of docs/docs/img/demo-sp.svg in infrahub-sandbox-pipelines, 900 x 665.
source = (Path(__file__).parent / "demo-sp.svg").read_text(encoding="utf-8")
drawing = source[source.index("<g "):source.rindex("</svg>")]
source_desc = unescape(source[source.index('<desc id="desc">') + len('<desc id="desc">'):source.index("</desc>")])
BAND = 92
PORTAL_X = 457  # between the two customers of the legend, above the backbone, whose box starts at y 93
body = box(PORTAL_X - 150, 14, 300, 58, stroke=SLATE, fill=SLATE_BG, rx=12)
body += text(PORTAL_X, 38, "Service portal", 16, 700, INK, "middle")
body += text(PORTAL_X, 58, "Create L3VPN · Create SD-WAN · Add PE", 12.5, 400, MUTED, "middle")
body += path(f"M{PORTAL_X} 74 V{BAND + 91}", stroke=SLATE, width=2, marker="arrow-slate")
body += text(PORTAL_X + 10, 100, "each request opens a branch in Infrahub", 12, 600, SLATE)
body += f'<g transform="translate(0 {BAND})">{drawing}</g>'
write(
    "demo-sp.svg",
    665 + BAND,
    "Service Provider sandbox: service portal, backbone and customer services",
    "The service portal, with the forms Create L3VPN, Create SD-WAN and Add PE: each request opens a branch in Infrahub. "
    "Below it, " + source_desc[0].lower() + source_desc[1:],
    body,
    width=900,
)


# 11. The Get around part: branches, the parts of the model, and the YAML behind them -------------------
# 11a. Why a request works on its own branch, with the example the pictures of the forms use.
body = text(20, 28, "Each request works on its own branch", 14, 700)
body += text(20, 46, "Example: the L3VPN acme-prod, requested in the service portal", 11.5, 400, MUTED)
MAIN_Y, BRANCH_Y, FORK_X, MERGE_X = 100, 172, 110, 470
body += path(f"M24 {MAIN_Y} H536", width=3)
body += text(24, MAIN_Y - 12, "main", 12.5, 700, TEAL)
body += text((FORK_X + MERGE_X) / 2, MAIN_Y - 12, "main does not change until the merge", 11.5, 400, MUTED, "middle", italic=True)
body += text(510, MAIN_Y - 12, "acme-prod in main", 11, 600, TEAL, "middle")
body += path(f"M{FORK_X} {MAIN_Y} C{FORK_X} {BRANCH_Y}, {FORK_X + 20} {BRANCH_Y}, {FORK_X + 50} {BRANCH_Y} H{MERGE_X - 50} "
             f"C{MERGE_X - 20} {BRANCH_Y}, {MERGE_X} {BRANCH_Y}, {MERGE_X} {MAIN_Y + 6}", stroke=ORANGE, width=3, marker="arrow-orange")
body += text(FORK_X + 8, 134, "branch service/l3vpn-acme-prod", 12, 700, ORANGE)
body += text(MERGE_X + 8, 140, "Merge", 12, 700, TEAL)
for cx, title, detail in [
    (190, "The request", ["L3VPN acme-prod", "and its two sites"]),
    (300, "The Generator", ["VRF, ports, /30s,", "BGP sessions"]),
    (410, "Review", ["diff, checks,", "configurations"]),
]:
    body += badge(cx, BRANCH_Y, [190, 300, 410].index(cx) + 1, ORANGE)
    body += text(cx, BRANCH_Y + 30, title, 12, 600, INK, "middle")
    body += lines(cx, BRANCH_Y + 46, detail, size=11, anchor="middle", gap=14)
body += box(16, 250, 528, 74, stroke="none", fill=TEAL_BG, rx=8)
body += lines(30, 272, [
    "• Nothing reaches main until someone reviews the change and merges it.",
    "• Each request has its own branch, so requests made at the same time do not mix.",
    "• A branch that is not merged changes nothing in main.",
], size=11.5, fill=INK, gap=18)
write(
    "branches.svg",
    340,
    "Each request works on its own branch",
    "Example: the L3VPN acme-prod, requested in the service portal. A branch named service/l3vpn-acme-prod starts from main. "
    "On it: 1. the request, the L3VPN acme-prod and its two sites; 2. the Generator adds the VRF, ports, /30s and BGP sessions; "
    "3. review of the diff, the checks and the configurations. Then the branch is merged into main, which now holds acme-prod. "
    "main does not change until the merge. Nothing reaches main until someone reviews the change and merges it. Each request "
    "has its own branch, so requests made at the same time do not mix. A branch that is not merged changes nothing in main.",
    body,
)

# 11b. What Infrahub holds, in general terms, so every Infrahub tour can show it: it names nothing of a demo.
def block(x, y, w, h, title, rows, filled=False):
    ink, muted = ("white", "white") if filled else (INK, MUTED)
    out = box(x, y, w, h, fill=TEAL if filled else "white")
    return out + text(x + 12, y + 24, title, 13, 700, ink) + lines(x + 12, y + 44, rows, size=11.5, fill=muted, gap=15)


BW, GAP = 118, 18
flow = [
    ("Schema", ["Node types,", "defined in YAML"]),
    ("Data", ["Nodes and their", "relationships,", "on branches"]),
    ("Transforms", ["Turn data into", "configurations"]),
    ("Artifacts", ["Configurations", "for your tools"]),
]
body = ""
for i, (title, rows) in enumerate(flow):
    x = 16 + i * (BW + GAP)
    body += block(x, 16, BW, 90, title, rows, filled=i == len(flow) - 1)
    if i < len(flow) - 1:
        body += path(f"M{x + BW + 1} 61 H{x + BW + GAP - 2}", marker="arrow")
body += block(40, 150, 170, 70, "Generators", ["Create data from a", "service request"])
body += block(226, 150, 294, 70, "IPAM and resource managers", ["Prefixes and IP addresses, and pools", "that hand out the next free one"])
body += path("M150 148 L196 110", marker="arrow") + path("M330 148 L236 110", marker="arrow")
write(
    "infrahub-overview.svg",
    236,
    "What is in Infrahub",
    "A schema defines the node types in YAML. The data holds the nodes and their relationships, on branches. Transforms turn the data "
    "into configurations, the artifacts, for your tools. Below the data, Generators create data from a service request, and IPAM and "
    "resource managers hold prefixes and IP addresses, and pools that hand out the next free one.",
    body,
)

# 11c. The menu and the schema that defines its items, an excerpt of schemas/sp/service_l3vpn.yml and the labels of menus/menu.yml.
body = box(16, 16, 300, 214)
body += kind(30, 38, "schemas/sp/service_l3vpn.yml", "start")
body += code(30, 66, [
    "nodes:",
    [("  - name: L3Vpn", TEAL)],
    [("    namespace: Service", TEAL)],
    "    attributes:",
    "      - name: name",
    "        kind: Text",
    "    relationships:",
    [("      - name: sites", ORANGE)],
    [("        peer: ServiceL3VpnSite", ORANGE)],
], size=12, gap=18)
body += box(356, 16, 188, 124, stroke=SLATE)
body += text(372, 42, "Service Catalog", 12.5, 700)
body += box(364, 52, 172, 26, stroke=TEAL, fill=TEAL_BG, rx=6) + text(384, 70, "L3 VPNs", 12.5, 700, TEAL)
body += text(384, 98, "SD-WAN", 12.5, 400, MUTED)
body += text(372, 126, "Backbone", 12.5, 700)
body += path("M148 80 C250 80, 290 65, 360 65", marker="arrow")
body += text(356, 166, "In the database", 10.5, 600, MUTED)
body += box(356, 176, 76, 44, rx=8) + text(394, 203, "L3 VPN", 12, 700, INK, "middle")
body += box(470, 176, 74, 44, rx=8) + text(507, 203, "L3VPN Site", 12, 700, INK, "middle")
body += path("M434 198 H466", stroke=ORANGE, marker="arrow-orange") + text(451, 190, "sites", 10.5, 700, ORANGE, "middle")
write(
    "menu-schema.svg",
    246,
    "A schema file defines the items of the menu",
    "The schema file schemas/sp/service_l3vpn.yml defines the node type L3Vpn in the namespace Service, with the attribute name, of "
    "kind Text, and the relationship sites to ServiceL3VpnSite. An arrow links the type to the item L3 VPNs of the menu, under "
    "Service Catalog, beside SD-WAN and above Backbone. In the database, an L3 VPN is linked by sites to an L3VPN Site.",
    body,
)


# 12. What a resource manager does, in general terms: the pools of the demo are in topo-pools.svg.
body = box(16, 16, 300, 128)
body += text(30, 40, "Pool", 13, 700) + text(30, 57, "A range of prefixes, addresses or numbers", 10.5, 400, SLATE)
CELL, STEP, NEXT = 30, 36, 3
for i in range(7):
    x = 30 + i * STEP
    used, nxt = i < NEXT, i == NEXT
    body += box(x, 72, CELL, 26, stroke=ORANGE if nxt else SLATE, fill=ORANGE_BG if nxt else SLATE_BG if used else "white", rx=5,
                width=2 if nxt else 1)
body += text(30 + 7 * STEP - 2, 90, "…", 12, 400, SLATE)
body += box(30, 112, 12, 12, stroke=SLATE, fill=SLATE_BG, rx=3) + text(48, 122, "in use", 11, 400, MUTED)
body += box(104, 112, 12, 12, stroke=ORANGE, fill=ORANGE_BG, rx=3) + text(122, 122, "next free", 11, 400, MUTED)
body += path("M318 85 H352", stroke=ORANGE, marker="arrow-orange")
body += box(356, 56, 188, 58, stroke=ORANGE, rx=10)
body += text(370, 80, "A new link, router or", 12, 700) + text(370, 96, "service gets that value", 12, 700)
body += text(16, 172, "The pool records each value it gives, so it never gives one twice.", 12, 600, TEAL)
kinds = [("IP prefixes", "a /30 for each link"), ("IP addresses", "a loopback for each router"), ("Numbers", "VLAN IDs, AS numbers")]
KW, KGAP = 168, 12
for i, (title, example) in enumerate(kinds):
    x = 16 + i * (KW + KGAP)
    body += box(x, 188, KW, 54, rx=8) + text(x + 12, 210, title, 12.5, 700) + text(x + 12, 228, example, 11, 400, MUTED)
write(
    "resource-manager.svg",
    258,
    "What a resource manager does",
    "A pool holds a range of prefixes, addresses or numbers. Some values of the range are in use; the pool gives the next free one "
    "to a new link, router or service. The pool records each value it gives, so it never gives one twice. A pool can hold IP "
    "prefixes, such as a /30 for each link, IP addresses, such as a loopback for each router, or numbers, such as VLAN IDs and AS numbers.",
    body,
)


# 13. The three levels of intent, after the slide "Intent exists at three levels" of the OpsMill decks, with an L3VPN of this sandbox.
LEVELS = [
    ("Service", "What do I want?", "An L3VPN between London and Zurich", "#effafb", "#63cdd4", "Service Catalog", "trading-floor-vpn"),
    ("Technical", "What does that mean?", "A VRF, PE-CE /30s and BGP sessions", "#ecf0f7", "#426db1", "Backbone, IPAM, Inventory", "VRF, prefixes, sessions"),
    ("Component", "What does each router get?", "Its configuration", "#f2e9f3", "#78258a", "Artifacts", "the configuration of pe-01"),
]
STEPS = [("Generate", "Generator generate_l3vpn, in Python"), ("Translate", "Transform pe_arista_eos, Python and Jinja2")]
body = text(346, 28, "In this sandbox", 11, 700, SLATE)
BAND_H, BAND_GAP, TOP = 64, 46, 38
for i, (name, question, example, fill, stroke, where, sample) in enumerate(LEVELS):
    y = TOP + i * (BAND_H + BAND_GAP)
    body += box(16, y, 314, BAND_H, stroke=stroke, fill=fill, rx=10, width=2)
    body += text(30, y + 26, name, 15, 700) + text(30 + len(name) * 9.6 + 10, y + 26, question, 11.5, 400, "#706791")
    body += text(30, y + 47, example, 12, 400, INK)
    body += text(346, y + 26, where, 12, 700, INK) + code(346, y + 45, [[(sample, SLATE)]], size=10.5)
    if i < len(STEPS):
        step, how = STEPS[i]
        arrow_top = y + BAND_H + 4
        body += path(f"M44 {arrow_top} V{arrow_top + BAND_GAP - 10}", stroke=SLATE, width=2.5, marker="arrow-slate")
        body += text(60, arrow_top + 18, step, 12.5, 700, INK) + text(60, arrow_top + 33, how, 11, 400, LEVELS[i + 1][4])
write(
    "intent-levels.svg",
    TOP + 3 * BAND_H + 2 * BAND_GAP + 14,
    "Intent at three levels",
    "Service: what do I want? An L3VPN between London and Zurich; in this sandbox, in the Service Catalog, such as trading-floor-vpn. "
    "Generate: the Generator generate_l3vpn, in Python, turns it into the technical level. Technical: what does that mean? A VRF, "
    "PE-CE /30s and BGP sessions; in this sandbox, under Backbone, IPAM and Inventory. Translate: the transform pe_arista_eos, Python "
    "and Jinja2, turns it into the component level. Component: what does each router get? Its configuration; in this sandbox, the "
    "artifacts, such as the configuration of pe-01.",
    body,
)
