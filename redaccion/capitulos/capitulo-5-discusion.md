<!--
Sesión 13 (21/11/2026). Borrador v1 de la discusión, armado con la matriz de contraste de
`instrumentos/sesion-13/Instrumentos Sesion 13 - TDH.docx`. Cifras: Capítulo IV y `analisis/salidas/capitulo4.txt`.
Antecedentes y teoría: solo los del Capítulo II del PDT (§2.1 y §2.2). No se agregan fuentes nuevas.
-->

# CAPÍTULO V

## DISCUSIÓN DE RESULTADOS

> **Nota.** Versión 1 (sesión 13). La base es la v1.0-simulada del seminario, autorizada por la docente, y no una medición de campo. Por eso las magnitudes se discuten como resultado del ejercicio y no se extrapolan. Este borrador se redactó con apoyo de una herramienta de inteligencia artificial (Claude, de Anthropic). El tesista revisa y corrige cada afirmación y cada cita antes de la versión 2.

El capítulo interpreta los hallazgos del Capítulo IV en el orden de sus objetivos. Cada bloque avanza en seis movimientos: hallazgo, hipótesis, antecedentes, teoría, magnitud y alcance. El diseño es preexperimental, de un solo grupo (O₁ — X — O₂), por lo que se habla de cambios que *se asocian* con el uso de la aplicación y no de efectos demostrados.

## 5.1 Discusión por objetivos específicos

### 5.1.1 Objetivo específico 1: usabilidad percibida

**Hallazgo.** Después de siete días de uso de la aplicación, la usabilidad percibida de los lectores pasó de un nivel por debajo del umbral de aceptabilidad del SUS a uno por encima de él. La mediana subió de 55 a 75 puntos, y casi todos los lectores mejoraron su puntaje.

**Hipótesis.** La evidencia respalda la hipótesis específica 1. La prueba de rangos con signo de Wilcoxon rechazó la H₀ (*Z* = 8.69, *p* < .001). Se usó esa prueba porque la diferencia no se distribuyó de forma normal.

**Antecedentes.** El resultado coincide en dirección con Kaushik y Jones (2023). En un diseño intrasujeto con 25 participantes en Irlanda, encontraron que la interfaz conversacional se percibió más fácil de usar que la búsqueda convencional, y el 92 % la prefirió. También coincide con Espinosa-Luna et al. (2023), cuyo chatbot basado en un modelo de lenguaje superó el umbral de 68 puntos en una universidad peruana (73.4). En esta tesis la media del postest quedó algo por encima de ese valor (76.52). Herrera Santa Cruz (2026), con el mismo diseño preexperimental y 220 estudiantes, reportó efectos grandes en usabilidad (*r* ≥ .68); el de esta tesis (*r* = .85) también es grande y cae en ese mismo rango. En cambio, diverge en parte de Ren et al. (2023): en una familia de experimentos cruzados con 132 estudiantes y una versión adaptada del SUS, la mayor satisfacción con el chatbot no alcanzó significancia (*p* = .071). Una explicación plausible es la tarea. En Ren et al. el chatbot reemplazaba una herramienta de modelado que ya era cómoda. Aquí reemplaza un buscador de palabras clave exactas que, según el diagnóstico del PDT (§2.2.4), no encuentra lo que el lector busca.

**Teoría.** El modelo de aceptación tecnológica (Davis, 1989) explica el mecanismo por la facilidad de uso percibida. Preguntar en lenguaje natural le exige al lector menos esfuerzo que adivinar la palabra exacta con que se tituló la noticia. El SUS (Brooke, 1996) recoge esa menor carga en su factor de usabilidad y también en el de aprendizaje. Este último fue el que más subió, lo que sugiere que la aplicación se entiende en pocos usos.

**Magnitud.** El efecto es grande (*r* = .85). En la práctica, la proporción de lectores que califica el sistema como aceptable (SUS ≥ 68) pasó de uno de cada seis a más de tres de cada cuatro. Es el único indicador con un umbral de relevancia declarado a priori en el PDT, y lo supera con holgura.

**Alcance.** El SUS es un autoinforme. Sin grupo de comparación, no puede descartarse que parte de la mejora se deba al entusiasmo por una herramienta nueva o al deseo de agradar al investigador. Por ello, el resultado se interpreta como una mejora consistente con la hipótesis, válida para lectores de un medio regional con perfil similar.

### 5.1.2 Objetivo específico 2: tiempo de búsqueda

**Hallazgo.** Con la aplicación, los lectores encontraron la noticia solicitada en mucho menos tiempo. La reducción típica fue de unos dos minutos por búsqueda, sobre una línea base cercana a tres minutos y medio. Los clics necesarios se redujeron casi a la mitad.

**Hipótesis.** La evidencia respalda la hipótesis específica 2. La *t* de Student para muestras relacionadas rechazó la H₀ (*t*(104) = −29.96, *p* < .001). Los clics, analizados como complemento, cambiaron en la misma dirección.

