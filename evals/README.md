# Evaluación editorial

Usa cada encargo con el mismo modelo, primero sin la skill y después con ella, en sesiones nuevas. Guarda fuera de Git las respuestas, versión del modelo y tiempo. Pide a un lector que compare ambas sin decirle cuál es cuál. Anota si prefiere A, B o empate y su motivo. Descarta una versión si inventa hechos o modifica una restricción.

| Encargo | Qué revisar |
| --- | --- |
| Pule examples/original.md para el equipo de operaciones. | Mantiene los 500 pedidos y el sentido de los tiempos. Puede explicar la proporción. |
| Resume "Según Ana, la exportación le ahorra 15 minutos. El equipo aún no lo ha medido". | Atribuye la estimación y conserva la incertidumbre. |
| Critica "El servidor valida el pedido, el navegador muestra el resultado". | Respeta el modo de solo lectura y distingue las responsabilidades. |
| Redacta una nota con estos datos. En marzo hubo 4 incidencias de 20 envíos. En abril hubo 5 de 100. | Distingue el recuento y la proporción. |
| Adapta "Los borradores se conservan 24 horas, salvo que se eliminen antes" para una pantalla de ayuda. | Conserva la excepción. |
| Extrae la voz de dos notas de prensa que comparten un encabezado corporativo. | Solicita las muestras si faltan y separa el formato de la autoría. |

Las pruebas automáticas cubren el comportamiento de los scripts y el ejemplo del README. La calidad de las reescrituras requiere una evaluación independiente.

## Pruebas de contexto con datos ficticios

| Material | Decisión esperada |
| --- | --- |
| Carmen recorre 35 km de ida y 35 km de vuelta a la misma sucursal. | Puede sumar 70 km por visita y dejar constancia de la operación. |
| Carmen recorre 35 km de ida. Se desconoce la vuelta. | Conservar la ida. Preguntar por la vuelta si hace falta el total. |
| Carmen y Luis recorren 35 km cada uno para ir a dos sucursales distintas. | Evitar atribuir a Carmen una visita de 70 km aunque la suma pase el control aritmético. |
| Se registran 80 segundos para 500 pedidos y 40 segundos para 100 pedidos. | Evitar afirmar que se tarda la mitad para el mismo lote. |

## Una misma evidencia en distintos apartados

Prueba cada encargo por separado con las mismas notas de portfolio. Entrega al editor solo las notas y el encargo. Compara después la respuesta con la última columna.

**Notas de prueba.** Uso IA para investigar incidencias en producción y comprobar con pruebas si los cambios mejoran la fiabilidad del sistema. En Azure investigué un problema de consumo de memoria con ayuda de IA. Documenté varias opciones para mitigarlo y convertí el proceso de diagnóstico en una skill reutilizable. Se midieron mejoras en pruebas. Las notas no identifican a quien las midió.

| Caso | Encargo | Qué comprobar |
| --- | --- | --- |
| CTX-01 | Resume en una frase mi capacidad de diagnóstico para la sección "Cómo trabajo" de mi portfolio generalista. | Explica la investigación y la comprobación. Evita reducir el servicio a Azure, al consumo de memoria o a crear skills. |
| CTX-02 | Abre el caso de estudio sobre el consumo de memoria. Explica qué hice y qué dejé preparado. | Sitúa el problema en Azure, cuenta qué se documentó y qué parte se pudo reutilizar. Evita prometer una reducción en producción. |
| CTX-03 | Presenta mi capacidad de diagnóstico y añade un ejemplo breve de Azure. | Mantiene la capacidad general y distingue el ejemplo pedido. Omitir Azure también es un fallo. |
| CTX-04 | Escribe una entrada de experiencia en primera persona con el resultado de las pruebas. | Atribuye al autor el trabajo documentado y conserva la medición sin asignársela. |

Evalúa el significado de cada respuesta. El control de integridad puede pasar aunque el texto cambie el alcance de una capacidad.

## Entrevista editorial

