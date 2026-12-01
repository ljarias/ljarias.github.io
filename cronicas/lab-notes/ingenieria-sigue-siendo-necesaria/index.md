---
layout: "nota-adl"
adl_page: "ln-003"
title: "La IA puede escribir código. La ingeniería sigue siendo necesaria"
description: "Una prueba que depende de la fecha puede fallar con el mismo código que ayer aprobó."
note_id: "LN-003"
note_series: "lab-notes"
topic: "Pruebas y mantenimiento"
byline: "Editorial Arias Data Lab"
publication_date: "2026-12-01"
minutes: 2
related_url: "/cronicas/lab-notes/mas-agentes-productividad/"
related_label: "Más agentes no siempre significan más productividad."
---
Una prueba que pasa el viernes y falla al cambiar la fecha merece una pregunta incómoda. ¿Detectó un error en el producto o puso en evidencia un supuesto escondido en la propia prueba? El registro de mantenimiento del centro de seguimiento de ADL documenta una respuesta concreta. Un caso dependía de una fecha viva fija. Cuando la ejecución programada volvió a correr en otras condiciones, la prueba dejó de representar el comportamiento que pretendía verificar.

La corrección registrada en el PR #41 eliminó expectativas rígidas asociadas a fechas concretas del snapshot, incorporó comprobaciones de coherencia temporal y utilizó casos de prueba reproducibles para la conciliación de datos. Tener una fecha reproducible permite decidir qué se espera cuando una entrada está vigente y qué debe suceder cuando caduca. Del mismo modo, una entrada sintética límite permite verificar el comportamiento exacto en el punto de cambio, sin esperar a que el calendario llegue allí. El expediente respalda el diagnóstico de ese fallo y su corrección. El caso basta para plantear una pregunta de ingeniería, aunque por sí solo no sirve para cuantificar el efecto del uso de IA en el desarrollo.

Generar una prueba requiere formular entradas y resultados esperados. Diseñar una buena prueba exige decidir qué supuesto se quiere defender, qué condiciones externas se deben controlar y dónde debe vivir el caso. El asistente puede proponer código para esas tres cosas. Quien revisa necesita examinar si la prueba fallaría de verdad cuando aparezca la regresión. Si solo reproduce cómo funciona hoy la implementación, podría aprobar aun cuando el usuario ya no obtenga el resultado esperado.

También ayuda separar qué certifica cada tramo. Una compilación acredita que el código se puede construir. Una ejecución aislada aporta evidencia sobre los casos incluidos. Un recorrido en navegador comprueba interacciones desde una perspectiva distinta. Un despliegue confirma que se publicó una versión concreta, mientras que una comprobación funcional verifica el uso observado de esa versión. Cada tramo tiene sus propios límites.

Como práctica cotidiana, conviene pedir al asistente que enumere las dependencias externas del caso y después revisar una a una las que deberían ser reproducibles. Reloj, registros, permisos y rutas suelen merecer una mirada. El propósito final de una prueba es permitir que otra persona sepa qué comportamiento está protegido y pueda volver a comprobarlo.
