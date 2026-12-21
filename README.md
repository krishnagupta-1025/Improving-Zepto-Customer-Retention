# Improving Zepto Customer Retention

**Every 1-star review is a customer about to leave.** I analysed 2,000 Zepto Play Store reviews, surveyed 35 people and spoke to Zepto users on calls to find out why customers drift away after a bad order. The answer: not the bad order itself, but how slowly it gets fixed. Based on that, I designed **10-Minute Smart Recovery**, an AI-assisted flow that understands the complaint, lets the customer choose a refund or replacement, and resolves low-risk cases instantly.

> Self-initiated case study using public reviews and my own user research. Not affiliated with Zepto.

**Jump to:** [Key findings](#key-findings) · [The solution](#the-solution-10-minute-smart-recovery) · [PRD](product/PRD.md) · [SQL results](sql/results.md) · [Interview notes](research/interview_notes.md)

---

## Key findings

### 1. Support and faulty items drive most negative reviews

![Complaint themes in 1–2 star reviews](charts/complaint_themes.png)

- **38.5%** of 2,000 recent reviews (6–19 Dec 2026) are 1–2 stars.
- **39.7%** of those complain about support or refunds, and **27.8%** about missing, damaged, wrong or expired items.
- **65.9%** of item complaints also complain about support: the problem is often the fix, not just the fault.

### 2. Zepto replies fast, but with the same message every time

- Zepto replied to **96.6%** of 1–2 star reviews, **82%** of them within 5 minutes.
- All **744** replies used **one template** asking the customer to email support (743 identical; one differed only in the email address).

### 3. Fix speed decides whether customers stay

![Resolution speed vs switching](charts/resolution_speed_vs_switching.png)

From the survey of 33 Zepto users:
- **48%** had a missing, damaged or wrong item in the last 3 months.
- Fixed in **under 10 minutes**: **0 of 6** ordered less or switched (average satisfaction 4.3/5).
- **Slower or never fixed**: **7 of 9** ordered less or moved orders to another app (average satisfaction 2.9/5).
- **85%** also use Blinkit, so switching takes one tap.

The interviews showed the same pattern: refunds took under 5 minutes for one user (stayed) and never happened for another (trust broken). Photo upload already exists, but each case waits for a person to approve it.

### 4. Customers want a fast fix, not a support chat

![Preferred fix](charts/preferred_fix.png)

- **42%** want an instant refund, **30%** a quick replacement; only **6%** want to talk to support.
- **88%** are willing to upload a photo to get an instant refund.

---

## The solution: 10-Minute Smart Recovery

1. **AI understands the complaint.** The customer picks the item and describes the problem; a classifier tags it (missing, damaged, wrong, expired) instead of sending a generic reply.
2. **The customer chooses the fix.** Instant refund or quick replacement, in one tap.
3. **Low-risk cases resolve instantly.** Item under ₹200 + photo within 30 minutes of delivery + good claim history → approved automatically. Everything else goes to an agent with the details attached.

**Why it's feasible:** simple keyword rules tagged complaint themes across 2,000 reviews with about 95% accuracy on a hand-checked sample of 40 item complaints.

### How success is measured

| Type | Metric |
|---|---|
| Primary | Share of item issues resolved within 10 minutes |
| Primary | 30-day repeat order rate of customers who had an issue |
| Guardrail | Refund cost as % of order value |
| Guardrail | Fraud rate on auto-approved claims |

Planned as an A/B test on 10% of affected customers for 2 weeks, then a phased rollout. Full details: [PRD](product/PRD.md).

---

## Method

| Step | What I did | Tools |
|---|---|---|
| Collect reviews | Pulled 2,000 recent English reviews from the Indian Play Store | Python, google-play-scraper |
| Tag complaints | Tagged each review with one or more themes using keyword rules (including Hinglish); checked by hand on samples | Python, pandas, regex |
| Analyse | Rating mix, themes, reply patterns, daily trend | SQL (SQLite), pandas |
| Survey | 12-question Google Form, 35 responses | Google Forms, pandas |
| Interviews | Short calls with Zepto users | — |
| Design | Prioritised 4 ideas with RICE and wrote the PRD | — |

### Limitations

- Reviews cover two weeks only, in English, from the Indian Play Store. People who write reviews skew very happy or very unhappy.
- Keyword tagging was about 95% accurate on a hand-checked sample of 40 item complaints; other themes were spot-checked, not measured.
- The survey is a small, non-random sample (mostly my own network), and only 16 respondents had an issue (15 answered the follow-up question used in the fix-speed comparison). The fix-speed result is a strong signal, not proof, which is why the solution is planned as an A/B test.

---

## Repository structure

```
Improving-Zepto-Customer-Retention/
├── data/
│   ├── zepto_reviews_tagged.csv        # 2,000 reviews: rating, date, reply flag, theme tags (review text not included)
│   └── survey_responses_anonymised.csv # 35 survey responses, names removed
├── notebooks/Zepto_Review_Collector.ipynb  # Google Colab notebook that collects the reviews
├── scripts/
│   ├── scrape_reviews.py   # same collector as a script
│   ├── tag_reviews.py      # keyword rules for complaint themes
│   ├── survey_analysis.py  # survey summary
│   └── make_charts.py      # charts in this README
├── sql/
│   ├── analysis.sql        # SQL queries
│   └── results.md          # query results
├── research/
│   ├── interview_guide.md
│   └── interview_notes.md  # anonymised interview notes
├── product/PRD.md
└── charts/
```

## Reproduce

```bash
pip install -r requirements.txt
python scripts/scrape_reviews.py                     # collects fresh reviews to data/zepto_reviews_raw.csv
python scripts/tag_reviews.py data/zepto_reviews_raw.csv data/zepto_reviews_tagged.csv
python scripts/survey_analysis.py data/survey_responses_anonymised.csv
python scripts/make_charts.py data/zepto_reviews_tagged.csv data/survey_responses_anonymised.csv charts
```

Review text is not stored in this repository; run the collector to fetch current reviews. New reviews will give slightly different numbers.

## Next steps

- Figma wireframes of the recovery flow
- Power BI dashboard of the findings

## About me

**Krishna Gupta**, B.Tech Mechanical Engineering, Delhi Technological University (DTU), 2026
[LinkedIn](https://www.linkedin.com/in/krishna-gupta-5648b5255) · krishnagupta.office25@gmail.com
