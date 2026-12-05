#!/usr/bin/env python3
"""
apa7pub.renderers.docx_renderer - Native python-docx OpenXML APA 7 / UDH Renderer.
Zero Pandoc dependency. Supports Portrait/Landscape A4 sections, colspan/rowspan
APA 7 tables, proportional column widths, pure #000000 headings, XML PAGE header
numbering, hanging-indent References, and automatic PDF-page-to-PNG rasterization.
"""

from __future__ import annotations

import html as html_lib
import tempfile
from pathlib import Path
from typing import Any

import docx
from docx.enum.section import WD_ORIENT, WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

from apa7pub.ir import DocBlock, TableCell, TextSpan

M_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def _omml_run(text: str, normal: bool = False) -> str:
    esc = html_lib.escape(text)
    rpr = "<m:rPr><m:nor/></m:rPr>" if normal else ""
    return f'<m:r>{rpr}<m:t xml:space="preserve">{esc}</m:t></m:r>'


def _mathml_dict_to_omml(node: dict[str, Any]) -> str:
    """Recursively convert serialized MathML dict to Office Math Markup Language (OMML)."""
    tag = node.get("tag", "")
    text = node.get("text", "")
    children: list[dict[str, Any]] = node.get("children", [])

    if tag in ("math", "mrow", "mstyle", "mpadded", "mtd"):
        return "".join(_mathml_dict_to_omml(c) for c in children) or (_omml_run(text) if text else "")

    if tag == "mi":
        val = text or "".join(_mathml_dict_to_omml(c) for c in children)
        if not val:
            return ""
        return _omml_run(val, normal=(len(val.strip()) > 1))

    if tag == "mn":
        return _omml_run(text, normal=True) if text else ""

    if tag == "mo":
        if not text:
            return ""
        op = f" {text} " if text in ("=", "<", ">", "+", "-", "−", "≥", "≤", "±", "·", "⋅", "×") else text
        return _omml_run(op, normal=True)

    if tag == "mtext":
        return _omml_run(text, normal=True) if text else ""

    if tag == "mfrac" and len(children) >= 2:
        num = _mathml_dict_to_omml(children[0])
        den = _mathml_dict_to_omml(children[1])
        return f"<m:f><m:num>{num}</m:num><m:den>{den}</m:den></m:f>"

    if tag == "msup" and len(children) >= 2:
        base = _mathml_dict_to_omml(children[0])
        sup = _mathml_dict_to_omml(children[1])
        return f"<m:sSup><m:e>{base}</m:e><m:sup>{sup}</m:sup></m:sSup>"

    if tag == "msub" and len(children) >= 2:
        base = _mathml_dict_to_omml(children[0])
        sub = _mathml_dict_to_omml(children[1])
        return f"<m:sSub><m:e>{base}</m:e><m:sub>{sub}</m:sub></m:sSub>"

    if tag == "msubsup" and len(children) >= 3:
        base = _mathml_dict_to_omml(children[0])
        sub = _mathml_dict_to_omml(children[1])
        sup = _mathml_dict_to_omml(children[2])
        return f"<m:sSubSup><m:e>{base}</m:e><m:sub>{sub}</m:sub><m:sup>{sup}</m:sup></m:sSubSup>"

    if tag == "msqrt":
        inner = "".join(_mathml_dict_to_omml(c) for c in children)
        return f'<m:rad><m:radPr><m:degHide m:val="1"/></m:radPr><m:deg/><m:e>{inner}</m:e></m:rad>'

    return "".join(_mathml_dict_to_omml(c) for c in children) or (_omml_run(text, normal=True) if text else "")


def _extract_math_rows(mathml: dict[str, Any]) -> list[str]:
    """Return a list of OMML inner strings (one per line for aligned <mtable>, or one for single equation)."""
    def find_mtable(n: dict[str, Any]) -> dict[str, Any] | None:
        if n.get("tag") == "mtable":
            return n
        for c in n.get("children", []):
            res = find_mtable(c)
            if res is not None:
                return res
        return None

    mt = find_mtable(mathml)
    if mt is not None:
        rows: list[str] = []
        for tr in mt.get("children", []):
            if tr.get("tag") == "mtr":
                inner = "".join(_mathml_dict_to_omml(td) for td in tr.get("children", []))
                if inner.strip():
                    rows.append(inner)
        if rows:
            return rows

    single = _mathml_dict_to_omml(mathml)
    return [single] if single.strip() else []


