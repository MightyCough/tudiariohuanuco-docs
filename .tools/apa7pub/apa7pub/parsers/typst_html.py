#!/usr/bin/env python3
"""
apa7pub.parsers.typst_html - Universal Typst-to-IR parser powered by Typst 0.15+
native HTML export (`typst compile --features html --format html`).

Why HTML export:
  Typst itself evaluates all #import, #include, #let variables, loops, functions
  (#tabla_apa), MathML equations, and colspan/rowspan tables.

This parser combines:
  1. The evaluated HTML DOM (headings via <nav role="doc-toc"> loc-IDs, paragraphs,
     nested lists, <strong>/<em>/<a> spans, MathML -> Unicode, <table> with colspan/rowspan).
  2. Light static metadata scan over the Typst #include tree to enrich:
     - Cover page lines (from caratula.typ or #page(header: none)[...])
     - Landscape sections (#page(... flipped: true ...))
     - Table notes & proportional column widths (columns: (1.5fr, ...))
     - Local image embeds (#image("path", page: N, width: ...)) including PDF pages
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import tempfile
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

from apa7pub.ir import DocBlock, TableCell, TextSpan

_URL_RE = re.compile(r"https?://[^\s\)\],;]+")

# MathML Unicode italic/greek normalization table
_MATH_SUB = str.maketrans("0123456789+-=()aeoxhklmnpst", "₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎ₐₑₒₓₕₖₗₘₙₚₛₜ")
_MATH_SUP = str.maketrans("0123456789+-=()ni", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁼⁽⁾ⁿⁱ")


def _find_typst() -> str:
    for p in [shutil.which("typst"), os.path.expanduser("~/.cargo/bin/typst"), "/usr/local/bin/typst", "/usr/bin/typst"]:
        if p and os.path.exists(p) and os.access(p, os.X_OK):
            return p
    raise FileNotFoundError("Typst not found. Only needed for .typ files. Install: see README (winget install Typst.Typst | brew install typst | cargo install typst-cli).")


def _extract_balanced(src: str, start_idx: int, open_ch: str, close_ch: str) -> tuple[str, int]:
    depth = 0
    in_str = False
    escape = False
    i = start_idx
    n = len(src)
    while i < n:
        ch = src[i]
        if in_str:
            if escape:
                escape = False
            elif ch == "\\":
                escape = True
            elif ch == '"':
                in_str = False
        else:
            if ch == '"':
                in_str = True
            elif ch == open_ch:
                depth += 1
            elif ch == close_ch:
                depth -= 1
                if depth == 0:
                    return src[start_idx + 1 : i], i + 1
        i += 1
    return src[start_idx + 1 :], n


def _collect_typst_sources(main_typ: Path) -> list[Path]:
    """Recursively collect main_typ and all #include'd .typ files in document order."""
    visited: set[Path] = set()
    ordered: list[Path] = []

    def walk(p: Path) -> None:
        rp = p.resolve()
        if rp in visited or not rp.exists():
            return
        visited.add(rp)
        ordered.append(rp)
        txt = rp.read_text(encoding="utf-8")
        for m in re.finditer(r'#include\s+"([^"]+)"', txt):
            walk((rp.parent / m.group(1)).resolve())

    walk(main_typ)
    return ordered


def _parse_metadata_vars(root_dir: Path) -> dict[str, str]:
    """Extract simple #let var = "val" definitions from metadata.typ if present."""
    meta: dict[str, str] = {}
    meta_file = root_dir / "metadata.typ"
    if not meta_file.exists():
        return meta
    txt = meta_file.read_text(encoding="utf-8")
    for m in re.finditer(r'#let\s+([a-zA-Z0-9_]+)\s*=\s*(?:"((?:[^"\\]|\\.)*)"|(\d+(?:\.\d+)?))', txt):
        val = m.group(2) if m.group(2) is not None else m.group(3)
        meta[m.group(1)] = val.replace("\\n", "\n")
    return meta


