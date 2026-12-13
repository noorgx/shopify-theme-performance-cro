# Shopify Theme: Performance & CRO

Horizon-based theme for a demo coffee store. Custom product blocks, structured content, GA4 funnel, native A/B test, speed budget in CI.

Showcase project on a demo store. Not client results.

![Deployment and data flow](docs/diagrams/deployment.png)

## What it adds to Horizon
| Part | What it does | Files |
|---|---|---|
| Coffee profile | origin, process, altitude, roast meter, notes, brew methods | `blocks/coffee-profile.liquid` |
| Guide dialog | brew or size guide table in a native `<dialog>` | `blocks/guide-dialog.liquid` |
| Product FAQ | accordion + FAQPage JSON-LD | `blocks/product-faq.liquid` |
| Bundle offer | up to 3 items, live total, one-call add to cart | `blocks/bundle-offer.liquid`, `assets/bundle-offer.js` |
| Trust badges | shipping, returns, secure checkout | `blocks/trust-badges.liquid` |
| SEO schema | WebSite + SearchAction, BreadcrumbList | `snippets/structured-data-extra.liquid` |
| GA4 funnel | view_item to purchase via Shopify custom pixel | `analytics/ga4-custom-pixel.js` |
| A/B test | bundle placement, Shopify Rollouts | `docs/ab-test.md` |
| Store setup | metaobject + metafield definitions, idempotent | `scripts/setup-store.mjs` |

## Stack
Liquid, Horizon theme blocks, metaobjects, Web Components, Shopify CLI, Theme Check, Lighthouse CI, GitHub Actions, GA4, Shopify Rollouts, draw.io.

## Design choices
- Blocks render nothing when their metafield is empty: safe on every product
- No new apps, no testing scripts: A/B through Rollouts, discount through automatic discounts
- Bundle uses Horizon's own `CartLinesUpdateEvent`: drawer refresh without forking theme code
- Custom code in separate files: upstream Horizon updates merge cleanly
- Pixel runs in Shopify's sandbox, off the storefront main thread

Decisions with options compared: `docs/adr/`.

## Diagrams
`docs/diagrams/architecture.drawio` (4 pages), exported to PNG and SVG:
- [Deployment and data flow](docs/diagrams/deployment.png)
- [Product page blocks](docs/diagrams/blocks.png)
- [Data model](docs/diagrams/data-model.png)
- [Bundle add-to-cart sequence, with failure path](docs/diagrams/sequence-bundle.png)

Regenerate: `python scripts/generate-diagrams.py docs/diagrams/architecture.drawio`

## Speed
Budget and results: `docs/performance.md`. CI fails under performance 85 or accessibility 95.

## Run
```bash
npm install -g @shopify/cli
shopify theme check                      # lint
shopify theme dev --store your-store     # local preview with hot reload

# one time, creates the content model
SHOPIFY_STORE=your-store.myshopify.com SHOPIFY_ADMIN_TOKEN=shpat_xxx node scripts/setup-store.mjs
```
Deploy: Shopify GitHub integration on `main`. Lighthouse CI turns on with repo variable `LIGHTHOUSE_ENABLED=true` plus the secrets listed in `.github/workflows/lighthouse.yml`.

## Base and license
Shopify Horizon, upstream commit `c531fd5` (first commit in this repo). Horizon license: themes for Shopify merchants only, no redistribution. Repo stays private (`docs/adr/0005`).
