# doxamples

**Meridian Platform Showcase** — a compact, self-contained Sphinx documentation project exercising **every extension in the Doxtr ecosystem** so any Doxtr theme can render repeatable, side-by-side **HTML**, **LuaLaTeX PDF** (light & dark with margin draft stamps), and **EPUB3** visual previews.

> Unlike [doxtr/dox](https://github.com/doxtr/dox), which documents how extensions work, `doxamples` focuses purely on **how documentation components look** across themes, pairing bespoke panda-themed part dividers (`doxtr_parts`) with progressive extension chapters that grow from minimal usage to complete parameter coverage plus a dense [`showcase`](source/showcase.rst) page for busy-page screenshot captures.

## Included Extensions & Showcase Elements

- **Core Sphinx & Theme Primitives**: Typography, sectioning, epigraphs, line blocks, footnotes, glossary, LaTeX math, all built-in admonitions (including nesting), rubric/topic/sidebar/participant containers, `.. stylebox::`, simple/grid/list/CSV tables, code blocks, and `_dark` asset swapping.
- **Doxtr Ecosystem Extensions**:
  - `doxtr-xlink` — Inline `:xlink:` roles, tag-filtered `.. xlink-list::`, regex tag patterns, BibTeX generation + citations, `.. xlink-search::`
  - `doxtr-smart-table` + `doxtr-data-core` (`doxtr-dynacsv` compat) — Inline tables, `.xlsx`/`.ods`/`.csv` multi-sheet workbooks, filters/sorting/queries, period calendars, computed formulas, multi-row summaries, conditional light/dark tones, exports, `.. csv-table-with-total::`
  - `doxtr-roadmap` — Inline CSV, `.xlsx`/`.ods` multi-sheet & merged-cell Gantt charts, color/progress themes, periods, collision detection, legends, xlink-linked bars & link appendices
  - `doxtr-secops` — Inline `:secops:` posture telemetry, `.. secops-summary::` KPI & SVG scorecards, `.. secops-view::` triage tables, `.. secops-matrix::` Excel exposure grids, and `.. secops-timeline::` PlantUML/SVG PI/sprint roadmaps
  - `doxtr-d2` — Inline & file `.d2` diagrams, interactive HTML multi-board drill-down (`layers`/`scenarios`/`steps`), level-by-level static expansion (PDF/EPUB), container graphs, sketch/elk layouts, paired `_dark.d2` & native theme adaptation
  - `doxtr-drawio` — Embedded `.drawio` images, captioned figures, multi-page tabs
  - `doxtr-doto` — Inline `:doto:`, task cards, RACI/dependencies/progress/compact PDF layout, table/card/email `.. doto-list::`, chart `.. doto-summary::`, archive
  - `doxtr-music` — Inline `:chord:`/`:key:`/`:roman:`, `.. song::`, `.. chord-line::`, `.. chord-progression::`, `.. song-include::`, MusicXML/ABC imports, transposition, dual-theme contrast, `.. song-list::` & `.. song-index::`
  - `doxtr-slice` — Knowledge-base tree inspection, TOML profiles (`meridian-architecture-brief`, `meridian-secops-handout`), compiled `doxtr build --slice` doctree pruning, and standalone Sphinx project export
  - `doxtr-hugo`, `doxtr-asciidoc`, `doxtr-rag`, `doxtr-cli` — Configuration profiles & multi-target builder outputs
- **Sphinx Ecosystem Extensions**: `sphinx-needs` (`req`, `spec`, `decision`, `risk`, `needtable`, `needflow`, `needpie`), `sphinxcontrib-plantuml` (`_dark.puml` swap), `sphinx-diagrams`, `sphinxcontrib-httpdomain`, `sphinxcontrib-openapi`, `sphinxcontrib-icon`, `sphinx.ext.todo`.

## Quick Usage

```bash
make html
make latexpdf
make epub
make preview
```

Override the active theme via environment variables or use [`doxtr.toml`](doxtr.toml) with `doxtr preview` to generate draft-stamped PDFs, EPUBs, and busy-page HTML/EPUB screenshots (and `doxtr serve` to browse built documentation locally):

```bash
doxtr preview \
  --project-dir . \
  --theme-ext doxtr_theme_aubergine \
  --theme-name doxtr-theme-aubergine \
  --artifacts all \
  --pdf-pngs \
  --out-dir ./build/previews \
  --prefix doxamples-aubergine

doxtr serve --project-dir . --watch
```

Curate, inspect, build, or export documentation slices from Meridian using the bundled profiles under `slices/`:

```bash
doxtr-slice tree --depth 4
doxtr-slice inspect meridian-architecture-brief
doxtr build --slice meridian-architecture-brief --clean --verify
doxtr-slice export meridian-architecture-brief --out ./build/exports/meridian-architecture-brief
```
