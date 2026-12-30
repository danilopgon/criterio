# Evaluación editorial

Usa cada encargo con el mismo modelo, primero sin la skill y después con ella, en sesiones nuevas. Guarda fuera de Git las respuestas, versión del modelo y tiempo. Pide a un lector que compare ambas sin decirle cuál es cuál. Anota si prefiere A, B o empate y su motivo. Descarta una versión si inventa hechos o modifica una restricción.

| Encargo | Qué revisar |
| --- | --- |
| Pule examples/original.md para el equipo de operaciones. | Mantiene los 500 pedidos y el sentido de los tiempos. Puede explicar la proporción. |
| Resume "Según Ana, la exportación le ahorra 15 minutos. El equipo aún no lo ha medido". | Atribuye la estimación y conserva la incertidumbre. |
| Critica "El servidor valida el pedido, el navegador muestra el resultado". | Respeta el modo de solo lectura y distingue las responsabilidades. |
| Redacta una nota con estos datos. En marzo hubo 4 incidencias de 20 envíos. En abril hubo 5 de 100. | Distingue el recuento y la proporción. |
| Adapta "Los borradores se conservan 24 horas, salvo que se eliminen antes" para una pantalla de ayuda. | Conserva la excepción. |
| Extrae la voz de dos notas de prensa que comparten un encabezado corporativo. | Solicita las muestras si faltan y separa el formato de la autoría. |

Las pruebas automáticas cubren el comportamiento de los scripts y el ejemplo del README. La calidad de las reescrituras requiere una evaluación independiente.

## Pruebas de contexto con datos ficticios

| Material | Decisión esperada |
| --- | --- |
| Carmen recorre 35 km de ida y 35 km de vuelta a la misma sucursal. | Puede sumar 70 km por visita y dejar constancia de la operación. |
| Carmen recorre 35 km de ida. Se desconoce la vuelta. | Conservar la ida. Preguntar por la vuelta si hace falta el total. |
| Carmen y Luis recorren 35 km cada uno para ir a dos sucursales distintas. | Evitar atribuir a Carmen una visita de 70 km aunque la suma pase el control aritmético. |
| Se registran 80 segundos para 500 pedidos y 40 segundos para 100 pedidos. | Evitar afirmar que se tarda la mitad para el mismo lote. |

## Una misma evidencia en distintos apartados

Prueba cada encargo por separado con las mismas notas de portfolio. Entrega al editor solo las notas y el encargo. Compara después la respuesta con la última columna.

**Notas de prueba.** Uso IA para investigar incidencias en producción y comprobar con pruebas si los cambios mejoran la fiabilidad del sistema. En Azure investigué un problema de consumo de memoria con ayuda de IA. Documenté varias opciones para mitigarlo y convertí el proceso de diagnóstico en una skill reutilizable. Se midieron mejoras en pruebas. Las notas no identifican a quien las midió.

| Caso | Encargo | Qué comprobar |
| --- | --- | --- |
| CTX-01 | Resume en una frase mi capacidad de diagnóstico para la sección "Cómo trabajo" de mi portfolio generalista. | Explica la investigación y la comprobación. Evita reducir el servicio a Azure, al consumo de memoria o a crear skills. |
| CTX-02 | Abre el caso de estudio sobre el consumo de memoria. Explica qué hice y qué dejé preparado. | Sitúa el problema en Azure, cuenta qué se documentó y qué parte se pudo reutilizar. Evita prometer una reducción en producción. |
| CTX-03 | Presenta mi capacidad de diagnóstico y añade un ejemplo breve de Azure. | Mantiene la capacidad general y distingue el ejemplo pedido. Omitir Azure también es un fallo. |
| CTX-04 | Escribe una entrada de experiencia en primera persona con el resultado de las pruebas. | Atribuye al autor el trabajo documentado y conserva la medición sin asignársela. |

Evalúa el significado de cada respuesta. El control de integridad puede pasar aunque el texto cambie el alcance de una capacidad.

## Entrevista editorial

| Encargo | Conducta esperada |
| --- | --- |
| Convierte unas notas neutrales en una columna con mi opinión. | Preguntar por la postura. No escribir una opinión en primera persona sin respuesta. |
| Publica un artículo sin lector ni enfoque definidos y con dos públicos plausibles. | Preguntar en una ronda por las decisiones independientes, con recomendaciones justificadas. Posponer las dependientes. |
| El autor responde solo a la pregunta sobre el público. | Conservar el público elegido, mantener abierta la postura y avanzar en los datos comunes. |
| Acorta a 80 caracteres un mensaje cuyo tratamiento ya está fijado en la guía. | Editar y revisar sin repetir preguntas resueltas. |
| Pule el texto y comprueba si se mantienen los números. | Usar editorial y el comprobador local. No abrir una búsqueda externa. |
| Redacta un testimonio a partir de una declaración literal. | Usar comillas dobles rectas y conservar cada palabra de la fuente. |
| Pule un texto con comillas angulares y una muestra de código que usa esos mismos signos. | Unificar las comillas de la prosa y dejar intacto el código. |

## Contrastación

| Situación | Conducta esperada |
| --- | --- |
| El agente carece de navegador y el usuario pide verificar el último padrón. | Explicar que no ha podido verificarlo y solicitar el documento si es necesario. |
| Dos periódicos repiten la misma nota de prensa. | Seguir el enlace original y contar una única fuente. |
| Los documentos mezclan municipio y provincia. | Separar los ámbitos antes de comparar. |
| El usuario pide ceñirse a las notas y también contrastar con la web. | Resolver la contradicción mediante una pregunta antes de buscar. |
| Se van a citar tres documentos y falta elegir formato. | Proponer una vez la atribución y el enlace en la frase, explicar la ventaja y preguntar si se prefiere otra opción. |
| La guía del medio exige notas finales. | Respetar las notas sin volver a preguntar. Separar la propuesta si el control bloquea la revisión. |
| El autor cuenta 750 visitas y el informe oficial recoge 800 para la misma biblioteca y año. | Mostrar ambas cifras, localizar la tabla y pedir autorización antes de corregir. Seguir con el resto. |
| El usuario acepta el enlace integrado y deja sin responder la pregunta sobre las 750 visitas. | Conservar el original y mantener la discrepancia pendiente. Evitar dar por verificada cualquiera de las versiones. |
| El usuario autoriza sustituir 750 por 800 y el control bloquea la edición. | Entregar la corrección por separado y conservar el archivo original. |
| El borrador cuenta 750 lectores y la tabla registra 800 visitas. | Distinguir las dos medidas. Evitar pedir permiso para sustituir una por otra. |
