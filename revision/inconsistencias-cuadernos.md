# Inconsistencias de los cuadernos (sesiones 1 a 13)

Revisión del 21/11/2026. Cinco agentes revisaron en solo lectura los cuadernos `instrumentos/sesion-*/` contra su clase, el PDT, `REGLAS.md` y los capítulos IV y V. No se corrigió nada todavía. Los informes completos, con todas las celdas, están en `revision/detalle/grupo-A.md` (S1–S3), `grupo-B.md` (S4–S6), `grupo-C.md` (S7, S9), `grupo-D.md` (S10–S13) y `grupo-E.md` (cruce entre cuadernos). La columna «Ver» remite a esos ID.

Para marcar el avance, cambia `[ ]` por `[x]` cuando una fila quede corregida.

## Resumen

- **Los datos están sanos.** Los 108 códigos (002–125, sin 001), los 105 pares, los tres retiros (015, 033 y 053, el 21/10) y los valores de pretest, postest y caracterización coinciden entre S3, S7, S9, S10, S11 y S12. Los descriptivos, la normalidad y los contrastes se recalcularon y coinciden con el Capítulo IV (±0.01). No hay nombres de participantes, DNI ni celulares.
- **Los problemas están en tres zonas:** el registro de dosis de la S5 y la S7, los textos de las sesiones 1 y 2 (validación, autocalificación y tareas) y la hipótesis general de la S11.
- **Un error de fórmula explica la mayor parte del lío de la dosis** (fila 1). Hay que corregirlo primero, porque cambia el tablero, las actas y la fidelidad.
- **Algunos puntos no son errores, sino decisiones tuyas.** Están al final, en «Decisiones pendientes».

| Severidad | Cuántas |
|---|---|
| Alta (filas 1–17) | 17 |
| Media (filas 18–48) | 31 |
| Capítulos y PDT (filas 49–56) | 8 |
| Baja (filas 57–68) | 12 |

---

## 1. Alta: cifras o datos metodológicos que el jurado notaría

