``sphinx-needs``
================

Traceable engineering requirements, technical specifications, architecture
decisions, and risk registers link directly into ``doxtr-xlink`` entries and
roll up into automated traceability matrices.

Core Requirement Capture
------------------------

A minimal ``.. req::`` item records an identifier and status in prose without
requiring custom attributes or cross-links.

.. req:: Stateless Edge Routing
   :id: REQ-EDGE-01
   :status: open
   :duration: 5
   :completion: 100

   Gateway nodes must remain stateless across rolling restarts.

Linked Specifications and External References
---------------------------------------------

Technical specifications refine parent requirements via ``:links:``, categorize
components with tags, and resolve external reference keys cleanly using
``:xlink:``.

.. spec:: EdDSA JWT Verification
   :id: SPEC-AUTH-02
   :status: in_progress
   :tags: security, gateway
   :links: REQ-EDGE-01
   :xlink: [[ xlink('meridian-gateway') ]]
   :duration: 8
   :completion: 60

   All external requests verify Ed25519 signatures locally from cached JWKS keys.

Architecture Decisions, Risk Registers, and Rollups
---------------------------------------------------

Complete traceability chains pair architectural decisions and mitigated risks
with automated ``.. needtable::`` catalogs, ``.. needpie::`` and
``.. needbar::`` status visualizations, ``.. needflow::`` dependency graphs,
and ``.. needgantt::`` delivery schedules.

.. decision:: Adopt Dual-Palette Design Tokens
   :id: DEC-UI-03
   :status: implemented
   :tags: theme, accessibility
   :links: SPEC-AUTH-02
   :xlink: [[ xlink('meridian-openapi') ]]
   :duration: 4
   :completion: 100

   All UI components enforce WCAG AA contrast on light and dark surfaces.

.. risk:: Clock Skew Across Edge Regions
   :id: RISK-OPS-04
   :status: mitigated
   :tags: ops, security
   :links: SPEC-AUTH-02
   :duration: 3
   :completion: 100

   Mitigated by NTS-backed chrony sync and a 15-second token leeway window.

.. needtable::
   :columns: id, title, type, status, tags
   :style: table
   :sort: id

.. needpie:: Needs by Status
   :labels: Open, In Progress, Implemented, Mitigated
   :legend:

   status == 'open'
   status == 'in_progress'
   status == 'implemented'
   status == 'mitigated'

.. needbar:: Needs by Type and Lifecycle
   :filter: docname == 'ecosystem/needs'
   :separator: ;
   :xlabels: Requirement, Specification, Decision, Risk
   :ylabels: Active, Resolved
   :legend:
   :stacked:

   type == 'req' and status in ['open', 'in_progress']; type == 'spec' and status in ['open', 'in_progress']; type == 'decision' and status in ['open', 'in_progress']; type == 'risk' and status in ['open', 'in_progress']
   type == 'req' and status in ['implemented', 'mitigated']; type == 'spec' and status in ['implemented', 'mitigated']; type == 'decision' and status in ['implemented', 'mitigated']; type == 'risk' and status in ['implemented', 'mitigated']

.. needflow:: Meridian Traceability Flow
   :filter: docname == 'ecosystem/needs'
   :show_legend:

.. needgantt:: Meridian Delivery Schedule
   :filter: docname == 'ecosystem/needs'
   :start_date: 2026-06-01
   :starts_after_links: links
   :show_legend:
