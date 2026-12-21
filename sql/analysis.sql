-- Zepto review analysis (SQLite)
-- Table: reviews, loaded from data/zepto_reviews_tagged.csv
-- Theme columns (item_issue, support_refund, delivery_delay, fees_pricing,
-- payment_offers, app_account) are 1/0 flags, and one review can have several.

-- Q1. How are ratings distributed?
SELECT rating,
       COUNT(*) AS reviews,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM reviews), 1) AS pct
FROM reviews
GROUP BY rating
ORDER BY rating;

-- Q2. What do 1-2 star reviews complain about?
WITH neg AS (SELECT * FROM reviews WHERE rating <= 2)
SELECT 'Support & refunds' AS theme, SUM(support_refund) AS reviews,
       ROUND(100.0 * SUM(support_refund) / COUNT(*), 1) AS pct_of_negative FROM neg
UNION ALL SELECT 'Missing/damaged/wrong/expired items', SUM(item_issue),
       ROUND(100.0 * SUM(item_issue) / COUNT(*), 1) FROM neg
UNION ALL SELECT 'Late or cancelled delivery', SUM(delivery_delay),
       ROUND(100.0 * SUM(delivery_delay) / COUNT(*), 1) FROM neg
UNION ALL SELECT 'Fees & prices', SUM(fees_pricing),
       ROUND(100.0 * SUM(fees_pricing) / COUNT(*), 1) FROM neg
UNION ALL SELECT 'App & account', SUM(app_account),
       ROUND(100.0 * SUM(app_account) / COUNT(*), 1) FROM neg
UNION ALL SELECT 'Payments & offers', SUM(payment_offers),
       ROUND(100.0 * SUM(payment_offers) / COUNT(*), 1) FROM neg
ORDER BY reviews DESC;

-- Q3. When an item goes wrong, do customers also complain about support?
SELECT COUNT(*) AS item_issue_reviews,
       SUM(support_refund) AS also_support_complaint,
       ROUND(100.0 * SUM(support_refund) / COUNT(*), 1) AS pct
FROM reviews
WHERE rating <= 2 AND item_issue = 1;

-- Q4. How does Zepto reply to negative vs positive reviews?
--     (reply speed uses only reviews not edited after the reply)
SELECT CASE WHEN rating <= 2 THEN '1-2 stars'
            WHEN rating = 3 THEN '3 stars'
            ELSE '4-5 stars' END AS rating_group,
       COUNT(*) AS reviews,
       ROUND(100.0 * SUM(company_reply IS NOT NULL) / COUNT(*), 1) AS pct_replied,
       ROUND(100.0 * SUM(company_reply IS NOT NULL
                         AND julianday(reply_date) >= julianday(review_date)
                         AND (julianday(reply_date) - julianday(review_date)) * 1440 <= 5)
             / NULLIF(SUM(company_reply IS NOT NULL
                          AND julianday(reply_date) >= julianday(review_date)), 0), 1)
             AS pct_replied_within_5_min
FROM reviews
GROUP BY rating_group
ORDER BY rating_group;

-- Q5. Are the replies to negative reviews personalised?
--     (normalise the support email so template variants count once)
SELECT COUNT(*) AS replies_to_negative,
       COUNT(DISTINCT company_reply) AS distinct_reply_texts,
       COUNT(DISTINCT REPLACE(company_reply, 'support@zeptonow.com', 'support@zepto.com'))
             AS distinct_templates
FROM reviews
WHERE rating <= 2 AND company_reply IS NOT NULL;

-- Q6. Share of negative reviews per day
SELECT DATE(review_date) AS day,
       COUNT(*) AS reviews,
       SUM(rating <= 2) AS negative,
       ROUND(100.0 * SUM(rating <= 2) / COUNT(*), 1) AS pct_negative
FROM reviews
GROUP BY day
ORDER BY day;
