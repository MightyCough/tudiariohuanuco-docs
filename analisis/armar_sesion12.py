"""Arma instrumentos/sesion-12/Sesion 12.xlsx: el laboratorio de la sesión 12 de la docente, llenado con los 105 pares
de la tesis (base de la sesión 11). Uso, desde la raíz del repo: python analisis/armar_sesion12.py ."""
import sys
from pathlib import Path

import numpy as np
import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation
from scipy import stats

REPO = Path(sys.argv[1])
OUT = REPO / "instrumentos/sesion-12/Sesion 12.xlsx"

# --- datos: base de la sesión 11 (ya cruzada con la 10 por verificar.py)
ws11 = openpyxl.load_workbook(REPO / "instrumentos/sesion-11/Sesion 11.xlsx")["1_Base_v1"]
base = [r[:9] for r in ws11.iter_rows(min_row=5, values_only=True) if r[0] and str(r[0]).startswith("GU-TDH")]
assert len(base) == 105
N = len(base)
FIN = N + 1  # última fila de datos en 1_Base_v1
arr = np.array([r[1:] for r in base], dtype=float)
D = {"SUS": arr[:, 1] - arr[:, 0], "TAM": arr[:, 3] - arr[:, 2], "TIEMPO": arr[:, 5] - arr[:, 4], "CLICS": arr[:, 7] - arr[:, 6]}

# valores de «software» (SciPy, igual que analisis/capitulo4.py)
d = D["SUS"]
w = stats.wilcoxon(d, zero_method="wilcox", correction=False, method="approx")
pares = (d[:, None] + d[None, :]) / 2
walsh = np.sort(pares[np.triu_indices(N)])
hl = float(np.median(walsh))
nz = d[d != 0]
n0 = len(nz)
_, cuenta = np.unique(np.abs(nz), return_counts=True)
var = n0 * (n0 + 1) * (2 * n0 + 1) / 24 - (cuenta**3 - cuenta).sum() / 48
c = n0 * (n0 + 1) / 4 - stats.norm.ppf(0.975) * np.sqrt(var)
k = int(np.floor(c))
hl_lo, hl_hi = float(walsh[k]), float(walsh[len(walsh) - k - 1])
pt = {v: stats.ttest_1samp(D[v], 0).pvalue for v in ("TIEMPO", "TAM", "CLICS", "SUS")}

# --- estilos de la plantilla de la docente
AZ, GR, CE, AM = "022061", "F2F2F2", "DDEBF7", "FFFF00"
fill = lambda c: PatternFill("solid", fgColor=c)
fino = Side(style="thin", color="BFBFBF")
borde = Border(left=fino, right=fino, top=fino, bottom=fino)
wrap = Alignment(wrap_text=True, vertical="top")


def put(ws, ref, val, kind=None, fmt=None, bold=False):
    c = ws[ref]
    c.value = val
    c.alignment = wrap
    if kind == "hdr":
        c.fill, c.font, c.border = fill(AZ), Font(bold=True, color="FFFFFF"), borde
    elif kind in ("lbl", "cal", "yel"):
        c.fill, c.border = fill({"lbl": GR, "cal": CE, "yel": AM}[kind]), borde
        c.font = Font(bold=bold, color="0000FF" if kind == "yel" else None)
    elif kind == "title":
        c.font = Font(bold=True, size=13, color=AZ)
    elif kind == "note":
        c.font = Font(italic=True, size=9)
    if fmt:
        c.number_format = fmt
    return c


def widths(ws, **w):
    for col, wd in w.items():
        ws.column_dimensions[col].width = wd


def head(ws, title, sub, last):
    put(ws, "A1", title, "title")
    put(ws, "A2", sub, "note")
    ws.merge_cells(f"A1:{last}1")
    ws.merge_cells(f"A2:{last}2")
    ws.row_dimensions[2].height = 45


wb = openpyxl.Workbook()
wb.remove(wb.active)

# 0_Instrucciones -----------------------------------------------------------
ws = wb.create_sheet("0_Instrucciones")
widths(ws, A=18, B=120)
put(ws, "A1", "Laboratorio estadístico — Sesión 12: Contrastación de hipótesis y elaboración del Capítulo IV", "title")
put(ws, "A2", "Seminario de Tesis III (062110052) · UDH 2026-II · MBA Jenny Reynoso Palpa · Tesis: Tu Diario Huánuco "
    "(diseño preexperimental GU: O1 — X — O2; base v1.0-simulada de las sesiones 9 a 11, uso autorizado por la docente)", "note")
