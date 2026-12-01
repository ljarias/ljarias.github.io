# Arias-Data-Lab · Identidad corporativa (Patrón ADL)

**Logo maestro oficial: versión 4.0 · aprobado el 12/10/2026.**

El titular aprobó la reconstrucción vectorial multicolor basada en su PNG original de 1254 × 1254 px. La versión **SVG v4.0** es la referencia corporativa editable; el PNG original sigue siendo la **referencia visual histórica**. Los SVG se incorporaron al repositorio **sin alterar sus bytes** respecto al kit maestro aprobado.

## Archivos maestros

| Aplicación | Archivo |
|---|---|
| **Logo principal multicolor y transparente** | [ADL_logo-maestro-color_EDITABLE_v4.0.svg](logo/v4.0/ADL_logo-maestro-color_EDITABLE_v4.0.svg) |
| Logo multicolor con fondo blanco | [ADL_logo-sobre-blanco_EDITABLE_v4.0.svg](logo/v4.0/ADL_logo-sobre-blanco_EDITABLE_v4.0.svg) |
| Isotipo multicolor sin texto | [ADL_isotipo-color_EDITABLE_v4.0.svg](logo/v4.0/ADL_isotipo-color_EDITABLE_v4.0.svg) |
| Isotipo cuadrado para iconos | [ADL_isotipo-cuadrado_EDITABLE_v4.0.svg](logo/v4.0/ADL_isotipo-cuadrado_EDITABLE_v4.0.svg) |
| Variante auxiliar de una tinta azul | [ADL_logo-una-tinta-azul_VARIANTE.svg](logo/v4.0/ADL_logo-una-tinta-azul_VARIANTE.svg) |
| Variante auxiliar de una tinta blanca | [ADL_logo-una-tinta-blanco_VARIANTE.svg](logo/v4.0/ADL_logo-una-tinta-blanco_VARIANTE.svg) |

Ver [guía de uso y verificación](logo/v4.0/README.md) y [manifest.json](logo/v4.0/manifest.json) para confirmar integridad.

## Reutilización de archivos de marca

Las piezas gráficas deben insertar el archivo canónico de la marca o una variante aprobada. Los generadores gráficos y las herramientas de IA no deben reconstruir, redibujar, vectorizar ni reinterpretar el logotipo, el isotipo o el monograma ADL. Cuando el generador no pueda insertar el archivo original, preparar el arte sin marca y añadir el archivo canónico en composición.

## Adenda v4.1 · Monograma complementario

**Estado: concepto aprobado, vector v1.0 verificado como candidato.** Pendiente de autorización de fusión. El monograma ADL de letras conectadas y tres barras ascendentes es un recurso complementario de uso selectivo para sellos editoriales, cabeceras compactas, firmas gráficas y créditos. El logo maestro v4.0 sigue siendo la firma principal. El isotipo cuadrado v4.0 conserva su función en navegación, favicon e iconos. Las siglas ADL en nombres, títulos o prosa se mantienen como texto con Inter.

| Recurso | Fondo o soporte | Archivos |
|---|---|---|
| Multicolor editable | Blanco o hielo | [SVG](logo/complementario/v1.0/ADL_monograma-color_v1.0.svg) · [PNG](logo/complementario/v1.0/ADL_monograma-color_v1.0.png) |
| Una tinta azul institucional | Blanco, hielo o impresión a una tinta | [SVG](logo/complementario/v1.0/ADL_monograma-una-tinta-azul_v1.0.svg) · [PNG](logo/complementario/v1.0/ADL_monograma-una-tinta-azul_v1.0.png) |
| Una tinta blanca | Fondo oscuro con separación suficiente | [SVG](logo/complementario/v1.0/ADL_monograma-una-tinta-blanco_v1.0.svg) · [PNG](logo/complementario/v1.0/ADL_monograma-una-tinta-blanco_v1.0.png) |

