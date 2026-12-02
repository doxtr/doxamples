``doxtr-music``
===============

Musical notation, chord sheets, Roman-numeral harmonic analysis, and imported
scores share semantic theme colors across HTML, EPUB3, and light/dark LaTeX PDF.

Inline Chord Roles and Minimal Lead Sheets
------------------------------------------

Prose analysis uses inline roles directly in flowing text: begin on
:chord:`Cmaj7` in key :key:`C`, move through :roman:`IV` (:chord:`F`), and
resolve on :chord:`G7`. A bare ``.. song::`` directive formats ChordPro stanzas
with zero extra options.

.. song::

   {title: Meridian Opening Chorus}
   {key: C}
   {start_of_verse}
   [C]Service [Am]mesh in [F]steady [G]flight
   {end_of_verse}

Stacked Chords, Transposed Progressions, and Song Includes
----------------------------------------------------------

Songwriters working outside inline ChordPro brackets can author spaced
chord-over-lyric blocks via ``.. chord-line::`` with semi-tone transposition and
Roman-numeral substitution, pair progressions via ``.. chord-progression::``,
or include external ``.cho`` arrangements directly via ``.. song-include::``.

.. chord-line::
   :key: D
   :roman-numerals:

   {title: Stanza Lead Sheet}
   {key: C}
   Verse 1
   Am        F
   Routing traffic through the night
   C         G
   Health probes green on every site

.. chord-progression::
   :transpose: 2

   C | Am | F | G
   Dm | G7 | C | C

.. song-include:: ../data/anthem.cho
   :key: A
   :format: chordpro

Ensemble Duets, Full Granular Typography, Score Imports, and Catalogs
---------------------------------------------------------------------

For polished anthology editions, ``.. song::`` exposes fine-grained font, size,
foreground color, and surface controls for all five structural layers
(``title``, ``metadata``, ``roman``, ``chord``, ``lyrics``) alongside custom
alongside templates, multi-singer highlighting, and semantic ``dd:`` tokens.

.. song::
   :key: G
   :roman-display: alongside
   :roman-format: {chord} [{roman}]
   :format: chordpro
   :singer-colors: A: dd:primary, B: dd:secondary
   :title-font: sans
   :title-size: 1.5em
   :title-color: dd:primary
   :title-background: dd:surface
   :metadata-font: sans
   :metadata-size: 0.85em
   :metadata-color: dd:text_muted
   :metadata-background: dd:surface
   :roman-font: monospace
   :roman-size: 0.8em
   :roman-color: dd:secondary:contrast:fg:page
   :roman-background: dd:surface_alt
   :chord-font: sans
   :chord-size: 0.9em
   :chord-color: dd:primary:contrast:fg:page
   :chord-background: dd:surface_alt
   :lyrics-font: serif
   :lyrics-size: 1em
   :lyrics-color: dd:text
   :lyrics-background: dd:page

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

Standard notation exchange formats load directly through
``.. import-musicxml::`` and ``.. import-abc::``, automatically participating in
key selection, transposition, and catalog indexing.

.. import-musicxml:: ../data/chorale.musicxml
   :key: F
   :roman-display: alongside

.. import-abc:: ../data/fanfare.abc
   :key: A

Finally, ``.. song-list::`` and ``.. song-index::`` compile searchable,
cross-referenced directories across every song registered during the build.

Song Directory
^^^^^^^^^^^^^^

.. song-list::
   :filter: key != ""
   :sort: title

.. song-index::
   :filter: title != ""
   :group-by: key
   :sort: title
   :style: index
