SPHINXBUILD   ?= sphinx-build
DOXTR         ?= doxtr
PYTHON        ?= /opt/venv/bin/python
SOURCEDIR      = source
BUILDDIR       = build
SPHINXOPTS    ?=

.PHONY: help clean html latexpdf latexpdf-light latexpdf-dark epub preview hugo asciidoc

help:
	@echo "Targets: html, latexpdf, latexpdf-light, latexpdf-dark, epub, preview, hugo, asciidoc, clean"

clean:
	rm -rf "$(BUILDDIR)"

html:
	DOXAMPLES_COLOR_SCHEME=$${DOXAMPLES_COLOR_SCHEME:-auto} \
		$(SPHINXBUILD) -b html -d "$(BUILDDIR)/doctrees-html" "$(SOURCEDIR)" "$(BUILDDIR)/html" $(SPHINXOPTS)

latexpdf-light:
	DOXAMPLES_COLOR_SCHEME=light \
		$(SPHINXBUILD) -b latex -d "$(BUILDDIR)/doctrees-latex-light" -D doxtr_color_scheme=light -D doxtr_dark_mode=0 "$(SOURCEDIR)" "$(BUILDDIR)/latex-light" $(SPHINXOPTS)
	$(MAKE) -C "$(BUILDDIR)/latex-light" all-pdf LATEXOPTS="-interaction=nonstopmode"
	mkdir -p "$(BUILDDIR)/latex"
	cp "$(BUILDDIR)/latex-light/doxamples.pdf" "$(BUILDDIR)/latex/doxamples-light.pdf"

latexpdf-dark:
	DOXAMPLES_COLOR_SCHEME=dark \
		$(SPHINXBUILD) -b latex -d "$(BUILDDIR)/doctrees-latex-dark" -D doxtr_color_scheme=dark -D doxtr_dark_mode=1 "$(SOURCEDIR)" "$(BUILDDIR)/latex-dark" $(SPHINXOPTS)
	$(MAKE) -C "$(BUILDDIR)/latex-dark" all-pdf LATEXOPTS="-interaction=nonstopmode"
	mkdir -p "$(BUILDDIR)/latex"
	cp "$(BUILDDIR)/latex-dark/doxamples.pdf" "$(BUILDDIR)/latex/doxamples-dark.pdf"

latexpdf: latexpdf-light latexpdf-dark

epub:
	DOXAMPLES_COLOR_SCHEME=$${DOXAMPLES_COLOR_SCHEME:-auto} \
		$(SPHINXBUILD) -b epub -d "$(BUILDDIR)/doctrees-epub" -D doxtr_color_scheme=auto -D doxtr_dark_mode=0 "$(SOURCEDIR)" "$(BUILDDIR)/epub" $(SPHINXOPTS)

preview:
	$(DOXTR) preview --project-dir . --artifacts all --pdf-pngs --out-dir "$(BUILDDIR)/previews"

hugo:
	$(SPHINXBUILD) -b hugo -d "$(BUILDDIR)/doctrees-hugo" "$(SOURCEDIR)" "$(BUILDDIR)/hugo" $(SPHINXOPTS)

asciidoc:
	$(SPHINXBUILD) -b asciidoc -d "$(BUILDDIR)/doctrees-asciidoc" "$(SOURCEDIR)" "$(BUILDDIR)/asciidoc" $(SPHINXOPTS)
