"""Generate the desktop and mobile SVGs from the original project marks."""

from base64 import b64encode
from functools import cache
from html import escape
from pathlib import Path


DOCS = Path(__file__).resolve().parent
ICONS = {
    "proxmox": "proxmox.svg",
    "caddy": "caddy.png",
    "adguard": "adguard-home.svg",
    "keycloak": "keycloak.svg",
    "jellyfin": "jellyfin.svg",
    "rootcamp": "root-camp.svg",
    "grafana": "grafana.svg",
    "prometheus": "prometheus.svg",
    "terraform": "terraform.svg",
    "ansible": "ansible.svg",
}
SERVICES = (
    (("keycloak",), "Identité", "Keycloak · oauth2-proxy"),
    (("jellyfin",), "Média", "Jellyfin · GPU NVENC"),
    (("rootcamp",), "Applications", "Root Camp"),
    (("prometheus", "grafana"), "Surveillance", "Prometheus · Grafana"),
)
OPERATIONS = (
    (("terraform", "ansible"), "Administration", "Terraform · Ansible"),
    (("proxmox",), "Sauvegardes des VM", "Planification · rétention Proxmox"),
)
DEFS = """<defs>
  <linearGradient id="background" x2="1" y2="1" gradientUnits="objectBoundingBox">
    <stop stop-color="#12243a"/>
    <stop offset="1" stop-color="#0b1423"/>
  </linearGradient>
  <marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4"
          viewBox="0 0 8 8" markerUnits="userSpaceOnUse" orient="auto">
    <path d="M1 1l5 3-5 3" fill="none" stroke="#77abc9" stroke-width="1.5"
          stroke-linejoin="round" stroke-linecap="round"/>
  </marker>
</defs>
<style>
  text { font-family: system-ui, -apple-system, "Segoe UI", "DejaVu Sans", sans-serif; }
  .brand { fill: #f0f6ff; font-size: 24px; font-weight: 720; letter-spacing: -.5px; }
  .heading { fill: #eff5ff; font-size: 21px; font-weight: 680; letter-spacing: -.35px; }
  .description { fill: #b6cadd; font-size: 16px; }
  .pill-text { fill: #dceeff; font-size: 16px; font-weight: 620; text-anchor: middle; }
  .section-text { fill: #b9d1e6; font-size: 17px; font-weight: 680; }
  .path { fill: none; stroke: #77abc9; stroke-width: 1.65; stroke-linecap: round; stroke-linejoin: round; }
  .arrow { marker-end: url(#arrow); }
  .dashed { stroke-dasharray: 4 5; }
  .mobile .heading { font-size: 22px; }
  .mobile .description { font-size: 16px; }
  .mobile .pill-text { font-size: 18px; }
  .mobile .section-text { font-size: 21px; }
</style>"""


@cache
def image_url(name):
    file = DOCS / "icons" / ICONS[name]
    mime = "image/png" if file.suffix == ".png" else "image/svg+xml"
    return f"data:{mime};base64,{b64encode(file.read_bytes()).decode('ascii')}"


def rect(x, y, width, height, radius, fill, border="none"):
    return (
        f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" '
        f'fill="{fill}" stroke="{border}"/>'
    )


def text(x, y, label, style):
    return f'<text x="{x}" y="{y}" class="{style}">{escape(label)}</text>'


def icon(x, y, name, size=42):
    pad = round(size * 0.17)
    inner = size - 2 * pad
    return (
        rect(x, y, size, size, 10, "#eaf1f8")
        + f'<image x="{x + pad}" y="{y + pad}" width="{inner}" height="{inner}" '
        f'href="{image_url(name)}" preserveAspectRatio="xMidYMid meet"/>'
    )


def path(points, style=""):
    return f'<path d="{points}" class="path {style}"/>'


def pill(x, y, width, height, label):
    return (
        rect(x, y, width, height, height / 2, "#1a3148", "#3b607c")
        + text(x + width / 2, y + height / 2 + 5.5, label, "pill-text")
    )


def horizontal(x, y, width, height, logos, title, caption, fill="#152940"):
    logo_size = 42
    step = logo_size + 8
    text_x = x + 17 + step * len(logos) + 4
    center = y + height / 2
    return (
        rect(x, y, width, height, 15, fill, "#304a63")
        + "".join(icon(x + 16 + step * index, center - logo_size / 2, logo, logo_size)
                  for index, logo in enumerate(logos))
        + text(text_x, center - 3, title, "heading")
        + text(text_x, center + 22, caption, "description")
    )


