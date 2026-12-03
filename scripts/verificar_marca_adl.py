#!/usr/bin/env python3
"""Verificación estática de identidad Arias-Data-Lab v4.0.

No usa red, no necesita dependencias externas, no modifica archivos.
"""
from __future__ import annotations

from pathlib import Path
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BRAND = ROOT / "assets/brand/logo/v4.0"
MASTER = "ADL_logo-maestro-color_EDITABLE_v4.0.svg"
ISOTYPE = "ADL_isotipo-cuadrado_EDITABLE_v4.0.svg"
PAGES = [
    "_layouts/default.html",
    "index.html",
    "arias-data-lab/productos/index.html",
    "arias-data-lab/productos/prestamos-saas.html",
    "arias-data-lab/productos/acceso-escolar-inem.html",
    "banco-problemas-caribe/index.html",
    "banco-problemas-caribe/acerca-de.html",
    "banco-problemas-caribe/guia-documentacion.html",
    "banco-problemas-caribe/prompt-maestro.html",
]

errors = []

def verify(condition: bool, description: str) -> None:
    if not condition:
        errors.append(description)

manifest = json.loads((BRAND / "manifest.json").read_text(encoding="utf-8"))
verify(manifest.get("canonical") == MASTER, "El archivo maestro declarado no coincide")
verify(len(manifest.get("files", [])) == 6, "Se esperan seis variantes oficiales")

for record in manifest.get("files", []):
    p = BRAND / record["name"]
    verify(p.is_file(), f"Falta archivo vectorial: {p}")
    if not p.is_file():
        continue
    data = p.read_bytes()
    verify(hashlib.sha256(data).hexdigest() == record["sha256"],
           f"El SVG difiere del kit aprobado: {p}")
    try:
        root = ET.fromstring(data)
    except ET.ParseError as exc:
        errors.append(f"SVG XML inválido: {p} ({exc})")
        continue
    verify(root.tag.endswith("}svg"), f"Elemento raíz no SVG: {p}")
    tags = [el.tag.rsplit("}", 1)[-1] for el in root.iter()]
    verify("path" in tags, f"No hay trazados editables: {p}")
    verify(not any(tag in ("image", "script", "foreignObject") for tag in tags),
           f"SVG incluye recursos incrustados o código no permitido: {p}")
    if record["name"] == MASTER:
        verify(tags.count("path") == 25 and tags.count("linearGradient") == 13,
               "El maestro no conserva los 25 trazados y 13 degradados")

COMPLEMENTARY = ROOT / "assets/brand/logo/complementario/v1.0"
VARIANTS = {"color": None, "una-tinta-azul": "#102A43", "una-tinta-blanco": "#FFFFFF"}
expected_files = {
    f"ADL_monograma-{variant}_v1.0.{suffix}"
    for variant in VARIANTS for suffix in ("svg", "png")
}
monogram = json.loads((COMPLEMENTARY / "manifest.json").read_text(encoding="utf-8"))
records = {item["name"]: item for item in monogram["files"]}
verify(monogram["canonical"] == "ADL_monograma-color_v1.0.svg", "Maestro complementario incorrecto")
verify(set(records) == expected_files and len(monogram["files"]) == 6, "Inventario complementario inesperado")
verify({p.name for p in COMPLEMENTARY.iterdir()} == expected_files | {"manifest.json"},
       "La carpeta complementaria debe contener solo los seis activos y su manifiesto")

