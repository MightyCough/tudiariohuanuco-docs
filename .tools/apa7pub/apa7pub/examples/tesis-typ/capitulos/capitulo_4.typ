#import "../metadata.typ": *
#import "../estilos.typ": tabla_apa, figura_apa

= CAPÍTULO IV: RESULTADOS

== 4.1 Resultados Descriptivos

Se presentan los resultados descriptivos de la muestra censal de $N = 5000$ transacciones. La Tabla 1 resume su composición por canal de reserva.

#tabla_apa(
  numero: 2,
  titulo: "Distribución de las Transacciones Evaluadas por Canal de Reserva (N = 5000)",
  nota: "Datos ficticios generados por el script de carga.",
  columnas: (2fr, 1fr, 1fr, 1.4fr),
  alineacion: (left, center, center, center),
  cabeceras: ("Canal", "f", "%", "Media de ítems"),
  filas: (
    ("Web", "2,850", "57.00", "2.4",),
    ("Aplicación móvil", "1,750", "35.00", "2.1",),
    ("Kiosco presencial", "400", "8.00", "1.7",),
    ("Total", "5,000", "100.00", "2.3",),
  )
)

La latencia media del sistema síncrono fue considerablemente mayor que la del sistema con cola de tareas, como se aprecia en la Tabla 2 y en la Figura 1.

#tabla_apa(
  numero: 3,
  titulo: "Estadísticos Descriptivos de la Latencia (ms) por Arquitectura (N = 5000)",
  nota: "P99 = percentil 99. Mediciones con timers de alta resolución.",
  columnas: (2.2fr, 1fr, 1fr, 1fr, 1fr),
  alineacion: (left, center, center, center, center),
  cabeceras: ("Arquitectura", "M", "DE", "Mínimo", "P99"),
  filas: (
    ("Síncrona (pretest)", "412.6", "188.4", "58.2", "1,204.0",),
    ("Cola de tareas (postest)", "96.8", "41.2", "12.7", "288.0",),
  )
)

#figura_apa(
  numero: 1,
  titulo: "Latencia Media por Arquitectura",
  contenido: image("../figuras/figura1_latencia.png", width: 80%),
  nota: "Barras de error: desviación estándar."
)

En cuanto a la integridad de los datos, la tasa de error se redujo de forma marcada (Tabla 3 y Figura 2). La distribución de las diferencias pareadas se muestra en la Figura 3.

#tabla_apa(
  numero: 4,
  titulo: "Tasa de Error en la Persistencia y Colisiones por Arquitectura",
  nota: "Transacción fallida: rechazo HTTP 500, tiempo de espera agotado o colisión de escritura.",
  columnas: (2.2fr, 1fr, 1.4fr, 1fr),
  alineacion: (left, center, center, center),
  cabeceras: ("Arquitectura", "Fallidas", "Tasa de error (%)", "Colisiones"),
  filas: (
    ("Síncrona (pretest)", "240", "4.80", "131",),
    ("Cola de tareas (postest)", "10", "0.20", "0",),
  )
)

#figura_apa(
  numero: 2,
  titulo: "Tasa de Error en la Persistencia por Arquitectura",
  contenido: image("../figuras/figura2_error.png", width: 80%),
  nota: "Datos ficticios."
)

#figura_apa(
  numero: 3,
  titulo: "Distribución de las Diferencias Pareadas de Latencia (Postest − Pretest)",
  contenido: image("../figuras/figura3_diferencias.png", width: 80%),
  nota: "Histograma con n = 5000 diferencias."
)

== 4.2 Contrastación de Hipótesis

La prueba de hipótesis se resume en la Tabla 4. Dado que el valor $p$ es menor que .001, se rechaza la hipótesis nula y se acepta la hipótesis de investigación.

#tabla_apa(
  numero: 5,
  titulo: "Prueba t para Muestras Relacionadas de la Latencia (Postest − Pretest)",
  nota: "IC = intervalo de confianza al 95 %. d de Cohen para muestras relacionadas.",
  columnas: (1.4fr, 1fr, 1fr, 1fr, 1fr, 1.8fr),
  alineacion: (center, center, center, center, center, center),
  cabeceras: ("Diferencia (ms)", "t", "gl", "p", "d", "IC 95 %"),
  filas: (
    ("−315.8", "58.30", "4999", "< .001", "3.12", "[−326.4, −305.2]",),
  )
)

