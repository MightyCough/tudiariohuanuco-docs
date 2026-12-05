"""Arma instrumentos/sesion-13/Instrumentos Sesion 13 - TDH.docx: copia de los instrumentos de la clase llenada con la tesis. Uso: python analisis/armar_sesion13.py ."""
import copy
import sys
from pathlib import Path

import docx

R = Path(sys.argv[1])
SRC = R / "clases/sesion-13-discusion/Instrumentos Sesion 13.docx"
OUT = R / "instrumentos/sesion-13/Instrumentos Sesion 13 - TDH.docx"
d = docx.Document(SRC)
T = d.tables


def setc(cell, text, italic=None):
    ps = cell.paragraphs
    for p in ps[1:]:
        p._p.getparent().remove(p._p)
    p = ps[0]
    if p.runs:
        p.runs[0].text = text
        for r in p.runs[1:]:
            r.text = ""
        run = p.runs[0]
    else:
        run = p.add_run(text)
    if italic is not None:
        run.italic = italic


# Datos de la tesis
for i, v in enumerate(["Trujillo Avila Marcel Alexander Javier",
                       "Influencia de una aplicación multiplataforma de búsqueda semántica conversacional en la experiencia "
                       "de lectores de Tu Diario Huánuco, 2026",
                       "Preexperimental de un solo grupo con pretest y postest (GU: O1 — X — O2); n = 108, 105 pares. "
                       "Base v1.0-simulada del seminario, uso autorizado por la docente.",
                       "[PENDIENTE]", "21/11/2026"]):
    setc(T[0].rows[i].cells[1], v)

