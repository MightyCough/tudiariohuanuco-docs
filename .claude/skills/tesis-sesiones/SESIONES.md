# Sesiones: qué exige cada clase

Resumen de `clases/sesion-NN/*.md` (texto de los PDF y Word). Las cifras de la tesis no están aquí: son de `REGLAS.md`. Los ejemplos de clase (municipalidad, GE/GC, seis u ocho semanas) no valen para esta tesis. Cuando una rúbrica pide puntajes por criterio, el detalle está en el PDF o en el Word de la sesión.

## S1 · Preparación metodológica, técnica y ética
- **Producto:** Protocolo Operativo de Ejecución v1.0 con 8 componentes (ficha técnica, matriz de coherencia, participantes y libro de códigos, autorizaciones, matriz de riesgos ≥ 8, cronograma, condiciones de aplicación, plan de datos). Piloto de 3 a 5 unidades ajenas a la muestra.
- **Evaluación:** rúbrica del protocolo (8 criterios × 2,5 puntos), lista de cotejo de 26 ítems, ficha de revisión ética de 21 criterios. Un «No cumple» en respeto a las personas o confidencialidad da «No apto».
- **Conceptos:** diseño GU O1–X–O2 es preexperimental; llamarlo cuasiexperimental sin grupo de comparación es la observación más común del jurado. X es el sistema en uso por usuarios capacitados (contenido, dosis, fidelidad, despliegue, capacitación), no el software. Muestra por conveniencia no es probabilística y se declara la limitación de potencia. Tres niveles de autorización (institucional, conformidad ética, consentimiento de 10 elementos). Se dice «participante», no «sujeto». Norma vigente: D.S. 016-2024-JUS.
- **Corrige:** PDT 3.7, anexos 6.3, 6.4, 6.6.
- **Errores:** citar el D.S. 003-2013-JUS, «sujetos», muestra «probabilística», «cuasiexperimental», confundir X con el software, consentimiento incompleto, ejemplo de clase presentado como dato propio.

## S2 · Pretest estandarizado
- **Producto:** expediente de aplicación de 7 componentes (guion, ficha de condiciones, registro de incidencias, instrumentos codificados, acta, protocolo de extracción, portafolio).
- **Evaluación:** cinco instrumentos sin puntajes. Pretest sin consentimiento verificado o con trazabilidad rota es NO VÁLIDO.
- **Conceptos:** cinco identidades pretest–postest (instrumento, fuente, procedimiento, condiciones, unidad de medida). Dos rutas: instrumento a personas, o extracción del sistema (consulta congelada, ventana temporal, versión). Trazabilidad participante → código → instrumento → fila → evidencia. Cero incidencias = no se registraron. El guion no dice «evaluación», «examen» ni «prueba».
- **Corrige:** PDT 3.5 y procedimiento del pretest.
- **Errores:** instrumentos distintos, consulta no congelada, incidencias no declaradas, acta con GE/GC en vez de GU. El calendario de la clase no es el de la tesis.

## S3 · Línea base
- **Producto:** informe de línea base con 7 componentes (base cruda y depurada, diccionario, caracterización, descriptivos, bitácora de depuración, confiabilidad recalculada, equivalencia inicial).
- **Evaluación:** lista de cotejo, rúbrica del informe, ficha de análisis, revisión del diccionario. Destacado 18–20, esperado 14–17, en proceso 11–13, en inicio 0–10. Sin diccionario o con depuración no documentada no se acepta.
- **Conceptos:** código como TEXTO. Base cruda nunca se sobrescribe. Ítems inversos recodificados (6 − original en escala 1–5). Criterio de exclusión declarado antes de ver los datos. Mediana para ordinal, media y DE para razón simétrica. Confiabilidad con la muestra real. La equivalencia inicial solo aplica con grupo de comparación: en grupo único se declara por qué no corresponde. p > .05 no prueba equivalencia.
- **Corrige:** Cap. IV 4.1.1 y 4.1.2.
- **Errores:** sumar sin invertir, confiabilidad del piloto, base sobrescrita, códigos numéricos, atípicos sin justificar. t independiente, U de Mann-Whitney, chi-cuadrado y ANCOVA no aplican.

## S4 · Despliegue e inicio de la solución
- **Producto:** informe inicial de 10 apartados y kit de 11 formatos. 7 fases: entorno, instalar, configurar, verificar, capacitar, probar con usuarios, registrar T0. «Fase sin evidencia = fase no realizada».
- **Evaluación (20):** solución operativa 5, seguridad/usuarios/roles 3, capacitación 4, protocolo y registro de inicio 5, redacción y evidencias 3. Logrado 17–20, en proceso 11–16, inicio 0–10. Cotejo de 10 ítems.
- **Conceptos:** T0 = inicio de X. Versión etiquetada y congelada; solo se corrigen fallas, como incidencia. Cuentas individuales por código. Mínimo privilegio. Tabla código↔identidad aparte y cifrada. Datos de prueba borrados antes de T0. Si un requisito crítico falla, se posterga T0.
- **Corrige:** PDT 3.3 (diseño y descripción de X), anexos de instalación y capacitación.
- **Errores:** desplegar sin pruebas, capacitación desigual, cambiar funciones a mitad, T0 sin acta, cuentas compartidas, evidencias con nombres. Verificar tag y calendario contra REGLAS.md; no inventar la firma del asesor.

