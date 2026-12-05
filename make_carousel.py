"""Builds the LinkedIn carousel: outputs/rfm_carousel.pdf (1080 x 1350 pages, 4:5).

Text slides are drawn here; chart slides reuse the PNGs the notebook writes to outputs/.
Run after rfm.ipynb:  python make_carousel.py
"""
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import FancyBboxPatch

OUT = Path("outputs")
SURFACE, INK, INK2, INK3, RULE = "#fcfcfb", "#0b0b0b", "#52514e", "#8a8984", "#e8e7e3"
BLUE_DK, BLUE, ORANGE, GREY = "#184f95", "#3987e5", "#eb6834", "#d6d5d0"
TINT_BLUE, TINT_ORANGE = "#eef4fc", "#fdf0ea"
REPO = "github.com/danish13-stack/rfm-segmentation"

mpl.rcParams.update({"font.family": ["Segoe UI", "DejaVu Sans"], "text.color": INK,
                     "figure.facecolor": SURFACE, "savefig.facecolor": SURFACE, "pdf.fonttype": 42})

slides = []          # each entry: a function that draws on a fresh figure


def slide(fn):
    slides.append(fn)
    return fn


def page(fig, n, total):
    fig.text(0.94, 0.972, f"{n} / {total}", ha="right", va="top", fontsize=9, color=INK3)


def kicker(fig, text, color=BLUE_DK):
    fig.text(0.08, 0.90, text.upper(), fontsize=11, fontweight="bold", color=color, va="top")


def title(fig, text, y=0.86, size=30):
    fig.text(0.08, y, text, fontsize=size, fontweight="bold", va="top", linespacing=1.15)


def body(fig, text, y, size=15, color=INK2, x=0.08):
    fig.text(x, y, text, fontsize=size, color=color, va="top", linespacing=1.45)


def card(fig, x, y, w, h, fill):
    fig.patches.append(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.015",
                                      transform=fig.transFigure, facecolor=fill, edgecolor="none"))


def image_slide(path):
    def draw(fig):
        ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off")
        ax.imshow(plt.imread(path))
    return draw


# ---------------------------------------------------------------- slides
@slide
def cover(fig):
    fig.text(0.08, 0.80, "Give every\ncustomer\n10% off?", fontsize=58, fontweight="bold", va="top", linespacing=1.05)
    fig.text(0.08, 0.43, "61%", fontsize=96, fontweight="bold", color=BLUE_DK, va="top")
    body(fig, "of that discount goes to customers\nwho'd buy anyway.", 0.27, size=21, color=INK)
    fig.text(0.08, 0.10, "RFM customer segmentation  ·  built by a PM, step by step", fontsize=12, color=INK3)
    fig.text(0.92, 0.10, "swipe →", fontsize=13, color=BLUE_DK, ha="right", fontweight="bold")


@slide
def problem(fig):
    kicker(fig, "The problem")
    title(fig, "Every customer gets\nthe same treatment")
    body(fig, "Discounts go to people who'd buy anyway.\nValuable customers slip away unnoticed.", 0.69, size=16)
    body(fig, "RFM fixes that with just purchase history. No ML.", 0.585, size=16, color=INK)
    rows = [("R", "Recency", "How recently did they buy?"),
            ("F", "Frequency", "How often do they buy?"),
            ("M", "Monetary", "How much are they worth?")]
    for i, (k, name, q) in enumerate(rows):
        y = 0.42 - i * 0.13
        card(fig, 0.08, y, 0.84, 0.105, TINT_BLUE)
        fig.text(0.12, y + 0.052, k, fontsize=40, fontweight="bold", color=BLUE_DK, va="center")
        fig.text(0.24, y + 0.068, name, fontsize=17, fontweight="bold", va="center")
        fig.text(0.24, y + 0.032, q, fontsize=13.5, color=INK2, va="center")
    body(fig, "Score each 1–5  →  group into 7 segments  →  one action per segment", 0.065, size=12.5, color=INK3)


