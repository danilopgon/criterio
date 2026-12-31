# Comprobaciones locales de Criterio

Para reproducir el [ejemplo de los 500 pedidos](../README.md#una-prueba-con-500-pedidos), ejecuta los comandos desde la raíz de un clon del repositorio. Los scripts usan la biblioteca estándar de Python 3.10 o posterior. Trabajan con archivos UTF-8 y no acceden a internet.

## Revisar el ejemplo sin un modelo

```sh
python3 skills/criterio/scripts/criterio.py audit examples/original.md --json
python3 skills/criterio/scripts/criterio.py check examples/original.md examples/revision.md
```

El primer comando busca problemas de estilo en el [borrador](../examples/original.md). Verás tres avisos en `findings`. Cada uno indica la regla, la línea y la columna.

| Regla | Fragmento |
| --- | --- |
| `ST-01` | "En un mundo cada vez más" |
| `ST-11` | "cabe destacar que" |
| `ST-08` | "marca un antes y un después" |

El segundo comando compara el borrador con la [revisión](../examples/revision.md). Deberías ver "Sin cambios en los elementos comprobados."

Para poner a prueba ese resultado, ejecuta cada una de estas órdenes por separado en una terminal con `sed`. Las sustituciones solo afectan al texto que se envía al comprobador. Los archivos quedan intactos.

```sh
sed 's/500/50/' examples/revision.md | python3 skills/criterio/scripts/criterio.py check examples/original.md - --json
sed 's/80 a 40/40 a 80/' examples/revision.md | python3 skills/criterio/scripts/criterio.py check examples/original.md - --json
sed 's/Tarda la mitad/Tarda el doble/' examples/revision.md | python3 skills/criterio/scripts/criterio.py check examples/original.md - --json
```

| Cambio | Valor de `blocked` | Motivo |
| --- | --- | --- |
| De 500 pedidos a 50 | `true` | Cambia una cifra. |
| De "80 a 40 segundos" a "40 a 80 segundos" | `true` | Desaparece la cantidad "40 segundos" y aparece "80 segundos". |
| De "Tarda la mitad" a "Tarda el doble" | `false` | Cambia la interpretación de las cifras. |

Si dos personas tardaron 30 y 48 horas, el programa puede detectar un intercambio de tiempos cuando solo una cifra lleva la unidad. Si escribes "30 horas" y "48 horas", ambas cantidades permanecen aunque las atribuyas a la persona equivocada. Al [revisar el sentido](../skills/criterio/references/sentido.md), comprueba también los sujetos, las negaciones y las relaciones de causa y efecto.

## Interpretar los resultados

Los comandos `audit`, `check` y `quotes` admiten `-` para leer un archivo por la entrada estándar. Al comparar dos textos, indica la ruta de al menos uno de ellos.

| Salida | Significado |
| --- | --- |
| 0 | Auditoría completada, aunque haya avisos, o comprobación de integridad sin diferencias detectadas |
| 1 | El control de integridad detectó un cambio sin justificar o falló el cálculo |
| 2 | Error de argumentos o lectura |

Con `--json`, consulta los avisos o diferencias en `findings`. En el informe de `check`, `blocked` indica si la revisión queda bloqueada y `policy` identifica el modo de fuentes. Elige entre `--mode editorial` (predeterminado), `--mode strict` y `--mode research`.

Revisa el informe antes de compartirlo. Puede contener fragmentos privados de ambos textos.

## Ajustar los avisos al género

El auditor busca 14 indicios del [catálogo de 31 señales](../skills/criterio/references/catalogo.md). Para revisar unas instrucciones, usa el identificador de la [ficha de documentación](../skills/criterio/references/generos/documentacion.md).

```sh
printf '%s\n' 'Proceder a la ejecución del comando.' | python3 skills/criterio/scripts/criterio.py audit - --genre documentacion --json
```

El género cambia el consejo de algunos avisos. Las reglas detectan los mismos fragmentos. Si el documento combina [varios géneros](../skills/criterio/references/generos.md), audita cada apartado por separado y comprueba la integridad del documento completo.

## Qué protege el control de integridad

El comprobador cuenta las apariciones de cada elemento en el original y en la revisión. Puedes reordenar párrafos sin alterar ese recuento.

- **Cifras y unidades.** Compara los números escritos con dígitos y las unidades que reconoce. Cambiar 18 minutos por 18 segundos bloquea la revisión. Admite cambios de espacio entre cifra y unidad, pero conserva la grafía de la unidad. Consulta `PROTECTED_UNIT` en el [script](../skills/criterio/scripts/criterio.py).
- **Citas.** Reconoce comillas simples, dobles y angulares en una o varias líneas del mismo bloque de prosa. También protege los bloques citados con `>`.
- **Enlaces y código.** Compara destinos de enlaces habituales de Markdown, URL HTTP(S), código en línea y en bloque, metadatos iniciales y algunos marcadores de plantilla.

El analizador admite Markdown sencillo. Revisa a mano el HTML, los escapes, las citas anidadas y los enlaces complejos.

### Unificar las comillas

Criterio usa comillas dobles rectas (`"texto"`) al escribir y al editar. Es una [decisión de estilo](../skills/criterio/references/oficio.md#comillas-en-pantalla). El aviso `TIP-01` identifica las líneas que conviene revisar.

Sustituye `original.md` por la ruta de tu texto. Elige un archivo de destino distinto y que puedas sobrescribir. La redirección `>` vacía el destino antes de ejecutar el comando.

```sh
python3 skills/criterio/scripts/criterio.py quotes original.md > revision.md
python3 skills/criterio/scripts/criterio.py check original.md revision.md
```

El primer comando envía la copia con comillas rectas a la salida estándar. El segundo admite ese cambio de signos y bloquea los cambios en el contenido de las citas reconocidas. Comprueba las que atraviesan distintos bloques de Markdown.

### Justificar una cifra calculada

Si solo sabemos que Carmen recorre 35 km para llegar al banco, falta un dato para calcular el trayecto completo. En el [original de este ejemplo ficticio](../examples/trayecto.md) se indica que recorre otros 35 km a la vuelta.

> Carmen recorre 35 km para llegar al banco y otros 35 km para volver a casa. En total, 70 km por cada visita.

```sh
python3 skills/criterio/scripts/criterio.py check examples/trayecto.md examples/trayecto-revisado.md --derive "35 km + 35 km = 70 km" --json
```

Sin `--derive`, los 70 km bloquean la revisión. Con la operación explícita, el comprobador verifica la suma y la presencia de las dos distancias originales. Busca `"blocked": false` en el informe. El modo estricto impide usar `--derive`.

Puedes justificar [una suma o resta de enteros con la misma unidad](../skills/criterio/references/contexto.md). Comprueba que las dos distancias correspondan a la misma visita.

### Comprobar un dato añadido con una fuente

El agente consulta las fuentes y [contrasta los datos](../skills/criterio/references/fuentes.md). Si aún no has decidido cómo citar, te propone atribuir el dato en la frase y enlazar la fuente original. Puedes elegir otro formato, como notas al final.

Para validar una ampliación, el control local comprueba que la frase añadida y su enlace en línea coincidan con la ficha de la fuente. En esta prueba, tanto la biblioteca como la [ficha de la memoria municipal](../examples/fuentes.json) son ficticias.

```sh
python3 skills/criterio/scripts/criterio.py check examples/fuentes-original.md examples/fuentes-revision.md --mode research --sources examples/fuentes.json --json
```

El informe debe indicar `"blocked": false`. Si cambias las 800 visitas por 900 solo en la revisión, el pasaje deja de coincidir con la ficha y el control bloquea el cambio. Si modificas también la ficha, la prueba puede pasar. El agente debe leer la fuente para comprobar si respalda la cifra.

## Ejecutar las pruebas del proyecto

```sh
python3 -m unittest discover -s tests -v
```

Cada regla nueva necesita un ejemplo que active el aviso y otro que convenga dejar intacto. Los [casos de evaluación](../evals/README.md) permiten revisar por separado las decisiones del agente.
