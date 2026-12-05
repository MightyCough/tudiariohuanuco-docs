---
name: apa7pub
description: >
  APA 7 / UDH academic publishing CLI. Converts Markdown (or Typst) chapters into DOCX, PDF and
  optionally Google Docs. Use when the user wants to export, format, audit or sync an academic
  paper, thesis or report in APA 7.
---

# apa7pub

> En este proyecto, el lanzador está en `.tools/apa7pub/apa7pub.sh` (Linux/macOS) o `.tools\apa7pub\apa7pub.cmd` (Windows).

Run without installing: `<repo>/apa7pub.sh` (Linux/macOS) or `<repo>\\apa7pub.cmd` (Windows). The launcher uses `uv` if present, else creates a local `.venv` with plain Python 3.9+ and installs `python-docx` (needs internet once). Do NOT `pip install` into the system Python (PEP 668); use `pipx install <repo>` or a venv if a global `apa7pub` is wanted. Below, `apa7pub` means whichever of these the user has.

## Workflow
1. In the project folder run `apa7pub init --profile udh_informe --source main.md` (creates `apa7pub.json`), or copy a full sample with `apa7pub init --example informe-md --dir mi-informe`.
2. Edit `sourceFiles` (ordered list of chapter files).
3. `apa7pub build --target docx --dry-run` to inspect blocks, tables and figures.
4. `apa7pub build --target docx` builds and audits the DOCX. `--target pdf` for Markdown needs LibreOffice (`soffice`); for `.typ` needs `typst`.
5. `apa7pub audit --file x.docx` audits any DOCX.

## apa7pub.json
| Key | Meaning |
|---|---|
| `profile` | `apa7_strict`, `udh_tesis` or `udh_informe` |
| `source` / `sourceFiles` | single file, or ordered list (relative to the json). `.md` or `.typ` |
| `renumberTablesSequentially` | renumber "Tabla N" across all chapters |
| `outputs.docx` / `outputs.pdf` | output file names |
| `outputs.gdocs` | optional Google Docs sync (see below) |
| `overrides` | any profile style key, e.g. `fontFamily`, `fontSizePt`, `lineSpacing`, `marginLeftCm`, `paragraphAlignment` (`START`/`JUSTIFIED`), `includeToc` |

Profiles: `apa7_strict` (TNR 12, double spacing, 2.54 cm), `udh_tesis` (Liberation Serif, 1.5, left margin 3 cm, justified), `udh_informe` (TNR 12, double).

## Markdown syntax supported
`#`-`####` headings, `- ` bullets, `1. ` lists, `**bold**`, `*italic*`, inline `$LaTeX$`, block equation `$$...$$` (one line), figures `![Caption](path.png){width=11cm}` (path relative to the .md; optional `*Nota.* ...` line right after), pipe tables. PDF from Markdown goes through LibreOffice (not Typst; Windows: `winget install TheDocumentFoundation.LibreOffice`, else Word > Save as PDF). Under a `## Referencias` heading each paragraph/list item becomes an APA reference (hanging indent, no bullets, auto-sorted alphabetically); write one entry per paragraph with `*italic*` titles. APA table:
```
**Tabla 1**

*Titulo de la tabla*

| A | B |
|---|---|
| 1 | 2 |

*Nota.* Texto de la nota.
```

## Google Docs (optional, never required)
`gdocs` is only built when asked explicitly (`--target gdocs`); `--target all` = docx + pdf. Secrets never go in `apa7pub.json`. Set `outputs.gdocs.auth.mode`:
- `oauth` (default): one-time `apa7pub gdocs-login --client-secret-file client_secret.json` (user's own Google Cloud "Desktop app" client, Docs + Drive APIs enabled). Saves a refresh token at `auth.tokenFile` (`~/.apa7pub/gdocs_token.json`, mode 0600).
- `env`: environment variables `APA7PUB_GDOCS_ACCESS_TOKEN`, or `APA7PUB_GDOCS_CLIENT_ID` + `_CLIENT_SECRET` + `_REFRESH_TOKEN`.
- `antigravity`: read-only use of an Antigravity token store, `auth.tokenStorePath` required.

Other keys: `documentId` (empty creates a doc and saves its id), `replaceFromHeading` (rewrite only from that heading), `shareImagesPublicly` (default false; images need a public Drive link, so they are skipped unless true).

## Typst (only for `.typ` sources)
Markdown users do not need it. Install: Windows `winget install Typst.Typst`, macOS `brew install typst`, Linux `cargo install typst-cli` or the release binary. Check `typst --version`.

## Several documents in one folder (e.g. final report + thesis proposal)
Only the file named by the used JSON is built. A `proyecto_main.typ` (or a proposal chapter list) without its own JSON is NOT processed. Create one JSON per document (`apa7pub.json`, `apa7pub_proyecto.json`) with distinct `outputs`, and run `apa7pub build --config <json>`.

## Markdown conventions
Tables: `**Tabla 4.1**` (also `1`, `A.1`) then `*Title*`, pipe table (`:---:` aligns), then `*Nota: ...*` or `*Nota.* ...`. Figures: `![Figura 4.1. Title](path.png){width=11cm}` optionally followed by `*Figura 4.1.* text`. Not supported in Markdown: landscape pages, cover page, automatic indexes (use Typst).

## Examples (each has an `output/` folder with the generated files)
`apa7pub init --example informe-md|tesis-md|tesis-typ --dir <folder>`. `tesis-md` and `tesis-typ` are full theses (fictitious data) with informe + proyecto configs; copy their structure when the user asks for a thesis.

## Rules for agents
- Never print, commit or write tokens or client secrets; never put them in the json or in chat.
- Paths in `apa7pub.json` must be relative and inside the project; absolute paths or `../` are rejected.
- Run `--dry-run` first; fix the source, not the generated DOCX.
- Do not run `gdocs` or `gdocs-login` without the user's explicit request.
