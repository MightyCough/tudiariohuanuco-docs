# Ejemplo: tesis completa en Markdown (mockup)

Datos 100 % ficticios. Un archivo `.md` por capitulo, listados en `sourceFiles`.

    apa7pub build --config apa7pub.json --target all            # informe final -> output/tesis_apa7.*
    apa7pub build --config apa7pub_proyecto.json --target all   # proyecto de tesis -> output/proyecto_apa7.*

Convenciones soportadas: `**Tabla 4.1**` + linea `*Titulo*`, tabla con `:---:`, `*Nota: ...*` o `*Nota.* ...`; figura `![Figura 4.1. Titulo](../figuras/x.png){width=11cm}` con linea opcional `*Figura 4.1.* ...`; ecuaciones `$$...$$`; seccion `# Referencias` (sangria francesa y orden alfabetico automaticos).
Cada documento (informe, proyecto) necesita su propio JSON. El PDF requiere LibreOffice (o Word: Guardar como PDF).
