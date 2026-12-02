``doxtr-hugo``, ``doxtr-asciidoc``, ``doxtr-rag`` & ``doxtr-cli``
=================================================================

``doxtr-hugo`` — Static Site Export
-----------------------------------

Easy
^^^^

.. code-block:: bash

   sphinx-build -b hugo source build/hugo

Medium
^^^^^^

.. code-block:: python
   :caption: conf.py (Hugo Front Matter & Bundle Mode)

   doxtr_hugo_bundle_mode = "leaf"
   doxtr_hugo_front_matter = "yaml"
   doxtr_hugo_image_format = "svg"
   doxtr_hugo_math = "katex"

All Bells & Whistles
^^^^^^^^^^^^^^^^^^^^

.. stylebox:: highlight-section
   :title: Multi-Theme Hugo Preview Matrix
   :tone: info

   ``doxtr-hugo`` emits leaf bundles, shortcode-mapped admonitions, static
   PlantUML/D2/Draw.io diagrams, and Hugo theme overlay configs ready for
   ``doxtr-cli preview``.

``doxtr-asciidoc`` — AsciiDoc Export
------------------------------------

Easy
^^^^

.. code-block:: bash

   sphinx-build -b asciidoc source build/asciidoc

Medium
^^^^^^

.. code-block:: python
   :caption: conf.py (AsciiDoc Target)

   extensions = ["doxtr_asciidoc"]
   asciidoc_show_comments = False
   asciidoc_admonition_style = "block"

All Bells & Whistles
^^^^^^^^^^^^^^^^^^^^

.. code-block:: text
   :caption: Sample Emitted AsciiDoc Fragment

   == Meridian Edge Gateway

   [NOTE]
   ====
   Exported cleanly with cross-references, tables, and admonition blocks.
   ====

``doxtr-rag`` & ``doxtr-cli`` — Knowledge Base & Unified CLI
-------------------------------------------------------------

Easy
^^^^

.. code-block:: bash

   doxtr build --html --pdf
   doxtr preview build/html

Medium
^^^^^^

.. code-block:: python
   :caption: conf.py (doxtr-rag Dual-Store Indexing)

   rag_embedding_provider = "bge-m3"
   rag_shared_store_mode = "http"
   rag_local_store_mode = "embedded"
   rag_max_chunk_chars = 2000

All Bells & Whistles
^^^^^^^^^^^^^^^^^^^^

.. stylebox:: default
   :title: Release & RAG Ingestion Profile
   :tone: secondary

   Dual-store ChromaDB ingestion with fail-closed security classification
   paired with unified ``doxtr-cli`` build, stage, and nginx/Python preview
   workflows inside ``doxtr/reactor:latest``.
