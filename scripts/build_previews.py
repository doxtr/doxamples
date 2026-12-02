#!/usr/bin/env python3
"""Build Doxamples theme preview artifacts (PDF, HTML screenshots, EPUB + screenshots)."""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = REPO_ROOT / "source"
CAPTURE_SCRIPT = REPO_ROOT / "scripts" / "capture_screenshots.mjs"


def _run(cmd: list[str], *, cwd: Path | None = None, env: dict[str, str] | None = None) -> None:
    merged_env = os.environ.copy()
    if env:
        merged_env.update(env)
    subprocess.run(cmd, cwd=cwd, env=merged_env, check=True)


def _find_showcase_pdf_page(pdf_path: Path) -> int:
    """Locate the dense showcase body page (excluding front matter and TOC)."""
    info = subprocess.run(
        ["pdfinfo", str(pdf_path)],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    pages = 1
    for line in info.splitlines():
        if line.startswith("Pages:"):
            pages = int(line.split(":", 1)[1].strip())
            break
    for marker in (
        "Harden Edge Token Rotation",
        "Release Freeze Window",
        "Meridian Architecture Highlights",
    ):
        for p in range(1, pages + 1):
            txt = subprocess.run(
                ["pdftotext", "-f", str(p), "-l", str(p), str(pdf_path), "-"],
                check=True,
                capture_output=True,
                text=True,
            ).stdout
            if marker in txt and ". . . ." not in txt:
                return p
    return min(6, pages)


def _verify_pdf_draft_margin(pdf_path: Path, theme_name: str, theme_version: str) -> None:
    txt = subprocess.run(
        ["pdftotext", "-f", "1", "-l", "3", str(pdf_path), "-"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    expected_suffix = f"{theme_name} v{theme_version}"
    if "PREVIEW" not in txt or expected_suffix not in txt:
        raise RuntimeError(
            f"Expected draft margin stamp '{expected_suffix}' not found in {pdf_path}. Extracted:\n{txt[:400]}"
        )


def _verify_epub_archive(epub_path: Path) -> None:
    with zipfile.ZipFile(epub_path) as zf:
        names = zf.namelist()
        if "showcase.xhtml" not in names:
            raise RuntimeError(f"Expected showcase.xhtml inside {epub_path}")
        for name in names:
            if name.endswith((".xhtml", ".svg", ".opf", ".xml", ".ncx")):
                ET.fromstring(zf.read(name))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--theme-ext", default="", help="Comma-separated theme extension module(s)")
    parser.add_argument("--html-theme", default="", help="Explicit Sphinx html_theme override")
    parser.add_argument("--epub-theme", default="", help="Explicit Sphinx epub_theme override")
    parser.add_argument("--theme-name", required=True, help="Theme package name for draft stamp")
    parser.add_argument("--theme-version", required=True, help="Theme version for draft stamp")
    parser.add_argument(
        "--artifacts",
        choices=["all", "pdf", "html", "epub"],
        default="all",
        help="Artifact set to generate",
    )
    parser.add_argument("--out-dir", required=True, help="Output directory for preview files")
    parser.add_argument("--prefix", required=True, help="Filename prefix (e.g. doxamples-aubergine)")
    parser.add_argument("--pdf-pngs", action="store_true", help="Also export busy-page PNGs from PDF")
    args = parser.parse_args()

    out_dir = Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    base_env = {
        "DOXAMPLES_THEME_EXT": args.theme_ext,
        "DOXAMPLES_HTML_THEME": args.html_theme,
        "DOXAMPLES_EPUB_THEME": args.epub_theme,
        "DOXAMPLES_THEME_NAME": args.theme_name,
        "DOXAMPLES_THEME_VERSION": args.theme_version,
        "DOXAMPLES_DRAFT_ENABLED": "1",
    }

    want_pdf = args.artifacts in {"all", "pdf"}
    want_html = args.artifacts in {"all", "html"}
    want_epub = args.artifacts in {"all", "epub"}

    with tempfile.TemporaryDirectory(prefix="doxamples-build-") as tmp_str:
        tmp = Path(tmp_str)

        if want_pdf:
            for scheme in ("light", "dark"):
                build_dir = tmp / f"latex-{scheme}"
                doctrees = tmp / f"doctrees-latex-{scheme}"
                dark_flag = "1" if scheme == "dark" else "0"
                _run(
                    [
                        "/opt/venv/bin/sphinx-build",
                        "-b",
                        "latex",
                        "-d",
                        str(doctrees),
                        "-D",
                        f"doxtr_color_scheme={scheme}",
                        "-D",
                        f"doxtr_dark_mode={dark_flag}",
                        str(SOURCE_DIR),
                        str(build_dir),
                    ],
                    env={**base_env, "DOXAMPLES_COLOR_SCHEME": scheme},
                )
                _run(["make", "all-pdf", "LATEXOPTS=-interaction=nonstopmode"], cwd=build_dir)
                built_pdf = build_dir / "doxamples.pdf"
                target_pdf = out_dir / f"{args.prefix}-{scheme}.pdf"
                shutil.copy2(built_pdf, target_pdf)
                _verify_pdf_draft_margin(target_pdf, args.theme_name, args.theme_version)
                if args.pdf_pngs or args.artifacts == "pdf":
                    busy_page = _find_showcase_pdf_page(target_pdf)
                    png_prefix = tmp / f"pdf-{scheme}"
                    _run(
                        [
                            "pdftoppm",
                            "-png",
                            "-r",
                            "150",
                            "-f",
                            str(busy_page),
                            "-l",
                            str(busy_page),
                            "-singlefile",
                            str(target_pdf),
                            str(png_prefix),
                        ]
                    )
                    shutil.copy2(Path(f"{png_prefix}.png"), out_dir / f"{args.prefix}-{scheme}.png")

        if want_html:
            html_dir = tmp / "html"
            doctrees = tmp / "doctrees-html"
            _run(
                [
                    "/opt/venv/bin/sphinx-build",
                    "-b",
                    "html",
                    "-d",
                    str(doctrees),
                    "-D",
                    "doxtr_color_scheme=auto",
                    "-D",
                    "doxtr_dark_mode=0",
                    str(SOURCE_DIR),
                    str(html_dir),
                ],
                env={**base_env, "DOXAMPLES_COLOR_SCHEME": "auto"},
            )
            suffix = "-html" if args.artifacts == "all" else ""
            _run(
                [
                    "node",
                    str(CAPTURE_SCRIPT),
                    "--kind",
                    "html",
                    "--input",
                    str(html_dir),
                    "--page",
                    "showcase.html",
                    "--light",
                    str(out_dir / f"{args.prefix}{suffix}-light.png"),
                    "--dark",
                    str(out_dir / f"{args.prefix}{suffix}-dark.png"),
                ]
            )

        if want_epub:
            epub_dir = tmp / "epub"
            doctrees = tmp / "doctrees-epub"
            _run(
                [
                    "/opt/venv/bin/sphinx-build",
                    "-b",
                    "epub",
                    "-d",
                    str(doctrees),
                    "-D",
                    "doxtr_color_scheme=auto",
                    "-D",
                    "doxtr_dark_mode=0",
                    str(SOURCE_DIR),
                    str(epub_dir),
                ],
                env={**base_env, "DOXAMPLES_COLOR_SCHEME": "auto"},
            )
            built_epub = epub_dir / "doxamples.epub"
            target_epub = out_dir / f"{args.prefix}.epub"
            shutil.copy2(built_epub, target_epub)
            _verify_epub_archive(target_epub)
            suffix = "-epub" if args.artifacts == "all" else ""
            _run(
                [
                    "node",
                    str(CAPTURE_SCRIPT),
                    "--kind",
                    "epub",
                    "--input",
                    str(target_epub),
                    "--page",
                    "showcase.xhtml",
                    "--light",
                    str(out_dir / f"{args.prefix}{suffix}-light.png"),
                    "--dark",
                    str(out_dir / f"{args.prefix}{suffix}-dark.png"),
                ]
            )


if __name__ == "__main__":
    main()
