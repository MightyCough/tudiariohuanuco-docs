# De dónde sale cada cifra del informe

En el informe se quitaron las notas «Fuente. Excel…» porque son notas de trabajo, no texto de tesis. Esta tabla es su respaldo: dice en qué cuaderno y en qué hoja se puede comprobar cada tabla, figura y cifra de `Informe-Final.docx`. Todo sale de la base simulada v1.0 del seminario, autorizada por la docente; no es una medición de campo.

| En el informe | Cuaderno y hoja | Qué se comprueba |
|---|---|---|
| Muestra: 150 / 108 / 105, retiros 015, 033 y 053 | S9 `3_Mortalidad`, `4_Conciliacion`, `5_Consolidada` | Quiénes entran (INCLUIR = 1) y por qué se retiraron tres |
| Tabla 4.1, caracterización (n = 108) | S10 `3_Caracterizacion`; también S9 `5_Consolidada`, copiado de S3 | Edad, zona, red y lecturas por semana |
| Tabla 4.2, pretest | S10 `4_Descriptivos`, `7_Tablas_APA`; factores del SUS y dimensiones de satisfacción desde los ítems de S3 «1. Base del pretest» | Medias, DE, medianas y cuartiles |
| Tabla 4.3, postest | S10 `4_Descriptivos`, `7_Tablas_APA`; ítems de S7 `6b_Base_Completa` | Ídem para el postest |
| Tabla 4.4 y Figura 4.2, niveles | S10 `5_Niveles` (cortes en `2_Derivadas`) | Bajo, medio y alto; SUS ≥ 68 (16.2 % → 77.1 %) |
| Tabla 4.5 y Figura 4.3, diferencias | S10 `6_Comparacion` | Postest − pretest y % de cambio |
| Figura 4.1, cajas | S10 `1_Base_v1` (105 pares) | Cuartiles y atípicos |
| Tabla 4.6, hipótesis | S11 `2_Hipotesis`; S12 `2_Hipotesis` | H₀, H₁, bilateral, α = .05 |
| Tabla 4.7, normalidad | S11 `3_Normalidad`, `4_QQ` | D de Lilliefors; el p del texto usa la aproximación, el Excel guarda la simulación (.027, .841, .230, .221), con la misma decisión |
| Tabla 4.8, prueba elegida | S11 `6_Matriz_Seleccion` | Wilcoxon para el SUS; t relacionada para tiempo, satisfacción y clics |
| Tabla 4.9, Wilcoxon (Z = 8.69, r = .85, HL = 20 [17.5; 22.5]) | S12 `4_Wilcoxon` | Rangos, Z con corrección por empates, r con N = 105 |
| Tablas 4.10 y 4.11, t relacionada (t(104) = −29.96 y 19.54) | S12 `3_t_Relacionada` | Media y DE de la diferencia, t, IC 95 %, dz |
| Tabla 4.12 e hipótesis general | S12 `5_Hipotesis_General` | Regla de las tres H₀ y control de Bonferroni |
| Interpretación y ficha de contrastación | S12 `6_Ficha_Contrastacion`, `7_Tabla_4_11` | Redacción de cada decisión |
| Todo el Capítulo IV, recalculado | `analisis/capitulo4.py` → `analisis/salidas/capitulo4.txt` | Las mismas cifras calculadas en Python |

Comprobación automática: `verificar.py` (skill `tesis-cuadernos-excel`) confirma que S3, S9, S10, S11 y S12 tienen los mismos códigos y los mismos 105 pares, número a número.