filas = [
    ("Objetivo", "Ejecutar las pruebas elegidas en la sesión 11 (hoja 6_Matriz_Seleccion), obtener p, IC 95 % y tamaño del efecto por "
     "hipótesis, decidir sobre H0 y completar la ficha de contrastación y la tabla resumen del Capítulo IV."),
    ("Leyenda", "Celdas AMARILLAS = valores de la salida del software (SciPy, analisis/capitulo4.py) o texto del tesista. "
     "Celdas CELESTES = fórmulas sobre la base (no modificar). Celdas GRISES = rótulos."),
    ("Paso 1", f"Hoja 1_Base_v1: los {N} pares de la sesión 11 (n = 108; retiros GU-TDH-015, 033 y 053 sin postest). "
     "DIF = postest − pretest. No se edita la base."),
    ("Paso 2", "Hoja 2_Hipotesis: H0, H1, α = .05 y dirección bilateral, registrados en la sesión 11 antes de contrastar. "
     "No se modifican tras ver p."),
    ("Paso 3", "Hoja 3_t_Relacionada: HE2 (tiempo) y HE3 (satisfacción, TAM) con t para muestras relacionadas; clics como "
     "indicador complementario; t sobre DIF_SUS como análisis de sensibilidad de la HE1."),
    ("Paso 4", "Hoja 4_Wilcoxon: HE1 (DIF_SUS, no normal: Lilliefors p = .027) con rangos con signo de Wilcoxon: W+, W−, Z "
     "con corrección por empates, p y r = |Z|/√N (N = 105 pares)."),
    ("Paso 5", "Hoja 5_Hipotesis_General: la HG se decide con la regla del PDT §3.6.4 (se rechaza la H0 general si se rechazan "
     "las tres H0 específicas), con control de Bonferroni (α/3). Reemplaza la hoja de t independiente del caso de clase: "
     "sin grupo de comparación, la t independiente, Welch, Levene y la U de Mann-Whitney no aplican."),
    ("Paso 6", "Hoja 6_Ficha_Contrastacion: los cinco elementos por hipótesis (planteamiento, estadístico y p, IC, efecto, "
     "decisión e interpretación)."),
    ("Paso 7", "Hoja 7_Tabla_4_11: tabla resumen APA 7 que va al Capítulo IV. Hoja 8_Lista_Cotejo: autoevaluación de 10 "
     "criterios con su evidencia."),
    ("Regla del curso", "Las fórmulas son de verificación didáctica. El Capítulo IV reporta la salida del software, que debe "
     "coincidir con estas hojas (±.01)."),
    ("Fórmulas clave", "t relacionada: t = M(DIF) / (DE/√n); IC = M ± t(0.975; n−1)·EE; dz = M/DE; g = dz·(1 − 3/(4n − 5)). "
     "Wilcoxon: Z = (W+ − n(n+1)/4) / √(n(n+1)(2n+1)/24 − Σ(t³ − t)/48); n = diferencias distintas de 0; r = |Z|/√N, con N = 105 pares."),
    ("Datos", "Base v1.0-simulada del seminario (sesiones 3, 7, 9, 10 y 11). No es medición de campo."),
    ("Fuentes", "Cohen (1988); Lakens (2013) Front. Psychol. 4:863; Field (2018); Wasserstein y Lazar (2016); APA (2020); "
     "Reglamento de Grados y Títulos UDH 2025."),
]
for i, (a, b) in enumerate(filas, start=4):
    put(ws, f"A{i}", a, "lbl", bold=True)
    put(ws, f"B{i}", b)
put(ws, "A18", "Amarillo = salida o texto", "yel", bold=True)
put(ws, "A19", "Celeste = fórmula", "cal", bold=True)

# 1_Base_v1 -----------------------------------------------------------------
ws = wb.create_sheet("1_Base_v1")
cols = ["CODIGO", "SUS_PRE", "SUS_POST", "TAM_PRE", "TAM_POST", "TIEMPO_PRE", "TIEMPO_POST", "CLICS_PRE", "CLICS_POST",
        "DIF_SUS", "DIF_TAM", "DIF_TIEMPO", "DIF_CLICS"]
for j, h in enumerate(cols):
    put(ws, f"{chr(65 + j)}1", h, "hdr")
for i, r in enumerate(base, start=2):
    for j, v in enumerate(r):
        ws.cell(i, j + 1, v)
    for col, (post, pre) in zip("JKLM", [("C", "B"), ("E", "D"), ("G", "F"), ("I", "H")]):
        put(ws, f"{col}{i}", f"={post}{i}-{pre}{i}", "cal", "0.00")
ws.freeze_panes = "B2"
widths(ws, A=13, **{c: 12 for c in "BCDEFGHIJKLM"})

# 2_Hipotesis ---------------------------------------------------------------
ws = wb.create_sheet("2_Hipotesis")
head(ws, "Hipótesis estadísticas registradas en la ficha de la sesión 11 — apartado 4.2.1",
     "Registro a priori: no se modifica después de ejecutar las pruebas. H0 contiene la igualdad; contraste bilateral; α = .05. "
     "La dirección esperada solo orienta la lectura del signo.", "H")
for j, h in enumerate(["Hipótesis", "Comparación", "Variable analizada (n)", "H0 (nula)", "H1 (alterna)", "Dirección", "α",
                       "Prueba seleccionada (sesión 11, 6_Matriz_Seleccion)"]):
    put(ws, f"{chr(65 + j)}4", h, "hdr")