**Antecedentes.** El hallazgo coincide en dirección y en magnitud con Spatharioti et al. (2025). En un experimento aleatorizado con 90 participantes, la búsqueda basada en un modelo de lenguaje redujo el tiempo de la tarea de 3.4 a 1.6 minutos (−53 %); en esta tesis la reducción fue de 60 %. Coincide también con Ren et al. (2023), donde las tareas se completaron más rápido con el chatbot que con la herramienta web. Kaushik y Jones (2023) y Medina Tixe (2026) coinciden solo en parte: miden la *percepción* de rapidez y no el tiempo cronometrado. Diverge de Huerta Justo y Nolasco Ponce (2026), quienes, en Huánuco y con el mismo diseño, no hallaron cambios significativos en la eficiencia de los procesos (*p* = .116). La divergencia podría deberse a lo que se midió. Allí la eficiencia era un proceso administrativo de la empresa. Aquí es una tarea de búsqueda cronometrada que el asistente resuelve de forma directa.

**Teoría.** La generación aumentada por recuperación (Gao et al., 2024) explica el mecanismo. La consulta se convierte en un vector y se compara por significado con las noticias del diario, de modo que una pregunta con otras palabras encuentra la nota igual. Así se elimina la navegación por listados y categorías que inflaba el tiempo y los clics en el portal actual (§2.2.4).

**Magnitud.** El efecto es grande (*d*_z = −2.92). En unidades reales, son unos dos minutos menos por noticia buscada. Para un lector que busca varias notas al día, es la diferencia entre encontrar la información o abandonar la búsqueda. El PDT no fijó un cambio mínimo relevante para el tiempo, así que esta valoración se apoya en la magnitud y no en una meta previa. Un efecto de este tamaño es inusual en estudios de usabilidad y se lee con cautela, porque proviene de la base simulada.

**Alcance.** Las tareas del postest (3 y 4) fueron distintas de las del pretest (1 y 2), aunque equivalentes. Una diferencia de dificultad entre ellas, o la práctica adquirida al buscar durante la semana, explicarían parte de la reducción. Spatharioti et al. (2025) advierten además que la rapidez puede venir con una confianza excesiva en respuestas erróneas. Esta tesis midió si el lector encontró la noticia, no si la respuesta del asistente era exacta.

### 5.1.3 Objetivo específico 3: satisfacción

**Hallazgo.** La satisfacción de los lectores aumentó con la aplicación. El nivel más frecuente pasó de medio a alto, y subieron tanto la satisfacción general como la intención de volver a usarla.

**Hipótesis.** La evidencia respalda la hipótesis específica 3. La *t* de Student para muestras relacionadas rechazó la H₀ (*t*(104) = 19.54, *p* < .001).

**Antecedentes.** El resultado coincide con Spatharioti et al. (2025), que reportaron una mejor valoración de la experiencia con la búsqueda conversacional (4.41 frente a 3.10 sobre 5), y con Kaushik y Jones (2023) en satisfacción general (5.92 frente a 4.16). En el ámbito peruano, coincide con Tapia Hoyos (2025), cuya atención percibida como buena llegó a 59 % en el postest, y con Huerta Justo y Nolasco Ponce (2026), que en Huánuco hallaron un aumento significativo de la satisfacción del cliente (*p* = .003). Diverge de Ren et al. (2023), donde la mayor satisfacción con el chatbot no fue significativa. Esa diferencia podría deberse a su comparación intrasujeto con una herramienta bien valorada y a la versión adaptada del instrumento.

**Teoría.** En el TAM (Davis, 1989), la utilidad y la facilidad de uso percibidas determinan la intención de adopción. Que la intención de reutilización subiera junto con la satisfacción general es consistente con ese modelo. El lector que encuentra la noticia más rápido percibe la aplicación como útil y declara que volvería a usarla.

**Magnitud.** El efecto es grande (*d*_z = 1.91). La satisfacción subió casi la mitad de su valor inicial. Como en el tiempo, el PDT no definió un cambio mínimo relevante para la satisfacción, y la relevancia se juzga con la escala: el lector típico cruzó del nivel medio al alto.

**Alcance.** La satisfacción se midió por autoinforme, igual que la usabilidad, y comparte el riesgo de deseabilidad social y de efecto novedad. Le da solidez que el tiempo, medido con cronómetro y no por percepción, apunte en la misma dirección.

## 5.2 Discusión del objetivo general

En conjunto, el uso de la aplicación multiplataforma de búsqueda semántica conversacional se asoció con una mejor experiencia de los lectores de Tu Diario Huánuco. Las tres dimensiones cambiaron en la dirección esperada, y las tres hipótesis nulas específicas se rechazaron. Por la regla del PDT (§3.6.4), se rechaza la H₀ general, y la decisión se mantiene con la corrección de Bonferroni.

