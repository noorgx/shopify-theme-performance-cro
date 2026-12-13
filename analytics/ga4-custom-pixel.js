// GA4 funnel as a Shopify custom pixel.
// Paste into: Settings > Customer events > Add custom pixel. Replace G-XXXXXXX.
// Runs in Shopify's sandbox, off the main thread of the storefront, so it does not
// slow page rendering. Consent is handled by Shopify's Customer Privacy API.

const MEASUREMENT_ID = 'G-XXXXXXX';

const script = document.createElement('script');
script.src = `https://www.googletagmanager.com/gtag/js?id=${MEASUREMENT_ID}`;
script.async = true;
document.head.appendChild(script);

window.dataLayer = window.dataLayer || [];
function gtag() {
  window.dataLayer.push(arguments);
}
gtag('js', new Date());
gtag('config', MEASUREMENT_ID, { send_page_view: false });

const toItem = (line) => ({
  item_id: line?.merchandise?.product?.id ?? line?.variant?.product?.id,
  item_name: line?.merchandise?.product?.title ?? line?.variant?.product?.title,
  item_variant: line?.merchandise?.title ?? line?.variant?.title,
  price: line?.merchandise?.price?.amount ?? line?.variant?.price?.amount,
  quantity: line?.quantity ?? 1,
});

analytics.subscribe('page_viewed', (event) => {
  gtag('event', 'page_view', {
    page_location: event.context.document.location.href,
    page_title: event.context.document.title,
  });
});

analytics.subscribe('product_viewed', (event) => {
  const v = event.data.productVariant;
  gtag('event', 'view_item', {
    currency: v.price.currencyCode,
    value: v.price.amount,
    items: [toItem({ variant: v, quantity: 1 })],
  });
});

analytics.subscribe('product_added_to_cart', (event) => {
  const line = event.data.cartLine;
  gtag('event', 'add_to_cart', {
    currency: line.cost.totalAmount.currencyCode,
    value: line.cost.totalAmount.amount,
    items: [toItem(line)],
  });
});

analytics.subscribe('cart_viewed', (event) => {
  const cart = event.data.cart;
  gtag('event', 'view_cart', {
    currency: cart?.cost?.totalAmount?.currencyCode,
    value: cart?.cost?.totalAmount?.amount,
    items: (cart?.lines ?? []).map(toItem),
  });
});

analytics.subscribe('checkout_started', (event) => {
  const c = event.data.checkout;
  gtag('event', 'begin_checkout', {
    currency: c.currencyCode,
    value: c.totalPrice?.amount,
    items: c.lineItems.map(toItem),
  });
});

analytics.subscribe('checkout_completed', (event) => {
  const c = event.data.checkout;
  gtag('event', 'purchase', {
    transaction_id: c.order?.id ?? c.token,
    currency: c.currencyCode,
    value: c.totalPrice?.amount,
    tax: c.totalTax?.amount,
    shipping: c.shippingLine?.price?.amount,
    items: c.lineItems.map(toItem),
  });
});
