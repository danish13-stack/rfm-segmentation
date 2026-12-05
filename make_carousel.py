"""Builds the LinkedIn carousel: outputs/rfm_carousel.pdf (1080 x 1350 pages, 4:5).

Text slides are drawn here; chart slides reuse the PNGs the notebook writes to outputs/.
Run after rfm.ipynb:  python make_carousel.py [preview_dir]
"""
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle

OUT = Path("outputs")
# palette: same hues as the charts, plus a navy for the bookend slides
SURFACE, INK, INK2, INK3, RULE = "#fcfcfb", "#0b0b0b", "#52514e", "#8a8984", "#e8e7e3"
NAVY, BLUE_DK, BLUE, ORANGE, GREY = "#0d366b", "#184f95", "#3987e5", "#eb6834", "#d6d5d0"
TINT_BLUE, TINT_ORANGE, MIST = "#eef4fc", "#fdf0ea", "#b9cbe6"     # MIST = secondary text on navy
REPO = "github.com/danish13-stack/rfm-segmentation"

mpl.rcParams.update({"font.family": ["Segoe UI", "Segoe UI Symbol", "DejaVu Sans"], "text.color": INK,
                     "figure.facecolor": SURFACE, "savefig.facecolor": SURFACE, "pdf.fonttype": 42})


# ---------------------------------------------------------------- building blocks
def rect(fig, x, y, w, h, color, r=0.0, z=0):
    style = f"round,pad=0,rounding_size={r}" if r else "square,pad=0"
    fig.patches.append(FancyBboxPatch((x, y), w, h, boxstyle=style, transform=fig.transFigure,
                                      facecolor=color, edgecolor="none", zorder=z))


def dark(fig):
    rect(fig, 0, 0, 1, 1, NAVY, z=-10)


def pill(fig, text, x, y, fill, ink="white", size=11):
    t = fig.text(x + 0.018, y, text.upper(), fontsize=size, fontweight="bold", color=ink, va="center")
    fig.canvas.draw()
    bb = t.get_window_extent().transformed(fig.transFigure.inverted())
    rect(fig, x, y - 0.019, bb.width + 0.036, 0.038, fill, r=0.019, z=-1)


def big_index(fig, text, color):
    """Huge faded number in the top-right corner of a lesson slide."""
    fig.text(0.95, 0.985, text, fontsize=150, fontweight="bold", color=color, ha="right", va="top", zorder=-5)


def title(fig, text, y=0.83, size=34, color=INK):
    fig.text(0.08, y, text, fontsize=size, fontweight="bold", va="top", linespacing=1.12, color=color)


def body(fig, text, y, size=16, color=INK2, x=0.08, weight="normal"):
    fig.text(x, y, text, fontsize=size, color=color, va="top", linespacing=1.45, fontweight=weight)


def progress(fig, n, total, on_dark=False):
    gap, x0, x1, y = 0.006, 0.08, 0.92, 0.035
    w = (x1 - x0 - gap * (total - 1)) / total
    for i in range(total):
        done = i < n
        col = (ORANGE if done else "#2b4f86") if on_dark else (BLUE_DK if done else RULE)
        rect(fig, x0 + i * (w + gap), y, w, 0.006, col, r=0.003)
    fig.text(0.92, 0.065, f"{n}/{total}", ha="right", va="center", fontsize=10,
             color=MIST if on_dark else INK3)


# ---------------------------------------------------------------- slides
def cover(fig):
    dark(fig)
    pill(fig, "RFM segmentation", 0.08, 0.90, ORANGE)
    fig.text(0.08, 0.84, "Give every\ncustomer\n10% off?", fontsize=64, fontweight="bold", color="white",
             va="top", linespacing=1.02)
    fig.text(0.075, 0.49, "61%", fontsize=150, fontweight="bold", color=ORANGE, va="top")
    body(fig, "of that discount goes to customers\nwho'd buy anyway.", 0.275, size=22, color="white")
    rect(fig, 0.08, 0.095, 0.25, 0.05, "white", r=0.025)
    fig.text(0.205, 0.12, "Swipe  →", fontsize=15, fontweight="bold", color=NAVY, ha="center", va="center")


