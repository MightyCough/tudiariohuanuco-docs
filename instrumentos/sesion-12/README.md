# Sesión 12 — Contrastación de hipótesis

`Sesion 12.xlsx` es el laboratorio de la docente (`Lab_Sesion_12_Contrastacion_Estudiante.xlsx`) rearmado con los 105 pares de la tesis. Lo genera `python analisis/armar_sesion12.py .` desde la base de la sesión 11. Si cambia la base, se vuelve a correr; no se edita a mano.

Hojas:

- `1_Base_v1`: los 105 pares de la sesión 11 y sus DIF (postest − pretest).
- `2_Hipotesis`: HE1 SUS (Wilcoxon), HE2 tiempo y HE3 TAM (t relacionada), clics como complemento y HG.
- `3_t_Relacionada`, `4_Wilcoxon`: el cálculo con fórmulas. Las celdas amarillas traen la salida de SciPy: p, Hodges-Lehmann y su IC.
- `5_Hipotesis_General`: reemplaza la t independiente del caso de clase. La HG se decide con la regla del PDT §3.6.4, con Bonferroni como control.
- `6_Ficha_Contrastacion`, `7_Tabla_4_11`: los cinco elementos por hipótesis y la tabla resumen del Capítulo IV.
- `8_Lista_Cotejo`: evidencias listas; la columna «Cumple» la marca el tesista o el par revisor.

Las cifras coinciden con `analisis/salidas/capitulo4.txt` y con el Capítulo IV. Las firmas y la fecha de la ficha siguen pendientes. Son datos simulados del seminario.
