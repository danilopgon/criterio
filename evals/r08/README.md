# CR8. ¿Cuándo ayuda Criterio?

La prueba compara tres formas de resolver un encargo con el mismo modelo. Se usó Criterio v0.3 en el commit 250dd6b0af248635be3803cc6fa0e453c2b13019. Los modelos fueron GPT-6.3 Astra y GPT-6.2 Sol.

- `x` es el borrador sin Criterio.
- `y` se escribió con Criterio desde el principio.
- `z` es una revisión de `x` con Criterio. El editor recibió el encargo y las notas.
- `xz` identifica un texto que el editor devolvió intacto. Un voto por esa opción deja abierta la elección entre ambos métodos.

## Cómo se eligieron las lecturas

Cada modelo trabajó con las cinco fichas ficticias de `encargos.json`. Se reutilizaron los borradores y las redacciones con Criterio de CR7 para los casos 71 a 73. El 72 ya estaba fuera de la lectura de CR7. Los casos 81 y 82 son nuevos. Cada método se ejecutó en una sesión aparte por modelo y tanda. Los encargos de una misma tanda comparten contexto.

Se aplicó el filtro de CR4 por palabras. Cuando el borrador y la revisión alcanzaron una similitud de 0,83, se mostró la revisión junto a la redacción con Criterio. Solo se atribuyó la revisión a los dos métodos si los textos coincidían literalmente. En el caso 82 todas las parejas superaron el umbral en ambos modelos. Se descartó la ficha completa.

Quedaron dos rondas con tres opciones y cuatro con dos. Cada modelo aparece una vez por encargo. El orden de las opciones varía. Las diez revisiones pasaron el control estricto de integridad respecto al borrador. Conviene comprobar el sentido de cada cambio con las notas delante.

## Cómo leer los resultados

Ejecuta `python3 validar.py` desde esta carpeta y pega la primera línea del formulario. El programa devuelve las rondas en JSON y termina con código 0. Si la línea es inválida, termina con código 2. Usa `python3 -m unittest` para comprobar el lector.

Cada letra apunta a una opción de `clave.json` en orden de aparición. Junta las letras en orden alfabético para combinar textos. El signo igual indica empate y X descarta todas las opciones. Mantén fuera de Git las respuestas, las notas del lector y los textos generados.

Compara los métodos que aparecen juntos. Solo dos rondas permiten decidir si la revisión mejora un borrador distinto. Si gana un tercer texto, se desconoce la preferencia entre los dos restantes. Separa las fichas nuevas de las que el lector ya conocía.

## Volumen de texto

En `medidas.json` figura una estimación de tokens de cada pieza según el recuento de la salida de terminal al imprimirla sin salto final. En los diez casos, la redacción directa suma unos 1058 tokens y la redacción con Criterio unos 1043. El proceso de dos pasos suma unos 2105 al incluir el borrador y la entrega de la revisión. Si el usuario ya aporta el borrador, la segunda entrega por sí sola suma unos 1047.

La estimación excluye instrucciones, lecturas, herramientas, razonamiento y caché. Los datos disponibles no permiten calcular la factura ni el consumo total del modelo.
