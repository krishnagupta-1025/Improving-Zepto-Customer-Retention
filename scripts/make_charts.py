"""Build the README charts from the tagged reviews and the anonymised survey.

Usage: python make_charts.py <tagged_reviews_csv> <survey_csv> <output_dir>
"""
import os
import sys

import matplotlib.pyplot as plt
import pandas as pd

GREY, ACCENT, TEXT, MUTED = "#B8BCC4", "#2F6FDB", "#1F2328", "#5B6270"
plt.rcParams.update({"font.family": "Inter", "font.size": 11, "axes.edgecolor": "#D0D4DA"})


def style(ax):
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(axis="y", length=0, colors=TEXT)
    ax.tick_params(axis="x", colors=MUTED)


def themes_chart(reviews: pd.DataFrame, out: str) -> None:
    neg = reviews[reviews["rating"] <= 2]
    labels = {
        "support_refund": "Support & refunds",
        "item_issue": "Missing / damaged / wrong / expired items",
        "delivery_delay": "Late or cancelled delivery",
        "fees_pricing": "Fees & prices",
        "app_account": "App & account",
        "payment_offers": "Payments & offers",
    }
    share = (neg[list(labels)].mean() * 100).sort_values()
    fig, ax = plt.subplots(figsize=(9, 4.2))
    colors = [ACCENT if k in ("support_refund", "item_issue") else GREY for k in share.index]
    ax.barh([labels[k] for k in share.index], share.values, color=colors, height=0.6)
    for y, v in enumerate(share.values):
        ax.text(v + 0.8, y, f"{v:.0f}%", va="center", color=TEXT)
    ax.set_xlim(0, share.max() * 1.15)
    ax.set_xticks([])
    style(ax)
    ax.spines["bottom"].set_visible(False)
    fig.suptitle("Support and faulty items drive most 1–2 star Zepto reviews",
                 x=0.01, y=0.98, ha="left", fontsize=14, fontweight="bold", color=TEXT)
    fig.text(0.01, 0.90, f"% of {len(neg)} one- and two-star reviews mentioning each problem; a review can mention several. 6–19 Dec 2026", ha="left", va="top", fontsize=10, color=MUTED)
    fig.tight_layout(rect=(0, 0, 1, 0.86))
    fig.savefig(out, dpi=200)
    plt.close(fig)


def speed_chart(survey: pd.DataFrame, out: str) -> None:
    users = survey[survey["frequency"] != "I don't use Zepto"]
    issue = users[users["had_issue"].str.startswith("Yes") & users["behaviour_change"].notna()]
    changed = issue["behaviour_change"].isin(
        ["I ordered less from Zepto", "I switched some orders to another app"])
    fast = issue["resolution_time"] == "Under 10 minutes"
    groups = [("Fixed in under 10 minutes", changed[fast]),
              ("Slower, or never fixed", changed[~fast])]
    fig, ax = plt.subplots(figsize=(9, 3.2))
    for y, (name, s) in enumerate(reversed(groups)):
        pct = s.mean() * 100
        color = ACCENT if name.startswith("Slower") else GREY
        ax.barh(name, max(pct, 0.6), color=color, height=0.55)
        ax.text(max(pct, 0.6) + 1.5, y, f"{s.sum()} of {len(s)} ({pct:.0f}%)", va="center", color=TEXT)
    ax.set_xlim(0, 100)
    ax.set_xticks([])
    style(ax)
    ax.spines["bottom"].set_visible(False)
    fig.suptitle("Slow fixes push customers away; fast fixes keep them",
                 x=0.01, y=0.98, ha="left", fontsize=14, fontweight="bold", color=TEXT)
    fig.text(0.01, 0.90, f"Survey users with an issue who then ordered less or moved orders to another app (n = {len(issue)})", ha="left", va="top", fontsize=10, color=MUTED)
    fig.tight_layout(rect=(0, 0, 1, 0.86))
    fig.savefig(out, dpi=200)
    plt.close(fig)


def fix_chart(survey: pd.DataFrame, out: str) -> None:
    users = survey[survey["frequency"] != "I don't use Zepto"]
    counts = users["preferred_fix"].value_counts().sort_values()
    fig, ax = plt.subplots(figsize=(9, 3.8))
    colors = [ACCENT if "refund" in k or "replacement" in k else GREY for k in counts.index]
    ax.barh(counts.index, counts.values, color=colors, height=0.6)
    for y, v in enumerate(counts.values):
        ax.text(v + 0.2, y, f"{v} ({v / len(users) * 100:.0f}%)", va="center", color=TEXT)
    ax.set_xlim(0, counts.max() * 1.25)
    ax.set_xticks([])
    style(ax)
    ax.spines["bottom"].set_visible(False)
    fig.suptitle("Customers want a fast fix, not a support chat",
                 x=0.01, y=0.98, ha="left", fontsize=14, fontweight="bold", color=TEXT)
    fig.text(0.01, 0.90, f"Survey: what users would most want if an item was missing or damaged (n = {len(users)})", ha="left", va="top", fontsize=10, color=MUTED)
    fig.tight_layout(rect=(0, 0, 1, 0.86))
    fig.savefig(out, dpi=200)
    plt.close(fig)


def main(reviews_csv: str, survey_csv: str, out_dir: str) -> None:
    os.makedirs(out_dir, exist_ok=True)
    reviews = pd.read_csv(reviews_csv)
    survey = pd.read_csv(survey_csv)
    themes_chart(reviews, os.path.join(out_dir, "complaint_themes.png"))
    speed_chart(survey, os.path.join(out_dir, "resolution_speed_vs_switching.png"))
    fix_chart(survey, os.path.join(out_dir, "preferred_fix.png"))
    print(f"Charts saved to {out_dir}")


if __name__ == "__main__":
    main(*sys.argv[1:4])
