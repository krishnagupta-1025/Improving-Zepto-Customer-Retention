# Improving Zepto Customer Retention

**Every 1-star review is a customer about to leave.** This case study looks at one of the biggest frustrations in quick commerce: missing or damaged items, and slow, inconsistent resolution when they happen. It defines the problem, designs a photo-verified instant-refund flow, and sets out how to measure whether it brings customers back.

> Self-initiated case study using public data. Not affiliated with Zepto.

**Links:** [PRD](product/PRD.md) · [Interview guide](research/interview_guide.md) · [SQL analysis](sql/analysis.sql)

---

## What's in this repository

| Area | What it covers | Where |
|---|---|---|
| Problem & goal | Slow, inconsistent resolution of missing or damaged orders; goal: lift 30-day repeat orders | This README |
| Solution design | Photo-verified instant refund for low-value orders, with agent review for the rest | [PRD](product/PRD.md) |
| Metrics & experiment | Success metrics, guardrails, A/B test and phased rollout plan | [PRD](product/PRD.md) |
| User research | Interview guide and log template for weekly Zepto users | [Interview guide](research/interview_guide.md) |
| Review data pipeline | Python scraper for Zepto Play Store reviews | [scrape_reviews.py](scripts/scrape_reviews.py) |
| Review analysis | SQL queries for rating mix, complaint themes, trends and reply rates | [analysis.sql](sql/analysis.sql) |

## Next steps

- Run the review pipeline on 1,000+ recent reviews and publish the complaint-theme findings
- Add user survey and interview results
- Add Figma wireframes and a dashboard of the findings

---

## The solution

A **photo-verified instant refund** for missing or damaged items:

1. The user reports the issue within 30 minutes of delivery.
2. They pick the item and the problem (missing, damaged or wrong) and upload a photo.
3. Low-value orders from users with a good history are refunded instantly.
4. Everything else goes to a support agent with the details already filled in.

Full details: [PRD](product/PRD.md)

## How success is measured

| Type | Metric |
|---|---|
| Primary | 30-day repeat order rate of users who had an issue |
| Secondary | Median time to resolve a complaint |
| Guardrail | Refund cost as % of order value |
| Guardrail | Fraud rate on auto-refunds |

The fix would be A/B tested on a share of users first, then rolled out in phases, starting with low-value orders.

---

## Repository structure

```
Improving-Zepto-Customer-Retention/
├── data/            # Raw and cleaned review data (CSV)
├── scripts/         # Python script to collect reviews
├── notebooks/       # Cleaning and analysis notebooks
├── sql/             # SQL analysis queries
├── research/        # Interview guide and anonymised notes
├── product/         # PRD and RICE prioritization
└── dashboard/       # Power BI file and screenshots
```

## How to run the data collection

```bash
pip install -r requirements.txt
python scripts/scrape_reviews.py
```

This saves recent English reviews from the Indian Play Store to `data/zepto_reviews_raw.csv`. Usernames and profile images are not stored.

## Tools used

Python (pandas, google-play-scraper) · SQL · Markdown

## About me

**Krishna Gupta**, B.Tech Mechanical Engineering, Delhi Technological University (DTU), 2026
[LinkedIn](https://www.linkedin.com/in/krishna-gupta-5648b5255) · krishnagupta.office25@gmail.com
