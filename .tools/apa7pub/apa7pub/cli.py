#!/usr/bin/env python3
"""
apa7pub.cli - Unified CLI for APA 7 Academic Publishing (DOCX, Google Docs, PDF).
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import tempfile
import sys
from collections import Counter
from pathlib import Path

from apa7pub.auditor import audit_docx
from apa7pub.config import PROFILES, create_default_config, load_project_config, save_project_config
from apa7pub.ir import DocBlock
from apa7pub.parsers.markdown import parse_markdown_document
from apa7pub.parsers.typst_html import parse_typst_project
from apa7pub.renderers.docx_renderer import APA7DocxRenderer
from apa7pub.renderers.gdocs_client import GDocsClient
from apa7pub.renderers.gdocs_renderer import APA7GDocsRenderer


def _find_soffice() -> str | None:
    found = shutil.which("soffice") or shutil.which("libreoffice")
    if found:
        return found
    for root in (os.environ.get("ProgramFiles"), os.environ.get("ProgramFiles(x86)"), "/Applications/LibreOffice.app/Contents/MacOS"):
        for sub in ("LibreOffice/program/soffice.exe", "soffice"):
            if root and Path(root, sub).is_file():
                return str(Path(root, sub))
    return None


def _inside(base: Path, rel: str) -> Path:
    """Resolve rel under base; refuse absolute paths or escapes (../)."""
    p = (base / rel).resolve()
    if Path(rel).is_absolute() or not p.is_relative_to(base.resolve()):
        raise ValueError(f"Path '{rel}' must be relative and inside the project folder.")
    return p


def _load_blocks(cfg: dict, cfg_dir: Path) -> tuple[list[Path], list[DocBlock]]:
    src_files = cfg.get("sourceFiles") or []
    paths = [_inside(cfg_dir, p) for p in (src_files or [cfg["source"]])]

    blocks: list[DocBlock] = []
    for idx, p in enumerate(paths):
        if idx > 0:
            blocks.append(DocBlock(kind="page_break"))
        if p.suffix.lower() == ".md":
            blocks.extend(parse_markdown_document(p))
        else:
            blocks.extend(parse_typst_project(p))

    if cfg.get("renumberTablesSequentially", False):
        t = 1
        for b in blocks:
            if b.kind == "table_apa":
                b.meta["number"] = t
                t += 1
    f = 0
    for b in blocks:
        if b.kind == "image" and b.meta.get("caption") and not b.meta.get("number"):
            f += 1
            b.meta["number"] = f
    if cfg.get("renumberTablesSequentially", False):
        f = 1
        for b in blocks:
            if b.kind == "image" and b.meta.get("caption") and paths[0].suffix.lower() == ".md":
                b.meta["number"] = f
                f += 1
    return paths, blocks


PKG = Path(__file__).resolve().parent

AGENT_DIRS = {
    "claude": ".claude/skills",
    "codex": ".codex/skills",
    "gemini": ".gemini/skills",
    "agents": ".agents/skills",
}


def cmd_install_skill(args: argparse.Namespace) -> int:
    for agent in (list(AGENT_DIRS) if args.agent == "all" else [args.agent]):
        dest = Path.home() / AGENT_DIRS[agent] / "apa7pub"
        dest.mkdir(parents=True, exist_ok=True)
        shutil.copy2(PKG / "skill" / "SKILL.md", dest / "SKILL.md")
        print(f"Skill installed: {dest}")
    return 0


def cmd_gdocs_login(args: argparse.Namespace) -> int:
    from apa7pub.gdocs_auth import login
    print(f"Token saved: {login(Path(args.client_secret_file), args.token_file)}")
    return 0


def cmd_init(args: argparse.Namespace) -> int:
    if args.example:
        src = PKG / "examples" / args.example
        if not src.is_dir():
            print(f"Unknown example '{args.example}'. Available: {', '.join(p.name for p in (PKG / 'examples').iterdir())}")
            return 1
        dest = Path(args.dir).resolve()
        shutil.copytree(src, dest, dirs_exist_ok=True)
        print(f"Example copied to {dest}. Next: cd there && apa7pub build --target docx")
        return 0
    out = Path(args.config).resolve()
    cfg = create_default_config(profile=args.profile, source=args.source)
    save_project_config(out, cfg)
    print(f"Created {out} (profile={args.profile}, source={args.source})")
    return 0


def cmd_build(args: argparse.Namespace) -> int:
    cfg_path = Path(args.config).resolve()
    cfg_dir = cfg_path.parent
    cfg = load_project_config(cfg_path)
    paths, blocks = _load_blocks(cfg, cfg_dir)

    counts = Counter(b.kind for b in blocks)
    print(f"=== apa7pub ({cfg.get('profile')}) ===")
    print(f"Sources:      {', '.join(p.name for p in paths)}")
    print(f"Total blocks: {len(blocks)}")
    for k, v in sorted(counts.items()):
        print(f"  {k:<14}: {v}")

    if args.dry_run:
        tables = [b for b in blocks if b.kind == "table_apa"]
        print(f"\nTables ({len(tables)}):")
        for t in tables:
            land = " [LANDSCAPE]" if t.meta.get("landscape") else ""
            label = f"Tabla {t.meta['number']}: {t.meta['title']}" if t.meta.get("title") else "(tabla sin título APA)"
            print(f"  {label}{land} ({len(t.meta['rows'])} rows)")
        figs = [b for b in blocks if b.kind == "image" and b.meta.get("caption")]
        print(f"\nFigures ({len(figs)}):")
        for f in figs:
            print(f"  Figura {f.meta.get('number', '')}: {f.meta['caption']}")
        print("Dry-run complete.")
        return 0

    targets = ["docx", "pdf"] if args.target == "all" else [args.target]

    pdf_from_docx = "pdf" in targets and not any(p.suffix.lower() == ".typ" for p in paths)
    if "pdf" in targets and not pdf_from_docx:
        for p in paths:
            if p.suffix.lower() == ".typ":
                out_pdf = _inside(cfg_dir, cfg.get("outputs", {}).get("pdf", p.with_suffix(".pdf").name))
                print(f"[PDF] Compiling {p.name} -> {out_pdf.name}...")
                out_pdf.parent.mkdir(parents=True, exist_ok=True)
                subprocess.run(["typst", "compile", str(p), str(out_pdf)], check=True)
                print(f"[PDF] Generated: {out_pdf}")

    if "docx" in targets or pdf_from_docx:
        out_docx = _inside(cfg_dir, cfg.get("outputs", {}).get("docx", "output_apa7.docx"))
        print(f"[DOCX] Rendering {out_docx.name}...")
        out_docx.parent.mkdir(parents=True, exist_ok=True)
        renderer = APA7DocxRenderer(cfg["style"])
        renderer.render(blocks, out_docx)
        print(f"[DOCX] Generated: {out_docx}")
        audit_docx(out_docx)
        if pdf_from_docx:
            soffice = _find_soffice()
            if not soffice:
                print("[PDF] LibreOffice not found. Windows: winget install TheDocumentFoundation.LibreOffice, or open the DOCX in Word > Save as PDF.")
            else:
                out_pdf = _inside(cfg_dir, cfg.get("outputs", {}).get("pdf", "output_apa7.pdf"))
                out_pdf.parent.mkdir(parents=True, exist_ok=True)
                with tempfile.TemporaryDirectory() as prof:
                    r = subprocess.run([soffice, f"-env:UserInstallation={Path(prof).as_uri()}", "--headless", "--convert-to", "pdf", "--outdir", str(out_pdf.parent), str(out_docx)])
                if r.returncode != 0:
                    print("[PDF] LibreOffice failed; export the DOCX to PDF from Word instead.")
                    return 0
                gen = out_docx.with_suffix(".pdf")
                if gen != out_pdf:
                    shutil.move(str(gen), str(out_pdf))
                print(f"[PDF] Generated: {out_pdf}")

    if "gdocs" in targets:
        gcfg = cfg.setdefault("outputs", {}).setdefault("gdocs", {})
        client = GDocsClient(gcfg, on_save=lambda: save_project_config(cfg_path, cfg))
        if not gcfg.get("documentId"):
            res = client.create_document()
            print(f"[GDOCS] Created: https://docs.google.com/document/d/{res['documentId']}/edit")
        renderer = APA7GDocsRenderer(client, cfg["style"])
        renderer.render(blocks)
        print(f"[GDOCS] Synced:  https://docs.google.com/document/d/{gcfg['documentId']}/edit")

    return 0


def cmd_audit(args: argparse.Namespace) -> int:
    ok = audit_docx(Path(args.file).resolve())
    return 0 if ok else 1


def main() -> int:
    parser = argparse.ArgumentParser(prog="apa7pub", description="Configurable APA 7 Publisher (DOCX, Google Docs, PDF)")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init", help="Create apa7pub.json in current project")
    p_init.add_argument("--profile", choices=list(PROFILES.keys()), default="apa7_strict")
    p_init.add_argument("--source", default="main.md")
    p_init.add_argument("--config", default="apa7pub.json")
    p_init.add_argument("--example", help="Copy a bundled example project instead (e.g. informe-md)")
    p_init.add_argument("--dir", default=".", help="Destination for --example")
    p_init.set_defaults(func=cmd_init)

    p_build = sub.add_parser("build", help="Build DOCX, PDF and/or Google Docs (all = docx + pdf; gdocs is explicit)")
    p_build.add_argument("--target", choices=["docx", "gdocs", "pdf", "all"], default="docx")
    p_build.add_argument("--config", default="apa7pub.json")
    p_build.add_argument("--dry-run", action="store_true")
    p_build.set_defaults(func=cmd_build)

    p_audit = sub.add_parser("audit", help="Audit a generated DOCX file for APA 7 compliance")
    p_audit.add_argument("--file", required=True)
    p_audit.set_defaults(func=cmd_audit)

    p_skill = sub.add_parser("install-skill", help="Install the AI agent skill (Claude, Codex, Gemini, ...)")
    p_skill.add_argument("--agent", choices=[*AGENT_DIRS, "all"], default="all")
    p_skill.set_defaults(func=cmd_install_skill)

    p_login = sub.add_parser("gdocs-login", help="Optional: authorize Google Docs with your own OAuth client")
    p_login.add_argument("--client-secret-file", required=True, help="client_secret.json (Google Cloud 'Desktop app')")
    p_login.add_argument("--token-file", default="~/.apa7pub/gdocs_token.json")
    p_login.set_defaults(func=cmd_gdocs_login)

    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
