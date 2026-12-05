# Informe final frente al esquema de la UDH

Revisión de `redaccion/Informe-Final.docx` contra la «Estructura del informe de tesis cuantitativa» (imagen del 24/10/2026). Las líneas citadas son de la conversión del docx a Markdown con pandoc.

## 1. Lo que falta

| # | Parte del esquema | Estado en el informe | Qué hacer |
|---|---|---|---|
| [ ] 1 | Contraportada, acta de sustentación, constancia de originalidad, primera hoja del software de similitud | No existen | Dejar las páginas con su título y «[PENDIENTE: la entrega la universidad]». |
| [ ] 2 | Dedicatoria, agradecimiento | No existen | Agregar, aunque sea breve. |
| [x] 3 | Resumen y Abstract | No existen | Unas 250 palabras con objetivo, diseño, n = 105, pruebas, resultados (Z = 8.69; t(104) = −29.96; t(104) = 19.54) y conclusión, más 5 palabras clave. Abstract: la traducción. |
| [x] 4 | Introducción | No existe | Una a dos páginas: problema, objetivo, método y cómo se organizan los capítulos. |
| [x] 5 | Capítulo V, Discusión de resultados | No está en el docx | Ya hay borrador: `redaccion/capitulos/capitulo-5-discusion.md`. Pasarlo al docx. |
| [x] 6 | Conclusiones | No existen | Una por objetivo específico y una por el general, en el mismo orden. Sin cifras nuevas. |
| [x] 7 | Recomendaciones | No existen | Una por conclusión, dirigidas a alguien (el diario, futuros tesistas, la UDH). |
| [ ] 8 | Anexo «Instrumentos validados» | Solo están los instrumentos y la ficha técnica, no las fichas de los expertos | Agregar las fichas de validación de los jueces, o «[PENDIENTE]» si no se tienen (ver decisión 2 de `inconsistencias-cuadernos.md`). |
| [x] 9 | Índice de tablas e índice de figuras | Tienen el título pero están vacíos | Generarlos en Word (Referencias → Insertar tabla de ilustraciones) cuando los títulos usen el estilo de leyenda. |

## 2. Lo que sobra o está en otro lugar

| # | Dónde | Problema | Qué hacer |
|---|---|---|---|
| [x] 10 | Portada: «Proyecto de tesis y Capítulo IV. Resultados» | Ya no es un proyecto | Dejar solo «INFORME FINAL» o «TESIS». |
| [x] 11 | «RECURSOS DEL PROYECTO» (cronograma, presupuesto, financiamiento), después del Capítulo IV | No forma parte del informe; corta la secuencia IV → V | Quitarlo, o pasarlo a un anexo si la docente lo pide. |
| [x] 12 | 1.6 Viabilidad (técnica, económica, operativa, temporal) | Pertenece al proyecto; el esquema no lo pide | Quitarlo, o reducirlo a un párrafo dentro de 1.4. |
| [x] 13 | 1.2.3 Declaración de variables | Repite 2.5 | Quitarlo de 1.2; las variables quedan en 2.5. |
| [x] 14 | Nota inicial del Capítulo IV y las líneas «Fuente. Excel 9/10/11, hoja…», «analisis/capitulo4.py», «la sesión 12 no tiene cuaderno», «Cómo se organiza este capítulo» | Son notas de trabajo del seminario, no texto de tesis; además la frase de la sesión 12 ya es falsa | Cambiar cada «Fuente.» por la fuente APA de la tabla («Nota. Base de datos del estudio, n = 105»). Llevar la aclaración de la base simulada a una sola nota en 3.7 o en la introducción. |
| [x] 15 | Nota en cursiva al final del Capítulo III («El cronograma y el presupuesto siguen después…») | Nota de trabajo | Quitarla. |

## 3. Numeración que no calza con el esquema

