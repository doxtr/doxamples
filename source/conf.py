"""Theme-pluggable Sphinx configuration for the Doxamples showcase project."""

from __future__ import annotations

import importlib.util
import math
import os
from typing import Any

from docutils import nodes
from docutils.parsers.rst import Directive

project = "Meridian Platform"
copyright = "2026, Meridian Engineering"
author = "Meridian Engineering"
version = "1.5.5"
release = "1.5.5"

language = "en"
numfig = True
templates_path = ["_templates"]
exclude_patterns: list[str] = ["_build", "build", "Thumbs.db", ".DS_Store"]

# ---------------------------------------------------------------------------
# Theme & Color Scheme Pluggability
# ---------------------------------------------------------------------------
def _env_first(*names: str, default: str = "") -> str:
    for name in names:
        val = os.environ.get(name, "").strip()
        if val:
            return val
    return default


_raw_theme_exts = _env_first("DOXTR_THEME_EXT", "DOXAMPLES_THEME_EXT", default="doxtr_theme_aubergine")
_theme_extensions = [item.strip() for item in _raw_theme_exts.split(",") if item.strip()]

_has_smart_table = (
    importlib.util.find_spec("doxtr_smart_table") is not None
    and importlib.util.find_spec("doxtr_data_core") is not None
)
_has_secops = (
    importlib.util.find_spec("doxtr_secops") is not None
    and importlib.util.find_spec("doxtr_data_core") is not None
)
_has_prez = importlib.util.find_spec("doxtr_prez") is not None
_enable_rag = os.environ.get("DOXAMPLES_ENABLE_RAG", "").strip().lower() in {
    "1",
    "true",
    "yes",
} and importlib.util.find_spec("doxtr_rag") is not None

extensions: list[str] = [
    *_theme_extensions,
    "sphinx.ext.todo",
    "sphinxcontrib.bibtex",
    "sphinx_diagrams",
    "sphinxcontrib.drawio",
    "sphinxcontrib.plantuml",
    "sphinxcontrib.httpdomain",
    "sphinxcontrib.openapi",
    "sphinxcontrib.icon",
    "doxtr_xlink",
    "sphinx_needs",
    "doxtr_d2",
]

if _has_smart_table:
    extensions.extend(["doxtr_data_core", "doxtr_smart_table"])
if _has_secops:
    extensions.append("doxtr_secops")

extensions.extend(
    [
        "doxtr_roadmap",
        "doxtr_doto",
        "doxtr_hugo",
        "doxtr_asciidoc",
        "doxtr_music",
    ]
)

if _has_prez:
    extensions.append("doxtr_prez")

if _enable_rag:
    extensions.append("doxtr_rag")

_html_theme_override = _env_first("DOXTR_HTML_THEME", "DOXAMPLES_HTML_THEME")
if _html_theme_override:
    html_theme = _html_theme_override
html_static_path = ["_static"]

_downloads_enabled = os.environ.get("DOXAMPLES_DOWNLOADS_ENABLED", "").strip().lower() in {
    "1",
    "true",
    "yes",
}
_showcase_repo_url = _env_first("DOXAMPLES_REPO_URL")
_showcase_theme_label = _env_first("DOXAMPLES_THEME_LABEL", "DOXAMPLES_THEME_NAME")
if _downloads_enabled:
    html_css_files = ["doxamples-downloads.css"]
    html_context = {
        "doxamples_downloads_enabled": True,
        "doxamples_theme_label": _showcase_theme_label,
        "doxamples_repo_url": _showcase_repo_url,
    }
if _showcase_repo_url:
    html_theme_options = {
        "repo_url": _showcase_repo_url,
        "social_links": [
            {"name": "GitHub", "url": _showcase_repo_url, "icon": "github"},
        ],
    }

_epub_theme_override = _env_first("DOXTR_EPUB_THEME", "DOXAMPLES_EPUB_THEME")
if _epub_theme_override:
    epub_theme = _epub_theme_override