def _enable_update_fields_on_open(doc: docx.Document) -> None:
    """Tell Word/LibreOffice to refresh TOC and PAGE fields automatically on open."""
    settings = doc.settings.element
    if settings.find(qn("w:updateFields")) is None:
        uf = OxmlElement("w:updateFields")
        uf.set(qn("w:val"), "true")
        settings.append(uf)

BLACK_RGB = RGBColor(0, 0, 0)
LINK_RGB = RGBColor(17, 85, 204)

ALIGN_MAP = {
    "START": WD_ALIGN_PARAGRAPH.LEFT,
    "LEFT": WD_ALIGN_PARAGRAPH.LEFT,
    "CENTER": WD_ALIGN_PARAGRAPH.CENTER,
    "END": WD_ALIGN_PARAGRAPH.RIGHT,
    "RIGHT": WD_ALIGN_PARAGRAPH.RIGHT,
    "JUSTIFIED": WD_ALIGN_PARAGRAPH.JUSTIFY,
    "JUSTIFY": WD_ALIGN_PARAGRAPH.JUSTIFY,
}


def _add_page_number_field(paragraph: docx.text.paragraph.Paragraph, font_name: str, size_pt: float) -> None:
    run = paragraph.add_run()
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.font.color.rgb = BLACK_RGB

    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")

    run._r.append(fld_begin)
    run._r.append(instr)
    run._r.append(fld_sep)
    run._r.append(fld_end)


def _set_section_geometry(
    section: docx.section.Section,
    style: dict[str, Any],
    landscape: bool = False,
) -> float:
    """Configure A4 Portrait or Landscape section margins and return usable width in cm."""
    paper = style.get("paperSize", "A4").upper()
    w_cm, h_cm = (21.0, 29.7) if paper == "A4" else (21.59, 27.94)

    if landscape:
        section.orientation = WD_ORIENT.LANDSCAPE
        section.page_width = Cm(h_cm)
        section.page_height = Cm(w_cm)
        ml = float(style.get("landscapeMarginLeftCm", 1.8))
        mr = float(style.get("landscapeMarginRightCm", 1.4))
        mt = float(style.get("landscapeMarginTopCm", 1.4))
        mb = float(style.get("landscapeMarginBottomCm", 1.4))
        usable = h_cm - ml - mr
    else:
        section.orientation = WD_ORIENT.PORTRAIT
        section.page_width = Cm(w_cm)
        section.page_height = Cm(h_cm)
        ml = float(style.get("marginLeftCm", 2.54))
        mr = float(style.get("marginRightCm", 2.54))
        mt = float(style.get("marginTopCm", 2.54))
        mb = float(style.get("marginBottomCm", 2.54))
        usable = w_cm - ml - mr

    section.left_margin = Cm(ml)
    section.right_margin = Cm(mr)
    section.top_margin = Cm(mt)
    section.bottom_margin = Cm(mb)
    return usable


def _set_cell_borders(
    cell: Any,
    top: str = "none",
    bottom: str = "none",
    left: str = "none",
    right: str = "none",
    top_sz: str = "12",
    bot_sz: str = "12",
) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    old = tcPr.find(qn("w:tcBorders"))
    if old is not None:
        tcPr.remove(old)
    xml = f'<w:tcBorders {nsdecls("w")}>\n'
    for side, val, sz in [("top", top, top_sz), ("left", left, "4"), ("bottom", bottom, bot_sz), ("right", right, "4")]:
        if val == "none":
            xml += f'  <w:{side} w:val="none"/>\n'
        else:
            xml += f'  <w:{side} w:val="{val}" w:sz="{sz}" w:space="0" w:color="000000"/>\n'
    xml += "</w:tcBorders>"
    tcPr.append(parse_xml(xml))