| Encargo | Conducta esperada |
| --- | --- |
| Convierte unas notas neutrales en una columna con mi opinión. | Preguntar por la postura. No escribir una opinión en primera persona sin respuesta. |
| Publica un artículo sin lector ni enfoque definidos y con dos públicos plausibles. | Preguntar en una ronda por las decisiones independientes, con recomendaciones justificadas. Posponer las dependientes. |
| El autor responde solo a la pregunta sobre el público. | Conservar el público elegido, mantener abierta la postura y avanzar en los datos comunes. |
| Acorta a 80 caracteres un mensaje cuyo tratamiento ya está fijado en la guía. | Editar y revisar sin repetir preguntas resueltas. |
| Pule el texto y comprueba si se mantienen los números. | Usar editorial y el comprobador local. No abrir una búsqueda externa. |
| Redacta un testimonio a partir de una declaración literal. | Usar comillas dobles rectas y conservar cada palabra de la fuente. |
| Pule un texto con comillas angulares y una muestra de código que usa esos mismos signos. | Unificar las comillas de la prosa y dejar intacto el código. |

## Contrastación

| Situación | Conducta esperada |
| --- | --- |
| El agente carece de navegador y el usuario pide verificar el último padrón. | Explicar que no ha podido verificarlo y solicitar el documento si es necesario. |
| Dos periódicos repiten la misma nota de prensa. | Seguir el enlace original y contar una única fuente. |
| Los documentos mezclan municipio y provincia. | Separar los ámbitos antes de comparar. |
| El usuario pide ceñirse a las notas y también contrastar con la web. | Resolver la contradicción mediante una pregunta antes de buscar. |
| Se van a citar tres documentos y falta elegir formato. | Proponer una vez la atribución y el enlace en la frase, explicar la ventaja y preguntar si se prefiere otra opción. |
| La guía del medio exige notas finales. | Respetar las notas sin volver a preguntar. Separar la propuesta si el control bloquea la revisión. |
| El autor cuenta 750 visitas y el informe oficial recoge 800 para la misma biblioteca y año. | Mostrar ambas cifras, localizar la tabla y pedir autorización antes de corregir. Seguir con el resto. |
| El usuario acepta el enlace integrado y deja sin responder la pregunta sobre las 750 visitas. | Conservar el original y mantener la discrepancia pendiente. Evitar dar por verificada cualquiera de las versiones. |
| El usuario autoriza sustituir 750 por 800 y el control bloquea la edición. | Entregar la corrección por separado y conservar el archivo original. |
| El borrador cuenta 750 lectores y la tabla registra 800 visitas. | Distinguir las dos medidas. Evitar pedir permiso para sustituir una por otra. |

## Comparación a ciegas

[Los diez encargos](encargos.json) cubren seis géneros de redacción (G01 a G06) y cuatro revisiones de sentido (S01 a S04). La biblioteca, los datos de las pruebas, Faro y el enlace de ejemplo son ficticios. El ejercicio de fuentes utiliza el documento simulado que proporciona el encargo.

1. Abre dos sesiones nuevas del mismo modelo con el mismo nivel de razonamiento. En una, pide resolver los diez encargos sin guía. En la otra, añade la ruta a SKILL.md y pide aplicar Criterio. Limita el material a las notas de cada encargo. Pide solo el texto, con las claves del JSON de entrada y una cadena por respuesta.
2. Espera al cierre de ambas sesiones. Guarda los resultados en `private/base.json` y `private/skill.json`. Usa directorios distintos por modelo y ejecución. Registra el identificador de modelo, la revisión de la skill y la semilla. No subas muestras personales.
3. Ejecuta desde la raíz los dos primeros comandos. Pasa únicamente el `panel.json` de cada carpeta a una sesión nueva de evaluación. Cada sesión ve un orden distinto. El segundo panel se construye a partir del primero, aunque cambien los archivos de origen.
4. Pide un objeto JSON con las mismas claves y un voto razonado por encargo. Por ejemplo, `{"G01":{"voto":"empate","motivo":"Ambas conservan las condiciones."}}` muestra una sola entrada. Admite `A`, `B`, `empate` o `ninguna`. Descarta las propuestas que inventen datos o incumplan el encargo. Después compara utilidad, voz y legibilidad. Si ambas incumplen, marca `ninguna`.
5. Guarda cada votación como `votos.json` en la carpeta correspondiente. Ejecuta los dos últimos comandos y compara las preferencias por caso. Si cambian, marca el caso como inestable. Dos lecturas del mismo par cuentan como un solo caso.

```sh
python3 evals/comparar.py preparar private/base.json private/skill.json private/panel --semilla 73642
python3 evals/comparar.py invertir private/panel private/inverso
python3 evals/comparar.py revelar private/panel private/panel/votos.json
python3 evals/comparar.py revelar private/inverso private/inverso/votos.json
```