epub_basename = "doxamples"
epub_title = "Meridian Platform — Theme Showcase"
epub_author = author

_color_scheme_override = _env_first("DOXTR_COLOR_SCHEME", "DOXAMPLES_COLOR_SCHEME").lower()
if _color_scheme_override in {"light", "dark", "auto"}:
    doxtr_color_scheme = _color_scheme_override

# ---------------------------------------------------------------------------
# Draft Margin Stamp (used for theme preview PDFs)
# ---------------------------------------------------------------------------
_draft_enabled = os.environ.get("DOXAMPLES_DRAFT_ENABLED", "").strip().lower() in {
    "1",
    "true",
    "yes",
}
if _draft_enabled:
    _theme_label = os.environ.get("DOXAMPLES_THEME_NAME", "").strip() or (
        _theme_extensions[0] if _theme_extensions else "doxtr-theme"
    )
    _theme_ver = os.environ.get("DOXAMPLES_THEME_VERSION", "").strip() or release
    _has_text_muted = any(
        ext.startswith("doxtr_theme_")
        or (ext.startswith("doxtr_pdf_layout_") and ext != "doxtr_pdf_layout_core")
        for ext in _theme_extensions
    )
    _draft_color = (
        "dd:text_muted"
        if _has_text_muted
        else ("#94A3B8" if _color_scheme_override == "dark" else "#64748B")
    )
    doxtr_draft = {
        "text": f"PREVIEW — {{date}} — {_theme_label} v{_theme_ver}",
        "date_format": "%Y-%m-%d",
        "timezone": "UTC",
        "font_size": r"\large\bfseries\sffamily",
        "color": _draft_color,
    }

# ---------------------------------------------------------------------------
# LaTeX / PDF Output & Part Backgrounds
# ---------------------------------------------------------------------------
latex_toplevel_sectioning = "part"
latex_documents = [
    ("index", "doxamples.tex", "Meridian Platform — Theme Showcase", author, "manual"),
]

doxtr_parts = {
    "light": {
        1: {"image": "assets/parts/part1_panda_showcase.png"},
        2: {"image": "assets/parts/part2_panda_core.png"},
        3: {"image": "assets/parts/part3_panda_extensions.png"},
        4: {"image": "assets/parts/part4_panda_ecosystem.png"},
    },
    "dark": {
        1: {"image": "assets/parts/part1_panda_showcase_dark.png"},
        2: {"image": "assets/parts/part2_panda_core_dark.png"},
        3: {"image": "assets/parts/part3_panda_extensions_dark.png"},
        4: {"image": "assets/parts/part4_panda_ecosystem_dark.png"},
    },
}
doxtr_image_exclude_patterns = ["part*_panda*.png"]

# ---------------------------------------------------------------------------
# Sphinx Ecosystem Extensions
# ---------------------------------------------------------------------------
todo_include_todos = True
bibtex_bibfiles = ["references.bib"]

# PlantUML
if os.path.isfile("/usr/share/plantuml/plantuml.jar"):
    plantuml = "java -Djava.awt.headless=true -jar /usr/share/plantuml/plantuml.jar"
plantuml_output_format = "svg"
plantuml_latex_output_format = "png"

# Draw.io
drawio_headless = True
drawio_no_sandbox = True
drawio_disable_gpu = True
drawio_builder_export_format = {
    "html": "svg",
    "epub": "svg",
    "latex": "pdf",
    "latexpdf": "pdf",
}
drawio_default_export_scale = 100
drawio_default_transparency = True

