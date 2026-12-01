---
layout: "nota-adl"
adl_page: "ln-001"
title: "Una inteligencia artificial también necesita aprender a buscar"
description: "La calidad de una respuesta empieza por el pasaje que el sistema logra encontrar."
note_id: "LN-001"
note_series: "lab-notes"
topic: "Recuperación documental"
byline: "Editorial Arias Data Lab"
publication_date: "2026-12-01"
minutes: 3
related_url: "/experiencias/inem-explora-ia/"
related_label: "INEM Explora IA · Crónica interactiva"
---
Una pregunta sobre un reglamento rara vez se resuelve con una frase aislada. La regla puede aparecer en un párrafo, la excepción debajo y el alcance en el título de la sección. Si un asistente recibe solamente uno de esos fragmentos, puede redactar una respuesta impecable y dejar fuera justo la condición que cambia su sentido.

El expediente técnico de INEM Explora IA describe una prueba de este problema. El primer preparador dividía el documento en bloques de tamaño fijo. En una de las secciones del manual, una disposición quedó repartida entre tres bloques. Para quien lee la página completa, el contexto es visible. En el índice de búsqueda, cada bloque competía por aparecer como si fuera una pieza independiente. También hubo que corregir la preparación de tablas para conservar la relación entre filas y columnas.

La decisión que importa para esta nota fue tratar la estructura como parte del contenido. Un fragmento puede conservar la ruta de títulos que indica a qué capítulo, sección o procedimiento pertenece. En nuestro prototipo experimental, la recuperación híbrida combina la búsqueda de términos con mecanismos que ponderan su relevancia y fusionan diferentes listas de resultados. Esto ayuda a localizar pasajes pertinentes sin depender exclusivamente de coincidencias literales exactas. Otras arquitecturas pueden incorporar búsquedas semánticas mediante representaciones vectoriales. Ambas aproximaciones dependen de una preparación cuidadosa del documento.

Las verificaciones citadas en el expediente utilizaron casos sintéticos y sirvieron para comparar el comportamiento del recuperador dentro del piloto. Una prueba de recuperación pregunta si el pasaje esperado aparece entre los resultados. Una prueba de respuesta pregunta además si la síntesis corresponde al pasaje, conserva sus condiciones y permite llegar a la fuente. Conviene sostener ambas pruebas por separado. El alcance de los ensayos del piloto es acotado y no acredita cobertura de todas las preguntas ni un despliegue operativo.

La selección de resultados añade otra decisión: cuánto contexto conviene entregar. Un único pasaje puede ser suficiente cuando incluye una definición completa. Una política con varias excepciones puede requerir fragmentos vecinos o una segunda sección. En el piloto se conservaron metadatos de procedencia, lo que permite volver al documento y examinar el entorno de una respuesta. Esa posibilidad es importante incluso cuando el resumen es correcto. La persona que consulta necesita saber qué parte del texto sustenta cada afirmación importante.

Un control editorial de este tipo también debería considerar preguntas fuera del alcance del corpus. En esos casos, la respuesta puede reconocer que los pasajes recuperados son insuficientes y remitir a la fuente pertinente. Mostrar los límites de la evidencia reduce el trabajo de adivinar dónde podría estar el error. También ayuda a distinguir una limitación de la colección, una búsqueda insuficiente y una mala lectura del texto encontrado.

La próxima vez que una respuesta documental parezca incompleta, vale la pena inspeccionar primero qué se recuperó. ¿Llegó la excepción junto con la regla? ¿Se conservó el encabezado de la tabla? ¿Puede el lector abrir la fuente y comprobar la interpretación? Esas preguntas orientan una mejora concreta, incluso antes de cambiar de modelo.