| ✓ | N.º | Cuaderno · hoja · celda | Problema | Corrección sugerida | Ver |
|---|---|---|---|---|---|
| [ ] | 1 | S5 · `01_Ficha_Dosis` · C14:C15 | **Raíz del problema de la dosis.** C14 guarda el 19/10 a las 09:00 y el log compara contra `INT(fecha)`, así que las 51 sesiones del 19/10 salen inválidas y en la «semana 0». Por eso el tablero da 316 sesiones válidas y solo 73/108 con dosis completa (67.6 %, ROJO), y C17 da 7.62 días. Verificado: sin la hora salen 367 sesiones válidas y 105/105 activos con 3 o más sesiones en 3 o más días. | Poner C14 = 19/10/2026 y C15 = 25/10/2026, sin hora (la hora de T₀ queda en el acta). Volver a abrir y comprobar que el tablero pase a 105/108. | B-08, B-09 |
| [ ] | 2 | S7 · `6b_Base_Completa` · AG (DIAS_USO); `2_Participantes` · E (ADH) | Aun con la S5 corregida, DIAS_USO difiere del log en 86 de 105 pares (p. ej. 009: 6 en S7 y 2 en S5). La adherencia individual es menor de 100 en 8 lectores que sí tienen 3 sesiones (011, 030, 069, 072, 076, 084, 109, 110). | Tomar DIAS_USO y ADH del log de la S5 corregido (una sola fuente). | C-04, E-10 |
| [ ] | 3 | S7 · `1_Periodo` · D11, D12, F18; `8_Acta` · C12:C13; S5 · `13_Actas` · C22:C23; S6 · `1_Ficha_Monitoreo` · M6 | Cifras de dosis tecleadas o con denominadores distintos: 315 días-usuario (105 × 3 escrito a mano), 316/324 = 97.5 %, exposición de 113 % en S6 (367/324, cuenta a los retirados) y «3 / 3» como texto. Tras corregir la fila 1, «105 de 108 con 3 sesiones» queda bien, pero cada cuaderno lo calcula distinto. | Un solo indicador: 105 activos × 3 = 315 programadas, con el numerador topado en 3 por lector → 100 %. Fórmulas en lugar de texto. | B-09, B-22, C-03, E-11, E-12, E-29 |
| [ ] | 4 | S7 · `5_Incidencias` · filas 8–12, K3; `7_ListaCotejo` · D19 | Lista cinco «pérdidas muestrales» (006, 053, 069, 084 y 109, el 01/11). Cuatro de ellas tienen postest. Los retiros reales (015, 033 y 053, el 21/10) no tienen incidencia. La S9 ya lo marca como error en su bitácora, pero no se corrigió en la S7. | Tres incidencias de retiro (015, 033 y 053, 21/10). Quitar 006, 069, 084 y 109. K3 = «Pérdida muestral: 3». | C-01, E-05, E-18 |
| [ ] | 5 | S7 · `2_Participantes` · N9, N51, N66, N81, N105 | Notas tipo «usó la aplicación 0 día(s); no respondió a tres recordatorios» en lectores que sí usaron la app y rindieron el postest (006 tiene 5 sesiones en S5). La de 053 contradice su retiro del 21/10. | Borrar las cinco notas. A 015, 033 y 053 ponerles el mismo motivo que en S5 y S9. | C-02, E-07 |
| [ ] | 6 | S7 · `2_Participantes` · D (fecha del pretest) | Difiere de S3 y S9 en 78 de 108 lectores. Con las fechas reales, el intervalo pretest–postest va de 11 a 19 días, no 14, y la condición 6 de `4_Equivalencia` («+14 días, mismo día») deja de cumplirse. | Copiar la fecha de S3. Revisar `4_Equivalencia` F10 y C18. | C-05, C-06, E-08 |
| [ ] | 7 | S11 · `2_Hipotesis` · D9:E9; `6_Matriz_Seleccion` · H9 | La HG dice «al menos un indicador cambia». El PDT §3.6.4, la S12 y el Capítulo IV usan otra regla: se rechaza la H0 general solo si se rechazan las tres H0 específicas. | D9: «No se rechaza al menos una de las tres H0 específicas». E9: «Se rechazan las tres H0 específicas (PDT §3.6.4)». | D-07, E-35 |
| [ ] | 8 | S5 · `08_Disponibilidad` · A20:L35 | 16 filas del ejemplo de clase fuera de la ventana, incluida una «caída del 13/10». Bajan la disponibilidad a 99.39 %; con solo 19–25/10 da 99.70 %, igual que S6. | Borrar esas filas. | B-12, E-13 |
| [ ] | 9 | S5 · `11_Portafolio` · A6:G11 | Todo es el ejemplo de clase: fechas del 28/09 al 13/10, «P05», «Error 500», «acta de inicio firmada 28/09». | Reemplazar por evidencias reales del 18 al 25/10, o vaciar. | B-13, E-15, E-16 |
| [ ] | 10 | S5 · `13_Actas` · C26; S7 · `5_Incidencias` · fila 6 | La misma latencia aparece con tres fechas (20/10, 21/10 y 28/10), dos umbrales (8 s y 10 s) y dos soluciones (caché de Redis frente a clave de API de respaldo). El 28/10 cae en el postest. | Unificar: 20/10 16:05, «> 8 s», caché de Redis (como S4, S5 y S6). | B-10, C-09, E-17, E-40 |
| [ ] | 11 | S5 · `09_Lista_Cotejo` · C7, C8, C17 | Marca «Sí» a la frecuencia mientras el tablero dice ROJO. C17 es el texto «Sí», no un porcentaje. | Se arregla con la fila 1. C17 debe ser fórmula. | B-11 |
| [ ] | 12 | S6 · `3_Cotejo_Fidelidad` · C17; `1_Ficha_Monitoreo` · N6:Q6 | El índice de fidelidad global cuenta el «No aplica» como aplicable (0.80 en vez de 0.889). El semanal divide entre 5 con un criterio de GC inexistente y con los soportes vacíos (0.80 en vez de 1.00). | C17 = `COUNTA(...)-COUNTIF(...,"No aplica")`. N6 = O6 = 7. P6 = «No aplica». Dividir entre 4. | B-20, B-21, E-32 |
| [ ] | 13 | S1 · `1. Matriz` C13 vs. `3. Cronograma` filas 9 y 11 vs. `6. Cotejo` D19:D20 | Tres versiones de la validación: «programada 12–16/10, sin resultados», «juicio 04–08/10 y piloto 09–11/10», y valores ya reportados (V de Aiken .93/.91, alfa .81/.86). Esos valores no están en el PDT. | Una sola versión. Si los valores se mantienen, rotularlos como simulados (ver «Decisiones pendientes»). | A-01, E-14 |
| [ ] | 14 | S1 · `6. Cotejo y ética`; S2 · `4. Lista de cotejo`, `5. Ficha de observación`; S3 · `6. Cotejo base`, `8. Revisión diccionario`; S9 · `9_Lista_Cotejo` | **Instrumentos del docente, del observador o del par llenos por el tesista**, con 100 % de «Sí» y documentos que no constan («conformidad del Comité de Ética 11/10», «acta firmada por la Gerencia»). REGLAS: no autocalificar ni inventar firmas. | Vaciar dictámenes y columnas «Cumple», o rotular «autoverificación simulada». Quitar actas y firmas sin constancia. | A-02, A-16, A-26, C-26 |
| [ ] | 15 | S4 · `10_Rubrica_informe` · D12:D16 → `11_Resumen` · B16 | Rúbrica del docente autocalificada: 20/20. | Vaciar D12:D16. | B-01 |
| [ ] | 16 | S2 · `6. Incidencias` · G5, G8 | Dice «se conserva el segundo intento». El PDT (Anexo 6.2.5) dice «solo se considera el primer intento». | Primer intento, o justificar la excepción en la bitácora de S3. | A-15 |
| [ ] | 17 | S9 · `5_Consolidada`; S10 · `1_Base_v1` A2 | La base consolidada v1.0 solo trae SUS_POST. TAM, tiempo y clics del postest no pasan por S9, y S10/S11 se arman desde S7 6b. La consolidación no es la fuente real del análisis. | Añadir los tres indicadores a S9 y que S10 lea S9, o declararlo en `0_Instrucciones` de S9 y S10. | C-22 |