# sphinx-needs
needs_build_json = False
needs_types = [
    {
        "directive": "req",
        "title": "Requirement",
        "prefix": "REQ-",
        "color": "#BFD8D2",
        "style": "node",
    },
    {
        "directive": "spec",
        "title": "Specification",
        "prefix": "SPEC-",
        "color": "#FEDCD2",
        "style": "node",
    },
    {
        "directive": "decision",
        "title": "Decision",
        "prefix": "DEC-",
        "color": "#DF744A",
        "style": "rectangle",
    },
    {
        "directive": "risk",
        "title": "Risk",
        "prefix": "RISK-",
        "color": "#DCB239",
        "style": "node",
    },
]
needs_id_regex = r"^[a-zA-Z0-9_-]+$"
needs_fields = {
    "xlink": {
        "description": "External reference",
        "schema": {"type": "string"},
        "nullable": True,
    },
    "duration": {
        "description": "Estimated task duration in days (used by needgantt)",
        "schema": {"type": "integer"},
        "nullable": True,
    },
    "completion": {
        "description": "Completion percentage 0-100 (used by needgantt)",
        "schema": {"type": "integer"},
        "nullable": True,
    },
}

# ---------------------------------------------------------------------------
# Doxtr Extension Configurations
# ---------------------------------------------------------------------------
xlink_directory = "xlinks"
xlink_generate_bib = "references.bib"
xlink_allowed_tags = {
    "platform": ("Platform", "Core Meridian services."),
    "api": ("API Specs", "Service interface references."),
    "ops": ("Operations", "Runbooks and observability."),
}
xlink_allowed_tag_patterns = {
    r"rfc:\d{4}": ("RFC Standard", "Published engineering RFCs."),
    r"bib:[a-z]+:.*": ("Bibliography", "Cited technical references."),
}
xlink_needs_string_link_options = ["xlink"]

doxtr_period_calendars = {
    "current-pi": {
        "file": "data/platform_plan.xlsx",
        "sheet": "PI Calendar",
        "section": "PI",
        "on_miss": "future",
    },
}
doxtr_business_days = ["monday", "tuesday", "wednesday", "thursday", "friday"]
doxtr_query_functions = {"ceil": math.ceil}

doxtr_smart_table_interactive = True
doxtr_smart_table_dynacsv_compat = True

doxtr_roadmap_figure = True

doxtr_secops_source = "data/secops"
doxtr_secops_today = "2027-02-15"
doxtr_secops_period_calendars = {
    "secops-pi": {"file": "data/secops/pi_sprints.csv", "section": "PI"},
    "secops-sprint": {"file": "data/secops/pi_sprints.csv", "section": "Sprint"},
}

doto_auto_archive = False
doto_sync_on_build = False
doto_auto_create_json = False
doto_json_file = ".doto/tasks.json"

doxtr_music_typography = {
    "chord": {"color": "dd:secondary:contrast:fg:page"},
    "title": {"color": "dd:primary"},
    "section-title": {"color": "dd:primary"},
    "roman": {"color": "dd:secondary:contrast:fg:page"},
}