rel = "Mismos lectores, pretest vs. postest (relacionadas)"
H = [
    ("HE1 (OE1): usabilidad percibida (SUS)", rel, f"DIF_SUS ({N})", "MeD = 0 (la mediana de las diferencias es cero)",
     "MeD ≠ 0; dirección esperada: aumento", "Rangos con signo de Wilcoxon (Lilliefors p = .027: no normal) + t relacionada "
     "como sensibilidad"),
    ("HE2 (OE2): tiempo de búsqueda (s)", rel, f"DIF_TIEMPO ({N})", "μD = 0", "μD ≠ 0; dirección esperada: disminución",
     "t de Student para muestras relacionadas (Lilliefors p = .841)"),
    ("HE3 (OE3): satisfacción (TAM, 8–40)", rel, f"DIF_TAM ({N})", "μD = 0", "μD ≠ 0; dirección esperada: aumento",
     "t de Student para muestras relacionadas (Lilliefors p = .230)"),
    ("Complementaria: clics (indicador del tiempo)", rel, f"DIF_CLICS ({N})", "μD = 0",
     "μD ≠ 0; dirección esperada: disminución", "t de Student para muestras relacionadas (Lilliefors p = .221); no decide la HE2"),
    ("HG (OG): experiencia de lectores", "Integración de HE1, HE2 y HE3", "SUS, tiempo y TAM",
     "No se rechaza al menos una de las tres H0 específicas", "Se rechazan las tres H0 específicas",
     "Regla del PDT §3.6.4 (control: Bonferroni α/3 = .017)"),
]
for i, row in enumerate(H, start=5):
    put(ws, f"A{i}", row[0], "lbl", bold=True)
    for col, v in zip("BCDE", row[1:5]):
        put(ws, f"{col}{i}", v, "yel")
    put(ws, f"F{i}", "Bilateral", "yel")
    put(ws, f"G{i}", 0.05, "yel", "0.00")
    put(ws, f"H{i}", row[5], "yel")
put(ws, "A11", "Nota. La decisión se escribe «se rechaza H0» o «no se rechaza H0», nunca «se acepta H0». Pruebas del caso de "
    "clase que no aplican a este diseño (sin grupo de comparación): t independiente, Welch, Levene y U de Mann-Whitney.", "note")
ws.merge_cells("A11:H11")
widths(ws, A=26, B=24, C=16, D=28, E=28, F=11, G=6, H=34)

# 3_t_Relacionada -----------------------------------------------------------
ws = wb.create_sheet("3_t_Relacionada")
head(ws, "Prueba t para muestras relacionadas — HE2, HE3, complementaria (clics) y sensibilidad de la HE1",
     "Columnas C–N con fórmulas sobre 1_Base_v1. La columna O trae el p de la salida del software (SciPy); debe coincidir con "
     "la columna I. p bilateral; IC 95 % de la media de las diferencias; g de Hedges corrige el sesgo de dz.", "P")
for j, h in enumerate(["Hipótesis / variable", "Unidad", "n", "M (DIF)", "DE (DIF)", "EE", "t", "gl", "p (fórmula)",
                       "IC 95 % inf.", "IC 95 % sup.", "dz", "g Hedges", "Magnitud (Cohen)", "p software", "Decisión (α = .05)"]):
    put(ws, f"{chr(65 + j)}4", h, "hdr")
T = [("HE2 — DIF tiempo de búsqueda", "segundos", "L", "TIEMPO"), ("HE3 — DIF satisfacción (TAM)", "puntos 8–40", "K", "TAM"),
     ("Complementaria — DIF clics", "clics", "M", "CLICS"), ("HE1 sensibilidad — t sobre DIF_SUS", "puntos 0–100", "J", "SUS")]
for i, (lab, uni, col, var) in enumerate(T, start=5):
    rg = f"'1_Base_v1'!{col}2:{col}{FIN}"
    put(ws, f"A{i}", lab, "lbl", bold=True)
    put(ws, f"B{i}", uni, "lbl")
    for c_, f_, fmt in [("C", f"=COUNT({rg})", "0"), ("D", f"=AVERAGE({rg})", "0.00"), ("E", f"=STDEV({rg})", "0.00"),
                        ("F", f"=E{i}/SQRT(C{i})", "0.000"), ("G", f"=D{i}/F{i}", "0.00"), ("H", f"=C{i}-1", "0"),
                        ("I", f"=TDIST(ABS(G{i}),H{i},2)", "0.000"), ("J", f"=D{i}-TINV(0.05,H{i})*F{i}", "0.00"),
                        ("K", f"=D{i}+TINV(0.05,H{i})*F{i}", "0.00"), ("L", f"=D{i}/E{i}", "0.00"),
                        ("M", f"=L{i}*(1-3/(4*C{i}-5))", "0.00"),
                        ("N", f'=IF(ABS(M{i})>=0.8,"Grande",IF(ABS(M{i})>=0.5,"Mediano",IF(ABS(M{i})>=0.2,"Pequeño","Trivial")))', None),
                        ("P", f'=IF(I{i}<0.05,"Se rechaza H0","No se rechaza H0")', None)]:
        put(ws, f"{c_}{i}", f_, "cal", fmt)
    put(ws, f"O{i}", float(pt[var]), "yel", "0.0E+00")
