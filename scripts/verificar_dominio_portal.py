#!/usr/bin/env python3
'''Verifica el dominio del portal y la indexación en un build Jekyll sin red.'''
from __future__ import annotations

import argparse
import json
from struct import unpack
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

from dominio_portal import PORTAL_HOST, PORTAL_URL, canonicalize_portal_urls

ROOT = Path(__file__).resolve().parents[1]
SITEMAP_NS = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
KEY_PAGES = {
    "/", "/institucional/", "/portafolio/", "/arias-data-lab/productos/",
    "/banco-problemas-caribe/", "/observatorio-ia/", "/ia-al-dia/", "/aula-inteligente/",
}
FALLBACK_IMAGE = "/assets/social/ADL_open-graph_1200x630.png"
SHARE_IMAGES = {
    **dict.fromkeys((
        "/", "/institucional/", "/portafolio/", "/arias-data-lab/productos/",
        "/observatorio-ia/", "/aula-inteligente/", "/cronicas/",
        "/cronicas/el-servidor-del-multiverso/", "/cronicas/de-donde-salio-confortlab/",
        "/cronicas/lab-notes/", "/cronicas/edulab-notes/",
        "/experiencias/justicia-sociedad-ciudadania/",
        "/experiencias/ruta-digital/",
        "/experiencias/leo-argumento-y-mejoro/",
        "/arias-data-lab/productos/acceso-escolar-inem.html",
        "/arias-data-lab/productos/analitica-saber.html",
        "/banco-problemas-caribe/acerca-de.html",
        "/banco-problemas-caribe/guia-documentacion.html",
        "/banco-problemas-caribe/prompt-maestro.html",
        "/proyectos/red-piezometrica/",
        "/proyectos/tablero-icfes-inem/",
        "/experiencias/inem-explora-ia/",
    ), FALLBACK_IMAGE),
    "/ia-al-dia/": "/assets/social/ia-al-dia.png",
    "/banco-problemas-caribe/": "/assets/social/banco.png",
    "/herramientas/constructor-chatbots/": "/assets/social/chatbots.png",
    "/experiencias/chatbots-offline/": "/assets/social/chatbots.png",
    "/cronicas/lab-notes/ni-tanto-que-queme-al-santo/":
        "/assets/cronicas/ln-007/ADL_LN007_open_graph_1200x630.png",
}
CONTACT = "https://www.linkedin.com/company/ariasdatalab/"
CONTACT_PAGES = (
    "/", "/institucional/", "/ia-al-dia/acerca/",
    "/arias-data-lab/productos/acceso-escolar-inem.html",
    "/arias-data-lab/productos/analitica-saber.html",
    "/arias-data-lab/productos/prestamos-saas.html",
)
MASTER_LOGO = "/assets/brand/logo/v4.0/ADL_logo-maestro-color_EDITABLE_v4.0.svg"
NOINDEX_PAGES = {
    "/arias-data-lab/": "/",
    "/acerca/": "/ia-al-dia/acerca/",
    "/telemetria/": "/ia-al-dia/telemetria/",
    "/experiencias/inem-explora-ia/versiones/1.0/": None,
    "/arias-data-lab/productos/prestamos-saas.html": None,
    "/carteriva_monitor_v2.html": None,
    "/cronicas/plantilla-cronica.html": None,
    **{
        f"/2026/{slug}/": f"/ia-al-dia/2026/{slug}/"
        for slug in (
            "09/15/bienvenida", "09/15/ia-al-dia", "09/16/ia-al-dia",
            "09/28/ia-al-dia", "10/04/ia-al-dia", "10/11/ia-al-dia",
        )
    },
}


class PageMetadata(HTMLParser):
    def __init__(self, html: str):
        super().__init__()
        self.canonicals = []
        self.metadata = {}
        self.duplicate_social_tags = set()
        self.urls = []
        self.resources = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "link" and attributes.get("rel") == "canonical":
            self.canonicals.append(attributes.get("href"))
        if tag == "meta":
            key = attributes.get("property") or attributes.get("name")
            if key and key.startswith(("og:", "twitter:")) and key in self.metadata:
                self.duplicate_social_tags.add(key)
            if key:
                self.metadata[key] = attributes.get("content") or ""
        for attr in ("href", "src"):
            value = attributes.get(attr)
            if value:
                self.urls.append(value)
                if attr == "src" or tag == "use" or (tag == "link" and attributes.get("rel") in ("stylesheet", "icon")):
                    self.resources.append(value)