Conservar proporción, trazados, color y transparencia. Reservar alrededor un margen de al menos el 10 % del ancho visible. Probar un ancho visible inicial de 96 px en web y 25 mm en impresión. Por debajo de esa medida, preferir el isotipo original. Confirmar legibilidad en el soporte final. En créditos de productos, mantener cualquier endoso separado del símbolo propio.

Cuando sea el único identificador, usar `alt="Arias Data Lab"`. Si un rótulo visible ya identifica la marca, usar `alt=""`. Si enlaza al inicio, darle un nombre accesible equivalente a «Arias Data Lab · Inicio».

El [manifiesto complementario](logo/complementario/v1.0/manifest.json) conserva las huellas, los tamaños y la procedencia del kit. La referencia visual aprobada respalda el concepto y los degradados del SVG son aproximaciones propias del monograma. El recorte y la comparativa se conservan como evidencia privada. La versión de los tokens sigue siendo v3.2.

## Identidad

**Nombre:** Arias-Data-Lab  
**Lema:** Tecnología con criterio humano.  
**Paleta de interfaz:** [adl-tokens.css](adl-tokens.css) — navy `#102A43`, turquesa `#087F8C`, celeste `#D7F1F5`, amarillo `#F4B942`, hielo `#F6F9FC` y gris `#475569`.

Los degradados de la marca reproducen los colores reconstruidos del PNG y **no deben reemplazarse** automáticamente por los colores planos de interfaz.

## Integración web

Para nuevas páginas, emplear una ruta relativa al SVG maestro:

```html
<img src="/assets/brand/logo/v4.0/ADL_logo-maestro-color_EDITABLE_v4.0.svg"
     alt="Arias-Data-Lab" width="240" height="240">
```

Para íconos, usar `ADL_isotipo-cuadrado_EDITABLE_v4.0.svg`. Conservar proporciones y espacio de seguridad. No modificar ni reinterpretar el arte.

**Migración web completada (12/10/2026):** la plantilla Jekyll de IA al Día, el portal Arias-Data-Lab, sus tres páginas de productos y las cuatro páginas del Banco de Problemas utilizan el logo SVG maestro aprobado v4.0. Los encabezados, pies y fondos decorativos emplean rutas al mismo recurso centralizado. Los favicons modernos utilizan el isotipo cuadrado SVG, con `favicon-32.png` conservado como compatibilidad. Los archivos raster anteriores permanecen disponibles como respaldo histórico; ya no son la fuente gráfica activa de las páginas migradas. Los proyectos de aplicaciones independientes y sus repositorios privados no fueron alterados. Ver [registro de migración y QA](MIGRACION-SITIOS-V4.md).

## Origen y alcance de la aprobación

- Referencia PNG original intacta: SHA-256 `4bf5ac3e7ed932cce40e743fc9758598609e552d940a27fe330d3e25300c2e54`.
- Reconstrucción aprobada: logo SVG maestro v4.0 con 8 capas, 25 trazados editables y 13 degradados. Sin imágenes incrustadas ni elementos `<text>`.
- La aprobación corresponde a una reconstrucción visual fiel, **no** a una recuperación exacta de las curvas y fuentes originales de un archivo fuente ya no disponible.
- Se conservan las variantes para impresión en PDF y los PNG preparados en el kit de identidad entregado al titular; el repositorio almacena aquí las fuentes SVG.

## Ubicación principal del ecosistema (12/10/2026)

La entrada pública canónica de Arias-Data-Lab es **https://ljarias.github.io/**. IA al Día se ofrece como observatorio independiente en **/ia-al-dia/**, manteniendo sus publicaciones, telemetría, infografías y automatización. El antiguo portal `/arias-data-lab/` redirige a la nueva portada raíz y sus fichas de productos siguen en `/arias-data-lab/productos/`. Esta reorganización no altera los seis SVG oficiales, los datos ni los repositorios privados.
