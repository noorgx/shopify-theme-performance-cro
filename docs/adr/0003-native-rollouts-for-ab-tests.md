# 0003: Shopify Rollouts for A/B tests

- **Status:** accepted, 2026-12-13
- **Context:** product page tests. Options: testing app (script on every page), URL template switch, Shopify Rollouts.
- **Decision:** Rollouts, theme A vs theme B.
- **Why:** native, no client-side script, no flicker, no speed cost.
- **Limits:** no price tests. Read results at the planned sample size with 95% significance (docs/ab-test.md).
- **Sources:** changelog.shopify.com/posts/schedule-and-test-storefront-changes-with-rollouts