put(ws, "A10", "Verificación esperada (analisis/salidas/capitulo4.txt): HE2 t(104) = −29.96, IC 95 % [−134.42; −117.73], "
    "dz = −2.92; HE3 t(104) = 19.54, IC 95 % [9.23; 11.32], dz = 1.91; clics t(104) = −19.66, dz = −1.92; sensibilidad HE1 "
    "t(104) = 16.85, dz = 1.64. Reporte APA: t(104) = −29.96, p < .001, IC 95 % [−134.42; −117.73], dz = −2.92. "
    "Atípicos genuinos de DIF_SUS (−15.0, 57.5 y 62.5) se conservan: la t sobre la misma DIF confirma la decisión de Wilcoxon.", "note")
ws.merge_cells("A10:P10")
ws.row_dimensions[10].height = 55
widths(ws, A=34, B=12, C=6, D=10, E=10, F=9, G=9, H=6, I=11, J=11, K=11, L=8, M=9, N=12, O=11, P=17)

# 4_Wilcoxon ----------------------------------------------------------------
ws = wb.create_sheet("4_Wilcoxon")
L = 4 + N  # última fila
head(ws, f"Prueba de rangos con signo de Wilcoxon — HE1: DIF_SUS (n = {N}, no normal)",
     "Se excluyen las diferencias = 0; se ordenan |DIF| con rangos promedio; W+ = suma de rangos de DIF > 0; W− = suma de rangos "
     "de DIF < 0. Z por aproximación normal con corrección por empates (columna G: t² − 1 por caso, cuya suma es Σ(t³ − t)). "
     "El p exacto, el estimador de Hodges-Lehmann y su IC 95 % vienen de la salida del software (celdas amarillas).", "J")
for j, h in enumerate(["Código", "DIF_SUS", "|DIF|", "Rango prom.", "Rango si DIF > 0", "Rango si DIF < 0", "Empates (t² − 1)"]):
    put(ws, f"{chr(65 + j)}4", h, "hdr")
for i in range(5, L + 1):
    b = i - 3
    put(ws, f"A{i}", f"='1_Base_v1'!A{b}", "lbl")
    put(ws, f"B{i}", f"='1_Base_v1'!J{b}", "cal", "0.00")
    put(ws, f"C{i}", f'=IF(B{i}=0,"",ABS(B{i}))', "cal", "0.00")
    put(ws, f"D{i}", f'=IF(C{i}="","",COUNTIF($C$5:$C${L},"<"&C{i})+(COUNTIF($C$5:$C${L},C{i})+1)/2)', "cal", "0.0")
    put(ws, f"E{i}", f"=IF(B{i}>0,D{i},0)", "cal", "0.0")
    put(ws, f"F{i}", f"=IF(B{i}<0,D{i},0)", "cal", "0.0")
    put(ws, f"G{i}", f'=IF(C{i}="",0,COUNTIF($C$5:$C${L},C{i})^2-1)', "cal", "0")
R = [("n (DIF ≠ 0)", f"=COUNT(C5:C{L})", "0"), ("W+ (suma rangos positivos)", f"=SUM(E5:E{L})", "0.0"),
     ("W− (suma rangos negativos)", f"=SUM(F5:F{L})", "0.0"), ("Media de W bajo H0 = n(n+1)/4", "=I5*(I5+1)/4", "0.0"),
     ("DE de W sin corrección = √(n(n+1)(2n+1)/24)", "=SQRT(I5*(I5+1)*(2*I5+1)/24)", "0.00"),
     ("Corrección por empates Σ(t³ − t)/48", f"=SUM(G5:G{L})/48", "0.00"),
     ("DE de W con corrección", "=SQRT(I5*(I5+1)*(2*I5+1)/24-I10)", "0.00"),
     ("Z (con corrección por empates)", "=(I6-I8)/I11", "0.00"),
     ("p bilateral (aprox. normal)", "=2*(1-NORMSDIST(ABS(I12)))", "0.0E+00"),
     ("r = |Z|/√N (N = pares)", f"=ABS(I12)/SQRT(COUNT(B5:B{L}))", "0.00"),
     ("Magnitud (Cohen: .10 / .30 / .50)", '=IF(I14>=0.5,"Grande",IF(I14>=0.3,"Mediano",IF(I14>=0.1,"Pequeño","Trivial")))', None),
     ("Mediana de DIF (puntos)", f"=MEDIAN(B5:B{L})", "0.00"), ("Media de DIF (puntos)", f"=AVERAGE(B5:B{L})", "0.00"),
     ("Decisión (α = .05)", '=IF(I13<0.05,"Se rechaza H0","No se rechaza H0")', None)]
for i, (lab, f_, fmt) in enumerate(R, start=5):
    put(ws, f"H{i}", lab, "lbl")
    put(ws, f"I{i}", f_, "cal", fmt)
SW = [("p software (SciPy, aprox. normal)", float(w.pvalue), "0.0E+00"),
      ("Hodges-Lehmann: estimador (software)", hl, "0.00"), ("IC 95 % HL — inferior (software)", hl_lo, "0.00"),
      ("IC 95 % HL — superior (software)", hl_hi, "0.00"), ("Estadístico W reportado (W− = mínimo)", float(w.statistic), "0.0")]
