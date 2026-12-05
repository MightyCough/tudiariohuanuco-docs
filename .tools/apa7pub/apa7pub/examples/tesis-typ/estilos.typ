// estilos.typ - Estilos y formatos académicos según APA 7.ª edición y directrices UDH

#let colores = (
  primario: rgb("#000000"),
  secundario: rgb("#1a1a1a"),
  texto: rgb("#000000"),
  linea_tabla: rgb("#000000"),
  gris_suave: rgb("#f5f5f5"),
  borde_suave: rgb("#cccccc")
)

#let aplicar_estilos(body) = {
  // Configuración de página institucional UDH (3cm encuadernación izquierda, 2.54cm otros márgenes)
  set page(
    paper: "a4",
    margin: (top: 2.54cm, bottom: 2.54cm, left: 3cm, right: 2.54cm),
    header: context {
      let page_num = counter(page).get().first()
      // Ocultar número en páginas iniciales o carátula
      if page_num > 1 {
        align(right)[
          #text(size: 10pt, font: "Liberation Serif", fill: colores.primario)[#page_num]
        ]
      }
    },
    footer: none
  )

  // Tipografía formal según APA 7 (Liberation Serif / Times New Roman, 12pt)
  set text(
    font: "Liberation Serif",
    size: 12pt,
    fill: colores.texto,
    lang: "es",
    region: "PE",
    hyphenate: false
  )

  // Párrafos con sangría de primera línea APA 7 (1.27 cm / 0.5 in) e interlineado académico
  set par(
    justify: false,
    leading: 0.9em,
    first-line-indent: 1.27cm
  )

  // Jerarquía formal de títulos según APA 7ma Edición
  show heading: it => {
    set text(font: "Liberation Serif", fill: colores.primario)
    if it.level == 1 {
      // Nivel 1: Centrado, Negrita, Caso de Título
      pagebreak(weak: true)
      v(1.5em)
      align(center)[
        #text(size: 14pt, weight: "bold")[#it.body]
      ]
      v(1.0em)
    } else if it.level == 2 {
      // Nivel 2: Alineado a la izquierda, Negrita
      v(1.2em)
      align(left)[
        #text(size: 12.5pt, weight: "bold")[#it.body]
      ]
      v(0.6em)
    } else if it.level == 3 {
      // Nivel 3: Alineado a la izquierda, Negrita Cursiva
      v(1.0em)
      align(left)[
        #text(size: 12pt, weight: "bold", style: "italic")[#it.body]
      ]
      v(0.5em)
    } else if it.level == 4 {
      // Nivel 4: Con sangría 1.27cm, Negrita, finaliza con punto
      v(0.8em)
      h(1.27cm)
      text(size: 12pt, weight: "bold")[#it.body.]
      h(0.5em)
    } else {
      // Nivel 5: Con sangría 1.27cm, Negrita Cursiva, finaliza con punto
      v(0.8em)
      h(1.27cm)
      text(size: 12pt, weight: "bold", style: "italic")[#it.body.]
      h(0.5em)
    }
  }

  // Configuración de Tablas y Figuras en formato APA 7
  show figure.where(kind: table): set figure.caption(position: top)
  show figure.where(kind: image): set figure.caption(position: top)
  show figure.caption: it => [
    #align(left)[
      #text(weight: "bold", size: 10.5pt)[#it.supplement #context it.counter.display(it.numbering)] \
      #text(style: "italic", size: 10.5pt)[#it.body]
    ]
  ]

  body
}

// Función para tablas en formato APA 7.ª edición (Solo líneas horizontales superior, cabecera e inferior; sin líneas verticales)
#let tabla_apa(
  numero: 1,
  titulo: "Título de la Tabla",
  nota: "Elaboración propia.",
  columnas: (),
  alineacion: (),
  cabeceras: (),
  filas: ()
) = [
  #v(0.8em)
  #figure(
    caption: titulo,
    kind: table,
    supplement: [Tabla],
    numbering: _ => str(numero),
    [
      #table(
        columns: columnas,
        align: alineacion,
        stroke: none,
        table.hline(stroke: 1.2pt),
        table.header(
          ..cabeceras.map(c => text(weight: "bold", size: 9.5pt)[#c])
        ),
        table.hline(stroke: 0.8pt),
        ..filas.map(f => f.map(celda => text(size: 9pt)[#celda])).flatten(),
        table.hline(stroke: 1.2pt)
      )
      #v(0.3em)
      #align(left)[
        #text(size: 9pt, style: "italic")[Nota.] #text(size: 9pt)[ #nota]
      ]
    ]
  )
  #v(1em)
]

// Función para figuras en formato APA 7.ª edición (Título en negrita y cursiva, imagen, y nota al pie)
#let figura_apa(
  numero: 1,
  titulo: "Título de la Figura",
  contenido: none,
  nota: "Elaboración propia con base en los datos de la investigación."
) = [
  #v(0.8em)
  #figure(
    caption: titulo,
    kind: image,
    supplement: [Figura],
    numbering: _ => str(numero),
    [
      #align(center)[#contenido]
      #v(0.3em)
      #align(left)[
        #text(size: 9pt, style: "italic")[Nota.] #text(size: 9pt)[ #nota]
      ]
    ]
  )
  #v(1em)
]
