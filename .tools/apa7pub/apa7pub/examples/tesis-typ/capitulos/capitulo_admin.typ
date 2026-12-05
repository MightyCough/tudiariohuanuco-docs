#import "../metadata.typ": *
#import "../estilos.typ": tabla_apa, figura_apa

= CAPÍTULO IV: ASPECTOS ADMINISTRATIVOS

== 4.1 Cronograma de Actividades

#tabla_apa(
  numero: 1,
  titulo: "Cronograma de Actividades del Proyecto (Semestre 2026-II)",
  nota: "X = mes de ejecución.",
  columnas: (4fr, 1fr, 1fr, 1fr, 1fr),
  alineacion: (left, center, center, center, center),
  cabeceras: ("Actividad", "Ago", "Set", "Oct", "Nov"),
  filas: (
    ("1. Revisión de literatura", "X", "", "", "",),
    ("2. Diseño y validación de instrumentos", "X", "X", "", "",),
    ("3. Ejecución de pruebas de carga", "", "X", "X", "",),
    ("4. Análisis inferencial", "", "", "X", "X",),
    ("5. Redacción y sustentación", "", "", "", "X",),
  )
)

== 4.2 Presupuesto

#tabla_apa(
  numero: 2,
  titulo: "Presupuesto Consolidado del Proyecto",
  nota: "Montos en soles (S/).",
  columnas: (3fr, 1fr, 1.4fr, 1fr),
  alineacion: (left, center, center, center),
  cabeceras: ("Concepto", "Cantidad", "Costo unitario (S/)", "Total (S/)"),
  filas: (
    ("Servidor de pruebas (meses)", "3", "120.00", "360.00",),
    ("Impresiones y anillado", "4", "35.00", "140.00",),
    ("Movilidad y otros", "1", "200.00", "200.00",),
    ("Total", "", "", "700.00",),
  )
)

