# apa7pub

Markdown (o Typst) a DOCX, PDF y Google Docs con formato APA 7 / UDH. Google Docs es opcional.

## Empezar desde cero
Solo necesitas **Python 3.9 o superior**. `uv` es opcional.

**1. Instalar Python (si no lo tienes)**
- Windows: `winget install Python.Python.3.12` (o https://www.python.org/downloads/, marcando "Add python.exe to PATH"). Cerrar y reabrir la terminal.
- macOS: `brew install python`. Linux: ya viene instalado (en Arch: `sudo pacman -S python`).
- Verificar: `python --version` (Windows) o `python3 --version`.

**2. Descomprimir el ZIP** y abrir una terminal dentro de la carpeta `apa7pub`.

**3. Ejecutar con el lanzador** (no hay que instalar nada a mano)

| Sistema | Comando |
|---|---|
| Windows (PowerShell o CMD) | `.\apa7pub.cmd --help` |
| Linux / macOS | `./apa7pub.sh --help` |

- La primera vez, el lanzador crea un entorno `.venv` dentro de la carpeta e instala `python-docx` (requiere internet; tarda unos segundos). Las siguientes veces arranca directo.
- Si `uv` esta instalado, lo usa en lugar del `.venv`.
- No toca el Python del sistema (por eso no falla con PEP 668 en Arch/Debian).

**4. Primer proyecto**

    .\apa7pub.cmd init --example tesis-md --dir ..\mi-tesis      (Windows)
    ./apa7pub.sh init --example tesis-md --dir ../mi-tesis        (Linux/macOS)
    cd ..\mi-tesis
    ..\apa7pub\apa7pub.cmd build --target docx

Las rutas del JSON son relativas al propio JSON: se puede ejecutar el lanzador desde cualquier carpeta pasando `--config ruta\apa7pub.json`.

**Opcional: comando global `apa7pub`**
`pipx install .` dentro de la carpeta, o `python -m venv .venv` + `.venv/bin/pip install -e .` (Windows: `.venv\\Scripts\\pip`). Evita `pip install` directo en el Python del sistema.
Los agentes IA pueden usar los mismos lanzadores (o `uv run python -m apa7pub ...`).

## Uso rapido

    ./apa7pub.sh init --example informe-md --dir mi-informe
    cd mi-informe
    ../apa7pub.sh build --target docx --dry-run
    ../apa7pub.sh build --target docx

## Skill para agentes IA
    apa7pub install-skill --agent claude   # claude | codex | gemini | agents | all
Copia `SKILL.md` a `~/.claude/skills/apa7pub`, `~/.codex/skills/apa7pub`, etc. (en Windows bajo `%USERPROFILE%`). Despues pidele al agente: "exporta mi informe a APA 7".

## Opcional
### PDF
- Desde Markdown: NO usa Typst (Typst no lee Markdown). Entregable principal: el DOCX. El PDF se convierte del DOCX con LibreOffice.
  - Windows: `winget install TheDocumentFoundation.LibreOffice` (el CLI lo encuentra en Program Files aunque no este en el PATH). Sin LibreOffice: abrir el DOCX en Word y Guardar como PDF.
  - Linux/macOS: suele venir instalado o `brew install --cask libreoffice`.
- Si el PDF es prioridad y el equipo puede usar Typst, escribir en `.typ` da PDF y DOCX directos.
- Desde Typst (`.typ`): usa `typst compile`.

### Typst (solo si usas `.typ`)
Los colegas que solo usan Markdown no lo necesitan.
- Windows: `winget install Typst.Typst`
- macOS: `brew install typst`
- Linux: `cargo install typst-cli` o binario de https://github.com/typst/typst/releases
- Verificar: `typst --version`

### Google Docs (opcional)
Solo se ejecuta con `--target gdocs`; `--target all` es docx + pdf.
1. Google Cloud Console: crear proyecto, habilitar Docs API y Drive API, crear credencial OAuth "Aplicacion de escritorio", descargar `client_secret.json`.
2. `apa7pub gdocs-login --client-secret-file client_secret.json` (guarda `~/.apa7pub/gdocs_token.json`, permisos 0600).
3. `apa7pub build --target gdocs`.

Alternativas en `outputs.gdocs.auth.mode`: `env` (variables `APA7PUB_GDOCS_*`) o `antigravity` (solo lectura de un token store existente). Los secretos nunca se guardan en `apa7pub.json`.
Las imagenes requieren enlace publico de Drive: se omiten salvo `"shareImagesPublicly": true`.

## Referencias en Markdown
Bajo un encabezado `## Referencias` (o References/Bibliografia), cada parrafo o item se formatea como entrada APA 7: sangria francesa 1.27 cm, sin vinetas y orden alfabetico automatico. Escribir una entrada por parrafo, titulos en `*cursiva*`.

## Seguridad
- Rutas en `apa7pub.json` relativas y dentro del proyecto (se rechazan absolutas y `../`).
- Tokens y `client_secret*.json` estan en `.gitignore`. No los subas.
- La cache de imagenes usa hash del contenido, sin rutas locales.

## Ejemplos
Todos con datos ficticios y su carpeta `output/` ya generada (DOCX y PDF):

| Ejemplo | Contenido |
|---|---|
| [informe-md](apa7pub/examples/informe-md) | Quickstart minimo en Markdown: 2 capitulos, tablas, figura, ecuaciones, referencias |
| [tesis-md](apa7pub/examples/tesis-md) | Tesis completa en Markdown: resumen/abstract, 5 capitulos, tablas `4.1`, figuras, ecuaciones, referencias, anexos |
| [tesis-typ](apa7pub/examples/tesis-typ) | Tesis completa en Typst: caratula, indices, capitulos, tabla apaisada, figuras, ecuaciones, referencias, anexos |

`tesis-md` y `tesis-typ` incluyen **dos documentos por carpeta**: informe final (`apa7pub.json`) y proyecto de tesis (`apa7pub_proyecto.json`).

### Varios documentos en una carpeta (informe y proyecto)
apa7pub solo construye lo que apunta el `source` / `sourceFiles` del JSON que se le pasa. Un archivo como `proyecto_main.typ` o una lista de capitulos de proyecto **no se procesa** hasta tener su propio JSON:

    apa7pub build --config apa7pub.json --target all
    apa7pub build --config apa7pub_proyecto.json --target all

Cada JSON define sus propios `outputs` (nombres distintos para no pisarse) y, si usa Google Docs, su propio `documentId`.

Copiar un ejemplo: `./apa7pub.sh init --example tesis-md --dir mi-tesis`.

## Convenciones Markdown soportadas
- Tablas: linea `**Tabla 4.1**` (o `**Tabla 1**`, `**Tabla A.1**`), linea `*Titulo*`, tabla con `:---:` para alinear, y nota `*Nota: ...*` o `*Nota.* ...`.
- Figuras: `![Figura 4.1. Titulo](ruta/figura.png){width=11cm}` y, opcional, linea `*Figura 4.1.* texto`; luego `*Nota.* ...`.
- Ecuaciones: `$$...$$` en una linea; inline `$...$`.
- Encabezado `Referencias`: sangria francesa y orden alfabetico automaticos.
- No soportado en Markdown: paginas apaisadas, portada e indices automaticos (usar Typst para eso).

## Configuracion de agentes
`./apa7pub.sh install-skill --agent all` instala la skill. Notas para contribuir: [AGENTS.md](AGENTS.md).