def problem(fig):
    pill(fig, "The problem", 0.08, 0.90, BLUE_DK)
    title(fig, "Every customer gets\nthe same treatment")
    body(fig, "Discounts go to people who'd buy anyway.\nValuable customers slip away unnoticed.", 0.665, size=17)
    body(fig, "RFM fixes it with purchase history alone. No ML.", 0.565, size=17, color=INK, weight="bold")
    rows = [("R", "Recency", "How recently did they buy?", BLUE_DK),
            ("F", "Frequency", "How often do they buy?", BLUE),
            ("M", "Monetary", "How much are they worth?", ORANGE)]
    for i, (k, name, q, col) in enumerate(rows):
        y = 0.39 - i * 0.125
        rect(fig, 0.08, y, 0.84, 0.105, TINT_BLUE if col != ORANGE else TINT_ORANGE, r=0.018)
        rect(fig, 0.095, y + 0.0125, 0.104, 0.08, col, r=0.014)
        fig.text(0.147, y + 0.0525, k, fontsize=36, fontweight="bold", color="white", ha="center", va="center")
        fig.text(0.24, y + 0.07, name, fontsize=19, fontweight="bold", va="center")
        fig.text(0.24, y + 0.033, q, fontsize=14.5, color=INK2, va="center")


def data(fig):
    pill(fig, "The data", 0.08, 0.90, BLUE_DK)
    title(fig, "1,067,371 order lines in.\n4,240 customers out.", size=31)
    body(fig, "UCI Online Retail II · a UK online gift shop", 0.705, size=14.5, color=INK3)
    steps = [("Raw order lines", 1_067_371, ""),
             ("− duplicates", 1_033_036, "the two Excel sheets overlap"),
             ("− cancellations", 1_013_932, ""),
             ("− guest checkouts", 779_495, "16% of revenue: invisible to RFM"),
             ("− fees, postage, zero prices", 776_579, ""),
             ("Last 12 months only", 377_025, "")]
    top, h, step_h, full = 0.645, 0.045, 0.082, 0.84
    for i, (label, rows, note) in enumerate(steps):
        y = top - i * step_h
        w = full * rows / steps[0][1]
        last = i == len(steps) - 1
        col = BLUE_DK if (i == 0 or last) else ("#f6b394" if "guest" in label else "#9ec5f4")
        rect(fig, 0.08, y - h, w, h, col, r=0.008)
        txt = "white" if col == BLUE_DK else INK
        fig.text(0.095, y - h / 2, label, fontsize=13.5, fontweight="bold", color=txt, va="center")
        if w > 0.6:                                   # number inside the bar
            fig.text(0.08 + w - 0.015, y - h / 2, f"{rows:,}", fontsize=13.5, color=txt, va="center", ha="right")
        else:                                         # short bar: number just outside it
            fig.text(0.08 + w + 0.015, y - h / 2, f"{rows:,}", fontsize=16, fontweight="bold",
                     color=BLUE_DK, va="center")
        if note:
            fig.text(0.095, y - h - 0.006, note, fontsize=11.5, va="top",
                     color=ORANGE if "guest" in label else INK3, fontweight="bold" if "guest" in label else "normal")
    rect(fig, 0.08, 0.088, 0.84, 0.075, NAVY, r=0.018)
    fig.text(0.5, 0.1255, "4,240 customers  ·  £7.87M net revenue", fontsize=19, fontweight="bold",
             color="white", ha="center", va="center")


