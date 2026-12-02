PlantUML, Diagrams, OpenAPI & Todo
==================================

Alongside Doxtr-authored extensions, Meridian projects bundle standard Sphinx
tools for sequence diagrams, cloud topology icons, OpenAPI specs, and authoring
checklists.

PlantUML Sequence Diagrams (``sphinxcontrib.plantuml``)
-------------------------------------------------------

Compact Inline Sequence
^^^^^^^^^^^^^^^^^^^^^^^

Inline ``.. uml::`` blocks render quick service exchanges directly from short
text scripts inside the document source.

.. uml::

   Client -> Edge: GET /health
   Edge --> Client: 200 OK

Theme-Swapped Sequence Files
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

External ``.puml`` assets automatically resolve paired ``_dark.puml`` scripts
across dark HTML, EPUB3, and LuaLaTeX PDF builds while applying figure styling.

.. uml:: ../data/sequence.puml
   :caption: Token Issuance Sequence (Automatically Swaps ``_dark.puml``)
   :align: center

Cluster Architecture (``sphinx_diagrams``)
------------------------------------------

Python-driven cloud architecture graphs render clustered infrastructure nodes
directly from executable diagram scripts.

.. diagrams:: ../data/clustered_nodes.py

HTTP & OpenAPI (``sphinxcontrib.httpdomain``, ``sphinxcontrib.openapi``)
------------------------------------------------------------------------

REST endpoint descriptions combine concise manual HTTP directives with generated
OpenAPI specifications in the same chapter.

.. http:get:: /v1/tokens/(string:tenant_id)

   Retrieve active token metadata for ``tenant_id``.

   :query active: filter active-only keys (default ``true``)
   :statuscode 200: token metadata payload
   :statuscode 404: tenant not found

.. openapi:: ../data/meridian_api.json

Icons & Todo (``sphinxcontrib.icon``, ``sphinx.ext.todo``)
----------------------------------------------------------

Inline FontAwesome glyphs highlight service capabilities in running text, while
built-in Sphinx ``.. todo::`` notes roll into a consolidated checklist below.

Status badges with FontAwesome icons:
:icon:`fa-solid fa-shield-halved` TLS 1.3 Active |
:icon:`fa-solid fa-gauge-high` Sub-20ms P99 |
:icon:`fa-brands fa-github` CI Verified.

.. todo::

   Add regional latency histogram to Q2 capacity appendix.

.. todolist::
