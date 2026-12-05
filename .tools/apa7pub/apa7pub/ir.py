#!/usr/bin/env python3
"""
apa7pub.ir - Unified Intermediate Representation (IR) for APA 7 academic publishing.
Independent of input format (Typst / Markdown) and output backend (DOCX / Google Docs / PDF).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class TextSpan:
    start: int
    end: int
    bold: bool = False
    italic: bool = False
    underline: bool = False
    url: str | None = None
    superscript: bool = False
    subscript: bool = False


@dataclass
class TableCell:
    text: str
    spans: list[TextSpan] = field(default_factory=list)
    colspan: int = 1
    rowspan: int = 1
    is_header: bool = False
    align: str = "LEFT"  # LEFT | CENTER | RIGHT


@dataclass
class DocBlock:
    """
    Canonical block kinds:
      - section_break: meta={"orientation": "PORTRAIT"|"LANDSCAPE"}
      - page_break
      - cover_line: text, spans, meta={"size_pt": float, "space_after_pt": float}
      - image: meta={"path": str, "page": int, "width_cm": float, "caption": str, "note": str, "is_cover_logo": bool}
      - h1, h2, h3, h4: text
      - paragraph, abstract, keywords, reference: text, spans
      - list_item: text, spans, meta={"ordered": bool, "number": int, "level": int}
      - table_apa: text=title, meta={"number": int, "title": str, "rows": list[list[TableCell]], "note": str, "landscape": bool, "col_widths_fr": list[float]}
    """
    kind: str
    text: str = ""
    spans: list[TextSpan] = field(default_factory=list)
    meta: dict[str, Any] = field(default_factory=dict)
