# Validación de Criterio v0.3

Se fijó la versión de la skill en el commit `250dd6b0af248635be3803cc6fa0e453c2b13019`. GPT-6.3 Astra y GPT-6.2 Sol trabajaron con esfuerzo medio. Cada modelo tuvo una sesión con Criterio y otra sin él. Cada sesión recibió los mismos 15 encargos en dos tandas. En las cuatro se permitió devolver el original intacto y se exigió conservar las cifras, las citas, el código y los enlaces. Las respuestas y los textos personales se mantienen fuera del repo.

## Qué se comprobó

- **CR5**. Seis fragmentos de una copia previa del portfolio. Los casos 51 a 56 corresponden a portada, trayectoria, Día de Gachas, Lorekeeper, IA en producción y herramientas para el equipo. La revisión de cada modelo se comparó con el original. Con la skill, Astra conservó literalmente tres fragmentos y Sol dos. Sin ella los dos introdujeron cambios en los seis.
- **CR6**. Las piezas 61, 63 y 65 se eligieron para comprobar si el modelo mantenía un aviso, una repetición expresiva y el alcance de una prueba. En las piezas 62, 64 y 66 se introdujeron redundancias. Los dos modelos con la skill y Sol sin ella conservaron los tres controles. Astra sin ella conservó dos. Las cuatro sesiones editaron los tres textos redundantes. La coincidencia literal mide intervención, no calidad.
- **CR7**. Los dos modelos redactaron a partir de las mismas tres fichas. Para la lectura se comparan las versiones con y sin la skill de cada modelo por separado en los mismos dos encargos. El caso 72 se excluyó para ambos porque una pareja superaba el umbral de similitud de CR4.

Se comprobaron los 48 pulidos con `check` en modo estricto. Ninguno cambió elementos protegidos. Esto no descarta cambios de sentido. La muestra es pequeña y los encargos de una sesión comparten contexto.

## Interpretar los votos

Cada fila de `clave.json` contiene un encargo y dos códigos en el orden visible A y B. Las letras se definen en `validar.py`. En `sin_cambios.json` se registran solo los identificadores de los textos que cada sesión devolvió intactos. Las fichas de CR6 y CR7 se encuentran en `encargos.json`.

El formulario incluye diez parejas con similitud inferior a 0,83 según el filtro de CR4. Las cuatro primeras enfrentan una revisión con Criterio al original del portfolio. La quinta enfrenta una edición al original redundante. La sexta compara dos revisiones de la misma experiencia profesional. Las cuatro últimas miden preferencias dentro de cada modelo. Interpreta cada bloque por separado. Evita sumar las victorias de comparaciones distintas.

Desde esta carpeta ejecuta `python3 validar.py` y pega la primera línea del formulario. Se admiten A, B, AB para combinar, X para descartar y el signo igual para empatar. Las notas se leen aparte. Ejecuta `python3 -m unittest` para comprobar la clave y la interpretación de votos.