# Instrumento 2: una matriz por objetivo
M = {
    "OE1": (["OE1: determinar la influencia de la aplicación en la usabilidad percibida. HE1: H0 MeD = 0; H1 MeD ≠ 0.",
             "SUS (0–100): mediana 55 → 75; media 56.33 → 76.52; SUS ≥ 68: 16.2 % → 77.1 %. Wilcoxon: Z = 8.69, p < .001; "
             "HL = 20.00, IC 95 % [17.50; 22.50]. Se rechaza H0.",
             "r = .85, grande. De uno de cada seis a más de tres de cada cuatro lectores con usabilidad aceptable (umbral 68, "
             "fijado a priori en el PDT)."],
            [("Kaushik y Jones (2023), Irlanda, internacional", "Intrasujeto en laboratorio; 25 participantes; búsqueda convencional vs. conversacional",
              "Facilidad de uso 5.96 vs. 4.04 (p < .001); 92 % prefirió la conversacional", "C",
              "Misma dirección; también el mismo grupo evalúa ambos sistemas, como en el pretest–postest", "Facilidad de uso percibida (Davis, 1989)"),
             ("Espinosa-Luna et al. (2023), Trujillo, nacional", "Preexperimental; 41 estudiantes; chatbot con GPT-3.5; CUQ",
              "Media 73.4 frente al umbral de 68 (p = .002)", "C",
              "Ambos superan el umbral de 68; aquí la media del postest es 76.52", "SUS y umbral de aceptabilidad (Brooke, 1996)"),
             ("Herrera Santa Cruz (2026), Ayacucho, nacional", "Preexperimental O1 X O2; 220 estudiantes; cuestionario ISO/IEC 25010",
              "Diferencias en todas las dimensiones, incluida la usabilidad (p < .001; r ≥ .68)", "C",
              "Mismo diseño y misma clase de efecto (grande)", "Calidad en uso, ISO/IEC 25010; TAM"),
             ("Ren et al. (2023), internacional", "Familia de 3 experimentos cruzados; 132 estudiantes; SUS adaptado; chatbot vs. herramienta web",
              "Mayor satisfacción con el chatbot, no significativa (p = .0714)", "D",
              "La herramienta reemplazada ya era cómoda; aquí se reemplaza un buscador por palabras clave exactas",
              "Facilidad de uso percibida relativa a la alternativa (Davis, 1989)")],
            ("Espinosa-Luna et al. (2023): mismo tipo de asistente (modelo de lenguaje), mismo diseño preexperimental y mismo umbral de 68 puntos.",
             "Ren et al. (2023) no halló una mejora significativa con un SUS adaptado. Explicación más plausible: comparaba el chatbot con una herramienta ya bien valorada; el buscador del portal actual partía de una usabilidad baja (mediana 55).")),
    "OE2": (["OE2: determinar la influencia de la aplicación en el tiempo de búsqueda. HE2: H0 μD = 0; H1 μD ≠ 0.",
             "Tiempo por noticia: 209.94 → 83.87 s (−60.1 %); clics 22.30 → 11.32. t relacionada: t(104) = −29.96, p < .001; "
             "IC 95 % [−134.42; −117.73]. Se rechaza H0.",
             "dz = −2.92, grande (inusual; base simulada). Unos dos minutos menos por noticia buscada. Sin cambio mínimo relevante declarado a priori."],
            [("Spatharioti et al. (2025), EE. UU., internacional", "Experimento aleatorizado de grupos independientes; 90 participantes; buscador tradicional vs. basado en LLM",
              "Tiempo 3.4 → 1.6 min (−53 %, p < .001); menos consultas (p = .02)", "C",
              "Igual dirección y magnitud cercana (−53 % vs. −60 %); advierte exceso de confianza en respuestas erróneas", "Recuperación semántica, RAG (Gao et al., 2024)"),
             ("Ren et al. (2023), internacional", "Cruzado intrasujeto; 132 estudiantes; chatbot vs. herramienta web",
              "Con la herramienta web tardaron 1 min 8 s más (p < .05)", "C",
              "Misma dirección; la interacción conversacional ahorra pasos de navegación", "Interacción en lenguaje natural"),
             ("Medina Tixe (2026), Huánuco, local", "Preexperimental; 60 estudiantes UDH; cuestionario Likert; plataforma web",
              "Respuestas favorables sobre tiempos operativos: 10 % → 95 %", "CP",
              "Misma dirección, pero mide la percepción del tiempo, no el tiempo cronometrado", "Acceso a la información en aplicaciones web"),
             ("Huerta Justo y Nolasco Ponce (2026), Huánuco, local", "Preexperimental O1 X O2; 200 clientes; web con chatbot de IA",
              "Eficiencia de los procesos administrativos sin diferencia significativa (p = .116)", "D",
              "Allí la eficiencia era un proceso de la empresa; aquí una tarea de búsqueda que el asistente resuelve directamente", "RAG frente a búsqueda por palabras clave (§2.2.4)")],
            ("Spatharioti et al. (2025): compara un buscador tradicional con uno basado en un modelo de lenguaje y mide el tiempo de tarea, como esta tesis.",
             "Huerta Justo y Nolasco Ponce (2026), en Huánuco, no hallaron cambio en eficiencia. Explicación más plausible: midieron eficiencia de procesos administrativos por cuestionario, no el tiempo cronometrado de una búsqueda.")),
    "OE3": (["OE3: determinar la influencia de la aplicación en la satisfacción. HE3: H0 μD = 0; H1 μD ≠ 0.",
             "Satisfacción (TAM, 8–40): 22.00 → 32.28 (+46.7 %); nivel alto 11.4 % → 69.5 %. t relacionada: t(104) = 19.54, p < .001; "
             "IC 95 % [9.23; 11.32]. Se rechaza H0.",
             "dz = 1.91, grande. El lector típico pasó del nivel medio al alto; subieron la satisfacción general y la intención de reutilización."],
            [("Spatharioti et al. (2025), EE. UU., internacional", "Aleatorizado; 90 participantes",
              "Valoración de la experiencia 4.41 vs. 3.10 sobre 5 (p < .001)", "C", "Misma dirección; búsqueda conversacional mejor valorada", "Utilidad percibida (Davis, 1989)"),
             ("Kaushik y Jones (2023), Irlanda, internacional", "Intrasujeto; 25 participantes",
              "Satisfacción general 5.92 vs. 4.16 (p < .001)", "C", "Misma dirección y diseño de medidas repetidas", "TAM: utilidad y facilidad de uso"),
             ("Tapia Hoyos (2025), San Martín, nacional", "Preexperimental; 135 estudiantes; cuestionario (α = .854)",
              "Atención buena en el 59 % en el postest; t pareada p < .001", "C", "Mismo diseño y misma prueba", "Satisfacción con el servicio"),
             ("Huerta Justo y Nolasco Ponce (2026), Huánuco, local", "Preexperimental O1 X O2; 200 clientes",
              "Satisfacción del cliente p = .003", "C", "Mismo diseño, misma ciudad, web con asistente de IA", "TAM"),
             ("Ren et al. (2023), internacional", "Cruzado; 132 estudiantes",
              "Mayor satisfacción no significativa (p = .0714)", "D", "Comparación con una herramienta ya bien valorada", "Utilidad percibida relativa")],
            ("Huerta Justo y Nolasco Ponce (2026): mismo diseño, misma ciudad y la misma tecnología (web con asistente de IA).",
             "Ren et al. (2023): satisfacción no significativa. Explicación más plausible: alternativa bien valorada y versión adaptada del instrumento.")),
    "OG": (["OG: determinar la influencia de la aplicación en la experiencia de lectores. HG: se rechaza H0 si se rechazan las tres H0 específicas (PDT §3.6.4).",
            "Tres de tres H0 específicas rechazadas (p < .001 en las tres); se mantiene con Bonferroni (α/3 = .017). Se rechaza H0 general.",
            "Los tres efectos son grandes y en la dirección favorable; superan los de casi todos los antecedentes, por la base simulada."],
           [("Herrera Santa Cruz (2026), Ayacucho, nacional", "Preexperimental O1 X O2; 220 estudiantes; chatbot de IA",
             "Todas las dimensiones con p < .001 y r ≥ .68", "C", "Mismo diseño, efectos grandes en todas las dimensiones", "Calidad en uso, ISO/IEC 25010"),
            ("Joaquin Perez (2026), UDH, local", "Preexperimental; 50 clientes por conveniencia; Likert",
             "Mejora en la atención (Wilcoxon Z = −6.158, p < .001)", "C", "Mismo diseño, misma universidad y Wilcoxon", "Experiencia de usuario (ISO 9241-210)"),
            ("Arapa Mejia et al. (2024), nacional", "Preexperimental; 53 estudiantes por conveniencia; Wilcoxon",
             "Adaptabilidad global p < .001; dimensión institucional no (p = .124)", "CP",
             "No todas las dimensiones responden igual a un asistente conversacional", "Constructo multidimensional"),
            ("Huerta Justo y Nolasco Ponce (2026), Huánuco, local", "Preexperimental O1 X O2; 200 clientes",
             "Satisfacción y retención sí; eficiencia no (p = .116)", "CP", "Mejora parcial del constructo; aquí cambiaron las tres dimensiones", "Experiencia como percepciones y respuestas")],
           ("Herrera Santa Cruz (2026): mismo diseño preexperimental, chatbot con IA y varias dimensiones evaluadas a la vez.",
            "Arapa Mejia et al. (2024) y Huerta Justo y Nolasco Ponce (2026) muestran mejoras parciales; aquí las tres dimensiones cambiaron, lo que se atribuye en parte a la base simulada.")),
}