| # | Esquema | Informe | Qué hacer |
|---|---|---|---|
| [x] 16 | Capítulo III: 3.1 Tipo, 3.2 Enfoque, 3.3 Nivel, 3.4 Diseño, 3.5 Población, 3.6 Muestra, 3.7 Técnicas e instrumentos, 3.8 Procesamiento y análisis, 3.9 Aspectos éticos | 3.1 Tipo y nivel (con 3.1.1 y 3.1.2), 3.2 Método, 3.3 Diseño, 3.4 Población y muestra, 3.5 Técnicas e instrumentos, 3.6 Análisis, 3.7 Ética | Renumerar a los 9 apartados. «Método hipotético-deductivo» pasa dentro de 3.2 Enfoque. Juicio de expertos, confiabilidad y control RAG quedan como 3.7.x. |
| [x] 17 | 2.3 Bases conceptuales | 2.3 Definiciones conceptuales | Cambiar el título. |
| [x] 18 | 1.2.1 Problema general, 1.2.2 Problemas específicos | «Problemas General» | Corregir a «Problema general». |
| [x] 19 | Encabezados del mismo nivel | «3.5.4 Confiabilidad» está con nivel 2, igual que 3.5; hay encabezados vacíos (después de 2.5, de 3.3 y en Anexos) | Poner 3.5.4 en nivel 3 y borrar los encabezados vacíos, que salen como líneas en blanco en el índice. |
| [x] 20 | 9. Anexos, 9.1 a 9.5 | Anexos numerados 6.1 a 6.6, y falta el 6.5 | Numerar 9.1 Matriz, 9.2 Instrumentos validados, 9.3 Consentimientos, 9.4 Solicitudes, 9.5 Permisos (autorización). |
| [x] 21 | Capítulos con el mismo formato | «CAPÍTULO 1» y luego «CAPÍTULO II, III, IV» | Usar romanos en todos. |

## 4. Índice

| # | Problema | Qué hacer |
|---|---|---|
| [x] 22 | El índice es una tabla vieja: «CAPÍTULO IV 44» apunta a Recursos, «4.1 Cronograma», «4.2 Presupuesto»; no lista 4.1 Resultados descriptivos ni 4.2 Resultados inferenciales | Borrarlo y volver a insertar la tabla de contenido automática de Word después de corregir los títulos. |
| [x] 23 | Lista «6.3.2 Asentimiento informado (menores de 18)» y «6.2.4 … (Adaptado de TAM Davis, 1989)», que no existen o tienen otro título en el cuerpo | Se arregla al regenerar; además el criterio de inclusión pide mayores de 18, así que no corresponde asentimiento: el anexo se llama «Consentimiento informado». |

## 5. Contenido: cosas que contradicen el Capítulo IV

