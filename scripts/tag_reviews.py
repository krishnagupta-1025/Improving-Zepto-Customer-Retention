"""Tag Zepto reviews with complaint themes using transparent keyword rules.

Usage: python tag_reviews.py <input_csv> <output_csv>

Each review can carry several themes (a wrong item AND a refused refund, say).
Rules are plain-English/Hinglish keyword patterns, so every tag can be explained.
"""
import re
import sys

import pandas as pd

THEMES = {
    "item_issue": [  # missing, wrong, damaged, expired or poor-quality items
        r"\bmissing\b", r"\bwrong (product|item|order|size)",
        r"\b(received|got|get|sent|send|delivered|gave|given|came)\b.{0,60}\binstead\b",
        r"\binstead of (the |my )?(ordered|original|actual)",
        r"\bdamage", r"\bdefect", r"\bbroken\b", r"\bleak", r"\btorn\b",
        r"\bexpir", r"\brotten\b", r"\bspoil", r"\bstale\b", r"\bsealed?\b",
        r"\bopen(ed)? (condition|product|box|pack)", r"\bpoor[- ]quality\b",
        r"\bbad quality\b", r"\bquality\b", r"\bfake (product|item)",
        r"\bless quantity\b", r"\bquantity\b",
        r"\b(product|item|earphones?|charger|device)s? (is |are |was |were )?not working\b",
        r"\bdirty\b", r"\bused (product|item)s?\b", r"\bmelted\b", r"\bmou?ld\b",
        r"\bfalse product\b", r"\bdifferent (product|item)\b",
        r"\b(not|n'?t) (give|send|deliver)\w* all (the )?items\b",
        r"\bdidn'?t (get|receive) (the |my |one |an? )?(item|product)",
        r"\b(item|product)s? (was |were )?not (received|delivered|there)",
        r"\bkharab\b", r"\bsada\b", r"\bnahi aaya\b", r"\badhura\b",
        r"\bsaman kam\b", r"\bkam bhej", r"\bkuch (or|aur)\b",
    ],
    "support_refund": [  # unhelpful support, bots, refused refunds/returns
        r"\bcustomer (care|support|service)", r"\bsupport\b", r"\bchat ?bot\b",
        r"\bbot\b", r"\brobot\b", r"\bhuman\b", r"\bagent\b", r"\brefund",
        r"\breturn", r"\breplace", r"\bexchange\b", r"\bcomplain",
        r"\bticket\b", r"\bno response\b", r"\bpaisa wapas\b",
    ],
    "delivery_delay": [  # late, not delivered, cancelled orders
        r"\blate\b", r"\bdelay", r"\bnot delivered\b", r"\b(didn'?t|did not|not) deliver\b", r"\bnever (arrived|delivered|came)",
        r"\bstill waiting\b", r"\bwaiting\b", r"\b\d+\s*(min|mins|minutes|hours?|hrs?)\b",
        r"\bcancel", r"\bon time\b", r"\bslow\b", r"\bghant",
        r"\b(no|not|didn'?t|did not) (assign|get)\w* (a |any )?rider\b",
    ],
    "fees_pricing": [  # handling/delivery fees, high prices
        r"\bhandling\b", r"\b(delivery|platform|small cart|surge|rain) (fee|charge)",
        r"\bfees?\b", r"\bcharges?\b", r"\bexpensive\b", r"\bcostly\b",
        r"\bhigh price", r"\bprices?\b", r"\bminimum (order|purchase|amount)",
        r"\btax\b", r"\bmehenga\b", r"\bmahanga\b", r"\bfree delivery\b",
    ],
    "payment_offers": [  # money deducted, failed payments, offers and cashback not honoured
        r"\bpayment", r"\bdeducted\b", r"\bdebited\b", r"\bpaid twice\b",
        r"\bdouble (paid|payment|charged)", r"\bcash ?back\b", r"\bupi\b",
        r"\bpay later\b", r"\bwallet\b", r"\bcoins?\b", r"\boffers?\b",
        r"\bcoupons?\b", r"\bpromo\b", r"\breferr", r"\bpaise?\b", r"\bpaisa\b",
    ],
    "app_account": [  # app not opening, login/OTP, account blocked
        r"\bnot opening\b", r"\bopen (nhi|nahi|nahin)\b", r"\bapp (is )?not working\b", r"\bloading\b", r"\bbuffer", r"\bcrash", r"\bglitch",
        r"\bbug\b", r"\blog ?in\b", r"\bsign ?in\b", r"\botp\b",
        r"\bverif", r"\bsuspend", r"\bblock", r"\bupdate\b", r"\baccount\b",
    ],
}

COMPILED = {t: re.compile("|".join(p), re.IGNORECASE) for t, p in THEMES.items()}


def tag(text: str) -> dict:
    text = str(text)
    return {t: bool(rx.search(text)) for t, rx in COMPILED.items()}


def main(src: str, dst: str) -> None:
    df = pd.read_csv(src)
    tags = df["review_text"].apply(tag).apply(pd.Series)
    df = pd.concat([df, tags], axis=1)
    df["any_theme"] = tags.any(axis=1)
    df.to_csv(dst, index=False)
    print(f"Tagged {len(df)} reviews -> {dst}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