def _scan_typst_enrichment(main_typ: Path) -> dict[str, Any]:
    """
    Scan included Typst sources for:
      - cover_blocks: cover page text lines + logo
      - table_meta: list of {title, note, landscape, col_widths_fr} in source order
      - images_by_heading: mapping from preceding heading substring -> list of image specs
    """
    root_dir = main_typ.parent.resolve()
    files = _collect_typst_sources(main_typ)
    meta_vars = _parse_metadata_vars(root_dir)

    cover_blocks: list[DocBlock] = []
    table_meta: list[dict[str, Any]] = []
    figure_meta: list[dict[str, Any]] = []
    images_by_heading: dict[str, list[dict[str, Any]]] = {}

    for fpath in files:
        if fpath.name in ("estilos.typ", "metadata.typ", "preliminares.typ"):
            continue
        txt = fpath.read_text(encoding="utf-8")

        # 1. Cover page extraction (caratula.typ or #page(header: none)[...])
        if fpath.name == "caratula.typ" or "#page(header: none)[" in txt:
            if fpath.name == "caratula.typ":
                cover_src = txt
            else:
                pos = txt.find("#page(header: none)[")
                cover_src, _ = _extract_balanced(txt, pos + len("#page(header: none)"), "[", "]")

            # Resolve simple #var_name references from metadata.typ
            def resolve_vars(s: str) -> str:
                for k, v in sorted(meta_vars.items(), key=lambda kv: -len(kv[0])):
                    s = re.sub(rf"#upper\({k}\)", v.upper(), s)
                    s = re.sub(rf"#{k}\b", v, s)
                return s

            align_pos = cover_src.find("#align(center)[")
            inner = cover_src
            if align_pos != -1:
                inner, _ = _extract_balanced(cover_src, align_pos + len("#align(center)"), "[", "]")

            lines = inner.splitlines()
            i = 0
            while i < len(lines):
                raw = lines[i].strip()
                i += 1
                if not raw or raw.startswith(("//", "#v(", "#set ", "#import ", "#pagebreak", "#line(")):
                    continue
                if raw.startswith("#image("):
                    arg_m = re.search(r"#image\(([^)]+)\)", raw)
                    if arg_m:
                        args = arg_m.group(1)
                        p_m = re.search(r'"([^"]+)"', args)
                        if p_m:
                            img_rel = p_m.group(1)
                        else:
                            # Variable like logo_path
                            v_m = re.match(r"\s*([a-zA-Z0-9_]+)", args)
                            img_rel = meta_vars.get(v_m.group(1), "") if v_m else ""
                        w_m = re.search(r"width:\s*([\d.]+)cm", args)
                        w_cm = float(w_m.group(1)) if w_m else 3.2
                        if img_rel:
                            cover_blocks.append(
                                DocBlock(
                                    kind="image",
                                    meta={
                                        "path": str((root_dir / img_rel).resolve()),
                                        "page": 1,
                                        "width_cm": w_cm,
                                        "is_cover_logo": True,
                                    },
                                )
                            )
                    continue

                if raw.startswith("#text(") and raw.count("[") > raw.count("]"):
                    acc = [raw]
                    while i < len(lines):
                        nxt = lines[i].strip()
                        acc.append(nxt)
                        i += 1
                        if sum(x.count("[") for x in acc) <= sum(x.count("]") for x in acc):
                            break
                    raw = " ".join(acc)

                if raw.startswith("#for "):
                    # Skip loop syntax; authors from metadata if available
                    continue

                raw = re.sub(r"\s*\\\s*$", "", raw)
                raw = raw.replace("---", "—")
                bold = 'weight: "bold"' in raw
                italic = 'style: "italic"' in raw
                size_m = re.search(r"size:\s*([\d.]+)pt", raw)
                size_pt = float(size_m.group(1)) if size_m else 12.0

                resolved = resolve_vars(raw).replace(" \\ ", "\n")
                # Strip #text(...)[...] wrappers cleanly
                if "#text(" in resolved:
                    m = re.match(r"#text\([^)]*\)\[(.*?)\]\s*(.*)", resolved, re.DOTALL)
                    if m:
                        prefix, rest = m.group(1).strip(), m.group(2).strip()
                        # Handle multi-line variables (like autor with \n)
                        full = f"{prefix} {rest}".strip() if rest else prefix
                        for subline in full.splitlines():
                            subline = subline.strip()
                            if not subline:
                                continue
                            end_b = len(prefix) if (rest and subline.startswith(prefix)) else len(subline)
                            spans = [TextSpan(0, end_b, bold=bold, italic=italic)] if (bold or italic) else []
                            cover_blocks.append(
                                DocBlock(kind="cover_line", text=subline, spans=spans, meta={"size_pt": size_pt})
                            )
                        continue
                clean = re.sub(r"#[a-zA-Z0-9_]+\([^)]*\)", "", resolved).strip()
                if clean and not clean.startswith(("{", "}", "[", "]")):
                    for subline in clean.splitlines():
                        if subline.strip():
                            cover_blocks.append(DocBlock(kind="cover_line", text=subline.strip(), meta={"size_pt": size_pt}))

            if cover_blocks:
                cover_blocks.append(DocBlock(kind="page_break"))
            if fpath.name == "caratula.typ":
                continue

        # 2. Track landscape regions in this file (handles nested parens like margin: (...))
        landscape_ranges: list[tuple[int, int]] = []
        for lm in re.finditer(r"#page\(", txt):
            args_str, after_args = _extract_balanced(txt, lm.end() - 1, "(", ")")
            if re.search(r"flipped\s*:\s*true", args_str):
                j = after_args
                while j < len(txt) and txt[j] in " \t\r\n":
                    j += 1
                if j < len(txt) and txt[j] == "[":
                    _, end_pos = _extract_balanced(txt, j, "[", "]")
                    landscape_ranges.append((lm.start(), end_pos))

        def is_in_landscape(pos: int) -> bool:
            return any(s <= pos <= e for s, e in landscape_ranges)

        # 3. Scan #tabla_apa(...) and #figure(kind: table) for title, note, columns, landscape
        for tm in re.finditer(r"(#tabla_apa\(|#figure\()", txt):
            pos = tm.start()
            call_str, _ = _extract_balanced(txt, tm.end() - 1, "(", ")")
            if tm.group(1) == "#figure(" and "kind: table" not in call_str:
                continue
            tit_m = re.search(r'(?:titulo|caption)\s*:\s*(?:"((?:[^"\\]|\\.)*)"|\[([^\]]+)\])', call_str)
            title = (tit_m.group(1) or tit_m.group(2)).strip() if tit_m else ""
            nota_m = re.search(r'nota\s*:\s*"((?:[^"\\]|\\.)*)"', call_str)
            if not nota_m:
                nota_m = re.search(r'\[Nota\.\]\s*#text\([^)]*\)\[\s*([^\]]+)\]', call_str)
            note = nota_m.group(1).strip() if nota_m else ""
            cols_m = re.search(r"columns\s*:\s*\(([^)]+)\)", call_str)
            col_fr: list[float] = []
            if cols_m:
                for tok in cols_m.group(1).split(","):
                    fm = re.search(r"([\d.]+)\s*fr", tok)
                    col_fr.append(float(fm.group(1)) if fm else 1.0)
            table_meta.append({
                "number": _extract_numero(call_str),
                "title": title,
                "note": note,
                "landscape": is_in_landscape(pos),
                "col_widths_fr": col_fr,
            })

        # 3b. Scan #figura_apa(...) and #figure(kind: image) -> figure_meta (image path, caption, note).
        #     Image may be passed as `image("...")` without '#' (code-mode argument), which Typst HTML
        #     export does not emit as <img>, so it must be recovered statically.
        for fm_ in re.finditer(r"(#figura_apa\(|#figure\()", txt):
            call_str, _ = _extract_balanced(txt, fm_.end() - 1, "(", ")")
            if fm_.group(1) == "#figure(" and "kind: table" in call_str:
                continue
            img_m = re.search(r'#?image\(\s*"([^"]+)"([^)]*)\)', call_str)
            if not img_m:
                continue
            tit_m = re.search(r'(?:titulo|caption)\s*:\s*(?:"((?:[^"\\]|\\.)*)"|\[([^\]]+)\])', call_str)
            nota_m = re.search(r'nota\s*:\s*"((?:[^"\\]|\\.)*)"', call_str)
            figure_meta.append({
                "path": str((fpath.parent / img_m.group(1)).resolve()),
                "page": int(pg_m.group(1)) if (pg_m := re.search(r"page:\s*(\d+)", img_m.group(2))) else 1,
                "width_cm": _width_to_cm(img_m.group(2)),
                "number": _extract_numero(call_str),
                "caption": (tit_m.group(1) or tit_m.group(2)).strip() if tit_m else "",
                "note": nota_m.group(1).strip() if nota_m else "",
                "is_cover_logo": False,
            })

        # 4. Scan non-cover #image(...) calls and associate with preceding heading
        cur_heading = ""
        for line_m in re.finditer(r"^(={1,4}\s+.+|.*#image\([^)]+\).*)$", txt, re.MULTILINE):
            line_s = line_m.group(1).strip()
            hm = re.match(r"^={1,4}\s+(.+)$", line_s)
            if hm:
                cur_heading = hm.group(1).strip()
                continue
            im = re.search(r"#image\(([^)]+)\)", line_s)
            if im and cur_heading:
                args = im.group(1)
                pm = re.search(r'"([^"]+)"', args)
                if not pm:
                    continue
                img_path = (root_dir / pm.group(1)).resolve()
                pg_m = re.search(r"page:\s*(\d+)", args)
                page_num = int(pg_m.group(1)) if pg_m else 1
                w_m = re.search(r"width:\s*([\d.]+)(cm|%)", args)
                width_cm = 14.5
                if w_m:
                    val, unit = float(w_m.group(1)), w_m.group(2)
                    width_cm = val if unit == "cm" else round(15.46 * (val / 100.0), 2)
                images_by_heading.setdefault(cur_heading, []).append({
                    "path": str(img_path),
                    "page": page_num,
                    "width_cm": width_cm,
                    "is_cover_logo": False,
                })

    return {
        "cover_blocks": cover_blocks,
        "table_meta": table_meta,
        "figure_meta": figure_meta,
        "images_by_heading": images_by_heading,
    }