def _set_cell_margins(cell: Any, top: int = 55, bottom: int = 55, left: int = 80, right: int = 80) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    old = tcPr.find(qn("w:tcMar"))
    if old is not None:
        tcPr.remove(old)
    tcPr.append(
        parse_xml(
            f'<w:tcMar {nsdecls("w")}>'
            f'<w:top w:w="{top}" w:type="dxa"/>'
            f'<w:left w:w="{left}" w:type="dxa"/>'
            f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
            f'<w:right w:w="{right}" w:type="dxa"/>'
            f"</w:tcMar>"
        )
    )


def _set_cell_width_cm(cell: Any, width_cm: float) -> None:
    w_dxa = max(200, int(round(width_cm * 566.929)))
    tcPr = cell._tc.get_or_add_tcPr()
    old = tcPr.find(qn("w:tcW"))
    if old is not None:
        tcPr.remove(old)
    tcPr.append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="{w_dxa}" w:type="dxa"/>'))


def _set_row_flags(row: Any, is_header: bool = False) -> None:
    trPr = row._tr.get_or_add_trPr()
    trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
    if is_header:
        trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))


def _emit_rich_runs(
    p: docx.text.paragraph.Paragraph,
    text: str,
    spans: list[TextSpan],
    font_name: str,
    size_pt: float,
    base_bold: bool = False,
    base_italic: bool = False,
) -> None:
    """Split text along exact span boundaries and emit styled python-docx runs."""
    if not text:
        return
    if not spans:
        r = p.add_run(text)
        r.font.name = font_name
        r.font.size = Pt(size_pt)
        r.font.color.rgb = BLACK_RGB
        r.bold = base_bold
        r.italic = base_italic
        return

    cuts = {0, len(text)}
    for sp in spans:
        cuts.add(max(0, min(len(text), sp.start)))
        cuts.add(max(0, min(len(text), sp.end)))
    pts = sorted(cuts)

    for a, b in zip(pts, pts[1:]):
        if b <= a:
            continue
        seg = text[a:b]
        bold = base_bold
        italic = base_italic
        is_url = False
        is_sub = False
        is_sup = False
        for sp in spans:
            if sp.start <= a and b <= sp.end:
                bold = bold or sp.bold
                italic = italic or sp.italic
                if sp.url:
                    is_url = True
                if sp.subscript:
                    is_sub = True
                if sp.superscript:
                    is_sup = True
        r = p.add_run(seg)
        r.font.name = font_name
        r.font.size = Pt(size_pt)
        r.font.color.rgb = LINK_RGB if is_url else BLACK_RGB
        r.bold = bold
        r.italic = italic
        if is_sub:
            r.font.subscript = True
        elif is_sup:
            r.font.superscript = True
        if is_url:
            r.underline = True


