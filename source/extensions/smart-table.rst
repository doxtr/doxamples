``doxtr-smart-table`` & ``doxtr-data-core``
===========================================

Easy
----

.. smart-table:: Service Port Matrix
   :format: csv

   Service,Protocol,Port,Status
   Gateway,HTTPS,443,Done
   Broker,gRPC,8443,Active
   Metrics,HTTP,9090,Done

Medium
------

.. smart-table:: Excel Deliverables (Filtered & Sorted)
   :file: ../data/platform_plan.xlsx
   :sheet: Deliverables
   :filter: Status=!Planned
   :sort-by: Hours
   :sort-order: desc
   :columns: Deliverable, Team, Status, Hours, Rate, Cost
   :evaluate-formulas: true
   :total-columns: Hours, Cost

.. smart-table:: OpenDocument Team Velocity
   :file: ../data/team_velocity.ods
   :columns: section, name, StoryPoints, Team
   :total-columns: StoryPoints

All Bells & Whistles
--------------------

.. smart-table:: Multi-Row Budget, Period Window, Tones & Exports
   :file: ../data/deliverables.csv
   :period: current-pi
   :period-match: overlap
   :compute: Cost=val("Hours") * val("Rate"), Weeks=ceil(val("Hours") / 8)
   :columns: Deliverable, Owner, Status, Hours, Weeks, Cost, Link
   :xlink-columns: Link
   :total-label-column: Deliverable
   :summary-rows:
      Active Subtotal | Hours=SUM(col("Hours")), Cost=SUM(col("Cost"))
      Done Only | Hours=SUMIF(col("Status"), "Done", col("Hours")), Cost=SUMIF(col("Status"), "Done", col("Cost"))
      Share of All | Hours=PERCENT(SUM(col("Hours")), SUM(all_col("Hours")), 1)
   :row-tone: danger if Status == "Blocked", success if Status == "Done"
   :cell-tone: Hours:warning if val("Hours") >= 30
   :interactive: true
   :export: csv, xlsx, ods
   :export-filename: meridian-deliverables

.. csv-table-with-total:: DynaCSV Legacy Compatibility Table
   :file: ../data/deliverables.csv
   :header-rows: 1
   :columns: 0, 2, 3
   :formulas: 2=SUM(col(2))
   :total-label: Total Hours
   :total-label-column: 0
