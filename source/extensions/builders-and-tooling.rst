``doxtr-hugo``, ``doxtr-asciidoc``, ``doxtr-rag`` & ``doxtr-cli``
=================================================================

Beyond custom reStructuredText directives, the Doxtr ecosystem includes builder
backends for static-site and AsciiDoc pipelines, a dual-store RAG indexer, and
a unified orchestration CLI. Each section below progresses from a zero-config
invocation through production-grade configuration covering the full parameter
surface.

``doxtr-hugo`` — Static Site Builder
------------------------------------

Single-Command Hugo Export
^^^^^^^^^^^^^^^^^^^^^^^^^^

With ``doxtr_hugo`` added to ``extensions``, a single Sphinx builder command
emits Hugo leaf bundles with TOML front matter and PNG assets.

.. code-block:: bash

   sphinx-build -b hugo source build/hugo

YAML Front Matter, SVG Diagrams, and MathJax Math
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Most Hugo themes expect YAML front matter, crisp SVG diagrams, client-side
MathJax formulas, and native Hugo callout shortcodes tailored for a clean
static site base URL.

.. code-block:: python
   :caption: conf.py (Standard Hugo Publication Setup)

   extensions = ["doxtr_hugo"]
   doxtr_hugo_front_matter = "yaml"
   doxtr_hugo_bundle_mode = "leaf"
   doxtr_hugo_image_format = "svg"
   doxtr_hugo_math = "mathjax"
   doxtr_hugo_admonitions = "shortcode"
   doxtr_hugo_base_url = "https://docs.example.com/meridian/"

Complete Hugo Site Assembly and Theme Overlays
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

When emitting a full VCS-ready Hugo site, every bundler, image-fallback, link,
table, skeleton, overlay, and post-emit hook setting can be specified
explicitly.

.. code-block:: python
   :caption: conf.py (Complete doxtr-hugo Parameter Surface)

   doxtr_hugo_front_matter = "yaml"          # "toml" | "yaml" | "json"
   doxtr_hugo_bundle_mode = "leaf"           # "leaf" | "flat"
   doxtr_hugo_emit_skeleton = "full"         # "full" | "content-only"

   doxtr_hugo_image_format = "auto"          # "auto" | "svg" | "png" | "webp"
   doxtr_hugo_raster_fallback = "png"        # "png" | "webp"
   doxtr_hugo_process_images = True
   doxtr_hugo_math = "mathml-passthrough"    # "png" | "mathjax" | "mathml-passthrough"
   doxtr_hugo_on_missing_backend = "warn-passthrough"

   doxtr_hugo_link_style = "relref"          # "relref" | "relative"
   doxtr_hugo_admonitions = "shortcode"      # "shortcode" | "html"
   doxtr_hugo_tables = "auto"                # "auto" | "html"
   doxtr_hugo_title_heading = "frontmatter"  # "frontmatter" | "body"

   doxtr_hugo_base_url = "https://docs.example.com/meridian/"
   doxtr_hugo_extra_front_matter = {"cascade": {"type": "docs"}}

   doxtr_hugo_theme = "docdock"
   doxtr_hugo_theme_config = {"params": {"showVisitedLinks": True}}
   doxtr_hugo_theme_source = {"kind": "module", "url": "github.com/example/theme"}
   doxtr_hugo_theme_overlay_dir = ".doxtr/hugo"
   doxtr_hugo_theme_hook = "meridian_docs.hooks:customize_hugo"

``doxtr-asciidoc`` — Antora & AsciiDoctor Builder
-------------------------------------------------

Default AsciiDoc Emission
^^^^^^^^^^^^^^^^^^^^^^^^^

Running the ``asciidoc`` builder converts doctrees directly into structured
``.adoc`` pages alongside an Antora-ready asset layout.

.. code-block:: bash

   sphinx-build -b asciidoc source build/asciidoc

Master Document and Highlighting Controls
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Typical team builds tune image formats, suppress Sphinx debug comments, enable
master book assembly, and align bibliography formatting with downstream
AsciiDoctor toolchains.

.. code-block:: python
   :caption: conf.py (Standard AsciiDoc Pipeline)

   extensions = ["doxtr_asciidoc"]
   doxtr_asciidoc_image_format = "svg"
   doxtr_asciidoc_debug_comments = False
   doxtr_asciidoc_generate_nav = True
   doxtr_asciidoc_generate_master = True
   doxtr_asciidoc_bibliography_style = "ieee"

Full Antora Layout, Conditions, and Ecosystem Integrations
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The complete ``doxtr_asciidoc_*`` configuration surface controls asset and
attachment folders, raster DPI, complexity fallback thresholds, intersphinx and
``sphinx-needs`` rendering, static ``xlink`` expansion, heading offset rules,
highlighter selection, and conditional blocks.

