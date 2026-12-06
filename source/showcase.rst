Theme Showcase at a Glance
==========================

The Meridian v1.0 release coordinates :icon:`fa-solid fa-layer-group` edge
services, tracked via :xlink:`meridian-gateway`, release task :doto:`SHOW-101`,
and opening cadence :chord:`Cmaj7` in :key:`C` (:roman:`IV`).

.. note:: Release Freeze Window

   Production rollouts pause between ``2027-01-15`` and ``2027-01-19`` pending
   latency verification on the edge cluster.

.. warning:: Dark Mode Asset Verification

   Vector diagrams and contrast-checked containers adapt automatically across
   light and dark colour schemes.

.. stylebox:: highlight-section
   :title: Meridian Architecture Highlights
   :tone: info

   Multi-region ingress, policy enforcement, and real-time telemetry rendered
   from shared semantic design tokens.

Service Configuration
---------------------

Typed route policies and health checks pair captioned Python listings with
terminal command blocks.

.. code-block:: python
   :caption: gateway/router.py
   :linenos:

   from dataclasses import dataclass

   @dataclass(frozen=True)
   class RoutePolicy:
       service: str
       timeout_ms: int = 250
       require_mtls: bool = True

       def header_tag(self) -> str:
           return f"x-meridian-{self.service.lower()}"

.. code-block:: bash
   :caption: Verify Edge Cluster Health

   curl -sf https://gateway.meridian.internal/health | jq '.status'

Budget & Deliverables Overview
------------------------------

Computed cost columns, clickable ``xlink`` references, total rows, and
row-level semantic tones combine inside a unified deliverables ledger.

.. smart-table:: Meridian Q1 Deliverables
   :file: data/deliverables.csv
   :filter: Tags=!deprecated
   :compute: Cost=val("Hours") * val("Rate")
   :columns: Deliverable, Owner, Status, Hours, Cost, Link
   :xlink-columns: Link
   :total-columns: Hours, Cost
   :row-tone: danger if Status == "Blocked", success if Status == "Done"

Tracked Engineering Work
------------------------

Engineering action items and linked requirements surface priority badges,
progress bars, and traceability metadata side by side.

.. doto:: Harden Edge Token Rotation
   :id: SHOW-101
   :assignee: alice
   :priority: critical
   :status: in-progress
   :due: 2027-03-15
   :tags: platform, security
   :progress: 65

   Enable short-lived EdDSA signing keys across gateway nodes and audit
   failover metrics prior to cutover.

.. req:: Sub-20ms P99 Policy Verification
   :id: SHOW-REQ-01
   :status: open
   :tags: gateway, slo
   :xlink: [[ xlink('meridian-gateway') ]]

   Policy evaluation at the edge must complete under **20 ms at P99** across all
   regional POPs.

Service Architecture
--------------------

Paired light and dark D2 diagrams swap automatically with the active theme.

.. d2:: data/service_flow.d2
   :caption: Meridian Service Mesh Data Flow
   :width: 85%

Q1–Q2 Delivery Roadmap
----------------------

.. roadmap::
   :file: data/colored_roadmap.csv
   :title: Meridian Release Track
   :start: now() - 10 weeks

Security & Remediation Posture
------------------------------

Tracking :secops:`metric:total` exposures (:secops:`metric:open_count` open,
:secops:`metric:closed_count` closed, mean TTF :secops:`metric:ttf_avg_days`d)
with :secops:`CVE-2027-0412`.

.. secops-summary:: Meridian Security Posture
   :group-by: team

.. secops-timeline:: Remediation Schedule (Inline SVG)
   :renderer: svg
   :group-by: pi
   :show-calendar-bands: true

Engineering Anthem
------------------

.. song::
   :key: G
   :roman-display: alongside

   {title: Meridian Deploy Waltz}
   {subtitle: Release Candidate Fanfare}
   {key: G}
   {tempo: 112 BPM}
   {start_of_verse}
   [G]Ship the build on [D]Friday night, [Em]green across the [C]board,
   [G]All the tests [D]passing bright, [C]release [D]tag [G]stored.
   {end_of_verse}