@slide
def data(fig):
    kicker(fig, "The data")
    title(fig, "1 million order lines.\n4,240 customers worth scoring.")
    body(fig, "UCI Online Retail II: a UK online gift shop, 2009–2011", 0.69, size=14)
    steps = [("Raw order lines", "1,067,371", None),
             ("Duplicates (two Excel sheets overlap)", "−34,335", None),
             ("Cancellations", "−19,104", None),
             ("No customer ID: guest checkouts", "−234,437", "16% of revenue is invisible to RFM"),
             ("Zero prices, postage, fees, test items", "−2,916", None),
             ("Keep the last 12 months", "377,025", None)]
    y = 0.62
    for label, num, note in steps:
        strong = num[0] != "−"
        fig.text(0.08, y, label, fontsize=14, color=INK if strong else INK2, va="top",
                 fontweight="bold" if strong else "normal")
        fig.text(0.92, y, num, fontsize=15, ha="right", va="top", fontweight="bold",
                 color=BLUE_DK if strong else INK2)
        if note:
            fig.text(0.08, y - 0.033, note, fontsize=11.5, color=ORANGE, va="top")
            y -= 0.03
        fig.lines.append(plt.Line2D([0.08, 0.92], [y - 0.05] * 2, color=RULE, lw=1, transform=fig.transFigure))
        y -= 0.075
    card(fig, 0.08, 0.075, 0.84, 0.08, TINT_BLUE)
    fig.text(0.5, 0.115, "4,240 customers  ·  £7.87M net revenue", fontsize=17, fontweight="bold",
             color=BLUE_DK, ha="center", va="center")


@slide
def gotcha(fig):
    kicker(fig, "Lesson 1", ORANGE)
    title(fig, "A cleaning rule created\nmy #1 customer")
    card(fig, 0.08, 0.47, 0.84, 0.22, TINT_ORANGE)
    fig.text(0.12, 0.655, "Customer 16446", fontsize=13, color=INK2, va="top")
    fig.text(0.12, 0.615, "Looked like", fontsize=13, color=INK2, va="top")
    fig.text(0.12, 0.575, "£168,470", fontsize=40, fontweight="bold", va="top")
    fig.text(0.56, 0.615, "Really spent", fontsize=13, color=INK2, va="top")
    fig.text(0.56, 0.575, "£2.90", fontsize=40, fontweight="bold", color=ORANGE, va="top")
    body(fig, "They ordered 80,995 craft kits, then cancelled\n12 minutes later.\n\n"
              "\"Drop cancellations\" deletes the cancellation line,\nbut keeps the original order.",
         0.42, size=15.5)
    body(fig, "Fix: net revenue = orders − cancellations − refunds.", 0.17, size=15.5, color=INK)
    body(fig, "Cancelled + refunded in one year: 6.8% of revenue.", 0.12, size=13, color=INK3)


@slide
def rules(fig):
    kicker(fig, "Lesson 2")
    title(fig, "The rules ARE\nthe segmentation")
    body(fig, "Same 4,240 customers. Three standard rule sets.", 0.69, size=15.5)
    data_ = [("Value-led", 13.7), ("Frequency-led", 15.1), ("R×F grid", 23.2)]
    fig.text(0.08, 0.625, "% of customers called \"Champions\"", fontsize=12.5, color=INK3, va="top")
    for i, (name, v) in enumerate(data_):
        y = 0.56 - i * 0.065
        fig.text(0.08, y, name, fontsize=13.5, va="center", color=INK2)
        w = 0.50 * v / 25
        fig.patches.append(FancyBboxPatch((0.30, y - 0.018), w, 0.036, boxstyle="round,pad=0,rounding_size=0.006",
                                          transform=fig.transFigure, facecolor=BLUE_DK if i == 0 else GREY,
                                          edgecolor="none"))
        fig.text(0.31 + w, y, f"{v:.0f}%", fontsize=14, fontweight="bold", va="center")
    body(fig, "Two of them agree on only 2 in 3 customers.", 0.36, size=15.5, color=INK)
    fig.lines.append(plt.Line2D([0.08, 0.92], [0.30] * 2, color=RULE, lw=1, transform=fig.transFigure))
    body(fig, "And scoring can invent differences:", 0.27, size=15.5, color=INK)
    body(fig, "1,500 identical one-time buyers got two different\nfrequency scores, decided by customer ID order.\n"
              "So I wrote the rules on raw order counts.", 0.215, size=14)