for i, (lab, v, fmt) in enumerate(SW, start=20):
    put(ws, f"H{i}", lab, "lbl")
    put(ws, f"I{i}", v, "yel", fmt)
put(ws, f"A{L + 2}", "Verificación esperada: n = 103 (dos pares sin cambio), W+ = 5316, W− = 40, Z = 8.69, p < .001, r = .85 "
    "(grande; N = 105 pares, como en el Capítulo IV); HL = 20.00, IC 95 % [17.50; 22.50].", "note")
ws.merge_cells(f"A{L + 2}:J{L + 2}")
ws.freeze_panes = "A5"
widths(ws, A=13, B=10, C=9, D=11, E=13, F=13, G=13, H=40, I=13)

# 5_Hipotesis_General -------------------------------------------------------
ws = wb.create_sheet("5_Hipotesis_General")
head(ws, "Hipótesis general — regla del PDT §3.6.4 (reemplaza la t independiente del caso de clase)",
     "Diseño de un solo grupo: no hay GE vs. GC, así que no hay t independiente, Welch, Levene ni U de Mann-Whitney. La H0 general "
     "se rechaza si se rechazan las tres H0 específicas. Bonferroni (α/3) es un control de robustez, no la regla.", "F")
for j, h in enumerate(["Hipótesis específica", "Prueba", "p (fórmula)", "¿p < .05?", "¿p < α/3?", "Decisión"]):
    put(ws, f"{chr(65 + j)}4", h, "hdr")
G = [("HE1 — usabilidad (SUS)", "Wilcoxon", "='4_Wilcoxon'!I13"), ("HE2 — tiempo de búsqueda", "t relacionada", "='3_t_Relacionada'!I5"),
     ("HE3 — satisfacción (TAM)", "t relacionada", "='3_t_Relacionada'!I6")]
for i, (lab, pr, f_) in enumerate(G, start=5):
    put(ws, f"A{i}", lab, "lbl", bold=True)
    put(ws, f"B{i}", pr, "lbl")
    put(ws, f"C{i}", f_, "cal", "0.0E+00")
    put(ws, f"D{i}", f'=IF(C{i}<0.05,"Sí","No")', "cal")
    put(ws, f"E{i}", f'=IF(C{i}<$B$10,"Sí","No")', "cal")
    put(ws, f"F{i}", f'=IF(C{i}<0.05,"Se rechaza H0","No se rechaza H0")', "cal")
for i, (lab, f_, fmt) in enumerate([("α", 0.05, "0.00"), ("α/3 (Bonferroni)", "=B9/3", "0.0000"),
                                     ("H0 específicas rechazadas (de 3)", '=COUNTIF(D5:D7,"Sí")', "0"),
                                     ("Rechazadas con Bonferroni (de 3)", '=COUNTIF(E5:E7,"Sí")', "0"),
                                     ("Decisión sobre la HG", '=IF(B11=3,"Se rechaza H0","No se rechaza H0")', None),
                                     ("¿La decisión se mantiene con Bonferroni?", '=IF((B12=3)=(B11=3),"Sí","No")', None)], start=9):
    put(ws, f"A{i}", lab, "lbl", bold=True)
    put(ws, f"B{i}", f_, "cal", fmt)
widths(ws, A=36, B=18, C=12, D=10, E=10, F=17)

# 6_Ficha_Contrastacion -----------------------------------------------------
ws = wb.create_sheet("6_Ficha_Contrastacion")
head(ws, "Ficha de contrastación de hipótesis — apartado 4.2.4 (instrumento de evaluación de la sesión 12)",
     "Un bloque por hipótesis con los cinco elementos: planteamiento, estadístico y p, IC 95 %, tamaño del efecto, decisión e "
     "interpretación. Las celdas celestes se enlazan con las hojas 2 a 5; las amarillas son texto del tesista.", "F")
for j, h in enumerate(["Elemento", "HE1 — Usabilidad (SUS)", "HE2 — Tiempo de búsqueda", "HE3 — Satisfacción (TAM)",
                       "Complementaria — Clics", "HG — Experiencia de lectores"]):
    put(ws, f"{chr(65 + j)}4", h, "hdr")
lab = ["Objetivo al que responde", "H0", "H1", "α / dirección", "Prueba aplicada", "n", "Estadístico (fórmula)", "p (fórmula)",
       "p (software)", "IC 95 % inferior", "IC 95 % superior", "¿El IC incluye el valor nulo (0)?", "Tamaño del efecto",
       "Magnitud (Cohen)", "Decisión estadística (α = .05)", "Análisis de sensibilidad", "Interpretación estadística",
       "Interpretación práctica (relevancia)", "Conclusión contextualizada (responde al objetivo)"]
for i, t in enumerate(lab, start=5):
    put(ws, f"A{i}", t, "lbl", bold=True)
