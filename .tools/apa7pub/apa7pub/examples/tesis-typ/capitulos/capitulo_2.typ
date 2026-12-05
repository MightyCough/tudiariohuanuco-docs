#import "../metadata.typ": *
#import "../estilos.typ": tabla_apa, figura_apa

= CAPÍTULO II: MARCO TEÓRICO

== 2.1 Antecedentes

Los sistemas de reservas con alta concurrencia han sido estudiados desde la perspectiva de las bases de datos transaccionales y de las arquitecturas orientadas a eventos (Kleppmann, 2017). Los antecedentes revisados coinciden en que desacoplar la recepción de la solicitud de su persistencia reduce la latencia percibida y aísla las fallas.

== 2.2 Bases Teóricas

La disponibilidad se operacionaliza mediante dos dimensiones: la latencia de procesamiento, medida en milisegundos, y la tasa de error en la persistencia, medida como porcentaje de transacciones fallidas. El tamaño del efecto se interpreta con los criterios de Cohen (1988).

== 2.3 Hipótesis

Una cola de tareas asíncrona produce un efecto significativo en la disponibilidad de datos de la plataforma Reservalia ($p < .05$).

== 2.4 Operacionalización de Variables

La matriz de operacionalización se presenta en formato apaisado para facilitar su lectura.

#page(flipped: true, margin: (top: 1.8cm, bottom: 1.8cm, left: 2.0cm, right: 1.8cm))[
  #set text(size: 8.5pt)
#tabla_apa(
  numero: 1,
  titulo: "Matriz de Operacionalización de Variables",
  nota: "Elaboración propia.",
  columnas: (1.6fr, 1.6fr, 2fr, 1.6fr, 1fr),
  alineacion: (left, left, left, left, left),
  cabeceras: ("Variable", "Dimensión", "Indicador", "Instrumento", "Escala"),
  filas: (
    ("Cola de tareas asíncrona (independiente)", "Modularidad interna", "Módulos con interfaz definida", "Lista de cotejo", "Nominal",),
    ("Disponibilidad de datos (dependiente)", "Latencia de procesamiento", "Tiempo de respuesta promedio (ms)", "Script de telemetría", "Razón",),
    ("Disponibilidad de datos (dependiente)", "Latencia de procesamiento", "Percentil 99 bajo ráfaga (ms)", "Script de telemetría", "Razón",),
    ("Disponibilidad de datos (dependiente)", "Tasa de error en la persistencia", "Porcentaje de transacciones fallidas", "Bitácora de auditoría", "Razón",),
  )
)
]