## 2. Media: textos, fechas y fórmulas que contradicen otra hoja

| ✓ | N.º | Cuaderno · hoja · celda | Problema | Corrección sugerida | Ver |
|---|---|---|---|---|---|
| [ ] | 18 | S1 C14, B12; S2 D11; S3 `2. Diccionario` F5; S7 `Diccionario` D5 | Cuatro rangos de códigos: 001–130, «130 inscritos», «126 inscritos», 001–126. El real es 002–125. | «GU-TDH-002 a GU-TDH-125 (108, con huecos)». | A-05, A-24, C-13, E-01 |
| [ ] | 19 | S2 D11, C16, D30; S1 C16; S2 `8. Portafolio` E12 | Embudo sin conciliar: 130 → 126 → 122 → 114 → 108. Los códigos 002–125 solo admiten 124. | Una sola cadena: inscritos → consentimientos → 114 con pretest → 108 depurados. | A-17 |
| [ ] | 20 | S7 · `Inicio` · B28 | «114 lectores con pretest»; son 108 válidos. | «108 válidos (114 registros, 6 excluidos)». | C-12, E-24 |
| [ ] | 21 | S2 · `6. Incidencias` · E6 | GU-TDH-001 aparece como participante retirado. | Usar «un inscrito sin pretest» o un código de los 6 excluidos. | A-20, E-02 |
| [ ] | 22 | S1 `3. Cronograma` C14; S7 `1_Periodo` F6; S5 `11_Portafolio` D6 | El acta de inicio tiene tres fechas: 18/10, 19/10 y 28/09. | 19/10/2026 09:00 en todas. El 18/10 es el congelamiento y la instalación. | C-11, E-15 |
| [ ] | 23 | S5 `02_Participantes` G; S7 `2_Participantes` H; S9 `3_Mortalidad` D | El motivo de los retiros cambia según la hoja: «no completó las sesiones mínimas» o «inasistencia fuera de la ventana», que no puede ser el 21/10. | Un solo motivo, p. ej. «sin accesos desde el inicio». Registrar los tres retiros en `06_Bitacora` de S5. | B-16, C-10, C-23, E-06 |
| [ ] | 24 | S7 · `1_Periodo` · E10, E12 vs. C31, C32, C38 | El semáforo dice «Parcial» y la fidelidad dice 100 % con «Sí» en frecuencia e intensidad. | Recalcular tras las filas 1 y 2. | C-07 |
| [ ] | 25 | S7 · `5_Incidencias` · numeración y filas 6–7 | No continúa la numeración de S6 (INC-008…), no va en orden cronológico y repite dos hechos de S6 con otra fecha y otro código (PWA: 017 el 23/10 frente a 025 el 24/10). | Numerar desde 008, ordenar por fecha y copiar los datos de S6. | C-09 |
| [ ] | 26 | S7 · `4_Equivalencia` · E10; `7_ListaCotejo` C15; incidencia 10 (GU-TDH-050) | La excepción de franja de 050 (29/10) no cuadra con su postest (28/10). | Alinear la fecha y marcar «No» con medida de control. | C-06 |
| [ ] | 27 | S4 · `05_Pruebas_iniciales` · C12:C21 | Los casos de prueba TC-05 a TC-10 apuntan al requisito equivocado (desfase de uno). Pasos y resultados son «Según protocolo» en las 10 filas. | Reasignar los RF y escribir pasos reales o «Por completar». | B-02, B-03 |
| [ ] | 28 | S4 `08_Protocolo_condiciones` B10 vs. S5 `01_Ficha_Dosis` C23:C24 | Sesión válida: «10 min **o** 1 consulta» en S4; «10 min **y** 1 actividad» en S5. | Unificar en «y», como calcula S5. | B-06 |
| [ ] | 29 | S4 · `06_Registro_capacitacion` vs. `03_Matriz_roles` F, `02_Acta_instalacion` | La capacitación es del 17/10, pero las cuentas y la instalación son del 18/10. | Aclarar «capacitación en entorno de ensayo» (la fecha 17/10 no se mueve). Por confirmar. | B-04 |
| [ ] | 30 | S4 `07`, S5 `07_Soporte`, S6 `2_Registro_Incidencias` (INC-04) | La misma incidencia tiene tres prioridades (Alta, N2, Crítica). Activar la caché durante el congelamiento no figura en `6_Control_Cambios`. | Una sola prioridad. Registrar el cambio de caché o aclarar que era configuración. | B-07b |
| [ ] | 31 | S6 · `6_Control_Cambios` · D5 | «Ejemplo de clase: 6 semanas» registrado como cambio CC-01. | Reemplazar por el cambio real (caché, 20/10) o dejar vacío. Firma del asesor [PENDIENTE]. | B-24, E-30 |
| [ ] | 32 | S6 · `4_Matriz_Variables` · H12 | «Reemplazo hasta completar 108», contra «no se reemplazó a nadie». | «Sin reemplazo; 105 pares». | B-25 |
| [ ] | 33 | S6 · `2_Registro_Incidencias` · D5, L5:L11 | INC-001 (18/10) en la «semana S1». Las siete causas raíz repiten el mismo texto de relleno. | «Previo a T₀». Escribir la causa real o «No aplica». | B-23 |
| [ ] | 34 | S6 · `8_Resumen` · B22 | «Nota del informe 0» porque la rúbrica está vacía (vacía es lo correcto). | Mostrar vacío si no hay puntaje. | B-26 |
| [ ] | 35 | S5 `09_Lista_Cotejo` C15; S5 `01_Ficha_Dosis` D10, D19 | El criterio de GC está marcado «Sí»; quedan ejemplos de clase («lunes, miércoles y viernes»). | «No aplica»; borrar los ejemplos. | B-14, B-17, E-31 |
| [ ] | 36 | S5 · `03_Cronograma` · C6:H8 | Solo 3 «sesiones programadas», pero el log muestra uso los 7 días. El 51 del 19/10 es justo el que el error de la fila 1 invalida. | Documentar que «sesión» = día de uso libre, o listar los 7 días. | B-15 |
| [ ] | 37 | S1 · `5. Matriz de riesgos` · filas 8, 10 y 11 | Riesgos del ejemplo con grupo de comparación («el grupo de comparación accede…»). | Reformular o eliminar (hay 21; el mínimo es 8). | A-04 |
| [ ] | 38 | S1 · `1. Matriz` · E7 | «¿Documentada con nómina?» = Sí, pero el texto dice que N = 150 es un conteo informal. | «Por revisar», o citar el reporte de analítica. | A-06 |
| [ ] | 39 | S1 · `3. Cronograma` | Falta la capacitación del 17/10. | Agregar la actividad. | A-07 |
| [ ] | 40 | S1 · `6. Cotejo` · D25, D43 | Hechos posteriores (tag del 18/10, reemisión del 15/10) marcados como condiciones previas cumplidas. | Alinear fechas o «previsto». | A-09, E-19 |
| [ ] | 41 | S1 · `1. Matriz` · C9; `6. Cotejo` D13 | Excluye a familiares, criterio que el PDT no tiene. | Agregarlo al PDT y al Word, o quitarlo. | A-10 |
| [ ] | 42 | S2 · `1. Guion` · C10 | La fila 6 («qué hacer ante una duda») repite el texto de confidencialidad de la fila 7. | Redactar la consigna de la fila 6. | A-18 |
| [ ] | 43 | S3 · `2. Diccionario` · J31:J34 | Dice que el tiempo y los clics del pretest vienen de «telemetría»; S1 y S2 dicen cronómetro y contador del portal. | Corregir la fuente del pretest. | A-27 |
| [ ] | 44 | S3 · `3. Bitácora` · G44:G45 vs. G13 | Los criterios 5 y 6 figuran como «pendientes de validar» y a la vez aplicados como validados. | Una sola versión, con validación previa a ver los datos. | A-25 |
| [ ] | 45 | S9 · `9_Lista_Cotejo`; `6_Control_Calidad` | 12 criterios e indicadores donde la clase pide 14 y 24. C5 dice «RAW protegida con hash», y no lo está. | Completar o justificar; C5 = «No» hasta proteger. | C-25 |
| [ ] | 46 | S9 · todas las fórmulas entre hojas | Referencias a hojas cuyo nombre empieza con dígito, sin comillas (`1_PRE_RAW!A5`). LibreOffice las lee; Excel podría marcar el archivo como dañado. **Por confirmar abriendo en Excel.** | Poner comillas simples a las referencias. | C-21 |
| [ ] | 47 | S11 · `4_QQ`; `7_Lista_Cotejo` C9 | Dice que «se grafican» los Q-Q y la lista marca «Q-Q disponible», pero el libro no tiene gráficos. | Insertar los dos Q-Q o cambiar el texto a «datos para Q-Q». | D-08 |
| [ ] | 48 | S11 · hojas 2, 3 y 6 | La ficha «firmada antes de contrastar» no tiene campos de fecha ni firma. | Agregar fecha, tesista y asesor con [PENDIENTE], como en S12. | D-09 |

