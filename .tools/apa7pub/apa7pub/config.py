#!/usr/bin/env python3
"""
apa7pub.config - Declarative configuration and APA 7 / UDH institutional profiles.
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any

PROFILES: dict[str, dict[str, Any]] = {
    "apa7_strict": {
        "paperSize": "A4",
        "marginTopCm": 2.54,
        "marginBottomCm": 2.54,
        "marginLeftCm": 2.54,
        "marginRightCm": 2.54,
        "landscapeMarginTopCm": 1.8,
        "landscapeMarginBottomCm": 1.8,
        "landscapeMarginLeftCm": 2.0,
        "landscapeMarginRightCm": 1.8,
        "fontFamily": "Times New Roman",
        "fontSizePt": 12.0,
        "tableFontSizePt": 9.5,
        "landscapeTableFontSizePt": 8.0,
        "tableNoteFontSizePt": 9.5,
        "lineSpacing": 2.0,
        "tableLineSpacing": 1.15,
        "paragraphAlignment": "START",
        "firstLineIndentCm": 1.27,
        "hangingIndentCm": 1.27,
        "hideFirstPageNumber": True,
        "includeToc": True,
    },
    "udh_tesis": {
        "paperSize": "A4",
        "marginTopCm": 2.54,
        "marginBottomCm": 2.54,
        "marginLeftCm": 3.0,
        "marginRightCm": 2.54,
        "landscapeMarginTopCm": 1.4,
        "landscapeMarginBottomCm": 1.4,
        "landscapeMarginLeftCm": 1.8,
        "landscapeMarginRightCm": 1.4,
        "fontFamily": "Liberation Serif",
        "fontSizePt": 12.0,
        "tableFontSizePt": 9.0,
        "landscapeTableFontSizePt": 7.5,
        "tableNoteFontSizePt": 9.0,
        "lineSpacing": 1.5,
        "tableLineSpacing": 1.05,
        "paragraphAlignment": "JUSTIFIED",
        "firstLineIndentCm": 1.27,
        "hangingIndentCm": 1.27,
        "hideFirstPageNumber": True,
        "includeToc": True,
    },
    "udh_informe": {
        "paperSize": "A4",
        "marginTopCm": 2.54,
        "marginBottomCm": 2.54,
        "marginLeftCm": 2.54,
        "marginRightCm": 2.54,
        "landscapeMarginTopCm": 1.5,
        "landscapeMarginBottomCm": 1.5,
        "landscapeMarginLeftCm": 2.0,
        "landscapeMarginRightCm": 1.5,
        "fontFamily": "Times New Roman",
        "fontSizePt": 12.0,
        "tableFontSizePt": 10.0,
        "landscapeTableFontSizePt": 8.5,
        "tableNoteFontSizePt": 10.0,
        "lineSpacing": 2.0,
        "tableLineSpacing": 1.15,
        "paragraphAlignment": "START",
        "firstLineIndentCm": 1.27,
        "hangingIndentCm": 1.27,
        "hideFirstPageNumber": True,
        "includeToc": True,
    },
}


def load_project_config(config_path: Path) -> dict[str, Any]:
    """Load apa7pub.json and merge selected profile with project overrides."""
    if not config_path.exists():
        raise FileNotFoundError(f"Config not found: {config_path}")
    with open(config_path, "r", encoding="utf-8") as f:
        raw = json.load(f)

    profile_name = raw.get("profile", "apa7_strict")
    if profile_name not in PROFILES:
        raise ValueError(f"Unknown profile '{profile_name}'. Valid: {list(PROFILES.keys())}")

    merged_style = copy.deepcopy(PROFILES[profile_name])
    merged_style.update(raw.get("overrides", {}))
    raw["style"] = merged_style
    return raw


def save_project_config(config_path: Path, config: dict[str, Any]) -> None:
    to_save = {k: v for k, v in config.items() if k != "style"}
    with open(config_path, "w", encoding="utf-8") as f:
        json.dump(to_save, f, indent=2, ensure_ascii=False)
        f.write("\n")


def create_default_config(profile: str = "apa7_strict", source: str = "main.typ") -> dict[str, Any]:
    return {
        "profile": profile,
        "source": source,
        "sourceFiles": [],
        "renumberTablesSequentially": False,
        "outputs": {
            "docx": "output_apa7.docx",
            "pdf": "output_apa7.pdf",
            "gdocs": {
                "documentId": "",
                "documentTitle": "Documento APA 7",
                "replaceFromHeading": "",
                "auth": {"mode": "oauth", "tokenFile": "~/.apa7pub/gdocs_token.json"},
                "shareImagesPublicly": False,
                "imageCache": {},
            },
        },
        "overrides": {},
    }
