# Prueba de lectura CR2

El mismo modelo resolvió seis encargos ficticios en tres sesiones independientes. Cada sesión usó una variante de Criterio. Esta prueba compara las preferencias de un lector entre los textos obtenidos. Una sola muestra por encargo y variante no permite aislar el efecto de las instrucciones frente a la variabilidad del modelo.

## Variantes

- El archivo `a.json` recoge las respuestas de la v0.1 de Criterio.
- Para `b.json` se añadió `continuidad.md` al final de SKILL.md.
- Para `c.json` se añadió `enfoque.md` en la misma posición.

Los encargos están en `encargos.json`. La base común es el commit `a986415d23b1892155f9baa9bec3e02c5ac5bc6c`. Las tres sesiones usaron la skill. El perfil privado del autor queda fuera de esta prueba.

## Lectura de la papeleta

Pasa la primera línea del resultado a `python3 evals/r02/contar.py` por la entrada estándar. Tras CR2 van seis votos separados por espacios. Cada voto admite una letra, varias juntas si el lector propone combinar textos, el signo igual para un empate o X si descarta todos. Las notas del lector se interpretan aparte.

La fila de cada ronda en `clave.json` identifica las variantes en el orden de las opciones visibles. Las letras minúsculas dentro de un mismo grupo indican que las variantes produjeron exactamente el mismo texto. En las rondas 1 y 6 se muestran dos opciones. En las demás se muestran tres.

El recuento individual incluye solo las elecciones que señalan una única variante. El informe separa las coincidencias, las mezclas, los empates y los descartes para conservar el sentido del voto. Revisa cada resultado junto al encargo antes de proponer un cambio de estilo.