tr = "'3_t_Relacionada'!"
hip = {"B": 5, "C": 6, "D": 7, "E": 8, "F": 9}
for col, r in hip.items():
    put(ws, f"{col}5", {"B": "OE1", "C": "OE2", "D": "OE3", "E": "OE2 (complemento)", "F": "OG"}[col], "lbl")
    put(ws, f"{col}6", f"='2_Hipotesis'!D{r}", "cal")
    put(ws, f"{col}7", f"='2_Hipotesis'!E{r}", "cal")
    put(ws, f"{col}8", "0.05 / bilateral", "lbl")
    put(ws, f"{col}9", f"='2_Hipotesis'!H{r}", "cal")
for col, row in (("C", 5), ("D", 6), ("E", 7)):
    put(ws, f"{col}10", f"={tr}C{row}", "cal", "0")
    put(ws, f"{col}11", f'="t("&{tr}H{row}&") = "&TEXT({tr}G{row},"0.00")', "cal")
    put(ws, f"{col}12", f"={tr}I{row}", "cal", "0.0E+00")
    put(ws, f"{col}13", f"={tr}O{row}", "cal", "0.0E+00")
    put(ws, f"{col}14", f"={tr}J{row}", "cal", "0.00")
    put(ws, f"{col}15", f"={tr}K{row}", "cal", "0.00")
    put(ws, f"{col}17", f'="dz = "&TEXT({tr}L{row},"0.00")&"; g = "&TEXT({tr}M{row},"0.00")', "cal")
    put(ws, f"{col}18", f"={tr}N{row}", "cal")
    put(ws, f"{col}19", f"={tr}P{row}", "cal")
    put(ws, f"{col}20", "No requerido (DIF normal, sin atípicos)", "lbl")
wx = "'4_Wilcoxon'!"
put(ws, "B10", f"={wx}I5", "cal", "0")
put(ws, "B11", f'="Z = "&TEXT({wx}I12,"0.00")&"; W+ = "&TEXT({wx}I6,"0")&", W− = "&TEXT({wx}I7,"0")', "cal")
put(ws, "B12", f"={wx}I13", "cal", "0.0E+00")
put(ws, "B13", f"={wx}I20", "cal", "0.0E+00")
put(ws, "B14", f"={wx}I22", "cal", "0.00")
put(ws, "B15", f"={wx}I23", "cal", "0.00")
put(ws, "B17", f'="r = "&TEXT({wx}I14,"0.00")&"; HL = "&TEXT({wx}I21,"0.00")', "cal")
put(ws, "B18", f"={wx}I15", "cal")
put(ws, "B19", f"={wx}I18", "cal")
put(ws, "B20", f'="t sobre DIF_SUS (atípicos −15.0, 57.5 y 62.5 conservados): t("&{tr}H8&") = "&TEXT({tr}G8,"0.00")&", p "&IF({tr}I8<0.001,"< .001","= "&TEXT({tr}I8,"0.000"))&", dz = "&TEXT({tr}L8,"0.00")', "cal")
for col in "BCDE":
    put(ws, f"{col}16", f'=IF(OR({col}14="",{col}15=""),"Pendiente",IF(AND({col}14<=0,{col}15>=0),"Sí","No"))', "cal")
