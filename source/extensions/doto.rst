``doxtr-doto``
==============

Structured task directives embed actionable work items directly alongside
design prose, rolling up into filtered boards, dependency cards, progress
charts, and audit archives.

Inline Task Capture
-------------------

Every task can be referenced inline via its role—such as :doto:`DOTO-01`—while
a minimal ``.. doto::`` block requires only a title, an identifier, and short
descriptive prose.

.. doto:: Verify Prometheus Scrape Intervals
   :id: DOTO-01

   Confirm 15-second scrape cadence across edge nodes.

Scheduled Engineering Backlog and Tabular Boards
------------------------------------------------

As sprints take shape, tasks gain ownership, priorities, schedules, tags, and
explicit dependencies. A tabular ``.. doto-list::`` consolidates active work
across selected columns sorted by urgency and target date.

.. doto:: Zero-Downtime Key Rotation Runbook
   :id: DOTO-02
   :assignee: bob
   :priority: high
   :status: in-progress
   :due: 2027-02-15
   :estimate: 6h
   :tags: security, ops
   :progress: 55
   :latex-layout: default

   Update operator playbook covering staged signing key rollover across regional
   POPs.

.. doto:: Deprecate Legacy v0 Webhook Format
   :id: DOTO-03
   :assignee: carol
   :priority: low
   :status: blocked
   :due: 2027-04-01
   :estimate: 4h
   :tags: api
   :depends-on: DOTO-02

   Pending partner migration completion on legacy queues.

.. doto-list::
   :format: table
   :columns: id, title, assignee, priority, status, progress
   :sort: priority, due
   :order: desc
   :icon-mode: icon-text

RACI Governance, Rich Filters, Analytics, and Archives
------------------------------------------------------

Compliance and release gates use the full task metadata schema, including
``:raci:`` responsibility matrices, completion percentages, audit timestamps,
and compact LaTeX card layouts.

.. doto:: Compact Audit Sign-Off with RACI
   :id: DOTO-04
   :assignee: alice
   :priority: critical
   :status: done
   :due: 2027-01-25
   :estimate: 12h
   :tags: security, release
   :depends-on: DOTO-02
   :progress: 100
   :raci: responsible alice, accountable bob, consulted dave, informed carol
   :created: 2027-01-02
   :updated: 2027-01-25
   :latex-layout: compact

   Final SOC2 evidence bundle signed and attached to release tag.

Filtered ``.. doto-list::`` views slice the combined backlog by assignee,
priority, status, exclusion list, date window, regex pattern, archived
history, viewport height, and icon presentation mode.

.. doto-list::
   :assignee: alice, bob, carol
   :priority: critical, high, medium, low
   :status: open, in-progress, done
   :exclude-status: blocked
   :tags: security, ops, api, release
   :due-after: 2027-01-01
   :due-before: 2027-12-31
   :regex: Rotation|Audit|Webhook|Key|Scrape
   :sort: priority, due
   :order: desc
   :limit: 10
   :format: cards
   :show-archived: true
   :columns: id, title, assignee, priority, status, due, progress
   :icon-mode: icon-text

Focused dependency queries isolate downstream work blocked or enabled by a
prerequisite task ID, rendering compact list rows with pure icon indicators.

.. doto-list::
   :depends-on: DOTO-02
   :format: list
   :icon-mode: icon

On interactive HTML builds, ``.. doto-list::`` also supports drag-ready
Kanban columns and a split-pane email layout bounded by ``:visible-tasks:``.

.. only:: html and not epub

   .. doto-list::
      :format: kanban
      :icon-mode: icon-text

   .. doto-list::
      :format: email
      :visible-tasks: 5
      :icon-mode: icon-text

Executive rollups pair grouped metrics from ``.. doto-summary::`` with bar
charts and an immutable ``.. doto-archive::`` record of previously retired
milestones.

.. doto-summary::
   :group-by: priority, status
   :assignee: alice, bob, carol
   :status: open, in-progress, blocked, done
   :priority: critical, high, medium, low
   :tags: security, ops, release
   :show-chart: true
   :chart-type: bar

.. doto-archive::