def service(x, y, width, logos, title, caption):
    return (
        rect(x, y, width, 126, 16, "#14263a", "#2d445c")
        + "".join(icon(x + 16 + 49 * index, y + 15, logo) for index, logo in enumerate(logos))
        + text(x + 16, y + 82, title, "heading")
        + text(x + 16, y + 107, caption, "description")
    )


def mobile_gateway(x, logo, title, caption):
    return (
        rect(x, 151, 214, 111, 15, "#152940", "#304a63")
        + icon(x + 16, 164, logo, 34)
        + text(x + 16, 227, title, "heading")
        + text(x + 16, 250, caption, "description")
    )


def brand(x, y):
    return icon(x, y, "proxmox", 44) + text(x + 57, y + 28, "Proxmox VE", "brand")


def desktop():
    body = [
        rect(32, 90, 1056, 331, 20, "#0e1e30", "#233b51"),
        brand(40, 26),
        pill(386, 29, 164, 40, "Accès web"),
        pill(836, 29, 200, 40, "Réseau domestique"),
        *(path(f"M{x} 69V104", "arrow") for x in (468, 936)),
        path("M468 187V225 M428 225H956"),
        path("M428 225H164V255", "arrow dashed"),
        *(path(f"M{x} 225V255", "arrow") for x in (428, 692, 956)),
        horizontal(316, 108, 304, 78, ("caddy",), "Caddy", "TLS · routage web"),
        horizontal(794, 108, 284, 78, ("adguard",), "AdGuard Home", "DNS · DHCP"),
        *(service(40 + 264 * i, 260, 248, *details) for i, details in enumerate(SERVICES)),
        text(40, 459, "Exploitation", "section-text"),
        '<path d="M156 453H1080" stroke="#30455b"/>',
        horizontal(40, 479, 510, 102, *OPERATIONS[0], fill="#142d34"),
        horizontal(570, 479, 510, 102, *OPERATIONS[1], fill="#142d34"),
    ]
    return 1120, 620, body


def mobile():
    body = [
        rect(15, 134, 490, 493, 20, "#0e1e30", "#233b51"),
        brand(24, 21),
        pill(22, 82, 214, 42, "Accès web"),
        pill(284, 82, 214, 42, "Réseau domestique"),
        *(path(f"M{x} 124V147", "arrow") for x in (129, 391)),
        path("M129 263V289H260V533"),
        path("M260 382H239", "arrow dashed"),
        path("M260 382H281", "arrow"),
        *(path(f"M260 533H{x}", "arrow") for x in (239, 281)),
        '<circle cx="260" cy="382" r="2.6" fill="#77abc9"/>',
        '<circle cx="260" cy="533" r="2.6" fill="#77abc9"/>',
        mobile_gateway(22, "caddy", "Caddy", "TLS · routage web"),
        mobile_gateway(284, "adguard", "AdGuard Home", "DNS · DHCP"),
        *(service(22 + (i % 2) * 262, 319 + (i // 2) * 151, 214, *details)
          for i, details in enumerate(SERVICES)),
        text(24, 664, "Exploitation", "section-text"),
        '<path d="M185 658H496" stroke="#30455b"/>',
        horizontal(24, 686, 472, 92, *OPERATIONS[0], fill="#142d34"),
        horizontal(24, 792, 472, 92, *OPERATIONS[1], fill="#142d34"),
    ]
    return 520, 910, body


def render(filename, layout, style):
    width, height, body = layout()
    lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" class="{style}" role="img" aria-labelledby="title description">',
        '<title id="title">Architecture actuelle du Homelab ESADO</title>',
        '<desc id="description">Caddy ouvre les accès web aux services. AdGuard Home dessert le réseau domestique. '
        'L’administration et les sauvegardes des VM sont gérées sur Proxmox.</desc>',
        DEFS,
        rect(0.5, 0.5, width - 1, height - 1, 25, "url(#background)", "#263e57"),
        *body,
        "</svg>",
    ]
    (DOCS / filename).write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    render("architecture-portfolio.svg", desktop, "desktop")
    render("architecture-portfolio-mobile.svg", mobile, "mobile")