@slide
def kmeans(fig):
    kicker(fig, "Lesson 3")
    title(fig, "K-means is a good check,\nnot a decision-maker")
    rows = [("Agreed at the extremes", "Lost customers formed an 88%-pure cluster.", TINT_BLUE, BLUE_DK),
            ("Found something new", "A VIP tier inside Champions: 5% of customers\n= 45% of revenue.", TINT_BLUE, BLUE_DK),
            ("Missed what matters", "The 58 \"Can't Lose\" customers vanished into\nbigger clusters. A small group isn't a dense\nblob, even when it's worth the most.", TINT_ORANGE, ORANGE)]
    y = 0.66
    for head, text, fill, col in rows:
        h = 0.07 + 0.033 * text.count("\n")
        card(fig, 0.08, y - h, 0.84, h + 0.035, fill)
        fig.text(0.12, y + 0.012, head, fontsize=15.5, fontweight="bold", color=col, va="top")
        fig.text(0.12, y - 0.025, text, fontsize=13.5, color=INK2, va="top", linespacing=1.4)
        y -= h + 0.07
    body(fig, "Rules drive the actions. Clustering checks them.", 0.11, size=15.5, color=INK)


@slide
def pm_calls(fig):
    kicker(fig, "The PM calls behind it")
    title(fig, "5 decisions the data\ncouldn't make for me")
    calls = [("Net revenue, not gross", "M = money the business actually kept"),
             ("Raw order counts", "\"1 order = one-time buyer\" beats \"F-score 2\""),
             ("Value-led segments", "Champions & Can't Lose need top-20% spend"),
             ("Budget follows value at risk", "Can't Lose gets a call. Lost gets one email."),
             ("No discounts for Champions", "Every action is tested against a holdout")]
    for i, (head, sub) in enumerate(calls):
        y = 0.66 - i * 0.115
        fig.text(0.08, y, f"{i + 1}", fontsize=30, fontweight="bold", color=BLUE, va="top")
        fig.text(0.17, y - 0.004, head, fontsize=16.5, fontweight="bold", va="top")
        fig.text(0.17, y - 0.045, sub, fontsize=13.5, color=INK2, va="top")


@slide
def cta(fig):
    fig.text(0.08, 0.78, "Same budget.\nSpent where it\nchanges something.", fontsize=40, fontweight="bold", va="top", linespacing=1.1)
    body(fig, "Full notebook, every cleaning step\nand the code:", 0.43, size=17)
    card(fig, 0.08, 0.255, 0.84, 0.085, TINT_BLUE)
    fig.text(0.5, 0.297, REPO, fontsize=16, fontweight="bold", color=BLUE_DK, ha="center", va="center")
    body(fig, "Which segment would you spend on first?", 0.17, size=17, color=INK)
    fig.text(0.08, 0.07, "Data: UCI Online Retail II (CC BY 4.0)", fontsize=10, color=INK3)


# Order: hook → problem → data → lesson 1 → results charts → lessons 2–3 → actions → PM calls → CTA
ORDER = [cover, problem, data, gotcha,
         image_slide(OUT / "01_treemap_customers_vs_revenue.png"),
         image_slide(OUT / "02_heatmap_recency_x_frequency.png"),
         rules, kmeans,
         image_slide(OUT / "03_segment_action_table.png"),
         pm_calls, cta]

if __name__ == "__main__":
    import sys
    preview = Path(sys.argv[1]) if len(sys.argv) > 1 else None   # optional: folder for per-page PNG previews
    pdf_path = OUT / "rfm_carousel.pdf"
    with PdfPages(pdf_path) as pdf:
        for n, draw in enumerate(ORDER, 1):
            fig = plt.figure(figsize=(7.2, 9), dpi=150)
            draw(fig)
            page(fig, n, len(ORDER))
            pdf.savefig(fig, dpi=150)
            if preview:
                preview.mkdir(parents=True, exist_ok=True)
                fig.savefig(preview / f"{n:02d}.png")
            plt.close(fig)
    print(f"wrote {pdf_path} ({len(ORDER)} pages)")
