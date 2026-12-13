# Speed plan and results

Measured with Lighthouse CI (mobile, 3 runs, median) on home, collection and product pages.

## Budget (CI fails below)
| Metric | Target |
|---|---|
| Lighthouse performance | 85+ |
| Lighthouse accessibility | 95+ |
| LCP | under 2.5 s |
| CLS | under 0.1 |
| INP | under 200 ms |
| JS added by this repo | under 6 KB (bundle-offer.js, loaded only on products with a bundle) |

## Changes, one at a time, measured after each
1. Hero and product LCP image: fetchpriority high, no lazy load, explicit sizes
2. Below-fold images: lazy, width/height set (CLS)
3. Fonts: preload the one body font, font-display swap
4. Defer non-critical module scripts, drop unused ones per template
5. App embed audit: remove or defer each app script, record its cost
6. Custom blocks: CSS in block stylesheets (bundled by Shopify), no new requests

## Results
| Page | Before (stock Horizon) | After | Change |
|---|---|---|---|
| Home | pending | pending | |
| Collection | pending | pending | |
| Product | pending | pending | |

Numbers come from the dev store once it is connected. Showcase work, demo store, not client results.
