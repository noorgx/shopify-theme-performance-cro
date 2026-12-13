import { formatMoney } from '@theme/money-formatting';
import { CartLinesUpdateEvent, CartErrorEvent } from '@shopify/events';

/**
 * <bundle-offer>: adds the current product variant plus the checked bundle items
 * to the cart in one request, then tells the cart drawer through Horizon's
 * standard CartLinesUpdateEvent so it refreshes like a normal add.
 */
class BundleOffer extends HTMLElement {
  connectedCallback() {
    this.button = this.querySelector('[data-add]');
    this.totalEl = this.querySelector('[data-total]');
    this.errorEl = this.querySelector('[data-error]');
    this.addEventListener('change', this.#updateTotal);
    this.button?.addEventListener('click', this.#add);
  }

  disconnectedCallback() {
    this.removeEventListener('change', this.#updateTotal);
    this.button?.removeEventListener('click', this.#add);
  }

  /** Variant chosen in the main product form, falls back to the rendered default. */
  get #mainVariantId() {
    const form = document.getElementById(this.dataset.formId ?? '');
    const input = form?.querySelector('[name="id"]');
    return input instanceof HTMLInputElement || input instanceof HTMLSelectElement ? input.value : null;
  }

  get #checked() {
    return [...this.querySelectorAll('input[data-variant-id]:checked')];
  }

  #updateTotal = () => {
    const extra = this.#checked.reduce((sum, el) => sum + Number(el.dataset.price), 0);
    const total = Number(this.dataset.mainPrice) + extra;
    if (this.totalEl) {
      this.totalEl.textContent = formatMoney(total, this.dataset.moneyFormat ?? '{{amount}}', this.dataset.currency ?? 'USD');
    }
    if (this.button) this.button.disabled = this.#checked.length === 0;
  };

  #add = async () => {
    const mainId = this.#mainVariantId;
    if (!mainId || !this.button) return;

    const items = [{ id: Number(mainId), quantity: 1 }].concat(
      this.#checked.map((el) => ({ id: Number(el.dataset.variantId), quantity: 1 }))
    );

    const sectionIds = [...document.querySelectorAll('cart-items-component')]
      .map((el) => (el instanceof HTMLElement ? el.dataset.sectionId : null))
      .filter(Boolean);

    this.button.disabled = true;
    this.button.setAttribute('aria-busy', 'true');
    if (this.errorEl) this.errorEl.hidden = true;

    const deferred = CartLinesUpdateEvent.createPromise();
    this.dispatchEvent(
      new CartLinesUpdateEvent({
        action: 'add',
        context: 'product',
        lines: items.map((i) => ({ merchandiseId: String(i.id), quantity: i.quantity })),
        promise: deferred.promise,
      })
    );

    try {
      const res = await fetch(window.Theme.routes.cart_add_url, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ items, sections: sectionIds.join(',') }),
      });
      const body = await res.json();
      const cart = await fetch(`${window.Theme.routes.cart_url}.json`).then((r) => r.json());

      if (!res.ok || body.status) {
        const message = body.description || body.message || 'Could not add the bundle';
        this.dispatchEvent(new CartErrorEvent({ error: message, code: 'INVALID' }));
        deferred.resolve({
          cart: CartLinesUpdateEvent.createCartFromAjaxResponse(cart),
          detail: { didError: true, items: cart.items, source: 'bundle-offer' },
        });
        this.#showError(message);
        return;
      }

      deferred.resolve({
        cart: CartLinesUpdateEvent.createCartFromAjaxResponse(cart),
        detail: {
          didError: false,
          items: cart.items,
          source: 'bundle-offer',
          itemCount: items.length,
          sections: body.sections,
        },
      });
    } catch (error) {
      deferred.reject(error);
      this.#showError('Network error, please try again');
    } finally {
      this.button.disabled = false;
      this.button.removeAttribute('aria-busy');
    }
  };

  /** @param {string} message */
  #showError(message) {
    if (!this.errorEl) return;
    this.errorEl.textContent = message;
    this.errorEl.hidden = false;
  }
}

if (!customElements.get('bundle-offer')) customElements.define('bundle-offer', BundleOffer);
