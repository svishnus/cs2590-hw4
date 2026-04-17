TARGET = hw4-report
TEX = pdflatex
TEXFLAGS = -interaction=nonstopmode -halt-on-error

.PHONY: all pdf clean distclean view

all: pdf

pdf: $(TARGET).pdf

$(TARGET).pdf: $(TARGET).tex header.tex colm2024_conference.sty
	$(TEX) $(TEXFLAGS) $(TARGET).tex
	$(TEX) $(TEXFLAGS) $(TARGET).tex

clean:
	rm -f $(TARGET).aux $(TARGET).log $(TARGET).out $(TARGET).toc \
	      $(TARGET).fls $(TARGET).fdb_latexmk $(TARGET).synctex.gz \
	      $(TARGET).bbl $(TARGET).blg $(TARGET).nav $(TARGET).snm $(TARGET).vrb

distclean: clean
	rm -f $(TARGET).pdf

view: pdf
	xdg-open $(TARGET).pdf >/dev/null 2>&1 &