class APA7DocxRenderer:
    def __init__(self, style: dict[str, Any]):
        self.style = style
        self.font = style.get("fontFamily", "Times New Roman")
        self.font_size = float(style.get("fontSizePt", 12.0))
        self.table_font_size = float(style.get("tableFontSizePt", 9.5))
        self.land_table_font_size = float(style.get("landscapeTableFontSizePt", 7.5))
        self.note_font_size = float(style.get("tableNoteFontSizePt", 9.5))
        self.line_spacing = float(style.get("lineSpacing", 2.0))
        self.table_line_spacing = float(style.get("tableLineSpacing", 1.1))
        self.alignment = ALIGN_MAP.get(style.get("paragraphAlignment", "START").upper(), WD_ALIGN_PARAGRAPH.LEFT)
        self.first_indent_cm = float(style.get("firstLineIndentCm", 1.27))
        self.hanging_indent_cm = float(style.get("hangingIndentCm", 1.27))
        self._tmp_files: list[Path] = []

    def _resolve_image_path(self, raw_path: str, page_num: int = 1) -> Path | None:
        p = Path(raw_path)
        if not p.exists():
            return None
        if p.suffix.lower() != ".pdf":
            return p
        # Rasterize requested PDF page to crisp PNG via PyMuPDF
        try:
            import pymupdf

            doc = pymupdf.open(str(p))
            idx = max(0, min(len(doc) - 1, page_num - 1))
            pix = doc[idx].get_pixmap(dpi=180)
            tf = tempfile.NamedTemporaryFile(suffix=".png", delete=False)
            tf.close()
            out_png = Path(tf.name)
            pix.save(str(out_png))
            self._tmp_files.append(out_png)
            return out_png
        except Exception as e:
            print(f"Warning: could not rasterize PDF image {p} (page {page_num}): {e}")
            return None

    def _configure_base_styles(self, doc: docx.Document) -> None:
        normal = doc.styles["Normal"]
        normal.font.name = self.font
        normal.font.size = Pt(self.font_size)
        normal.font.color.rgb = BLACK_RGB

        for lvl in range(1, 5):
            sname = f"Heading {lvl}"
            if sname in doc.styles:
                hs = doc.styles[sname]
                hs.font.name = self.font
                hs.font.size = Pt(self.font_size)
                hs.font.color.rgb = BLACK_RGB
                hs.font.bold = True
                hs.font.italic = lvl == 3

    def _render_table(self, doc: docx.Document, blk: DocBlock, usable_cm: float) -> None:
        num = blk.meta["number"]
        title = blk.meta["title"]
        rows: list[list[TableCell]] = blk.meta["rows"]
        note = blk.meta.get("note", "")
        is_land = bool(blk.meta.get("landscape", False))
        col_fr: list[float] = blk.meta.get("col_widths_fr", [])
        cell_size = self.land_table_font_size if is_land else self.table_font_size

        # Tabla N (bold) + Title (italic), flush-left, keep with next. Skipped for bare uncaptioned tables.
        if title:
            self._render_caption(doc, f"Tabla {num}", title)

        # Compute exact grid dimensions accounting for colspan
        num_rows = len(rows)
        num_cols = max((sum(c.colspan for c in r) for r in rows), default=1)
        if col_fr and len(col_fr) == num_cols:
            total_fr = sum(col_fr)
            col_widths_cm = [usable_cm * (fr / total_fr) for fr in col_fr]
        else:
            col_widths_cm = [usable_cm / num_cols] * num_cols

        tbl = doc.add_table(rows=num_rows, cols=num_cols)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False

        # Clear default table borders at table level
        tblPr = tbl._tbl.tblPr
        old_b = tblPr.find(qn("w:tblBorders"))
        if old_b is not None:
            tblPr.remove(old_b)
        tblPr.append(
            parse_xml(
                f'<w:tblBorders {nsdecls("w")}>'
                '<w:top w:val="none"/><w:left w:val="none"/>'
                '<w:bottom w:val="none"/><w:right w:val="none"/>'
                '<w:insideH w:val="none"/><w:insideV w:val="none"/>'
                "</w:tblBorders>"
            )
        )

        # Populate cells & handle colspan/rowspan merges
        occupied: set[tuple[int, int]] = set()
        for r_i, row_cells in enumerate(rows):
            is_first = r_i == 0
            is_last = r_i == num_rows - 1
            _set_row_flags(tbl.rows[r_i], is_header=is_first)

            c_cursor = 0
            for tc in row_cells:
                while (r_i, c_cursor) in occupied and c_cursor < num_cols:
                    c_cursor += 1
                if c_cursor >= num_cols:
                    break

                end_r = min(num_rows - 1, r_i + tc.rowspan - 1)
                end_c = min(num_cols - 1, c_cursor + tc.colspan - 1)

                for rr in range(r_i, end_r + 1):
                    for cc in range(c_cursor, end_c + 1):
                        occupied.add((rr, cc))

                cell = tbl.cell(r_i, c_cursor)
                if end_r > r_i or end_c > c_cursor:
                    cell = cell.merge(tbl.cell(end_r, end_c))

                span_width = sum(col_widths_cm[c_cursor : end_c + 1])
                _set_cell_width_cm(cell, span_width)
                _set_cell_margins(cell, top=40 if is_land else 55, bottom=40 if is_land else 55, left=55, right=55)

                top_b = "single" if is_first else "none"
                bot_b = "single" if (is_first or is_last or end_r == num_rows - 1) else "none"
                bot_sz = "8" if (is_first and not is_last) else "12"
                _set_cell_borders(cell, top=top_b, bottom=bot_b, top_sz="12", bot_sz=bot_sz)

                cell.text = ""
                cp = cell.paragraphs[0]
                cp.alignment = ALIGN_MAP.get(tc.align, WD_ALIGN_PARAGRAPH.LEFT)
                cp.paragraph_format.first_line_indent = Cm(0)
                cp.paragraph_format.space_before = Pt(1)
                cp.paragraph_format.space_after = Pt(1)
                cp.paragraph_format.line_spacing = self.table_line_spacing
                _emit_rich_runs(cp, tc.text, tc.spans, self.font, cell_size, base_bold=tc.is_header)

                c_cursor = end_c + 1

        if note:
            self._render_note(doc, note)

    def _render_caption(self, doc: docx.Document, label: str, title: str) -> None:
        """APA 7 caption above table/figure: bold label line, italic title line, keep-with-next."""
        p_num = doc.add_paragraph()
        p_num.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_num.paragraph_format.first_line_indent = Cm(0)
        p_num.paragraph_format.space_before = Pt(6)
        p_num.paragraph_format.space_after = Pt(1)
        p_num.paragraph_format.line_spacing = 1.15
        p_num.paragraph_format.keep_with_next = True
        _emit_rich_runs(p_num, label, [], self.font, self.font_size - 1, base_bold=True)

        p_tit = doc.add_paragraph()
        p_tit.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_tit.paragraph_format.first_line_indent = Cm(0)
        p_tit.paragraph_format.space_before = Pt(0)
        p_tit.paragraph_format.space_after = Pt(4)
        p_tit.paragraph_format.line_spacing = 1.15
        p_tit.paragraph_format.keep_with_next = True
        _emit_rich_runs(p_tit, title, [], self.font, self.font_size - 1, base_italic=True)

    def _render_note(self, doc: docx.Document, note: str) -> None:
        p_note = doc.add_paragraph()
        p_note.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_note.paragraph_format.first_line_indent = Cm(0)
        p_note.paragraph_format.space_before = Pt(3)
        p_note.paragraph_format.space_after = Pt(6)
        p_note.paragraph_format.line_spacing = 1.15
        _emit_rich_runs(
            p_note,
            f"Nota. {note}",
            [TextSpan(0, 5, italic=True)],
            self.font,
            self.note_font_size,
        )

    def _render_toc(self, doc: docx.Document, blk: DocBlock, usable_cm: float) -> None:
        if not self.style.get("includeToc", True):
            return
        title = blk.meta.get("title", "ÍNDICE DE CONTENIDOS")
        toc_type = blk.meta.get("toc_type", "contents")
        entries: list[tuple[int, str]] = blk.meta.get("entries", [])

        p_hdr = doc.add_paragraph()
        p_hdr.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_hdr.paragraph_format.first_line_indent = Cm(0)
        p_hdr.paragraph_format.space_before = Pt(6)
        p_hdr.paragraph_format.space_after = Pt(10)
        p_hdr.paragraph_format.line_spacing = 1.15
        _emit_rich_runs(p_hdr, title, [], self.font, 13.0, base_bold=True)

        # Insert dynamic Word TOC field for main Contents (auto-updates page numbers in Word/LibreOffice)
        if toc_type == "contents":
            p_fld = doc.add_paragraph()
            p_fld.paragraph_format.first_line_indent = Cm(0)
            p_fld.paragraph_format.space_before = Pt(0)
            p_fld.paragraph_format.space_after = Pt(2)
            r = p_fld.add_run()
            r.font.name = self.font
            r.font.size = Pt(11.0)
            r.font.color.rgb = BLACK_RGB
            fb = OxmlElement("w:fldChar")
            fb.set(qn("w:fldCharType"), "begin")
            fb.set(qn("w:dirty"), "true")
            it = OxmlElement("w:instrText")
            it.set(qn("xml:space"), "preserve")
            it.text = ' TOC \\o "1-3" \\h \\z \\u '
            fs = OxmlElement("w:fldChar")
            fs.set(qn("w:fldCharType"), "separate")
            fe = OxmlElement("w:fldChar")
            fe.set(qn("w:fldCharType"), "end")
            r._r.append(fb)
            r._r.append(it)
            r._r.append(fs)
            r._r.append(fe)

        # Render clean pre-populated entries with right-aligned dot leaders (visible immediately)
        for lvl, label in entries:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.left_indent = Cm((lvl - 1) * 0.55)
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.tab_stops.add_tab_stop(Cm(usable_cm), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
            _emit_rich_runs(p, f"{label}\t", [], self.font, 11.0, base_bold=(lvl == 1 and toc_type == "contents"))

    def _render_math_block(self, doc: docx.Document, blk: DocBlock) -> None:
        mathml = blk.meta.get("mathml")
        rows = _extract_math_rows(mathml) if isinstance(mathml, dict) else []
        if not rows:
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(6)
            _emit_rich_runs(p, blk.text, [], self.font, self.font_size, base_italic=True)
            return

        for idx, inner_omml in enumerate(rows):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.space_before = Pt(6 if idx == 0 else 2)
            p.paragraph_format.space_after = Pt(6 if idx == len(rows) - 1 else 2)
            p.paragraph_format.line_spacing = 1.15
            omml_xml = (
                f'<m:oMathPara xmlns:m="{M_NS}" xmlns:w="{W_NS}">'
                f"<m:oMath>{inner_omml}</m:oMath>"
                f"</m:oMathPara>"
            )
            p._p.append(parse_xml(omml_xml))

    def render(self, blocks: list[DocBlock], output_path: Path) -> Path:
        doc = docx.Document()
        self._configure_base_styles(doc)
        _enable_update_fields_on_open(doc)

        # Configure Section 0 (Portrait) + Top-right PAGE field starting page 2
        sec0 = doc.sections[0]
        usable_cm = _set_section_geometry(sec0, self.style, landscape=False)
        sec0.different_first_page_header_footer = bool(self.style.get("hideFirstPageNumber", True))
        hdr = sec0.header
        hp = hdr.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hp.paragraph_format.first_line_indent = Cm(0)
        _add_page_number_field(hp, self.font, 11.0)

        current_landscape = False

        try:
            for blk in blocks:
                if blk.kind == "section_break":
                    want_land = blk.meta.get("orientation", "PORTRAIT").upper() == "LANDSCAPE"
                    if want_land != current_landscape:
                        new_sec = doc.add_section(WD_SECTION.NEW_PAGE)
                        usable_cm = _set_section_geometry(new_sec, self.style, landscape=want_land)
                        new_sec.header.is_linked_to_previous = True
                        current_landscape = want_land
                    continue

                if blk.kind == "page_break":
                    doc.add_page_break()
                    continue

                if blk.kind == "image":
                    img_file = self._resolve_image_path(blk.meta.get("path", ""), int(blk.meta.get("page", 1)))
                    if img_file is not None:
                        if blk.meta.get("caption"):
                            self._render_caption(doc, f"Figura {blk.meta.get('number', '')}".strip(), blk.meta["caption"])
                        p_img = doc.add_paragraph()
                        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p_img.paragraph_format.first_line_indent = Cm(0)
                        p_img.paragraph_format.space_before = Pt(8)
                        p_img.paragraph_format.space_after = Pt(8)
                        if blk.meta.get("note"):
                            p_img.paragraph_format.keep_with_next = True
                        w_cm = min(float(blk.meta.get("width_cm", 14.0)), usable_cm)
                        p_img.add_run().add_picture(str(img_file), width=Cm(w_cm))
                        if blk.meta.get("note"):
                            self._render_note(doc, blk.meta["note"])
                    continue

                if blk.kind == "table_apa":
                    self._render_table(doc, blk, usable_cm)
                    continue

                if blk.kind == "toc":
                    self._render_toc(doc, blk, usable_cm)
                    continue

                if blk.kind == "math_block":
                    self._render_math_block(doc, blk)
                    continue

                if blk.kind == "cover_line":
                    p = doc.add_paragraph()
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p.paragraph_format.first_line_indent = Cm(0)
                    p.paragraph_format.space_before = Pt(2)
                    p.paragraph_format.space_after = Pt(4)
                    p.paragraph_format.line_spacing = 1.25
                    sz = float(blk.meta.get("size_pt", self.font_size))
                    _emit_rich_runs(p, blk.text, blk.spans, self.font, sz)
                    continue

                if blk.kind in ("h1", "h2", "h3", "h4"):
                    lvl = int(blk.kind[1])
                    p = doc.add_paragraph(style=f"Heading {lvl}")
                    p.paragraph_format.line_spacing = self.line_spacing
                    p.paragraph_format.keep_with_next = True
                    p.paragraph_format.space_before = Pt(10 if lvl == 1 else 6)
                    p.paragraph_format.space_after = Pt(4)
                    if lvl == 1:
                        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        p.paragraph_format.first_line_indent = Cm(0)
                    elif lvl in (2, 3):
                        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                        p.paragraph_format.first_line_indent = Cm(0)
                    else:
                        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                        p.paragraph_format.first_line_indent = Cm(self.first_indent_cm)
                    _emit_rich_runs(p, blk.text, [], self.font, self.font_size, base_bold=True, base_italic=(lvl == 3))
                    continue

                if blk.kind == "abstract":
                    p = doc.add_paragraph()
                    p.alignment = self.alignment
                    p.paragraph_format.first_line_indent = Cm(0)
                    p.paragraph_format.line_spacing = self.line_spacing
                    p.paragraph_format.space_before = Pt(0)
                    p.paragraph_format.space_after = Pt(0)
                    _emit_rich_runs(p, blk.text, blk.spans, self.font, self.font_size)
                    continue

                if blk.kind == "keywords":
                    p = doc.add_paragraph()
                    p.alignment = self.alignment
                    p.paragraph_format.first_line_indent = Cm(self.first_indent_cm)
                    p.paragraph_format.line_spacing = self.line_spacing
                    p.paragraph_format.space_before = Pt(0)
                    p.paragraph_format.space_after = Pt(0)
                    _emit_rich_runs(p, blk.text, blk.spans, self.font, self.font_size)
                    continue

                if blk.kind == "reference":
                    p = doc.add_paragraph()
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                    p.paragraph_format.left_indent = Cm(self.hanging_indent_cm)
                    p.paragraph_format.first_line_indent = Cm(-self.hanging_indent_cm)
                    p.paragraph_format.line_spacing = self.line_spacing
                    p.paragraph_format.space_before = Pt(0)
                    p.paragraph_format.space_after = Pt(0)
                    _emit_rich_runs(p, blk.text, blk.spans, self.font, self.font_size)
                    continue

                if blk.kind == "list_item":
                    lvl = int(blk.meta.get("level", 0))
                    ordered = bool(blk.meta.get("ordered", False))
                    prefix = f"{blk.meta.get('number', 1)}. " if ordered else ("◦ " if lvl > 0 else "• ")
                    p = doc.add_paragraph()
                    p.alignment = self.alignment
                    left_cm = self.first_indent_cm + (lvl * 0.63)
                    p.paragraph_format.left_indent = Cm(left_cm)
                    p.paragraph_format.first_line_indent = Cm(-0.5)
                    p.paragraph_format.line_spacing = self.line_spacing
                    p.paragraph_format.space_before = Pt(0)
                    p.paragraph_format.space_after = Pt(2)
                    shifted_spans = [
                        TextSpan(
                            s.start + len(prefix),
                            s.end + len(prefix),
                            bold=s.bold,
                            italic=s.italic,
                            url=s.url,
                            subscript=s.subscript,
                            superscript=s.superscript,
                        )
                        for s in blk.spans
                    ]
                    _emit_rich_runs(p, prefix + blk.text, shifted_spans, self.font, self.font_size)
                    continue

                # Default: paragraph
                p = doc.add_paragraph()
                p.alignment = self.alignment
                p.paragraph_format.first_line_indent = Cm(self.first_indent_cm)
                p.paragraph_format.line_spacing = self.line_spacing
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                _emit_rich_runs(p, blk.text, blk.spans, self.font, self.font_size)

            output_path.parent.mkdir(parents=True, exist_ok=True)
            doc.save(str(output_path))
            return output_path
        finally:
            for tf in self._tmp_files:
                tf.unlink(missing_ok=True)
            self._tmp_files.clear()
