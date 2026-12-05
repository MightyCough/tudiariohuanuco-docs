# Capítulo IV: Resultados

## 4.1 Resultados Descriptivos

Se presentan los resultados descriptivos de la muestra censal de $N = 5000$ transacciones. La Tabla 4.1 resume su composición por canal de reserva.

**Tabla 4.1**  
*Distribución de las Transacciones Evaluadas por Canal de Reserva (N = 5000)*

| Canal | f | % | Media de ítems |
| :--- | :---: | :---: | :---: |
| Web | 2,850 | 57.00 | 2.4 |
| Aplicación móvil | 1,750 | 35.00 | 2.1 |
| Kiosco presencial | 400 | 8.00 | 1.7 |
| Total | 5,000 | 100.00 | 2.3 |

*Nota: Datos ficticios generados por el script de carga.*

La latencia media del sistema síncrono fue considerablemente mayor que la del sistema con cola de tareas, como se aprecia en la Tabla 4.2 y en la Figura 4.1.

**Tabla 4.2**  
*Estadísticos Descriptivos de la Latencia (ms) por Arquitectura (N = 5000)*

| Arquitectura | M | DE | Mínimo | P99 |
| :--- | :---: | :---: | :---: | :---: |
| Síncrona (pretest) | 412.6 | 188.4 | 58.2 | 1,204.0 |
| Cola de tareas (postest) | 96.8 | 41.2 | 12.7 | 288.0 |

*Nota: P99 = percentil 99. Mediciones con timers de alta resolución.*

![Figura 4.1. Latencia Media por Arquitectura](../figuras/figura1_latencia.png){width=11cm}  
*Figura 4.1.* Latencia Media por Arquitectura. Barras de error: desviación estándar.

En cuanto a la integridad de los datos, la tasa de error se redujo de forma marcada (Tabla 4.3 y Figura 4.2). La distribución de las diferencias pareadas se muestra en la Figura 4.3.

**Tabla 4.3**  
*Tasa de Error en la Persistencia y Colisiones por Arquitectura*

| Arquitectura | Fallidas | Tasa de error (%) | Colisiones |
| :--- | :---: | :---: | :---: |
| Síncrona (pretest) | 240 | 4.80 | 131 |
| Cola de tareas (postest) | 10 | 0.20 | 0 |

*Nota: Transacción fallida: rechazo HTTP 500, tiempo de espera agotado o colisión de escritura.*

![Figura 4.2. Tasa de Error en la Persistencia por Arquitectura](../figuras/figura2_error.png){width=11cm}  
*Figura 4.2.* Tasa de Error en la Persistencia por Arquitectura. Datos ficticios.

![Figura 4.3. Distribución de las Diferencias Pareadas de Latencia (Postest − Pretest)](../figuras/figura3_diferencias.png){width=11cm}  
*Figura 4.3.* Distribución de las Diferencias Pareadas de Latencia (Postest − Pretest). Histograma con n = 5000 diferencias.

## 4.2 Contrastación de Hipótesis

La prueba de hipótesis se resume en la Tabla 4.4. Dado que el valor $p$ es menor que .001, se rechaza la hipótesis nula y se acepta la hipótesis de investigación.

**Tabla 4.4**  
*Prueba t para Muestras Relacionadas de la Latencia (Postest − Pretest)*

| Diferencia (ms) | t | gl | p | d | IC 95 % |
| :---: | :---: | :---: | :---: | :---: | :---: |
| −315.8 | 58.30 | 4999 | < .001 | 3.12 | [−326.4, −305.2] |

*Nota: IC = intervalo de confianza al 95 %. d de Cohen para muestras relacionadas.*
