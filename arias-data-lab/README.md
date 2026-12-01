# Portal corporativo Arias-Data-Lab

**Fase 7 · versión 1.0 · 12 de octubre de 2026**

Sitio: https://ljarias.github.io/arias-data-lab/

## Arquitectura y publicación

- `/arias-data-lab/index.html` contiene la presentación corporativa: áreas de trabajo, portafolio, metodología, perfil y contacto.
- `/arias-data-lab/portal.css` define la presentación mobile-first sin dependencias de JavaScript.
- Se usan los tokens centralizados en `/assets/brand/adl-tokens.css`.
- **Logo oficial v4.0:** el portal, el catálogo y las fichas de productos cargan `/assets/brand/logo/v4.0/ADL_logo-maestro-color_EDITABLE_v4.0.svg`; el favicon prioritario usa el isotipo cuadrado SVG, manteniendo el PNG anterior como respaldo.
- IA al Día sigue en `/` con sus noticias, publicaciones y automatización intactas; el Banco de Problemas sigue en `/banco-problemas-caribe/`.
- La plantilla Jekyll `/_layouts/default.html` y `/acerca.md` enlazan a este portal.

## Contenido verificable

- IA al Día y Banco de Problemas tienen páginas públicas dentro del mismo sitio.
- IA al Día y Banco de Problemas tienen recursos públicos; Red Piezométrica cuenta con una demostración. **ADL Analítica Saber**, con antecedente en el Tablero ICFES INEM, tiene [acceso institucional publicado](https://inemsimonbolivarsm.edu.co/icfes-inem/login.php) con autenticación obligatoria, mientras que su conciliación de datos y QA permanecen pendientes. Préstamos SaaS y ADL Acceso Escolar se documentan por separado según sus estados de operación y acceso.
- La sección de perfil enlaza a la presentación académica y profesional publicada en el Banco de Problemas.
- Contacto: correo ya publicado previamente en la sección Acerca de de IA al Día.

## Identidad y accesibilidad

Conservar el nombre **Arias-Data-Lab** y el lema **Tecnología con criterio humano**. No redibujar ni reemplazar el logotipo. Las imágenes incluyen atributo `alt`, los enlaces nuevos que abren pestaña incorporan `rel="noopener noreferrer"`, la navegación dispone de un salto directo al contenido y las animaciones respetan `prefers-reduced-motion`.

## Validación

Revisar rutas, anclas, contraste y adaptación a 360, 768 y 1280 px tras la publicación. La inspección estática del HTML/CSS no constituye una auditoría integral WCAG ni una prueba real de navegador.

## Reversión

Esta versión introduce archivos independientes y dos ajustes de enlaces. Puede revertirse mediante el pull request de esta fase sin afectar las publicaciones históricas de IA al Día ni los datos del Banco de Problemas.


## Enriquecimiento de perfil y trayectoria — 12/10/2026

Fuente primaria declarativa: [LinkedIn de Leonardo Arias-Alemán](https://www.linkedin.com/in/ljarias), versión pública indexada. El acceso directo a LinkedIn puede estar restringido y algunos empleos/fechas aparecen ocultos; no se reconstruyeron.

Se añadieron únicamente:
- Más de dos décadas de experiencia profesional (el extracto público dice 24 años).
- Participación registrada en **Caribbean Marine Atlas – Phase 2** (proyecto fechado desde 2016); sin inventar título laboral, periodo de contrato ni responsabilidad técnica específica.
- Mentoría en **Colombia Programa / nodo 268** (2024).
- Formación pedagógica de **480 horas** en Universidad del Magdalena (2024).
- Voluntariado ambiental en limpieza de playas con **Club de Buceo Narvales** (1994–2000).

Se mantiene explícitamente **maestría en curso** y no se afirma obtención del título. Otros empleos de LinkedIn no se incorporaron al no estar visibles sus cargos. La relación con Universidad Cooperativa de Colombia y Universidad del Magdalena ya estaba publicada en el perfil anterior.

Cambios de presentación: nueva sección de trayectoria en el portal, ampliación del dossier profesional en el Banco de Problemas y enlace al perfil público. Se preservan la estructura de los recursos, la navegación corporativa y la automatización de IA al Día.

Nota de mantenimiento: confirmar en LinkedIn cargos, periodos, responsabilidades y afiliaciones cuando se disponga de una exportación auténtica del perfil, antes de ampliar la cronología.

## Perfil profesional ampliado (exportación de LinkedIn · 12/10/2026)

La edición se basó en un PDF de 4 páginas entregado por el titular (**no publicado en el repositorio**). Se utilizaron sus nombres de cargo, entidades, responsabilidades, herramientas y fechas. Para la página `/banco-problemas-caribe/acerca-de.html` se añadió una cronología agrupada y una hoja de estilos independiente (`assets/adl-perfil-timeline-v4.css`). La portada `/arias-data-lab/` presenta una síntesis con cuatro líneas de experiencia.

**Periodos recogidos:** CETECOS 1997–2003; INVEMAR 2000–2024; Fundación Universitaria San Martín 2005; UCC 2006–2018 y desde 2024; CORGEDAS 2015–2017; Unimag desde 2017; NaturalSIG desde 2018; Secretaría de Salud Distrital 2020–2022; INEM desde 2024. Los cargos pueden ser concurrentes y las expresiones «hasta la actualidad» corresponden a lo consignado en la exportación.

**Responsabilidades descritas:** administración de módulos SIAM; datos e indicadores para CMA2 y SPINCAM; representación ante comité técnico SIAC; apoyo en Power BI, Survey123 y ArcGIS a salud pública; docencia, mentoría y transferencia de conocimiento. Se incorporó formación en Universidad del Norte, Arcitura, MinTIC y programa pedagógico Unimag, además de idiomas y certificación de buceo publicados en el propio LinkedIn.

**Protección de datos:** no se expone número telefónico del archivo ni se sube el PDF bruto a GitHub. No se derivaron métricas de impacto o logros cuantitativos ausentes del documento. La maestría en UTB continúa descrita como **en curso** porque no figura en el PDF de LinkedIn y no debe tratarse como grado terminado.


## Productos y soluciones · presentación pública sin código (12/10/2026)

Se incorpora `/arias-data-lab/productos/` con fichas independientes para:

- `productos/prestamos-saas.html`: Préstamos SaaS, gestión de clientes, préstamos, pagos y cartera.
- `productos/acceso-escolar-inem.html`: ADL Acceso Escolar, control de ingreso y asistencia con piloto INEM.

Ambos proyectos siguen como **repositorios privados** en GitHub. El portal principal ahora los presenta dentro de «Productos y soluciones», con enlaces exclusivamente a estas fichas públicas y no a GitHub privado. «Recursos y proyectos abiertos» mantiene solo enlaces públicos.

Las fichas:
- Presentan objetivos y alcance general sin prometer funcionalidades finalizadas, conformidad legal, certificaciones ni disponibilidad comercial.
- No incluyen capturas de datos reales, QR, credenciales, rutas internas de aplicaciones ni enlaces a repositorios privados.
- Usan la marca gráfica original aprobada y estilos reutilizados del portal; respetan accesibilidad básica y puntos de quiebre responsive.
- Indican explícitamente que el producto está en desarrollo y que el código no es público.
- Ofrecen contacto por el correo público corporativo ya presente en el sitio.

**Política:** ningún archivo de prueba con información de personas, inventarios, préstamos, registros escolares ni datos de menores debe subirse a estas páginas. Las posibles imágenes de interfaz se validarán y anonimizarán/sintetizarán antes de publicación. Mantener privado no sustituye auditoría de seguridad y revisión de licencias/autorizaciones institucionales.

## Migración del logo oficial v4.0 (12/10/2026)

Las cuatro páginas del portal y sus fichas pasaron a usar el **SVG maestro editable** centralizado en `/assets/brand/logo/v4.0/`. El icono compacto del encabezado y el favicon SVG usan el isotipo cuadrado. Las versiones anteriores WebP/PNG se conservan solo como respaldo compatible. La migración no altera el contenido profesional, la privacidad de los repositorios ni las rutas de proyectos. Ver [registro de validación](../assets/brand/MIGRACION-SITIOS-V4.md).

## Portada corporativa en el dominio raíz (12/10/2026)

El portal **Arias-Data-Lab** está publicado como entrada principal en `https://ljarias.github.io/`, usando la misma presentación aprobada, logo SVG v4.0 y estilos de `/arias-data-lab/portal.css`. Para evitar contenido duplicado y mantener los marcadores anteriores, la dirección `https://ljarias.github.io/arias-data-lab/` redirige a la raíz y conserva fragmentos de navegación.

IA al Día se consulta en `https://ljarias.github.io/ia-al-dia/`. El Banco de Problemas permanece en su ruta anterior y el catálogo de productos conserva la URL `/arias-data-lab/productos/`, sin exposición del código de los proyectos privados.

La compilación Jekyll conserva publicaciones y sus contenidos; se actualizaron los enlaces de las infografías y se generaron redirecciones estáticas desde rutas históricas de IA al Día. La automatización semanal permanece habilitada.

Ver `scripts/verificar_rutas_portal.py` y `.github/workflows/qa-portal-raiz.yml` para pruebas de compilación, navegación y compatibilidad.


## Actualización de Acceso Escolar · piloto institucional desplegado (30/10/2026)

La ficha pública de `Acceso Escolar` se actualizó para reflejar su estado real sin exponer la aplicación productiva ni el repositorio privado.

Cambios:
- Estado público: **Piloto institucional desplegado · En evolución**.
- Se documentan como capacidades actuales el registro de acceso, asistencia por sesiones, matrices de seguimiento y perfiles autorizados.
- La fase de alertas tempranas y expedientes de seguimiento se presenta como **evolución en curso**, no como funcionalidad ya desplegada.
- Se mantiene explícito que las alertas no sustituyen decisiones pedagógicas, disciplinarias o administrativas.
- No se publica la URL operativa del colegio ni se enlaza el repositorio privado.
- No se incorporan datos, capturas o identificadores reales de estudiantes.

**Criterio de privacidad:** la presentación pública describe capacidades y estado del producto, pero conserva fuera del portal las rutas operativas, credenciales, datos personales, evidencias reales y detalles técnicos sensibles.
