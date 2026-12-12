# Arias-Data-Lab · Portal corporativo y ecosistema digital

**Portada principal:** https://ariasdatalab.com/  
**URL histórica:** https://ljarias.github.io/ (alias administrado por GitHub Pages).

**Identidad:** Arias-Data-Lab · *Tecnología con criterio humano.*

Este repositorio público reúne el portal profesional, recursos educativos, el observatorio de inteligencia artificial y las presentaciones públicas de proyectos con código privado.

## Arquitectura del sitio

| Página | Dirección |
|---|---|
| Portal corporativo principal | [ariasdatalab.com](https://ariasdatalab.com/) |
| Observatorio de IA — entrada común | [ariasdatalab.com/observatorio-ia/](https://ariasdatalab.com/observatorio-ia/) |
| IA al Día — noticias globales de IA | [ariasdatalab.com/ia-al-dia/](https://ariasdatalab.com/ia-al-dia/) |
| Aula Inteligente — noticias de IA del sector educativo | [ariasdatalab.com/aula-inteligente/](https://ariasdatalab.com/aula-inteligente/) |
| Archivo y noticias de IA | [ariasdatalab.com/ia-al-dia/](https://ariasdatalab.com/ia-al-dia/#ultimas) |
| Transparencia y telemetría | [ariasdatalab.com/ia-al-dia/telemetria/](https://ariasdatalab.com/ia-al-dia/telemetria/) |
| Acerca de IA al Día | [ariasdatalab.com/ia-al-dia/acerca/](https://ariasdatalab.com/ia-al-dia/acerca/) |
| Banco de Problemas del Caribe | [ariasdatalab.com/banco-problemas-caribe/](https://ariasdatalab.com/banco-problemas-caribe/) |
| Productos y soluciones | [ariasdatalab.com/arias-data-lab/productos/](https://ariasdatalab.com/arias-data-lab/productos/) |

El portal antiguo `/arias-data-lab/` sigue accesible como redirección hacia la portada raíz. El catálogo y las fichas de productos **no se han movido**.

## Investigación educativa aplicada

El [inventario de proyectos educativos](docs/INVENTARIO_PROYECTOS_EDUCATIVOS.md) documenta autoría, naturaleza, alcance y fuentes de las fichas enlazadas desde Educación y el portafolio académico. El filtro Investigación aplicada conserva la distinción entre acceso a una ficha, acceso al prototipo y estado de madurez.

La [política de visibilidad editorial](DESIGN.md#política-de-visibilidad-editorial) delimita qué se muestra en Productos y en el portafolio. El [registro histórico de productos](docs/INVENTARIO_PRODUCTOS.md#registro-histórico-y-de-planificación) conserva la trazabilidad de las entradas archivadas y planificadas.

## Observatorio de IA: dos líneas editoriales

El **Observatorio de IA** es el punto de entrada común, no una fusión de archivos ni de automatizaciones:

- **IA al Día:** noticias de inteligencia artificial de interés global: investigación, modelos, industria, políticas, seguridad, sociedad y economía. Publicación semanal.
- **Aula Inteligente:** noticias sobre inteligencia artificial en el **sector educativo**: docencia, aprendizaje, evaluación, escuelas, investigación pedagógica y políticas educativas. Publicación diaria.
- Las noticias de Aula Inteligente se excluyen del archivo general de IA al Día. Las publicaciones, categorías y URL históricas de ambos espacios se conservan.
- El portafolio los presenta juntos dentro del ámbito de divulgación, con URL individual para cada línea y una página unificada de entrada.

## Cambios en las direcciones de IA al Día

- Portada del observatorio: `/` → `/ia-al-dia/`
- Acerca de: `/acerca/` → `/ia-al-dia/acerca/`
- Telemetría: `/telemetria/` → `/ia-al-dia/telemetria/`
- Ediciones fechadas: `/AAAA/MM/DD/titulo/` → `/ia-al-dia/AAAA/MM/DD/titulo/`
- Cada una de las seis entradas previas tiene una página de redirección compatible con navegadores. El archivo original de publicaciones y la información histórica no se alteraron.
- Infografías: los SVG continúan en `/assets/infografias/`; se actualizaron los enlaces de sus fichas al nuevo destino de las noticias.

El generador `scripts/generar_infografia.py` guarda automáticamente `post_url` con el nuevo prefijo. Los archivos `_posts`, `data/historial.json` y `_data/consumo_api.json` continúan en sus directorios originales para que la automatización conserve su funcionamiento.

## Publicación y mantenimiento

La automatización editorial semanal permanece en `.github/workflows/publicar.yml`; mantiene su calendario de domingos a las 8:00 a. m. (hora de Bogotá), historial, telemetría y construcción Jekyll de GitHub Pages.

La publicación diaria de Aula Inteligente se ejecuta desde `.github/workflows/publicar-aula-inteligente.yml` a las 8:15 a. m. (hora de Bogotá). Investiga novedades de IA educativa, crea una edición en `_posts/` y genera una gráfica SVG accesible en `assets/infografias/`. El push de esa edición activa el workflow existente de GitHub Pages.

- **QA de identidad:** `.github/workflows/qa-identidad-adl.yml`, valida los seis SVG maestros y las referencias del sitio.
- **QA de rutas:** `.github/workflows/qa-portal-raiz.yml`, ejecuta `scripts/verificar_rutas_portal.py`, construye el sitio Jekyll sin publicar y prueba las rutas del archivo histórico.
- El sitio utiliza el vector aprobado de Arias-Data-Lab v4.0 en `assets/brand/logo/v4.0/`.
- Las fichas y publicaciones usan una tarjeta específica cuando existe y el PNG corporativo como respaldo. Para difundir herramientas descargables y demostraciones interactivas, comparte la ficha que las presenta.
- Jekyll compila `robots.txt` y `sitemap.xml` con la URL oficial. El sitemap reúne la portada, páginas públicas identificadas por `adl_page` y ediciones publicadas. Las páginas con `sitemap: false` y los alias quedan fuera.
- Las redirecciones de host y el requisito de HTTPS se administran en GitHub Pages. Las páginas de traslado dentro del portal conservan ruta de compatibilidad y anexan parámetros y fragmentos cuando el navegador ejecuta JavaScript.

## Privacidad

Los repositorios `ljarias/prestamos-saas` y `ljarias/acceso-escolar-inem` son privados. El portal público ofrece fichas descriptivas sin enlazar al código interno, incluir bases de datos o divulgar información de estudiantes o clientes.

## Principio de operación

Arias-Data-Lab es el punto de entrada corporativo; el Observatorio de IA agrupa visualmente IA al Día (global) y Aula Inteligente (educación), con identidades, publicaciones y ritmos editoriales propios. Evitar cambios de rutas sin conservar compatibilidad o enlaces históricos.
