``doxtr-prez``
==============

``doxtr-prez`` embeds theme-aware interactive presentations directly inside
documentation pages, expands into fullscreen cinema mode (press ``F``, click
**Fullscreen**, or jump straight into fullscreen via
:prez-link:`Launch Meridian Showcase <meridian-showcase>` or
:prez-link:`Diagram Zoom Tour <meridian-showcase/1>`), compiles real LuaLaTeX
Beamer decks styled with your active Doxtr light or dark palette, adapts cleanly
for zero-JavaScript EPUB3, and flattens cleanly into Confluence articles.

Embedded Interactive Showcase
-----------------------------

.. presentation:: Meridian Platform Showcase
   :id: meridian-showcase
   :subtitle: Interactive Layer-Zoom, Media & Multi-Format Output
   :author: Meridian Engineering
   :transition: slide
   :transition-speed: default

   .. slide:: Meridian Platform Architecture
      :layout: title
      :background-image: ../assets/parts/part1_panda_showcase.png
      :background-overlay: rgba(15, 23, 42, 0.56)
      :transition: fade

      .. slide-text:: Meridian Core 2.0
         :effects: gradient,glow
         :size: 2xl
         :align: center

      Interactive embedded slides styled automatically by the active Doxtr
      theme — press ``F`` for Fullscreen or open slide 2 directly via
      ``?prez=meridian-showcase&slide=1``.

      .. notes::

         Use arrow keys to advance slides or click Fullscreen (F) for cinema presentation mode.

   .. slide:: Dynamic D2 Multi-Layer Drill-Down
      :transition: zoom

      .. slide-diagram:: ../data/platform_architecture.d2
         :diagram-id: meridian-arch
         :mode: tour
         :caption: Click "doxtr shop" or advance fragments to zoom through nested D2 layers

         .. zoom-step::
            :focus: doxtr_shop
            :caption: 1. Camera zooms smoothly into the doxtr shop service node

         .. zoom-step::
            :layer: layers.doxtr_shop
            :caption: 2. Drill into the doxtr shop internal services layer

         .. zoom-step::
            :layer: layers.doxtr_shop.layers.backend_internals
            :caption: 3. Inspect backend internals (API Gateway -> Queue -> Worker)

         .. zoom-step::
            :scenario: scenarios.outage
            :caption: 4. Overlay the Identity Outage scenario diagram

      .. slide:: Raster Region-of-Interest (ROI) Zoom
         :transition: zoom-in fade-out

         Vertical sub-slide (``1.1``) demonstrating asymmetric transition
         ``zoom-in fade-out`` and normalized percentage ROI camera zoom.

         .. slide-diagram:: ../assets/parts/part3_panda_extensions.png
            :format: raster
            :mode: tour
            :caption: Focused ROI camera crop (20%, 15%, 55%, 55%)

            .. zoom-step::
               :focus: 20%,15%,55%,55%
               :caption: Center ROI camera focus

      .. notes::

         Click linked nodes in HTML to explore interactively; PDF, EPUB3, and Confluence expand every zoom step in sequence.

   .. slide:: Media, Columns & Semantic Tones
      :layout: two-column
      :transition: flip
      :transition-speed: fast

      .. slide-columns::
         :widths: 1 1
         :align: center

         .. slide-column::

            .. slide-box:: Production Telemetry
               :tone: success

               - Availability: :slide-fx:`badge,success|99.99%`
               - Rollout Mode: :slide-fx:`highlight|Zero-Downtime`
               - Legacy Path: :slide-fx:`strike|Manual Sync`

            .. slide-box:: Deployment Alert
               :tone: warning

               Rolling canary checks run on every region.

         .. slide-column::

            .. slide-youtube:: dQw4w9WgXcQ
               :start: 0:15
               :end: 1:15
               :facade: true
               :title: Meridian Architecture Briefing
               :caption: Privacy-enhanced click-to-load YouTube facade (QR card in Beamer PDF)

   .. slide:: Three-Level Slide Transitions & Code
      :transition: convex

      Transitions cascade cleanly: **Global** (``conf.py``) -> **Deck**
      (``.. presentation::``) -> **Slide** (``.. slide::``, including explicit
      ``none``).

      .. code-block:: rst

         .. presentation:: Platform Deck
            :id: platform-deck
            :transition: slide

            .. slide:: Deep Dive
               :transition: zoom

               .. slide-diagram:: arch.d2
                  :mode: tour

      .. fragment::
         :effect: fade-up
         :index: 0

         Authored once in reStructuredText — rendered cleanly across HTML, Beamer PDF, EPUB3, and Confluence.