geometry = []
svg_ns = "{http://www.w3.org/2000/svg}"
for name in sorted(expected_files & records.keys()):
    path = COMPLEMENTARY / name
    verify(path.is_file(), f"Falta activo complementario: {name}")
    if not path.is_file():
        continue
    data = path.read_bytes()
    record = records[name]
    verify(len(data) == record["bytes"] and hashlib.sha256(data).hexdigest() == record["sha256"],
           f"El activo complementario difiere del kit: {name}")
    if path.suffix == ".png":
        verify(data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR",
               f"Firma PNG inválida: {name}")
        verify(int.from_bytes(data[16:20], "big") == 1554 and
               int.from_bytes(data[20:24], "big") == 618 and data[24:26] == b"\x08\x06",
               f"El PNG no conserva resolución y canal alfa: {name}")
        continue

    if re.search(br"<!\s*(?:DOCTYPE|ENTITY)", data, re.I):
        errors.append(f"SVG complementario con declaración no permitida: {name}")
        continue
    try:
        root = ET.fromstring(data)
    except ET.ParseError as exc:
        errors.append(f"SVG complementario inválido: {name} ({exc})")
        continue
    verify(root.tag == svg_ns + "svg" and root.get("viewBox") == "12 18 518 206",
           f"Proporción o raíz SVG incorrecta: {name}")
    verify(bool(root.findtext(svg_ns + "title") and root.findtext(svg_ns + "desc")),
           f"Falta título o descripción SVG: {name}")
    allowed = {"svg", "title", "desc", "defs", "linearGradient", "stop", "g", "path", "rect"}
    for node in root.iter():
        verify(node.tag.startswith(svg_ns) and node.tag.removeprefix(svg_ns) in allowed,
               f"Elemento SVG no permitido: {name} ({node.tag})")
        for key, value in node.attrib.items():
            verify(not key.lower().startswith("on") and not key.endswith("href") and
                   ("url(" not in value or bool(re.fullmatch(r"url\(#[\w.-]+\)", value))),
                   f"Referencia o evento SVG no permitido: {name} ({key})")
    shapes = [node for node in root.iter() if node.tag in {svg_ns + "path", svg_ns + "rect"}]
    verify(len(shapes) == 6 and sum(node.tag == svg_ns + "path" for node in shapes) == 3,
           f"El monograma debe conservar tres letras y tres barras: {name}")
    variant = name.removeprefix("ADL_monograma-").removesuffix("_v1.0.svg")
    color = VARIANTS[variant]
    if color:
        verify(all(node.get("fill") == color for node in shapes), f"Tinta incorrecta: {name}")
    geometry.append([(node.tag, {k: v for k, v in node.attrib.items() if k != "fill"}) for node in shapes])

verify(len(geometry) == 3 and geometry[0] == geometry[1] == geometry[2],
       "Las tres variantes SVG deben conservar la misma geometría")

for page in PAGES:
    p = ROOT / page
    verify(p.is_file(), f"Falta página: {page}")
    if not p.is_file():
        continue
    body = p.read_text(encoding="utf-8")
    verify(MASTER in body, f"Falta logo SVG v4 en {page}")
    verify(ISOTYPE in body, f"Falta isotipo SVG v4 en {page}")
    verify("logo-adl-v3.webp" not in body, f"Logo WebP antiguo aún activo en {page}")
    verify('type="image/svg+xml"' in body, f"Falta declaración favicon SVG en {page}")
    verify("favicon-32.png" in body, f"Falta favicon PNG de respaldo en {page}")
    if page.startswith("arias-data-lab/"):
        verify(not re.search(r'href=["\']https://github.com/ljarias/(?:prestamos-saas|acceso-escolar-inem)', body),
               f"Enlace público hacia repo privado en {page}")
    for match in re.finditer(r'(?:\.\./)+assets/brand/logo/v4\.0/[\w.-]+\.svg|/assets/brand/logo/v4\.0/[\w.-]+\.svg', body):
        value = match.group(0)
        if value.startswith("{{"):
            continue
        path = (ROOT / value.lstrip("/")) if value.startswith("/") else (p.parent / value)
        verify(path.is_file(), f"Ruta SVG no resuelta en {page}: {value}")

if errors:
    print(f"ERROR: {len(errors)} comprobaciones de identidad no superadas", file=sys.stderr)
    for error in errors:
        print(f" - {error}", file=sys.stderr)
    sys.exit(1)
print(f"OK: {len(manifest['files'])} SVG oficiales íntegros y {len(PAGES)} páginas migradas; repositorios privados no enlazados.")
print("OK: 6 activos complementarios íntegros; 3 SVG con geometría común y 3 PNG RGBA.")