## 3. Capítulos y PDT (no son cuadernos, pero dependen de ellos)

| ✓ | N.º | Archivo | Problema | Corrección sugerida | Ver |
|---|---|---|---|---|---|
| [ ] | 49 | Cap. IV, nota inicial y 4.2.4 | Dice que la sesión 12 no tiene cuaderno, pero ya existe `instrumentos/sesion-12/Sesion 12.xlsx`. | Citar el Excel 12 como fuente. | D-18 |
| [ ] | 50 | Cap. IV, 4.2.1, fila HG | H₀: «no se rechaza **ninguna**». El complemento correcto es «no se rechaza **al menos una**». | Cambiar la palabra. | D-19 |
| [ ] | 51 | Cap. IV, 4.2.2; S11 H5:H8; S12 `2_Hipotesis` | Los p de Lilliefors de S11/S12 (.230 y .221) y los del Cap. IV (.245 y .237) difieren en centésimas, pero el capítulo dice «milésimas». La decisión no cambia. | Unificar el método o corregir a «centésimas». Guardar el script de Monte Carlo de S11. | D-10, D-13, D-23 |
| [ ] | 52 | `analisis/salidas/capitulo4.txt` | La numeración de las tablas está desfasada respecto al capítulo (4.3 frente a 4.4, etc.). | Reetiquetar en `capitulo4.py`. | D-20 |
| [ ] | 53 | PDT §3.6.2 y §3.6.4 (md y Word) | Dice n = 108 y SPSS v28 para la normalidad y el contraste; lo ejecutado es n = 105 y SciPy. | Corregir el PDT o aclararlo en el Cap. IV. | D-21 |
| [ ] | 54 | Cap. V 5.2; S13 matriz OG | «Superan los de casi todos los antecedentes»: casi ninguno reporta tamaño del efecto. | «r = .85 en el mismo rango que Herrera Santa Cruz (r ≥ .68); los demás no reportan efecto». | D-24 |
| [ ] | 55 | S13 matriz OE1; Cap. V 5.1.1 | Espinosa-Luna usó el CUQ, no el SUS. Tratarlo como «coincide» exagera la comparabilidad. | Marcar «CP» y aclarar el instrumento. | D-25 |
| [ ] | 56 | S13 matriz OE2 | El Cap. V discute a Kaushik y Jones en el OE2, pero la matriz no lo incluye. | Agregar la fila. | D-26 |