def png_size(path: Path) -> tuple[int, int]:
    with path.open("rb") as image:
        header = image.read(24)
    assert header[:8] == b"\x89PNG\r\n\x1a\n" and header[12:16] == b"IHDR", path
    return unpack(">II", header[16:24])


def verify_source() -> None:
    assert f'url: "{PORTAL_URL}"' in (ROOT / "_config.yml").read_text(encoding="utf-8")
    assert (ROOT / "CNAME").read_text(encoding="utf-8").strip() == PORTAL_HOST
    assert png_size(ROOT / FALLBACK_IMAGE.lstrip("/")) == (1200, 630)
    cases = {
        "http://ljarias.github.io/ia-al-dia/?busca=a%2Fb&orden=1#ultimas": f"{PORTAL_URL}/ia-al-dia/?busca=a%2Fb&orden=1#ultimas",
        "[archivo](https://ljarias.github.io/2026/09/15/bienvenida/#intro)": f"[archivo]({PORTAL_URL}/2026/09/15/bienvenida/#intro)",
        '<a href="//www.ariasdatalab.com/?p=1#ref">': f'<a href="{PORTAL_URL}/?p=1#ref">',
        "Visita ljarias.github.io.": f"Visita {PORTAL_HOST}.",
        "Ver https://ljarias.github.io.": f"Ver {PORTAL_URL}.",
        "https://externo.example/ruta?destino=https://ljarias.github.io/ia-al-dia/":
            "https://externo.example/ruta?destino=https://ljarias.github.io/ia-al-dia/",
        "https://ljarias.github.io/red-piezometrica-corpocesar/?s=1#mapa": "https://ljarias.github.io/red-piezometrica-corpocesar/?s=1#mapa",
        "https://ljarias.github.io/tablero-icfes-inem/": "https://ljarias.github.io/tablero-icfes-inem/",
        "https://otro.example/fuente y ejemplo@ariasdatalab.com": "https://otro.example/fuente y ejemplo@ariasdatalab.com",
    }
    for value, expected in cases.items():
        assert canonicalize_portal_urls(value) == expected, value
    for name in ("generar_aula_inteligente.py", "generar_resumen.py", "generar_infografia.py"):
        source = (ROOT / "scripts" / name).read_text(encoding="utf-8")
        assert "canonicalize_portal_urls(" in source, f"{name} no normaliza las URL propias"


def output_path(built: Path, url_path: str) -> Path:
    path = built / unquote(url_path.lstrip("/"))
    return path / "index.html" if path.is_dir() else path


