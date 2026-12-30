# Prueba de lectura CR3

Un mismo modelo resolvió seis encargos ficticios con cuatro variantes de Criterio en sesiones separadas. Cada respuesta debía tener entre 80 y 150 palabras y respetar las notas en modo strict. Los 24 textos están en los archivos JSON de cada variante.

| Archivo | Variante | Cambio al final de SKILL.md |
| --- | --- | --- |
| p.json | v0.1 | Sin cambios |
| q.json | Economía del lenguaje | economia.md |
| r.json | Libertad de estructura | estructura.md |
| s.json | Combinada | economia.md y después estructura.md |

La base común es el commit `a986415d23b1892155f9baa9bec3e02c5ac5bc6c`. Las respuestas de estructura y combinada al primer caso repitieron una cifra. Las mismas sesiones revisaron ese pasaje para cumplir la comprobación de integridad. Se usaron las versiones revisadas. No se incluyeron perfiles de voz ni muestras personales.

## Selección

Cada pareja se enfrenta una vez. Cada variante aparece en tres rondas y al menos una vez en cada lado. La clave contiene las opciones A y B de cada ronda en ese orden. No la enseñes al lector hasta que termine de votar.

El script normaliza las palabras e ignora mayúsculas y puntuación. Calcula la similitud de las secuencias con SequenceMatcher en ambos sentidos y usa la mayor. Descarta las parejas que alcanzan 0,83. El umbral es experimental. Mide coincidencias de palabras en su contexto inmediato y puede pasar por alto dos formas de decir lo mismo.

Entre las distribuciones posibles elige la que minimiza la similitud máxima. Desempata con la suma de las similitudes y después por orden de generación. Esta selección favorece contrastes visibles. El género y el rival cambian a la vez. Un lector y un solo cruce por pareja sirven para proponer cambios que habrá que volver a probar.

## Reproducción

Ejecuta estos comandos desde el directorio de la prueba con Python 3.10 o posterior.

```sh
python3 -m unittest
python3 prueba.py preparar > data.js
python3 prueba.py
```

El segundo comando reconstruye la clave y los textos del formulario a partir de las muestras guardadas. El último interpreta la primera línea que se pegue en la terminal. Después de CR3 van seis votos separados por espacios. A y B indican una preferencia, AB una mezcla, X un descarte y el signo igual un empate. Revisa las notas aparte. Los votos de prueba no forman parte del recuento.
