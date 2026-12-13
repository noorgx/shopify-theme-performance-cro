# 0004: Bundle add with one Cart AJAX call and Horizon events

- **Status:** accepted, 2026-12-13
- **Context:** add main item + up to 3 bundle items. Options: one request per item, one /cart/add.js call with items[], bundle app.
- **Decision:** one /cart/add.js call, then CartLinesUpdateEvent with a promise, the same event Horizon's product form uses.
- **Why:**
  - one round trip, all or nothing from the shopper's view
  - cart drawer refreshes through Horizon's own path: no forked theme code
  - discount stays a Shopify automatic discount: no app, no price logic in the theme
- **Failure path:** CartErrorEvent, inline alert, button re-enabled (diagram page 4).
