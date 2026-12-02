``doxtr-smart-table`` & ``doxtr-data-core``
===========================================

Unified data tables turn inline text, CSV/TSV streams, Excel workbooks, and
OpenDocument sheets into computed, filterable, theme-styled tables across HTML,
EPUB3, and LaTeX PDF.

Inline Service Matrices
-----------------------

At the entry point, ``.. smart-table::`` and ``.. smart-table-list::`` accept
inline tabular bodies directly inside reStructuredText with minimal markup,
making compact reference matrices effortless to author and maintain.

.. smart-table:: Service Port Matrix

   Service,Protocol,Port,Status
   Gateway,HTTPS,443,Done
   Broker,gRPC,8443,Active
   Metrics,HTTP,9090,Done

When an inline table holds nested paragraphs or styled text,
``.. smart-table-list::`` ingests standard Sphinx list-table syntax directly
into the shared table model.

.. smart-table-list:: Regional POP Inventory
   :header-rows: 1

   * - POP
     - Region
     - Tier
   * - fra-01
     - EU-Central
     - Platinum
   * - iad-02
     - US-East
     - Platinum

Spreadsheets, Custom Delimiters, and Legacy Compatibility
---------------------------------------------------------

Team plans stored in spreadsheets load straight from ``.xlsx`` or ``.ods``
workbooks. The ``.. smart-table-sheet::`` directive targets a named worksheet
and cell range, evaluates Excel formulas on read, expands merged cells,
projects selected columns, and appends live column totals.

.. smart-table-sheet:: Excel Deliverables Workbook
   :file: ../data/platform_plan.xlsx
   :format: xlsx
   :sheet: Deliverables
   :cell-range: A1:I5
   :evaluate-formulas: true
   :unmerge-fill: repeat
   :header-rows: 1
   :stub-columns: 1
   :filter: Status=!Planned
   :sort-by: Hours
   :sort-order: desc
   :columns: Deliverable, Team, Status, Hours, Rate, Cost
   :total-columns: Hours, Cost
   :total-label: Active Total
   :total-label-column: Deliverable
   :widths: auto
   :align: center

The same table pipeline handles OpenDocument workbooks natively alongside
explicit column lists and summary aggregations.

.. smart-table:: OpenDocument Team Velocity
   :file: ../data/team_velocity.ods
   :format: ods
   :columns: section, name, StoryPoints, Team
   :total-columns: StoryPoints

For headerless exports with custom separators, quote characters, and escape
sequences, ``.. smart-table-csv::`` normalizes delimiter quirks and preserves
significant whitespace or literal markup cells on demand.

.. smart-table-csv:: Semicolon-Delimited Audit Feed
   :format: csv
   :header: Service;Region;Notes;Code
   :header-rows: 0
   :delim: ;
   :quote: '
   :escape: \
   :keepspace:
   :encoding: utf-8
   :literal-cells:

   'Gateway';'eu-central-1';'Primary TLS\ edge';``gw-443``
   'Broker';'us-east-1';'Event mesh\ router';``brk-8443``

Existing documentation using ``doxtr-dynacsv`` upgrades without rewriting
directive names through the compatible ``.. csv-table-with-total::`` alias.

.. csv-table-with-total:: Legacy DynaCSV Compatibility Summary
   :file: ../data/deliverables.csv
   :header-rows: 1
   :columns: 0, 2, 3
   :formulas: 2=SUM(col(2))
   :total-label: Total Hours
   :total-label-column: 0

Calendar-Scoped Ledgers, Conditional Tones, and Exports
-------------------------------------------------------

Full production tables combine external calendar files, start/end period
matching, tag and safe-query filters, custom computed expressions, clickable
``xlink`` columns, multi-row aggregate summaries, WCAG-checked conditional
tones, client-side HTML search/sort interactivity, and downloadable spreadsheet
exports. Remote feeds can also be fetched via ``:url:`` when external HTTP
data sources are enabled.

.. smart-table:: Meridian Q1–Q2 Delivery & Budget Ledger
   :file: ../data/deliverables.csv
   :format: csv
   :encoding: utf-8-sig
   :header-rows: 1
   :stub-columns: 1
   :calendar-file: ../data/pi_calendar.csv
   :period: PI-2027-Q1, PI-2027-Q2
   :start: 2027-01-01
   :end: 2027-06-30
   :start-column: Start
   :end-column: End
   :period-match: overlap
   :period-keep-undated:
   :resolve-period-cells: true
   :tags: platform or ops
   :tags-column: Tags
   :filter: Status=!Open
   :query: val("Hours") >= 16
   :compute: Cost=val("Hours") * val("Rate"), Weeks=ceil(val("Hours") / 8)
   :sort-by: Cost
   :sort-order: desc
   :columns: Deliverable, Owner, Status, Hours, Weeks, Cost, Link
   :widths: 22 10 14 10 10 14 20
   :width: 100%
   :align: center
   :class: meridian-budget-table
   :name: smart-table-full
   :xlink-columns: Link
   :total-label-column: Deliverable
   :total-label: Summary
   :summary-rows:
      Active Subtotal | Hours=SUM(col("Hours")), Cost=SUM(col("Cost"))
      Done Only | Hours=SUMIF(col("Status"), "Done", col("Hours")), Cost=SUMIF(col("Status"), "Done", col("Cost"))
      Share of All | Hours=PERCENT(SUM(col("Hours")), SUM(all_col("Hours")), 1)
   :row-tone: danger if Status == "Blocked", success if Status == "Done"
   :cell-tone: Hours:warning if val("Hours") >= 30
   :interactive: true
   :export: csv, xlsx, ods
   :export-filename: meridian-deliverables

Tables keyed by a single milestone timestamp rather than an interval span can
filter directly against ``:date-column:`` and resolve symbolic periods defined
in ``conf.py``.

.. smart-table:: Q1 Start-Date Milestone Window
   :file: ../data/deliverables.csv
   :calendar-file: ../data/pi_calendar.csv
   :date-column: Start
   :period: PI-2027-Q1
   :columns: Deliverable, Owner, Status, Start
   :sort-by: Start
   :sort-order: asc