class _FallbackSmartTableDirective(Directive):
    """Graceful fallback placeholder when doxtr_smart_table is absent in base CI."""

    required_arguments = 0
    optional_arguments = 1
    final_argument_whitespace = True
    has_content = True
    option_spec = {
        "file": lambda x: x,
        "url": lambda x: x,
        "format": lambda x: x,
        "sheet": lambda x: x,
        "cell-range": lambda x: x,
        "evaluate-formulas": lambda x: x,
        "header-rows": lambda x: x,
        "header": lambda x: x,
        "stub-columns": lambda x: x,
        "delim": lambda x: x,
        "quote": lambda x: x,
        "escape": lambda x: x,
        "keepspace": lambda x: x,
        "encoding": lambda x: x,
        "literal-cells": lambda x: x,
        "unmerge-fill": lambda x: x,
        "columns": lambda x: x,
        "widths": lambda x: x,
        "width": lambda x: x,
        "align": lambda x: x,
        "class": lambda x: x,
        "name": lambda x: x,
        "compute": lambda x: x,
        "sort-by": lambda x: x,
        "sort-order": lambda x: x,
        "filter": lambda x: x,
        "tags": lambda x: x,
        "tags-column": lambda x: x,
        "query": lambda x: x,
        "period": lambda x: x,
        "start": lambda x: x,
        "end": lambda x: x,
        "start-column": lambda x: x,
        "end-column": lambda x: x,
        "date-column": lambda x: x,
        "period-match": lambda x: x,
        "period-keep-undated": lambda x: x,
        "resolve-period-cells": lambda x: x,
        "calendar-file": lambda x: x,
        "total-columns": lambda x: x,
        "total-label": lambda x: x,
        "total-label-column": lambda x: x,
        "formulas": lambda x: x,
        "summary-rows": lambda x: x,
        "xlink-columns": lambda x: x,
        "row-tone": lambda x: x,
        "cell-tone": lambda x: x,
        "interactive": lambda x: x,
        "export": lambda x: x,
        "export-filename": lambda x: x,
    }

    def run(self) -> list[nodes.Node]:
        title = self.arguments[0] if self.arguments else "Smart Table"
        note = nodes.note()
        note += nodes.paragraph(
            text=f"[Preview placeholder: install doxtr-smart-table to render '{title}' live.]"
        )
        return [note]


class _FallbackSecopsDirective(Directive):
    """Graceful fallback placeholder when doxtr_secops is absent in base CI."""

    required_arguments = 0
    optional_arguments = 1
    final_argument_whitespace = True
    has_content = False
    option_spec = {
        k: (lambda x: x)
        for k in (
            "source", "targets", "items", "remediations", "view", "renderer",
            "scale", "show-calendar-bands", "type", "state", "team",
            "value-stream", "vs", "art", "env", "component", "target", "severity", "pi",
            "sprint", "cve", "kev", "overdue", "implied", "query", "group-by",
            "sort", "columns", "caption", "class", "interactive", "top-n",
            "facets", "scope", "today", "grace-days", "strict",
        )
    }

    def run(self) -> list[nodes.Node]:
        title = self.arguments[0] if self.arguments else "SecOps View"
        note = nodes.note()
        note += nodes.paragraph(
            text=f"[Preview placeholder: install doxtr-secops to render '{title}' live.]"
        )
        return [note]


def _fallback_secops_role(name, rawtext, text, lineno, inliner, options=None, content=None):
    return [nodes.literal("", text)], []


class _FallbackPrezDirective(Directive):
    """Graceful fallback placeholder when doxtr_prez is absent in older Reactor builds."""

    required_arguments = 0
    optional_arguments = 1
    final_argument_whitespace = True
    has_content = True
    option_spec = {
        k: (lambda x: x)
        for k in (
            "id", "name", "file", "author", "subtitle", "aspect-ratio",
            "transition", "transition-speed", "background-transition",
            "theme", "color-scheme", "font-body", "font-heading", "font-mono",
            "controls", "progress", "slide-number", "show-notes", "pdf-mode",
            "pdf-columns", "confluence-style", "height", "class", "caption",
            "layout", "background-image", "background-video", "background-color",
            "background-gradient", "background-size", "background-position",
            "background-opacity", "background-overlay", "auto-animate",
        )
    }

    def run(self) -> list[nodes.Node]:
        title = self.arguments[0] if self.arguments else "Presentation"
        note = nodes.note()
        note += nodes.paragraph(
            text=f"[Preview placeholder: install doxtr-prez to render '{title}' live.]"
        )
        return [note]


def _fallback_prez_role(name, rawtext, text, lineno, inliner, options=None, content=None):
    return [nodes.literal("", text)], []


