#import "metadata.typ": *
#import "estilos.typ": tabla_apa

= ANEXOS

== Anexo 1: Matriz de Consistencia

#tabla_apa(
  numero: 6,
  titulo: "Matriz de Consistencia Metodológica",
  nota: "Elaboración propia.",
  columnas: (2fr, 2fr, 2fr, 2fr),
  alineacion: (left, left, left, left),
  cabeceras: ("Problema", "Objetivo", "Hipótesis", "Variables"),
  filas: (
    ("¿En qué medida una cola de tareas asíncrona produce efecto en la disponibilidad de datos de la plataforma Reservalia, Ciudad Ejemplo 2026?", "Determinar el efecto de una cola de tareas asíncrona en la disponibilidad de datos de la plataforma Reservalia, Ciudad Ejemplo 2026.", "Una cola de tareas asíncrona produce un efecto significativo en la disponibilidad de datos de la plataforma Reservalia (p < .05).", "Independiente: cola de tareas. Dependiente: disponibilidad de datos.",),
  )
)