hg = "'5_Hipotesis_General'!"
put(ws, "F10", "105 pares; 3 contrastes", "lbl")
put(ws, "F11", f'={hg}B11&" de 3 H0 específicas rechazadas"', "cal")
put(ws, "F12", "No aplica (regla de decisión)", "lbl")
put(ws, "F13", "No aplica", "lbl")
put(ws, "F14", "—", "lbl")
put(ws, "F15", "—", "lbl")
put(ws, "F16", "Ningún IC de HE1–HE3 incluye el 0", "lbl")
put(ws, "F17", "Ver HE1–HE3 (los tres grandes)", "lbl")
put(ws, "F18", "—", "lbl")
put(ws, "F19", f"={hg}B13", "cal")
put(ws, "F20", f'="Bonferroni α/3: "&{hg}B12&" de 3 rechazadas; ¿se mantiene? "&{hg}B14', "cal")
txt = {
    "B": ("Se rechaza H0 (Wilcoxon: Z = 8.69, p < .001). La mediana de las diferencias es positiva (20.00 puntos): la usabilidad "
          "percibida cambió entre el pretest y el postest, en la dirección esperada.",
          "r = .85 (efecto grande). La mediana del SUS pasó de 55.00 a 75.00, de debajo a encima del umbral de aceptabilidad de 68 "
          "declarado en el PDT; los lectores con SUS ≥ 68 pasaron de 16.2 % a 77.1 %.",
          "Hay evidencia de que el uso de la aplicación durante siete días se asocia con una mayor usabilidad percibida (OE1). Por el "
          "diseño preexperimental no se afirma causalidad."),
    "C": ("Se rechaza H0 (t(104) = −29.96, p < .001; IC 95 % [−134.42; −117.73]). El tiempo de búsqueda cambió entre el pretest "
          "y el postest, en la dirección esperada (disminución).",
          "dz = −2.92 (grande). El tiempo medio pasó de 209.94 a 83.87 s (−60.1 %): unos dos minutos menos por noticia. El PDT no "
          "fijó un cambio mínimo relevante para el tiempo; la relevancia se argumenta con la magnitud y la escala.",
          "Hay evidencia de que el uso de la aplicación se asocia con una reducción del tiempo de búsqueda de noticias (OE2), sin "
          "afirmar causalidad."),
    "D": ("Se rechaza H0 (t(104) = 19.54, p < .001; IC 95 % [9.23; 11.32]). La satisfacción cambió entre el pretest y el postest, "
          "en la dirección esperada (aumento).",
          "dz = 1.91 (grande). El TAM medio pasó de 22.00 a 32.28 puntos (+46.7 %); el lector típico pasó del nivel medio al alto. "
          "Sin cambio mínimo relevante declarado a priori.",
          "Hay evidencia de que el uso de la aplicación se asocia con una mayor satisfacción de los lectores (OE3), sin afirmar "
          "causalidad."),
    "E": ("t(104) = −19.66, p < .001; IC 95 % [−12.08; −9.86]. Indicador complementario: no decide la HE2.",
          "dz = −1.92 (grande). Los clics medios pasaron de 22.30 a 11.32 (−49.2 %), coherente con la reducción del tiempo.",
          "Refuerza la lectura de la HE2: con la aplicación se llega a la noticia con menos pasos."),
    "F": ("Se rechazaron las tres H0 específicas (p < .001 en las tres). Por la regla del PDT §3.6.4, se rechaza la H0 general.",
          "Los tres efectos son grandes y en la dirección favorable; la decisión se mantiene con Bonferroni (α/3 = .017). Tamaños "
          "como dz = 2.92 son inusuales y reflejan la base simulada del seminario: no se extrapolan.",
          "La experiencia de lectores difirió entre el portal actual y la aplicación multiplataforma de búsqueda semántica "
          "conversacional (OG). El cambio se asocia al uso de la aplicación; no se descartan novedad, repetición de la medición "
          "ni eventos externos (PDT §1.5)."),
}
for col, (a, b, c_) in txt.items():
    for row, v in zip((21, 22, 23), (a, b, c_)):
        put(ws, f"{col}{row}", v, "yel")
for r_ in (21, 22, 23):
    ws.row_dimensions[r_].height = 120
put(ws, "A25", "Regla de redacción: «se rechaza / no se rechaza H0» (nunca «se acepta»); p con tres decimales o p < .001; en "
    "diseño preexperimental el efecto se asocia a la intervención. Un resultado no significativo también se reporta.", "note")
ws.merge_cells("A25:F25")
for i, t in enumerate(["Fecha de registro", "Tesista (firma)", "Asesor / docente (V.º B.º)"], start=27):
    put(ws, f"A{i}", t, "lbl", bold=True)
    put(ws, f"B{i}", "[PENDIENTE]", "yel")
widths(ws, A=28, B=34, C=34, D=34, E=30, F=34)

# 7_Tabla_4_11 --------------------------------------------------------------
ws = wb.create_sheet("7_Tabla_4_11")
head(ws, "Tabla 4.11 — Resumen de la contrastación de hipótesis (APA 7, Capítulo IV)",
     "Se llena desde la ficha. En el Capítulo IV de la tesis es la Tabla 4.11 (en el caso de clase era la 4.8). Al pegar en Word: "
     "número en negrita, título en cursiva encima, tres líneas horizontales y nota debajo.", "H")
put(ws, "A4", "Tabla 4.11", bold=True)
put(ws, "A5", f"Resumen de la contrastación de hipótesis (α = .05, bilateral; n = {N} pares)")
ws["A5"].font = Font(italic=True)
for j, h in enumerate(["Hipótesis", "Prueba", "Estadístico", "p", "IC 95 %", "Efecto", "Magnitud", "Decisión"]):
    put(ws, f"{chr(65 + j)}6", h, "hdr")
fi = "'6_Ficha_Contrastacion'!"
for i, col in enumerate("BCDE", start=7):
    put(ws, f"A{i}", f"={fi}{col}4")
    put(ws, f"B{i}", {"B": "Wilcoxon", "C": "t relacionada", "D": "t relacionada", "E": "t relacionada"}[col])
    put(ws, f"C{i}", f"={fi}{col}11")
    put(ws, f"D{i}", f'=IF({fi}{col}12<0.001,"< .001",TEXT({fi}{col}12,"0.000"))')
    put(ws, f"E{i}", f'=IF(OR({fi}{col}14="",{fi}{col}15=""),"[pendiente]","["&TEXT({fi}{col}14,"0.00")&"; "&TEXT({fi}{col}15,"0.00")&"]")')
    put(ws, f"F{i}", f"={fi}{col}17")
    put(ws, f"G{i}", f"={fi}{col}18")
    put(ws, f"H{i}", f"={fi}{col}19" if col != "E" else "No decide la HE2")
put(ws, "A11", f"={fi}F4")
put(ws, "B11", "Regla de las tres HE (PDT §3.6.4)")
put(ws, "C11", f"={fi}F11")
for col in "DEFG":
    put(ws, f"{col}11", "—")
