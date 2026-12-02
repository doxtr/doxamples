``doxtr-doto``
==============

Easy
----

Track inline documentation actions via :doto:`DOTO-01`:

.. doto:: Verify Prometheus Scrape Intervals
   :id: DOTO-01
   :priority: medium
   :status: open

   Confirm 15-second scrape cadence across edge nodes.

Medium
------

.. doto:: Zero-Downtime Key Rotation Runbook
   :id: DOTO-02
   :assignee: bob
   :priority: high
   :status: in-progress
   :due: 2027-02-15
   :tags: security, ops
   :progress: 55

   Update operator playbook covering staged signing key rollover.

.. doto:: Deprecate Legacy v0 Webhook Format
   :id: DOTO-03
   :assignee: carol
   :priority: low
   :status: blocked
   :due: 2027-04-01
   :tags: api
   :depends-on: DOTO-02

   Pending partner migration completion on legacy queues.

.. doto-list::
   :format: table
   :columns: id, title, assignee, priority, status, progress

All Bells & Whistles
--------------------

.. doto:: Compact Audit Sign-Off with RACI
   :id: DOTO-04
   :assignee: alice
   :priority: critical
   :status: done
   :due: 2027-01-25
   :tags: security, release
   :progress: 100
   :raci: responsible alice, accountable bob, informed carol
   :latex-layout: compact
   :created: 2027-01-02
   :updated: 2027-01-25

   Final SOC2 evidence bundle signed and attached to release tag.

.. doto-list::
   :format: cards
   :priority: high, critical, medium

.. doto-summary::
   :group-by: priority
   :show-chart: true
   :chart-type: bar

.. doto-archive::
