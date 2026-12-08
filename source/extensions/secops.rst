``doxtr-secops``
================

Security posture, CVE tracking, and multi-team remediation directives combine
CSV directories, Excel workbooks, ``doxtr-roadmap`` PI/sprint calendars, and
theme-core light/dark palettes across HTML, EPUB3, and LaTeX PDF.

Inline Posture & Scorecard
--------------------------

Live prose telemetry resolves directly against the security ledger via
``:secops:``: :secops:`metric:total` tracked exposures
(:secops:`metric:open_count` open, :secops:`metric:closed_count` closed,
mean TTF :secops:`metric:ttf_avg_days` days), including :secops:`CVE-2027-0412`.

.. secops-summary:: Meridian Security & Remediation Scorecard
   :group-by: team

Findings Triage Table (CSV Directory)
-------------------------------------

.. secops-view:: Active Findings & Remediations
   :view: table
   :columns: Item,Priority,Type,Severity,Target,Exposure,Criticality,Team,Component,State,Status,TTF (d),Planned / Due

Items × Targets Coverage Matrix (Excel Workbook)
------------------------------------------------

.. secops-matrix:: Meridian Items x Targets Matrix
   :source: ../data/secops/meridian_secops.xlsx

PI & Sprint Remediation Timelines
---------------------------------

.. secops-timeline:: Remediation Roadmap (doxtr-roadmap PlantUML)
   :renderer: plantuml
   :group-by: team
   :scale: weekly

.. secops-timeline:: Remediation Schedule (Native Inline SVG)
   :renderer: svg
   :group-by: pi
   :show-calendar-bands: true
