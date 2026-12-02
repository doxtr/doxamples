``doxtr-xlink``
===============

Centralized ``.xlink`` link registries keep external URLs, semantic tags,
generated BibTeX citations, and interactive HTML reference directories consistent
across every output format.

Inline References and Default Directories
-----------------------------------------

In running prose, inline roles resolve directly from the project's ``xlinks/``
files—either displaying the registered title as with :xlink:`meridian-gateway`
or overriding the anchor text as with :xlink:`API Reference <meridian-openapi>`.
A bare ``.. xlink-list::`` with no options lists the entire registry sorted
alphabetically.

.. xlink-list::

Scoped Catalogs, File Grouping, and Citations
---------------------------------------------

Larger documentation sets narrow link catalogs by source file, allowed tag, and
sort direction. Filtering ``meridian.xlink`` to entries tagged ``platform`` or
``ops`` and grouping explicitly by tag keeps service references easy to scan
without adding subheadings to the Sphinx table of contents.

.. xlink-list::
   :files: meridian
   :tags: platform, ops
   :sort-by: title
   :order: asc
   :group-by: tag
   :render-link-icon: true
   :no-add-to-toctree:
   :id-prefix: mid-tags

Organizing links by source file highlights domain boundaries between platform
definitions and runbook catalogs, while prefix filtering and LaTeX footnote
rendering preserve clean print typography alongside cited articles such as
:cite:`meridian-raft` and :cite:`meridian-d2-docs`.

.. xlink-list::
   :id-starts-with: meridian-
   :sort-by: id
   :order: desc
   :group-by-file:
   :latex-show-urls: footnote
   :id-prefix: mid-files
   :class: compact-xlink-catalog

Query-Filtered Directories, Bookmark Exports, and Search
--------------------------------------------------------

At full scale, ``.. xlink-list::`` combines regex filters on ID, URL, and title
with a safe Python ``:query:`` predicate, nests groupings by tag and file,
generates downloadable Netscape browser bookmarks alongside the rendered list,
and controls LaTeX URL formatting explicitly.

.. xlink-list::
   :files: meridian, operations
   :tags: platform, api, ops
   :id-filter-regex: ^meridian-
   :url-filter-regex: example\.com
   :title-filter-regex: Meridian|Service|Production|Edge|Alert|SLO|Disaster
   :query: re.search("meridian|gateway|runbook|slo|alert", title, re.IGNORECASE)
   :sort-by: title
   :order: asc
   :group-by: tag, file
   :add-to-toctree:
   :id-prefix: full-dir
   :class: meridian-xlink-directory
   :render-link-icon: false
   :download-as-bookmarks: Meridian Engineering Bookmarks
   :download-as-bookmarks-external-link: https://example.com/meridian/bookmarks.html
   :render-list-with-bookmarks: after
   :latex-show-urls: inline

On interactive HTML builds, ``.. xlink-search::`` provides instant client-side
filtering across all registered links, both embedded directly inside a chapter
and as a floating overlay widget.

.. only:: html and not epub

   .. xlink-search::
      :title: Meridian Reference Explorer
      :results: 5, 10, 25
      :class: meridian-search-panel

   .. xlink-search::
      :title: Quick Link Overlay
      :results: 5, 10
      :class: meridian-search-overlay
      :overlay:

Auto-generated citations extracted from ``bib:*`` tags flow directly into the
chapter bibliography below.

.. bibliography::