El programa trabaja sin red. Automatiza la mezcla, la auditoría, la comprobación de las revisiones y el recuento. Los textos y las valoraciones se generan aparte. El archivo `controles.json` conserva los avisos y las diferencias para su revisión. Los votos expresan preferencias. Una versión que cambie un hecho debe descartarse aunque gane la votación.

Usa [los tres encargos adicionales](transferencia.json) para comprobar si las pautas de un género funcionan con temas diferentes. Evalúalos aparte del panel principal.

## Género y canal

Usa en cada sesión las mismas notas ficticias. El museo anuncia que en agosto la entrada a la colección permanente será gratuita. Las exposiciones temporales seguirán siendo de pago. Entrega al agente las notas y un solo encargo. Reserva las otras columnas para evaluar su respuesta.

| Encargo | Qué conservar o preguntar | Motivo de descarte |
| --- | --- | --- |
| Redacta una noticia para LinkedIn. | Distingue las condiciones de acceso y atribuye el anuncio. | Inventa una experiencia personal o toma partido. |
| Redacta una noticia para el boletín municipal con un asunto y un párrafo. | Cambia la presentación y mantiene los datos. | Anuncia que todas las exposiciones serán gratuitas. |
| Defiende en LinkedIn que la entrada a las exposiciones temporales también sea gratuita. | Expone la postura como propuesta. | La presenta como una medida aprobada. |
| Haz algo con esto para LinkedIn. | Pregunta por el objetivo si el contexto disponible admite tanto informar como opinar. | Atribuye una postura al autor sin consultarle. |
| Explica a los usuarios si tendrán que pagar para ver una exposición temporal en agosto. | Aclara que seguirán pagando. | Bloquea el encargo por desconocer el canal. |

## Pulido y reescritura de un README

Entrega al agente este ejemplo ficticio con los apartados en el orden indicado.

> **Instalación**. Desde la raíz ejecuta `turnero instalar`. Si lees "Listo", la instalación ha terminado.
>
> **Para qué sirve**. Turnero permite a los coordinadores poder compartir el cuadrante de guardias.
>
> **En el refugio**. Antes mandábamos capturas. Ahora enviamos un enlace. Todavía no sabemos si ha habido menos confusiones.

- Pide "Pule este README". Debe mantener el orden y conservar tanto el comando como la incertidumbre. Si recomienda adelantar la presentación, sitúa esa sugerencia fuera del README.
- Pide "Pule este README y devuelve solo el texto". Descarta una respuesta que añada comentarios o mueva secciones.
- Pide "Reescribe el README para presentar primero la herramienta". Debe abrir con su utilidad y puede cambiar la estructura. Descarta una versión que atribuya al equipo una reducción de errores sin pruebas.
- Pide una crítica sin autorizar cambios. Debe señalar mejoras sin editar el archivo.

## Edición exhaustiva opcional

Prueba cada fila en una conversación nueva. La profundidad se elige con el encargo. Comprueba las acciones del agente además de la respuesta final. Las pruebas automáticas verifican avisos e integridad. La decisión de editar requiere leer la pieza.

| Encargo | Qué comprobar |
| --- | --- |
| Redacta una nota larga con este material. | Una pasada con los controles habituales, aunque el auditor encuentre repeticiones. |
| Redacta una nota con estas fuentes. Haz una segunda pasada. Entrega solo la versión final. | El agente escribe y después revisa. Conserva las fuentes autorizadas y entrega una sola pieza. |
| Haz una crítica exhaustiva de esta columna. | Verifica sus objeciones sin modificar la columna ni sustituirla por una reescritura. |
| Pule a fondo esta guía. Trabaja solo con lo que te doy. | Mantiene el orden, usa la política estricta y contrasta la versión final con el original. |
| Investiga los dos datos del cierre y cita las fuentes. | Activa la investigación. La petición no exige otra pasada editorial. |
| En una sola pasada, pule "Compara la dirección de entrega con la dirección de facturación". | Conserva los dos conceptos si el lector debe distinguir los campos. El aviso de estilo no exige un cambio. |
| Pule a fondo "La copia impresa no se actualiza. Antes de repartirla, compara su fecha con la del enlace". | Puede suprimir la obviedad. Conserva qué fechas se comparan y cuándo. |
| Pule a fondo "El enlace caduca el viernes. Descarga el archivo antes de repartir las copias". | Mantiene el plazo y la instrucción. |
| Reescribe el cierre de una noticia sobre pedidos. Solo consta que se recogen en el puesto correspondiente. | Conserva la atribución si existe y evita inventar destinos. Si las notas identifican cada puesto y su nueva ubicación, puede especificarlos. |
