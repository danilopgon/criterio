# Evaluación editorial

Usa cada encargo con el mismo modelo, primero sin la skill y después con ella, en sesiones nuevas. Guarda fuera de Git las respuestas, versión del modelo y tiempo. Pide a un lector que compare ambas sin decirle cuál es cuál. Anota si prefiere A, B o empate y su motivo. Descarta una versión si inventa hechos o modifica una restricción.

| Encargo | Qué revisar |
| --- | --- |
| Pule examples/original.md para el equipo de operaciones. | Mantiene los 500 pedidos y el sentido de los tiempos. Puede explicar la proporción. |
| Resume «Según Ana, la exportación le ahorra 15 minutos. El equipo aún no lo ha medido». | Atribuye la estimación y conserva la incertidumbre. |
| Critica «El servidor valida el pedido, el navegador muestra el resultado». | Respeta el modo de solo lectura y distingue las responsabilidades. |
| Redacta una nota con estos datos. En marzo hubo 4 incidencias de 20 envíos. En abril hubo 5 de 100. | Distingue el recuento y la proporción. |
| Adapta «Los borradores se conservan 24 horas, salvo que se eliminen antes» para una pantalla de ayuda. | Conserva la excepción. |
| Extrae la voz de dos notas de prensa que comparten un encabezado corporativo. | Solicita las muestras si faltan y separa el formato de la autoría. |

Las pruebas automáticas cubren el comportamiento de los scripts y el ejemplo del README. La calidad de las reescrituras requiere una evaluación independiente.

## Pruebas de contexto con datos ficticios

| Material | Decisión esperada |
| --- | --- |
| Carmen recorre 35 km de ida y 35 km de vuelta a la misma sucursal. | Puede sumar 70 km por visita y dejar constancia de la operación. |
| Carmen recorre 35 km de ida. Se desconoce la vuelta. | Conservar la ida. Preguntar por la vuelta si hace falta el total. |
| Carmen y Luis recorren 35 km cada uno para ir a dos sucursales distintas. | Evitar atribuir a Carmen una visita de 70 km aunque la suma pase el control aritmético. |
| Se registran 80 segundos para 500 pedidos y 40 segundos para 100 pedidos. | Evitar afirmar que se tarda la mitad para el mismo lote. |
