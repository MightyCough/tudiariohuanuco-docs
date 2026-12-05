// caratula.typ - Portada oficial de tesis de la Universidad de Huánuco

#import "metadata.typ": *

#set page(
  paper: "a4",
  margin: (top: 2.5cm, bottom: 2.5cm, left: 3cm, right: 2.5cm),
  header: none,
  footer: none
)

#align(center)[
  // Encabezado institucional
  #text(size: 16pt, weight: "bold", font: "Liberation Serif")[#universidad] \
  #v(0.4em)
  #text(size: 14pt, weight: "bold", font: "Liberation Serif")[#facultad] \
  #v(0.3em)
  #text(size: 12pt, weight: "bold", font: "Liberation Serif")[#programa] \

  #v(1.2cm)

  // Escudo institucional
  #image(logo_path, width: 3.8cm)

  #v(1.2cm)

  // Título de la tesis en mayúsculas negrita
  #text(size: 14pt, weight: "bold", font: "Liberation Serif")[
    #upper(titulo)
  ]

  #v(1.5cm)

  // Modalidad y grado a optar
  #text(size: 12pt, weight: "bold", font: "Liberation Serif")[PROYECTO DE TESIS] \
  #v(0.3em)
  #text(size: 12pt, style: "italic", font: "Liberation Serif")[#grado]

  #v(1.5cm)

  // Autor
  #text(size: 11pt, font: "Liberation Serif")[AUTOR:] \
  #v(0.2em)
  #text(size: 12pt, weight: "bold", font: "Liberation Serif")[#upper(autor)]

  #v(0.8cm)

  // Asesor
  #text(size: 11pt, font: "Liberation Serif")[ASESOR:] \
  #v(0.2em)
  #text(size: 12pt, weight: "bold", font: "Liberation Serif")[#upper(asesor)]

  #v(1fr)

  // Pie de página con lugar y año
  #text(size: 12pt, weight: "bold", font: "Liberation Serif")[
    #upper(ciudad) --- #upper(pais) \
    #anio
  ]
]

#pagebreak()
