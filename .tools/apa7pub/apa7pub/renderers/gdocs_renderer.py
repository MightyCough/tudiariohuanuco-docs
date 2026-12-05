#!/usr/bin/env python3
"""
apa7pub.renderers.gdocs_renderer - APA 7 Google Docs Renderer using unified DocBlock IR.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from apa7pub.ir import DocBlock, TableCell
from apa7pub.renderers.gdocs_client import GDocsClient

BLACK = {"color": {"rgbColor": {"red": 0.0, "green": 0.0, "blue": 0.0}}}
WHITE = {"color": {"rgbColor": {"red": 1.0, "green": 1.0, "blue": 1.0}}}
LINK_BLUE = {"color": {"rgbColor": {"red": 0.07, "green": 0.33, "blue": 0.8}}}
CM_TO_PT = 28.3465


def utf16_len(s: str) -> int:
    return len(s.encode("utf-16-le")) // 2


def _tstyle(font: str, size_pt: float, bold: bool = False, italic: bool = False) -> dict[str, Any]:
    return {
        "weightedFontFamily": {"fontFamily": font},
        "fontSize": {"magnitude": size_pt, "unit": "PT"},
        "bold": bold,
        "italic": italic,
        "foregroundColor": BLACK,
    }


class APA7GDocsRenderer:
    def __init__(self, client: GDocsClient, style: dict[str, Any]):
        self.client = client
        self.style = style
        self.font = style.get("fontFamily", "Times New Roman")
        self.font_size = float(style.get("fontSizePt", 12.0))
        self.table_font_size = float(style.get("tableFontSizePt", 10.0))
        self.note_font_size = float(style.get("tableNoteFontSizePt", 10.0))
        self.line_spacing = float(style.get("lineSpacing", 2.0)) * 100.0
        self.table_line_spacing = float(style.get("tableLineSpacing", 1.15)) * 100.0
        align = style.get("paragraphAlignment", "START").upper()
        self.alignment = "JUSTIFIED" if align in ("JUSTIFIED", "JUSTIFY") else "START"
        self.first_indent_pt = float(style.get("firstLineIndentCm", 1.27)) * CM_TO_PT
        self.hanging_indent_pt = float(style.get("hangingIndentCm", 1.27)) * CM_TO_PT

    def _end_idx(self) -> int:
        doc = self.client.get_document()
        return doc["body"]["content"][-1]["endIndex"] - 1

    def _apply_doc_style(self) -> None:
        paper = self.style.get("paperSize", "A4").upper()
        w_pt, h_pt = (595.28, 841.89) if paper == "A4" else (612.0, 792.0)
        self.client.batch_update([
            {
                "updateDocumentStyle": {
                    "documentStyle": {
                        "pageSize": {"width": {"magnitude": w_pt, "unit": "PT"}, "height": {"magnitude": h_pt, "unit": "PT"}},
                        "marginTop": {"magnitude": float(self.style.get("marginTopCm", 2.54)) * CM_TO_PT, "unit": "PT"},
                        "marginBottom": {"magnitude": float(self.style.get("marginBottomCm", 2.54)) * CM_TO_PT, "unit": "PT"},
                        "marginLeft": {"magnitude": float(self.style.get("marginLeftCm", 2.54)) * CM_TO_PT, "unit": "PT"},
                        "marginRight": {"magnitude": float(self.style.get("marginRightCm", 2.54)) * CM_TO_PT, "unit": "PT"},
                        "useFirstPageHeaderFooter": bool(self.style.get("hideFirstPageNumber", True)),
                        "pageNumberStart": 1,
                    },
                    "fields": "pageSize,marginTop,marginBottom,marginLeft,marginRight,useFirstPageHeaderFooter,pageNumberStart",
                }
            }
        ])

    def _flush_segment(self, blocks: list[DocBlock]) -> None:
        if not blocks:
            return
        start = self._end_idx()
        cursor = start
        reqs: list[dict[str, Any]] = []
        ranges: list[tuple[DocBlock, int, int, int]] = []

        for blk in blocks:
            if blk.kind == "list_item":
                lvl = int(blk.meta.get("level", 0))
                prefix = f"{blk.meta.get('number', 1)}. " if blk.meta.get("ordered") else ("◦ " if lvl > 0 else "• ")
                full_text = prefix + blk.text + "\n"
                p_u16 = utf16_len(prefix)
            else:
                full_text = blk.text + "\n"
                p_u16 = 0
            reqs.append({"insertText": {"location": {"index": cursor}, "text": full_text}})
            blen = utf16_len(full_text)
            ranges.append((blk, cursor, cursor + blen, p_u16))
            cursor += blen

        for blk, s, e, p_u16 in ranges:
            p_style: dict[str, Any] = {
                "lineSpacing": self.line_spacing,
                "spaceAbove": {"magnitude": 0, "unit": "PT"},
                "spaceBelow": {"magnitude": 0, "unit": "PT"},
            }
            t_style = _tstyle(self.font, self.font_size)

            if blk.kind == "cover_line":
                p_style.update({"alignment": "CENTER", "indentFirstLine": {"magnitude": 0, "unit": "PT"}, "lineSpacing": 150})
                t_style["fontSize"] = {"magnitude": float(blk.meta.get("size_pt", self.font_size)), "unit": "PT"}
            elif blk.kind in ("h1", "h2", "h3", "h4"):
                lvl = int(blk.kind[1])
                p_style["namedStyleType"] = f"HEADING_{lvl}"
                p_style["alignment"] = "CENTER" if lvl == 1 else "START"
                p_style["indentFirstLine"] = {"magnitude": self.first_indent_pt if lvl == 4 else 0, "unit": "PT"}
                p_style["indentStart"] = {"magnitude": 0, "unit": "PT"}
                p_style["keepWithNext"] = True
                t_style["bold"] = True
                t_style["italic"] = lvl == 3
            elif blk.kind == "abstract":
                p_style.update({"namedStyleType": "NORMAL_TEXT", "alignment": self.alignment, "indentFirstLine": {"magnitude": 0, "unit": "PT"}})
            elif blk.kind == "reference":
                p_style.update({
                    "namedStyleType": "NORMAL_TEXT",
                    "alignment": "START",
                    "indentStart": {"magnitude": self.hanging_indent_pt, "unit": "PT"},
                    "indentFirstLine": {"magnitude": 0, "unit": "PT"},
                })
            elif blk.kind == "list_item":
                lvl = int(blk.meta.get("level", 0))
                ind = self.first_indent_pt + (lvl * 18.0)
                p_style.update({
                    "namedStyleType": "NORMAL_TEXT",
                    "alignment": self.alignment,
                    "indentStart": {"magnitude": ind, "unit": "PT"},
                    "indentFirstLine": {"magnitude": max(0, ind - 18.0), "unit": "PT"},
                })
            else:
                p_style.update({
                    "namedStyleType": "NORMAL_TEXT",
                    "alignment": self.alignment,
                    "indentFirstLine": {"magnitude": self.first_indent_pt, "unit": "PT"},
                    "indentStart": {"magnitude": 0, "unit": "PT"},
                })

            reqs.append({"updateParagraphStyle": {"range": {"startIndex": s, "endIndex": e}, "paragraphStyle": p_style, "fields": ",".join(p_style.keys())}})
            if e - 1 > s:
                reqs.append({"updateTextStyle": {"range": {"startIndex": s, "endIndex": e - 1}, "textStyle": t_style, "fields": "weightedFontFamily,fontSize,bold,italic,foregroundColor"}})

            for sp in blk.spans:
                ss = s + p_u16 + utf16_len(blk.text[: sp.start])
                se = s + p_u16 + utf16_len(blk.text[: sp.end])
                if se <= ss:
                    continue
                ist: dict[str, Any] = {}
                flds: list[str] = []
                if sp.bold:
                    ist["bold"] = True
                    flds.append("bold")
                if sp.italic:
                    ist["italic"] = True
                    flds.append("italic")
                if sp.subscript:
                    ist["baselineOffset"] = "SUBSCRIPT"
                    flds.append("baselineOffset")
                elif sp.superscript:
                    ist["baselineOffset"] = "SUPERSCRIPT"
                    flds.append("baselineOffset")
                if sp.url:
                    ist["link"] = {"url": sp.url}
                    ist["foregroundColor"] = LINK_BLUE
                    flds.extend(["link", "foregroundColor"])
                if flds:
                    reqs.append({"updateTextStyle": {"range": {"startIndex": ss, "endIndex": se}, "textStyle": ist, "fields": ",".join(flds)}})

        self.client.batch_update(reqs)

    def _insert_table(self, blk: DocBlock) -> None:
        num = blk.meta["number"]
        title = blk.meta["title"]
        rows: list[list[TableCell]] = blk.meta["rows"]
        note = blk.meta.get("note", "")

        curr = self._end_idx()
        if title:
            self._insert_caption(f"Tabla {num}", title)

        num_rows = len(rows)
        num_cols = max((sum(c.colspan for c in r) for r in rows), default=1)
        curr = self._end_idx()
        self.client.batch_update([{"insertTable": {"rows": num_rows, "columns": num_cols, "location": {"index": curr}}}])

        doc = self.client.get_document()
        tbl_el = next(el for el in doc["body"]["content"] if "table" in el and el["startIndex"] >= curr)
        t_start = tbl_el["startIndex"]

        # Populate cells (reverse index order)
        inserts: list[tuple[int, str]] = []
        merges: list[dict[str, Any]] = []
        for r_i, r_cells in enumerate(rows):
            c_cur = 0
            for tc in r_cells:
                if c_cur >= num_cols:
                    break
                c_idx = tbl_el["table"]["tableRows"][r_i]["tableCells"][c_cur]["content"][0]["startIndex"]
                if tc.text:
                    inserts.append((c_idx, tc.text))
                if tc.colspan > 1 or tc.rowspan > 1:
                    merges.append({
                        "mergeTableCells": {
                            "tableRange": {
                                "tableCellLocation": {"tableStartLocation": {"index": t_start}, "rowIndex": r_i, "columnIndex": c_cur},
                                "rowSpan": tc.rowspan,
                                "columnSpan": tc.colspan,
                            }
                        }
                    })
                c_cur += tc.colspan

        inserts.sort(key=lambda x: x[0], reverse=True)
        self.client.batch_update([{"insertText": {"location": {"index": i}, "text": t}} for i, t in inserts])
        if merges:
            self.client.batch_update(merges)

        # Style cells + APA 7 borders
        doc = self.client.get_document()
        tbl_el = next(el for el in doc["body"]["content"] if "table" in el and el["startIndex"] >= curr)
        sreqs: list[dict[str, Any]] = []
        for r_i, row in enumerate(tbl_el["table"]["tableRows"]):
            for cell in row["tableCells"]:
                cs = cell["content"][0]["startIndex"]
                ce = cell["content"][-1]["endIndex"]
                sreqs.append({"updateParagraphStyle": {"range": {"startIndex": cs, "endIndex": ce}, "paragraphStyle": {"alignment": "START", "indentFirstLine": {"magnitude": 0, "unit": "PT"}, "lineSpacing": self.table_line_spacing, "spaceAbove": {"magnitude": 0, "unit": "PT"}, "spaceBelow": {"magnitude": 0, "unit": "PT"}}, "fields": "alignment,indentFirstLine,lineSpacing,spaceAbove,spaceBelow"}})
                if ce - 1 > cs:
                    sreqs.append({"updateTextStyle": {"range": {"startIndex": cs, "endIndex": ce - 1}, "textStyle": _tstyle(self.font, self.table_font_size, bold=(r_i == 0)), "fields": "weightedFontFamily,fontSize,bold,italic,foregroundColor"}})

        nb = {"width": {"magnitude": 0, "unit": "PT"}, "dashStyle": "SOLID", "color": WHITE}
        tb = {"width": {"magnitude": 1.5, "unit": "PT"}, "dashStyle": "SOLID", "color": BLACK}
        hb = {"width": {"magnitude": 1.0, "unit": "PT"}, "dashStyle": "SOLID", "color": BLACK}
        sreqs.extend([
            {"updateTableCellStyle": {"tableCellStyle": {"borderLeft": nb, "borderRight": nb, "borderTop": nb, "borderBottom": nb, "paddingTop": {"magnitude": 4, "unit": "PT"}, "paddingBottom": {"magnitude": 4, "unit": "PT"}, "paddingLeft": {"magnitude": 6, "unit": "PT"}, "paddingRight": {"magnitude": 6, "unit": "PT"}, "backgroundColor": WHITE}, "fields": "borderLeft,borderRight,borderTop,borderBottom,paddingTop,paddingBottom,paddingLeft,paddingRight,backgroundColor", "tableRange": {"tableCellLocation": {"tableStartLocation": {"index": tbl_el["startIndex"]}, "rowIndex": 0, "columnIndex": 0}, "rowSpan": num_rows, "columnSpan": num_cols}}},
            {"updateTableCellStyle": {"tableCellStyle": {"borderTop": tb, "borderBottom": hb}, "fields": "borderTop,borderBottom", "tableRange": {"tableCellLocation": {"tableStartLocation": {"index": tbl_el["startIndex"]}, "rowIndex": 0, "columnIndex": 0}, "rowSpan": 1, "columnSpan": num_cols}}},
            {"updateTableCellStyle": {"tableCellStyle": {"borderBottom": tb}, "fields": "borderBottom", "tableRange": {"tableCellLocation": {"tableStartLocation": {"index": tbl_el["startIndex"]}, "rowIndex": num_rows - 1, "columnIndex": 0}, "rowSpan": 1, "columnSpan": num_cols}}},
            {"updateTableRowStyle": {"tableStartLocation": {"index": tbl_el["startIndex"]}, "rowIndices": [0], "tableRowStyle": {"preventOverflow": True}, "fields": "preventOverflow"}},
        ])
        self.client.batch_update(sreqs)

        if note:
            self._insert_note(note)

    def _insert_caption(self, label: str, title: str) -> None:
        curr = self._end_idx()
        lt, tt = f"{label}\n", f"{title}\n"
        ll, tl = utf16_len(lt), utf16_len(tt)
        self.client.batch_update([
            {"insertText": {"location": {"index": curr}, "text": lt + tt}},
            {"updateParagraphStyle": {"range": {"startIndex": curr, "endIndex": curr + ll + tl}, "paragraphStyle": {"namedStyleType": "NORMAL_TEXT", "alignment": "START", "indentFirstLine": {"magnitude": 0, "unit": "PT"}, "lineSpacing": self.line_spacing, "keepWithNext": True}, "fields": "namedStyleType,alignment,indentFirstLine,lineSpacing,keepWithNext"}},
            {"updateTextStyle": {"range": {"startIndex": curr, "endIndex": curr + ll - 1}, "textStyle": _tstyle(self.font, self.font_size, bold=True), "fields": "weightedFontFamily,fontSize,bold,italic,foregroundColor"}},
            {"updateTextStyle": {"range": {"startIndex": curr + ll, "endIndex": curr + ll + tl - 1}, "textStyle": _tstyle(self.font, self.font_size, italic=True), "fields": "weightedFontFamily,fontSize,bold,italic,foregroundColor"}},
        ])

    def _insert_note(self, note: str) -> None:
        curr = self._end_idx()
        fn = f"Nota. {note}\n"
        nl = utf16_len(fn)
        self.client.batch_update([
            {"insertText": {"location": {"index": curr}, "text": fn}},
            {"updateParagraphStyle": {"range": {"startIndex": curr, "endIndex": curr + nl}, "paragraphStyle": {"namedStyleType": "NORMAL_TEXT", "alignment": "START", "indentFirstLine": {"magnitude": 0, "unit": "PT"}, "lineSpacing": self.line_spacing}, "fields": "namedStyleType,alignment,indentFirstLine,lineSpacing"}},
            {"updateTextStyle": {"range": {"startIndex": curr, "endIndex": curr + 5}, "textStyle": _tstyle(self.font, self.note_font_size, italic=True), "fields": "weightedFontFamily,fontSize,bold,italic,foregroundColor"}},
            {"updateTextStyle": {"range": {"startIndex": curr + 5, "endIndex": curr + nl - 1}, "textStyle": _tstyle(self.font, self.note_font_size), "fields": "weightedFontFamily,fontSize,bold,italic,foregroundColor"}},
        ])

    def render(self, blocks: list[DocBlock]) -> None:
        replace_h = self.client.cfg.get("replaceFromHeading", "").strip()
        if replace_h:
            self.client.clear_from_heading(replace_h)
        else:
            self.client.clear_document_body()

        self._apply_doc_style()
        seg: list[DocBlock] = []
        for blk in blocks:
            if blk.kind in ("section_break", "toc"):
                continue
            if blk.kind == "math_block":
                blk.kind = "cover_line"
                seg.append(blk)
                continue
            if blk.kind == "table_apa":
                self._flush_segment(seg)
                seg = []
                self._insert_table(blk)
            elif blk.kind == "page_break":
                self._flush_segment(seg)
                seg = []
                self.client.batch_update([{"insertPageBreak": {"location": {"index": self._end_idx()}}}])
            elif blk.kind == "image":
                self._flush_segment(seg)
                seg = []
                img_p = Path(blk.meta.get("path", ""))
                if img_p.exists() and img_p.suffix.lower() != ".pdf":
                    if blk.meta.get("caption"):
                        self._insert_caption(f"Figura {blk.meta.get('number', '')}".strip(), blk.meta["caption"])
                    try:
                        url = self.client.upload_image(img_p)
                    except Exception as exc:  # image upload is opt-in
                        print(f"[GDOCS] Skipped image {img_p.name}: {exc}")
                        continue
                    w_pt = float(blk.meta.get("width_cm", 3.2)) * CM_TO_PT
                    c = self._end_idx()
                    self.client.batch_update([
                        {"insertInlineImage": {"location": {"index": c}, "uri": url, "objectSize": {"width": {"magnitude": w_pt, "unit": "PT"}}}},
                        {"insertText": {"location": {"index": c + 1}, "text": "\n"}},
                        {"updateParagraphStyle": {"range": {"startIndex": c, "endIndex": c + 2}, "paragraphStyle": {"alignment": "CENTER", "indentFirstLine": {"magnitude": 0, "unit": "PT"}}, "fields": "alignment,indentFirstLine"}},
                    ])
                    if blk.meta.get("note"):
                        self._insert_note(blk.meta["note"])
            else:
                seg.append(blk)
        self._flush_segment(seg)
