# Criterio

Criterio ayuda a Codex y Claude Code a escribir y revisar textos en español. Señala frases de relleno, comprueba qué datos cambian al editar y pregunta antes de atribuirte una opinión.

Cuando escribía para RTVE sobre [la deforestación de la Amazonía](https://www.rtve.es/play/noticias/20230518/vida-selva-amazonica-experiencia-4-espanoles-peru/2446345.shtml), tenía que contar cuánto terreno se perdía cada año. Para que el lector se hiciera una idea del tamaño, comparé la superficie con la de dos provincias españolas.

Soy Dani López González. Ahora desarrollo software y he trasladado a esta skill parte de lo que aprendí como periodista. Me interesa que, cuando un agente revise un texto, sepa cuándo una cifra necesita contexto, a quién atribuir una afirmación y qué frases puede ahorrarse.

## Pruébalo en tu proyecto

Con acceso al repositorio y Node.js, ejecuta este comando desde la raíz de tu proyecto.

```sh
npx skills add danilopgon/criterio --skill criterio
```

Después pídele al agente que revise un párrafo.

> Usa Criterio para revisar el apartado de experiencia de mi portfolio. Distingue lo que hice yo de lo que hizo el equipo y conserva las cifras. Enséñame la propuesta sin modificar el archivo.

Los scripts funcionan con Python 3.10 o posterior. Puedes consultar [las opciones de instalación](#instalación) y [los 31 ejemplos de edición](skills/criterio/references/catalogo.md).

## ¿Cuándo merece la pena una segunda lectura?

Por defecto, Criterio trabaja en una pasada y comprueba la entrega. Para una pieza que vas a publicar puedes pedir una [edición exhaustiva](skills/criterio/references/exhaustiva.md).

> Redacta la noticia con estas notas. Haz una segunda pasada y entrégame solo el texto final.

En la segunda lectura, el agente contrasta el borrador con las notas, busca repeticiones y revisa el cierre. Si en un aviso lee "La copia impresa no se actualiza", puede ahorrarte esa obviedad y pasar a la instrucción.

> Antes de repartir el cuadrante impreso, compara su fecha con la de la versión publicada en el enlace.

La segunda pasada puede consumir más tokens. Si ya tienes un texto, puedes pedir que lo pula a fondo sin cambiar el orden. Si solo pides una crítica, el archivo queda intacto.

## ¿Hasta dónde puede llegar el editor?

Puedes elegir cómo trabaja Criterio con las fuentes. El modo se aplica tanto a la redacción como a la revisión.

| Modo | Qué puede hacer | Ejemplo de encargo |
| --- | --- | --- |
| `strict` | Editar solo con lo que le entregas, sin añadir deducciones. | Acorta esta entrevista. Cíñete al original. |
| `editorial` | Dar contexto con los datos disponibles. Es el modo predeterminado. | Pule este reportaje y explica qué distancia recorre Carmen. |
| `research` | Consultar fuentes externas, contrastarlas y citar cada dato que incorpora. | Comprueba los datos de población con el último padrón publicado. |

Una petición clara de investigación activa `research`. El agente necesita acceso a las fuentes y avisa si no consigue consultarlas. Los scripts funcionan en local y nunca navegan. Puedes consultar [cómo se contrastan las fuentes](skills/criterio/references/fuentes.md).

Si aún no has elegido cómo citar, Criterio te propone atribuir el dato en la frase y enlazar ahí la fuente original. Te pregunta si prefieres otro formato, como notas al final.

¿Y si tu borrador dice que la biblioteca recibió 750 visitas y la memoria municipal recoge 800? Criterio comprueba que las dos cifras correspondan a la misma sede y al mismo periodo. Si siguen sin cuadrar, te enseña ambas versiones y te pregunta antes de cambiar la tuya. Mientras tanto, sigue con el resto del texto.

Lo mismo ocurre con las opiniones. Si las notas recogen dos posturas y le pides una columna, Criterio te preguntará cuál defiendes. [Agrupa las decisiones por rondas](skills/criterio/references/grilling.md) y explica qué recomienda en cada caso. Si ya lo has dejado claro, sigue adelante.

## Una prueba con 500 pedidos

Este ejemplo usa datos ficticios. El borrador dice lo siguiente.

> En un mundo cada vez más conectado, cabe destacar que el tiempo de importación se ha reducido de 80 a 40 segundos en la prueba con 500 pedidos. Esto marca un antes y un después.

El auditor señala tres expresiones. El agente puede quitar las tres y aún le queda una decisión editorial. ¿Qué supone el cambio para quien espera a que termine la importación?

> En la prueba con 500 pedidos, la importación ha pasado de 80 a 40 segundos. Tarda la mitad.

Si el agente cambia 500 por 50, el comprobador de integridad bloquea la revisión. Si intercambia los tiempos, los tres números siguen presentes. Para detectar ese error hay que leer la frase y contrastarla con el original.

## ¿Cuánto recorre Carmen para ir al banco?

Si sabemos que Carmen recorre 35 km hasta la sucursal, aún nos falta saber cómo vuelve a casa. Si la fuente confirma que a la vuelta recorre otros 35 km, podemos contar algo más.

> Carmen recorre 35 km para llegar al banco y otros 35 km para volver a casa. En total, 70 km por cada visita.

Puedes probarlo con este ejemplo ficticio desde la raíz del repo.

```sh
python3 skills/criterio/scripts/criterio.py check examples/trayecto.md examples/trayecto-revisado.md --derive "35 km + 35 km = 70 km" --json
```

Sin `--derive`, los 70 km activan el bloqueo habitual. Con la operación explícita, el script comprueba la suma y conserva los dos datos del original. Admite [una suma o resta de enteros con la misma unidad](skills/criterio/references/contexto.md). Corresponde al editor comprobar que ambas distancias describen los dos tramos de la misma visita.

## Instalación

Mientras el repositorio sea privado, instala desde un clon local o usa credenciales de Git con acceso de lectura. Para elegir los dos agentes desde la terminal, añade `-a codex claude-code`. Si ya tienes un clon, puedes instalar desde la raíz con `npx skills add . --skill criterio`. Los scripts requieren Python 3.10 o posterior y usan solo la biblioteca estándar.

## Uso

- Usa Criterio para revisar el README. Señala dónde pierdes el hilo y deja el archivo intacto.
- Pule este artículo. Respeta las citas y comprueba las cifras antes de guardar.
- Adapta estas notas a un post para quien mantiene la API. Indica qué falta por confirmar.
- Extrae mi voz de estas tres columnas y distingue los rasgos propios de los del medio.

El [género y el canal](skills/criterio/references/generos.md) se eligen por separado. Si pides llevar una columna del boletín a LinkedIn, Criterio conserva tu postura y adapta la presentación.

La skill también redacta a partir de notas. Puedes añadir una [guía del medio](skills/criterio/assets/EDITORIAL.template.md) y un [perfil privado de voz](skills/criterio/assets/VOICE.template.md) en la raíz de tu proyecto como `EDITORIAL.md` y `VOICE.md`.

En un README, la presentación puede explicar para qué sirve el proyecto y la instalación indicar qué comando ejecutar. Criterio elige la guía de cada apartado. Si le pides pulir el texto, mantiene el orden y propone cualquier cambio de estructura aparte. Si le pides reescribirlo, puede reorganizarlo.

Para orientar los consejos del linter, usa el identificador de una [ficha de género](skills/criterio/references/generos.md). Por ejemplo, para revisar instrucciones en una terminal compatible con estas órdenes, ejecuta desde la raíz del repo

```sh
printf '%s\n' 'Proceder a la ejecución del comando.' | python3 skills/criterio/scripts/criterio.py audit - --genre documentacion --json
```

El género ajusta el mensaje de algunos avisos. Se mantienen los mismos hallazgos y solo los fallos de integridad bloquean una revisión. Si hay varios géneros, revisa el estilo por apartado y comprueba la integridad del documento completo.

## Prueba local sin modelo

Desde la raíz del clon ejecuta

```sh
python3 skills/criterio/scripts/criterio.py audit examples/original.md --json
python3 skills/criterio/scripts/criterio.py check examples/original.md examples/revision.md
python3 -m unittest discover -s tests -v
```

Elige la política de `check` con `--mode strict`, `--mode editorial` o `--mode research`. En modo estricto se bloquea también el uso de `--derive`. El informe JSON identifica la política en `policy`.

El auditor busca 14 indicios del [catálogo de 31 señales](skills/criterio/references/catalogo.md). Cada aviso incluye la regla, la línea y la columna. El comprobador compara los elementos protegidos de ambos archivos y cuenta las repeticiones. Ambos trabajan en local, leen UTF-8 y admiten `-` para una entrada por stdin. Con `--json`, el campo `blocked` indica si hay cambios de integridad. El informe de diferencias puede contener fragmentos privados.

| Salida | Significado |
| --- | --- |
| 0 | Auditoría completada, aunque haya avisos, o comprobación de integridad sin diferencias detectadas |
| 1 | Hay una diferencia sin justificar en un elemento protegido o el cálculo falla |
| 2 | Error de argumentos o lectura |

Se comprueban cifras en dígitos, citas entre comillas simples, dobles o angulares en una o varias líneas del mismo bloque de prosa, bloques citados con `>`, enlaces habituales de Markdown, URL HTTP(S), código en línea y en bloque, metadatos iniciales y algunos marcadores de plantilla. El analizador admite Markdown sencillo. Puede fallar con HTML, citas anidadas, escapes o enlaces complejos. También se comprueba cada cifra junto a su unidad cuando el script la reconoce. Por ejemplo, pasar de 18 minutos a 18 segundos bloquea la revisión. El control admite cambiar el espacio entre cifra y unidad, pero conserva la grafía de la unidad. La lista de unidades de tiempo, distancia, masa, moneda y otras magnitudes está en `PROTECTED_UNIT` dentro del [script](skills/criterio/scripts/criterio.py).

Si dos personas tardaron 30 y 48 horas, intercambiar sus tiempos deja las mismas cantidades en el texto. El agente debe [revisar a quién corresponde cada dato](skills/criterio/references/sentido.md), además de las unidades no reconocidas, las negaciones y las relaciones de causa y efecto.

## Comillas

Criterio usa comillas dobles rectas (`"texto"`) al escribir y al editar. El aviso `TIP-01` señala las líneas que puede unificar. Es una [decisión de estilo](skills/criterio/references/oficio.md#comillas-en-pantalla). Puedes probarla con una copia del texto.

```sh
python3 skills/criterio/scripts/criterio.py quotes original.md > revision.md
python3 skills/criterio/scripts/criterio.py check original.md revision.md
```

El primer comando escribe el resultado en la salida estándar. Usa una ruta de destino distinta del original. El segundo admite cambiar las comillas a rectas dobles y bloquea los cambios en el contenido de la cita. Revisa a mano las citas anidadas o que atraviesan distintos bloques de Markdown.

## Prueba de fuentes

El ejemplo de la biblioteca usa una entidad y una ficha ficticias. Puedes probar el control documental sin conexión.

```sh
python3 skills/criterio/scripts/criterio.py check examples/fuentes-original.md examples/fuentes-revision.md --mode research --sources examples/fuentes.json --json
```

Prueba a cambiar en la revisión las 800 visitas por 900 sin tocar la ficha. El comprobador bloqueará la edición porque el pasaje ya no coincide. Si cambias también la ficha, la comprobación local puede pasar. El agente debe leer la fuente y comprobar el dato. La validación automática de fichas cubre frases añadidas con un enlace en línea.

## ¿Qué tal escribe?

Probamos seis encargos de redacción y cuatro de revisión en dos modelos. En 20 comparaciones a ciegas, los dos evaluadores de IA prefirieron Criterio en 8, la versión sin guía en 4 y empataron 3 textos idénticos. En las otras 5 comparaciones hubo desacuerdo. Consulta [los resultados, las limitaciones y el método](evals/resultados.md).

## Desarrollo

Lee [las decisiones editoriales](skills/criterio/references/oficio.md) y las [pruebas de evaluación](evals/README.md). Cada regla nueva debe incluir un ejemplo que active el aviso y otro que convenga dejar intacto. Los textos de ejemplo que contienen deliberadamente una expresión se revisan aparte.

Proyecto personal de Dani López González, sin afiliación institucional con RTVE.

## Licencia

[MIT](LICENSE) para el código y los materiales originales de Criterio. Los artículos y las fuentes enlazadas pertenecen a sus respectivos titulares.