def gotcha(fig):
    dark(fig)
    big_index(fig, "01", "#163f77")
    pill(fig, "Lesson 1", 0.08, 0.90, ORANGE)
    title(fig, "A cleaning rule created\nmy #1 customer", color="white", size=34)
    body(fig, "LOOKED LIKE", 0.675, size=12.5, color=MIST, weight="bold")
    t = fig.text(0.08, 0.64, "£168,470", fontsize=62, fontweight="bold", color="white", va="top")
    fig.canvas.draw()
    bb = t.get_window_extent().transformed(fig.transFigure.inverted())
    fig.lines.append(plt.Line2D([bb.x0 - 0.01, bb.x1 + 0.01], [bb.y0 + bb.height * 0.45] * 2,
                                color=ORANGE, lw=7, transform=fig.transFigure, solid_capstyle="round"))
    body(fig, "REALLY SPENT", 0.50, size=12.5, color=MIST, weight="bold")
    fig.text(0.075, 0.47, "£2.90", fontsize=96, fontweight="bold", color=ORANGE, va="top")
    body(fig, "80,995 craft kits ordered, cancelled 12 minutes later.\n"
              "\"Drop cancellations\" deleted the cancellation line,\nbut kept the original order.",
         0.285, size=15.5, color="white")
    rect(fig, 0.08, 0.10, 0.84, 0.07, "#163f77", r=0.016)
    fig.text(0.11, 0.135, "Fix: net revenue = orders − cancellations − refunds", fontsize=14.5,
             fontweight="bold", color="white", va="center")


def rules(fig):
    big_index(fig, "02", TINT_BLUE)
    pill(fig, "Lesson 2", 0.08, 0.90, BLUE_DK)
    title(fig, "The rules ARE\nthe segmentation")
    body(fig, "Same 4,240 customers, three standard rule sets.\nHow many are \"Champions\"?", 0.675, size=16)
    bars = [("Value-led", 13.7, BLUE_DK), ("Frequency-led", 15.1, BLUE), ("R×F grid", 23.2, ORANGE)]
    for i, (name, v, col) in enumerate(bars):
        y = 0.545 - i * 0.075
        fig.text(0.08, y, name, fontsize=14.5, va="center", color=INK2)
        w = 0.48 * v / 23.2
        rect(fig, 0.30, y - 0.022, w, 0.044, col, r=0.01)
        fig.text(0.315 + w, y, f"{v:.0f}%", fontsize=19, fontweight="bold", va="center")
    rect(fig, 0.08, 0.205, 0.84, 0.115, TINT_ORANGE, r=0.018)
    fig.text(0.11, 0.2625, "2 in 3", fontsize=40, fontweight="bold", color=ORANGE, va="center")
    fig.text(0.37, 0.2625, "customers land in the same\nsegment under two of them.", fontsize=15,
             color=INK, va="center", linespacing=1.35)
    body(fig, "Scoring even split 1,500 identical one-time buyers\ninto two scores, by customer ID. "
              "So: rules on raw order counts.", 0.17, size=13.5, color=INK2)


def kmeans(fig):
    big_index(fig, "03", TINT_BLUE)
    pill(fig, "Lesson 3", 0.08, 0.90, BLUE_DK)
    title(fig, "K-means: a great check,\na bad decision-maker", size=32)
    rows = [("✓", "Agreed at the extremes", "Lost customers formed an 88%-pure cluster.", BLUE_DK, TINT_BLUE),
            ("★", "Found something new", "A VIP tier inside Champions:\n5% of customers = 45% of revenue.", BLUE, TINT_BLUE),
            ("✗", "Missed what matters", "The 58 \"Can't Lose\" customers vanished into\nbigger clusters. Small ≠ unimportant.", ORANGE, TINT_ORANGE)]
    y = 0.655
    for icon, head, text, col, fill in rows:
        h = 0.10 + 0.03 * text.count("\n")
        rect(fig, 0.08, y - h, 0.84, h, fill, r=0.018)
        rect(fig, 0.08, y - h, 0.014, h, col, r=0.007)
        fig.patches.append(Circle((0.155, y - h / 2), 0.034, transform=fig.transFigure, facecolor=col))
        fig.text(0.155, y - h / 2, icon, fontsize=22, color="white", ha="center", va="center", fontweight="bold")
        fig.text(0.22, y - 0.022, head, fontsize=17, fontweight="bold", color=col, va="top")
        fig.text(0.22, y - 0.062, text, fontsize=14, color=INK2, va="top", linespacing=1.4)
        y -= h + 0.03
    rect(fig, 0.08, 0.10, 0.84, 0.07, NAVY, r=0.016)
    fig.text(0.5, 0.135, "Rules drive the actions. Clustering checks them.", fontsize=15, fontweight="bold",
             color="white", ha="center", va="center")


