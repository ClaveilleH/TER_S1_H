# Makefile pour la présentation
# Utilise latexmk si disponible, sinon pdflatex en fallback.

TEX = pres.tex
PDF = pres.pdf

LATEXMK := $(shell command -v latexmk 2>/dev/null || true)

.PHONY: all clean distclean view

all: $(PDF)

ifeq ($(LATEXMK),)
$(PDF): $(TEX)
	@echo "latexmk non trouvé, utilisation de pdflatex (2 passes)"
	@pdflatex -interaction=nonstopmode -halt-on-error $(TEX)
	@pdflatex -interaction=nonstopmode -halt-on-error $(TEX)
else
$(PDF): $(TEX)
	@echo "Compilation avec latexmk"
	@latexmk -pdf -interaction=nonstopmode $(TEX)
endif

# clean : supprime les fichiers temporaires mais conserve le PDF
clean:
	@echo "Suppression des fichiers temporaires..."
	@rm -f *.aux *.log *.nav *.snm *.out *.toc *.vrb *.fls *.fdb_latexmk *.synctex.gz *.bbl *.blg *.lof *.lot
	@if [ -n "$(LATEXMK)" ]; then latexmk -c >/dev/null 2>&1 || true; fi

# distclean : supprime aussi le PDF
distclean: clean
	@echo "Suppression du PDF..."
	@rm -f $(PDF)

# view : ouvre le PDF avec la commande par défaut (xdg-open sur Linux)
view: $(PDF)
	@xdg-open $(PDF) >/dev/null 2>&1 || true


# force : force la recompilation
force: 
	@pdflatex -interaction=nonstopmode -halt-on-error $(TEX)
	@pdflatex -interaction=nonstopmode -halt-on-error $(TEX)
	