def setup(app: Any) -> dict[str, Any]:
    """Configure fallback directives when optional packages are not present."""
    if _has_smart_table:
        app.tags.add("has_smart_table")
    else:
        for name in (
            "smart-table",
            "smart-table-csv",
            "smart-table-list",
            "smart-table-sheet",
            "csv-table-with-total",
        ):
            app.add_directive(name, _FallbackSmartTableDirective)

    if not _has_secops:
        for name in (
            "secops-view",
            "secops-table",
            "secops-matrix",
            "secops-summary",
            "secops-timeline",
            "secops-top-actions",
            "secops-app-health",
            "secops-filter-bar",
        ):
            app.add_directive(name, _FallbackSecopsDirective)
        app.add_role("secops", _fallback_secops_role)

    if not _has_prez:
        for name in (
            "presentation",
            "deck",
            "prez",
            "slide",
            "slide-diagram",
            "zoom-step",
            "slide-video",
            "slide-audio",
            "slide-youtube",
            "slide-columns",
            "slide-column",
            "slide-box",
            "fragment",
            "notes",
            "slide-text",
        ):
            app.add_directive(name, _FallbackPrezDirective)
        for role_name in ("slide-fx", "prez-link", "prez"):
            app.add_role(role_name, _fallback_prez_role)

    if importlib.util.find_spec("doxtr_data_core") is None:
        from docutils.parsers.rst import directives as _rst_directives

        _base_roadmap = _rst_directives._directives.get("roadmap")
        if _base_roadmap is not None and "sheet" not in getattr(_base_roadmap, "option_spec", {}):
            _fallback_exts = (".xlsx", ".xlsm", ".xls", ".ods", ".fods", ".parquet", ".json", ".tsv")

            class _FallbackRoadmapDirective(_base_roadmap):  # type: ignore[misc,valid-type]
                option_spec = {
                    **dict(getattr(_base_roadmap, "option_spec", {})),
                    "url": lambda x: x,
                    "format": lambda x: x,
                    "sheet": lambda x: x,
                    "cell-range": lambda x: x,
                    "evaluate-formulas": lambda x: x,
                    "header-rows": lambda x: x,
                    "header": lambda x: x,
                    "delim": lambda x: x,
                    "quote": lambda x: x,
                    "escape": lambda x: x,
                    "keepspace": lambda x: x,
                    "encoding": lambda x: x,
                    "unmerge-fill": lambda x: x,
                    "caption": lambda x: x,
                    "align": lambda x: x,
                    "name": lambda x: x,
                }

                def run(self) -> list[nodes.Node]:
                    file_opt = str(self.options.get("file", "") or "").strip().lower()
                    fmt_opt = str(self.options.get("format", "") or "").strip().lower()
                    if (
                        file_opt.endswith(_fallback_exts)
                        or fmt_opt in {"xlsx", "xlsm", "xls", "ods", "fods"}
                        or any(
                            k in self.options
                            for k in ("delim", "quote", "escape", "header", "sheet", "cell-range", "url")
                        )
                    ):
                        title = str(self.options.get("title") or self.options.get("file") or "Roadmap")
                        note = nodes.note()
                        note += nodes.paragraph(
                            text=f"[Preview placeholder: install doxtr-data-core to render '{title}' from {self.options.get('file') or 'inline/remote data'}.]"
                        )
                        return [note]
                    for _compat_key in (
                        "format",
                        "encoding",
                        "header-rows",
                        "keepspace",
                        "evaluate-formulas",
                        "unmerge-fill",
                    ):
                        self.options.pop(_compat_key, None)
                    return super().run()

            app.add_directive("roadmap", _FallbackRoadmapDirective, override=True)

    if _downloads_enabled:
        app.tags.add("doxamples_downloads")

    def _inject_doxamples_page_context(
        app_obj: Any,
        pagename: str,
        templatename: str,
        context: dict[str, Any],
        doctree: Any,
    ) -> None:
        context["doxamples_active_html_theme"] = getattr(app_obj.config, "html_theme", "")
        context.setdefault("doxamples_downloads_enabled", _downloads_enabled)

    app.connect("html-page-context", _inject_doxamples_page_context)

    return {"version": release, "parallel_read_safe": True, "parallel_write_safe": True}
