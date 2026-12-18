---
name: figure
description: Makes and checks publication-quality scientific figures in matplotlib, following Ram Seshadri's rules (one sans-serif font at one size, black text, colour-blind-safe colours with redundant markers, tall single-column layout, aligned equal panels labelled (a), (b)). Use when making, restyling or reviewing a plot or figure for a paper, SI, poster, proposal, thesis or talk, or when the user says "/figure", "paper figure", "publication figure", "make this plot better" or "fix this figure". Not for dashboards, web charts or quick diagnostic plots.
---

# Paper figures

Rules from Ram Seshadri (UCSB): his 2020 thread (x.com/XtlStruc/status/1261528874367586304), slides "Preparing figures for publications and presentations" (2020 and 2022, mrlweb.mrl.ucsb.edu/~seshadri/Seshadri-Figures.pdf) and "Writing papers" (2014). Items marked [+] are additions.

## Workflow
1. Decide the one message of the figure. Remove every panel, inset and annotation that does not serve it.
2. Start the script with the style, and draw at final print size:
   ```python
   import sys, os
   sys.path.insert(0, os.path.expanduser("~/.claude/skills/figure/scripts"))
   import paperfig as pf
   fig, axes = pf.panels(2)          # stacked square panels, one column, shared x
   axes[0].plot(x, y, **pf.series(0), label="ours")
   pf.save(fig, "figure_1")          # checks, then writes PDF, PNG and quarter-size PNG
   ```
3. Fix each problem that `save` prints, or state why the exception is justified.
4. Open the PNG and the `_quarter.png`. If any text in the quarter-size image is unreadable, enlarge the text or simplify.

## Text
- One sans-serif typeface: Arial or Helvetica (Myriad is fine). [+] Liberation Sans is the metric-equivalent fallback on Linux.
- One font size for everything: axis labels, ticks, legend, panel labels, insets.
- Black text only. No bold.
- The key quantity is the ratio of text size to plot width at final size. Never fix small text by scaling the image: resize in the plotting script.
- Variables in italics (*T* = 300 K), a space before units, a true minus sign (−), "300 K to 2 K" for ranges, "0.2" not ".2".
- Keep notes and explanations out of the graphic. Put them in the caption or main text.

## Axes
- Log scale: label the quantity itself, "Energy (eV)", never "log(Energy)".
- Few major and minor ticks, with a similar number on both axes.
- Lines thick enough to survive shrinking.
- Shared axes: show tick labels and axis labels once.

## Colour
- Blue and orange first: strong contrast, visible to most colour-blind readers. Few colours, the same ones throughout the paper.
- No primary red, blue, green or yellow. Never rely on red against green. Yellow is invisible on white.
- Redundant coding: each series differs in colour and also in marker or line style, for example filled against open symbols. The figure must work in black and white.

## Layout
- Prefer tall, single-column figures to wide, two-column ones.
- Square panels are a good default.
- Panels have equal size and are aligned.
- Panel labels are (a), (b), (c), not A or a, at the same position in every panel.
- Question six panels.
- Replace an inset with a second panel where possible: it takes no more space. If an inset stays, keep its text and symbols at full size, and omit its axis labels when it shows the same data.
- Put the legend in the plot. The caption must not say "dashed orange line".
- The same file must work in a paper, a slide and a proposal.

## Images and structures
- Micrographs: crop square, remove the instrument's text strip, redraw a large, legible scale bar.
- Crystal structures: draw related structures to the same scale. Do not use the default VESTA compass.
- Instrument output: export the raw data and re-plot it. Never use the vendor's plot.

## Export and caption
- Vector (PDF, SVG, EPS) for plots. Do not copy and paste from plotting software into Word or PowerPoint.
- Caption: detailed and self-contained, so the reader need not search the text.

## Existing figures
To restyle, find the script that made the figure and edit that. Do not change data, axis ranges or filters without saying so.
To review an image only, go through the sections above and list violations, worst first.
