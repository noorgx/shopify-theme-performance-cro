# 0002: Metaobjects for structured product content

- **Status:** accepted, 2026-12-13
- **Context:** specs, guides and FAQs per product. Options: description HTML, metafields only, metaobjects, app.
- **Decision:** metaobjects (coffee_profile, guide, faq) referenced from product metafields.
- **Why:**
  - typed fields, edited in admin, no HTML in descriptions
  - one FAQ or guide reused by many products
  - no app, no extra script, zero runtime cost
- **Contract:** definitions in scripts/setup-store.mjs. Blocks render nothing when the field is empty.
