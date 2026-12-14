``doxtr-secops``
================

Security posture, CVE tracking, and multi-team remediation directives combine
CSV/YAML catalogs, sharded team files, scoped Excel workbooks,
``doxtr-roadmap`` PI/sprint calendars, and theme-core light/dark palettes
across HTML, EPUB3, and LaTeX PDF.

Inline Posture & Scorecard
--------------------------

Live prose telemetry resolves directly against the security ledger via
``:secops:``: :secops:`metric:total` tracked exposures
(:secops:`metric:open_count` open, :secops:`metric:closed_count` closed,
mean TTF :secops:`metric:ttf_avg_days` days), including :secops:`CVE-2027-0412`.

.. secops-filter-bar:: Interactive SAFe Scope Filters
   :facets: vs,art,team,target,category,kev,priority,severity,status,state,pi
   :scope: meridian

Active Findings Dashboard (``Type + KEV``)
------------------------------------------

.. secops-active-findings:: Ongoing Security Findings (Type + KEV)
   :group-by: type-kev
   :scope: meridian
   :today: 2027-02-15

.. secops-app-health:: Meridian Application Health
   :scope: meridian
   :today: 2027-02-15

.. secops-top-actions:: What Each Team Must Do First
   :top-n: 2
   :scope: meridian
   :today: 2027-02-15

.. secops-summary:: Meridian Security & Remediation Scorecard
   :group-by: team

Findings Triage Table (CSV Directory)
-------------------------------------

.. secops-view:: Active Findings & Remediations
   :view: table
   :scope: meridian
   :columns: Value Stream,ART,Team,Item,Priority,Score,Signals,Severity,Target,Exposure,Criticality,Component,State,Status,TTF (d),Planned / Due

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
