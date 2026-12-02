``doxtr-xlink``
===============

Easy
----

Inline external references resolve directly from ``.xlink`` definitions:
see :xlink:`meridian-gateway` or override the label as
:xlink:`API Reference <meridian-openapi>`.

Medium
------

Filtered link tables group references by tag and file:

.. xlink-list::
   :files: meridian
   :tags: platform

All Bells & Whistles
--------------------

Regex query filtering, auto-generated BibTeX citations (:cite:`meridian-raft`,
:cite:`meridian-d2-docs`), and interactive HTML search:

.. xlink-list::
   :query: re.search("meridian", title, re.IGNORECASE)

.. only:: html and not epub

   .. xlink-search::
      :title: Meridian Reference Explorer
      :results: 5, 10, 25

.. bibliography::
