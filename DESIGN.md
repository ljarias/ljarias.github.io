# DESIGN.md · Arias Data Lab

Estado: propuesta de integración para el portal canónico `ljarias/ljarias.github.io`. Adenda creativa del 30/11/2026 para revisión visual del titular.

## Identidad y jerarquía

- Presentar a Arias Data Lab como identidad central. El perfil de Leonardo Arias Alemán, su trayectoria y los contactos viven dentro de Sobre ADL.
- Usar la [identidad oficial v4.0](https://github.com/ljarias/ljarias.github.io/blob/4f8e880e0be7122789c33fdb050c9f74fff7d3c5/assets/brand/logo/v4.0/README.md) con sus SVG existentes. Usar el isotipo cuadrado en navegación y recuperar el panel del maestro multicolor de la portada pública: fondo blanco, borde claro, sombra, leve inclinación y el encuadre original del SVG. Mantener el rótulo y el separador, con contraste suficiente. La superficie del panel va lisa, sin círculos, tramas ni formas ornamentales. Respetar proporciones y el manifiesto. Conciliar discrepancias solo con bytes de un original aprobado y procedencia demostrada.
- Heredar [los tokens corporativos v3.2](assets/brand/adl-tokens.css). El azul institucional `#102A43` domina el bloque de inicio y los títulos. Usar turquesa `#087F8C` como complemento en enlaces y acciones, y celeste `#D7F1F5` para texto de acento sobre el azul. Blanco e hielo `#F6F9FC` sostienen las demás superficies. Sobre hielo, usar `#076E79` para el texto turquesa pequeño y asegurar el contraste. Gris `#475569` y borde `#DCE6EC` se usan en texto secundario y divisores. Aplicar los acentos por tema en el borde de la tarjeta y reservar el mayor colorido para las ilustraciones originales de secciones y crónicas.
- Tipografía Inter, con reserva `system-ui` y el resto del stack canónico. Priorizar Inter local antes de añadir una descarga. H1 único con cuerpo adaptable, H2 para secciones, H3 para grupos o tarjetas y H4 en las Crónicas inaugurales cuando estén dentro de su grupo. Conservar párrafos de anchura legible y etiquetas de enlace que describan el destino.

## Monograma complementario · Adenda de identidad v4.1

Consultar la [documentación canónica de marca](assets/brand/README.md#reutilización-de-archivos-de-marca) antes de incorporar recursos de identidad a una pieza. Los generadores gráficos deben utilizar los archivos canónicos, incorporados directamente o en composición posterior. Mantener el texto ADL como texto donde cumpla una función de lectura.

El monograma complementario v1.0 sigue en revisión visual para fusión. Se reserva para sellos, espacios editoriales compactos y créditos gráficos. Usar el maestro v4.0 como firma institucional y el isotipo cuadrado en navegación y favicon. Emplear la versión multicolor en blanco o hielo y la versión blanca en fondos oscuros. Conservar proporciones, margen y transparencia. Usar los SVG o PNG del [manifiesto complementario](assets/brand/logo/complementario/v1.0/manifest.json) y aplicar las reglas de texto alternativo de la adenda. Los seis SVG oficiales v4.0 y los tokens v3.2 se conservan íntegros.

## Escala tipográfica

| Rol | Tamaño en el prototipo | Aplicación |
|---|---|---|
| H1 | Aproximadamente 47–96 px, fluido | Lema del bloque institucional |
| H2 | 32–58 px, fluido | Nombres de las secciones |
| Título de tarjeta | 19,5–27 px | Nombre de la categoría o de la crónica |
| Cuerpo | 16 px de base | Descripciones y artículos |
| Etiquetas y pies | 12–14 px | Tema, fuente o crédito con contraste suficiente |

Evitar rótulos que repitan un encabezado. Las etiquetas de tema y número editorial sí aportan información. Equilibrar el salto de línea en títulos secundarios y permitir que los enlaces largos crezcan en altura.

## Tokens semánticos de tarjetas

| Tema | Token de fondo | Token de acento | Icono de referencia |
|---|---|---|---|
| Proyectos | `--proyectos-fondo` · `#E7EFF8` | `--proyectos-acento` · `#102A43` | Cuadrícula de proyectos |
| Investigación | `--investigacion-fondo` · `#D7F1F5` | `--investigacion-acento` · `#087F8C` | Gráfico de datos |
| Educación | `--educacion-fondo` · `#FFF3D6` | `--educacion-acento` · `#F4B942` | Birrete |
| Publicaciones | `--publicaciones-fondo` · `#FBE9E4` | `--publicaciones-acento` · `#D9685D` | Libro abierto |

Usar el acento en el borde superior de 4 a 6 px, con 5 px y esquinas superiores rectas en el prototipo, y separar las tarjetas al menos 1,25 rem en cada cuadrícula. Mantener títulos, etiquetas e hipervínculos de tarjetas en azul institucional `#102A43` y el texto de apoyo en `#475569`. Subrayar los enlaces. Acompañar el color con una etiqueta visible y un icono de trazo oscuro del repertorio del portal. Los iconos que acompañan texto son decorativos para lectores de pantalla.

En las crónicas, asignar el tema por contenido. La 000 usa Educación, la 001 usa Proyectos y la 002 usa Investigación. Publicaciones identifica el acceso al conjunto. Mantener la portada en blanco e hielo con el bloque azul institucional. Conservar en las tarjetas la posición para una ilustración aprobada entre su encabezado y el resumen o los enlaces, con dimensiones declaradas al incorporarla.

## Arquitectura del portal

| Entrada | Destinos |
|---|---|
| Inicio | Presentación ADL, acceso a proyectos y Crónicas |
| Proyectos | Portafolio, productos, herramientas y experiencias |
| Investigación | Observatorio de IA, Red Piezométrica y futuras investigaciones publicables |
| Educación | Banco de Problemas del Caribe, Constructor Visual de Chatbots, experiencias y accesos institucionales existentes |
| Publicaciones | Crónicas destacadas, IA al Día y Aula Inteligente, con sus archivos y frecuencias propios |
| Sobre ADL | Perfil completo, trayectoria, servicios, método y contacto |

Mantener Crónicas visible en escritorio y móvil. Conservar rutas históricas, redirecciones, identificadores de secciones y publicaciones generadas por Jekyll. El prototipo enlaza las páginas publicadas. El menú móvil devuelve el foco al disparador al cerrarse con Escape y lo lleva a la sección al elegir un destino. Al integrarlo, usar rutas internas del portal y validar redirecciones, enlaces profundos y build de Jekyll.

## Orden editorial de Crónicas

1. **000 · INEM Explora IA.** La crónica interactiva preexistente conserva su ruta en Experiencias.
2. **001 · El servidor del multiverso.** Primera publicación inaugural de la revista.
3. **002 · ¿De dónde carajos salió ConfortLab?** Segunda publicación inaugural de la revista.

La **003** podrá ocupar un bloque de lectura recomendada como historia fundacional, por encima del listado, cuando cuente con aprobación editorial y una URL pública comprobada. Reutilizar una tarjeta editorial con el rótulo «Historia fundacional · Lectura recomendada», el título aprobado y su enlace. Mantener la secuencia 000 → 001 → 002 en el listado y reservar 003 para su propia entrada. La portada presenta las tres obras publicadas y omite el bloque de recomendación mientras esté pendiente.

## Componentes y dirección editorial

| Componente | Contrato de presentación |
|---|---|
| Hero de sección | Título, introducción, acción principal y espacio de imagen opcional. Reservar tamaño de imagen para evitar saltos. |
| Portada de crónica | Imagen aprobada o edición tipográfica. Mantener el título como texto HTML. |
| Tarjeta de publicación | Categoría si orienta la lectura, título con destino, descripción breve cuando aporte y fecha cuando sea conocida. |
| Imagen de artículo | `figure` y `figcaption` cuando aporten contexto, con dimensiones, texto alternativo y crédito según corresponda. |
| Cronología y diagrama | Lista semántica en orden, fechas con la precisión de la fuente, detalles nativos y equivalente textual para relaciones y diagramas. |
| Audiovisual | Cartel local, control explícito para iniciar, subtítulos o transcripción y alternativa de bajo consumo de datos. |

## Sistema de ilustración editorial ADL v1

Ilustración semicaricaturesca, cálida y expresiva. Representar personas, objetos y paisajes del Caribe colombiano que pertenezcan a la historia. Usar luz cálida, gestos naturales y un foco narrativo claro. El titular y ChatGPT proporcionan y revisan los originales. Mantener el logotipo v4.0 en su panel limpio y en su archivo oficial.

| Posición | Composición |
|---|---|
| Inicio | Figura panorámica 16:9 debajo del bloque institucional. Dar prioridad a la identidad y al título en la primera pantalla. |
| Proyectos, Investigación, Educación y Publicaciones | Marco 4:3 entre el encabezado y el resumen de cada tarjeta. |
| Perfil profesional | Retrato aproximadamente 4:5. La caricatura del Banco se sirve como WebP original de 650 × 812 px y 65.226 bytes. |
| Tarjetas de crónicas | Imagen con proporción original entre título y resumen, con el rótulo y el título como texto HTML. |
| Portadas de crónicas | Imagen con proporción original, con foco reconocible en móvil y alternativa tipográfica cuando falte arte aprobado. |

Usar `figure.editorial-figure` con `img`, ancho y alto intrínsecos y crédito en `figcaption` si aporta contexto. Escribir un texto alternativo que describa la información visual, o usar `alt=""` si la imagen es decorativa. Optimizar derivados WebP o AVIF, usar `srcset` cuando haya variantes, cargar imágenes posteriores al primer bloque bajo demanda y mantener el encuadre sin recortar rostros o elementos narrativos. El retrato actual se conserva byte por byte. Las demás posiciones admiten el original cuando llegue y quedan sin huecos visibles mientras esté pendiente.


### Integración de la colección gráfica · 30/11/2026

Las cuatro tarjetas de la portada usan `_includes/tema-ilustracion.html` entre su título y resumen. El componente se activa en el build de Jekyll al incorporar el WebP de 480 px revisado y solo anuncia variantes que existen en el repositorio. Las rutas de archivo son `assets/editorial/temas/<tema>-<ancho>.webp`, con los temas `proyectos`, `investigacion`, `educacion` y `publicaciones`. Si falta el WebP base, la tarjeta conserva su composición tipográfica.

| Familia | Anchos WebP | Límites por variante |
|---|---|---|
| Temas (4:3) | 320 × 240 / 480 × 360 / 800 × 600 px | 40 / 65 / 110 KB |
| Tarjetas de crónicas | 320 / 480 / 800 px | 40 / 65 / 110 KB |
| Inicio, revista y portadas 000–002 | 640 / 960 / 1600 px | 90 / 145 / 220 KB |

Las cuatro tarjetas temáticas comparten un marco 4:3 para alinear títulos, ilustraciones y resúmenes. Proyectos e Investigación usan los originales aprobados de encuadre cercano a 4:3, con ajuste mínimo al exportar. Educación y Publicaciones conservan íntegro el encuadre panorámico con bandas del fondo semántico de su tarjeta. Mantener el protagonismo en el software, los dispositivos, los métodos y los espacios de trabajo. Toda gráfica o medición incluida en estas ilustraciones es ilustrativa y carece de valor como evidencia experimental.

Las crónicas conservan su encuadre original. La Crónica 001 mantiene 3:2 y los demás panoramas se aproximan a 16:9. Las figuras utilizan carga diferida, decodificación asíncrona, dimensiones intrínsecas y `sizes` según su posición. Los títulos siguen en HTML y los alternativos informativos distinguen las escenas ficticias de las evidencias de campo.

La colección de recepción y su manifiesto se conservan en Drive y en una copia local fuera del repositorio. Las correcciones de marca en las piezas afectadas usan el SVG maestro ADL v4.0 y el PNG oficial INEM aportado. El retrato histórico del Banco se conserva hasta aprobación expresa de una sustitución. El candidato y la portada de revista quedan sujetos a revisión visual final.

Recepción y presupuestos en [ADL-CX-CIERRE-PENDIENTES-01](https://drive.google.com/file/d/144q6m7_v2zOn5JEdVKrd1X-FptdkMGtx).

## Microinteracciones

- Mostrar los destinos mediante enlaces subrayados y foco visible. En tarjetas, reforzar el subrayado al apuntar o enfocar.
- Reservar las transiciones visuales de 140 ms para cambios de color de botones en dispositivos con puntero y con movimiento permitido.
- Usar detalles nativos para el perfil y la cronología de la Crónica 001. La cronología presenta hechos y fechas publicados y enlaza el diagrama explicativo existente. Los estados se entienden mediante texto, teclado y estructura HTML.

## Responsive, accesibilidad y peso

- Objetivo WCAG 2.2 AA. Verificar foco visible, orden de tabulación, contraste, tamaño objetivo, nombres accesibles, zoom, lectura lineal y reducción de movimiento. Probar navegación y contenido básico con JavaScript deshabilitado.
- Usar CSS flexible desde 320 px. Pasar de una a varias columnas según el contenido. Las tarjetas deben admitir títulos amplios sin truncar información.
- Evitar animación automática y desplazamientos ornamentales. Un cambio de estado puede usar una transición breve cuando aporte orientación y `prefers-reduced-motion` lo permita.
- Usar HTML/CSS/JS nativo, recursos locales y carga diferida debajo del primer bloque. Mantener ilustraciones comprimidas (WebP/AVIF cuando proceda), con `srcset` y dimensiones. Dejar recursos audiovisuales bajo interacción explícita.
- Validar con navegadores de escritorio y móvil, teclado, QA de rutas y de identidad. La verificación del prototipo no certifica conformidad WCAG completa.

## Navegación y orientación

- Compartir la cabecera de `_includes/adl-navegacion.html` y el orden de secciones de `_data/adl_navigation.yml`. Inicio, Proyectos, Investigación, Educación, Publicaciones y Sobre ADL enlazan la raíz o sus anclas. El logotipo siempre vuelve a la raíz. Crónicas ADL mantiene un acceso directo.
- Marcar la sección de pertenencia con subrayado, énfasis y `aria-current="location"`. En el inicio, `aria-current="page"` identifica la raíz y el estado de ubicación se ajusta al fragmento activo. El desplegable móvil usa `details` nativo y mantiene los enlaces utilizables con JavaScript desactivado.
- Usar una ruta jerárquica antes del contenido de páginas internas, con `nav` etiquetado «Ruta de navegación», lista ordenada, ancestros enlazados y un único elemento final con `aria-current="page"`. Definir los ancestros en el registro de navegación y usar destinos publicados o candidatos existentes.
- Mantener en una fila compacta los enlaces contextuales del Banco de Problemas, Crónicas y el Observatorio. En herramientas, artículos y fichas, conservar los índices y acciones particulares dentro del contenido. Las aplicaciones institucionales enlazadas mantienen sus propias reglas.
- Usar el [inventario de productos](docs/INVENTARIO_PRODUCTOS.md) para alinear catálogo y fichas. Separar la identidad de la solución y la institución piloto. Marcar nombres de trabajo, evidencia, madurez y requisitos de adaptación. Reservar las demostraciones públicas para ejemplos sintéticos revisados.

## Política de visibilidad editorial

La vitrina pública muestra soluciones, investigaciones, experiencias, herramientas y prototipos pertinentes cuya divulgación está autorizada. La ficha distingue su madurez, el alcance público y las condiciones de acceso al recurso.

Los proyectos en pausa, suspendidos, retirados o sin actividad y autorización de divulgación quedan en los registros de continuidad. Sus fichas históricas y rutas se conservan. Las tarjetas, filtros, leyendas y cifras de la vitrina se basan en las iniciativas visibles y excluyen las entradas históricas.

## Continuidad

Fuentes del portal: [README del portal](https://github.com/ljarias/ljarias.github.io/blob/4f8e880e0be7122789c33fdb050c9f74fff7d3c5/README.md), [tokens](assets/brand/adl-tokens.css), [identidad oficial](https://github.com/ljarias/ljarias.github.io/blob/4f8e880e0be7122789c33fdb050c9f74fff7d3c5/assets/brand/logo/v4.0/README.md) y estándar ADL–INEM en `proyectos-estado-maestro`. AVI-01 aporta una cronología legible y el diseño de su contrato de datos. Toda integración de datos privados requiere una proyección pública revisada.

### Fuente de la vitrina y del portafolio

Productos y Portafolio comparten el registro público, las tarjetas y los filtros. Productos agrupa la selección por investigaciones educativas, pilotos, herramientas abiertas y otros proyectos. Portafolio conserva su organización por etapa. Los iconos reutilizan el conjunto SVG de ADL y los enlaces conducen a las fichas o recursos canónicos.
