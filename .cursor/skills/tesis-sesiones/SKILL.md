---
name: tesis-sesiones
description: >-
  Mapa de las sesiones del Seminario de Tesis III (1 a 7 y 9 a 14; no hay 8) de Tu Diario
  Huánuco. Dice, por sesión, qué pide la clase, qué cuaderno la respalda y qué parte de la
  tesis (PDT, Capítulo IV, Capítulo V, conclusiones, anexos) se corrige con ella. Úsala para
  corregir o revisar la tesis "según la sesión X", para saber qué sesión respalda una
  sección, o para revisar un capítulo contra las sesiones que lo alimentan.
---

# Tesis por sesiones

Las cifras (n, códigos, fechas, pruebas) viven solo en `.cursor/skills/tesis-cuadernos-excel/REGLAS.md`. Léelo primero y no copies sus números aquí ni en la tesis sin cotejarlos. Las clases traen el ejemplo de la municipalidad (GE/GC, n = 25 o 41, seis semanas): no es esta tesis.

## Cómo corregir

1. Identifica la sección a corregir y busca abajo su sesión.
2. Lee la sesión en [SESIONES.md](SESIONES.md) (producto, rúbrica, conceptos, errores típicos). Para el detalle, el texto completo está en `clases/<sesion>/*.md`.
3. Contrasta el texto con el cuaderno `instrumentos/sesion-NN/` (cifras) y con `REGLAS.md` (reglas).
4. Edita el Markdown (`redaccion/capitulos/`, `pdt/markdown/`). Si tocas el PDT, corrige también el Word de `pdt/fuente/`.
5. Cierra con `python .cursor/skills/tesis-cuadernos-excel/verificar.py` y anota el avance en `revision/inconsistencias-cuadernos.md`.

## Sesión → qué respalda

| Sesión | Tema | Cuaderno | Se corrige en |
|---|---|---|---|
| 1 | Formatos éticos y administrativos | `instrumentos/sesion-01` | PDT 3.7 Aspectos éticos; anexos 6.3, 6.4, 6.6 |
| 2 | Pretest estandarizado | `instrumentos/sesion-02` | PDT 3.5 Técnicas e instrumentos; procedimiento del pretest |
| 3 | Línea base | `instrumentos/sesion-03` | Cap. IV 4.1.1 y 4.1.2 (muestra y pretest) |
| 4 | Despliegue de la solución | `instrumentos/sesion-04` | PDT 3.3 Diseño; descripción de X |
| 5 | Implementación (dosis) | `instrumentos/sesion-05` | Descripción de X (7 días, ≥ 3 sesiones); fidelidad |
| 6 | Monitoreo, fidelidad, incidencias | `instrumentos/sesion-06` | Fidelidad, incidencias; Cap. V 5.3 Limitaciones |
| 7 | Cierre y postest | `instrumentos/sesion-07` | Cap. IV 4.1.3 (postest), retiros y pérdida muestral |
| 9 | Consolidación y calidad de datos | `instrumentos/sesion-09` | Base única; trazabilidad de todo el Cap. IV |
| 10 | Descriptivos | `instrumentos/sesion-10` | Cap. IV 4.1.4 (por objetivo). Sin «significativo» |
| 11 | Supuestos y elección de prueba | `instrumentos/sesion-11` | PDT 3.6.2–3.6.3; Cap. IV 4.2.1–4.2.3 |
| 12 | Contrastación | `instrumentos/sesion-12` | Cap. IV 4.2.4–4.2.6: H₀, H₁, α, p, IC 95 %, efecto, decisión |
| 13 | Discusión | `instrumentos/sesion-13` (Word) | `redaccion/capitulos/capitulo-5-discusion.md` |
| 14 | Conclusiones y cierre | `instrumentos/` no tiene Excel; Word en `clases/sesion-14-conclusiones` | Conclusiones, recomendaciones, resumen, abstract, introducción, referencias, anexos |

No hay sesión 8: la consolidación es la 9.

## Qué revisar según la sesión

- **1–2:** consentimientos y libro de códigos fuera del repo (llevan nombres). Nada de DNI ni celular. Instrumentos iguales en pretest y postest.
- **3, 7, 9:** los mismos códigos y los mismos pares en los tres cuadernos y en el Cap. IV.
- **4–6:** el ejemplo de seis semanas no aplica. Una sola fuente de dosis (ver filas 1–3 de `revision/inconsistencias-cuadernos.md`).
- **10:** solo describe. Las tablas del Cap. IV 4.1 deben coincidir con el cuaderno (±0.01).
- **11–12:** diseño de grupo único. Sin Levene, t independiente, U de Mann-Whitney, chi-cuadrado ni Fisher. La prueba no se elige por el valor p. Para juicio estadístico usa el agente `criterio-estadistico`.
- **13:** solo antecedentes y teorías del Cap. II. Verbos «se observó», «se asocia», «respalda»; nunca «demostró» ni «se acepta».
- **14:** una conclusión por objetivo, con la cifra del Cap. IV. Cada recomendación con origen y plazo.

## Límites

- `SESIONES.md` resume el texto de las clases; no trae las rúbricas con descriptores completos (están en los PDF, Word y Excel).

- Los datos son simulados del seminario; no presentarlos como campo.
- No autocalificar rúbricas del docente.
- Pendientes ya conocidos: `revision/inconsistencias-cuadernos.md`.
