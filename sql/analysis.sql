-- Zepto review analysis (SQLite)
-- Table: reviews, loaded from the tagged review data in data/
--   (e.g. in the sqlite3 shell: .mode csv  then  .import data/zepto_reviews_tagged.csv reviews)
-- Columns: review_id, review_text, rating, helpful_votes, review_date,
--          app_version, company_reply, reply_date, theme

-- 1. How are ratings distributed?
SELECT rating, COUNT(*) AS reviews,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct
FROM reviews
GROUP BY rating
ORDER BY rating;

-- 2. What do 1-2 star reviews complain about? (the core finding)
SELECT theme, COUNT(*) AS reviews,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct_of_negative
FROM reviews
WHERE rating <= 2
GROUP BY theme
ORDER BY reviews DESC;

-- 3. Is the missing/damaged-item problem growing month by month?
SELECT strftime('%Y-%m', review_date) AS month,
       COUNT(*) AS negative_reviews,
       SUM(CASE WHEN theme = 'missing_or_damaged' THEN 1 ELSE 0 END) AS missing_damaged,
       ROUND(100.0 * SUM(CASE WHEN theme = 'missing_or_damaged' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct
FROM reviews
WHERE rating <= 2
GROUP BY month
ORDER BY month;

-- 4. Does Zepto reply to these complaints?
SELECT theme,
       COUNT(*) AS negative_reviews,
       ROUND(100.0 * SUM(CASE WHEN company_reply IS NOT NULL AND company_reply <> '' THEN 1 ELSE 0 END) / COUNT(*), 1) AS pct_replied
FROM reviews
WHERE rating <= 2
GROUP BY theme
ORDER BY negative_reviews DESC;

-- 5. Which complaints do other users agree with most? (helpful votes)
SELECT theme, ROUND(AVG(helpful_votes), 1) AS avg_helpful_votes, COUNT(*) AS reviews
FROM reviews
WHERE rating <= 2
GROUP BY theme
ORDER BY avg_helpful_votes DESC;
