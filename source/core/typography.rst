Typography & Sectioning
=======================

Heading Levels & Prose
----------------------

Section Hierarchy Demo
^^^^^^^^^^^^^^^^^^^^^^

Running prose combines **strong emphasis**, *italic phrasing*, ``inline_code()``,
super\ :sup:`script`, sub\ :sub:`script`, :kbd:`Ctrl+K`, and footnote
references [#fn1]_.

Subsection Detail
"""""""""""""""""

Meridian services target deterministic latency with repeatable deployments and
minimal operator toil.

.. [#fn1] Benchmark measurements captured on three-node clusters with mTLS active.

Quotes, Epigraphs & Line Blocks
-------------------------------

.. epigraph::

   Simplicity is prerequisite for reliability.

   -- Edsger W. Dijkstra

| Meridian Platform — Region EU-Central
| Edge POP Fleet: Frankfurt, Zurich, Amsterdam
| SLA Tier: Platinum (99.99%)

Mathematics & Glossary
----------------------

Inline probability density :math:`p(x) = \frac{1}{\sigma\sqrt{2\pi}} e^{-\frac{(x-\mu)^2}{2\sigma^2}}`
and discrete latency bound:

.. math::

   \text{P99}(L) \le \mu + 2.326 \sigma

.. glossary::

   Edge POP
      Regional ingress node terminating client TLS and routing gRPC frames.

   Canary Cohort
      Isolated traffic slice receiving candidate release builds prior to GA.
