---
layout: "nota-adl"
adl_page: "eln-002"
title: "Enseñar a descubrir un trigger antes de escribirlo"
description: "Una regla, un evento y un resultado esperado preparan la escritura del código."
note_id: "ELN-002"
note_series: "edulab-notes"
topic: "Didáctica de bases de datos"
byline: "Editorial Arias Data Lab"
publication_date: "2026-12-01"
minutes: 2
related_url: "/cronicas/edulab-notes/examen-como-laboratorio/"
related_label: "El día que un examen se convirtió en un laboratorio."
reference_label: "Ernesto Amarú Galvis Lista y Alexander Bustamante Martínez. Bases de datos relacionales. Editorial Unimagdalena, 2023."
reference_url: "https://libros.unimagdalena.edu.co/bases-de-datos-relacionales-0fm4w.html"
---
Una calificación pertenece a una canción y sucede en una fecha. ¿Qué debe ocurrir si la fecha registrada está en el futuro? Antes de escribir SQL, la pregunta obliga a revisar cuándo se conoce el dato y en qué momento conviene aplicar la regla. Es un ejemplo adecuado para empezar a pensar en disparadores de base de datos.

El capítulo sobre programación procedimental de «Mis Canciones» contiene casos de validación y auditoría. En PostgreSQL, un disparador por fila permite examinar los valores pertinentes al evento. En una inserción se puede consultar la nueva fila mediante NEW. En una actualización están disponibles la fila anterior y la nueva, OLD y NEW, según la operación. En una eliminación interesa la fila anterior. Esta nueva redacción presenta una secuencia didáctica derivada del material y la guía de proyecto. El relato específico de aula sigue sin documentarse.

Un primer paso consiste en escribir la regla con palabras corrientes. Luego se identifican las operaciones relevantes. Si la fecha también puede cambiar con una edición, conviene contemplar la actualización además de la inserción. Un tercer paso es decidir el efecto. La validación de un valor que se va a guardar y el registro de una modificación ya realizada persiguen fines distintos. Por último, se preparan registros ficticios que cubran el caso aceptado, el rechazado y un valor de borde que obligue a precisar la condición.

En el caso de auditoría aparece otra pregunta útil. ¿Qué cambio debe quedar registrado? Para comparar un atributo antes y después, la actualización ofrece ambas versiones de la fila. La comparación puede hacerse sobre el campo que interesa, teniendo en cuenta cómo se manejan los valores nulos. Antes de escribir la función, el estudiante puede anticipar qué columnas conservará la evidencia y justificar por qué. Para reglas que se expresen claramente con una restricción nativa, vale la pena evaluar esa opción primero.

La propuesta de actividad termina al mostrar los resultados y explicar qué evento disparó la regla. La guía de proyecto ya incorpora programación del lado del servidor y sustentación. Un ejercicio acotado de este tipo prepara para esa explicación. Descubrir el disparador es reconocer una decisión que se repite alrededor de un cambio de datos y poder justificar dónde debe ejecutarse.
