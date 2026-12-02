Admonitions & Containers
========================

Built-in Admonitions
--------------------

.. note:: Standard Note

   Informational callout rendered with theme info tokens.

.. tip:: Operational Tip

   Helpful guidance styled with theme success tokens.

.. hint:: Quick Hint

   Compact hint block for idiomatic patterns.

.. important:: Important Notice

   Critical configuration invariant required before rollout.

.. warning:: Warning Alert

   Non-fatal condition that requires operator inspection.

.. caution:: Caution Check

   Verify replica quorum before rotating cluster certificates.

.. danger:: Destructive Action

   Dropping primary ledger partitions cannot be undone automatically.

.. error:: Configuration Error

   Rejected policy manifest detected at pre-flight validation.

.. attention:: Attention Required

   Schema migration alters column ordering on downstream replicas.

.. seealso:: Related Reference

   Consult :doc:`../extensions/smart-table` for tabular token formatting.

Nested Admonitions
^^^^^^^^^^^^^^^^^^

.. warning:: Rolling Upgrade Sequence

   Drain active edge connections before restarting workers.

   .. note:: Graceful Shutdown

      Workers wait up to 30 seconds for in-flight RPCs to complete.

      .. tip:: Automated Verification

         Tail ``/health/ready`` until status transitions to ``draining``.

Generic & Named Containers
--------------------------

.. rubric:: Standalone Rubric Header

.. topic:: Deployment Topology Summary

   Isolated callout topic summarizing cluster placement across availability zones.

.. sidebar:: Cluster Quick Facts
   :subtitle: Meridian v1.0

   - 3 Control Plane Nodes
   - 12 Stateless Edge Proxies
   - Zero-downtime hot reload

.. container:: typewriter

   LOG [2027-01-12T08:42:11Z] gateway-eu1 ready=true peers=11 p99_ms=7.8

.. container:: highlight-section

   Highlighted section container drawing visual focus to release criteria.

.. container:: alice

   Have you verified the failover drills on ``eu-central-1``?

.. container:: bob

   Yes — traffic shifted to standby POPs in under 400 ms with zero dropped requests.

.. container:: folder

   Release Checklists, Audit Snapshots, and Capacity Forecasts.

Universal Stylebox (``doxtr-theme-core``)
-----------------------------------------

Easy
^^^^

.. stylebox:: default

   Default stylebox without extra options.

Medium
^^^^^^

.. stylebox:: highlight-section
   :title: Canary Deployment Guardrails
   :tone: success

   Promote builds only after 30 minutes of error-free telemetry.

All Bells & Whistles
^^^^^^^^^^^^^^^^^^^^

.. stylebox:: folder
   :title: Multi-Region Failover State
   :tone: warning
   :class: elevated-panel
   :name: stylebox-full

   Nested structured content works inside styleboxes across HTML, EPUB, and PDF:

   - **Primary**: ``eu-central-1`` (active)
   - **Standby**: ``eu-west-1`` (warm)
   - **RPO / RTO**: ``0s`` / ``< 5s``

.. stylebox:: default
   :notitle:
   :tone: primary

   Titleless primary-toned stylebox banner for compact visual dividers.
