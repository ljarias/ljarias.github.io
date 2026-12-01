---
layout: "nota-adl"
adl_page: "ln-004"
title: "¿Cuánto tiempo trabajamos realmente con IA?"
description: "La duración de una sesión, la actividad del asistente y la dedicación humana describen cosas distintas."
note_id: "LN-004"
note_series: "lab-notes"
topic: "Medición y dedicación"
byline: "Editorial Arias Data Lab"
publication_date: "2026-12-01"
minutes: 2
related_url: "/cronicas/lab-notes/construir-memoria/"
related_label: "Construir software también implica construir memoria."
---
Si una conversación con un asistente empieza a las nueve y termina a las once, el calendario contiene dos horas entre esos puntos. Dentro de ese intervalo puede haber una corrección breve, una espera automática, una lectura larga y trabajo fuera de la conversación. Basta este ejemplo hipotético para ver que el intervalo aporta una medida cronológica y deja abierta la pregunta por la dedicación.

La especificación de medición de ADL separa varias magnitudes. La primera proviene del inicio y el fin de una sesión. Si dos sesiones se traslapan, su unión cronológica cuenta cada minuto del calendario una sola vez. Puede ser útil para entender cuándo se produjeron eventos que el sistema observó. La segunda magnitud se estima con ventanas alrededor de turnos o eventos del asistente. Cambiar el ancho de esas ventanas cambia la estimación. Describe intensidad de uso bajo una convención explícita. La dedicación humana declarada se conserva por separado, con indicación de si fue medida o estimada.

Esta separación también protege la interpretación de los días vacíos. Un día sin eventos de una herramienta puede haber incluido trabajo en otro asistente, en un editor o fuera del computador. Y una sesión que sí aparece en el registro puede quedar sin asociar a un proyecto cuando faltan referencias suficientes. En ambos casos, exhibir el vacío con su explicación aporta más información que rellenarlo por conveniencia.

Una decisión simple mejora cualquier tablero de este tipo. Escribir la pregunta a la que responde cada cifra antes de elegir el gráfico. Para saber cuándo se concentró el uso de una herramienta, interesa la actividad observada. Para estimar cuánto de una jornada se dedicó a un proyecto, se necesita una fuente que capture esa dedicación y un criterio de cobertura. Para contrastar proyectos, conviene poder explicar cómo se asignaron los eventos a cada uno.

Medir con IA empieza por conservar esos significados. La cantidad de mensajes, el intervalo de una sesión y la dedicación declarada pueden aparecer en una misma conversación sobre el trabajo. Cada valor debe llegar acompañado de su unidad, su fuente y el alcance de lo que se observó.
