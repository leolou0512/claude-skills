"""Matplotlib style, layout helpers and rule checks for paper figures."""
import re
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.colors import to_rgb
from matplotlib.text import Text

SIZE = 8          # pt, at final print size
COLUMN = 3.4      # inches, single column
# Blue and orange first (Seshadri), then black, grey, sky blue, vermilion. No green or yellow.
COLORS = ["#0072B2", "#E69F00", "#000000", "#7F7F7F", "#56B4E9", "#D55E00"]
MARKERS = ["o", "s", "^", "D", "v", "P"]
LINES = ["-", "--", "-.", ":", (0, (5, 1)), (0, (3, 1, 1, 1, 1, 1))]
PRIMARIES = {to_rgb(c) for c in ("r", "g", "b", "y", "lime", "yellow")}

mpl.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Arial", "Helvetica", "Liberation Sans", "DejaVu Sans"],
    "mathtext.fontset": "custom", "mathtext.rm": "sans", "mathtext.it": "sans:italic", "mathtext.cal": "sans",
    **{k: SIZE for k in ("font.size", "axes.labelsize", "axes.titlesize", "xtick.labelsize",
                         "ytick.labelsize", "legend.fontsize", "figure.titlesize")},
    "axes.linewidth": 0.7, "lines.linewidth": 1.2, "lines.markersize": 4,
    "xtick.direction": "in", "ytick.direction": "in", "xtick.top": True, "ytick.right": True,
    "legend.frameon": False, "pdf.fonttype": 42, "svg.fonttype": "none",
    "axes.prop_cycle": mpl.cycler(color=COLORS),
})


def series(i):
    """Colour, marker, fill and line style for series i (redundant coding)."""
    c = COLORS[i % 6]
    return dict(color=c, marker=MARKERS[i % 6], linestyle=LINES[i % 6],
                markerfacecolor="white" if i % 2 else c)


def panels(rows=1, cols=1, sharex=True, sharey=False, width=COLUMN, aspect=1.0):
    """Equal, aligned panels (square by default) with (a), (b) labels. Returns fig, flat axes."""
    w = width / cols
    fig, axes = plt.subplots(rows, cols, sharex=sharex, sharey=sharey, squeeze=False,
                             figsize=(width, rows * w * aspect), layout="constrained")
    axes = list(axes.flat)
    for i, ax in enumerate(axes):
        ax.set_box_aspect(aspect)
        ax.locator_params(nbins=5)
        if len(axes) > 1:
            ax.annotate(f"({chr(97 + i)})", (0, 1), xycoords="axes fraction", xytext=(0, 3),
                        textcoords="offset points", ha="left", va="bottom")
    return fig, axes


def check(fig):
    """Return a list of rule violations."""
    fig.canvas.draw()
    out = []
    texts = [t for t in fig.findobj(Text) if t.get_visible() and t.get_text().strip()]
    sizes = sorted({round(t.get_fontsize(), 1) for t in texts})
    if len(sizes) > 1:
        out.append(f"font sizes differ: {sizes}")
    if sizes and sizes[0] < 7:
        out.append(f"text too small: {sizes[0]} pt")
    for t in texts:
        s = t.get_text()
        if max(to_rgb(t.get_color())) > 0.05:
            out.append(f"text not black: {s!r}")
        if t.get_fontweight() in ("bold", "heavy", "black", "semibold") or (
                isinstance(t.get_fontweight(), int) and t.get_fontweight() >= 600):
            out.append(f"bold text: {s!r}")
    if len({t.get_fontname() for t in texts}) > 1:
        out.append(f"more than one typeface: {sorted({t.get_fontname() for t in texts})}")
    axes = [a for a in fig.axes if a.get_label() != "<colorbar>"]
    for a in axes:
        for name, scale in ((a.get_xlabel(), a.get_xscale()), (a.get_ylabel(), a.get_yscale())):
            if scale == "log" and re.search(r"\blog", name, re.I):
                out.append(f"log axis labelled as log: {name!r}")
        seen = set()
        for l in a.get_lines():
            if l.get_label().startswith("_"):
                continue
            key = (l.get_marker(), l.get_linestyle())
            if key in seen:
                out.append(f"series differs by colour only: {l.get_label()!r}")
            seen.add(key)
            if to_rgb(l.get_color()) in PRIMARIES:
                out.append(f"primary colour {l.get_color()!r}: {l.get_label()!r}")
    boxes = {tuple(round(v, 2) for v in a.get_position().size) for a in axes}
    if len(boxes) > 1:
        out.append(f"panels differ in size: {sorted(boxes)}")
    w, h = fig.get_size_inches()
    if w > h * 1.2:
        out.append(f"wide figure ({w:.1f} x {h:.1f} in): journals prefer tall")
    return out


def save(fig, stem, dpi=300):
    """Check, then write <stem>.pdf, <stem>.png and <stem>_quarter.png (legibility test)."""
    problems = check(fig)
    print("\n".join(f"PROBLEM {p}" for p in problems) or "OK: all checks pass")
    fig.savefig(f"{stem}.pdf")
    fig.savefig(f"{stem}.png", dpi=dpi)
    fig.savefig(f"{stem}_quarter.png", dpi=dpi / 4)
    return problems