def llenar(t7, t8, t9, datos):
    cab, ants, (comp, div) = datos
    for i, v in enumerate(cab):
        setc(t7.rows[i].cells[1], v)
    t8._tbl.remove(t8.rows[1]._tr)  # fila de ejemplo ficticio
    for i, fila in enumerate(t8.rows[1:]):
        vals = ants[i] if i < len(ants) else ("",) * 6
        for j, v in enumerate(vals, start=1):
            setc(fila.cells[j], v, italic=False)
    setc(t9.rows[1].cells[0], comp)
    setc(t9.rows[1].cells[1], div)


t7, t8, t9 = T[7], T[8], T[9]
plantilla = [copy.deepcopy(x._tbl) for x in (t7, t8, t9)]
nota = t8._tbl.getnext()  # párrafo «* Relación: ...»
nota_xml = copy.deepcopy(nota)
titulo_ref = t7._tbl.getprevious()
ancla = t9._tbl
for obj in ("OE2", "OE3", "OG"):
    tit = copy.deepcopy(titulo_ref)
    nuevos = [tit, copy.deepcopy(plantilla[0]), copy.deepcopy(plantilla[1]), copy.deepcopy(nota_xml), copy.deepcopy(plantilla[2])]
    for el in nuevos:
        ancla.addnext(el)
        ancla = el
    tp = docx.text.paragraph.Paragraph(tit, t7._parent)
    for r in tp.runs[1:]:
        r.text = ""
    if tp.runs:
        tp.runs[0].text = f"Matriz del {obj}"
        tp.runs[0].bold = True
    else:
        tp.add_run(f"Matriz del {obj}")
    tb = [docx.table.Table(e, t7._parent) for e in (nuevos[1], nuevos[2], nuevos[4])]
    llenar(*tb, M[obj])
