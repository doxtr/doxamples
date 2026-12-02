PlantUML, Diagrams, OpenAPI & Todo
==================================

PlantUML (``sphinxcontrib.plantuml``)
-------------------------------------

Easy
^^^^

.. uml::

   Client -> Edge: GET /health
   Edge --> Client: 200 OK

Medium & All Bells & Whistles (Light / Dark Swap)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. uml:: ../data/sequence.puml
   :caption: Token Issuance Sequence (Automatically Swaps ``_dark.puml``)
   :align: center

Cluster Architecture (``sphinx_diagrams``)
------------------------------------------

.. diagrams:: ../data/clustered_nodes.py

HTTP & OpenAPI (``sphinxcontrib.httpdomain``, ``sphinxcontrib.openapi``)
------------------------------------------------------------------------

.. http:get:: /v1/tokens/(string:tenant_id)

   Retrieve active token metadata for ``tenant_id``.

   :query active: filter active-only keys (default ``true``)
   :statuscode 200: token metadata payload
   :statuscode 404: tenant not found

.. openapi:: ../data/meridian_api.json

Icons & Todo (``sphinxcontrib.icon``, ``sphinx.ext.todo``)
----------------------------------------------------------

Status badges with FontAwesome icons:
:icon:`fa-solid fa-shield-halved` TLS 1.3 Active |
:icon:`fa-solid fa-gauge-high` Sub-20ms P99 |
:icon:`fa-brands fa-github` CI Verified.

.. todo::

   Add regional latency histogram to Q2 capacity appendix.

.. todolist::