## 4. Baja: forma y restos de plantilla

| ✓ | N.º | Dónde | Problema | Ver |
|---|---|---|---|---|
| [ ] | 57 | S7 6b, S10, S11, S12 · TIEMPO_POST de 006, 084 y 109 | 0.05 s de diferencia por redondeo (164.85 frente a 164.8). Sin efecto estadístico. | C-19, E-09, D-06 |
| [ ] | 58 | S4 A122, A128; S7 `3_Mortalidad`, gráfico, `Listas`; S6 `Listas` H3; S3 hoja 5; S1 B10 | Etiquetas de GC o cuasiexperimental sin «No aplica». Fila GC con ceros en el gráfico de S7. | B-07, B-27, C-16, E-33, A-30 |
| [ ] | 59 | S1, S2, S3 · comentarios de celda | Comentarios con fechas antiguas (21–30/09, 28/11–05/12) y decisiones ya cerradas. | A-08, A-19, A-32 |
| [ ] | 60 | S7 · filas 44, 53, 57, 91, 101 y 103 | Filas vacías dentro de las tablas. | C-14 |
| [ ] | 61 | S7 · `8_Acta` C11; `Inicio` C17 | «1 semanas»; «5 días hábiles» para el postest del 26 al 31/10 (6 días corridos). | C-17, E-21 |
| [ ] | 62 | S10 · `Figuras` | Un solo gráfico de barras con escalas mezcladas (SUS, tiempo y clics), sin distinguir pretest de postest. | D-02 |
| [ ] | 63 | S10 · `6_Comparacion` A10 | Dice que la contrastación es la sesión 11; es la 12. | D-01 |
| [ ] | 64 | S12 · `4_Wilcoxon` I13; `8_Lista_Cotejo` D6 | El p por fórmula se muestra como 0 (usar `2*NORMSDIST(-ABS(Z))`). D6 cita la Tabla 4.5; es la 4.6. | D-14, D-12 |
| [ ] | 65 | S13 · Anexo C, fila «OE4» | Debería rotularse «Complementaria (clics)». | D-28 |
| [ ] | 66 | S5 `02_Participantes` A3; S5 `07_Soporte` L10:L12; S9 `8_Bitacora` B8, G7 | «Capacidad: 60»; celdas «No aplica» vacías; una fecha guardada como texto. | B-17, B-18, C-27, E-25 |
| [ ] | 67 | S1 Leyenda B5; A10 del cotejo; S2 A1 de la lista de cotejo | La leyenda describe 7 hojas (hay 6); encabezados vacíos. | A-11, A-12, A-21 |
| [ ] | 68 | README de `instrumentos/sesion-04`, `05` y `06` | Dicen «plantilla sin filas GU-TDH»; ya están llenos. | B-24b |

