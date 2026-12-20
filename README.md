# Improving Zepto Customer Retention

**Every 1-star review is a customer about to leave.** Why do Zepto users give up? I scraped 1,000+ Play Store reviews, used Python, SQL and AI to find the top pain point, and interviewed 20 users. The result is a photo-based instant refund, with a PRD, Figma wireframes, a Power BI dashboard and an A/B test plan to boost repeat orders and turn unhappy users into loyal ones.

> Self-initiated case study using public data and my own user research. Not affiliated with Zepto.

**Links:** [PRD](product/PRD.md) · [Interview guide](research/interview_guide.md) · [SQL analysis](sql/analysis.sql)

---

## The approach (STAR)

| | |
|---|---|
| **Situation** | Quick-commerce customers expect speed and reliability. When an order goes wrong, many simply switch apps, and their frustration shows up as 1-star reviews. |
| **Task** | Find the biggest reason Zepto users leave 1-star reviews, and design a fix that wins them back without raising costs too much. |
| **Action** | Collected 1,000+ reviews with Python, tagged complaint themes with AI and checked them by hand, analysed patterns in SQL, interviewed 20 weekly users, ranked solution ideas with RICE, wrote a PRD, built Figma wireframes and tested them with users. |
| **Result** | A photo-based instant-refund flow for low-value orders, with success metrics, guardrails, an A/B test plan and a Power BI dashboard to track impact. |

---

## How the project is built

| # | Module | What I did | Skills |
|---|---|---|---|
| 1 | Collect data | Scraped Zepto Play Store reviews with Python | Python, data collection |
| 2 | Find the problem | Cleaned the data, tagged themes with AI and manual checks, analysed it with SQL and pandas | SQL, pandas, Gen AI |
| 3 | Understand users | Interviewed 20 weekly Zepto users | User research |
| 4 | Design the fix | Ranked 4 ideas with RICE, wrote the PRD, built Figma wireframes and tested them with 3 users | Product thinking, Figma |
| 5 | Measure and present | Built a Power BI dashboard, defined success metrics and sized the A/B test | Power BI, statistics, metrics |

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

Python (pandas, google-play-scraper) · SQL · Excel · Power BI · Figma · AI assistants · Notion · JIRA

## About me

**Krishna Gupta**, B.Tech Mechanical Engineering, Delhi Technological University (DTU), 2026
[LinkedIn](https://www.linkedin.com/in/krishna-gupta-5648b5255) · krishnagupta.office25@gmail.com