.. code-block:: python
   :caption: conf.py (Complete doxtr-asciidoc Parameter Surface)

   doxtr_asciidoc_output_dir = "asciidoc"
   doxtr_asciidoc_image_format = "svg"
   doxtr_asciidoc_image_dpi = 200
   doxtr_asciidoc_debug_comments = False
   doxtr_asciidoc_assets_dir = "images"
   doxtr_asciidoc_attachments_dir = "attachments"
   doxtr_asciidoc_generate_nav = True
   doxtr_asciidoc_table_complexity_threshold = 5000
   doxtr_asciidoc_resolve_intersphinx = True
   doxtr_asciidoc_needs_show_metadata = True
   doxtr_asciidoc_xlink_static = True
   doxtr_asciidoc_bibliography_style = "apa"
   doxtr_asciidoc_generate_master = True
   doxtr_asciidoc_heading_offset = "auto"
   doxtr_asciidoc_source_highlighter = "rouge"
   asciidoc_condition = True

``doxtr-rag`` — Dual-Store Knowledge Base Indexer
-------------------------------------------------

Embedded Local Indexing
^^^^^^^^^^^^^^^^^^^^^^^

Enabled as a standard Sphinx extension, ``doxtr_rag`` extracts chunks during
normal documentation builds and persists them into a local ChromaDB directory
and SQLite change cache with zero external infrastructure.

.. code-block:: python
   :caption: conf.py (Minimal Local RAG Extension)

   extensions = ["doxtr_rag"]
   rag_local_store_mode = "embedded"
   rag_local_store_path = ".doxtr/chroma"

Shared Org Store and Mount Ingestion
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Engineering teams add external mount ingestion, deterministic chunk limits, and
an HTTP shared store endpoint while recording every classification decision to
a JSONL security audit trail.

.. code-block:: python
   :caption: conf.py (Dual-Store Team Configuration)

   rag_shared_store_mode = "http"
   rag_shared_store_uri = "http://rag-hub.internal:8787"
   rag_local_store_mode = "embedded"
   rag_embedding_provider = "bge-m3"
   rag_external_mounts = ["../architecture-notes"]
   rag_max_chunk_chars = 2000
   rag_chunk_overlap_chars = 300

Complete Fail-Closed Tenant, Cache, and Port Profile
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Deploying both local and shared Chroma stores alongside dedicated loopback
service ports uses the full 17-key ``doxtr_rag`` configuration contract.

.. code-block:: python
   :caption: conf.py (Complete doxtr-rag Parameter Surface)

   rag_shared_store_uri = "http://127.0.0.1:8787"
   rag_local_store_path = ".doxtr/chroma"
   rag_external_mounts = ["../architecture-notes", "../runbooks"]
   rag_cache_db = ".doxtr/cache.db"
   rag_audit_log_path = ".doxtr/security_audit.jsonl"
   rag_embedding_provider = "bge-m3"

   rag_shared_store_mode = "http"
   rag_local_store_mode = "embedded"
   rag_shared_store_database = "doxtr_shared"
   rag_local_store_database = "doxtr_private"
   rag_store_tenant = "meridian_eng"
   rag_local_server_uri = "http://127.0.0.1:8788"

   rag_max_chunk_chars = 2000
   rag_chunk_overlap_chars = 300
   rag_shared_port = 8787
   rag_private_port = 8788
   rag_embed_port = 8789

``doxtr-cli`` — Release, Staging, and Preview CLI
-------------------------------------------------

Project Inspection and Staging Builds
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The ``doxtr`` CLI wraps configuration discovery, git metadata stamping, and
local HTTP/Nginx previews. Start by inspecting resolved project paths or
generating stamped staging artifacts.

.. code-block:: bash

   doxtr info
   doxtr test --watermark

Targeted Dry Runs and Theme Preview Server
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

During active authoring, flags scope builds cleanly to HTML or PDF, preview
alternating themes and color schemes locally, and enable live rebuild watching.

.. code-block:: bash

   doxtr info --project-dir . --config doxtr.toml --json
   doxtr test --dry-run --skip-confluence --watermark-text "RC-REVIEW"
   doxtr serve --theme aubergine --scheme dark --watch --port 8080

Complete Command and Option Matrix
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Every subcommand (``info``, ``test``, ``release``, and ``serve``) exposes fine
control over project roots, Confluence staging, watermark overrides, multi-version
preview roots, and Nginx/Python server backends inside ``doxtr/reactor:latest``.

.. code-block:: bash

   doxtr test --config doxtr.toml --project-dir . --confluence --watermark --output-dir build/test
   doxtr release --config doxtr.toml --project-dir . --dry-run --skip-pdf --skip-html --skip-confluence --output-dir build/release
   doxtr serve --config doxtr.toml --project-dir . --dir build/html --backend nginx --host 127.0.0.1 --port 8080 --versions-dir build/versions --nginx-template deploy/nginx.conf.j2
