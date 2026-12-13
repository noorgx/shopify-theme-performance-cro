# 0001: Horizon as the base theme

- **Status:** accepted, 2026-12-13
- **Context:** need a current Online Store 2.0 base. Options: Dawn, Horizon, theme from scratch.
- **Decision:** Horizon (upstream commit c531fd5, 2026-11-10).
- **Why:**
  - default free theme for new stores since 2025, most new Shopify features land here
  - theme blocks, nested up to 8 levels: custom blocks drop in anywhere
  - stock mobile PageSpeed reported around 72 vs 85+ for tuned Dawn: room for a real speed gain
- **Cost:** heavier JS than Dawn. Custom code stays in separate files so upstream updates merge cleanly.
- **Sources:** github.com/Shopify/horizon, craftshift.com/shopify-horizon-vs-dawn-2026, community.shopify.com/t/is-horizon-the-new-dawn/556102
