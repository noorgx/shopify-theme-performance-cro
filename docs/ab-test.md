# A/B test: product page

Tool: Shopify Rollouts (Markets > Rollouts). Native theme variants, no testing script, no speed cost.

## Test 1: bundle placement
- **Hypothesis:** bundle offer right under the buy buttons raises add-to-cart rate and average order value vs bundle below the description.
- **A (control):** published theme, bundle below description.
- **B:** theme copy, bundle under buy buttons + trust badges (current `templates/product.json`).
- **Primary metric:** add-to-cart rate (GA4 funnel).
- **Secondary:** average order value.
- **Guard metric:** checkout conversion rate.
- **Split:** 50/50.

## Sample size
Two-sided, alpha 0.05, power 0.8.

| Baseline add-to-cart | Lift to detect | Sessions per variant |
|---|---|---|
| 6% | +10% relative (6.0 to 6.6%) | about 25,700 |
| 6% | +20% relative (6.0 to 7.2%) | about 6,700 |

Formula: n = (z_a/2 + z_b)^2 x (p1(1-p1) + p2(1-p2)) / (p2 - p1)^2, with z = 1.96 and 0.84.

## Rules
- Fixed run length set before start (2 full weeks minimum, covers weekday cycles).
- No peeking-based stops. Call at the planned sample size, 95% significance.
- One change per test.

## Demo store note
The demo store has no real traffic. This repo ships the setup, variant and analysis plan. Results are not claimed.
