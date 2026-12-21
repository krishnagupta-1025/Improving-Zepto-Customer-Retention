# PRD: 10-Minute Smart Recovery

**Author:** Krishna Gupta · **Version:** 2.0 · **Last updated:** December 2026

## 1. Problem

When a Zepto order arrives with a missing, damaged, wrong or expired item, getting it fixed is slow and inconsistent. Customers who wait, argue or give up quietly order less or move orders to Blinkit, which most of them already use.

**Evidence**

| Source | Finding |
|---|---|
| 2,000 Play Store reviews (6–19 Dec 2026) | 38.5% are 1–2 stars. Of these, 39.7% complain about support and refunds and 27.8% about missing, damaged, wrong or expired items. 65.9% of item complaints also complain about support. |
| Zepto's review replies | 96.6% of 1–2 star reviews got a reply, but all 744 replies used one template asking the customer to email support. |
| Survey of 33 Zepto users | 48% had an item issue in the last 3 months. Fixed in under 10 minutes: 0 of 6 ordered less or switched. Slower or never fixed: 7 of 9 did. 85% also use Blinkit. |
| User interviews (calls) | Refunds took from under 5 minutes to never, for similar problems. Photo upload already exists, but a person approves each case. |

## 2. Goal

Resolve low-risk item issues within 10 minutes, every time, so a bad order does not become a lost customer.

## 3. Target users

Zepto customers who report a missing, damaged, wrong or expired item, especially frequent customers, who are the most valuable and the most exposed to repeated problems.

## 4. Solution

A three-step recovery flow inside the app:

1. **AI understands the complaint.** The customer selects the item and describes the problem in a sentence (or picks from a list). A classifier tags it as missing, damaged, wrong or expired, instead of sending a generic reply. *Feasibility signal:* simple keyword rules already tagged complaint themes in 2,000 reviews with about 95% accuracy on a hand-checked sample of 40 item complaints.
2. **The customer chooses the fix.** Instant refund or quick replacement, in one tap. *Why:* in the survey, 42% wanted an instant refund, 30% a replacement, and only 6% wanted to talk to support.
3. **Low-risk cases resolve instantly.** The refund or replacement is approved automatically if all rules pass:
   - Item value below ₹200
   - Photo uploaded within 30 minutes of delivery (88% of surveyed users are willing to upload a photo)
   - Customer has a good claim history

   Anything else goes to a support agent, with the photo, order details and AI tag already attached.

## 5. User stories

- As a customer with a damaged item, I want to report it with a photo and choose a refund or replacement, so the problem is fixed before I give up.
- As a customer with a missing item, I want the app to understand my problem without a back-and-forth chat.
- As a support agent, I want high-value or unclear cases to arrive with the photo, order details and issue type attached, so I can resolve them fast.
- As the business, I want automatic approvals limited to low-risk cases, so refund cost and fraud stay under control.

## 6. Success metrics

| Type | Metric | Target (hypothesis) |
|---|---|---|
| Primary | Share of item issues resolved within 10 minutes | 80%+ |
| Primary | 30-day repeat order rate of customers who had an issue | +3 percentage points vs control |
| Secondary | Median time from report to resolution | Under 2 minutes for auto-approved cases |
| Guardrail | Refund cost as % of order value | No more than 10% above control |
| Guardrail | Fraud rate on auto-approved claims | Below 2% |
| Guardrail | AI tag accuracy (sampled weekly) | 90%+ |

## 7. Out of scope

- High-value orders (always reviewed by an agent)
- Preventing damage at the dark store (a follow-up: use tagged photos to find stores and products with repeat problems)

## 8. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Fake or reused photos, refund abuse | ₹200 cap, 30-minute window, claim-history check, fraud-rate guardrail |
| Higher refund cost | Refund-cost guardrail; tighten the threshold if exceeded |
| AI mis-tags a complaint | Customer confirms the issue type; low-confidence cases go to an agent; weekly accuracy sample |

## 9. Rollout and experiment

A/B test on 10% of customers who report an item issue, for 2 weeks: control gets today's support flow; treatment gets Smart Recovery. If the primary metrics improve and guardrails hold, expand to 50%, then 100%, starting with the lowest-value orders.

## Appendix: alternatives considered (RICE)

Reach = customers affected per month (relative, 1–10) · Impact = 0.5–3 · Confidence = % · Effort = person-months

| Idea | Reach | Impact | Confidence | Effort | RICE score |
|---|---|---|---|---|---|
| **10-Minute Smart Recovery** | 8 | 3 | 80% | 3 | **6.4** |
| Faster live-chat support (more agents) | 8 | 2 | 70% | 4 | 2.8 |
| Doorstep item check before OTP | 6 | 1.5 | 50% | 2 | 2.3 |
| Better packing checks at dark stores | 7 | 2 | 50% | 5 | 1.4 |

*RICE score = (Reach × Impact × Confidence) ÷ Effort. Inputs are estimates informed by the research above, not measured values.*
