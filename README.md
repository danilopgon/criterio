# Criterio

**v0.4 beta** · [Licencia MIT](LICENSE)

Criterio es una skill para escribir y revisar textos en español con Codex y Claude Code. Señala el relleno y comprueba si una edición altera cifras, citas, enlaces o código. Si le pides una columna y tus notas recogen dos posturas, te pregunta cuál defiendes.

Soy Dani López González. Cuando trabajaba como periodista en RTVE, abrí un [reportaje sobre la deforestación de la Amazonía](https://www.rtve.es/play/noticias/20230518/vida-selva-amazonica-experiencia-4-espanoles-peru/2446345.shtml) con una comparación del ingeniero agrónomo Carlos García. Para explicar cuánto terreno se perdía cada año, García tomó como referencia la superficie de las provincias de Málaga y Cádiz juntas.

Hoy desarrollo software. Al crear Criterio quise que el agente supiera cuándo una cifra necesita una comparación así y a quién atribuirla.

## Una prueba con 500 pedidos

**Borrador** · Datos ficticios

> En un mundo cada vez más conectado, cabe destacar que el tiempo de importación se ha reducido de 80 a 40 segundos en la prueba con 500 pedidos. Esto marca un antes y un después.

**Revisión**

> En la prueba con 500 pedidos, la importación ha pasado de 80 a 40 segundos. Tarda la mitad.

El auditor señala tres expresiones de relleno en el [borrador](examples/original.md). El agente las quita y añade una comparación para quien espera a que termine la importación.

## Instalación

Necesitas Node.js para instalar la skill y Python 3.10 o posterior para las comprobaciones locales. Ejecuta este comando desde la raíz de tu proyecto.

```sh
npx skills add danilopgon/criterio --skill criterio
```

Para seleccionar Codex y Claude Code a la vez, añade `-a codex claude-code`. Si ya tienes un clon, puedes ejecutar `npx skills add . --skill criterio` desde su raíz.

Al terminar, comprueba que `criterio` aparece en la lista de skills instaladas. Si tienes un portfolio, abre el proyecto en tu agente y prueba con este encargo.

> Usa Criterio para revisar el apartado de experiencia de mi portfolio. Distingue lo que hice yo de lo que hizo el equipo y conserva las cifras. Enséñame la propuesta sin modificar el archivo.

## Qué puedes pedirle

- Usa Criterio para revisar el README. Señala dónde pierdes el hilo y deja el archivo intacto.
- Pule este artículo. Respeta las citas y comprueba las cifras antes de guardar.
- Adapta estas notas a un post para quien mantiene la API. Indica qué falta por confirmar.
- Extrae mi voz de estas tres columnas y distingue los rasgos propios de los del medio.

Al pulir un texto, Criterio conserva el orden y propone los cambios de estructura aparte. Si le pides que lo reescriba, puede reorganizarlo. También distingue [el género del canal](skills/criterio/references/generos.md). Al adaptar una columna de un boletín a LinkedIn, mantiene tu postura aunque cambie la presentación.

Por defecto hace una pasada. Si vas a publicar una pieza, puedes pedir una [edición exhaustiva](skills/criterio/references/exhaustiva.md).

> Redacta la noticia con estas notas. Haz una segunda pasada y entrégame solo el texto final.

En esa segunda lectura contrasta el borrador con las notas, busca repeticiones y revisa el cierre. Puede consumir más tokens.

### Cómo trabaja con las fuentes

| Modo | Qué puede hacer | Ejemplo de encargo |
| --- | --- | --- |
| `strict` | Editar solo con lo que le entregas, sin añadir deducciones. | Acorta esta entrevista. Cíñete al original. |
| `editorial` | Dar contexto con los datos disponibles. Es el modo predeterminado. | Explica cuánto tarda ahora la importación respecto a la prueba anterior. |
| `research` | Consultar fuentes externas, contrastarlas y citar cada dato que incorpora. | Comprueba los datos de población con el último padrón publicado. |

Una petición clara de investigación activa `research`. Si el agente no puede consultar una fuente, te avisa.

Si tu borrador dice que la biblioteca recibió 750 visitas y la memoria municipal recoge 800, Criterio comprueba si ambas cifras corresponden a la misma sede y al mismo periodo. Si la discrepancia persiste, [te consulta antes de cambiar el dato](skills/criterio/references/fuentes.md#si-una-fuente-contradice-al-autor).

## Qué comprueba y qué se le escapa

En el ejemplo de los pedidos, el control de integridad bloquea la [revisión](examples/revision.md) si cambias 500 por 50. Si inviertes los tiempos, también lo detecta. Donde antes leía "40 segundos", ahora lee "80 segundos".

Prueba a sustituir "Tarda la mitad" por "Tarda el doble". El comprobador no detecta el error. Todas las cifras siguen en su sitio y la conclusión es falsa. Por eso el agente también tiene que [revisar el sentido](skills/criterio/references/sentido.md).

Los avisos de estilo son orientativos. Solo los fallos de integridad bloquean una revisión. Puedes [repetir la prueba sin un modelo](docs/comprobaciones.md).

## Cómo evaluamos la v0.1

Probamos seis encargos de redacción y cuatro de revisión en dos modelos. Los dos evaluadores de IA compararon 20 pares de textos a ciegas. Ambos prefirieron el texto con Criterio en 8 casos y el texto sin guía en 4. Hubo 3 empates entre textos idénticos y 5 desacuerdos.

Estos [resultados](evals/resultados.md) corresponden a la v0.1, anterior a la edición exhaustiva. No permiten evaluar la v0.4 beta.

## Documentación

- [31 ejemplos de edición](skills/criterio/references/catalogo.md) y [decisiones editoriales](skills/criterio/references/oficio.md).
- [Cómo pregunta el agente cuando falta una decisión](skills/criterio/references/grilling.md).
- Para personalizar la edición, guarda la [guía del medio](skills/criterio/assets/EDITORIAL.template.md) como `EDITORIAL.md` o el [perfil privado de voz](skills/criterio/assets/VOICE.template.md) como `VOICE.md` en la raíz del proyecto. Puedes usar ambos.
- [Comandos, ejemplos y códigos de salida](docs/comprobaciones.md) y [pruebas de evaluación](evals/README.md).

## Licencia

[MIT](LICENSE) para el código y los materiales originales de Criterio. Los artículos y las fuentes enlazadas pertenecen a sus respectivos titulares.

Proyecto personal de Dani López González, sin afiliación institucional con RTVE.
