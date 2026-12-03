# ADL Project Showcase v1.0 · estándar editorial

**Misión:** ADL-CX-PROJECT-SHOWCASE-01
**Estado:** implementado como candidato de revisión bajo la orden consolidada ADL-CX-IDENTIDAD-ESTRATEGICA-01 v2.0; pendiente de revisión y publicación.

## Propósito y ficha

Presentar cada iniciativa mediante una fuente de datos identificable, sin duplicar sus rutas ni confundir naturaleza, etapa y acceso. La ficha debe incluir título, categoría, propósito, público, naturaleza, estado, acceso, descripción breve, enlace canónico y fecha de revisión. Si existe evidencia autorizada, incluir su procedencia, fecha, permiso de uso y texto alternativo. Resultados y métricas requieren fuente y contexto; si faltan, se omiten.

La clasificación del catálogo actual distingue naturaleza, estado y acceso. Un recurso público o un prototipo no implica disponibilidad comercial. Los textos deben describir límites y evitar datos de estudiantes, clientes, credenciales o repositorios privados. El logotipo oficial v4.0 se conserva sin modificación ni regeneración.

## Inventario de partida

En `origin/main` del portal, commit `18d7ad1e9795d8e1af0896081f86b80d74b67758`, el catálogo `_data/adl_catalogo.json` y el include `_includes/adl-tarjetas-catalogo.html` ya generan fichas. Antes de crear otra tarjeta debe revisarse esta fuente y reutilizarse o ampliarse su esquema.

| Iniciativa | Entrada existente | Ruta existente |
|---|---|---|
| Constructor Visual de Chatbots | Recurso educativo abierto, público | `/herramientas/constructor-chatbots/` |
| Del diagrama al chatbot | Experiencia educativa relacionada, entrada separada de la herramienta | `/experiencias/chatbots-offline/` |
| Banco de Problemas del Caribe | Recurso educativo abierto, público | `/banco-problemas-caribe/` |
| IA al Día | Divulgación, público | `/ia-al-dia/` |

La existencia de rutas en Git no demuestra su disponibilidad actual en internet. El portal ya enlaza `https://www.linkedin.com/in/ljarias`; falta verificar su disponibilidad pública y titularidad actual. El correo profesional indicado para integrar es `ariasdatalab@gmail.com`.

## Contrato editorial

1. Mantener una única entrada por iniciativa y sus enlaces asociados; distinguir herramienta y experiencia cuando cumplen funciones distintas.
2. Usar el include existente como punto de integración o justificar una extensión compatible con filtros, navegación, enlaces históricos y funcionamiento sin JavaScript.
3. Metadatos por página: título, descripción, URL canónica, `og:type`, `og:title`, `og:description`, `og:url`, `og:image` y texto alternativo de la imagen cuando corresponda. La imagen debe tener licencia y autorización comprobadas y una URL absoluta accesible tras publicación.
4. Utilizar evidencia real revisada y autorizada para su canal; sin evidencia apta, registrar pendiente en vez de reemplazarla por una captura inventada. No incluir información sensible.
5. Comprobar navegación por teclado, foco visible, contraste, estructura de encabezados, nombres accesibles, estados y diseño adaptable. WCAG 2.2 AA es objetivo de revisión, no una certificación implícita.
6. Validar compilación Jekyll, rutas y redirecciones, recursos, enlaces y compatibilidad con los controles del repositorio. Las pruebas visuales deben registrar anchos, navegador y limitaciones.

## Formatos editoriales reutilizables

- **LinkedIn:** contexto y necesidad → intervención → evidencia comprobable y límites → enlace canónico y contacto. Etiquetas solo cuando correspondan.
- **Instagram:** titular breve → carrusel con problema, enfoque y evidencia autorizada → descripción y texto alternativo → enlace disponible en perfil.
- **Facebook:** problema y audiencia → descripción breve → estado/acceso → enlace y contacto. No repetir cifras sin fuente.
- **Consultoría:** necesidad → alcance propuesto → enfoque → evidencia pertinente autorizada → entregables y condiciones por acordar → contacto. No prometer resultados ni disponibilidad comercial sin respaldo.

Cada formato debe conservar la fecha, versión de la ficha fuente y aprobación aplicable. Son plantillas; no autorizan publicación.

## Registro editorial y pendientes

- El calendario editorial existente incorpora LinkedIn como canal de distribución sujeto a revisión: Crónicas, experiencias de desarrollo, investigación aplicada, divulgación, educación y proyectos y servicios. Español principal; inglés complementario para alcance internacional. No se crea un segundo calendario.
- Fichas futuras: ADL Data Portal, ADL Engineering Harness, ADL Agent Mission Control, INEM Explora IA 2.0 (sujeto a autorización institucional) y ADL Vibe Engineering. Estado editorial: pendientes; no son anuncios de disponibilidad.
- Los recursos gráficos sociales son piezas tipográficas, no capturas ni pruebas de impacto. Las capturas reales requieren revisión de contenido y autorización antes de difusión.
- Conservar evidencia de QA y trazabilidad Git; no publicar sin autorización específica.
