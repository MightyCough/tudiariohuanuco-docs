#!/usr/bin/env python3
"""
apa7pub.parsers.markdown - Markdown-to-IR parser for APA 7 academic chapters.
Supports **bold**, *italic*, `code`, inline $LaTeX$ -> Unicode, bullet/ordered lists,
and APA 7 tables (**Tabla N** or *Tabla N*, *Title*, pipe table, *Nota.*).
"""

from __future__ import annotations

import re
import unicodedata
from pathlib import Path

from apa7pub.ir import DocBlock, TableCell, TextSpan

_URL_RE = re.compile(r"https?://[^\s\)\],;]+")


def _clean_latex_math(raw: str) -> str:
    def repl(m: re.Match[str]) -> str:
        expr = m.group(1)
        expr = expr.replace(r"\text{", "").replace("}", "")
        expr = expr.replace(r"\pm", "±").replace(r"\times", "×").replace(r"\le", "≤").replace(r"\ge", "≥")
        expr = expr.replace("^2", "²").replace("^3", "³")
        expr = expr.replace("_{max}", "_max").replace("_{min}", "_min")
        expr = expr.replace("{", "").replace("}", "")
        return expr.strip()

    return re.sub(r"\$([^$]+)\$", repl, raw)


def parse_md_inline(raw: str) -> tuple[str, list[TextSpan]]:
    text = _clean_latex_math(raw.strip())
    out: list[str] = []
    spans: list[TextSpan] = []
    i = 0
    n = len(text)
    cur_len = 0

    while i < n:
        if text.startswith("**", i):
            end = text.find("**", i + 2)
            if end != -1:
                inner = text[i + 2 : end]
                start = cur_len
                out.append(inner)
                cur_len += len(inner)
                spans.append(TextSpan(start=start, end=cur_len, bold=True))
                i = end + 2
                continue
        if text[i] == "*" and i + 1 < n and text[i + 1] != " ":
            end = text.find("*", i + 1)
            if end != -1:
                inner = text[i + 1 : end]
                start = cur_len
                out.append(inner)
                cur_len += len(inner)
                spans.append(TextSpan(start=start, end=cur_len, italic=True))
                i = end + 1
                continue
        if text[i] == "`":
            end = text.find("`", i + 1)
            if end != -1:
                inner = text[i + 1 : end]
                out.append(inner)
                cur_len += len(inner)
                i = end + 1
                continue
        out.append(text[i])
        cur_len += 1
        i += 1

    plain = "".join(out)
    for m in _URL_RE.finditer(plain):
        url = m.group(0).rstrip(".")
        spans.append(TextSpan(start=m.start(), end=m.start() + len(url), url=url))
    return plain, spans


def _split_pipe_row(line: str, is_header: bool = False) -> list[TableCell]:
    s = line.strip().strip("|")
    cells: list[TableCell] = []
    for raw_c in s.split("|"):
        plain, spans = parse_md_inline(raw_c.strip())
        cells.append(TableCell(text=plain, spans=spans, is_header=is_header))
    return cells


def _is_separator_row(line: str) -> bool:
    s = line.strip()
    if "|" not in s:
        return False
    cells = [c.strip() for c in s.strip("|").split("|")]
    return all(bool(re.match(r"^:?-{2,}:?$", c)) for c in cells if c)


def _match_note(line: str) -> str | None:
    m = re.match(r"^\*Nota[.:]\*\s*(.+)$", line) or re.match(r"^\*Nota[.:]\s*(.+?)\*$", line)
    return m.group(1) if m else None


def parse_markdown_document(md_path: Path, table_start_num: int = 1) -> list[DocBlock]:
    lines = md_path.read_text(encoding="utf-8").splitlines()
    blocks: list[DocBlock] = []
    auto_table_num = table_start_num
    auto_fig_num = 0
    i = 0
    n = len(lines)
    pending_table_num: str | None = None
    pending_table_title: str | None = None

    while i < n:
        raw = lines[i].strip()
        if not raw or re.match(r"^-{3,}$", raw):
            i += 1
            continue

        h_m = re.match(r"^(#{1,4})\s+(.+)$", raw)
        if h_m:
            level = min(len(h_m.group(1)), 4)
            title, _ = parse_md_inline(h_m.group(2))
            blocks.append(DocBlock(kind=f"h{level}", text=title))
            i += 1
            continue

        tbl_lbl_m = re.match(r"^\*{1,2}Tabla\s+((?:[A-Z]\.)?\d+(?:\.\d+)*)\*{1,2}$", raw)
        if tbl_lbl_m:
            pending_table_num = tbl_lbl_m.group(1)
            i += 1
            while i < n and not lines[i].strip():
                i += 1
            if i < n:
                t_m = re.match(r"^\*(.+)\*$", lines[i].strip())
                if t_m:
                    pending_table_title = t_m.group(1).strip()
                    i += 1
            continue

        if raw.startswith("|") and i + 1 < n and _is_separator_row(lines[i + 1]):
            header_cells = _split_pipe_row(raw, is_header=True)
            num_cols = len(header_cells)
            i += 2
            rows: list[list[TableCell]] = [header_cells]
            while i < n and lines[i].strip().startswith("|"):
                row = _split_pipe_row(lines[i], is_header=False)
                while len(row) < num_cols:
                    row.append(TableCell(text=""))
                rows.append(row[:num_cols])
                i += 1

            note = ""
            j = i
            while j < n and not lines[j].strip():
                j += 1
            if j < n:
                nota_m = _match_note(lines[j].strip())
                if nota_m:
                    note, _ = parse_md_inline(nota_m)
                    i = j + 1

            t_num = pending_table_num if pending_table_num is not None else auto_table_num
            t_int = int(t_num.split(".")[-1]) if isinstance(t_num, str) else t_num
            if not pending_table_title and blocks and blocks[-1].kind in ("h1", "h2", "h3"):
                t_title = re.sub(r"^[\d.]+\s+", "", blocks[-1].text)
            else:
                t_title = pending_table_title or f"Tabla {t_num}"
            auto_table_num = max(auto_table_num, t_int) + 1
            pending_table_num = None
            pending_table_title = None

            blocks.append(
                DocBlock(
                    kind="table_apa",
                    text=t_title,
                    meta={
                        "number": t_num,
                        "title": t_title,
                        "rows": rows,
                        "note": note,
                        "landscape": False,
                        "col_widths_fr": [],
                    },
                )
            )
            continue

        img_m = re.match(r"^!\[([^\]]*)\]\(([^)\s]+)\)(?:\{width=([\d.]+)cm\})?$", raw)
        if img_m:
            note = ""
            caption = img_m.group(1).strip()
            fig_label = re.match(r"^Figura\s+(\d+(?:\.\d+)*)[.:]?\s*(.*)$", caption)
            if fig_label:
                caption = fig_label.group(2)
            j = i + 1
            while j < n and not lines[j].strip():
                j += 1
            cap_m = re.match(r"^\*Figura\s+\d+(?:\.\d+)*\.?\*\s*(.+)$", lines[j].strip()) if j < n else None
            if cap_m:
                caption = parse_md_inline(cap_m.group(1))[0]
                i = j
                j += 1
                while j < n and not lines[j].strip():
                    j += 1
            if j < n:
                nota_m = _match_note(lines[j].strip())
                if nota_m:
                    note, _ = parse_md_inline(nota_m)
                    i = j
            auto_fig_num += 1
            blocks.append(DocBlock(kind="image", meta={
                "path": str((md_path.parent / img_m.group(2)).resolve()),
                "page": 1,
                "width_cm": float(img_m.group(3) or 12.0),
                "number": fig_label.group(1) if fig_label else auto_fig_num,
                "caption": caption,
                "note": note,
                "is_cover_logo": False,
            }))
            i += 1
            continue

        math_m = re.match(r"^\$\$(.+)\$\$$", raw)
        if math_m:
            blocks.append(DocBlock(kind="math_block", text=_clean_latex_math("$" + math_m.group(1) + "$")))
            i += 1
            continue

        bul_m = re.match(r"^[-*]\s+(.+)$", raw)
        if bul_m:
            plain, spans = parse_md_inline(bul_m.group(1))
            blocks.append(DocBlock(kind="list_item", text=plain, spans=spans, meta={"ordered": False, "level": 0}))
            i += 1
            continue

        ord_m = re.match(r"^(\d+)\.\s+(.+)$", raw)
        if ord_m:
            plain, spans = parse_md_inline(ord_m.group(2))
            blocks.append(
                DocBlock(
                    kind="list_item",
                    text=plain,
                    spans=spans,
                    meta={"ordered": True, "number": int(ord_m.group(1)), "level": 0},
                )
            )
            i += 1
            continue

        para_lines = [raw]
        i += 1
        while i < n:
            nxt = lines[i].strip()
            if (
                not nxt
                or nxt.startswith(("#", "|", "- ", "* ", "![", "$$"))
                or re.match(r"^-{3,}$", nxt)
                or re.match(r"^\*{1,2}Tabla\s+(?:[A-Z]\.)?\d+(?:\.\d+)*\*{1,2}$", nxt)
                or re.match(r"^\d+\.\s+", nxt)
            ):
                break
            para_lines.append(nxt)
            i += 1

        plain, spans = parse_md_inline(" ".join(para_lines))
        blocks.append(DocBlock(kind="paragraph", text=plain, spans=spans))

    return _apply_reference_section(blocks)


_REF_HEADINGS = {"referencias", "references", "bibliografia", "referencias bibliograficas", "lista de referencias"}


def _norm(t: str) -> str:
    t = unicodedata.normalize("NFKD", t.lower())
    return re.sub(r"[^a-z0-9 ]", "", "".join(c for c in t if not unicodedata.combining(c))).strip()


def _apply_reference_section(blocks: list[DocBlock]) -> list[DocBlock]:
    """APA 7: entries under a 'Referencias' heading get hanging indent, no bullets, alphabetical order."""
    out: list[DocBlock] = []
    k = 0
    while k < len(blocks):
        b = blocks[k]
        out.append(b)
        k += 1
        if b.kind in ("h1", "h2") and _norm(re.sub(r"^[\d.]+\s*", "", b.text)) in _REF_HEADINGS:
            refs: list[DocBlock] = []
            while k < len(blocks) and blocks[k].kind in ("paragraph", "list_item"):
                r = blocks[k]
                refs.append(DocBlock(kind="reference", text=r.text, spans=r.spans))
                k += 1
            refs.sort(key=lambda r: _norm(r.text))
            out.extend(refs)
    return out