## S5 · Implementación sistemática
- **Producto:** formatos del kit (ficha de dosis, registro de uso, bitácora, cotejo de 7 ítems, portafolio, tablero).
- **Evaluación:** rúbrica referencial de 20 (dosis, registro, soporte y funcionamiento, actitud; cada criterio 5, 3 o 1).
- **Conceptos:** dosis = duración + frecuencia + intensidad; la frecuencia es un número exacto, nunca «uso libre». «Sesión válida» definida a priori: un login corto no cuenta. Dosis planificada, recibida y % de cumplimiento. Logs con código y sello del servidor. Se reporta a todos, también a los de baja dosis. Soporte N1–N3. TIDieR (6 preguntas) para describir X.
- **Corrige:** descripción de X en el PDT; dosis y fidelidad en Cap. IV.
- **Errores:** «se implementó» sin fechas ni datos, contar logins como sesiones, ocultar baja dosis, mezclar con el ejemplo de seis semanas, hablar de GC.

## S6 · Monitoreo, fidelidad e incidencias
- **Producto:** informe de seguimiento (máx. 6 páginas, APA 7): ficha de monitoreo semanal, registro de incidencias (INC-###), cotejo de fidelidad con índice IF, matriz de variables intervinientes (≥ 5), control de cambios.
- **Evaluación:** rúbrica de 30 puntos, 6 criterios (registros, fidelidad, incidencias, variables, acciones y cambios, trazabilidad), cada uno 5, 3 o 0. Nota = puntaje ÷ 30 × 20. No autocalificar.
- **Conceptos:** fidelidad = X ejecutada como se diseñó. Cinco dimensiones (adherencia, exposición, calidad, respuesta, diferenciación; la última no aplica sin grupo de comparación). IF = criterios cumplidos ÷ aplicables; ≥ 80 % alta, 60–79 % moderada, < 60 % baja. Error tipo III. Severidad = impacto × urgencia. Desviaciones mayores van a limitaciones. En preexperimental el diseño no controla historia, maduración, administración de pruebas ni instrumentación: el monitoreo es la defensa.
- **Corrige:** Cap. IV (fidelidad, incidencias) y Cap. V 5.3.
- **Errores:** «sin inconvenientes» sin evidencia, cambiar el instrumento del postest, ocultar bajas (los retiros se reportan con causa), incidencias de memoria, decir que se controlan amenazas que el diseño no controla, verbos causales.

## S7 · Cierre de la intervención y postest
- **Producto:** informe de postest (8 apartados): evidencias, base _POST con diccionario, registro de mortalidad con flujo, informe de cierre. Protocolo de 6 pasos.
- **Evaluación:** rúbrica 5 criterios × 4 niveles (verificación del cierre, equivalencia, mortalidad, incidencias, consolidación con acta). Destacado 17–20, logrado 13–16, en proceso 9–12, inicio 5–8. Informe genérico sin datos propios: máximo «en inicio». Cotejo de 12 ítems.
- **Conceptos:** el postest es espejo del pretest (mismo instrumento, versión, guion, aplicador); si no, instrumentación. Mortalidad = (n pre − n post) ÷ n pre × 100; < 5 % baja, 5–20 % moderada, > 20 % alta. Nunca se reemplaza a un perdido; análisis con casos completos apareados; el pretest del retirado se conserva marcado. Acta firmada, solución congelada. Base _POST sin códigos huérfanos, respaldo 3-2-1.
- **Corrige:** Cap. III (recolección), Cap. IV 4.1 (n, retiros, flujo), Cap. V limitaciones; anexos acta e incidencias.
- **Errores:** pérdidas sin motivo, reemplazos, tasa mal calculada, GE/GC o tasa diferencial. El SUS postest es simulado.

## S9 · Consolidación y control de calidad (no hay S8)
- **Producto:** base consolidada v1.0, diccionario v1.0, bitácora de depuración, ficha de control de calidad con cotejo. Protocolo de 7 pasos (inventariar y congelar RAW, estandarizar, integrar por clave, conciliar, codificar y derivar, controlar calidad, liberar). Va a la TA3 y a los anexos 8 y 9.
- **Evaluación:** cotejo de 14 criterios (14 liberar, 12–13 observaciones, < 12 revisar); semáforo, se libera con 0 rojos; rúbrica de depuración 5 criterios × 4 niveles; revisión del diccionario de 10 criterios.
- **Conceptos:** formato ancho _PRE/_POST. RAW intacto con hash. Outer join y luego filtro; normalizar códigos antes de cruzar. Perdidos: recuperar, luego imputar (media de la persona si falta ≤ 20 % de los ítems, con FLAG_IMP), si no, perdido; nunca 0. Atípicos con Tukey, también sobre POST−PRE; el genuino se conserva con sensibilidad; eliminar casos incómodos es p-hacking. v1.0 congelada: todo cambio es v1.1 con motivo.
- **Corrige:** Cap. IV 4.1 (n final, exclusiones, nota de depuración), descripción de la base en Cap. III, anexos 8 y 9.
- **Errores:** n distinto al conciliado, ítems inversos sin recodificar, imputación sin marca, sin bitácora, v1.0 modificada sin versionar. t independiente, U y McNemar no aplican. La S9 de la tesis es v1.0-simulada, no liberada para campo.
- **Pendiente de leer:** el final de `Sesion 9 - Instrumentos.md` (Instrumento 3, revisión del diccionario, formatos A, B, C).

## S10 · Resultados descriptivos (4.1)
- **Producto:** avance del 4.1: caracterización y descriptivos por objetivo, con fichas de análisis y cotejo firmada por el par. Orden: caracterización, OE1, OE2…, OG.
- **Evaluación:** rúbrica de 20 (5 criterios × 4: caracterización, estadísticos por objetivo, comparación pre–post, tablas y figuras APA 7, interpretación objetiva). 17–20 destacado, 13–16 logrado, 9–12 en proceso, 5–8 en inicio. Cotejo de 10 ítems (10/10 lista, 8–9 ajustar, < 8 rehacer). Ficha de análisis de 9 campos.
- **Estructura:** tabla de caracterización (f, %, M, DE); matriz por objetivo con n, M, Me, DE, mín., máx. y diferencia post−pre; tabla de diferencias con variación porcentual; niveles con cortes fijados antes de ver los datos. APA: número en negrita, título en cursiva, tres líneas horizontales, M y DE con 2 decimales, % con 1, nota con abreviaturas, tabla citada antes. Interpretación en 4 pasos.
- **Prohibido en 4.1:** H₀, p, IC, efecto, «significativo», «causó», «se demuestra».
- **Errores:** tabla sin n válido, decimales mezclados, redondeo distinto entre tabla y texto, niveles definidos tras ver datos, ítems sueltos en vez de dimensiones, figura que duplica la tabla, DE leída como margen de error.

## S11 · Verificación de supuestos (4.2.1–4.2.3)
- **Producto:** ficha de verificación de supuestos y matriz de selección, firmadas antes de contrastar. La prueba no se elige por el valor p.
- **Evaluación:** rúbrica de 20 (hipótesis, estructura de datos, supuestos, selección y justificación, integridad); cotejo de 10 ítems Sí/No; demostración de 10 minutos.
- **Estructura:** 4.2.1 H₀ y H₁ en parámetro (μD), dirección, α; decisión «se rechaza» o «no se rechaza», nunca «se acepta». 4.2.2 normalidad de DIF = post − pre, con prueba, asimetría, curtosis y Q-Q. 4.2.3 matriz: normal → t relacionada, no normal → Wilcoxon, con sensibilidad ante atípicos. Ficha por hipótesis firmada y fechada.
- **Corrige:** PDT 3.6 y Cap. IV 4.2.1–4.2.3.
- **Errores:** «se acepta H₀», pasar a unilateral tras ver p, cambiar α o prueba a posteriori, probar varias y reportar la que da p < .05, normalidad de las variables y no de DIF, Levene o t independiente en grupo único, decir que p ≥ .05 «demuestra» normalidad.
- **Alerta:** la clase usa Shapiro-Wilk solo con n ≤ 50. Con n = 105, REGLAS.md pide Lilliefors; revisar que el Cap. IV no cite Shapiro-Wilk para las 105 diferencias.

## S12 · Contrastación de hipótesis (4.2.4 en adelante)
- **Producto:** Cap. IV completo (4.1 y 4.2) con salidas (anexo 10), ficha de contrastación, tabla resumen, bitácora y sustentación parcial (10 min, máx. 5 diapositivas: 20 % exposición, 30 % argumentación, 10 % autocrítica, 40 % informe).
- **Evaluación:** rúbrica integral de 20 (4.1 descriptivos 7, 4.2 inferenciales 11, coherencia 2). 17–20 destacado, 13–16 logrado, 11–12 en proceso, 0–10 en inicio. Cotejo estadístico de 10 ítems.
- **Por hipótesis, cinco elementos:** planteamiento (H₀, H₁, α, dirección, prueba); estadístico y p exacto o p < .001, nunca «p = .00»; IC 95 % de la diferencia (Hodges-Lehmann o bootstrap con Wilcoxon); tamaño del efecto (dz con umbrales 0.2/0.5/0.8, r = Z/√N con .10/.30/.50); decisión e interpretación estadística y práctica. Tabla resumen: hipótesis, prueba, estadístico, p, IC, efecto, decisión; primero las específicas, luego la general. Discusión, conclusiones y recomendaciones van fuera del Cap. IV.
- **Errores:** «se acepta H₁», «el sistema causó la mejora», omitir IC o efecto, mezclar significancia con relevancia, cifras del texto distintas de la tabla o de las salidas, resultados adversos omitidos, «[valor]» sin llenar, t independiente, U o Levene.
- **Alertas:** el ejemplo de clase escribe H₁ unilateral aunque dice «bilateral a priori»; REGLAS.md fija α = .05 bilateral, así que H₁ de la tesis es ≠. La hipótesis general se rechaza si se rechazan las tres H₀ específicas (PDT 3.6.4).

## S13 · Discusión de resultados (Cap. V)
- **Producto:** discusión 5.1–5.4 en v2, matriz de contraste por objetivo (≥ 3 antecedentes), ficha de coevaluación firmada, portafolio (v1, v2, v3).
- **Rúbrica (20):** 5 criterios × 4: organización por objetivos e hipótesis; contraste con antecedentes y teoría (≥ 3 comparables, incluidos divergentes; fuentes ajenas al Cap. II = nivel 1); tamaño del efecto y relevancia práctica; limitaciones, alcance y aportes; redacción e integridad (cifras mínimas, citas verificables, IA declarada). 17–20 destacado, 13–16 logrado, 9–12 en proceso, 5–8 en inicio. Omitir antecedentes contrarios, citas inventadas o IA no declarada = criterio 5 «en inicio». Coevaluación: 6 movimientos × 2 = 12 (10–12 listo, 7–9 ajustar, < 7 rehacer).
- **Estructura:** 5.1 por objetivo específico, 5.2 objetivo general, 5.3 limitaciones (limitación–consecuencia–manejo), 5.4 aportes (científico, práctico, tecnológico). Cada bloque: hallazgo, hipótesis, antecedentes, teoría, magnitud, alcance. Aporte ≠ recomendación.
- **Errores:** repetir tablas, citar sin comparar, omitir antecedentes contrarios, causalidad que el diseño no permite, significancia confundida con relevancia, resultados o teorías nuevos, limitaciones como excusa (falta de tiempo o dinero no cuenta), adelantar conclusiones. Prohibidos: demuestra, comprueba, garantiza, elimina, «se acepta». Usar «se observó», «se asocia», «respalda». Historia, maduración, prueba y novedad se declaran como limitación. Solo antecedentes y teorías del Cap. II del PDT.

## S14 · Conclusiones, recomendaciones y cierre del informe
- **Producto:** informe integrado v1 (Word y PDF), matrices de consistencia y trazabilidad (anexo 17), carpeta de anexos numerada, portafolio final. Orden de redacción: conclusiones, recomendaciones, introducción, resumen, abstract, referencias, anexos, trazabilidad.
- **Evaluación:** rúbrica de conclusiones y recomendaciones (20, 5 × 4); cotejo en par (parte A de 12 ítems, parte B de 18 anexos presente / numerado / citado; chequeo Ley 29733); rúbrica de integración (20; 8 cruces de coherencia); portafolio de 10 ítems.
- **Estructura:** una conclusión por objetivo (específicas, luego general), numeradas, en pasado y tercera persona, con objetivo, logro, evidencia mínima (estadístico, p, efecto), decisión sobre H₀ y alcance. Recomendación: a quién, qué, cómo, para qué, plazo y viabilidad; con origen (conclusión, limitación o aporte), responsable y frente (institución, usuarios, sostenibilidad, mantenimiento/seguridad/escalabilidad, futuras investigaciones). Resumen: un párrafo de 150–250 palabras, 3–5 palabras clave, sin citas ni tablas. Abstract revisado por una persona. Introducción de lo general a lo específico. Referencias APA 7. Preliminares en romanos minúsculos.
- **Errores:** repetir tablas, concluir lo no medido, más o menos conclusiones que objetivos, datos o citas nuevos, lenguaje causal, callar una hipótesis no confirmada, mezclar recomendaciones; cifras distintas entre resumen, Cap. IV y conclusiones; tiempos de proyecto («se aplicará»); muestra planificada en vez de la real con retiros; referencias inventadas; anexos con nombres o DNI.
- **No está en los archivos:** el conteo exacto de palabras del reglamento UDH y el orden de los preliminares (remiten al reglamento vigente).
