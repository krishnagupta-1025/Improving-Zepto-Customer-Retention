# PRD: Photo-Verified Instant Refund for Missing & Damaged Items

**Author:** Krishna Gupta · **Version:** 1.0 · **Last updated:** December 2026

## 1. Problem
When a Zepto order arrives with a missing or damaged item, getting it resolved is slow and inconsistent. Users who have a bad experience are likely to leave a 1-star review and switch to a competitor, which hurts retention.

## 2. Target users
Weekly Zepto users who receive an order with a missing or damaged item.

## 3. Goals and success metrics
| Type | Metric | Target (hypothesis) |
|---|---|---|
| Primary | 30-day repeat order rate of users who had an issue | +3 percentage points vs control |
| Secondary | Median time to resolve a complaint | Under 2 minutes for auto-refunds |
| Guardrail | Refund cost as % of order value | No more than 10% above control |
| Guardrail | Fraud rate on auto-refunds | Below 2% of auto-refunds |

## 4. User stories
- As a user who received a damaged item, I want to report it with a photo so that I get my refund instantly.
- As a user with a missing item, I want to flag it in a few taps so that I don't have to chat with support.
- As a support agent, I want flagged high-value cases to arrive with the photo and order details already attached so that I can resolve them quickly.
- As the business, I want auto-refunds limited to low-risk cases so that refund costs and fraud stay under control.

## 5. Solution and requirements
1. User reports an issue within 30 minutes of delivery.
2. User selects the item(s) and the issue type (missing / damaged / wrong).
3. User uploads a photo.
4. **Auto-refund** if: the item value is below ₹200, a photo is attached, and the user has a good history.
5. Otherwise, route to an agent with all details pre-filled.

## 6. Out of scope
- High-value orders (always reviewed by an agent)
- Replacement delivery (future phase)

## 7. Risks and rollout
| Risk | Mitigation |
|---|---|
| Fake photos / refund abuse | Low-value cap, user history check, fraud rate guardrail |
| Higher refund cost | Monitor refund cost guardrail; tighten threshold if exceeded |

**Rollout:** A/B test on 10% of users for 2 weeks → 50% → 100%, low-value orders first.

## Appendix: RICE prioritization
| Idea | Reach | Impact | Confidence | Effort | RICE score |
|---|---|---|---|---|---|
| Photo-verified instant refund | | | | | |
| Doorstep item check before OTP | | | | | |
| Faster live-chat support | | | | | |
| Better packing checks at dark store | | | | | |

_RICE score = (Reach × Impact × Confidence) ÷ Effort_
