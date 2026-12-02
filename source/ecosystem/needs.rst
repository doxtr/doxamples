``sphinx-needs``
================

Easy
----

.. req:: Stateless Edge Routing
   :id: REQ-EDGE-01
   :status: open

   Gateway nodes must remain stateless across rolling restarts.

Medium
------

.. spec:: EdDSA JWT Verification
   :id: SPEC-AUTH-02
   :status: in_progress
   :tags: security, gateway
   :links: REQ-EDGE-01
   :xlink: [[ xlink('meridian-gateway') ]]

   All external requests verify Ed25519 signatures locally from cached JWKS keys.

All Bells & Whistles
--------------------

.. decision:: Adopt Dual-Palette Design Tokens
   :id: DEC-UI-03
   :status: implemented
   :tags: theme, accessibility
   :links: SPEC-AUTH-02
   :xlink: [[ xlink('meridian-openapi') ]]

   All UI components enforce WCAG AA contrast on light and dark surfaces.

.. risk:: Clock Skew Across Edge Regions
   :id: RISK-OPS-04
   :status: mitigated
   :tags: ops, security
   :links: SPEC-AUTH-02

   Mitigated by NTS-backed chrony sync and a 15-second token leeway window.

.. needtable::
   :columns: id, title, type, status, tags
   :style: table

.. needpie:: Needs by Status
   :labels: Open, In Progress, Implemented, Mitigated
   :legend:

   status == 'open'
   status == 'in_progress'
   status == 'implemented'
   status == 'mitigated'