def _extract_numero(call_str: str) -> str:
    """Return `numero:` argument (int or string, e.g. "4.2") from a #tabla_apa/#figura_apa call, or ""."""
    m = re.search(r'\bnumero\s*:\s*(?:"([^"]*)"|([\d.]+))', call_str)
    if not m:
        return ""
    return (m.group(1) if m.group(1) is not None else m.group(2)).strip()


def _width_to_cm(args: str, default: float = 14.5) -> float:
    w_m = re.search(r"width:\s*([\d.]+)(cm|%)", args)
    if not w_m:
        return default
    val, unit = float(w_m.group(1)), w_m.group(2)
    return val if unit == "cm" else round(15.46 * (val / 100.0), 2)


class _DOMNode:
    def __init__(self, tag: str, attrs: dict[str, str]):
        self.tag = tag
        self.attrs = attrs
        self.children: list[_DOMNode | str] = []


class _TreeBuilder(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.root = _DOMNode("root", {})
        self.stack = [self.root]
        self._void = {"meta", "br", "hr", "img", "link", "input", "col"}

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        node = _DOMNode(tag.lower(), {k.lower(): (v or "") for k, v in attrs})
        self.stack[-1].children.append(node)
        if tag.lower() not in self._void:
            self.stack.append(node)

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == t:
                del self.stack[i:]
                break

    def handle_data(self, data: str) -> None:
        if data:
            self.stack[-1].children.append(data)


def _node_plain_text(node: _DOMNode) -> str:
    parts: list[str] = []
    for ch in node.children:
        if isinstance(ch, str):
            parts.append(ch)
        elif ch.tag == "br":
            parts.append("\n")
        elif ch.tag == "math":
            parts.append(_mathml_to_text(ch))
        else:
            parts.append(_node_plain_text(ch))
    return "".join(parts)


def _normalize_math_chars(txt: str) -> str:
    """Normalize Unicode Mathematical Alphanumeric italic/Greek code points to standard Unicode."""
    out: list[str] = []
    for c in txt:
        cp = ord(c)
        if 0x1D434 <= cp <= 0x1D44D:  # Italic A-Z
            out.append(chr(ord("A") + (cp - 0x1D434)))
        elif 0x1D44E <= cp <= 0x1D467:  # Italic a-z
            out.append(chr(ord("a") + (cp - 0x1D44E)))
        elif cp == 0x210E:  # Planck h
            out.append("h")
        elif 0x1D6FC <= cp <= 0x1D714:  # Italic Greek alpha..omega
            out.append(chr(0x03B1 + (cp - 0x1D6FC)))
        elif 0x1D6E2 <= cp <= 0x1D6FA:  # Italic Greek Alpha..Omega
            out.append(chr(0x0391 + (cp - 0x1D6E2)))
        else:
            out.append(c)
    return "".join(out)


def _mathml_to_dict(node: _DOMNode) -> dict[str, Any]:
    """Serialize a MathML _DOMNode subtree into a pure dict for OMML rendering."""
    children: list[dict[str, Any]] = []
    text_parts: list[str] = []
    for ch in node.children:
        if isinstance(ch, str):
            norm = _normalize_math_chars(ch)
            if norm:
                text_parts.append(norm)
        else:
            children.append(_mathml_to_dict(ch))
    return {"tag": node.tag, "text": "".join(text_parts), "children": children}


def _mathml_to_text(node: _DOMNode) -> str:
    tag = node.tag
    if tag == "msub" and len(node.children) >= 2:
        base = _mathml_to_text(node.children[0]) if isinstance(node.children[0], _DOMNode) else str(node.children[0])
        sub = _mathml_to_text(node.children[1]) if isinstance(node.children[1], _DOMNode) else str(node.children[1])
        return base + "_" + sub
    if tag == "msup" and len(node.children) >= 2:
        base = _mathml_to_text(node.children[0]) if isinstance(node.children[0], _DOMNode) else str(node.children[0])
        sup = _mathml_to_text(node.children[1]) if isinstance(node.children[1], _DOMNode) else str(node.children[1])
        return base + "^" + sup
    if tag == "mfrac" and len(node.children) >= 2:
        num = _mathml_to_text(node.children[0]) if isinstance(node.children[0], _DOMNode) else str(node.children[0])
        den = _mathml_to_text(node.children[1]) if isinstance(node.children[1], _DOMNode) else str(node.children[1])
        return f"({num.strip()} / {den.strip()})"
    if tag == "mtr":
        return " ".join(
            _mathml_to_text(c) if isinstance(c, _DOMNode) else str(c) for c in node.children
        ).strip()
    if tag == "mtable":
        return "\n".join(
            _mathml_to_text(c) for c in node.children if isinstance(c, _DOMNode)
        )
    parts: list[str] = []
    for ch in node.children:
        if isinstance(ch, str):
            parts.append(ch)
        else:
            parts.append(_mathml_to_text(ch))
    return _normalize_math_chars("".join(parts))


def _extract_inline_spans(node: _DOMNode) -> tuple[str, list[TextSpan]]:
    out: list[str] = []
    spans: list[TextSpan] = []
    cur = 0

    def walk_math(mnode: _DOMNode | str, bold: bool, url: str | None, sub: bool = False, sup: bool = False) -> None:
        nonlocal cur
        if isinstance(mnode, str):
            s = _normalize_math_chars(mnode)
            if not s:
                return
            start = cur
            out.append(s)
            cur += len(s)
            spans.append(TextSpan(start=start, end=cur, bold=bold, italic=False, url=url, subscript=sub, superscript=sup))
            return

        t = mnode.tag
        elem_children = [c for c in mnode.children if isinstance(c, _DOMNode)]
        if t == "msub" and len(elem_children) >= 2:
            walk_math(elem_children[0], bold, url, sub=sub, sup=sup)
            walk_math(elem_children[1], bold, url, sub=True, sup=False)
            return
        if t == "msup" and len(elem_children) >= 2:
            walk_math(elem_children[0], bold, url, sub=sub, sup=sup)
            walk_math(elem_children[1], bold, url, sub=False, sup=True)
            return
        if t == "msubsup" and len(elem_children) >= 3:
            walk_math(elem_children[0], bold, url, sub=sub, sup=sup)
            walk_math(elem_children[1], bold, url, sub=True, sup=False)
            walk_math(elem_children[2], bold, url, sub=False, sup=True)
            return
        if t == "mfrac" and len(elem_children) >= 2:
            walk_math(elem_children[0], bold, url, sub=sub, sup=sup)
            start = cur
            out.append("/")
            cur += 1
            spans.append(TextSpan(start=start, end=cur, bold=bold, url=url, subscript=sub, superscript=sup))
            walk_math(elem_children[1], bold, url, sub=sub, sup=sup)
            return
        if t in ("mi", "mn", "mo", "mtext"):
            txt = _normalize_math_chars("".join(c for c in mnode.children if isinstance(c, str)))
            if not txt:
                for ch in mnode.children:
                    walk_math(ch, bold, url, sub=sub, sup=sup)
                return
            # Add thin spaces around binary math operators (=, <, >, +, -, ≥, ≤, ·)
            if t == "mo" and txt in ("=", "<", ">", "+", "-", "−", "≥", "≤", "±", "·", "⋅", "×"):
                txt = f" {txt} "
            is_it = (t == "mi" and len(txt.strip()) == 1 and txt.strip().isalpha())
            start = cur
            out.append(txt)
            cur += len(txt)
            spans.append(TextSpan(start=start, end=cur, bold=bold, italic=is_it, url=url, subscript=sub, superscript=sup))
            return
        for ch in mnode.children:
            walk_math(ch, bold, url, sub=sub, sup=sup)

    def walk(n: _DOMNode | str, bold: bool, italic: bool, url: str | None) -> None:
        nonlocal cur
        if isinstance(n, str):
            s = re.sub(r"\s+", " ", n)
            if not s:
                return
            start = cur
            out.append(s)
            cur += len(s)
            if bold or italic or url:
                spans.append(TextSpan(start=start, end=cur, bold=bold, italic=italic, url=url))
            return

        if n.tag == "br":
            out.append("\n")
            cur += 1
            return
        if n.tag == "math":
            walk_math(n, bold=bold, url=url)
            return

        nb = bold or (n.tag in ("strong", "b"))
        ni = italic or (n.tag in ("em", "i"))
        nu = n.attrs.get("href") if (n.tag == "a" and n.attrs.get("href", "").startswith("http")) else url
        for ch in n.children:
            walk(ch, nb, ni, nu)

    for ch in node.children:
        walk(ch, False, False, None)

    plain = "".join(out).strip()
    raw_full = "".join(out)
    lead_trim = len(raw_full) - len(raw_full.lstrip())
    adj_spans: list[TextSpan] = []
    for sp in spans:
        s = max(0, sp.start - lead_trim)
        e = min(len(plain), sp.end - lead_trim)
        if e > s:
            adj_spans.append(
                TextSpan(
                    s,
                    e,
                    bold=sp.bold,
                    italic=sp.italic,
                    url=sp.url,
                    subscript=sp.subscript,
                    superscript=sp.superscript,
                )
            )

    existing_urls = {(sp.start, sp.end) for sp in adj_spans if sp.url}
    for m in _URL_RE.finditer(plain):
        u = m.group(0).rstrip(".")
        if (m.start(), m.start() + len(u)) not in existing_urls:
            adj_spans.append(TextSpan(m.start(), m.start() + len(u), url=u))

    return plain, adj_spans


def _parse_toc_navs(body: _DOMNode) -> tuple[dict[str, tuple[int, str]], dict[str, str], list[DocBlock]]:
    """
    Parse <nav role="doc-toc"> elements emitted by Typst HTML export:
      - First nav: heading loc-ID -> (level 1..4, heading_text)
      - Table/Figure navs: loc-ID -> caption text
      - Also builds DocBlock(kind="toc") list for rendering official TOC pages.
    """
    heading_map: dict[str, tuple[int, str]] = {}
    table_caption_map: dict[str, str] = {}
    toc_blocks: list[DocBlock] = []

    navs = [ch for ch in body.children if isinstance(ch, _DOMNode) and ch.tag == "nav"]
    if not navs:
        return heading_map, table_caption_map, toc_blocks

    def walk_ol(node: _DOMNode, level: int, entries: list[tuple[int, str]], target_dict: dict[str, Any], is_table: bool) -> None:
        for ch in node.children:
            if not isinstance(ch, _DOMNode):
                continue
            if ch.tag == "a":
                href = ch.attrs.get("href", "")
                txt = re.sub(r"\s+", " ", _node_plain_text(ch)).strip()
                if txt:
                    entries.append((max(1, min(level, 4)), txt))
                if href.startswith("#"):
                    loc_id = href[1:]
                    if is_table:
                        target_dict[loc_id] = txt
                    else:
                        target_dict[loc_id] = (min(level, 4), txt)
            elif ch.tag == "ol":
                walk_ol(ch, level + 1, entries, target_dict, is_table)
            else:
                walk_ol(ch, level, entries, target_dict, is_table)

    # First nav is main Table of Contents
    main_entries: list[tuple[int, str]] = []
    walk_ol(navs[0], 0, main_entries, heading_map, is_table=False)
    if main_entries:
        toc_blocks.append(
            DocBlock(
                kind="toc",
                text="ÍNDICE DE CONTENIDOS",
                meta={"toc_type": "contents", "title": "ÍNDICE DE CONTENIDOS", "entries": main_entries},
            )
        )

    # Remaining navs (Tablas / Figuras)
    for nav in navs[1:]:
        tmp: dict[str, str] = {}
        sub_entries: list[tuple[int, str]] = []
        walk_ol(nav, 0, sub_entries, tmp, is_table=True)
        if not sub_entries:
            continue
        first_txt = sub_entries[0][1].lower()
        if first_txt.startswith("tabla"):
            table_caption_map.update(tmp)
            toc_blocks.append(
                DocBlock(
                    kind="toc",
                    text="ÍNDICE DE TABLAS",
                    meta={"toc_type": "tables", "title": "ÍNDICE DE TABLAS", "entries": sub_entries},
                )
            )
        elif first_txt.startswith("figura"):
            toc_blocks.append(
                DocBlock(
                    kind="toc",
                    text="ÍNDICE DE FIGURAS",
                    meta={"toc_type": "figures", "title": "ÍNDICE DE FIGURAS", "entries": sub_entries},
                )
            )

    return heading_map, table_caption_map, toc_blocks


def parse_typst_project(main_typ: Path) -> list[DocBlock]:
    """
    Compile main_typ via Typst 0.15 HTML export and combine with static Typst metadata
    to produce a rich, accurate DocumentIR.
    """
    typst_bin = _find_typst()
    enrichment = _scan_typst_enrichment(main_typ)

    with tempfile.NamedTemporaryFile(suffix=".html", delete=False) as tf:
        tmp_html = Path(tf.name)

    try:
        res = subprocess.run(
            [typst_bin, "compile", "--features", "html", "--format", "html", str(main_typ), str(tmp_html)],
            capture_output=True,
            text=True,
        )
        if res.returncode != 0:
            raise RuntimeError(f"Typst HTML export failed:\n{res.stderr}")
        html_src = tmp_html.read_text(encoding="utf-8")
    finally:
        tmp_html.unlink(missing_ok=True)

    tb = _TreeBuilder()
    tb.feed(html_src)

    # Locate <body>
    body: _DOMNode | None = None
    for ch in tb.root.children:
        if isinstance(ch, _DOMNode) and ch.tag == "html":
            for hch in ch.children:
                if isinstance(hch, _DOMNode) and hch.tag == "body":
                    body = hch
                    break
    if body is None:
        raise RuntimeError("No <body> found in Typst HTML output")

    heading_map, table_caption_map, toc_blocks = _parse_toc_navs(body)
    table_meta_list: list[dict[str, Any]] = enrichment["table_meta"]
    figure_meta_list: list[dict[str, Any]] = enrichment.get("figure_meta", [])
    figure_idx = 0
    images_by_heading: dict[str, list[dict[str, Any]]] = enrichment["images_by_heading"]

    blocks: list[DocBlock] = []
    if enrichment["cover_blocks"]:
        blocks.extend(enrichment["cover_blocks"])
    if toc_blocks:
        for tb_blk in toc_blocks:
            blocks.append(tb_blk)
            blocks.append(DocBlock(kind="page_break"))

    # Determine where main body starts (after <nav> TOCs and cover text)
    first_heading_loc = next(iter(heading_map.keys()), None)
    started = first_heading_loc is None
    in_references = False
    in_abstract = False
    table_idx = 0
    emitted_headings: set[str] = set()

    def maybe_emit_images_for(heading_text: str) -> None:
        for h_key, imgs in images_by_heading.items():
            if h_key == heading_text and h_key not in emitted_headings:
                emitted_headings.add(h_key)
                for img in imgs:
                    blocks.append(DocBlock(kind="image", meta=img))

    def process_list(list_node: _DOMNode, level: int = 0) -> None:
        ordered = list_node.tag == "ol"
        num = 1
        for li in list_node.children:
            if not isinstance(li, _DOMNode) or li.tag != "li":
                continue
            # Separate nested <ul>/<ol> from direct inline content
            direct = _DOMNode("p", {})
            nested_lists: list[_DOMNode] = []
            for ch in li.children:
                if isinstance(ch, _DOMNode) and ch.tag in ("ul", "ol"):
                    nested_lists.append(ch)
                else:
                    direct.children.append(ch)
            plain, spans = _extract_inline_spans(direct)
            if plain:
                blocks.append(
                    DocBlock(
                        kind="list_item",
                        text=plain,
                        spans=spans,
                        meta={"ordered": ordered, "number": num, "level": level},
                    )
                )
                num += 1
            for nl in nested_lists:
                process_list(nl, level + 1)

    def process_table(tbl_node: _DOMNode, captioned: bool = True) -> None:
        """captioned=True: table comes from #tabla_apa / #figure(kind: table) (Typst HTML wraps it in
        <figure>) and consumes the next static table_meta entry. captioned=False: bare #table(...) with
        no APA caption -> emitted without number/title so renderers skip the caption lines."""
        nonlocal table_idx
        loc_id = tbl_node.attrs.get("id", "")
        meta_entry: dict[str, Any] = {}
        if captioned:
            meta_entry = table_meta_list[table_idx] if table_idx < len(table_meta_list) else {}
            table_idx += 1

        cap_from_nav = table_caption_map.get(loc_id, "")
        if captioned:
            number: Any = meta_entry.get("number") or table_idx
            title = meta_entry.get("title") or re.sub(r"^Tabla\s+[\d.]+\s*[:.]?\s*", "", cap_from_nav) or f"Tabla {number}"
        else:
            number, title = "", ""
        note = meta_entry.get("note", "")
        landscape = bool(meta_entry.get("landscape", False))
        col_widths_fr = meta_entry.get("col_widths_fr", [])

        parsed_rows: list[list[TableCell]] = []

        def collect_rows(parent: _DOMNode, force_header: bool = False) -> None:
            for ch in parent.children:
                if not isinstance(ch, _DOMNode):
                    continue
                if ch.tag == "thead":
                    collect_rows(ch, force_header=True)
                elif ch.tag == "tbody":
                    collect_rows(ch, force_header=False)
                elif ch.tag == "tr":
                    row_cells: list[TableCell] = []
                    for cell_node in ch.children:
                        if not isinstance(cell_node, _DOMNode) or cell_node.tag not in ("th", "td"):
                            continue
                        plain, spans = _extract_inline_spans(cell_node)
                        colspan = int(cell_node.attrs.get("colspan", "1") or "1")
                        rowspan = int(cell_node.attrs.get("rowspan", "1") or "1")
                        is_hdr = force_header or cell_node.tag == "th"
                        row_cells.append(
                            TableCell(
                                text=plain,
                                spans=spans,
                                colspan=colspan,
                                rowspan=rowspan,
                                is_header=is_hdr,
                            )
                        )
                    if row_cells:
                        parsed_rows.append(row_cells)

        collect_rows(tbl_node)
        if not parsed_rows:
            return

        if landscape:
            blocks.append(DocBlock(kind="section_break", meta={"orientation": "LANDSCAPE"}))

        blocks.append(
            DocBlock(
                kind="table_apa",
                text=title,
                meta={
                    "number": number,
                    "title": title,
                    "rows": parsed_rows,
                    "note": note,
                    "landscape": landscape,
                    "col_widths_fr": col_widths_fr,
                },
            )
        )

        if landscape:
            blocks.append(DocBlock(kind="section_break", meta={"orientation": "PORTRAIT"}))

    # Walk body children
    for ch in body.children:
        if not isinstance(ch, _DOMNode):
            continue
        if ch.tag == "nav":
            continue

        loc_id = ch.attrs.get("id", "")
        if loc_id and loc_id in heading_map:
            started = True
            lvl, h_txt = heading_map[loc_id]
            in_references = lvl == 1 and "referencia" in h_txt.lower()
            in_abstract = lvl == 1 and "resumen" in h_txt.lower()
            if lvl == 1 and blocks and blocks[-1].kind not in ("page_break", "section_break"):
                blocks.append(DocBlock(kind="page_break"))
            blocks.append(DocBlock(kind=f"h{lvl}", text=h_txt))
            maybe_emit_images_for(h_txt)
            continue

        # Also handle semantic <h1>..<h4> directly if present (e.g., standard Typst without custom show heading)
        if ch.tag in ("h1", "h2", "h3", "h4"):
            started = True
            lvl = int(ch.tag[1])
            h_txt = re.sub(r"\s+", " ", _node_plain_text(ch)).strip()
            in_references = lvl == 1 and "referencia" in h_txt.lower()
            in_abstract = lvl == 1 and "resumen" in h_txt.lower()
            if lvl == 1 and blocks and blocks[-1].kind not in ("page_break", "section_break"):
                blocks.append(DocBlock(kind="page_break"))
            blocks.append(DocBlock(kind=f"h{lvl}", text=h_txt))
            maybe_emit_images_for(h_txt)
            continue

        if not started:
            continue

        if ch.tag == "figure":
            # Typst 0.15 HTML: <figure id="loc-N"><table>...</table></figure> for table figures;
            # image figures arrive empty (raster not exported) -> recover from static figure_meta.
            inner_tbls = [c for c in ch.children if isinstance(c, _DOMNode) and c.tag == "table"]
            if inner_tbls:
                for t in inner_tbls:
                    process_table(t, captioned=True)
            elif figure_idx < len(figure_meta_list):
                blocks.append(DocBlock(kind="image", meta=dict(figure_meta_list[figure_idx])))
                figure_idx += 1
            continue

        if ch.tag == "table":
            process_table(ch, captioned=False)
        elif ch.tag == "math":
            blocks.append(
                DocBlock(
                    kind="math_block",
                    text=_mathml_to_text(ch),
                    meta={"mathml": _mathml_to_dict(ch)},
                )
            )
        elif ch.tag in ("ul", "ol"):
            process_list(ch, level=0)
        elif ch.tag in ("p", "div"):
            # Check if div contains a table or list
            inner_tbl = [c for c in ch.children if isinstance(c, _DOMNode) and c.tag == "table"]
            if inner_tbl:
                for t in inner_tbl:
                    process_table(t)
                continue
            plain, spans = _extract_inline_spans(ch)
            if not plain:
                continue
            # Skip duplicate TOC labels or raw "Nota." lines already attached to preceding table
            if plain.startswith("Nota.") and blocks and blocks[-1].kind in ("table_apa", "section_break"):
                # Attach note to table if it was missing
                for b in reversed(blocks[-2:]):
                    if b.kind == "table_apa" and not b.meta.get("note"):
                        b.meta["note"] = plain[len("Nota.") :].strip()
                continue
            if plain.startswith("Palabras clave:"):
                blocks.append(DocBlock(kind="keywords", text=plain, spans=spans))
                in_abstract = False
            elif in_references:
                blocks.append(DocBlock(kind="reference", text=plain, spans=spans))
            elif in_abstract:
                blocks.append(DocBlock(kind="abstract", text=plain, spans=spans))
            else:
                blocks.append(DocBlock(kind="paragraph", text=plain, spans=spans))

    return blocks