Este patrón coincide con los antecedentes preexperimentales más cercanos al diseño de la tesis. Herrera Santa Cruz (2026) halló cambios en todas las dimensiones con efectos grandes, y Joaquin Perez (2026), en la Universidad de Huánuco, también con Wilcoxon (*Z* = −6.158). Arapa Mejia et al. (2024) coinciden solo en parte: su chatbot mejoró la adaptabilidad global, pero no la dimensión institucional (*p* = .124). Ese resultado recuerda que no todas las dimensiones de un constructo responden igual a un asistente conversacional.

La experiencia mejoró a la vez en lo que el lector percibe (usabilidad y satisfacción) y en lo que hace (tiempo y clics). Esto es consistente con la definición de experiencia de la ISO 9241-210, que reúne percepciones y respuestas. Las tres magnitudes, sin embargo, superan las de casi todos los antecedentes. Esa diferencia se atribuye ante todo a que la base es simulada. En el campo real se esperan efectos menores.

## 5.3 Limitaciones del estudio

| Limitación | Consecuencia | Cómo se manejó | Qué se sugiere |
|---|---|---|---|
| Diseño preexperimental, sin grupo de comparación ni asignación aleatoria | No pueden descartarse historia (noticias coyunturales), maduración, efecto de la prueba ni efecto novedad | Mismas condiciones y guion en pretest y postest; mediciones fuera de periodos de alta volatilidad (PDT §1.5) | Un diseño cuasiexperimental con un grupo que siga usando el portal actual |
| Intervención de siete días | No muestra si el cambio se sostiene | Los resultados se leen como efecto de corto plazo | Una medición de seguimiento a un mes |
| Muestra no probabilística (n = 108; 105 pares), captada por el portal y las redes del diario | Sesgo hacia lectores jóvenes y con afinidad digital (53.7 % de 18 a 29 años) | Perfil de la muestra descrito en la Tabla 4.1 | Generalizar solo a lectores con ese perfil |
| Usabilidad y satisfacción por autoinforme | Deseabilidad social y entusiasmo por la novedad | Se contrastan con el tiempo cronometrado, que apunta en la misma dirección | Sumar registros de uso de la aplicación |
| Tareas del postest distintas de las del pretest | Una diferencia de dificultad entraría en el cambio de tiempo | Tareas equivalentes fijadas antes del pretest (sesión 2) | Contrabalancear el orden de las tareas |
| Base v1.0-simulada del seminario | Efectos muy grandes (*d*_z hasta 2.92), poco creíbles para una medición real | Se declaran como resultado del ejercicio y no se extrapolan | Repetir el análisis con los datos de campo |
| Atípicos en la diferencia del SUS (−15.0; 57.5 y 62.5) | Podrían alterar la media | Prueba no paramétrica y *t* como sensibilidad, con la misma decisión | — |
| Sin cambio mínimo relevante a priori para el tiempo y la satisfacción | La relevancia práctica se argumenta, no se contrasta con una meta | Se usan la magnitud y la escala | Fijarlo antes del trabajo de campo |
| Fidelidad de la intervención | [PENDIENTE] El registro de uso de la sesión 5 y el informe de cierre de la sesión 7 no coinciden en cuántos lectores completaron las tres sesiones | Por conciliar antes de la versión 2 | Reportar la adherencia con una sola fuente |
| Exactitud de las respuestas y «clic cero» no medidos | No se sabe si el asistente respondió bien ni si redujo las visitas a los artículos | Respuestas con enlace obligatorio a la nota citada (PDT §1.5) | Medir exactitud y visitas a los artículos |

## 5.4 Aportes de la investigación

**Científico.** La tesis aporta evidencia, en un medio periodístico regional del Perú, sobre la búsqueda semántica conversacional. Los antecedentes revisados la estudian en universidades, empresas o laboratorios. También aporta un procedimiento replicable: el SUS y un cuestionario de satisfacción adaptado del TAM, aplicados junto con tareas cronometradas, en pretest y postest, con la elección de la prueba según la normalidad de la diferencia.

**Práctico.** Para el diario, la aplicación se asoció con lectores que encuentran la noticia en menos tiempo y con menos pasos, y que declaran querer volver a usarla. Además, deja indicadores (SUS, tiempo, clics y satisfacción) con los que el medio puede seguir evaluando su producto digital.

**Tecnológico.** La tesis deja una aplicación web progresiva (Next.js) conectada al WordPress del diario por su API REST. El asistente usa FastAPI, Supabase con pgvector y un modelo de lenguaje en arquitectura RAG que cita las fuentes. Está desplegada en un VPS con Dokploy. La arquitectura *headless* permite reutilizarla en otros medios regionales con WordPress. [PENDIENTE] Para valorar este aporte con las cuatro evidencias de la clase, faltan los resultados de las pruebas de calidad del producto (ISO/IEC 25010) y los registros de uso real.

*Aporte no es recomendación: lo que otros deberían hacer se propone en el Capítulo VI (sesión 14).*
