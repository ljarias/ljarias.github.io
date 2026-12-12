'''Normaliza referencias propias del portal conservando otros sitios GitHub Pages.'''
from __future__ import annotations

import re

PORTAL_HOST = "ariasdatalab.com"
PORTAL_URL = f"https://{PORTAL_HOST}"
LEGACY_HOST = "ljarias.github.io"
# El primer segmento identifica las rutas propias en el dominio compartido.
PORTAL_PATHS = {
    "acerca", "arias-data-lab", "assets", "aula-inteligente", "banco-problemas-caribe",
    "carteriva_monitor_v2.html", "cronicas", "docs", "experiencias", "herramientas",
    "ia-al-dia", "index.html", "institucional", "observatorio-ia", "portafolio",
    "proyectos", "robots.txt", "sitemap.xml", "telemetria",
}
DATED_ROUTE = re.compile(r"/\d{4}/\d{2}/\d{2}(?:/|$)")
PORTAL_REFERENCE = re.compile(
    r"(?<![\w.@/+:-])"
    r"(?:(?P<scheme>https?://|//)(?P<authority>[^/?#\s<>()\[\]\"',;]+)"
    r"|(?P<bare_host>ljarias\.github\.io|(?:www\.)?ariasdatalab\.com))"
    r"(?=$|[/#?\s<>()\[\]\"',;]|\.(?=\s|$))"
    r"(?P<path>/[^?#\s<>()\[\]\"']*)?"
    r"(?P<suffix>[?#][^\s<>()\[\]\"']*)?",
    flags=re.IGNORECASE,
)


def canonicalize_portal_urls(text: str) -> str:
    def replace_reference(match: re.Match[str]) -> str:
        host = match["authority"] or match["bare_host"]
        path = match["path"] or ""
        suffix = match["suffix"] or ""
        trailing_dot = "." if host.endswith(".") and not (path or suffix) else ""
        host = host.removesuffix(trailing_dot).lower()
        if host not in (LEGACY_HOST, PORTAL_HOST, f"www.{PORTAL_HOST}"):
            return match[0]
        first_segment = path.split("/", 2)[1].rstrip(".,;:") if path else ""
        if (
            host == LEGACY_HOST
            and first_segment
            and first_segment not in PORTAL_PATHS
            and not DATED_ROUTE.match(path)
        ):
            return match[0]
        base = PORTAL_URL if match["scheme"] else PORTAL_HOST
        return base + path + suffix + trailing_dot

    return PORTAL_REFERENCE.sub(replace_reference, text)
