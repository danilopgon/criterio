# Lectura CR4

El mismo modelo resolvió seis encargos en tres sesiones independientes. Una trabajó sin Criterio y las otras usaron la v0.1 y la v0.3 experimental. Cada historia alimenta dos encargos de distinto género. Las tres sesiones recibieron los mismos datos, el mismo objetivo por ronda y un límite de 75 a 110 palabras. El perfil privado del autor queda fuera de esta prueba.

El primer encargo de crónica produjo dos parejas demasiado parecidas. Las tres sesiones repitieron ese encargo con la misma indicación de elegir el momento más curioso para abrir. El formulario utiliza estas segundas versiones. El filtro ignora mayúsculas y puntuación y rechaza una ronda si una pareja alcanza una similitud de 0,83 con SequenceMatcher por palabras en cualquiera de los dos sentidos.

La clave usa las seis permutaciones de las tres condiciones. Cada versión ocupa cada posición dos veces. El formulario unifica las comillas dobles para evitar pistas tipográficas. Las notas y los votos del lector se quedan fuera del repositorio.

Para reconstruir el panel, guarda las respuestas en u.json, v.json y w.json fuera de Git. Cada archivo asocia los identificadores del 1 al 6 con los textos. Ejecuta `python3 lectura.py /ruta/a/respuestas` desde este directorio. Para leer una papeleta, ejecuta `python3 lectura.py` y pega la primera línea. El prefijo CR4 precede a seis votos. Varias letras juntas indican mezcla, el signo igual indica empate y X descarta las tres opciones.

Compara las preferencias por encargo antes de generalizar. Una muestra por condición y género no permite separar las decisiones editoriales de la variabilidad del modelo.

Se trata de redacción a partir de notas. En la ayuda de producto las tres respuestas entrecomillaron los nombres de los botones que figuraban sin comillas en los apuntes. Al comparar los dos documentos, `check` señala ambas adiciones. Se verificó a mano la coincidencia literal de cada etiqueta. El control de integridad para ediciones sigue vigente.