put(ws, "H11", f"={fi}F19")
put(ws, "A13", "Nota. DIF = postest − pretest. HE1: rangos con signo de Wilcoxon, Z con corrección por empates, IC de Hodges-Lehmann "
    "(software); HE2, HE3 y clics: t para muestras relacionadas, IC de la media de la diferencia. Clics: indicador complementario "
    "del tiempo. HG: regla del PDT §3.6.4; robustez con Bonferroni (α/3 = .017). Base v1.0-simulada del seminario.", "note")
ws.merge_cells("A13:H13")
ws.row_dimensions[13].height = 60
widths(ws, A=28, B=30, C=26, D=8, E=20, F=24, G=11, H=17)

# 8_Lista_Cotejo ------------------------------------------------------------
ws = wb.create_sheet("8_Lista_Cotejo")
put(ws, "A1", "Lista de cotejo estadístico — autoevaluación y revisión entre pares (sesión 12)", "title")
ws.merge_cells("A1:D1")
for j, h in enumerate(["N.º", "Criterio", "Cumple (Sí/No)", "Evidencia (hoja, tabla o salida)"]):
    put(ws, f"{chr(65 + j)}3", h, "hdr")
crit = [
    ("H0 y H1 en parámetros, α = .05 y dirección declarados a priori; coinciden con la ficha de la sesión 11.",
     "2_Hipotesis; Sesion 11.xlsx, hoja 2_Hipotesis"),
    ("La prueba ejecutada es la seleccionada en la sesión 11 (coherente con diseño, muestras y supuestos); no se cambió tras ver p.",
     "Sesion 11.xlsx, 6_Matriz_Seleccion; 2_Hipotesis columna H"),
    ("Supuestos verificados ANTES de contrastar (normalidad de la diferencia con K-S Lilliefors, n = 105; Levene no aplica).",
     "Sesion 11.xlsx, 3_Normalidad; Capítulo IV, Tabla 4.5"),
    ("Estadístico reportado con gl o n (t(104), Z, W) y p con tres decimales o p < .001 (nunca «p = .000»).",
     "3_t_Relacionada; 4_Wilcoxon; 7_Tabla_4_11"),
    ("IC 95 % reportado para cada hipótesis, con el método indicado (t o Hodges-Lehmann).", "6_Ficha_Contrastacion filas 14–15"),
    ("Tamaño del efecto adecuado a la prueba (dz/g o r) calculado e interpretado con los umbrales de Cohen.",
     "6_Ficha_Contrastacion filas 17–18"),
    ("Decisión formulada como «se rechaza / no se rechaza H0» y traducida al objetivo correspondiente.",
     "6_Ficha_Contrastacion filas 19 y 23"),
    ("Significancia estadística y relevancia práctica diferenciadas; cambio mínimo relevante definido a priori.",
     "6_Ficha_Contrastacion fila 22. Solo el SUS tiene umbral a priori (68); tiempo y TAM no lo tienen en el PDT."),
    ("Análisis de sensibilidad ante atípicos genuinos reportado; resultados adversos informados con honestidad.",
     "3_t_Relacionada fila 8 (t sobre DIF_SUS); 5_Hipotesis_General (Bonferroni)"),
    ("Valores del Capítulo IV coincidentes con la salida del software y con las hojas 3 a 5 (±0.01); tabla resumen en APA 7.",
     "analisis/salidas/capitulo4.txt; redaccion/capitulos/capitulo-4-resultados.md, Tabla 4.11"),
]
for i, (cr, ev) in enumerate(crit, start=4):
    put(ws, f"A{i}", i - 3, "lbl")
    put(ws, f"B{i}", cr, "lbl")
    put(ws, f"C{i}", None, "yel")
    put(ws, f"D{i}", ev, "yel")
dv = DataValidation(type="list", formula1='"Sí,No"', allow_blank=True)
ws.add_data_validation(dv)
dv.add("C4:C13")
put(ws, "B15", "Total de criterios cumplidos", "lbl")
put(ws, "C15", '=COUNTIF(C4:C13,"Sí")', "cal")
put(ws, "B16", "Resultado", "lbl")
put(ws, "C16", '=IF(C15>=9,"Listo para revisión entre pares",IF(C15>=7,"Corregir observaciones","Rehacer con asesoría"))', "cal")
put(ws, "A18", "Criterio de la sesión: 9–10 cumplidos → listo para revisión entre pares y sustentación parcial; 7–8 → corregir "
    "antes de entregar; ≤ 6 → asesoría personalizada obligatoria. La columna «Cumple» la marca el tesista o el par revisor.", "note")
ws.merge_cells("A18:D18")
widths(ws, A=6, B=80, C=16, D=55)

for s in wb:
    s.sheet_view.showGridLines = False if s.title != "1_Base_v1" else True
wb.calculation.fullCalcOnLoad = True
OUT.parent.mkdir(exist_ok=True)
wb.save(OUT)
print("ok", OUT, "HL", hl, hl_lo, hl_hi, "W", w.statistic, "p", w.pvalue, "n0", n0)
