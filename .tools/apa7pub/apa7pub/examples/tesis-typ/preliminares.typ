// preliminares.typ - Resumen, Abstract e índices
#import "metadata.typ": *
= DEDICATORIA

#v(1.5cm)
#align(right)[#block(width: 60%)[#text(style: "italic")[A mi familia, por su apoyo incondicional.]]]

= AGRADECIMIENTOS

A la Universidad Ejemplo y a los docentes del programa académico, por la formación recibida.


= RESUMEN

El objetivo fue determinar el efecto de una cola de tareas asíncrona en la disponibilidad de datos de la plataforma de reservas Reservalia (datos ficticios). La investigación fue aplicada, cuantitativa y cuasiexperimental, con una muestra censal de 5000 transacciones. La latencia media bajó de 412.6 ms a 96.8 ms y la tasa de error de 4.80 % a 0.20 % (t = 58.30, p < .001, d = 3.12). Se concluye que la cola de tareas mejora la disponibilidad de datos.

#v(1em)
#text(weight: "bold")[Palabras clave:] disponibilidad de datos, cola de tareas, latencia, tasa de error, monolito modular.

= ABSTRACT

The objective was to determine the effect of an asynchronous task queue on data availability in the Reservalia booking platform (fictitious data). The study was applied, quantitative and quasi-experimental, with a census sample of 5000 transactions. Mean latency dropped from 412.6 ms to 96.8 ms and the error rate from 4.80% to 0.20% (t = 58.30, p < .001, d = 3.12). It is concluded that the task queue improves data availability.

#v(1em)
#text(weight: "bold")[Keywords:] data availability, task queue, latency, error rate, modular monolith.

#pagebreak()

#align(center)[#text(size: 14pt, weight: "bold")[ÍNDICE DE CONTENIDOS]]
#v(1em)
#outline(title: none, depth: 3, indent: 1.5em)
#pagebreak()
#align(center)[#text(size: 14pt, weight: "bold")[ÍNDICE DE TABLAS]]
#v(1em)
#outline(title: none, target: figure.where(kind: table), indent: 1.5em)
#pagebreak()
#align(center)[#text(size: 14pt, weight: "bold")[ÍNDICE DE FIGURAS]]
#v(1em)
#outline(title: none, target: figure.where(kind: image), indent: 1.5em)
#pagebreak()
