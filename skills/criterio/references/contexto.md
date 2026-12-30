# Cuándo dar escala a un dato

Usa CONTEXTUALIZE cuando ayude al lector a entender una magnitud, una diferencia o una consecuencia directa. Si el lector ya dispone de una comparación clara, conserva el pasaje.

## Antes de calcular

- Localiza los datos originales. Identifica la fuente, el sujeto, el periodo y las unidades. Comprueba que se pueden combinar, que los grupos no se solapan y que no cambió la base de comparación.
- Mantén el grado de precisión y certeza del original. Conserva las cifras fuente y su atribución. No deduzcas causas, motivaciones, hábitos ni proyecciones a partir de una cuenta.
- Si falta un dato opcional, omite la ampliación. Si el encargo depende de él, solicita la evidencia concreta. Nunca conviertas un supuesto en un hecho.
- Para un informe, deja la procedencia y la operación junto a la propuesta. Para un texto publicable, haz que la relación se entienda en el propio pasaje. Separa el registro técnico del artículo.

## Una prueba con dos distancias

La ida al banco son 35 km y la vuelta son otros 35 km. El recorrido completo suma 70 km. Si el segundo dato pertenece a un vecino que va a otra sucursal, la misma suma es aritméticamente correcta y editorialmente engañosa. Si solo consta la ida, conserva los 35 km y evita dar una distancia total.

## Cómo verificar una edición

Ejecuta desde el directorio de la skill, con las rutas reales de los documentos.

```sh
python3 scripts/criterio.py check original.md revision.md --derive "35 km + 35 km = 70 km" --json
```

El campo `derivation` recoge la operación solicitada. Comprueba que `blocked` sea falso. Una operación rechazada devuelve 1. Conserva la versión original si hay un bloqueo y revisa la causa.

El permiso se limita a añadir una aparición del resultado en prosa. Los dos operandos deben estar escritos en el original, incluso cuando son iguales. Mantén las magnitudes de partida con su unidad, además del resto de elementos protegidos. La fórmula admite una suma o resta de enteros no negativos de hasta 15 dígitos, sin separadores de miles ni ceros iniciales. Separa los términos, signos y unidades con un espacio. Escribe la misma unidad en los tres términos.

Se admiten las unidades `km`, `m`, `cm`, `kg`, `g`, `s`, `min`, `h`, `€`, `kilómetros`, `metros`, `segundos`, `minutos`, `horas` y `euros`.

La comprobación automática cubre la operación y la presencia literal de las magnitudes en Markdown sencillo. Comprueba por separado la relación entre las cantidades y el significado de las unidades. Si el cálculo queda fuera de esta gramática, conserva el texto protegido y presenta la ampliación como propuesta pendiente de revisión. No escribas las cifras con letras para saltarte el control. Revisa también las equivalencias verbales, como "tarda la mitad".
