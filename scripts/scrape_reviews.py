"""
Collect recent Zepto reviews from the Google Play Store and save them to CSV.

Usage:
    pip install -r requirements.txt
    python scripts/scrape_reviews.py

Output:
    data/zepto_reviews_raw.csv

Notes:
- Only public review fields needed for analysis are kept.
  Usernames and profile images are dropped for privacy.
"""

import os
import time

import pandas as pd
from google_play_scraper import Sort, reviews

APP_ID = "com.zeptoconsumerapp"  # Zepto's Google Play package name
TARGET_COUNT = 2000              # how many reviews to collect
BATCH_SIZE = 200                 # reviews per request
OUTPUT_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "zepto_reviews_raw.csv")


def collect_reviews(app_id: str, target: int) -> list[dict]:
    """Fetch the newest reviews in batches until `target` is reached."""
    collected = []
    token = None

    while len(collected) < target:
        batch, token = reviews(
            app_id,
            lang="en",
            country="in",
            sort=Sort.NEWEST,
            count=min(BATCH_SIZE, target - len(collected)),
            continuation_token=token,
        )
        if not batch:
            break
        collected.extend(batch)
        print(f"Collected {len(collected)} reviews...")
        if token is None:
            break
        time.sleep(1)  # be polite to the server

    return collected


def to_dataframe(raw: list[dict]) -> pd.DataFrame:
    """Keep only the fields needed for analysis."""
    df = pd.DataFrame(raw)
    keep = {
        "reviewId": "review_id",
        "content": "review_text",
        "score": "rating",
        "thumbsUpCount": "helpful_votes",
        "at": "review_date",
        "appVersion": "app_version",
        "replyContent": "company_reply",
        "repliedAt": "reply_date",
    }
    df = df[[c for c in keep if c in df.columns]].rename(columns=keep)
    df = df.drop_duplicates(subset="review_id")
    return df


def main() -> None:
    raw = collect_reviews(APP_ID, TARGET_COUNT)
    df = to_dataframe(raw)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

    print(f"\nSaved {len(df)} reviews to {os.path.abspath(OUTPUT_PATH)}")
    print("\nRating distribution:")
    print(df["rating"].value_counts().sort_index())


if __name__ == "__main__":
    main()
