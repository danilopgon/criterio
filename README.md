# Criterio

Una skill para escribir y revisar textos en español con Codex y Claude Code.

Cuando escribía para RTVE sobre [la deforestación de la Amazonía](https://www.rtve.es/play/noticias/20230518/vida-selva-amazonica-experiencia-4-espanoles-peru/2446345.shtml), tenía que contar cuánto terreno se perdía cada año. Para que el lector se hiciera una idea del tamaño, comparé la superficie con la de dos provincias españolas.

Soy Dani López González. Ahora desarrollo software y he trasladado a esta skill parte de lo que aprendí como periodista. Me interesa que, cuando un agente revise un texto, sepa cuándo una cifra necesita contexto, a quién atribuir una afirmación y qué frases puede ahorrarse.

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

Con Node.js y acceso al repositorio, ejecuta en tu proyecto

```sh
npx skills add danilopgon/criterio --skill criterio
```

Para elegir los dos agentes desde la terminal, añade `-a codex claude-code`. Si ya tienes un clon, puedes instalar desde la raíz con `npx skills add . --skill criterio`. Los scripts requieren Python 3.10 o posterior y usan solo la biblioteca estándar.

## Uso

- «Usa Criterio para revisar el README. Señala dónde pierdes el hilo y deja el archivo intacto».
- «Pule este artículo. Respeta las citas y comprueba las cifras antes de guardar».
- «Adapta estas notas a un post para quien mantiene la API. Indica qué falta por confirmar».
- «Extrae mi voz de estas tres columnas y distingue los rasgos propios de los del medio».

La skill también redacta a partir de notas. Puedes añadir una [guía del medio](skills/criterio/assets/EDITORIAL.template.md) y un [perfil privado de voz](skills/criterio/assets/VOICE.template.md) en la raíz de tu proyecto como `EDITORIAL.md` y `VOICE.md`.

## Prueba local sin modelo

Desde la raíz del clon ejecuta

```sh
python3 skills/criterio/scripts/criterio.py audit examples/original.md --json
python3 skills/criterio/scripts/criterio.py check examples/original.md examples/revision.md
python3 -m unittest discover -s tests -v
```

El auditor busca 12 indicios del [catálogo de 28 señales](skills/criterio/references/catalogo.md). Cada aviso incluye la regla, la línea y la columna. El comprobador compara los elementos protegidos de ambos archivos y cuenta las repeticiones. Ambos trabajan en local, leen UTF-8 y admiten `-` para una entrada por stdin. Con `--json`, el campo `blocked` indica si hay cambios de integridad. El informe de diferencias puede contener fragmentos privados.

| Salida | Significado |
| --- | --- |
| 0 | Auditoría completada, aunque haya avisos, o comprobación de integridad sin diferencias detectadas |
| 1 | Hay una diferencia sin justificar en un elemento protegido o el cálculo falla |
| 2 | Error de argumentos o lectura |

Se comprueban cifras en dígitos, citas entre comillas dobles o angulares, bloques citados con `>`, enlaces habituales de Markdown, URL HTTP(S), código en línea y en bloque, metadatos iniciales y algunos marcadores de plantilla. El analizador admite Markdown sencillo. Puede fallar con HTML, citas anidadas, escapes o enlaces complejos. Las unidades, negaciones, relaciones entre datos y atribuciones requieren revisión editorial.

## Desarrollo

Lee [las decisiones editoriales](skills/criterio/references/oficio.md) y las [pruebas de evaluación](evals/README.md). Cada regla nueva debe incluir un ejemplo que active el aviso y otro que convenga dejar intacto. Los textos de ejemplo que contienen deliberadamente una expresión se revisan aparte.

Proyecto personal de Dani López González, sin afiliación institucional con RTVE.
