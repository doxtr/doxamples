Admonitions & Containers
========================

Callout admonitions, sidebars, conversational containers, and theme-core
``.. stylebox::`` panels share a unified semantic color surface across HTML,
EPUB3, and light/dark PDF builds.

Built-in Admonitions
--------------------

Standard Sphinx admonitions map directly to the active theme's semantic
palette tokens so info, success, warning, and danger states maintain legible
contrast across every surface.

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

Multi-step runbooks often nest notes and tips inside outer warning callouts;
themes darken or lighten nested content surfaces subtly to preserve hierarchy.

.. warning:: Rolling Upgrade Sequence

   Drain active edge connections before restarting workers.

   .. note:: Graceful Shutdown

      Workers wait up to 30 seconds for in-flight RPCs to complete.

      .. tip:: Automated Verification

         Tail ``/health/ready`` until status transitions to ``draining``.

Generic & Named Containers
--------------------------

In addition to built-in admonitions, themes style rubrics, topic cards,
floating sidebars, and semantic container classes such as monospace log panels
and alternating dialog speakers.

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

Dialogue-style containers align left and right participants clearly during
incident postmortems and design reviews.

.. container:: alice

   Have you verified the failover drills on ``eu-central-1``?

.. container:: bob

   Yes — traffic shifted to standby POPs in under 400 ms with zero dropped requests.

.. container:: folder

   Release Checklists, Audit Snapshots, and Capacity Forecasts.

Universal Stylebox (``doxtr-theme-core``)
-----------------------------------------

While generic ``.. container::`` blocks rely on raw CSS or LaTeX names,
``.. stylebox::`` provides a theme-portable directive supporting titles,
semantic tones, custom classes, cross-link targets, and titleless banners.

Baseline Callout Panel
^^^^^^^^^^^^^^^^^^^^^^

With no extra options beyond its layout style, ``.. stylebox:: default``
renders a balanced panel using the active theme's default surface tokens.

.. stylebox:: default

   Default stylebox without extra options.

Titled Semantic Highlight
^^^^^^^^^^^^^^^^^^^^^^^^^

Adding a header title and semantic ``:tone:`` turns a highlight container into
an unmistakable operational callout.

.. stylebox:: highlight-section
   :title: Canary Deployment Guardrails
   :tone: success

   Promote builds only after 30 minutes of error-free telemetry.

Framed and Titleless Full-Option Panels
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Combining custom CSS hooks, reference labels, nested lists, and the ``:notitle:``
flag exercises the complete ``.. stylebox::`` parameter surface for both rich
structured blocks and sleek inline banners.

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