def pm_calls(fig):
    pill(fig, "The PM calls", 0.08, 0.90, BLUE_DK)
    title(fig, "5 decisions the data\ncouldn't make for me")
    calls = [("Net revenue, not gross", "M = money the business actually kept"),
             ("Raw order counts", "\"1 order = one-time buyer\" beats \"F-score 2\""),
             ("Value-led segments", "Champions & Can't Lose need top-20% spend"),
             ("Budget follows value at risk", "Can't Lose gets a call. Lost gets one email."),
             ("No discounts for Champions", "Every action is tested against a holdout")]
    for i, (head, sub) in enumerate(calls):
        y = 0.64 - i * 0.112
        col = ORANGE if i == 4 else BLUE_DK
        fig.patches.append(Circle((0.115, y - 0.028), 0.036, transform=fig.transFigure, facecolor=col))
        fig.text(0.115, y - 0.028, str(i + 1), fontsize=22, fontweight="bold", color="white", ha="center", va="center")
        fig.text(0.19, y + 0.002, head, fontsize=18, fontweight="bold", va="top")
        fig.text(0.19, y - 0.04, sub, fontsize=14.5, color=INK2, va="top")


def cta(fig):
    dark(fig)
    pill(fig, "The takeaway", 0.08, 0.90, ORANGE)
    fig.text(0.08, 0.83, "Same budget.\nSpent where it\nchanges something.", fontsize=46, fontweight="bold",
             color="white", va="top", linespacing=1.08)
    body(fig, "Full notebook, every cleaning step and the code:", 0.43, size=16.5, color=MIST)
    rect(fig, 0.08, 0.30, 0.84, 0.09, "white", r=0.02)
    fig.text(0.5, 0.345, REPO, fontsize=16.5, fontweight="bold", color=NAVY, ha="center", va="center")
    fig.text(0.08, 0.22, "Which segment would you\nspend on first?", fontsize=24, fontweight="bold",
             color=ORANGE, va="top", linespacing=1.15)


def image_slide(path, label):
    """A notebook chart, framed on navy with a label above it."""
    def draw(fig):
        dark(fig)
        pill(fig, label, 0.08, 0.958, ORANGE, size=10)
        ax = fig.add_axes([0.08, 0.087, 0.84, 0.84]); ax.axis("off")   # 0.84×7.2in : 0.84×9in = 4:5, no stretch
        ax.imshow(plt.imread(path), aspect="auto")
    draw.on_dark = True
    return draw


for f in (cover, gotcha, cta):
    f.on_dark = True

# hook → problem → data → lesson 1 → result charts → lessons 2–3 → actions → PM calls → CTA
ORDER = [cover, problem, data, gotcha,
         image_slide(OUT / "01_treemap_customers_vs_revenue.png", "Who brings in the money"),
         image_slide(OUT / "02_heatmap_recency_x_frequency.png", "Where it sits"),
         rules, kmeans,
         image_slide(OUT / "03_segment_action_table.png", "What each segment gets"),
         pm_calls, cta]

if __name__ == "__main__":
    import sys
    preview = Path(sys.argv[1]) if len(sys.argv) > 1 else None   # optional: folder for per-page PNG previews
    pdf_path = OUT / "rfm_carousel.pdf"
    with PdfPages(pdf_path) as pdf:
        for n, draw in enumerate(ORDER, 1):
            fig = plt.figure(figsize=(7.2, 9), dpi=150)
            draw(fig)
            progress(fig, n, len(ORDER), on_dark=getattr(draw, "on_dark", False))
            pdf.savefig(fig, dpi=150)
            if preview:
                preview.mkdir(parents=True, exist_ok=True)
                fig.savefig(preview / f"{n:02d}.png")
            plt.close(fig)
    print(f"wrote {pdf_path} ({len(ORDER)} pages)")