# título de la primera matriz
tp = docx.text.paragraph.Paragraph(titulo_ref, t7._parent)
print("párrafo antes de la primera matriz:", repr(tp.text[:80]))
if tp.text.strip() == "" or tp.text.startswith("Matriz"):
    (tp.runs[0] if tp.runs else tp.add_run("")).text = "Matriz del OE1"
else:
    t7._tbl.addprevious(copy.deepcopy(tit))
    r0 = docx.text.paragraph.Paragraph(t7._tbl.getprevious(), t7._parent).runs[0]
    r0.text, r0.bold = "Matriz del OE1", True
llenar(t7, t8, t9, M["OE1"])

# Instrumento 3: solo la cabecera (lo llena el par)
setc(T[10].rows[0].cells[1], "Trujillo Avila Marcel Alexander Javier")
setc(T[10].rows[1].cells[1], "[PENDIENTE: compañero asignado en clase]")
setc(T[10].rows[2].cells[1], "OE1 — usabilidad percibida (apartado 5.1.1), versión 1 del 21/11/2026")

# Instrumento 4: portafolio
P = [("Sí", "", "Anexo C de este documento; Capítulo IV, Tabla 4.11"),
     ("Sí", "", "Instrumento 2: matrices del OE1, OE2, OE3 y OG, con 4 o 5 antecedentes del Capítulo II cada una"),
     ("Sí", "", "redaccion/capitulos/capitulo-5-discusion.md (v1)"),
     ("", "No", "Pendiente: la llena el par evaluador en clase"),
     ("", "No", "Pendiente: después de la coevaluación"),
     ("Sí", "", "5.3 y 5.4 en v1; dos puntos [PENDIENTE]: adherencia (S5 vs. S7) y pruebas ISO/IEC 25010"),
     ("Sí", "", "Registro de versiones, abajo"),
     ("Sí", "", "Nota al inicio del Capítulo V: borrador con apoyo de Claude (Anthropic), revisado por el tesista")]
for fila, (si, no, obs) in zip(T[16].rows[1:], P):
    for c, v in zip(fila.cells[1:], (si, no, obs)):
        setc(c, v)
for c, v in zip(T[17].rows[1].cells, ["v1", "21/11/2026", "Primer borrador de 5.1 a 5.4, a partir de la matriz de contraste",
                                       "Taller de redacción, sesión 13", "Borrador"]):
    setc(c, v)

# Anexo C: tablero de hallazgos
TB = [("Usabilidad (SUS): mediana 55 → 75; SUS ≥ 68: 16.2 % → 77.1 %", "Wilcoxon", "Z = 8.69, p < .001", "r = .85, grande", "Se rechaza H0"),
      ("Tiempo por noticia: 209.94 → 83.87 s (−60.1 %); clics 22.30 → 11.32", "t relacionada", "t(104) = −29.96, p < .001", "dz = −2.92, grande", "Se rechaza H0"),
      ("Satisfacción (TAM): 22.00 → 32.28 (+46.7 %); nivel alto 11.4 % → 69.5 %", "t relacionada", "t(104) = 19.54, p < .001", "dz = 1.91, grande", "Se rechaza H0"),
      ("No aplica: la tesis tiene tres objetivos específicos. Los clics complementan el OE2.", "t relacionada", "t(104) = −19.66, p < .001", "dz = −1.92, grande", "No decide la HE2"),
      ("Experiencia de lectores: las tres dimensiones cambian en la dirección esperada", "Regla PDT §3.6.4", "3 de 3 H0 rechazadas; Bonferroni se mantiene", "Los tres grandes", "Se rechaza H0")]
for fila, vals in zip(T[21].rows[1:], TB):
    for c, v in zip(fila.cells[1:], vals):
        setc(c, v)
setc(T[22].rows[1].cells[0], "Tras siete días de uso de la aplicación, los lectores encontraron las noticias en unos dos minutos menos y "
     "valoraron mejor su usabilidad y su satisfacción; el cambio se asocia con la aplicación, sin demostrar causalidad por el diseño "
     "preexperimental y la base simulada.")

OUT.parent.mkdir(exist_ok=True)
d.save(OUT)
print("ok", OUT)
