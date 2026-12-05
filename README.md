# 🎯 RFM Customer Segmentation

**Find out which customers to treat differently, using nothing but purchase history. No machine learning needed.**

This is Week 1 of my Martech build series, where I build martech product features as a PM to understand the product decisions behind them.

**The problem:** an online retailer treats every customer the same. Discounts go to people who would buy anyway, and valuable customers who are slipping away get ignored.
**The approach:** score every customer on **R**ecency, **F**requency and **M**onetary value, group them into 7 segments, and give each segment its own action, channel, budget and success metric.

> My earlier churn models (Waze, KKBox) predicted *who* will leave. RFM adds *how much each customer is worth saving*.

Everything is in one notebook: [`rfm.ipynb`](rfm.ipynb).

---

## Contents

1. [The result in three pictures](#1-the-result-in-three-pictures)
2. [What is RFM? (in 60 seconds)](#2-what-is-rfm-in-60-seconds)
3. [What the notebook does, step by step](#3-what-the-notebook-does-step-by-step)
4. [Gotchas worth knowing](#4-gotchas-worth-knowing)
5. [The product decisions](#5-the-product-decisions)
6. [Getting started](#6-getting-started)
7. [How the project is organised](#7-how-the-project-is-organised)
8. [Limitations](#8-limitations)

---

## 1. The result in three pictures

| Who brings in the money | Where it sits | What we do about it |
|---|---|---|
| ![Treemap: share of customers vs share of revenue](outputs/01_treemap_customers_vs_revenue.png) | ![Heatmap: recency × frequency](outputs/02_heatmap_recency_x_frequency.png) | ![Segment to action table](outputs/03_segment_action_table.png) |

**Headline numbers** (4,240 customers, 12 months to 9 Dec 2011):

| Segment | % of customers | % of revenue | What we do |
|---|---|---|---|
| Champions | 14% | **61%** | Recognition and early access. **No discounts** |
| Loyal | 26% | 22% | Cross-sell and a loyalty tier to reach Champion |
| Promising | 17% | 6% | Next-order nudge based on the first basket |
| New | 11% | 2% | Welcome series |
| At Risk | 10% | 4% | Personalised win-back |
| Can't Lose | 1% | 3% | Personal outreach: the highest budget per customer |
| Hibernating/Lost | 21% | 4% | One cheap email, then stop |

A blanket 10% discount would send **61% of its cost to Champions**, who already order about every 27 days.

---

## 2. What is RFM? (in 60 seconds)

For each customer, three numbers:

| | Question | How it's measured here |
|---|---|---|
| **R**ecency | How recently did they buy? | Days since their last order (lower is better) |
| **F**requency | How often do they buy? | Number of orders in the last 12 months |
| **M**onetary | How much are they worth? | **Net** revenue: purchases minus cancellations and refunds |

Each number is scored 1–5 by quintiles (top 20% = 5). Simple rules then turn the scores into named segments that a marketing team can act on.

---

## 3. What the notebook does, step by step

| Step | What happens |
|---|---|
| **1. Clean** | Removes duplicates, cancellations, guest checkouts, zero or negative quantities and prices, and non-product codes (postage, fees). Keeps the last 12 months. A row-count "waterfall" shows what each rule removed. |
| **2. R / F / M** | One row per customer. M = net revenue (purchases − cancellations − refunds). |
| **3. Score 1–5** | Quintiles, with Recency reversed. An audit shows what tie-breaking does to Frequency. |
| **4. Segment rules** | Three rule sets compared side by side (frequency-led, value-led, R×F grid). The value-led one was chosen. |
| **5. Profile** | % of customers, % of revenue, average and median R/F/M per segment, plus headline candidates. |
| **6. PM layer** | Action, channel, budget priority and success metric per segment, all measured against a holdout group. |
| **7. K-means check** | Clusters log-scaled RFM and compares the clusters with the rule-based segments. |
| **8. Visuals** | The three 1080×1350 PNGs above, in `outputs/`. |

---

## 4. Gotchas worth knowing

- **"Drop cancellations" keeps half of each cancelled order.** The biggest line in the data (80,995 craft kits, £168k) was cancelled 12 minutes later. If you delete only the cancellation line, the customer looks like a £168k Champion. Their real net spend was **£2.90**. Fix: net out cancellations.
- **Two sensible rules can combine into a fake VIP.** A £38,970 keying error (60 baskets at £649.50 instead of £4.95) was reversed with a "Manual" credit. Dropping all "Manual" lines as non-product removes the refund but keeps the order. Fix: drop non-product *purchases*, but keep Manual credits as refunds.
- **Quintiles invent differences when values are tied.** 35% of customers ordered exactly once. Forcing equal 20% bins gave ~850 of them F-score 1 and ~650 identical customers F-score 2, depending only on customer ID order. Fix: write the segment rules on raw order counts.
- **The two Excel sheets overlap** (1–9 Dec 2010 appears in both, about 23k duplicate rows). Combining them without deduplicating double-counts that period.
- **Guest checkouts are invisible.** 16% of revenue has no customer ID, so RFM can't see it at all.
- **The snapshot date matters for a seasonal business.** Measured on 10 Dec, right after the Christmas rush, 30% of customers had last ordered in November, so recency looks great. The same analysis run in July would look very different.

---

## 5. The product decisions

RFM looks objective, but the segmentation comes from the rules. Two rule sets applied to the same customers put only about two-thirds of them in the same segment. These were the calls:

1. **M is net revenue.** It should be money the business actually kept.
2. **Non-product codes are out; Manual refunds stay in.** Postage isn't a purchase, but a refund is still money returned.
3. **Rules use raw order counts, not tie-broken F-scores.** "1 order = one-time buyer" is easy to explain; "F-score 2" isn't.
4. **Value-led rules (Option B).** Champions and Can't Lose need top-20% spend, because the point is *how much a customer is worth saving*.
5. **Budget follows value at risk, not segment size.** Can't Lose is 58 customers worth 1.9× the average customer each, so it gets the most budget per customer.
6. **Rules drive the actions; K-means is the check.** K-means agrees at the extremes but can't see Can't Lose: 58 people don't form a dense cluster, even though they matter more than their size.

---

## 6. Getting started

You need Python 3.10+.

**1. Get the code**
```bash
git clone https://github.com/danish13-stack/rfm-segmentation.git
cd rfm-segmentation
```

**2. Create a virtual environment and install the packages**
```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux
pip install -r requirements.txt
```

**3. Download the dataset** (about 45 MB, not stored in this repo)

Download [UCI Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii), unzip it, and put `online_retail_II.xlsx` in a folder called `data/`:
```
rfm-segmentation/
└── data/
    └── online_retail_II.xlsx
```

**4. Run the notebook**
```bash
jupyter notebook rfm.ipynb
```
The first run reads the Excel file (about 2 minutes) and saves a fast parquet copy. Later runs take a few seconds.

---

## 7. How the project is organised

```
rfm-segmentation/
├── rfm.ipynb              ← the whole analysis, steps 0–8
├── make_carousel.py       ← builds the LinkedIn carousel PDF from the outputs
├── requirements.txt
├── outputs/
│   ├── 01_treemap_customers_vs_revenue.png
│   ├── 02_heatmap_recency_x_frequency.png
│   ├── 03_segment_action_table.png
│   ├── rfm_carousel.pdf       ← the 11-page carousel: the whole story in slides
│   ├── segment_profile.csv    ← % customers, % revenue, avg/median R/F/M per segment
│   └── segment_actions.csv    ← action, channel, budget, success metric per segment
└── data/                  ← you add the dataset here (git-ignored)
```

---

## 8. Limitations

- **One retailer, one year, one snapshot date.** Thresholds such as 30, 90 and 240 days fit this business; yours will differ.
- **A mix of wholesale and retail buyers.** The biggest accounts look like wholesalers. A real CRM would probably segment B2B and B2C separately.
- **Revenue, not margin.** M doesn't know which orders were profitable.
- **The actions aren't tested yet.** The PM table is a plan. Each action needs a holdout test (see my [A/B test calculator](https://github.com/danish13-stack/ab-test-calculator)) before anyone can say it works.

---

*Data: [UCI Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii) (Chen, 2019), CC BY 4.0.*
