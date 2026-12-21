# SQL results

Queries from `sql/analysis.sql`, run in SQLite on 2,000 tagged Zepto Play Store reviews (6–19 Dec 2026).

## Q1. How are ratings distributed?

|   rating |   reviews |   pct |
|---------:|----------:|------:|
|        1 |       724 |  36.2 |
|        2 |        46 |   2.3 |
|        3 |        57 |   2.9 |
|        4 |        93 |   4.7 |
|        5 |      1080 |  54   |

## Q2. What do 1-2 star reviews complain about?

| theme                               |   reviews |   pct_of_negative |
|:------------------------------------|----------:|------------------:|
| Support & refunds                   |       306 |              39.7 |
| Missing/damaged/wrong/expired items |       214 |              27.8 |
| Late or cancelled delivery          |       133 |              17.3 |
| Fees & prices                       |        99 |              12.9 |
| App & account                       |        54 |               7   |
| Payments & offers                   |        50 |               6.5 |

## Q3. When an item goes wrong, do customers also complain about support?

|   item_issue_reviews |   also_support_complaint |   pct |
|---------------------:|-------------------------:|------:|
|                  214 |                      141 |  65.9 |

## Q4. How does Zepto reply to negative vs positive reviews?

| rating_group   |   reviews |   pct_replied |   pct_replied_within_5_min |
|:---------------|----------:|--------------:|---------------------------:|
| 1-2 stars      |       770 |          96.6 |                       82.4 |
| 3 stars        |        57 |          84.2 |                       72.9 |
| 4-5 stars      |      1173 |           0.6 |                      100   |

## Q5. Are the replies to negative reviews personalised?

|   replies_to_negative |   distinct_reply_texts |   distinct_templates |
|----------------------:|-----------------------:|---------------------:|
|                   744 |                      2 |                    1 |

## Q6. Share of negative reviews per day

| day        |   reviews |   negative |   pct_negative |
|:-----------|----------:|-----------:|---------------:|
| 2026-12-06 |        49 |         17 |           34.7 |
| 2026-12-07 |       147 |         68 |           46.3 |
| 2026-12-08 |       168 |         56 |           33.3 |
| 2026-12-09 |       161 |         64 |           39.8 |
| 2026-12-10 |       156 |         58 |           37.2 |
| 2026-12-11 |       154 |         67 |           43.5 |
| 2026-12-12 |       172 |         69 |           40.1 |
| 2026-12-13 |       171 |         62 |           36.3 |
| 2026-12-14 |       143 |         55 |           38.5 |
| 2026-12-15 |       155 |         56 |           36.1 |
| 2026-12-16 |       139 |         54 |           38.8 |
| 2026-12-17 |       158 |         59 |           37.3 |
| 2026-12-18 |       134 |         46 |           34.3 |
| 2026-12-19 |        93 |         39 |           41.9 |