def verify_build(built: Path) -> None:
    robots = (built / "robots.txt").read_text(encoding="utf-8").splitlines()
    assert "User-agent: *" in robots and f"Sitemap: {PORTAL_URL}/sitemap.xml" in robots
    for excluded in ("AGENTS.md", "AGENTS", "docs/ADL_PROJECT_SHOWCASE_BORRADOR_01.md",
                     "docs/ADL_PROJECT_SHOWCASE_BORRADOR_01", "scripts", "prompts", "data"):
        assert not (built / excluded).exists(), f"Recurso interno en compilación: {excluded}"

    sitemap = ElementTree.parse(built / "sitemap.xml").getroot()
    assert sitemap.tag == f"{{{SITEMAP_NS['s']}}}urlset"
    locations = [node.text for node in sitemap.findall("s:url/s:loc", SITEMAP_NS)]
    assert locations and len(locations) == len(set(locations)), "Sitemap vacío o con entradas repetidas"
    paths = set()
    for url in locations:
        assert url is not None
        location = urlsplit(url)
        assert location.scheme == "https" and location.netloc == PORTAL_HOST, url
        assert not location.query and not location.fragment, url
        path = location.path
        paths.add(path)
        assert not path.startswith(("/assets/", "/docs/", "/scripts/", "/prompts/", "/data/")), url
        page = PageMetadata(output_path(built, path).read_text(encoding="utf-8"))
        assert page.canonicals == [url], (url, page.canonicals)
        assert "noindex" not in page.metadata.get("robots", "").lower(), url
        assert all(canonicalize_portal_urls(value) == value for value in page.urls), url
        assert not any(value.lower().startswith("http://") for value in page.resources), url
        for key in ("og:url", "og:image", "twitter:image"):
            if key in page.metadata:
                value = page.metadata[key]
                assert value.startswith(PORTAL_URL + "/"), (url, key, value)
                if key == "og:url":
                    assert value == url, (url, key, value)
                else:
                    assert output_path(built, urlsplit(value).path).is_file(), (url, key, value)
        assert not page.duplicate_social_tags, (url, page.duplicate_social_tags)
        if path in KEY_PAGES or path in SHARE_IMAGES or "og:url" in page.metadata:
            metadata = page.metadata
            assert metadata.get("og:url") == url, url
            assert metadata.get("twitter:card") == "summary_large_image", url
            for name in ("og:title", "og:description", "twitter:title", "twitter:description"):
                assert metadata.get(name), (url, name)
            assert metadata.get("og:image") and metadata["og:image"] == metadata.get("twitter:image"), url
            assert metadata.get("og:image:alt") and metadata["og:image:alt"] == metadata.get("twitter:image:alt"), url
            if path in SHARE_IMAGES:
                assert metadata["og:image"] == PORTAL_URL + SHARE_IMAGES[path], url
                assert metadata.get("og:image:type") == "image/png", url
                assert metadata.get("og:image:width") == "1200" and metadata.get("og:image:height") == "630", url
                assert png_size(output_path(built, SHARE_IMAGES[path])) == (1200, 630), url
        if path in ("/portafolio/", "/arias-data-lab/productos/"):
            icon_path = "/arias-data-lab/ui-icons.svg"
            assert output_path(built, icon_path).is_file(), url
            for symbol in ("graduation-cap", "building-2", "book-open"):
                assert f"{icon_path}#{symbol}" in page.urls, (url, symbol)

    assert (KEY_PAGES | SHARE_IMAGES.keys()).issubset(paths), paths
    assert any("-aula-inteligente" in path or path.endswith("/aula-inteligente/") and path != "/aula-inteligente/"
               for path in paths), "El sitemap omite las ediciones de Aula Inteligente"
    assert any(path.endswith("/ia-al-dia/") and path != "/ia-al-dia/" for path in paths), (
        "El sitemap omite las ediciones de IA al Día"
    )
    for path, target in NOINDEX_PAGES.items():
        assert path not in paths, f"Ruta no indexable incluida en sitemap: {path}"
        html = output_path(built, path).read_text(encoding="utf-8")
        page = PageMetadata(html)
        assert "noindex" in page.metadata.get("robots", ""), path
        if target:
            assert page.canonicals == [PORTAL_URL + target], (path, page.canonicals)
            assert "location.search+location.hash" in html, path

    for path in CONTACT_PAGES:
        html = output_path(built, path).read_text(encoding="utf-8")
        assert f"@{PORTAL_HOST}" not in html.lower(), path
        assert CONTACT in PageMetadata(html).urls, path

    root_html = output_path(built, "/").read_text(encoding="utf-8")
    organization = PageMetadata(root_html)
    assert any(resource.endswith("/ADL_isotipo-cuadrado_EDITABLE_v4.0.svg")
               for resource in organization.resources), "Favicon maestro de portada ausente"
    json_ld = '<script type="application/ld+json">'
    assert root_html.count(json_ld) == 1, "Portada debe declarar una sola organización"
    organization_data = json.loads(root_html.split(json_ld, 1)[1].split("</script>", 1)[0])
    assert organization_data["@context"] == "https://schema.org"
    assert organization_data["@type"] == "Organization"
    assert organization_data["@id"] == f"{PORTAL_URL}/#organizacion"
    assert organization_data["url"] == f"{PORTAL_URL}/"
    assert organization_data["logo"] == PORTAL_URL + MASTER_LOGO
    assert organization_data["sameAs"] == [CONTACT]
    logo = ElementTree.parse(output_path(built, MASTER_LOGO)).getroot()
    assert (logo.get("width"), logo.get("height")) == ("1254", "1254")
    print(f"OK: {len(paths)} URL canónicas de sitemap, {len(NOINDEX_PAGES)} rutas no indexables, recursos y metadatos compilados.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--built", type=Path, nargs="?", const=ROOT / "_site")
    options = parser.parse_args()
    verify_source()
    print("OK: CNAME, URL Jekyll y normalización editorial sin servicios externos.")
    if options.built is not None:
        verify_build(options.built)


if __name__ == "__main__":
    main()
