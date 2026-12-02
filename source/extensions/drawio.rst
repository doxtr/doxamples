``doxtr-drawio``
================

Vector and raster exports from multi-page ``.drawio`` diagrams integrate into
documentation without maintaining separate exported image files by hand.

Direct Diagram Embedding
------------------------

When a single-page or default-tab architecture sketch needs no caption or frame,
``.. drawio-image::`` renders the diagram directly from its source file with
project defaults.

.. drawio-image:: ../data/topology.drawio

Scaled Figures for Named Pages
------------------------------

Multi-page diagrams can target a specific tab by name instead of fragile numeric
indices, applying transparent backgrounds, scaled export resolution, and
centered figure typography.

.. drawio-figure:: ../data/topology.drawio
   :page-name: Gateway
   :alt: Meridian Gateway Topology
   :export-scale: 110
   :transparency: true
   :width: 80%
   :align: center

   Gateway Tier: Edge client TLS termination and policy enforcement hop.

Layer Filtering and Exhaustive Export Tuning
--------------------------------------------

Complex schematics frequently bundle annotation overlays and multiple
subsystems inside a single ``.drawio`` artifact. Combining ``:layer-selection:``
with pixel-bounded export dimensions, explicit output format, target hyperlinks,
and figure styling options demonstrates the complete surface of both
``.. drawio-image::`` and ``.. drawio-figure::``.

.. drawio-image:: ../data/topology.drawio
   :page-index: 0
   :format: png
   :export-width: 720
   :export-height: 360
   :transparency: true
   :layer-selection: 0
   :height: 200px
   :align: center
   :alt: Gateway Base Layer Without Annotation Overlay
   :target: https://example.com/meridian/gateway
   :loading: lazy
   :class: drawio-inline-full
   :name: drawio-img-full

While ``.. drawio-image::`` embeds compact inline schematics filtered down to a
single layer, ``.. drawio-figure::`` pairs explicit export scaling, percentage
widths, and container classes with an indexed storage-tier diagram on page two.

.. drawio-figure:: ../data/topology.drawio
   :page-index: 1
   :format: png
   :transparency: true
   :export-scale: 120
   :width: 80%
   :scale: 95%
   :align: center
   :alt: Meridian Storage Tier Diagram
   :target: https://example.com/meridian/mesh
   :loading: lazy
   :class: drawio-fig-img
   :figwidth: 85%
   :figclass: meridian-drawio-figure
   :figname: drawio-storage-full

   Storage Tier: Multi-page Draw.io export targeting index 1 with full figure controls.
