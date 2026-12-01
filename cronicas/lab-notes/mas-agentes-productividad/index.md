---
layout: "nota-adl"
adl_page: "ln-002"
title: "Más agentes no siempre significan más productividad"
description: "Dividir una tarea solo ahorra tiempo si el trabajo vuelve a reunirse con claridad."
note_id: "LN-002"
note_series: "lab-notes"
topic: "Coordinación de ingeniería"
byline: "Editorial Arias Data Lab"
publication_date: "2026-12-01"
minutes: 3
related_url: "/cronicas/lab-notes/ingenieria-sigue-siendo-necesaria/"
related_label: "La IA puede escribir código. La ingeniería sigue siendo necesaria."
---
Hay una forma sencilla de desperdiciar la velocidad de dos asistentes. Se les entrega la misma parte de un proyecto, los dos trabajan y al final una tercera persona debe descubrir qué cambios se contradicen, cuáles se repiten y a qué versión corresponden las pruebas. En ese momento la tarea pendiente ya es otra. Consiste en reconstruir el estado del proyecto.

Los antecedentes de ADL documentan un caso de integración con dos piezas dependientes del mismo centro de seguimiento. La incorporación se hizo en orden y con revisión cruzada. El trabajo de cada pieza podía avanzar por separado, pero para integrar la segunda había que comprobar qué parte de la primera ya estaba disponible en la rama de referencia. Las pruebas tuvieron sentido porque se asociaron a commits concretos. El caso permite estudiar la coordinación. El expediente no aporta un experimento comparativo del tiempo que habría invertido un solo agente.

Hay separaciones que sí ayudan. Una persona puede implementar mientras otra contrasta una fuente documental o revisa un cambio ya fijado. La revisión puede producir evidencia sin disputar el mismo archivo. Si varias tareas deben escribir en un repositorio, es prudente acordar un responsable por tramo y utilizar ramas o árboles de trabajo separados. La separación física facilita proteger cambios. La coordinación sigue dependiendo de que quien recibe el trabajo sepa en qué commit debe continuar.

Un relevo breve es suficiente cuando responde cuatro preguntas. Qué quedó en el último commit, qué está comprobado, qué sigue abierto y quién conserva el turno de escritura. Si aparece una reserva activa, el relevo puede aplazarse mientras se continúa con una tarea que no comparta archivos. Las decisiones críticas pueden necesitar medidas adicionales de exclusión y recuperación. La documentación ordinaria suele requerir menos.

El mismo criterio se aplica a los descubrimientos. Si dos asistentes comparan herramientas, cada uno puede buscar evidencia diferente bajo un criterio común. Uno examina compatibilidad y otro comprueba licencias. Al terminar, las conclusiones se pueden reunir porque comparten un objeto de revisión. En cambio, pedir dos implementaciones simultáneas del mismo cambio implica decidir de antemano qué diferencia se quiere observar y quién resolverá la integración. Esa carga puede estar justificada para una investigación deliberada y ser innecesaria para un ajuste ordinario.

Un equipo que quiera comparar sus opciones puede registrar el tiempo hasta el primer resultado verificable, las intervenciones humanas requeridas para reconciliarlo y las tareas que debieron rehacerse. Hace falta acordar esa medida antes de comparar. Así se puede discutir qué conviene paralelizar con observaciones concretas, sin dar por hecho que el número de mensajes o de procesos representa el valor entregado.

La ganancia de sumar agentes se decide antes de asignarles trabajo. Conviene buscar fronteras que permitan producir y verificar en paralelo. Si el resultado depende de una sola decisión o de la misma superficie de escritura, una secuencia explícita puede consumir menos coordinación. Medir ese costo evita confundir una cola llena de actividad con un trabajo que ya se puede entregar.
