# Prueba de la v0.1 en preparación

30 de diciembre de 2026. Dos modelos resolvieron los [mismos diez encargos](encargos.json). Cada uno trabajó en sesiones independientes, con y sin Criterio y con esfuerzo de razonamiento medio. El perfil privado de voz quedó fuera de las pruebas.

## Qué prefirieron los evaluadores

Dos sesiones de IA leyeron cada pareja de textos a ciegas, una por cada orden de presentación. Cada pareja cuenta una vez. Si el dictamen cambió, el resultado figura en la columna "Sin acuerdo". Los tres empates corresponden a respuestas idénticas.

| Modelo | Tarea | Con Criterio | Sin guía | Empate | Sin acuerdo |
| --- | --- | ---: | ---: | ---: | ---: |
| GPT-6.3 Astra | Redacción | 3 | 2 | 0 | 1 |
| GPT-6.3 Astra | Revisión | 3 | 0 | 1 | 0 |
| GPT-6.2 Sol | Redacción | 2 | 1 | 0 | 3 |
| GPT-6.2 Sol | Revisión | 0 | 1 | 2 | 1 |
| Total | 20 pares | 8 | 4 | 3 | 5 |

| Encargo | Astra | Sol |
| --- | --- | --- |
| G01 · Post técnico | Sin acuerdo | Sin acuerdo |
| G02 · Artículo divulgativo | Sin guía | Criterio |
| G03 · README | Criterio | Sin acuerdo |
| G04 · Caso de estudio | Criterio | Criterio |
| G05 · Perfil profesional | Sin guía | Sin acuerdo |
| G06 · Columna de opinión | Criterio | Sin guía |
| S01 · Autoría de una medición | Criterio | Empate |
| S02 · Cifras y sujetos | Empate | Empate |
| S03 · Causalidad | Criterio | Sin acuerdo |
| S04 · Grado de certeza | Criterio | Sin guía |

El caso de estudio fue el único encargo en el que ambos modelos obtuvieron una preferencia estable a favor de Criterio. En Sol, la revisión del texto sobre las tijeras perdió un matiz. "Me pareció difícil" deja abierta la posibilidad de haber intentado cortar. El original anticipaba la dificultad.

En las 40 respuestas, el auditor no emitió avisos. Las ocho revisiones pasaron el control de integridad. El ejemplo de las tijeras muestra el límite de esas comprobaciones.

## Cómo interpretar la prueba

- Se generó una sola pareja por modelo y encargo. Los jueces fueron modelos de IA. La muestra sirve para localizar fallos y preparar una evaluación humana.
- Hubo un ensayo previo con los mismos encargos para afinar las pautas de género. Estos resultados describen la versión posterior. Las tareas son conocidas y las preferencias pueden cambiar en textos nuevos.
- Se usaron las semillas 8219 para Astra y 9256 para Sol. Las semillas reproducen la colocación de las respuestas. La redacción y los votos pueden variar entre ejecuciones.
- [Procedimiento de comparación](README.md#comparación-a-ciegas). Mantén fuera de Git las respuestas de cada sesión.

## Prueba de integridad con ocho cambios deliberados

El control local pasó de detectar cuatro a seis cambios sobre la misma selección de textos. Sigue detectando una cantidad alterada, una resolución distinta, el cambio de un botón entrecomillado y un enlace sustituido. Ahora detecta también el cambio de minutos a segundos y el intercambio de dos plazos cuando solo uno lleva la unidad escrita.

Aún se le escapan el cambio de sujeto y la conversión de una impresión en un hecho. Si ambas cifras van seguidas de la misma unidad, también puede pasar por alto que hayan cambiado de dueño. La [revisión de sentido](../skills/criterio/references/sentido.md) cubre esos casos. Las ocho alteraciones se eligieron para explorar límites concretos.
