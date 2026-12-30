# Revisión de prosa española

Usa estos indicios para localizar problemas que el lector pueda percibir. Una coincidencia aislada admite usos legítimos. Explica qué gana el texto con el cambio y deja en paz los pasajes que funcionan. Los tipos D, S y M indican posibilidades de comprobación determinista, revisión semántica y medición, respectivamente. Consulta el script de auditoría para ver qué señales tienen implementación parcial.

| ID | Señal | Ejemplo problemático | Intervención y contraejemplo | Tipo |
|---|---|---|---|---|
| ST-01 | Preámbulo vacío | En el contexto actual de cambio constante, resulta imprescindible destacar… | Abrir con el hecho. Conservar contexto histórico si es necesario para comprenderlo. | D/S |
| ST-02 | Contraste ficticio | No es solo un formulario, es una nueva forma de conectar. | Afirmar lo que cambia. Mantener contrastes reales: no valida el navegador, valida el servidor. | D/S |
| ST-03 | Remate performativo | Y ahí reside la verdadera transformación. | Quitar si no aporta información. Una frase breve final sí puede cerrar una escena. | D/S |
| ST-04 | Pregunta gancho vacía | ¿Alguna vez te has preguntado por qué la tecnología importa? | Pregunta concreta que dé paso a una respuesta, no una fórmula obligatoria. | S |
| ST-05 | Tríadas de catálogo | Eficiente, intuitivo y escalable, repetido en cada bloque. | Elegir atributos demostrables; mantener una enumeración de tres requisitos reales. | M/S |
| ST-06 | Paralelismo rígido | Cada sección empieza y termina con el mismo molde. | Variar cuando cambie la función del párrafo; mantener listas funcionales. | M/S |
| ST-07 | Conclusión redundante | Un cierre que vuelve a enumerar las mismas ideas. | Terminar con dato, consecuencia, decisión o acción que el lector necesita. | S |
| ST-08 | Intensificación no respaldada | Supone un salto de gigante en la innovación. | Indicar qué mejora con evidencia; no rebajar importancia real documentada. | D/S |
| ST-09 | Abstractitis corporativa | Potenciar sinergias para maximizar el impacto. | Nombrar actores, acción y objeto; pedir información si faltan. | D/S |
| ST-10 | Repetición semántica | Tres párrafos que sostienen que es fácil de usar. | Consolidar o sustituir por información relevante disponible, no inventada. | S |
| ST-11 | Conectores de relleno | Asimismo, en este sentido, cabe señalar que… | Mantener solo los que explican una relación; conservar un conector necesario. | D/M |
| ST-12 | Verbos nominalizados | Proceder a la realización de la validación. | Validar. Conservar nombres técnicos como validación cruzada cuando designan un concepto. | D/S |
| ST-13 | Verbos inflados | La biblioteca se erige como una opción. | Usar es, tiene, hace, permite cuando sean lo preciso. | D/S |
| ST-14 | Gerundios ornamentales | Se añadió un botón, impulsando la productividad y facilitando la experiencia. | Explicar consecuencia demostrable; el gerundio simultáneo o de modo es legítimo. | S |
| ST-15 | Calco semántico | La comunidad atendió un evento (si significa asistió). | Resolver según significado, región y contexto; no erradicar extranjerismos por deporte. | D/S |
| ST-16 | Rotación de sinónimos | El repositorio, el ecosistema, la plataforma y el entorno para referirse al mismo objeto. | Repetir el término inequívoco; variar solo si cambia el referente. | S |
| ST-17 | Autoridad vaga | Los expertos aseguran que esta práctica es la mejor. | Identificar fuente o quitar la atribución injustificada; no inventar citas. | D/S |
| ST-18 | Cautela ceremonial | Podría llegar a considerarse potencialmente útil. | Graduar certeza según evidencia; conservar una duda genuina. | D/S |
| ST-19 | Pasiva que oculta al actor | Se tomó la decisión de cerrar la API (si importa quién la tomó). | Nombrar al decisor si se conoce y es relevante; la pasiva no es error en sí. | S |
| ST-20 | Falsa equivalencia | Un lado dice que hay pruebas, el otro no, por tanto la realidad está en medio. | Ponderar evidencia y atribuir posiciones sin imponer simetría. | S |
| ST-21 | Formato automático | Un encabezado y una negrita por cada frase. | Jerarquía según navegación y tarea, no decoración. | D/M |
| ST-22 | Capitalización calcada | Cómo Crear Tu Primera Aplicación. | Mayúsculas según convenciones españolas y nombres propios, respetando títulos originales. | D |
| ST-23 | Puntuación como muletilla | Tres incisos con raya en cada párrafo. | Revisar ritmo y sintaxis; conservar rayas españolas válidas, diálogo y citas. | M/S |
| ST-24 | Residuos conversacionales | Claro, aquí tienes la versión solicitada… dentro del artículo. | Quitar el envoltorio cuando se entrega un artefacto autónomo. | D |
| ST-25 | Cierres en piloto automático | Un post técnico que acaba con «¿Y tú, qué opinas?» sin razón. | Terminar cuando la pieza cumple su propósito; CTA solo si lo pide el medio. | S |
| ST-26 | Uniformidad mecánica | Todos los párrafos tienen la misma longitud y las frases el mismo ritmo. | Aviso descriptivo; variar por función, no aleatoriamente. | M/S |
| ST-27 | Inflación metadiscursiva | Esta sección tiene como objetivo explorar… | Exponer lo que importa; conservar un mapa del documento largo si facilita lectura. | D/S |
| ST-28 | Voz prestada | «He vivido este reto de primera mano» sin hechos del autor. | Nunca inventar experiencia; preguntar o cambiar a exposición impersonal. | S, crítico |
