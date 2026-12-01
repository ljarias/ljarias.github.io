#!/usr/bin/env python3
"""Verificación estática de Crónicas ADL (marca v4.0, accesibilidad, privacidad e integridad).

Puede ejecutarse tanto sobre el paquete drop-in (`--root <ruta>`) como dentro de `ljarias.github.io`.
"""
from __future__ import annotations

import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

MASTER_SVG = "ADL_logo-maestro-color_EDITABLE_v4.0.svg"
ISOTYPE_SVG = "ADL_isotipo-cuadrado_EDITABLE_v4.0.svg"
PAGES = [
    "cronicas/index.html",
    "cronicas/el-servidor-del-multiverso/index.html",
    "cronicas/de-donde-salio-confortlab/index.html",
]
FORBIDDEN_LEAKS = [
    "proyectos-estado-maestro",
    "RELEVO_ADL-AG-EDITORIAL-01",
    "inem-explora-admin",
    "prestamos-saas",
    "acceso-escolar-inem",
    "1002392749.jpg",
    "f12c500",
    "logo-adl-v3.webp",
    "solo internas",
]


class DocAudit(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.h1 = 0
        self.ids: set[str] = set()
        self.anchors: list[str] = []
        self.svg_count = 0
        self.has_skip = False
        self.has_main = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        d = dict(attrs)
        if d.get("id"):
            self.ids.add(str(d["id"]))
        if tag == "h1":
            self.h1 += 1
        elif tag == "svg":
            self.svg_count += 1
        elif tag == "main":
            self.has_main = True
        elif tag == "a":
            href = d.get("href") or ""
            if d.get("href") == "#contenido" and {"skip-link", "adl-jump"} & set((d.get("class") or "").split()):
                self.has_skip = True
            if href.startswith("#") and len(href) > 1:
                self.anchors.append(href[1:])


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[1]))
    args = parser.parse_args()
    root = Path(args.root).resolve()

    errors: list[str] = []

    def check(cond: bool, msg: str) -> None:
        if not cond:
            errors.append(msg)

    for rel in PAGES:
        p = root / rel
        check(p.is_file(), f"Falta archivo requerido: {rel}")
        if not p.is_file():
            continue
        html_text = p.read_text(encoding="utf-8")
        check(MASTER_SVG in html_text, f"Falta logo maestro SVG v4.0 en {rel}")
        check(ISOTYPE_SVG in html_text, f"Falta isotipo SVG v4.0 en {rel}")
        check('type="image/svg+xml"' in html_text, f"Falta favicon SVG en {rel}")
        check("favicon-32.png" in html_text, f"Falta favicon PNG respaldo en {rel}")
        check('rel="canonical"' in html_text, f"Falta link canonical en {rel}")
        check('property="og:title"' in html_text, f"Falta og:title en {rel}")
        check('property="og:description"' in html_text, f"Falta og:description en {rel}")
        check('lang="es-CO"' in html_text, f"Falta lang=es-CO en {rel}")

        for leak in FORBIDDEN_LEAKS:
            check(leak.lower() not in html_text.lower(), f"Fuga o patrón prohibido '{leak}' en {rel}")

        audit = DocAudit()
        shared_navigation = root / "_includes/adl-navegacion.html"
        if shared_navigation.is_file():
            html_text = html_text.replace("{% include adl-navegacion.html %}", shared_navigation.read_text(encoding="utf-8"))
        audit.feed(html_text)
        check(audit.h1 == 1, f"Se esperaba exactamente 1 <h1> en {rel}, hay {audit.h1}")
        check(audit.has_skip, f"Falta skip-link accesible en {rel}")
        check(audit.has_main, f"Falta landmark <main> en {rel}")
        for anc in audit.anchors:
            check(anc in audit.ids, f"Ancla interna rota #{anc} en {rel}")
        if rel != "cronicas/index.html":
            check(audit.svg_count >= 1, f"Falta diagrama SVG accesible en {rel}")
            check("data-share-whatsapp" in html_text, f"Falta botón compartir WhatsApp en {rel}")
            check("data-copy-link" in html_text, f"Falta botón copiar enlace en {rel}")

    # Verificar diagramas Mermaid versionados y plantilla
    for extra in (
        "cronicas/cronicas.css",
        "cronicas/cronicas.js",
        "cronicas/plantilla-cronica.html",
        "cronicas/diagramas/cronica-001-servidor-multiverso.mmd",
        "cronicas/diagramas/cronica-002-origen-confortlab.mmd",
    ):
        check((root / extra).is_file(), f"Falta recurso editorial: {extra}")

    # Verificar integridad de frases literales clave en ambas crónicas
    c1_text = (root / "cronicas/el-servidor-del-multiverso/index.html").read_text(encoding="utf-8")
    for phrase in (
        "¿En qué multiverso está conectado ese bendito servidor?",
        "HP ProLiant ML310e Gen8 v2",
        "Reiniciar veinte veces un componente no constituye una metodología de diagnóstico.",
        "No bastaba con construir una inteligencia artificial que funcionara. Teníamos que construir una inteligencia artificial que pudiéramos recuperar cuando dejara de funcionar.",
        "elegante soporte para materas",
        "Tecnología con criterio humano.",
    ):
        check(phrase in c1_text, f"Falta pasaje obligatorio en Crónica 001: {phrase[:50]}")

    c2_text = (root / "cronicas/de-donde-salio-confortlab/index.html").read_text(encoding="utf-8")
    for phrase in (
        "¿De dónde carajos salió ConfortLab?",
        "La Cajita de la Cheveridad Térmica.",
        "29 de octubre de 2024",
        "Nunca enfriaron mi salón, pero encendieron una buena cantidad de ideas.",
        "¡El sensor es mío, las pilas son mías, el calor es mío y los datos no los puedo sacar!",
        "Vamos a ver en qué termina esta vaina.",
    ):
        check(phrase in c2_text, f"Falta pasaje obligatorio en Crónica 002: {phrase[:50]}")

    # Política anti-encuestas en colección Crónicas ADL y en edición activa de INEM Explora IA 2.0
    for no_survey_rel in PAGES + ["cronicas/plantilla-cronica.html", "experiencias/inem-explora-ia/index.html"]:
        nsp = root / no_survey_rel
        if nsp.is_file():
            ns_txt = nsp.read_text(encoding="utf-8")
            for forbidden_survey in ("data-reader-survey", "encuesta.js", 'id="encuesta"', 'href="#encuesta"', "<form"):
                check(
                    forbidden_survey not in ns_txt,
                    f"Elemento de encuesta no permitido ({forbidden_survey}) en {no_survey_rel}",
                )

    inem_v2 = root / "experiencias/inem-explora-ia/index.html"
    if inem_v2.is_file():
        iv2_txt = inem_v2.read_text(encoding="utf-8")
        iv2_audit = DocAudit()
        iv2_audit.feed(iv2_txt)
        for anc in iv2_audit.anchors:
            check(anc in iv2_audit.ids, f"Ancla interna rota #{anc} en experiencias/inem-explora-ia/index.html")
        for req_id in ("origen", "biblioteca", "descubrimiento", "phce", "resultados", "tablas", "deteccion", "arquitectura", "historia", "futuro", "versiones", "evidencia", "refresh", "timeline"):
            check(req_id in iv2_audit.ids, f"Falta sección/control preservado #{req_id} en INEM Explora IA 2.0")

    if errors:
        print(f"ERROR: {len(errors)} comprobaciones editoriales fallidas:", file=sys.stderr)
        for e in errors:
            print(f" - {e}", file=sys.stderr)
        return 1

    print("OK: Crónicas ADL cumple marca v4.0, accesibilidad base, diagramas Mermaid/SVG, privacidad e integridad textual.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
