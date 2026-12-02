``doxtr-music``
===============

Easy
----

Inline chord notation in running prose: start on :chord:`Cmaj7` in key
:key:`C`, pivot through :roman:`IV` (:chord:`F`), and resolve on :chord:`G7`.

.. song::

   {title: Meridian Opening Chorus}
   {key: C}
   {start_of_verse}
   [C]Service [Am]mesh in [F]steady [G]flight
   {end_of_verse}

Medium
------

.. chord-line::

   {title: Stanza Lead Sheet}
   Verse 1
   Am        F
   Routing traffic through the night
   C         G
   Health probes green on every site

.. chord-progression::
   :key: C

   C | Am | F | G
   Dm | G7 | C | C

.. song-include:: ../data/anthem.cho
   :key: A

All Bells & Whistles
--------------------

.. song::
   :key: G
   :roman-display: alongside
   :singer-colors: A: #1D4ED8, B: #C2410C

   {title: Dual-Theme Release Duet}
   {artist: Meridian Choir}
   {key: G}
   {tempo: 108 BPM}
   {capo: 2}
   {meta: tags ensemble release}
   {start_of_verse: Verse 1}
   {singer: A}
   [G]Logs flow [D]down the [Em]telemetry [C]stream
   {singer: B}
   [G]Zero [D]alerts in the [C]monitor [G]beam
   {end_of_verse}
   {start_of_chorus: Chorus}
   [Em]Scale up [C]clean, [G]serve each [D]frame
   {end_of_chorus}

.. import-musicxml:: ../data/chorale.musicxml

.. import-abc:: ../data/fanfare.abc

Song Catalog
^^^^^^^^^^^^

.. song-list::
   :sort: title

.. song-index::
   :group-by: key
   :sort: title
