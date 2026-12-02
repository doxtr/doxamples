``doxtr-roadmap``
=================

Timeline directives transform plain inline tables, external spreadsheets, and
calendar-scoped delivery backlogs into theme-aware PlantUML Gantt roadmaps.

Minimal Inline Timeline
-----------------------

A bare ``.. roadmap::`` directive requires nothing more than four CSV columns
(``section``, ``name``, ``start``, ``end``) to produce a responsive roadmap with
theme-matched colors.

.. roadmap::

   section,name,start,end
   Core,API Freeze,2027-01-05,2027-02-10
   Core,Security Audit,2027-02-01,2027-03-05
   Ops,Cutover Milestone,2027-03-10,2027-03-10

Workbooks, OpenDocument Sheets, and Custom Delimiters
-----------------------------------------------------

As release tracking outgrows inline text, project schedules commonly live in
shared spreadsheets. Targeting a worksheet by cell range, evaluating Excel
formulas, and expanding merged cells ensures clean timeline rows directly from
``.xlsx`` and ``.ods`` files without exporting intermediate CSVs.

.. roadmap::
   :file: ../data/platform_plan.xlsx
   :format: xlsx
   :sheet: Roadmap
   :cell-range: A1:G5
   :evaluate-formulas: true
   :unmerge-fill: repeat
   :header-rows: 1
   :title: Excel Workbook Roadmap (Merged Sections & Dates)
   :scale: monthly
   :column-zoom: 1.8
   :clean-style: true
   :align: center

The same timeline pipeline ingests OpenDocument spreadsheets natively, letting
platform and operations teams set explicit calendar bounds and collapse weekend
columns into contiguous working sprints.

.. roadmap::
   :file: ../data/team_velocity.ods
   :format: ods
   :title: OpenDocument (ODS) Release Plan
   :scale: monthly
   :start: 2027-01-01
   :end: 2027-06-30
   :close-weekends:

When legacy exports supply headerless feeds with non-standard delimiters and
quotes, parser overrides normalize the input columns in place before layout
generation begins.

.. roadmap::
   :format: csv
   :header: section;name;start;end;tags
   :header-rows: 0
   :delim: ;
   :quote: '
   :escape: \
   :keepspace:
   :encoding: utf-8
   :title: Semicolon-Delimited Release Patch Window
   :scale: weekly

   'Patches';'TLS Bundle Update';2027-01-12;2027-01-29;'security'
   'Patches';'Canary Bake';2027-02-01;2027-02-18;'ops'

Calendar Windows, Collision Control, Legends, and Reference Appendices
----------------------------------------------------------------------

Large multi-team roadmaps filter tasks by period window, tags, and safe query
predicates while tuning label collision detection, per-builder image formats,
cross-reference appendices, and custom color legends. Remote CSV endpoints can
also be loaded dynamically via the ``:url:`` option when external feeds are
enabled.

.. roadmap::
   :file: ../data/product_roadmap.csv
   :format: csv
   :encoding: utf-8
   :header-rows: 1
   :title: Meridian H1 Delivery Track
   :scale: weekly
   :period: Q1-2027, Q2-2027
   :start: 2027-01-01
   :end: 2027-06-30
   :close-weekends:
   :clean-style: true
   :tags: platform, ops
   :query: section != "Periods"
   :collision-detection: true
   :collision-char-width-factor: 1.05
   :column-zoom: 1.5
   :width: 100%
   :html-format: svg
   :latex-format: png
   :link-appendix: list
   :link-appendix-title: Roadmap References
   :caption: Meridian H1 Delivery Schedule with Theme-Aware Swatches
   :align: center
   :name: roadmap-h1-full
   :legend:
      right
      |= Swatch |= Meaning |
      |<back:dd:primary>   </back>| Platform Delivery |
      |<back:dd:info>   </back>| Telemetry & Ops |
      |<back:dd:warning>   </back>| Milestone Gate |