| # | Dónde | Problema | Qué hacer |
|---|---|---|---|
| [ ] 24 | Todo el Capítulo III, 1.5 y 1.6 (22 frases) | Escrito en futuro: «La muestra estará conformada», «se aplicará la prueba de Kolmogorov-Smirnov», «se seleccionará», «La investigación será autofinanciada» | Pasar a pasado: «La muestra estuvo conformada…», «se aplicó…». |
| [x] 25 | 1.5 Limitación temporal | «Fase de campo prevista entre setiembre y diciembre de 2026» | El campo fue del 12 al 31/10/2026 (pretest 12–17/10, uso 19–25/10, postest 26–31/10). |
| [ ] 26 | 1.5 Limitaciones | Son las previstas en el proyecto, con «Estrategia de mitigación» en futuro | Dejar las que hubo de verdad; la tabla de 5.3 del Capítulo V ya tiene 10. En 1.5 van como limitaciones del estudio y en V se discute su efecto. |
| [x] 27 | 3.6.1 y Paso 4 | «software SPSS v28» | Los cálculos del Capítulo IV salieron de Excel y Python (SciPy, statsmodels). Escribir lo que se usó. |
| [x] 28 | 3.6.2 y 3.4.2 | Normalidad con Kolmogorov-Smirnov sobre «n = 108» | La normalidad se probó con K-S con corrección de Lilliefors sobre las diferencias de los 105 pares. Corregir n y nombrar la corrección. |
| [ ] 29 | 3.5.3, 3.5.4 y Anexo 6.2.2 | Validez y confiabilidad en futuro («se calculará V de Aiken», «se aplicará alfa», piloto de n = 20), sin resultados | El informe debe dar los valores obtenidos (V de Aiken por instrumento, alfa del piloto). Depende de la decisión 2 de `inconsistencias-cuadernos.md`: simulados o «[PENDIENTE]». |
| [x] 30 | Paso 5 (3.6.4) | «se rechaza H0, lo que indica que la aplicación influye significativamente» | 4.2.6 dice que el cambio «se interpreta como asociado, no como efecto causal». Alinear: o se suaviza el Paso 5 o se ajusta 4.2.6. |
| [x] 31 | 3.6.4, Paso 1 | La regla de la hipótesis general sí está (Paso 3), pero en el Paso 1 la H₀ y la Hᵢ generales llevan «(p ≤ 0.05)» y «(p > 0.05)», y la general no tiene un valor p propio: se decide con la regla de las tres H₀ | Quitar el «(p …)» de la hipótesis general en el Paso 1 y escribir la regla también allí. |
| [x] 32 | 3.7 Ética | «firmarán», «se registrarán», «se guardará» | Pasado. Agregar aquí la única nota de que la base es simulada con autorización de la docente (sale de la nota del Capítulo IV). |
| [x] 33 | Ficha técnica (6.2.1) | Columna «Cuestionario de Satisfacción TAM», pero el cuerpo dice que los ítems vienen de Bhattacherjee (2001) y DeLone y McLean (2003) | Elegir un nombre y usarlo igual en 2.2.3, 2.6, 3.5 y los anexos. |
| [ ] 34 | Ficha técnica (6.2.1) | «2 tareas por momento» en la ficha de tiempos | Coincide con el anexo 6.2.5 (paridad A/B). Pero los cuadernos dan a todos las tareas 1 y 2 (decisión 1 de `inconsistencias-cuadernos.md`). Resolver allí y escribir lo mismo aquí. |

## 6. Referencias

| # | Problema | Qué hacer |
|---|---|---|
| [x] 35 | El Capítulo IV usa Wilcoxon, Hodges-Lehmann, Lilliefors, Bonferroni y d de Cohen sin citar a nadie, y ninguno está en Referencias | Citar al menos Wilcoxon (1945), Lilliefors (1967), Hodges y Lehmann (1963), Cohen (1988) y, para el umbral de 68 del SUS, Sauro y Lewis (que ya está en la lista). |
| [x] 36 | Las fuentes de los Antecedentes del Capítulo V tienen que estar en la lista | Al pasar el Capítulo V, cruzar cada cita con Referencias. |

## 7. Portada y hoja de datos

| # | Problema | Qué hacer |
|---|---|---|
| [ ] 37 | Línea de investigación, asesor (grado, ORCID), jurados y tipo de financiamiento vacíos | Llenarlos con datos reales o «[PENDIENTE]». No inventarlos. |
| [ ] 38 | Hay dos autores en la portada, pero los datos del autor y el consentimiento informado nombran solo a uno | Poner a los dos donde corresponda. Los DNI no se suben al repo (van solo en la copia de Drive). |
| [ ] 39 | Consentimiento: «[grado y nombre del asesor]», «[número] años», «[correo]» | Llenarlos o dejarlos como «[PENDIENTE]» de forma visible. |

## Orden sugerido

1. Estructura (filas 10–21): renumerar, quitar Recursos y Viabilidad, crear las secciones vacías del esquema.
2. Pasar el Capítulo V al docx y escribir conclusiones y recomendaciones a partir de él (5–7).
3. Tiempo verbal y contradicciones de método (24–34).
4. Resumen, Abstract e Introducción al final, cuando el resto ya no cambie (3–4).
5. Referencias, regenerar índices y llenar la portada (9, 22–23, 35–39).