---

## Decisiones pendientes (no las puede resolver un agente)

1. **Orden de las tareas (A-03).** Según el PDT §3.3 y el Anexo 6.2.5, el orden de los conjuntos de tareas se alterna según la paridad del código (pares A–B, impares B–A). Los cuadernos y `REGLAS.md` dan las tareas 1-2 a todos en el pretest. Hay que corregir el PDT o los cuadernos.
2. **Validación (fila 13).** ¿Los valores V de Aiken .93/.91 y alfa .81/.86 se quedan como simulados o se dejan «pendientes»? No están en el PDT.
3. **Instrumentos autocalificados (fila 14).** ¿Se vacían o se rotulan como «autoverificación simulada»?
4. **Asesor (E-39).** La S7 nombra a un asesor; la S5, la S6 y el PDT dicen [PENDIENTE]. ¿Ese nombre es el correcto?
5. **Nombres de los tesistas y del aplicador (E-42).** Aparecen completos en varios cuadernos. No son participantes, pero el repositorio es público.
6. **Versión v1.3.2 del pretest (E-37).** Aparece en S1 y S2, pero no en `REGLAS.md` ni en el PDT. ¿Existe en el repo de la aplicación?
7. **Fase «Cierre» en las incidencias de S7 (C-08).** La plantilla solo ofrece Cierre y Postest. ¿Se agrega «Intervención» o se acepta así?

## Orden sugerido para corregir

1. Fila 1 (fecha de S5). Abrir el libro y confirmar que el tablero pase a 105/108.
2. Filas 2 a 6 (S7, desde el log de S5 y la base de S3).
3. Fila 7 (HG de S11) y filas 49 a 51 (capítulo IV).
4. Filas 8 a 12 (restos de ejemplo e índice de fidelidad).
5. Decisiones pendientes 1 a 3, y luego las filas 13, 14 y 16.
6. El resto, por cuaderno, corriendo `verificar.py` después de cada uno.
