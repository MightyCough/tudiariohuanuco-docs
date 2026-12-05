#!/usr/bin/env python3
"""
apa7pub.auditor - Automated APA 7 / UDH compliance auditor for generated DOCX files.
"""

from __future__ import annotations

from pathlib import Path

import docx
from docx.enum.section import WD_ORIENT
from docx.shared import RGBColor


def audit_docx(docx_path: Path) -> bool:
    doc = docx.Document(str(docx_path))
    num_paragraphs = len(doc.paragraphs)
    num_tables = len(doc.tables)
    num_drawings = len(doc._body._element.xpath(".//a:blip"))
    num_omml = len(doc._body._element.xpath(".//*[local-name()='oMath']"))
    num_sections = len(doc.sections)
    land_secs = [i for i, s in enumerate(doc.sections) if s.orientation == WD_ORIENT.LANDSCAPE]

    non_black_headings = 0
    heading_count = 0
    sub_runs = 0
    sup_runs = 0
    has_toc = False
    for p in doc.paragraphs:
        if "ÍNDICE DE CONTENIDOS" in p.text:
            has_toc = True
        if p.style.name.startswith("Heading") or p.style.name.startswith("Título"):
            heading_count += 1
            for r in p.runs:
                if r.font.color and r.font.color.rgb and r.font.color.rgb != RGBColor(0, 0, 0):
                    non_black_headings += 1
        for r in p.runs:
            if r.font.subscript:
                sub_runs += 1
            if r.font.superscript:
                sup_runs += 1

    print(f"=== APA 7 DOCX Audit: {docx_path.name} ===")
    print(f"  Paragraphs:          {num_paragraphs}")
    print(f"  Headings:            {heading_count} (non-black runs: {non_black_headings})")
    print(f"  Tables:              {num_tables}")
    print(f"  Embedded Images:     {num_drawings}")
    print(f"  OMML Equations:      {num_omml}")
    print(f"  Sub/Superscripts:    sub={sub_runs}, sup={sup_runs}")
    print(f"  TOC Included:        {has_toc}")
    print(f"  OpenXML Sections:    {num_sections} (Landscape indices: {land_secs})")
    for i, t in enumerate(doc.tables):
        w_cm = sum(t.cell(0, c).width.cm for c in range(len(t.columns)) if t.cell(0, c).width)
        print(f"    Table {i + 1}: {len(t.rows)}x{len(t.columns)} | total width={w_cm:.2f} cm")

    ok = non_black_headings == 0 and num_paragraphs > 0
    print(f"  Status:              {'PASS' if ok else 'FAIL'}")
    print("=" * 45)
    return ok
