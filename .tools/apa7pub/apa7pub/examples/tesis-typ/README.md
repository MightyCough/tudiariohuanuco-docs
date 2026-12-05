# Ejemplo: tesis completa en Typst (mockup)

Datos 100 % ficticios. Estructura: `metadata.typ` (datos), `estilos.typ` (funciones `tabla_apa` y `figura_apa`), `caratula.typ`, `preliminares.typ`, `capitulos/`, `referencias.typ`, `anexos.typ`.

Dos documentos en la misma carpeta, cada uno con su JSON:

    apa7pub build --config apa7pub.json --target all            # informe final -> output/tesis_apa7.*
    apa7pub build --config apa7pub_proyecto.json --target all   # proyecto de tesis -> output/proyecto_apa7.*

Un archivo `proyecto_main.typ` sin su propio JSON NO se procesa: apa7pub solo construye lo que apunta `source` del JSON usado.
Requiere `typst`.
