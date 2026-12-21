"""Summarise the anonymised Google Form survey.

Usage: python scripts/survey_analysis.py data/survey_responses_anonymised.csv

Only Zepto users are counted, and the "what went wrong" questions use only
respondents who said they had an issue in the last 3 months (the form had no
skip logic, so others sometimes answered those questions too).
"""
import sys

import pandas as pd

CHANGED = ["I ordered less from Zepto", "I switched some orders to another app"]


def pct(part: int, whole: int) -> str:
    return f"{part} of {whole} ({part / whole * 100:.0f}%)"


def main(path: str) -> None:
    df = pd.read_csv(path)
    users = df[df["frequency"] != "I don't use Zepto"]
    issue = users[users["had_issue"].str.startswith("Yes")]
    U, I = len(users), len(issue)

    print(f"Responses: {len(df)}, Zepto users: {U}")
    weekly = users["frequency"].isin(["More than once a week", "About once a week"]).sum()
    print("Order weekly or more:", pct(weekly, U))
    print("Also use Blinkit:", pct(users["other_apps"].str.contains("Blinkit").sum(), U))
    print("Had an issue in last 3 months:", pct(I, U))

    print("\nProblem type (users with an issue):")
    print(issue["problem"].value_counts().to_string())

    answered = issue[issue["behaviour_change"].notna()]  # skip blank answers
    fast = answered["resolution_time"] == "Under 10 minutes"
    changed = answered["behaviour_change"].isin(CHANGED)
    print("\nOrdered less / switched, by resolution speed:")
    print("  Fixed in under 10 minutes:", pct(changed[fast].sum(), fast.sum()))
    print("  Slower or never fixed:    ", pct(changed[~fast].sum(), (~fast).sum()))
    print(f"  Avg satisfaction: {answered[fast]['satisfaction'].mean():.1f} vs "
          f"{answered[~fast]['satisfaction'].mean():.1f}")
    print(f"  ({I - len(answered)} respondent(s) with an issue left this question blank)")

    print("\nPreferred fix (all Zepto users):")
    print(users["preferred_fix"].value_counts().to_string())
    print("\nWilling to upload a photo:", pct(users["photo_willing"].str.startswith("Yes").sum(), U))


if __name__ == "__main__":
    main(sys.argv[1])
