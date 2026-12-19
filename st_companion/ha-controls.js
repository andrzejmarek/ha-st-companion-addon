/*! Adapted from home-assistant/frontend 20261125.5, Apache-2.0. See HA-LICENSE.md. Compiled for separate Ingress without HA localization context and icon lookup. */
var __defProp = Object.defineProperty;
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __decorateClass = (decorators, target, key, kind) => {
  var result = kind > 1 ? void 0 : kind ? __getOwnPropDesc(target, key) : target;
  for (var i = decorators.length - 1, decorator; i >= 0; i--)
    if (decorator = decorators[i])
      result = (kind ? decorator(target, key, result) : decorator(result)) || result;
  if (kind && result) __defProp(target, key, result);
  return result;
};

// src/components/ha-button.ts
import Button from "@home-assistant/webawesome/dist/components/button/button.js";
import { css } from "lit";
import { customElement, property } from "lit/decorators.js";
var HaButton = class extends Button {
  constructor() {
    super(...arguments);
    this.variant = "brand";
  }
  updated(changedProperties) {
    super.updated(changedProperties);
    if (this.ariaPressed != null) {
      this.button.setAttribute("aria-pressed", this.ariaPressed);
    } else if (changedProperties.has("ariaPressed")) {
      this.button.removeAttribute("aria-pressed");
    }
  }
  static get styles() {
    return [
      Button.styles,
      css`
        :host {
          --wa-form-control-padding-inline: var(--ha-space-4);
          --wa-font-weight-action: var(--ha-font-weight-medium);
          --wa-form-control-border-radius: var(
            --ha-button-border-radius,
            var(--ha-border-radius-pill)
          );

          --wa-form-control-height: var(
            --ha-button-height,
            var(--button-height, 40px)
          );
        }
        .button {
          font-size: var(--ha-font-size-m);
          line-height: 1;
          -webkit-tap-highlight-color: transparent;

          transition: background-color var(--ha-animation-duration-fast)
            ease-out;
          text-wrap: wrap;
          box-shadow: var(--ha-button-box-shadow);
        }

        :host([size="xs"]) .button {
          --wa-form-control-height: var(
            --ha-button-height,
            var(--button-height, 24px)
          );
          font-size: var(--ha-font-size-m);
          --wa-form-control-padding-inline: var(--ha-space-2);
        }

        /* A default 24px icon would fill the whole xs button. */
        :host([size="xs"]) slot[name="start"]::slotted(*),
        :host([size="xs"]) slot[name="end"]::slotted(*) {
          --mdc-icon-size: 16px;
        }

        :host([size="s"]) .button {
          --wa-form-control-height: var(
            --ha-button-height,
            var(--button-height, 32px)
          );
          font-size: var(--ha-font-size-m);
          --wa-form-control-padding-inline: var(--ha-space-3);
        }

        :host([size="l"]) .button {
          --wa-form-control-height: var(
            --ha-button-height,
            var(--button-height, 48px)
          );
          font-size: var(--ha-font-size-l);
        }

        :host([variant="brand"]) {
          --button-color-fill-normal-active: var(
            --ha-color-fill-primary-normal-active
          );
          --button-color-fill-normal-hover: var(
            --ha-color-fill-primary-normal-hover
          );
          --button-color-fill-loud-active: var(
            --ha-color-fill-primary-loud-active
          );
          --button-color-fill-loud-hover: var(
            --ha-color-fill-primary-loud-hover
          );
          --button-color-fill-quiet-active: var(
            --ha-color-fill-primary-quiet-active
          );
        }

        :host([variant="neutral"]) {
          --button-color-fill-normal-active: var(
            --ha-color-fill-neutral-normal-active
          );
          --button-color-fill-normal-hover: var(
            --ha-color-fill-neutral-normal-hover
          );
          --button-color-fill-loud-active: var(
            --ha-color-fill-neutral-loud-active
          );
          --button-color-fill-loud-hover: var(
            --ha-color-fill-neutral-loud-hover
          );
          --button-color-fill-quiet-active: var(
            --ha-color-fill-neutral-normal-active
          );
        }

        :host([variant="success"]) {
          --button-color-fill-normal-active: var(
            --ha-color-fill-success-normal-active
          );
          --button-color-fill-normal-hover: var(
            --ha-color-fill-success-normal-hover
          );
          --button-color-fill-loud-active: var(
            --ha-color-fill-success-loud-active
          );
          --button-color-fill-loud-hover: var(
            --ha-color-fill-success-loud-hover
          );
          --button-color-fill-quiet-active: var(
            --ha-color-fill-success-quiet-active
          );
        }

        :host([variant="warning"]) {
          --button-color-fill-normal-active: var(
            --ha-color-fill-warning-normal-active
          );
          --button-color-fill-normal-hover: var(
            --ha-color-fill-warning-normal-hover
          );
          --button-color-fill-loud-active: var(
            --ha-color-fill-warning-loud-active
          );
          --button-color-fill-loud-hover: var(
            --ha-color-fill-warning-loud-hover
          );
          --button-color-fill-quiet-active: var(
            --ha-color-fill-warning-quiet-active
          );
        }

        :host([variant="danger"]) {
          --button-color-fill-normal-active: var(
            --ha-color-fill-danger-normal-active
          );
          --button-color-fill-normal-hover: var(
            --ha-color-fill-danger-normal-hover
          );
          --button-color-fill-loud-active: var(
            --ha-color-fill-danger-loud-active
          );
          --button-color-fill-loud-hover: var(
            --ha-color-fill-danger-loud-hover
          );
          --button-color-fill-quiet-active: var(
            --ha-color-fill-danger-quiet-active
          );
        }

        :host([appearance~="plain"]) .button {
          color: var(--wa-color-on-normal);
          background-color: transparent;
        }
        :host([appearance~="plain"]) .button.disabled {
          background-color: transparent;
          color: var(--ha-color-on-disabled-quiet);
        }

        :host([appearance~="outlined"]) .button.disabled {
          background-color: transparent;
          color: var(--ha-color-on-disabled-quiet);
          border-color: var(--ha-color-on-disabled-quiet);
        }

        @media (hover: hover) {
          :host([appearance~="filled"])
            .button:not(.disabled):not(.loading):hover {
            background-color: var(--button-color-fill-normal-hover);
          }
          :host([appearance~="accent"])
            .button:not(.disabled):not(.loading):hover {
            background-color: var(--button-color-fill-loud-hover);
          }
          :host([appearance~="plain"])
            .button:not(.disabled):not(.loading):hover {
            color: var(--wa-color-on-normal);
          }
        }
        :host([appearance~="filled"]) .button {
          color: var(--wa-color-on-normal);
          background-color: var(--wa-color-fill-normal);
          border-color: transparent;
        }
        :host([appearance~="filled"])
          .button:not(.disabled):not(.loading):active {
          background-color: var(--button-color-fill-normal-active);
        }
        :host([appearance~="filled"]) .button.disabled {
          background-color: var(--ha-color-fill-disabled-normal-resting);
          color: var(--ha-color-on-disabled-normal);
        }
        :host([appearance~="plain"])
          .button:not(.disabled):not(.loading):active {
          background-color: var(--button-color-fill-quiet-active);
        }

        :host([appearance~="accent"]) .button {
          background-color: var(
            --wa-color-fill-loud,
            var(--wa-color-neutral-fill-loud)
          );
        }
        :host([appearance~="accent"])
          .button:not(.disabled):not(.loading):active {
          background-color: var(--button-color-fill-loud-active);
        }
        :host([appearance~="accent"]) .button.disabled {
          background-color: var(--ha-color-fill-disabled-loud-resting);
          color: var(--ha-color-on-disabled-loud);
        }

        :host([loading]) {
          pointer-events: none;
        }

        .button.disabled {
          opacity: 1;
        }

        slot[name="start"]::slotted(*) {
          margin-inline-end: var(--ha-space-1);
        }
        slot[name="end"]::slotted(*) {
          margin-inline-start: var(--ha-space-1);
        }

        .button.has-start {
          padding-inline-start: var(--ha-space-2);
        }
        .button.has-end {
          padding-inline-end: var(--ha-space-2);
        }

        .label {
          overflow: var(--ha-button-label-overflow, hidden);
          text-overflow: ellipsis;
          padding: var(--ha-space-1) 0;
        }
      `
    ];
  }
};
__decorateClass([
  property({ attribute: "aria-pressed" })
], HaButton.prototype, "ariaPressed", 2);
HaButton = __decorateClass([
  customElement("ha-button")
], HaButton);

// src/components/ha-switch.ts
import Switch from "@home-assistant/webawesome/dist/components/switch/switch.js";
import { css as css2 } from "lit";
import { customElement as customElement2, property as property2 } from "lit/decorators.js";

// src/common/dom/fire_event.ts
var fireEvent = (node, type, detail, options) => {
  options = options || {};
  detail = detail === null || detail === void 0 ? {} : detail;
  const event = new Event(type, {
    bubbles: options.bubbles === void 0 ? true : options.bubbles,
    cancelable: Boolean(options.cancelable),
    composed: options.composed === void 0 ? true : options.composed
  });
  event.detail = detail;
  node.dispatchEvent(event);
  return event;
};

// src/data/haptics.ts
var forwardHaptic = (node, hapticType) => {
  fireEvent(node, "haptic", hapticType);
};

// src/components/ha-switch.ts
var HaSwitch = class extends Switch {
  constructor() {
    super(...arguments);
    this.haptic = false;
    this._forwardHaptic = () => {
      forwardHaptic(this, "light");
    };
  }
  updated(changedProperties) {
    super.updated(changedProperties);
    if (changedProperties.has("haptic")) {
      if (this.haptic) {
        this.addEventListener("change", this._forwardHaptic);
      } else {
        this.removeEventListener("change", this._forwardHaptic);
      }
    }
  }
  disconnectedCallback() {
    super.disconnectedCallback();
    this.removeEventListener("change", this._forwardHaptic);
  }
  static get styles() {
    return [
      Switch.styles,
      css2`
        :host {
          --wa-form-control-toggle-size: var(--ha-switch-size, 24px);
          --wa-form-control-required-content: var(
            --ha-switch-required-marker,
            var(--ha-input-required-marker, "*")
          );
          --wa-form-control-required-content-offset: var(
            --ha-switch-required-marker-offset,
            0.1rem
          );
          --thumb-size: var(--ha-switch-thumb-size, 18px);
          --width: var(--ha-switch-width, 48px);
        }

        label {
          position: relative;
          /* min-height so a wrapping or multi-line label grows the host */
          min-height: max(
            var(--thumb-size),
            var(--wa-form-control-toggle-size)
          );
        }
        label::before {
          content: "";
          position: absolute;
          top: 50%;
          left: 50%;
          transform: translate(-50%, -50%);
          width: 100%;
          height: 100%;
          min-width: var(--ha-switch-min-touch-size, 40px);
          min-height: var(--ha-switch-min-touch-size, 40px);
        }
        label.disabled::before {
          pointer-events: none;
        }

        .switch {
          background-color: var(
            --ha-switch-background-color,
            var(--ha-color-fill-disabled-quiet-resting)
          );
          border-color: var(
            --ha-switch-border-color,
            var(--ha-color-border-neutral-normal)
          );
        }
        label:not(.disabled):hover .switch,
        label:not(.disabled) .input:focus-visible ~ .switch {
          background-color: var(
            --ha-switch-background-color-hover,
            var(
              --ha-switch-background-color,
              var(--ha-color-fill-disabled-quiet-hover)
            )
          );
        }
        .checked .switch {
          background-color: var(
            --ha-switch-checked-background-color,
            var(--ha-color-fill-primary-normal-resting)
          );
          border-color: var(
            --ha-switch-checked-border-color,
            var(--ha-color-border-primary-loud)
          );
        }
        label:not(.disabled).checked:hover .switch,
        label:not(.disabled).checked .input:focus-visible ~ .switch {
          background-color: var(
            --ha-switch-checked-background-color-hover,
            var(
              --ha-switch-checked-background-color,
              var(--ha-color-fill-primary-normal-hover)
            )
          );
          border-color: var(
            --ha-switch-checked-border-color-hover,
            var(
              --ha-switch-checked-border-color,
              var(--ha-color-border-primary-loud)
            )
          );
        }

        .switch .thumb {
          background-color: var(
            --ha-switch-thumb-background-color,
            var(--ha-color-on-neutral-normal)
          );
          border-color: var(
            --ha-switch-thumb-border-color,
            var(--ha-color-on-neutral-normal)
          );
          border-style: var(--wa-form-control-border-style);
          border-width: var(--wa-form-control-border-width);
          box-shadow: var(--ha-switch-thumb-box-shadow, var(--ha-box-shadow-s));
        }
        label:not(.disabled):hover .switch .thumb,
        label:not(.disabled) .input:focus-visible ~ .switch .thumb {
          background-color: var(
            --ha-switch-thumb-background-color-hover,
            var(
              --ha-switch-thumb-background-color,
              var(--ha-color-on-neutral-normal)
            )
          );
          border-color: var(
            --ha-switch-thumb-border-color-hover,
            var(
              --ha-switch-thumb-border-color,
              var(--ha-color-on-neutral-normal)
            )
          );
        }
        .checked .switch .thumb {
          background-color: var(
            --ha-switch-checked-thumb-background-color,
            var(--ha-color-on-primary-normal)
          );
          border-color: var(
            --ha-switch-checked-thumb-border-color,
            var(--ha-color-on-primary-normal)
          );
        }
        label:not(.disabled).checked:hover .switch .thumb,
        label:not(.disabled).checked .input:focus-visible ~ .switch .thumb {
          background-color: var(
            --ha-switch-checked-thumb-background-color-hover,
            var(
              --ha-switch-checked-thumb-background-color,
              var(--ha-color-on-primary-normal)
            )
          );
          border-color: var(
            --ha-switch-checked-thumb-border-color-hover,
            var(
              --ha-switch-checked-thumb-border-color,
              var(--ha-color-on-primary-normal)
            )
          );
        }

        label.disabled {
          opacity: 1;
          cursor: not-allowed;
        }
        /* Dim only the control, so a slotted label stays legible */
        label.disabled .switch {
          opacity: var(--ha-switch-disabled-opacity, 0.3);
        }
        label.disabled [part~="label"] {
          color: var(--disabled-text-color);
        }

        /* Focus */
        label:not(.disabled) .input:focus-visible ~ .switch .thumb {
          outline: none;
          outline-offset: none;
        }
        label:not(.disabled) .input:focus-visible ~ .switch {
          outline: var(--wa-focus-ring);
          outline-offset: var(--wa-focus-ring-offset);
        }

        :host(:empty) slot.label {
          display: none;
        }
      `
    ];
  }
};
__decorateClass([
  property2({ type: Boolean })
], HaSwitch.prototype, "haptic", 2);
HaSwitch = __decorateClass([
  customElement2("ha-switch")
], HaSwitch);

// src/components/ha-checkbox.ts
import WaCheckbox from "@home-assistant/webawesome/dist/components/checkbox/checkbox.js";
import { css as css3 } from "lit";
import { customElement as customElement3, property as property3 } from "lit/decorators.js";
var HaCheckbox = class extends WaCheckbox {
  constructor() {
    super(...arguments);
    this.variant = "brand";
  }
  /**
   * Returns the configured checkbox value, independent of checked state.
   *
   * The base Web Awesome checkbox returns `null` when unchecked to align with
   * form submission rules. Home Assistant components expect the configured value
   * to remain readable, so this wrapper always exposes the internal value.
   */
  // @ts-ignore - accessing WA internal _value property
  get value() {
    return this._value ?? null;
  }
  /** Sets the configured checkbox value. */
  set value(val) {
    this._value = val;
  }
  static get styles() {
    return [
      WaCheckbox.styles,
      css3`
        :host {
          --wa-form-control-toggle-size: var(--ha-checkbox-size, 20px);
          --wa-form-control-border-color: var(
            --ha-checkbox-border-color,
            var(--ha-color-border-neutral-normal)
          );
          --wa-form-control-background-color: var(
            --ha-checkbox-background-color,
            var(--wa-form-control-background-color)
          );
          --checked-icon-color: var(
            --ha-checkbox-checked-icon-color,
            var(--checkbox-on-fill-color)
          );

          --wa-form-control-activated-color: var(
            --ha-checkbox-checked-background-color,
            var(--checkbox-fill-color)
          );
          -webkit-tap-highlight-color: transparent;

          --checkbox-fill-color: var(--ha-color-fill-primary-loud-resting);
          --checkbox-fill-color-hover: var(--ha-color-fill-primary-loud-hover);
          --checkbox-on-fill-color: var(--wa-color-brand-on-loud);

          --checked-icon-scale: var(--ha-checkbox-checked-icon-scale, 0.9);
          --wa-form-control-required-content: var(
            --ha-checkbox-required-marker,
            var(--ha-input-required-marker, "*")
          );
          --wa-form-control-required-content-offset: var(
            --ha-checkbox-required-marker-offset,
            0.1rem
          );
        }

        :host([variant="neutral"]) {
          --checkbox-fill-color: var(--ha-color-fill-neutral-loud-resting);
          --checkbox-fill-color-hover: var(--ha-color-fill-neutral-loud-hover);
          --checkbox-on-fill-color: var(--ha-color-on-neutral-loud);
        }

        :host([variant="success"]) {
          --checkbox-fill-color: var(--ha-color-fill-success-loud-resting);
          --checkbox-fill-color-hover: var(--ha-color-fill-success-loud-hover);
          --checkbox-on-fill-color: var(--ha-color-on-success-loud);
        }

        :host([variant="warning"]) {
          --checkbox-fill-color: var(--ha-color-fill-warning-loud-resting);
          --checkbox-fill-color-hover: var(--ha-color-fill-warning-loud-hover);
          --checkbox-on-fill-color: var(--ha-color-on-warning-loud);
        }

        :host([variant="danger"]) {
          --checkbox-fill-color: var(--ha-color-fill-danger-loud-resting);
          --checkbox-fill-color-hover: var(--ha-color-fill-danger-loud-hover);
          --checkbox-on-fill-color: var(--ha-color-on-danger-loud);
        }

        [part~="base"] {
          align-items: center;
          gap: var(--ha-space-2);
        }

        [part~="control"] {
          border-radius: var(
            --ha-checkbox-border-radius,
            var(--ha-border-radius-sm)
          );
          border-width: var(
            --ha-checkbox-border-width,
            var(--ha-border-width-md)
          );
          margin-inline-end: 0;
        }

        [part~="control"]::before {
          content: "";
          position: absolute;
          top: 50%;
          left: 50%;
          transform: translate(-50%, -50%);
          width: 100%;
          height: 100%;
          min-width: var(--ha-checkbox-min-touch-size, 40px);
          min-height: var(--ha-checkbox-min-touch-size, 40px);
        }

        label:has(input:disabled) [part~="control"]::before {
          pointer-events: none;
        }

        [part~="label"] {
          line-height: 1;
        }

        #hint {
          font-size: var(--ha-font-size-xs);
          color: var(--ha-color-text-secondary);
        }

        label:has(input:not(:disabled)):hover {
          --wa-form-control-border-color: var(
            --ha-checkbox-border-color-hover,
            var(--ha-checkbox-border-color, var(--ha-color-border-neutral-loud))
          );
        }

        label:has(input:not(:disabled)):hover [part~="control"] {
          background-color: var(
            --ha-checkbox-background-color-hover,
            var(--ha-color-form-background-hover)
          );
        }

        label:has(input:checked:not(:disabled)):hover [part~="control"],
        label:has(input:indeterminate:not(:disabled)):hover [part~="control"] {
          background-color: var(
            --ha-checkbox-checked-background-color-hover,
            var(--checkbox-fill-color-hover)
          );
          border-color: var(
            --ha-checkbox-checked-background-color-hover,
            var(--checkbox-fill-color-hover)
          );
        }
      `
    ];
  }
};
__decorateClass([
  property3({ reflect: true })
], HaCheckbox.prototype, "variant", 2);
HaCheckbox = __decorateClass([
  customElement3("ha-checkbox")
], HaCheckbox);

// src/components/ha-card.ts
import { css as css4, html, LitElement, nothing } from "lit";
import { customElement as customElement4, property as property4 } from "lit/decorators.js";
var HaCard = class extends LitElement {
  constructor() {
    super(...arguments);
    this.raised = false;
  }
  render() {
    return html`
      ${this.header ? html`<h1 class="card-header">${this.header}</h1>` : nothing}
      <slot></slot>
    `;
  }
};
HaCard.styles = css4`
    :host {
      background: var(
        --ha-card-background,
        var(--card-background-color, white)
      );
      backdrop-filter: var(--ha-card-backdrop-filter, none);
      box-shadow: var(--ha-card-box-shadow, none);
      box-sizing: border-box;
      border-radius: var(--ha-card-border-radius, var(--ha-border-radius-lg));
      border-width: var(--ha-card-border-width, 1px);
      border-style: solid;
      border-color: var(--ha-card-border-color, var(--divider-color, #e0e0e0));
      color: var(--primary-text-color);
      display: block;
      transition: all 0.3s ease-out;
      position: relative;
    }

    :host([raised]) {
      border: none;
      box-shadow: var(
        --ha-card-box-shadow,
        0px 2px 1px -1px rgba(0, 0, 0, 0.2),
        0px 1px 1px 0px rgba(0, 0, 0, 0.14),
        0px 1px 3px 0px rgba(0, 0, 0, 0.12)
      );
    }

    .card-header,
    :host ::slotted(.card-header) {
      color: var(--ha-card-header-color, var(--primary-text-color));
      font-family: var(--ha-card-header-font-family, inherit);
      font-size: var(--ha-card-header-font-size, var(--ha-font-size-2xl));
      letter-spacing: -0.012em;
      line-height: var(--ha-line-height-condensed);
      padding: var(--ha-space-5) var(--ha-space-4) var(--ha-space-6);
      display: block;
      margin-block-start: 0;
      margin-block-end: 0;
      font-weight: var(--ha-font-weight-normal);
    }

    /* clean-css ignore:start */
    :host
      ::slotted(
        .card-content:not(:nth-child(1 of .card-content, .card-header))
      ),
    slot:not(:first-child)::slotted(.card-content) {
      padding-top: 0;
      margin-top: calc(var(--ha-space-2) * -1);
    }
    /* clean-css ignore:end */

    :host ::slotted(.card-content) {
      padding: var(--ha-space-4);
    }

    :host ::slotted(.card-actions) {
      border-top: 1px solid var(--divider-color, #e8e8e8);
      padding: var(--ha-space-2);
    }
  `;
__decorateClass([
  property4()
], HaCard.prototype, "header", 2);
__decorateClass([
  property4({ type: Boolean, reflect: true })
], HaCard.prototype, "raised", 2);
HaCard = __decorateClass([
  customElement4("ha-card")
], HaCard);

// src/components/ha-dropdown.ts
import Dropdown from "@home-assistant/webawesome/dist/components/dropdown/dropdown.js";
import { css as css5 } from "lit";
import { customElement as customElement5, property as property5 } from "lit/decorators.js";
var HaDropdown = class extends Dropdown {
  constructor() {
    super(...arguments);
    this.dropdownTag = "ha-dropdown";
    this.dropdownItemTag = "ha-dropdown-item";
  }
  get anchorElement() {
    return this.popup?.anchor;
  }
  set anchorElement(element) {
    if (!this.popup) {
      return;
    }
    if (this.popup.anchor && this.popup.anchor.localName === "ha-icon-button") {
      this.popup.anchor.selected = false;
    }
    this.popup.anchor = element;
  }
  /** Get the slotted trigger button, a <wa-button> or <button> element */
  // @ts-ignore Override parent method to be able to use alternative anchor
  // eslint-disable-next-line @typescript-eslint/naming-convention
  getTrigger() {
    if (this.anchorElement) {
      return this.anchorElement;
    }
    return super.getTrigger();
  }
  // @ts-ignore
  // eslint-disable-next-line @typescript-eslint/naming-convention
  async showMenu() {
    await super.showMenu();
    const triggerElement = this.getTrigger();
    if (triggerElement && triggerElement.localName === "ha-icon-button") {
      triggerElement.selected = true;
    }
  }
  // @ts-ignore
  // eslint-disable-next-line @typescript-eslint/naming-convention
  async hideMenu() {
    const triggerElement = this.getTrigger();
    if (triggerElement && triggerElement.localName === "ha-icon-button") {
      triggerElement.selected = false;
    }
    await super.hideMenu();
  }
  static get styles() {
    return [
      Dropdown.styles,
      css5`
        :host {
          font-size: var(--ha-dropdown-font-size, var(--ha-font-size-m));
          --wa-color-surface-raised: var(
            --card-background-color,
            var(--ha-dialog-surface-background, var(--mdc-theme-surface, #fff)),
          );
        }

        #menu {
          padding: var(--ha-space-1);
          --auto-size-available-width: calc(
            var(--safe-width, 100vw) - var(--ha-space-5)
          );
        }
        wa-popup::part(popup) {
          z-index: 200;
        }

        /* The auto size ignores safe areas, so a long menu could end up
           behind the Android navigation bar or the notch. */
        wa-popup[data-current-placement^="bottom"] #menu {
          max-height: calc(
            var(--auto-size-available-height) - var(
                --safe-area-inset-bottom,
                0px
              )
          ) !important;
        }
        wa-popup[data-current-placement^="top"] #menu {
          max-height: calc(
            var(--auto-size-available-height) - var(--safe-area-inset-top, 0px)
          ) !important;
        }
      `
    ];
  }
};
__decorateClass([
  property5({ attribute: false })
], HaDropdown.prototype, "dropdownTag", 2);
__decorateClass([
  property5({ attribute: false })
], HaDropdown.prototype, "dropdownItemTag", 2);
HaDropdown = __decorateClass([
  customElement5("ha-dropdown")
], HaDropdown);

// src/components/ha-dropdown-item.ts
import DropdownItem from "@home-assistant/webawesome/dist/components/dropdown-item/dropdown-item.js";
import "@home-assistant/webawesome/dist/components/icon/icon.js";
import {
  mdiCheckboxBlankOutline,
  mdiCheckboxMarked,
  mdiMinusBox
} from "@mdi/js";
import { css as css7, html as html2 } from "lit";
import { customElement as customElement7, property as property7 } from "lit/decorators.js";

// src/components/ha-svg-icon.ts
import { css as css6, LitElement as LitElement2, nothing as nothing2, svg } from "lit";
import { customElement as customElement6, property as property6 } from "lit/decorators.js";
var HaSvgIcon = class extends LitElement2 {
  render() {
    return svg`
    <svg
      viewBox=${this.viewBox || "0 0 24 24"}
      preserveAspectRatio="xMidYMid meet"
      focusable="false"
      role="img"
      aria-hidden="true"
    >
      <g>
        ${this.path ? svg`<path class="primary-path" d=${this.path}></path>` : nothing2}
        ${this.secondaryPath ? svg`<path class="secondary-path" d=${this.secondaryPath}></path>` : nothing2}
      </g>
    </svg>`;
  }
};
HaSvgIcon.styles = css6`
    :host {
      display: var(--ha-icon-display, inline-flex);
      align-items: center;
      justify-content: center;
      position: relative;
      vertical-align: middle;
      fill: var(--icon-primary-color, currentcolor);
      width: var(--mdc-icon-size, 24px);
      height: var(--mdc-icon-size, 24px);
    }
    svg {
      width: 100%;
      height: 100%;
      pointer-events: none;
      display: block;
    }
    path.primary-path {
      opacity: var(--icon-primary-opactity, 1);
    }
    path.secondary-path {
      fill: var(--icon-secondary-color, currentcolor);
      opacity: var(--icon-secondary-opactity, 0.5);
    }
  `;
__decorateClass([
  property6()
], HaSvgIcon.prototype, "path", 2);
__decorateClass([
  property6({ attribute: false })
], HaSvgIcon.prototype, "secondaryPath", 2);
__decorateClass([
  property6({ attribute: false })
], HaSvgIcon.prototype, "viewBox", 2);
HaSvgIcon = __decorateClass([
  customElement6("ha-svg-icon")
], HaSvgIcon);

// src/components/ha-dropdown-item.ts
var HaDropdownItem = class extends DropdownItem {
  constructor() {
    super(...arguments);
    this.selected = false;
    this.indeterminate = false;
  }
  updated(changedProperties) {
    super.updated(changedProperties);
    if (this.type === "checkbox" && (changedProperties.has("checked") || changedProperties.has("indeterminate") || changedProperties.has("type"))) {
      this.setAttribute(
        "aria-checked",
        this.indeterminate ? "mixed" : this.checked ? "true" : "false"
      );
    }
  }
  renderCheckboxIcon() {
    return html2`
      <ha-svg-icon
        id="check"
        part="checkmark"
        class=${this.checked || this.indeterminate ? "checked" : ""}
        .path=${this.indeterminate ? mdiMinusBox : this.checked ? mdiCheckboxMarked : mdiCheckboxBlankOutline}
      ></ha-svg-icon>
    `;
  }
  static get styles() {
    return [
      DropdownItem.styles,
      css7`
        :host {
          min-height: var(--ha-space-10);
          overflow-wrap: break-word;
        }

        #check {
          visibility: visible;
          flex-shrink: 0;
          color: var(--ha-color-border-neutral-normal);
        }

        #check.checked {
          color: var(--ha-color-fill-primary-loud-resting);
        }

        #icon ::slotted(*) {
          color: var(--ha-color-on-neutral-normal);
        }

        :host([variant="danger"]) #icon ::slotted(*) {
          color: var(--ha-color-on-danger-quiet);
        }

        :host([selected]) {
          font-weight: var(--ha-font-weight-medium);
          color: var(--primary-color);
          background-color: var(--ha-color-fill-primary-quiet-resting);
          --icon-primary-color: var(--primary-color);
        }
        :host([selected]:hover) {
          background-color: var(--ha-color-fill-primary-quiet-hover);
        }

        /* Long submenus, like the label list on a phone, scroll instead of
           running off the screen. */
        #submenu[popover] {
          max-height: calc(100dvh - var(--ha-space-4));
          overflow-y: auto;
        }
      `
    ];
  }
};
__decorateClass([
  property7({ type: Boolean, reflect: true })
], HaDropdownItem.prototype, "selected", 2);
__decorateClass([
  property7({ type: Boolean })
], HaDropdownItem.prototype, "indeterminate", 2);
HaDropdownItem = __decorateClass([
  customElement7("ha-dropdown-item")
], HaDropdownItem);

// src/components/input/ha-input.ts
import "@home-assistant/webawesome/dist/components/animation/animation.js";
import "@home-assistant/webawesome/dist/components/input/input.js";
import { HasSlotController } from "@home-assistant/webawesome/dist/internal/slot.js";
import { mdiClose, mdiEye, mdiEyeOff } from "@mdi/js";
import {
  css as css11,
  html as html4,
  LitElement as LitElement4,
  nothing as nothing3
} from "lit";
import { customElement as customElement10, property as property11, query, state as state2 } from "lit/decorators.js";
import { classMap } from "lit/directives/class-map.js";
import { ifDefined as ifDefined2 } from "lit/directives/if-defined.js";

// src/common/dom/stop_propagation.ts
var stopPropagation = (ev) => ev.stopPropagation();

// src/components/ha-icon-button.ts
import { css as css8, html as html3, LitElement as LitElement3 } from "lit";
import { customElement as customElement8, property as property8 } from "lit/decorators.js";
import { ifDefined } from "lit/directives/if-defined.js";
var HaIconButton = class extends LitElement3 {
  constructor() {
    super(...arguments);
    this.disabled = false;
    this.hideTitle = false;
    this.selected = false;
  }
  render() {
    return html3`
      <ha-button
        appearance="plain"
        variant="neutral"
        .accessibleLabel=${this.label ?? ""}
        .title=${this.hideTitle ? "" : this.label ?? ""}
        aria-haspopup=${ifDefined(this.ariaHasPopup)}
        .ariaPressed=${this.ariaPressed ?? null}
        .disabled=${this.disabled}
        .iconTag=${this.path ? "ha-svg-icon" : "span"}
        .href=${this.href}
        .target=${this.target}
        .rel=${this.rel}
        .download=${this.download}
      >
        ${this.path ? html3`<ha-svg-icon
                aria-hidden="true"
                .path=${this.path}
              ></ha-svg-icon>` : html3`<span><slot></slot></span>`}
      </ha-button>
    `;
  }
};
HaIconButton.shadowRootOptions = {
  mode: "open",
  delegatesFocus: true
};
HaIconButton.styles = css8`
    :host {
      display: inline-block;
      outline: none;
      --ha-button-height: var(--ha-icon-button-size, 48px);
      background: var(--ha-icon-button-background);
      border: var(--ha-icon-button-border);
      border-radius: var(--ha-icon-button-border-radius);
    }
    ha-button {
      position: relative;
      isolation: isolate;
      --wa-form-control-padding-inline: var(
        --ha-icon-button-padding-inline,
        --ha-space-2
      );
      --wa-color-on-normal: currentColor;
      --wa-color-fill-quiet: transparent;
      --ha-button-label-overflow: visible;
      --ha-button-border-radius: var(--ha-icon-button-border-radius, 50%);
    }
    ha-button::after {
      content: "";
      position: absolute;
      inset: 0;
      z-index: -1;
      border-radius: var(--ha-icon-button-border-radius, 50%);
      background-color: currentColor;
      opacity: 0;
      pointer-events: none;
    }
    ha-button::part(base) {
      width: var(--wa-form-control-height);
      aspect-ratio: 1;
      outline-offset: -4px;
    }
    ha-button::part(label) {
      display: flex;
    }
    :host([selected]) ha-button::after {
      opacity: 0.1;
    }

    @media (hover: hover) {
      :host(:hover:not([disabled])) ha-button::after {
        opacity: 0.1;
      }
    }
  `;
__decorateClass([
  property8({ type: Boolean, reflect: true })
], HaIconButton.prototype, "disabled", 2);
__decorateClass([
  property8({ type: String })
], HaIconButton.prototype, "path", 2);
__decorateClass([
  property8({ type: String })
], HaIconButton.prototype, "label", 2);
__decorateClass([
  property8({ type: String, attribute: "aria-haspopup" })
], HaIconButton.prototype, "ariaHasPopup", 2);
__decorateClass([
  property8({ attribute: false })
], HaIconButton.prototype, "ariaPressed", 2);
__decorateClass([
  property8({ attribute: "hide-title", type: Boolean })
], HaIconButton.prototype, "hideTitle", 2);
__decorateClass([
  property8({ type: Boolean, reflect: true })
], HaIconButton.prototype, "selected", 2);
__decorateClass([
  property8()
], HaIconButton.prototype, "href", 2);
__decorateClass([
  property8()
], HaIconButton.prototype, "target", 2);
__decorateClass([
  property8()
], HaIconButton.prototype, "rel", 2);
__decorateClass([
  property8()
], HaIconButton.prototype, "download", 2);
HaIconButton = __decorateClass([
  customElement8("ha-icon-button")
], HaIconButton);

// src/components/ha-tooltip.ts
import Tooltip from "@home-assistant/webawesome/dist/components/tooltip/tooltip.js";
import { css as css9 } from "lit";
import { customElement as customElement9, property as property9 } from "lit/decorators.js";
var HaTooltip = class extends Tooltip {
  constructor() {
    super(...arguments);
    this.showDelay = 350;
    this.hideDelay = 150;
  }
  static get styles() {
    return [
      Tooltip.styles,
      css9`
        :host {
          --wa-tooltip-background-color: var(
            --ha-tooltip-background-color,
            var(--ha-color-surface-default)
          );
          --wa-tooltip-content-color: var(
            --ha-tooltip-text-color,
            var(--primary-text-color)
          );
          --wa-tooltip-font-family: var(
            --ha-tooltip-font-family,
            var(--ha-font-family-body)
          );
          --wa-tooltip-font-size: var(
            --ha-tooltip-font-size,
            var(--ha-font-size-m)
          );
          --wa-tooltip-font-weight: var(
            --ha-tooltip-font-weight,
            var(--ha-font-weight-medium)
          );
          --wa-tooltip-line-height: var(
            --ha-tooltip-line-height,
            var(--ha-line-height-condensed)
          );
          --wa-tooltip-padding: var(--ha-tooltip-padding, var(--ha-space-2));
          --wa-tooltip-border-radius: var(
            --ha-tooltip-border-radius,
            var(--ha-border-radius-md)
          );
          --wa-tooltip-arrow-size: var(--ha-tooltip-arrow-size, 0px);
          --wa-tooltip-border-width: 0px;
          --wa-z-index-tooltip: 1000;
        }

        .tooltip::part(popup) {
          animation-duration: var(--ha-tooltip-animation-duration, 0);
        }

        .body {
          box-shadow: var(--ha-tooltip-box-shadow, var(--ha-box-shadow-m));
        }
      `
    ];
  }
};
__decorateClass([
  property9({ attribute: "show-delay", type: Number })
], HaTooltip.prototype, "showDelay", 2);
__decorateClass([
  property9({ attribute: "hide-delay", type: Number })
], HaTooltip.prototype, "hideDelay", 2);
HaTooltip = __decorateClass([
  customElement9("ha-tooltip")
], HaTooltip);

// src/components/input/wa-input-mixin.ts
import { css as css10 } from "lit";
import { property as property10, state } from "lit/decorators.js";
import memoizeOne from "memoize-one";
var supportsNativeElementInternals = () => typeof ElementInternals !== "undefined";
var WaInputMixin = (superClass) => {
  class FormControlMixinClass extends superClass {
    constructor() {
      super(...arguments);
      this.label = "";
      this.hint = "";
      this.placeholder = "";
      this.readonly = false;
      this.required = false;
      // eslint-disable-next-line lit/no-native-attributes
      this.autocapitalize = "";
      // eslint-disable-next-line lit/no-native-attributes
      this.autofocus = false;
      // eslint-disable-next-line lit/no-native-attributes
      this.spellcheck = true;
      // eslint-disable-next-line lit/no-native-attributes
      this.inputmode = "";
      // eslint-disable-next-line lit/no-native-attributes
      this.enterkeyhint = "";
      this.disabled = false;
      this.validationMessage = "";
      this.autoValidate = false;
      this.invalid = false;
      this._invalid = false;
      /**
       * Override in subclass to set the CSS custom property name
       * used for the required-marker character (e.g. "--ha-input-required-marker").
       */
      this._requiredMarkerCSSVar = "--ha-input-required-marker";
      this._renderLabel = memoizeOne((label, required) => {
        if (!required) {
          return label;
        }
        let marker = getComputedStyle(this).getPropertyValue(
          this._requiredMarkerCSSVar
        );
        if (!marker) {
          marker = "*";
        }
        if (marker.startsWith('"') && marker.endsWith('"')) {
          marker = marker.slice(1, -1);
        }
        if (!marker) {
          return label;
        }
        return `${label}${marker}`;
      });
    }
    static {
      this.shadowRootOptions = {
        mode: "open",
        delegatesFocus: true
      };
    }
    /**
     * Override in subclass to return the inner wa-input / wa-textarea element.
     */
    get _formControl() {
      throw new Error("_formControl getter must be implemented by subclass");
    }
    select() {
      this._formControl?.select();
    }
    setSelectionRange(selectionStart, selectionEnd, selectionDirection) {
      this._formControl?.setSelectionRange(
        selectionStart,
        selectionEnd,
        selectionDirection
      );
    }
    setRangeText(replacement, start, end, selectMode) {
      this._formControl?.setRangeText(replacement, start, end, selectMode);
    }
    checkValidity() {
      return supportsNativeElementInternals() ? this._formControl?.checkValidity() ?? true : true;
    }
    reportValidity() {
      const valid = this.checkValidity();
      this._invalid = !valid;
      return valid;
    }
    _handleInput() {
      this.value = this._formControl?.value ?? void 0;
      if (this._invalid && this.checkValidity()) {
        this._invalid = false;
      }
    }
    _handleChange() {
      this.value = this._formControl?.value ?? void 0;
    }
    _handleBlur() {
      if (this.autoValidate) {
        this._invalid = !this.checkValidity();
      }
    }
    updated(changedProperties) {
      super.updated(changedProperties);
      if (this._invalid && changedProperties.has("value")) {
        this._revalidate();
      }
    }
    async _revalidate() {
      await this._formControl?.updateComplete;
      this._invalid = !this.checkValidity();
    }
    _handleInvalid() {
      if (supportsNativeElementInternals()) {
        this._invalid = true;
      }
    }
  }
  __decorateClass([
    property10()
  ], FormControlMixinClass.prototype, "value", 2);
  __decorateClass([
    property10()
  ], FormControlMixinClass.prototype, "label", 2);
  __decorateClass([
    property10()
  ], FormControlMixinClass.prototype, "hint", 2);
  __decorateClass([
    property10()
  ], FormControlMixinClass.prototype, "placeholder", 2);
  __decorateClass([
    property10({ type: Boolean })
  ], FormControlMixinClass.prototype, "readonly", 2);
  __decorateClass([
    property10({ type: Boolean, reflect: true })
  ], FormControlMixinClass.prototype, "required", 2);
  __decorateClass([
    property10({ type: Number })
  ], FormControlMixinClass.prototype, "minlength", 2);
  __decorateClass([
    property10({ type: Number })
  ], FormControlMixinClass.prototype, "maxlength", 2);
  __decorateClass([
    property10()
  ], FormControlMixinClass.prototype, "autocapitalize", 2);
  __decorateClass([
    property10()
  ], FormControlMixinClass.prototype, "autocomplete", 2);
  __decorateClass([
    property10({ type: Boolean })
  ], FormControlMixinClass.prototype, "autofocus", 2);
  __decorateClass([
    property10({ type: Boolean })
  ], FormControlMixinClass.prototype, "spellcheck", 2);
  __decorateClass([
    property10()
  ], FormControlMixinClass.prototype, "inputmode", 2);
  __decorateClass([
    property10()
  ], FormControlMixinClass.prototype, "enterkeyhint", 2);
  __decorateClass([
    property10()
  ], FormControlMixinClass.prototype, "name", 2);
  __decorateClass([
    property10({ type: Boolean })
  ], FormControlMixinClass.prototype, "disabled", 2);
  __decorateClass([
    property10({ attribute: "validation-message" })
  ], FormControlMixinClass.prototype, "validationMessage", 2);
  __decorateClass([
    property10({ type: Boolean, attribute: "auto-validate" })
  ], FormControlMixinClass.prototype, "autoValidate", 2);
  __decorateClass([
    property10({ type: Boolean })
  ], FormControlMixinClass.prototype, "invalid", 2);
  __decorateClass([
    state()
  ], FormControlMixinClass.prototype, "_invalid", 2);
  return FormControlMixinClass;
};
var waInputStyles = css10`
  /* Inner element reset */
  .input {
    flex: 1;
    min-width: 0;
    --wa-transition-fast: var(--wa-transition-normal);
    position: relative;
  }

  /* Label base */
  .input::part(label) {
    position: absolute;
    top: 0;
    font-weight: var(--ha-font-weight-normal);
    font-family: var(--ha-font-family-body);
    transition: all var(--wa-transition-normal) ease-in-out;
    color: var(--secondary-text-color);
    line-height: var(--ha-line-height-condensed);
    z-index: 1;
    pointer-events: none;
    font-size: var(--ha-font-size-m);
  }

  /* Invalid label */
  :host(:focus-within) .input.invalid::part(label),
  .input.invalid:not([disabled])::part(label) {
    color: var(--ha-color-fill-danger-loud-resting);
  }

  /* Base common */
  .input::part(base) {
    background-color: var(--ha-color-form-background);
    border-top-left-radius: var(--ha-border-radius-sm);
    border-top-right-radius: var(--ha-border-radius-sm);
    border-bottom-left-radius: var(--ha-border-radius-square);
    border-bottom-right-radius: var(--ha-border-radius-square);
    border: none;
    position: relative;
    transition: background-color var(--wa-transition-normal) ease-in-out;
  }

  /* Focus outline removal */
  :host(:focus-within) .input::part(base) {
    outline: none;
  }

  /* Hint */
  .input::part(hint) {
    min-height: var(--ha-space-5);
    margin-block-start: 0;
    margin-inline-start: var(--ha-space-3);
    font-size: var(--ha-font-size-s);
    display: flex;
    align-items: center;
    color: var(--ha-color-text-secondary);
  }

  .input.hint-hidden::part(hint) {
    height: 0;
    min-height: 0;
  }

  /* Error hint text */
  .error {
    color: var(--ha-color-on-danger-quiet);
  }
`;

// src/components/input/ha-input.ts
var HaInput = class extends WaInputMixin(LitElement4) {
  constructor() {
    super(...arguments);
    this.appearance = "material";
    this.type = "text";
    this.withClear = false;
    this.passwordToggle = false;
    this.passwordVisible = false;
    this.withoutSpinButtons = false;
    this.autocorrect = false;
    this.insetLabel = false;
    this._hasSlotController = new HasSlotController(
      this,
      "label",
      "hint",
      "input",
      "start"
    );
    this._syncStartSlotWidth = () => {
      const startEl = this._input?.shadowRoot?.querySelector(
        '[part~="start"]'
      );
      const startWidth = startEl?.offsetWidth ?? 0;
      if (startWidth > 0 && !this._insetLabel) {
        this.style.setProperty(
          "--start-slot-width",
          `calc(${startWidth}px + var(--ha-space-1))`
        );
        this.style.setProperty(
          "--input-padding-inline-start",
          `var(--ha-space-1)`
        );
      } else {
        this.style.removeProperty("--start-slot-width");
        this.style.removeProperty("--input-padding-inline-start");
      }
    };
    this._syncFromNativeInput = () => {
      this.syncFromNativeInput();
    };
  }
  get _formControl() {
    return this._input;
  }
  /** Displays the browser picker for an input element. */
  showPicker() {
    this._input?.showPicker();
  }
  /** Increments the value of a numeric input type by the value of the step attribute. */
  stepUp() {
    this._input?.stepUp();
  }
  /** Decrements the value of a numeric input type by the value of the step attribute. */
  stepDown() {
    this._input?.stepDown();
  }
  /**
   * Copies a native input value that was written without `input`/`change` events
   * (password-manager autofill) into the component so labels and form data update.
   */
  syncFromNativeInput() {
    const native = this._getNativeInput();
    if (!native) {
      return false;
    }
    const nativeValue = native.value;
    const currentValue = this._input ? this._input.value : this.value;
    if ((currentValue ?? "") === nativeValue) {
      return false;
    }
    if (this._input) {
      this._input.value = nativeValue;
    }
    this._handleInput();
    this.dispatchEvent(new Event("input", { bubbles: true, composed: true }));
    return true;
  }
  reportValidity() {
    this.syncFromNativeInput();
    return super.reportValidity();
  }
  connectedCallback() {
    super.connectedCallback();
    this.addEventListener("focusin", this._syncFromNativeInput);
  }
  updated(changedProperties) {
    super.updated(changedProperties);
    this._syncAriaInvalid();
    if (changedProperties.has("insetLabel") || changedProperties.has("inputPrefix") || changedProperties.has("label")) {
      this._syncStartSlot();
    }
  }
  get _insetLabel() {
    return this.insetLabel || !!this.inputPrefix && !!this.label;
  }
  async _syncStartSlot() {
    await this._input?.updateComplete;
    this._syncStartSlotWidth();
    if (this._insetLabel) {
      this._startSlotResizeObserver?.disconnect();
    } else {
      this._observeStartSlot();
    }
  }
  // wa-input never sets aria-invalid on its native input. Without it, WebKit
  // falls back to the native validity, so screen readers announce an empty
  // required field as invalid before anything was typed.
  async _syncAriaInvalid() {
    await this._input?.updateComplete;
    this._getNativeInput()?.setAttribute(
      "aria-invalid",
      this.invalid || this._invalid ? "true" : "false"
    );
  }
  disconnectedCallback() {
    super.disconnectedCallback();
    this.removeEventListener("focusin", this._syncFromNativeInput);
    this._startSlotResizeObserver?.disconnect();
  }
  render() {
    const hasLabelSlot = this.label ? false : this._hasSlotController.test("label");
    const hasHintSlot = this.hint ? false : this._hasSlotController.test("hint");
    const hasStartSlot = !!this.inputPrefix || this._hasSlotController.test("start");
    const insetLabel = this._insetLabel;
    return html4`
      <wa-input
        .type=${this.type}
        .value=${this.value ?? null}
        .withClear=${this.withClear}
        .placeholder=${this.placeholder}
        .readonly=${this.readonly}
        .passwordToggle=${this.passwordToggle}
        .passwordVisible=${this.passwordVisible}
        .withoutSpinButtons=${this.withoutSpinButtons}
        .required=${this.required}
        .pattern=${this.pattern}
        .minlength=${this.minlength}
        .maxlength=${this.maxlength}
        .min=${this.min}
        .max=${this.max}
        .step=${this.step}
        .autocapitalize=${this.autocapitalize || void 0}
        .autocorrect=${this.autocorrect ? "on" : "off"}
        .autocomplete=${this.autocomplete}
        .autofocus=${this.autofocus}
        .enterkeyhint=${this.enterkeyhint || void 0}
        .spellcheck=${this.spellcheck}
        .inputmode=${this.inputmode || void 0}
        .name=${this.name}
        .disabled=${this.disabled}
        .inputId=${this.inputId || "input"}
        .accessibleLabel=${this.accessibleLabel ?? ""}
        class=${classMap({
      input: true,
      invalid: this.invalid || this._invalid,
      "label-raised": this.value !== void 0 && this.value !== "" || this.label && this.placeholder || hasStartSlot && insetLabel,
      "no-label": !this.label,
      "hint-hidden": !this.hint && !hasHintSlot && !this.required && !this._invalid && !this.invalid
    })}
        @input=${this._handleInput}
        @change=${this._handleChange}
        @blur=${this._handleBlur}
        @wa-invalid=${this._handleInvalid}
        exportparts="base:wa-base, hint:wa-hint, input:wa-input"
      >
        ${this.label || hasLabelSlot ? html4`<slot name="label" slot="label"
                >${this.label ? this._renderLabel(this.label, this.required) : nothing3}</slot
              >` : nothing3}
        <slot name="start" slot="start" @slotchange=${this._syncStartSlotWidth}>
          ${this.renderStartDefault()}
        </slot>
        ${this.inputPrefix ? html4`<span
                class=${classMap({
      prefix: true,
      inset: insetLabel && !!this.label
    })}
                slot="start"
                >${this.inputPrefix}</span
              >` : nothing3}
        ${this.inputSuffix ? html4`<span slot="end">${this.inputSuffix}</span>` : nothing3}
        <slot name="end" slot="end"> ${this.renderEndDefault()} </slot>
        <slot name="clear-button" slot="clear-button">
          <ha-icon-button
            @click=${this._handleClearClick}
            .label=${this.i18n?.localize?.("ui.components.input.clear") || "Clear"}
            .path=${mdiClose}
          ></ha-icon-button>
        </slot>
        <slot name="password-toggle-button" slot="password-toggle-button">
          <ha-icon-button
            @keydown=${stopPropagation}
            @click=${this._handlePasswordToggle}
            .label=${this.i18n?.localize?.(
      `ui.components.input.${this.passwordVisible ? "hide_password" : "show_password"}`
    ) || (this.passwordVisible ? "Hide password" : "Show password")}
            .path=${this.passwordVisible ? mdiEyeOff : mdiEye}
          ></ha-icon-button>
        </slot>
        <div
          slot="hint"
          class=${classMap({
      error: this.invalid || this._invalid
    })}
          role=${ifDefined2(this.invalid || this._invalid ? "alert" : void 0)}
          aria-live="polite"
        >
          ${this._invalid || this.invalid ? this.validationMessage || this._input?.validationMessage : this.hint || (hasHintSlot ? html4`<slot name="hint"></slot>` : nothing3)}
        </div>
      </wa-input>
    `;
  }
  renderStartDefault() {
    return nothing3;
  }
  renderEndDefault() {
    return nothing3;
  }
  // Safari can report the start-slot width as 0 during the first render, which
  // leaves the floating label overlapping the start icon (e.g. the magnify icon
  // in ha-input-search). Re-sync whenever the wrapper's size changes
  // (0 -> icon width, or hidden -> shown) so the label padding stays correct.
  _observeStartSlot() {
    if (typeof ResizeObserver === "undefined") {
      return;
    }
    const startEl = this._input?.shadowRoot?.querySelector('[part~="start"]');
    if (!startEl) {
      return;
    }
    this._startSlotResizeObserver?.disconnect();
    this._startSlotResizeObserver = new ResizeObserver(
      () => this._syncStartSlotWidth()
    );
    this._startSlotResizeObserver.observe(startEl);
  }
  _handleClearClick() {
    this._input?.clear();
  }
  _handlePasswordToggle() {
    this.passwordVisible = !this.passwordVisible;
  }
  _getNativeInput() {
    return this._input?.input ?? void 0;
  }
};
HaInput.styles = [
  waInputStyles,
  css11`
      :host {
        display: flex;
        align-items: flex-start;
        padding-top: var(--ha-input-padding-top);
        padding-bottom: var(--ha-input-padding-bottom, var(--ha-space-2));
        text-align: var(--ha-input-text-align, start);
      }
      :host([appearance="outlined"]) {
        padding-bottom: var(--ha-input-padding-bottom);
      }

      wa-input::part(label) {
        padding-inline-start: calc(
          var(--start-slot-width, 0px) + var(--ha-space-4)
        );
        padding-inline-end: var(--ha-space-4);
        padding-top: var(--ha-space-5);
      }

      :host([appearance="material"]:focus-within) wa-input::part(label) {
        color: var(--primary-color);
      }

      wa-input.label-raised::part(label),
      :host(:focus-within) wa-input::part(label),
      :host([type="date"]) wa-input::part(label),
      :host([type="color"]) wa-input::part(label) {
        padding-top: var(--ha-space-3);
        font-size: var(--ha-font-size-xs);
      }

      wa-input::part(base) {
        height: 56px;
        padding: 0 var(--ha-space-4);
      }

      :host([appearance="outlined"]) wa-input.no-label::part(base) {
        height: 32px;
        padding: 0 var(--ha-space-2);
      }

      :host([appearance="outlined"]) wa-input::part(base) {
        border: 1px solid var(--ha-color-border-neutral-quiet);
        background-color: var(--card-background-color);
        border-radius: var(--ha-border-radius-md);
        transition: border-color var(--wa-transition-normal) ease-in-out;
      }

      :host([appearance="material"]) ::part(base)::after {
        content: "";
        position: absolute;
        bottom: 0;
        left: 0;
        right: 0;
        height: 1px;
        background-color: var(--ha-color-border-neutral-loud);
        transition:
          height var(--wa-transition-normal) ease-in-out,
          background-color var(--wa-transition-normal) ease-in-out;
      }

      :host([appearance="material"]:focus-within) wa-input::part(base)::after {
        height: 2px;
        background-color: var(--primary-color);
      }

      :host([appearance="material"]:focus-within)
        wa-input.invalid::part(base)::after,
      :host([appearance="material"])
        wa-input.invalid:not([disabled])::part(base)::after {
        background-color: var(--ha-color-border-danger-normal);
      }

      wa-input::part(input) {
        padding-top: var(--ha-space-3);
        padding-inline-start: var(--input-padding-inline-start, 0);
      }

      wa-input.no-label::part(input) {
        padding-top: 0;
      }
      :host([type="color"]) wa-input::part(input) {
        padding-top: var(--ha-space-6);
        padding-bottom: 2px;
        cursor: pointer;
      }
      :host([type="color"]) wa-input.no-label::part(input) {
        padding: var(--ha-space-2);
      }
      :host([type="color"]) wa-input.no-label::part(base) {
        padding: 0;
      }
      wa-input::part(input)::placeholder {
        color: var(--ha-color-neutral-60);
      }

      wa-input::part(base):hover {
        background-color: var(--ha-color-form-background-hover);
      }

      :host([appearance="outlined"]) wa-input::part(base):hover {
        border-color: var(--ha-color-border-neutral-normal);
      }
      :host([appearance="outlined"]:focus-within) wa-input::part(base) {
        border-color: var(--primary-color);
      }

      wa-input:disabled::part(base) {
        background-color: var(--ha-color-form-background-disabled);
      }

      wa-input:disabled::part(label) {
        opacity: 0.5;
      }

      wa-input::part(end) {
        color: var(--ha-color-text-secondary);
      }

      .prefix {
        color: var(--ha-color-text-secondary);
      }

      .prefix.inset {
        margin: var(--ha-space-3) 0 0;
      }

      ha-icon-button {
        display: flex;
        align-items: center;
        color: var(--ha-color-text-secondary);
      }

      :host([appearance="outlined"]) wa-input.no-label {
        --ha-icon-button-size: 24px;
        --mdc-icon-size: 18px;
      }
    `
];
__decorateClass([
  property11({ reflect: true })
], HaInput.prototype, "appearance", 2);
__decorateClass([
  property11({ reflect: true })
], HaInput.prototype, "type", 2);
__decorateClass([
  property11({ type: Boolean, attribute: "with-clear" })
], HaInput.prototype, "withClear", 2);
__decorateClass([
  property11({ type: Boolean, attribute: "password-toggle" })
], HaInput.prototype, "passwordToggle", 2);
__decorateClass([
  property11({ type: Boolean, attribute: "password-visible" })
], HaInput.prototype, "passwordVisible", 2);
__decorateClass([
  property11({ type: Boolean, attribute: "without-spin-buttons" })
], HaInput.prototype, "withoutSpinButtons", 2);
__decorateClass([
  property11()
], HaInput.prototype, "pattern", 2);
__decorateClass([
  property11()
], HaInput.prototype, "min", 2);
__decorateClass([
  property11()
], HaInput.prototype, "max", 2);
__decorateClass([
  property11()
], HaInput.prototype, "step", 2);
__decorateClass([
  property11({ type: Boolean })
], HaInput.prototype, "autocorrect", 2);
__decorateClass([
  property11({ type: Boolean, attribute: "inset-label" })
], HaInput.prototype, "insetLabel", 2);
__decorateClass([
  property11({ attribute: "input-prefix" })
], HaInput.prototype, "inputPrefix", 2);
__decorateClass([
  property11({ attribute: "input-suffix" })
], HaInput.prototype, "inputSuffix", 2);
__decorateClass([
  property11({ attribute: "accessible-label" })
], HaInput.prototype, "accessibleLabel", 2);
__decorateClass([
  property11({ attribute: "input-id" })
], HaInput.prototype, "inputId", 2);
__decorateClass([
  query("wa-input")
], HaInput.prototype, "_input", 2);
__decorateClass([
  state2()
], HaInput.prototype, "i18n", 2);
HaInput = __decorateClass([
  customElement10("ha-input")
], HaInput);

// src/components/ha-tab.ts
import { css as css13, html as html6, LitElement as LitElement6, nothing as nothing4 } from "lit";
import { customElement as customElement12, property as property13 } from "lit/decorators.js";

// src/components/ha-ripple.ts
import { css as css12, html as html5, LitElement as LitElement5 } from "lit";
import { customElement as customElement11, property as property12, query as query2, state as state3 } from "lit/decorators.js";
import { classMap as classMap2 } from "lit/directives/class-map.js";
var TOUCH_DELAY_MS = 150;
var MINIMUM_PRESS_MS = 225;
var INITIAL_ORIGIN_SCALE = 0.2;
var PADDING = 10;
var SOFT_EDGE_MINIMUM_SIZE = 75;
var SOFT_EDGE_CONTAINER_RATIO = 0.35;
var EVENTS = [
  "click",
  "contextmenu",
  "pointercancel",
  "pointerdown",
  "pointerenter",
  "pointerleave",
  "pointerup",
  // Clears the press for controls using the action handler, which
  // prevents the click that would otherwise end it.
  "touchend"
];
var isTouch = (ev) => ev.pointerType === "touch";
var wait = (ms) => new Promise((resolve) => {
  setTimeout(resolve, ms);
});
var HaRipple = class extends LitElement5 {
  constructor() {
    super(...arguments);
    this.disabled = false;
    this.htmlFor = null;
    this._hovered = false;
    this._pressed = false;
    this._control = null;
    this._attachedControl = null;
    this._state = "inactive";
  }
  get control() {
    if (this.htmlFor === null) {
      return this._control ?? this.parentElement;
    }
    const root = this.getRootNode();
    if (!this.htmlFor || !(root instanceof Document || root instanceof ShadowRoot)) {
      return null;
    }
    const control = root.querySelector(`#${this.htmlFor}`);
    return control instanceof HTMLElement ? control : null;
  }
  set control(control) {
    if (control) {
      this.attach(control);
    } else {
      this.detach();
    }
  }
  attach(control) {
    this._control = control;
    this.htmlFor = null;
    this._listenTo(control);
  }
  detach() {
    this._control = null;
    this.htmlFor = "";
    this._listenTo(null);
  }
  connectedCallback() {
    super.connectedCallback();
    this.setAttribute("aria-hidden", "true");
    this._listenTo(this.control);
  }
  disconnectedCallback() {
    super.disconnectedCallback();
    this._listenTo(null);
    this._state = "inactive";
    this._startEvent = void 0;
    this._hovered = false;
    this._pressed = false;
  }
  willUpdate(changedProps) {
    if (changedProps.has("disabled") && this.disabled) {
      this._hovered = false;
      this._pressed = false;
    }
  }
  updated(changedProps) {
    if (changedProps.has("htmlFor") && this.isConnected) {
      this._listenTo(this.control);
    }
  }
  render() {
    return html5`<div
      class="surface ${classMap2({
      hovered: this._hovered,
      pressed: this._pressed
    })}"
    >
      <div class="hover"></div>
      <div class="press"></div>
    </div>`;
  }
  /** @private */
  handleEvent(ev) {
    if (this.disabled || window.matchMedia?.("(forced-colors: active)").matches) {
      return;
    }
    if (ev.type === "click") {
      this._handleClick();
      return;
    }
    if (ev.type === "contextmenu" && this._startEvent && isTouch(this._startEvent)) {
      return;
    }
    if (ev.type === "contextmenu" || ev.type === "touchend") {
      this._endPress();
      return;
    }
    if (!(ev instanceof PointerEvent) || !this._shouldReact(ev)) {
      return;
    }
    switch (ev.type) {
      case "pointerdown":
        this._handlePointerdown(ev);
        break;
      case "pointerup":
        this._handlePointerup();
        break;
      case "pointercancel":
        this._endPress();
        break;
      case "pointerenter":
        this._hovered = true;
        if (this._state === "waiting-for-click") {
          if (ev.buttons === 1) {
            this._pressed = true;
          } else {
            this._endPress();
          }
        }
        break;
      case "pointerleave":
        this._hovered = false;
        if (this._state === "waiting-for-click") {
          this._pressed = false;
        }
        break;
    }
  }
  _listenTo(control) {
    if (control === this._attachedControl) {
      return;
    }
    for (const type of EVENTS) {
      this._attachedControl?.removeEventListener(type, this);
      control?.addEventListener(type, this);
    }
    this._attachedControl = control;
  }
  _shouldReact(ev) {
    if (!ev.isPrimary) {
      return false;
    }
    if (this._startEvent && this._startEvent.pointerId !== ev.pointerId) {
      return false;
    }
    if (ev.type === "pointerenter" || ev.type === "pointerleave") {
      return !isTouch(ev);
    }
    return isTouch(ev) || ev.buttons === 1;
  }
  async _handlePointerdown(ev) {
    this._startEvent = ev;
    if (!isTouch(ev)) {
      this._state = "waiting-for-click";
      this._startPress(ev);
      return;
    }
    this._state = "touch-delay";
    await wait(TOUCH_DELAY_MS);
    if (this._state !== "touch-delay") {
      return;
    }
    this._state = "holding";
    this._startPress(ev);
  }
  _handlePointerup() {
    if (this._state === "holding") {
      this._state = "waiting-for-click";
      return;
    }
    if (this._state === "touch-delay") {
      this._state = "waiting-for-click";
      this._startPress(this._startEvent);
    }
  }
  _handleClick() {
    if (this._state === "waiting-for-click") {
      this._endPress();
      return;
    }
    if (this._state === "inactive") {
      this._startPress();
      this._endPress();
    }
  }
  _startPress(origin) {
    const press = this._pressEl;
    if (!press) {
      return;
    }
    this._pressed = true;
    const zoom = "currentCSSZoom" in this ? this.currentCSSZoom : 1;
    const rect = this.getBoundingClientRect();
    const width = rect.width / zoom;
    const height = rect.height / zoom;
    const maxDim = Math.max(width, height);
    const softEdgeSize = Math.max(
      SOFT_EDGE_CONTAINER_RATIO * maxDim,
      SOFT_EDGE_MINIMUM_SIZE
    );
    const initialSize = Math.max(1, Math.floor(maxDim * INITIAL_ORIGIN_SCALE));
    const maxRadius = Math.sqrt(width ** 2 + height ** 2) + PADDING;
    const scale = (maxRadius + softEdgeSize) / initialSize;
    const startX = (origin ? (origin.clientX - rect.left) / zoom : width / 2) - initialSize / 2;
    const startY = (origin ? (origin.clientY - rect.top) / zoom : height / 2) - initialSize / 2;
    const endX = (width - initialSize) / 2;
    const endY = (height - initialSize) / 2;
    press.style.transitionProperty = "opacity";
    press.style.width = `${initialSize}px`;
    press.style.height = `${initialSize}px`;
    press.style.transform = `translate(${startX}px, ${startY}px) scale(1)`;
    press.getBoundingClientRect();
    press.style.transitionProperty = "";
    press.style.transform = `translate(${endX}px, ${endY}px) scale(${scale})`;
    this._pressStart = performance.now();
  }
  async _endPress() {
    this._startEvent = void 0;
    this._state = "inactive";
    const pressStart = this._pressStart;
    const remaining = pressStart === void 0 ? 0 : MINIMUM_PRESS_MS - (performance.now() - pressStart);
    if (remaining > 0) {
      await wait(remaining);
      if (this._pressStart !== pressStart) {
        return;
      }
    }
    this._pressed = false;
  }
};
HaRipple.styles = css12`
    :host {
      display: flex;
      margin: auto;
      pointer-events: none;
    }
    :host([disabled]) {
      display: none;
    }
    @media (forced-colors: active) {
      :host {
        display: none;
      }
    }
    :host,
    .surface {
      border-radius: inherit;
      position: absolute;
      top: 0;
      right: 0;
      bottom: 0;
      left: 0;
      overflow: hidden;
    }
    .surface {
      -webkit-tap-highlight-color: transparent;
    }
    .hover,
    .press {
      position: absolute;
      opacity: 0;
    }
    .hover {
      top: 0;
      right: 0;
      bottom: 0;
      left: 0;
      background-color: var(
        --ha-ripple-hover-color,
        var(--ha-ripple-color, var(--secondary-text-color))
      );
      transition:
        opacity var(--ha-ripple-hover-duration, 15ms) linear,
        background-color var(--ha-ripple-hover-duration, 15ms) linear;
    }
    .hovered .hover {
      opacity: var(--ha-ripple-hover-opacity, 0.08);
    }
    .press {
      top: 0;
      left: 0;
      transform-origin: center center;
      background: radial-gradient(
        closest-side,
        var(
            --ha-ripple-pressed-color,
            var(--ha-ripple-color, var(--secondary-text-color))
          )
          65%,
        transparent 100%
      );
      background: radial-gradient(
        closest-side,
        var(
            --ha-ripple-pressed-color,
            var(--ha-ripple-color, var(--secondary-text-color))
          )
          max(100% - 70px, 65%),
        transparent 100%
      );
      transition-property: opacity, transform;
      transition-duration: 375ms, 450ms;
      transition-timing-function: linear, cubic-bezier(0.2, 0, 0, 1);
    }
    .pressed .press {
      opacity: var(--ha-ripple-pressed-opacity, 0.12);
      transition-duration: 105ms, 450ms;
    }
    @media (prefers-reduced-motion: reduce) {
      .press {
        transition-property: opacity;
      }
    }
  `;
__decorateClass([
  property12({ type: Boolean, reflect: true })
], HaRipple.prototype, "disabled", 2);
__decorateClass([
  property12({ attribute: "for", reflect: true })
], HaRipple.prototype, "htmlFor", 2);
__decorateClass([
  state3()
], HaRipple.prototype, "_hovered", 2);
__decorateClass([
  state3()
], HaRipple.prototype, "_pressed", 2);
__decorateClass([
  query2(".press")
], HaRipple.prototype, "_pressEl", 2);
HaRipple = __decorateClass([
  customElement11("ha-ripple")
], HaRipple);

// src/components/ha-tab.ts
var HaTab = class extends LitElement6 {
  constructor() {
    super(...arguments);
    this.active = false;
    this.narrow = false;
  }
  render() {
    return html6`
      <div>
        <span class="content">
          <span class="icon">
            <slot name="icon"></slot>
            ${this.badge && this.narrow ? html6`<span class="dot"></span>` : nothing4}
          </span>
          <span class="name">${this.name}</span>
          ${this.badge ? html6`<span class="badge">${this.badge}</span>` : nothing4}
        </span>
        <ha-ripple></ha-ripple>
      </div>
    `;
  }
};
HaTab.styles = css13`
    div {
      padding: 0;
      display: flex;
      text-align: center;
      box-sizing: border-box;
      align-items: center;
      justify-content: center;
      width: 100%;
      height: var(--header-height);
      cursor: pointer;
      position: relative;
    }

    .content {
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      min-width: 0;
      max-width: 100%;
    }

    :host(:not([narrow])) .content {
      flex-direction: row;
      gap: var(--ha-space-2);
      flex-shrink: 0;
    }

    :host(:not([narrow])) div::before,
    :host(:not([narrow])) div::after {
      content: "";
      width: var(--ha-space-8);
      min-width: 0;
    }

    .badge {
      padding: 0 var(--ha-space-2);
      border-radius: var(--ha-border-radius-pill);
      font-size: var(--ha-font-size-s);
      line-height: var(--ha-line-height-normal);
      white-space: nowrap;
      color: var(--ha-color-on-primary-normal);
      background-color: var(--ha-color-fill-primary-normal-resting);
    }

    .icon {
      position: relative;
      display: inline-flex;
    }

    /* Narrow tabs have no room for the badge, a dot on the icon marks it */
    .dot {
      position: absolute;
      top: 0;
      inset-inline-end: calc(-1 * var(--ha-space-1));
      width: var(--ha-space-2);
      height: var(--ha-space-2);
      border-radius: var(--ha-border-radius-pill);
      background-color: var(--ha-color-fill-primary-loud-resting);
    }

    /* Hidden from view but still read out as part of the link name */
    :host([narrow]) .badge {
      position: absolute;
      width: 1px;
      height: 1px;
      padding: 0;
      overflow: hidden;
      clip-path: inset(50%);
    }

    .name {
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      min-width: 0;
      max-width: 100%;
    }

    :host([active]) {
      color: var(--primary-color);
    }

    :host(:not([narrow])[active]) div {
      border-bottom: 2px solid var(--primary-color);
    }

    :host([narrow]) {
      min-width: 0;
      display: flex;
      justify-content: center;
      overflow: hidden;
    }

    :host([narrow]) div {
      padding: 0 4px;
    }

    ::slotted([slot="icon"]) {
      margin-bottom: var(--ha-space-1);
    }

    :host(:not([narrow])) ::slotted([slot="icon"]) {
      margin-bottom: 0;
    }
  `;
__decorateClass([
  property13({ type: Boolean, reflect: true })
], HaTab.prototype, "active", 2);
__decorateClass([
  property13({ type: Boolean, reflect: true })
], HaTab.prototype, "narrow", 2);
__decorateClass([
  property13()
], HaTab.prototype, "name", 2);
__decorateClass([
  property13()
], HaTab.prototype, "badge", 2);
HaTab = __decorateClass([
  customElement12("ha-tab")
], HaTab);

// src/components/ha-settings-row.ts
import { HasSlotController as HasSlotController2 } from "@home-assistant/webawesome/dist/internal/slot.js";
import { css as css14, html as html7, LitElement as LitElement7, nothing as nothing5 } from "lit";
import { customElement as customElement13, property as property14 } from "lit/decorators.js";
var HaSettingsRow = class extends LitElement7 {
  constructor() {
    super(...arguments);
    this.narrow = false;
    this.slim = false;
    this.threeLine = false;
    this.wrapHeading = false;
    this.empty = false;
    this._hasSlotController = new HasSlotController2(
      this,
      "description"
    );
  }
  render() {
    const hasDescription = this._hasSlotController.test("description");
    return html7`
      <div class="prefix-wrap">
        <slot name="prefix"></slot>
        <div
          class="body"
          part="heading"
          ?two-line=${!this.threeLine && hasDescription}
          ?three-line=${this.threeLine}
        >
          <slot name="heading"></slot>
          ${hasDescription ? html7`<span class="secondary"
                  ><slot name="description"></slot
                ></span>` : nothing5}
        </div>
      </div>
      <div class="content">
        <slot></slot>
      </div>
    `;
  }
};
HaSettingsRow.styles = css14`
    :host {
      display: flex;
      padding: 0 var(--ha-space-4);
      align-content: normal;
      align-self: auto;
      align-items: center;
    }
    .body {
      padding-top: var(--settings-row-body-padding-top, var(--ha-space-2));
      padding-bottom: var(
        --settings-row-body-padding-bottom,
        var(--ha-space-2)
      );
      padding-left: 0;
      padding-inline-start: 0;
      padding-right: var(--ha-space-4);
      padding-inline-end: var(--ha-space-4);
      overflow: hidden;
      display: var(--layout-vertical_-_display, flex);
      flex-direction: var(--layout-vertical_-_flex-direction, column);
      justify-content: var(--layout-center-justified_-_justify-content, center);
      flex: var(--layout-flex_-_flex, 1);
      flex-basis: var(--layout-flex_-_flex-basis, 0.000000001px);
    }
    .body[three-line] {
      min-height: 88px;
    }
    :host(:not([wrap-heading])) body > * {
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }
    .body > .secondary {
      display: block;
      padding-top: var(--ha-space-1);
      font-family: var(--ha-font-family-body);
      font-size: var(--ha-font-size-s);
      -webkit-font-smoothing: var(--ha-font-smoothing);
      -moz-osx-font-smoothing: var(--ha-moz-osx-font-smoothing);
      font-weight: var(--ha-font-weight-normal);
      line-height: normal;
      color: var(--secondary-text-color);
    }
    .body[two-line] {
      min-height: calc(72px - 16px);
      flex: 1;
    }
    .content {
      display: contents;
    }
    :host(:not([narrow])) .content {
      display: var(--settings-row-content-display, flex);
      justify-content: flex-end;
      flex: 1;
      min-width: 0;
      padding: var(--settings-row-content-padding-block, var(--ha-space-4)) 0;
    }
    :host([empty]) .content {
      display: none;
    }
    .content ::slotted(*) {
      width: var(--settings-row-content-width);
    }
    :host([narrow]) {
      align-items: normal;
      flex-direction: column;
      border-top: 1px solid var(--divider-color);
      padding-bottom: var(--ha-space-2);
    }
    ::slotted(ha-switch) {
      padding: var(--settings-row-switch-padding-block, var(--ha-space-4)) 0;
    }
    .secondary {
      white-space: normal;
    }
    .prefix-wrap {
      flex: var(--settings-row-prefix-flex, 1);
      display: var(--settings-row-prefix-display);
    }
    :host([narrow]) .prefix-wrap {
      display: flex;
      align-items: center;
    }
    :host([slim]),
    :host([slim]) .content,
    :host([slim]) ::slotted(ha-switch) {
      padding: 0;
    }
    :host([slim]) .body {
      min-height: 0;
    }
  `;
__decorateClass([
  property14({ type: Boolean, reflect: true })
], HaSettingsRow.prototype, "narrow", 2);
__decorateClass([
  property14({ type: Boolean, reflect: true })
], HaSettingsRow.prototype, "slim", 2);
__decorateClass([
  property14({ type: Boolean, attribute: "three-line" })
], HaSettingsRow.prototype, "threeLine", 2);
__decorateClass([
  property14({ type: Boolean, attribute: "wrap-heading", reflect: true })
], HaSettingsRow.prototype, "wrapHeading", 2);
__decorateClass([
  property14({ type: Boolean, reflect: true })
], HaSettingsRow.prototype, "empty", 2);
HaSettingsRow = __decorateClass([
  customElement13("ha-settings-row")
], HaSettingsRow);

// src/components/item/ha-list-item-button.ts
import { css as css17, html as html9 } from "lit";
import { customElement as customElement16, property as property17, query as query3 } from "lit/decorators.js";
import { ifDefined as ifDefined3 } from "lit/directives/if-defined.js";
import { keyed } from "lit/directives/keyed.js";

// src/common/dom/is-interactive-element.ts
var INTERACTIVE_SELECTOR = [
  "a[href]",
  "button",
  "input",
  "select",
  "textarea",
  "summary",
  "label",
  "[contenteditable]:not([contenteditable='false'])",
  "[tabindex]:not([tabindex='-1'])",
  "[role='button']",
  "[role='link']",
  "[role='checkbox']",
  "[role='radio']",
  "[role='switch']",
  "[role='slider']",
  "[role='tab']",
  "[role='menuitem']",
  "[role='option']",
  "[role='combobox']",
  "[role='textbox']"
].join(",");
var isInteractiveElement = (node) => node instanceof Element && node.matches(INTERACTIVE_SELECTOR);

// src/components/item/ha-list-item-base.ts
import { css as css16 } from "lit";
import { customElement as customElement15, property as property16 } from "lit/decorators.js";

// src/components/item/ha-row-item.ts
import { HasSlotController as HasSlotController3 } from "@home-assistant/webawesome/dist/internal/slot.js";
import { css as css15, html as html8, LitElement as LitElement8, nothing as nothing6 } from "lit";
import { customElement as customElement14, property as property15, state as state4 } from "lit/decorators.js";
var HaRowItem = class extends LitElement8 {
  constructor() {
    super(...arguments);
    this.wrapHeadline = false;
    this.wrapSupportingText = false;
    this.disabled = false;
    this._slotController = new HasSlotController3(
      this,
      "headline",
      "supporting-text",
      "content"
    );
    this._hasStart = false;
    this._hasEnd = false;
  }
  _onSlotChange(name) {
    return (ev) => {
      const slot = ev.target;
      const hasContent = slot.assignedNodes({ flatten: true }).some(
        (node) => node.nodeType === Node.ELEMENT_NODE || node.nodeType === Node.TEXT_NODE && node.textContent?.trim() !== ""
      );
      if (name === "start") {
        this._hasStart = hasContent;
      } else {
        this._hasEnd = hasContent;
      }
    };
  }
  render() {
    return this._renderBase(this._renderInner());
  }
  _renderBase(inner) {
    return html8`<div part="base" class="base" id="item">${inner}</div>`;
  }
  _renderInner() {
    return html8`
      ${this._renderStart()}${this._renderContent()}${this._renderEnd()}
    `;
  }
  _renderContent() {
    const hasContent = this._slotController.test("content");
    return html8`<div part="content" class="content">
      ${hasContent ? html8`<slot name="content"></slot>` : this._renderDefaultContent()}
    </div>`;
  }
  _renderStart() {
    return html8`<div part="start" class="start" ?hidden=${!this._hasStart}>
      <slot name="start" @slotchange=${this._onSlotChange("start")}></slot>
    </div>`;
  }
  _renderEnd() {
    return html8`<div part="end" class="end" ?hidden=${!this._hasEnd}>
      <slot name="end" @slotchange=${this._onSlotChange("end")}></slot>
    </div>`;
  }
  _renderDefaultContent() {
    const hasHeadlineSlot = this._slotController.test("headline");
    const hasSupportingSlot = this._slotController.test("supporting-text");
    const showHeadline = hasHeadlineSlot || this.headline !== void 0;
    const showSupporting = hasSupportingSlot || this.supportingText !== void 0;
    return html8`
      ${showHeadline ? html8`<div part="headline" class="headline" id="headline">
              <slot name="headline">${this.headline ?? nothing6}</slot>
            </div>` : nothing6}
      ${showSupporting ? html8`<div
              part="supporting-text"
              class="supporting"
              id="supporting-text"
            >
              <slot name="supporting-text"
                >${this.supportingText ?? nothing6}</slot
              >
            </div>` : nothing6}
    `;
  }
};
HaRowItem.styles = css15`
    :host {
      display: block;
      color: var(--primary-text-color);
      font-size: var(--ha-font-size-m);
      line-height: var(--ha-line-height-normal);
    }
    :host([disabled]) {
      color: var(--disabled-text-color);
      pointer-events: none;
    }
    .base {
      position: relative;
      display: flex;
      flex-direction: row;
      align-items: center;
      gap: var(--ha-row-item-gap, var(--ha-space-4));
      padding-block: var(--ha-row-item-padding-block, var(--ha-space-3));
      padding-inline: var(--ha-row-item-padding-inline, var(--ha-space-4));
      min-height: var(--ha-row-item-min-height, 48px);
      box-sizing: border-box;
    }
    .content {
      flex: 1 1 auto;
      min-width: 0;
      display: flex;
      flex-direction: column;
      justify-content: center;
    }
    .start,
    .end {
      display: flex;
      align-items: center;
      flex: 0 0 auto;
    }
    .start[hidden],
    .end[hidden] {
      display: none;
    }
    .headline {
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }
    .supporting {
      color: var(--secondary-text-color);
      font-size: var(--ha-font-size-s);
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
    }
    :host([wrap-headline]) .headline,
    :host([wrap-supporting-text]) .supporting {
      white-space: normal;
    }
  `;
__decorateClass([
  property15({ type: String })
], HaRowItem.prototype, "headline", 2);
__decorateClass([
  property15({ type: String, attribute: "supporting-text" })
], HaRowItem.prototype, "supportingText", 2);
__decorateClass([
  property15({ type: Boolean, reflect: true, attribute: "wrap-headline" })
], HaRowItem.prototype, "wrapHeadline", 2);
__decorateClass([
  property15({ type: Boolean, reflect: true, attribute: "wrap-supporting-text" })
], HaRowItem.prototype, "wrapSupportingText", 2);
__decorateClass([
  property15({ type: Boolean, reflect: true })
], HaRowItem.prototype, "disabled", 2);
__decorateClass([
  state4()
], HaRowItem.prototype, "_hasStart", 2);
__decorateClass([
  state4()
], HaRowItem.prototype, "_hasEnd", 2);
HaRowItem = __decorateClass([
  customElement14("ha-row-item")
], HaRowItem);

// src/components/item/ha-list-item-base.ts
var HaListItemBase = class extends HaRowItem {
  constructor() {
    super(...arguments);
    this.interactive = false;
    this.active = false;
    /** Host `role` attribute. Subclasses override. */
    this.defaultRole = "listitem";
  }
  connectedCallback() {
    super.connectedCallback();
    if (!this.hasAttribute("ha-list-item")) {
      this.setAttribute("ha-list-item", "");
    }
    if (!this.hasAttribute("role")) {
      this.setAttribute("role", this.defaultRole);
    }
    const detail = { item: this };
    fireEvent(this, "ha-list-item-register", detail);
    this._list = detail.list;
  }
  disconnectedCallback() {
    super.disconnectedCallback();
    if (this._list) {
      fireEvent(this._list, "ha-list-item-unregister", { item: this });
      this._list = void 0;
    }
  }
  updated(changed) {
    super.updated(changed);
    if (this._list && (changed.has("disabled") && changed.get("disabled") !== void 0 || changed.has("interactive") && changed.get("interactive") !== void 0)) {
      this._list.requestListItemsUpdate();
    }
  }
  /**
   * Activate the item (Enter/Space from the parent list). Default dispatches
   * a click on the host. Subclasses that wrap a native element (e.g. `<a>`)
   * override this to click the inner element so browser default actions
   * (like anchor navigation) fire.
   */
  activate() {
    this.click();
  }
};
HaListItemBase.styles = [
  HaRowItem.styles,
  css16`
      :host {
        --ha-list-item-focus-radius: var(--ha-border-radius-sm);
        --ha-list-item-focus-width: 2px;
        --ha-list-item-focus-width-start: var(--ha-space-2);
        --ha-list-item-focus-offset: -2px;
        --ha-list-item-focus-background: var(
          --ha-color-fill-neutral-quiet-hover
        );
      }
      :host(:focus) {
        outline: none;
      }
      .base {
        border-radius: var(--ha-list-item-focus-radius);
        outline: var(--ha-list-item-focus-width) solid transparent;
        outline-offset: var(--ha-list-item-focus-offset);
        transition:
          outline-color var(--ha-animation-duration-fast) ease-out,
          background-color var(--ha-animation-duration-fast) ease-out;
      }
      @keyframes ha-list-item-focus-in {
        from {
          outline-width: var(--ha-list-item-focus-width-start);
          outline-offset: calc(-1 * var(--ha-list-item-focus-width-start));
        }
        to {
          outline-width: var(--ha-list-item-focus-width);
          outline-offset: var(--ha-list-item-focus-offset);
        }
      }
      :host(:focus-visible) .base {
        outline-color: var(--ha-color-focus);
        background-color: var(--ha-list-item-focus-background);
        animation: ha-list-item-focus-in var(--ha-animation-duration-normal)
          ease-in;
      }
      :host([active]:not([disabled])) .base {
        background-color: var(
          --ha-list-item-active-background,
          var(--ha-list-item-focus-background)
        );
      }
    `
];
__decorateClass([
  property16({ type: Boolean, reflect: true })
], HaListItemBase.prototype, "interactive", 2);
__decorateClass([
  property16({ type: Boolean, reflect: true })
], HaListItemBase.prototype, "active", 2);
HaListItemBase = __decorateClass([
  customElement15("ha-list-item-base")
], HaListItemBase);

// src/components/item/ha-list-item-button.ts
var HaListItemButton = class extends HaListItemBase {
  constructor() {
    super(...arguments);
    this.interactive = true;
  }
  activate() {
    this._item?.click();
  }
  render() {
    return this._renderBase(this._renderContent());
  }
  _renderBase(content) {
    return html9`<div part="base" class="base" @click=${this._handleBaseClick}>
      ${this._renderStart()}${this._renderControl(content)}${keyed(
      `${this.href !== void 0}-${this.interactive}`,
      this._renderRipple()
    )}${this._renderEnd()}
    </div>`;
  }
  /** Renders the native `<a>` or `<button>` around the row content. */
  _renderControl(content) {
    if (this.href !== void 0) {
      return html9`<a
        part="control"
        class="control"
        id="item"
        href=${ifDefined3(this.disabled ? void 0 : this.href)}
        target=${ifDefined3(this.target)}
        rel=${ifDefined3(this.rel)}
        download=${ifDefined3(this.download)}
        tabindex="-1"
        aria-disabled=${this.disabled ? "true" : "false"}
      >
        ${content}
      </a>`;
    }
    return html9`<button
      part="control"
      class="control"
      id="item"
      type="button"
      ?disabled=${this.disabled}
      tabindex="-1"
    >
      ${content}
    </button>`;
  }
  _renderRipple() {
    return html9`<ha-ripple
      part="ripple"
      for="item"
      ?disabled=${this.disabled}
    ></ha-ripple>`;
  }
  // Raised slot content that is not a control, like a wrapper without
  // controls, still activates the row
  _handleBaseClick(ev) {
    const item = this._item;
    if (!item || this.disabled) {
      return;
    }
    const path = ev.composedPath();
    const baseIndex = path.indexOf(ev.currentTarget);
    for (const node of path.slice(0, baseIndex)) {
      if (node === item || isInteractiveElement(node)) {
        return;
      }
    }
    ev.stopPropagation();
    item.dispatchEvent(new MouseEvent("click", ev));
  }
};
HaListItemButton.styles = [
  HaListItemBase.styles,
  css17`
      :host {
        cursor: pointer;
        --ha-ripple-color: var(--primary-text-color);
        /* Smooth the hover when moving between controls in the row */
        --ha-ripple-hover-duration: var(--ha-animation-duration-fast);
      }
      :host([disabled]) {
        cursor: default;
      }
      .base {
        isolation: isolate;
      }
      .control {
        display: flex;
        align-items: center;
        align-self: stretch;
        flex: 1 1 auto;
        min-width: 0;
        margin: 0;
        padding: 0;
        border: none;
        background: transparent;
        color: inherit;
        font: inherit;
        text-align: inherit;
        text-decoration: none;
        appearance: none;
        cursor: inherit;
      }
      /* Stretch the hit area of the control over the whole row */
      .control::before {
        content: "";
        position: absolute;
        inset: 0;
        border-radius: var(--ha-list-item-focus-radius);
      }
      .control:focus-visible {
        outline: none;
      }
      .control:focus-visible::before {
        outline: var(--ha-list-item-focus-width) solid var(--ha-color-focus);
        outline-offset: var(--ha-list-item-focus-offset);
      }
      /*
       * Slotted content is painted above the hit area, so it can be clicked.
       * Icons, badges, text and empty dividers go below it, so clicks on
       * them reach the row.
       * Some icons are positioned, so they need a negative z-index.
       */
      ::slotted([slot="start"]),
      ::slotted([slot="end"]) {
        position: relative;
        z-index: 1;
      }
      ::slotted(
        :is(
          ha-svg-icon,
          ha-icon,
          ha-icon-next,
          ha-state-icon,
          ha-domain-icon,
          ha-floor-icon,
          ha-spinner,
          ha-progress-ring,
          ha-user-badge,
          ha-person-badge,
          ha-tree-indicator,
          ha-app-icon,
          state-badge,
          img,
          span,
          div:empty
        ):not([tabindex])
      ) {
        z-index: -1;
      }
    `
];
__decorateClass([
  property17({ type: String })
], HaListItemButton.prototype, "href", 2);
__decorateClass([
  property17({ type: String })
], HaListItemButton.prototype, "target", 2);
__decorateClass([
  property17({ type: String })
], HaListItemButton.prototype, "rel", 2);
__decorateClass([
  property17({ type: String })
], HaListItemButton.prototype, "download", 2);
__decorateClass([
  query3("#item")
], HaListItemButton.prototype, "_item", 2);
HaListItemButton = __decorateClass([
  customElement16("ha-list-item-button")
], HaListItemButton);

// src/components/list/ha-list-nav.ts
import { html as html11 } from "lit";
import { customElement as customElement18, property as property19 } from "lit/decorators.js";
import { ifDefined as ifDefined4 } from "lit/directives/if-defined.js";

// src/components/list/ha-list-base.ts
import { css as css19, html as html10, LitElement as LitElement9 } from "lit";
import { customElement as customElement17, property as property18 } from "lit/decorators.js";
import { tinykeys } from "tinykeys";

// src/common/dom/compare-node-order.ts
var composedAncestorPath = (node) => {
  const path = [];
  let cur = node;
  while (cur) {
    path.push(cur);
    const parent = cur.parentNode;
    if (parent instanceof ShadowRoot) {
      cur = parent.host;
    } else if (parent) {
      cur = parent;
    } else {
      const root = cur.getRootNode();
      cur = root instanceof ShadowRoot ? root.host : null;
    }
  }
  return path.reverse();
};
var compareNodeOrder = (a, b) => {
  if (a === b) {
    return 0;
  }
  const pa = composedAncestorPath(a);
  const pb = composedAncestorPath(b);
  let i = 0;
  while (i < pa.length && i < pb.length && pa[i] === pb[i]) {
    i++;
  }
  if (i === 0) {
    return 0;
  }
  if (i === pa.length) {
    return -1;
  }
  if (i === pb.length) {
    return 1;
  }
  return pa[i].compareDocumentPosition(pb[i]) & Node.DOCUMENT_POSITION_FOLLOWING ? -1 : 1;
};

// src/resources/styles.ts
import { css as css18 } from "lit";
var buttonLinkStyle = css18`
  button.link {
    background: none;
    color: inherit;
    border: none;
    padding: 0;
    font: inherit;
    text-align: left;
    text-decoration: underline;
    cursor: pointer;
    outline: none;
  }
`;
var haStyle = css18`
  :host {
    font-family: var(--ha-font-family-body);
    -webkit-font-smoothing: var(--ha-font-smoothing);
    -moz-osx-font-smoothing: var(--ha-moz-osx-font-smoothing);
    font-size: var(--ha-font-size-m);
    font-weight: var(--ha-font-weight-normal);
    line-height: var(--ha-line-height-normal);
  }

  app-header div[sticky] {
    height: 48px;
  }

  app-toolbar [main-title] {
    margin-left: 20px;
    margin-inline-start: 20px;
    margin-inline-end: initial;
  }

  .header {
    transition:
      box-shadow 200ms linear,
      width var(--ha-animation-duration-normal) ease,
      padding-left var(--ha-animation-duration-normal) ease,
      padding-right var(--ha-animation-duration-normal) ease;
  }

  @media (prefers-reduced-motion: reduce) {
    .header {
      transition: box-shadow 200ms linear;
    }
  }

  h1 {
    font-family: var(--ha-font-family-heading);
    -webkit-font-smoothing: var(--ha-font-smoothing);
    -moz-osx-font-smoothing: var(--ha-moz-osx-font-smoothing);
    font-size: var(--ha-font-size-2xl);
    font-weight: var(--ha-font-weight-normal);
    line-height: var(--ha-line-height-condensed);
  }

  h2 {
    font-family: var(--ha-font-family-body);
    -webkit-font-smoothing: var(--ha-font-smoothing);
    -moz-osx-font-smoothing: var(--ha-moz-osx-font-smoothing);
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
    font-size: var(--ha-font-size-xl);
    font-weight: var(--ha-font-weight-medium);
    line-height: var(--ha-line-height-normal);
  }

  h3 {
    font-family: var(--ha-font-family-body);
    -webkit-font-smoothing: var(--ha-font-smoothing);
    -moz-osx-font-smoothing: var(--ha-moz-osx-font-smoothing);
    font-size: var(--ha-font-size-l);
    font-weight: var(--ha-font-weight-normal);
    line-height: var(--ha-line-height-normal);
  }

  a {
    color: var(--primary-color);
  }

  .secondary {
    color: var(--secondary-text-color);
  }

  .error {
    color: var(--error-color);
  }

  .warning {
    color: var(--error-color);
  }

  ${buttonLinkStyle}

  .card-actions a {
    text-decoration: none;
  }

  .card-actions .warning {
    --mdc-theme-primary: var(--error-color);
  }

  .layout.horizontal,
  .layout.vertical {
    display: flex;
  }
  .layout.inline {
    display: inline-flex;
  }
  .layout.horizontal {
    flex-direction: row;
  }
  .layout.vertical {
    flex-direction: column;
  }
  .layout.wrap {
    flex-wrap: wrap;
  }
  .layout.no-wrap {
    flex-wrap: nowrap;
  }
  .layout.center,
  .layout.center-center {
    align-items: center;
  }
  .layout.bottom {
    align-items: flex-end;
  }
  .layout.center-justified,
  .layout.center-center {
    justify-content: center;
  }
  .flex {
    flex: 1;
    flex-basis: 0.000000001px;
  }
  .flex-auto {
    flex: 1 1 auto;
  }
  .flex-none {
    flex: none;
  }
  .layout.justified {
    justify-content: space-between;
  }
`;
var haStyleDialog = css18`
  ha-dialog,
  ha-adaptive-dialog {
    --mdc-dialog-min-width: 400px;
    --mdc-dialog-max-width: 600px;
    --mdc-dialog-max-width: min(600px, 95vw);
    --justify-action-buttons: space-between;
    --dialog-container-padding: var(--safe-area-inset-top, 0)
      var(--safe-area-inset-right, 0) var(--safe-area-inset-bottom, 0)
      var(--safe-area-inset-left, 0);
    --dialog-surface-padding: 0px;
  }

  ha-dialog .form,
  ha-adaptive-dialog .form {
    color: var(--primary-text-color);
  }

  a {
    color: var(--primary-color);
  }

  /* make dialog fullscreen on small screens */
  @media all and (max-width: 450px), all and (max-height: 500px) {
    ha-dialog,
    ha-adaptive-dialog {
      --mdc-dialog-min-width: 100vw;
      --mdc-dialog-max-width: 100vw;
      --mdc-dialog-min-height: 100vh;
      --mdc-dialog-min-height: 100svh;
      --mdc-dialog-max-height: 100vh;
      --mdc-dialog-max-height: 100svh;
      --dialog-container-padding: 0px;
      --dialog-surface-padding: var(--safe-area-inset-top, 0)
        var(--safe-area-inset-right, 0) var(--safe-area-inset-bottom, 0)
        var(--safe-area-inset-left, 0);
      --vertical-align-dialog: flex-end;
    }
    ha-dialog {
      --ha-dialog-border-radius: var(--ha-border-radius-square);
    }
  }
  .error {
    color: var(--error-color);
  }
`;
var haStyleDialogFixedTop = css18`
  ha-dialog,
  ha-adaptive-dialog {
    /* Pin dialog to top so it doesn't jump when content changes size */
    --vertical-align-dialog: flex-start;
    --dialog-surface-margin-top: var(--ha-space-10);
    --mdc-dialog-max-height: calc(
      100vh - var(--dialog-surface-margin-top) - var(--ha-space-2) - var(
          --safe-area-inset-y,
          0px
        )
    );
    --mdc-dialog-max-height: calc(
      100svh - var(--dialog-surface-margin-top) - var(--ha-space-2) - var(
          --safe-area-inset-y,
          0px
        )
    );
    --ha-dialog-max-height: calc(
      100vh - var(--dialog-surface-margin-top) - var(--ha-space-2) - var(
          --safe-area-inset-y,
          0px
        )
    );
    --ha-dialog-max-height: calc(
      100svh - var(--dialog-surface-margin-top) - var(--ha-space-2) - var(
          --safe-area-inset-y,
          0px
        )
    );
  }

  @media all and (max-width: 450px), all and (max-height: 500px) {
    ha-dialog,
    ha-adaptive-dialog {
      /* When in fullscreen, dialog should be attached to top */
      --dialog-surface-margin-top: 0px;
      --mdc-dialog-min-height: 100vh;
      --mdc-dialog-min-height: 100svh;
      --mdc-dialog-max-height: 100vh;
      --mdc-dialog-max-height: 100svh;
      --ha-dialog-max-height: 100vh;
      --ha-dialog-max-height: 100svh;
    }
  }
`;
var haStyleScrollbar = css18`
  .ha-scrollbar::-webkit-scrollbar {
    width: 0.4rem;
    height: 0.4rem;
  }

  .ha-scrollbar::-webkit-scrollbar-thumb {
    border-radius: var(--ha-border-radius-sm);
    background: var(--scrollbar-thumb-color);
  }

  .ha-scrollbar {
    overflow-y: auto;
    scrollbar-color: var(--scrollbar-thumb-color) transparent;
    scrollbar-width: thin;
  }
`;
var baseEntrypointStyles = css18`
  body {
    background-color: var(--primary-background-color);
    color: var(--primary-text-color);
    height: calc(100vh - 32px);
    width: 100vw;
  }
`;

// src/components/list/ha-list-base.ts
var HaListBase = class extends LitElement9 {
  constructor() {
    super(...arguments);
    this.wrapFocus = false;
    this.virtualFocus = false;
    this.ariaLabel = null;
    this.items = [];
    /** Host `role` attribute. Empty string means no role is set. */
    this.hostRole = "list";
    this.activeItemIndex = -1;
    this.firstFocusableIndex = -1;
    this.lastFocusableIndex = -1;
    this.hasFocusableItem = false;
    this._listItemsUpdatePending = false;
    this.onItemRegister = (ev) => {
      ev.stopPropagation();
      const item = ev.detail.item;
      ev.detail.list = this;
      if (this.items.includes(item)) {
        return;
      }
      const next = [...this.items, item];
      next.sort(compareNodeOrder);
      this.items = next;
      this.updateListItems();
    };
    this.onItemUnregister = (ev) => {
      ev.stopPropagation();
      const item = ev.detail.item;
      if (!this.items.includes(item)) {
        return;
      }
      this.items = this.items.filter((it) => it !== item);
      this.updateListItems();
      if (item === this._activeItem) {
        queueMicrotask(() => {
          if (this._activeItem === item && !this.items.includes(item)) {
            this._activeItem = void 0;
            this.updateListItems();
          }
        });
      }
    };
    this.onFocusIn = (ev) => {
      const path = ev.composedPath();
      for (let i = 0; i < this.items.length; i++) {
        if (path.includes(this.items[i])) {
          this._activeItem = this.items[i];
          if (i !== this.activeItemIndex) {
            this.activeItemIndex = i;
            this.applyActive(false);
          }
          return;
        }
      }
    };
    this._ignoreKeyEvent = (ev) => {
      if (this.virtualFocus) {
        return true;
      }
      if (ev.repeat && (ev.key === "Enter" || ev.key === " ")) {
        return true;
      }
      if (ev.isComposing) {
        return true;
      }
      if ((ev.key === "Enter" || ev.key === " ") && !ev.composedPath()[0].hasAttribute?.("ha-list-item")) {
        return true;
      }
      const target = ev.target;
      return !!target && target !== ev.currentTarget && target.matches("[contenteditable],input,select,textarea");
    };
    this._onForward = (ev) => {
      this.moveFocus(ev, this._targetIndex("next"));
    };
    this._onBack = (ev) => {
      this.moveFocus(ev, this._targetIndex("previous"));
    };
    this._onHome = (ev) => {
      this.moveFocus(ev, this._targetIndex("first"));
    };
    this._onEnd = (ev) => {
      this.moveFocus(ev, this._targetIndex("last"));
    };
    this._onPageDown = (ev) => {
      this.moveFocus(ev, this._targetIndex("next-page"));
    };
    this._onPageUp = (ev) => {
      this.moveFocus(ev, this._targetIndex("previous-page"));
    };
    this.onActivate = (ev) => {
      if (!this.isFocusable(this.activeItemIndex)) {
        return;
      }
      ev.preventDefault();
      const active = this.items[this.activeItemIndex];
      active.activate();
      fireEvent(this, "ha-list-activated", {
        index: this.activeItemIndex,
        item: active
      });
    };
  }
  connectedCallback() {
    super.connectedCallback();
    if (!this.hasAttribute("ha-list")) {
      this.setAttribute("ha-list", "");
    }
    if (!this.hasAttribute("role") && this.hostRole) {
      this.setAttribute("role", this.hostRole);
    }
    this._unbindKeys = tinykeys(
      this,
      {
        ArrowDown: this._onForward,
        ArrowUp: this._onBack,
        Home: this._onHome,
        End: this._onEnd,
        PageDown: this._onPageDown,
        PageUp: this._onPageUp,
        Enter: this.onActivate,
        Space: this.onActivate
      },
      { ignore: this._ignoreKeyEvent }
    );
    this.addEventListener("focusin", this.onFocusIn);
    this.addEventListener(
      "ha-list-item-register",
      this.onItemRegister
    );
    this.addEventListener(
      "ha-list-item-unregister",
      this.onItemUnregister
    );
  }
  disconnectedCallback() {
    super.disconnectedCallback();
    this._unbindKeys?.();
    this._unbindKeys = void 0;
    this.removeEventListener("focusin", this.onFocusIn);
    this.removeEventListener(
      "ha-list-item-register",
      this.onItemRegister
    );
    this.removeEventListener(
      "ha-list-item-unregister",
      this.onItemUnregister
    );
  }
  focus(options) {
    if (!this.itemCount) {
      super.focus(options);
      return;
    }
    this.focusItemAtIndex(this.activeItemIndex >= 0 ? this.activeItemIndex : 0);
  }
  focusItemAtIndex(index) {
    if (index < 0) {
      return;
    }
    this.setActiveItemIndex(index, true);
  }
  getActiveItemIndex() {
    return this.activeItemIndex;
  }
  /**
   * Move the active row, skipping rows that are not interactive or disabled.
   * With `virtual-focus`, the row is marked `active` and scrolled into view;
   * otherwise it is focused.
   */
  moveActiveItem(target) {
    if (!this.hasFocusableItem) {
      return;
    }
    this.moveActiveTo(this._targetIndex(target));
  }
  /** Clear the active row, so no row is marked `active`. */
  clearActiveItem() {
    this.activeItemIndex = -1;
    this._activeItem = void 0;
    this.applyActive(false);
  }
  setActiveItemIndex(index, focusItem = false) {
    if (!this.hasFocusableItem) {
      this.activeItemIndex = -1;
      return;
    }
    this.activeItemIndex = Math.max(0, Math.min(this.itemCount - 1, index));
    if (!this.isFocusable(this.activeItemIndex)) {
      this.activeItemIndex = this.firstFocusableIndex;
    }
    this._activeItem = this.items[this.activeItemIndex];
    this.applyActive(focusItem);
  }
  /**
   * Run `updateListItems()` once after the current task, so rows that change
   * their focusability together cause a single update.
   */
  requestListItemsUpdate() {
    if (this._listItemsUpdatePending) {
      return;
    }
    this._listItemsUpdatePending = true;
    queueMicrotask(() => {
      this._listItemsUpdatePending = false;
      this.updateListItems();
    });
  }
  /**
   * Hook called whenever the items array has changed. Subclasses can override
   * to layer in extra bookkeeping (e.g. selection state sync).
   */
  updateListItems() {
    this.recomputeFocusableIndexes();
    const activeIndex = this._activeItem ? this.items.indexOf(this._activeItem) : -1;
    if (activeIndex !== -1) {
      this.activeItemIndex = activeIndex;
    }
    if (this.virtualFocus) {
      if (this.activeItemIndex >= this.itemCount || !this.isFocusable(this.activeItemIndex)) {
        this.activeItemIndex = -1;
      }
    } else if (!this.isFocusable(this.activeItemIndex)) {
      this.activeItemIndex = this.firstFocusableIndex;
      if (activeIndex !== -1) {
        this._activeItem = this.items[this.activeItemIndex];
      }
    }
    if (!this._activeItem) {
      this._activeItem = this.items[this.activeItemIndex];
    }
    this.applyActive(false);
  }
  recomputeFocusableIndexes() {
    let first = -1;
    let last = -1;
    for (let i = 0; i < this.itemCount; i++) {
      if (this.isFocusable(i)) {
        if (first === -1) {
          first = i;
        }
        last = i;
      }
    }
    this.firstFocusableIndex = first;
    this.lastFocusableIndex = last;
    this.hasFocusableItem = first !== -1;
  }
  render() {
    return html10`<div part="base" class="base ha-scrollbar">
      <slot></slot>
    </div>`;
  }
  isFocusable(index) {
    const item = this.items[index];
    return !!item && item.interactive && !item.disabled;
  }
  /**
   * Apply the active row. With `virtual-focus`, `focusItem` scrolls the active
   * row into view instead of focusing it.
   */
  applyActive(focusItem) {
    if (this.virtualFocus) {
      this.items.forEach((item, i) => {
        item.removeAttribute("tabindex");
        item.active = i === this.activeItemIndex;
      });
      if (focusItem && this.activeItemIndex >= 0) {
        this.items[this.activeItemIndex]?.scrollIntoView({ block: "nearest" });
      }
      return;
    }
    this.items.forEach((item, i) => {
      if (!item.interactive || item.disabled) {
        item.removeAttribute("tabindex");
        return;
      }
      item.tabIndex = i === this.activeItemIndex ? 0 : -1;
    });
    if (focusItem && this.activeItemIndex >= 0) {
      this.items[this.activeItemIndex]?.focus();
    }
  }
  _targetIndex(target) {
    switch (target) {
      case "next":
        return this._stepIndex(this.activeItemIndex, 1);
      case "previous":
        return this._stepIndex(this.activeItemIndex, -1);
      case "first":
        return this.firstFocusableIndex;
      case "last":
        return this.lastFocusableIndex;
      case "next-page":
        return this._stepIndex(this.activeItemIndex, 1, this.getPageSize());
      case "previous-page":
        return this._stepIndex(this.activeItemIndex, -1, this.getPageSize());
    }
    return -1;
  }
  /**
   * Number of items to jump for PageUp/PageDown. Defaults to 10 (per WAI-ARIA
   * Authoring Practices: "moves focus a manageable number of nodes,
   * typically 10"). Subclasses with a known viewport (e.g. virtualized lists)
   * can override to use the visible page size.
   */
  getPageSize() {
    return 10;
  }
  moveFocus(ev, next) {
    if (!this.hasFocusableItem) {
      return;
    }
    ev.preventDefault();
    this.moveActiveTo(next);
  }
  /** Make `next` the active row and focus it (or reveal it with `virtual-focus`). */
  moveActiveTo(next) {
    if (next < 0 || next === this.activeItemIndex) {
      return;
    }
    this.activeItemIndex = next;
    this._activeItem = this.items[next];
    this.applyActive(true);
  }
  get itemCount() {
    return this.items.length;
  }
  /**
   * Step from `from` by `delta`, skipping non-interactive and disabled items.
   * Pass `count` > 1 to advance by multiple focusable items (PageUp/Down).
   * Returns the last focusable index reached, or `from` when none is.
   */
  _stepIndex(from, delta, count = 1) {
    const n = this.itemCount;
    if (!n || !this.hasFocusableItem) {
      return from;
    }
    let last = from;
    let i = from;
    let landed = 0;
    for (let step = 0; step < n && landed < count; step++) {
      i += delta;
      if (i < 0 || i >= n) {
        if (!this.wrapFocus) {
          return last;
        }
        i = (i + n) % n;
      }
      if (this.isFocusable(i)) {
        last = i;
        landed++;
      }
    }
    return last;
  }
};
HaListBase.styles = [
  haStyleScrollbar,
  css19`
      :host {
        display: block;
      }
      .base {
        display: flex;
        flex-direction: column;
        gap: var(--ha-list-gap, 0);
        padding: var(--ha-list-padding, 0);
        margin: 0;
        list-style: none;
        overflow-x: hidden;
      }
    `
];
__decorateClass([
  property18({ type: Boolean, attribute: "wrap-focus" })
], HaListBase.prototype, "wrapFocus", 2);
__decorateClass([
  property18({ type: Boolean, attribute: "virtual-focus" })
], HaListBase.prototype, "virtualFocus", 2);
__decorateClass([
  property18({ type: String, attribute: "aria-label", reflect: true })
], HaListBase.prototype, "ariaLabel", 2);
HaListBase = __decorateClass([
  customElement17("ha-list-base")
], HaListBase);

// src/components/list/ha-list-nav.ts
var HaListNav = class extends HaListBase {
  constructor() {
    super(...arguments);
    // No host role — the inner <nav> carries the landmark semantics, and the
    // inner <div role="list"> preserves the list semantics for screen readers.
    this.hostRole = "";
    this.ariaLabel = null;
  }
  render() {
    return html11`<nav
      part="nav"
      aria-label=${ifDefined4(this.ariaLabel ?? void 0)}
    >
      <div part="base" class="base ha-scrollbar" role="list">
        <slot></slot>
      </div>
    </nav>`;
  }
};
__decorateClass([
  property19({ type: String, attribute: "aria-label", reflect: false })
], HaListNav.prototype, "ariaLabel", 2);
HaListNav = __decorateClass([
  customElement18("ha-list-nav")
], HaListNav);

// src/components/ha-select.ts
import { css as css23, html as html15, LitElement as LitElement12, nothing as nothing9 } from "lit";
import { customElement as customElement22, property as property23, query as query5, state as state6 } from "lit/decorators.js";
import { ifDefined as ifDefined6 } from "lit/directives/if-defined.js";
import memoizeOne2 from "memoize-one";

// src/components/ha-input-helper-text.ts
import { css as css20, html as html12, LitElement as LitElement10 } from "lit";
import { customElement as customElement19 } from "lit/decorators.js";
var InputHelperText = class extends LitElement10 {
  render() {
    return html12`<slot></slot>`;
  }
};
InputHelperText.styles = css20`
    :host {
      display: block;
      color: var(--mdc-text-field-label-ink-color, rgba(0, 0, 0, 0.6));
      font-size: var(--ha-font-size-s);
      padding-left: 16px;
      padding-right: 16px;
      padding-inline-start: 16px;
      padding-inline-end: 16px;
      letter-spacing: 0.0333333333em;
      line-height: normal;
    }
  `;
InputHelperText = __decorateClass([
  customElement19("ha-input-helper-text")
], InputHelperText);

// src/components/ha-picker-field.ts
import { mdiClose as mdiClose2, mdiMenuDown } from "@mdi/js";
import {
  css as css22,
  html as html14,
  LitElement as LitElement11,
  nothing as nothing8
} from "lit";
import { customElement as customElement21, property as property22, query as query4, state as state5 } from "lit/decorators.js";
import { classMap as classMap4 } from "lit/directives/class-map.js";
import { ifDefined as ifDefined5 } from "lit/directives/if-defined.js";

// src/mixins/picker-mixin.ts
import { property as property20 } from "lit/decorators.js";
var PickerMixin = (superClass) => {
  class PickerFieldClass extends superClass {
    constructor() {
      super(...arguments);
      this.disabled = false;
      this.required = false;
      this.unknown = false;
      this.hideClearIcon = false;
    }
  }
  __decorateClass([
    property20({ type: Boolean })
  ], PickerFieldClass.prototype, "disabled", 2);
  __decorateClass([
    property20({ type: Boolean })
  ], PickerFieldClass.prototype, "required", 2);
  __decorateClass([
    property20()
  ], PickerFieldClass.prototype, "icon", 2);
  __decorateClass([
    property20()
  ], PickerFieldClass.prototype, "image", 2);
  __decorateClass([
    property20()
  ], PickerFieldClass.prototype, "label", 2);
  __decorateClass([
    property20()
  ], PickerFieldClass.prototype, "placeholder", 2);
  __decorateClass([
    property20()
  ], PickerFieldClass.prototype, "helper", 2);
  __decorateClass([
    property20()
  ], PickerFieldClass.prototype, "value", 2);
  __decorateClass([
    property20({ type: Boolean, reflect: true })
  ], PickerFieldClass.prototype, "unknown", 2);
  __decorateClass([
    property20({ attribute: "unknown-item-text" })
  ], PickerFieldClass.prototype, "unknownItemText", 2);
  __decorateClass([
    property20({ attribute: "hide-clear-icon", type: Boolean })
  ], PickerFieldClass.prototype, "hideClearIcon", 2);
  __decorateClass([
    property20({ attribute: false })
  ], PickerFieldClass.prototype, "valueRenderer", 2);
  return PickerFieldClass;
};

// src/components/ha-combo-box-item.ts
import { HasSlotController as HasSlotController4 } from "@home-assistant/webawesome/dist/internal/slot.js";
import { css as css21, html as html13, nothing as nothing7 } from "lit";
import { customElement as customElement20, property as property21 } from "lit/decorators.js";
import { classMap as classMap3 } from "lit/directives/class-map.js";
var HaComboBoxItem = class extends HaRowItem {
  constructor() {
    super(...arguments);
    this.borderTop = false;
    this.multiline = false;
    this._textSlots = new HasSlotController4(
      this,
      "[default]",
      "overline",
      "headline",
      "supporting-text"
    );
  }
  _isTwoLine() {
    const lines = [
      this._textSlots.test("overline"),
      this._textSlots.test("[default]"),
      this._textSlots.test("headline") || this.headline !== void 0,
      this._textSlots.test("supporting-text") || this.supportingText !== void 0
    ].filter(Boolean).length;
    return lines > 1;
  }
  _renderBase(inner) {
    return html13`<div
      part="base"
      class=${classMap3({ base: true, "two-line": this._isTwoLine() })}
    >
      ${inner}
    </div>`;
  }
  _renderInner() {
    return html13`
      ${this._renderStart()}
      <div part="content" class="content">
        <slot name="overline"></slot>
        <slot class="default"></slot>
        <slot name="headline">${this.headline ?? nothing7}</slot>
        <slot name="supporting-text">${this.supportingText ?? nothing7}</slot>
      </div>
      <div class="trailing">
        <slot name="trailing-supporting-text"></slot>
      </div>
      ${this._renderEnd()}
    `;
  }
};
HaComboBoxItem.styles = [
  HaRowItem.styles,
  css21`
      :host {
        --ha-icon-display: block;
      }
      /* Disabled rows fade out instead of switching to the disabled color. */
      :host([disabled]) {
        color: var(--primary-text-color);
      }
      .base {
        gap: var(--ha-combo-box-item-gap, var(--ha-space-4));
        padding-block: var(
          --ha-combo-box-item-padding-block,
          var(--ha-space-3)
        );
        padding-inline-start: var(
          --ha-combo-box-item-padding-inline-start,
          var(--ha-space-4)
        );
        padding-inline-end: var(
          --ha-combo-box-item-padding-inline-end,
          var(--ha-space-4)
        );
        min-height: var(--ha-combo-box-item-min-height, 48px);
        border-radius: inherit;
        overflow: hidden;
      }
      .base.two-line {
        min-height: var(--ha-combo-box-item-two-line-min-height, 64px);
      }
      :host([border-top]) .base {
        border-top: 1px solid var(--divider-color);
      }
      :host([disabled]) .base {
        opacity: var(--ha-combo-box-item-disabled-opacity, 0.3);
      }
      .start,
      .end {
        gap: inherit;
      }
      .start {
        color: var(
          --ha-combo-box-item-start-color,
          var(--secondary-text-color)
        );
        --state-icon-color: var(--secondary-text-color);
      }
      .end {
        color: var(--ha-combo-box-item-end-color, var(--secondary-text-color));
      }
      .start ::slotted(*),
      .end ::slotted(*) {
        fill: currentColor;
      }
      /* Slotted trailing content lays out as items of the row itself. */
      .trailing {
        display: contents;
        color: var(--secondary-text-color);
        font-size: var(--ha-font-size-xs);
        font-weight: var(--ha-font-weight-medium);
        line-height: var(--ha-line-height-normal);
      }
      .content {
        overflow: hidden;
      }
      .content ::slotted(*) {
        overflow: hidden;
        text-overflow: ellipsis;
      }
      slot[name="overline"] {
        /* mimicing a floating label of mdc-select */
        line-height: 1.15rem;
        font-size: 0.75rem;
        font-weight: 400;
        color: var(--mdc-select-label-ink-color, rgba(0, 0, 0, 0.6));
      }
      slot.default,
      slot[name="headline"] {
        color: var(
          --ha-combo-box-item-headline-color,
          var(--primary-text-color)
        );
        font-weight: var(
          --ha-combo-box-item-headline-font-weight,
          var(--ha-font-weight-normal)
        );
        line-height: var(--ha-line-height-normal);
        font-size: var(--ha-font-size-m);
        white-space: nowrap;
      }
      slot.default {
        display: block;
        overflow: hidden;
        text-overflow: ellipsis;
      }
      slot[name="supporting-text"] {
        color: var(--secondary-text-color);
        line-height: var(--ha-line-height-normal);
        font-size: var(--ha-font-size-s);
        white-space: nowrap;
      }
      :host([multiline]) slot.default,
      :host([multiline]) slot[name="headline"],
      :host([multiline]) slot[name="supporting-text"] {
        white-space: normal;
      }
      ::slotted(state-badge),
      ::slotted(img),
      ::slotted(ha-app-icon) {
        width: 32px;
        height: 32px;
      }
      ::slotted(ha-app-icon.colored) {
        width: 24px;
        height: 24px;
        padding: var(--ha-space-1);
        border-radius: var(--ha-border-radius-circle);
        background-color: var(--app-icon-background-color);
        color: var(--white-color);
      }
      ::slotted(.code) {
        font-family: var(--ha-font-family-code);
        font-size: var(--ha-font-size-xs);
      }
      ::slotted(.domain) {
        font-size: var(--ha-font-size-s);
        font-weight: var(--ha-font-weight-normal);
        line-height: var(--ha-line-height-normal);
        align-self: flex-end;
        max-width: 30%;
        text-overflow: ellipsis;
        overflow: hidden;
        white-space: nowrap;
      }
    `
];
__decorateClass([
  property21({ type: Boolean, reflect: true, attribute: "border-top" })
], HaComboBoxItem.prototype, "borderTop", 2);
__decorateClass([
  property21({ type: Boolean, reflect: true })
], HaComboBoxItem.prototype, "multiline", 2);
HaComboBoxItem = __decorateClass([
  customElement20("ha-combo-box-item")
], HaComboBoxItem);

// src/components/ha-picker-field.ts
var HaPickerField = class extends PickerMixin(LitElement11) {
  constructor() {
    super(...arguments);
    this.invalid = false;
    this.ariaLabel = null;
  }
  async focus() {
    await this.updateComplete;
    this._trigger?.focus();
  }
  render() {
    const hasValue = !!this.value;
    const showClearIcon = !!this.value && !this.required && !this.disabled && !this.hideClearIcon;
    const placeholderText = this.placeholder ?? this.label;
    const overlineLabel = this.label && hasValue ? html14`<span slot="overline"
            >${this.label}${this.required ? " *" : ""}</span
          >` : nothing8;
    const labelShown = !!this.label && (hasValue || !this.placeholder);
    const hiddenLabel = labelShown ? void 0 : this.ariaLabel || this.label;
    const headlineContent = hasValue ? this.valueRenderer ? this.valueRenderer(this.value ?? "") : html14`<span slot="headline">${this.value}</span>` : placeholderText ? html14`<span slot="headline" class="placeholder">
            ${placeholderText}${this.required ? " *" : ""}
          </span>` : nothing8;
    return html14`
      <div class=${classMap4({ field: true, disabled: this.disabled })}>
        <ha-ripple .disabled=${this.disabled}></ha-ripple>
        ${hiddenLabel ? html14`<span id="hidden-label" hidden>${hiddenLabel}</span>` : nothing8}
        <button
          id="trigger"
          class="trigger"
          type="button"
          aria-labelledby=${ifDefined5(
      hiddenLabel ? "hidden-label trigger" : void 0
    )}
          ?disabled=${this.disabled}
        >
          <ha-combo-box-item .disabled=${this.disabled}>
            ${this.image ? html14`<img
                    alt=${this.label ?? ""}
                    slot="start"
                    .src=${this.image}
                    crossorigin="anonymous"
                    referrerpolicy="no-referrer"
                  />` : this.icon ? html14`<ha-icon slot="start" .icon=${this.icon}></ha-icon>` : html14`<slot name="start" slot="start"></slot>`}
            ${overlineLabel}${headlineContent}
            ${this.unknown ? html14`<div slot="supporting-text" class="unknown">
                    ${this.unknownItemText || this._i18n?.localize(
      "ui.components.combo-box.unknown_item"
    )}
                  </div>` : nothing8}
          </ha-combo-box-item>
        </button>
        ${showClearIcon ? html14`
                <ha-icon-button
                  class="clear"
                  .label=${this._i18n?.localize("ui.common.clear")}
                  @click=${this._clear}
                  .path=${mdiClose2}
                ></ha-icon-button>
              ` : nothing8}
        <ha-svg-icon class="arrow" .path=${mdiMenuDown}></ha-svg-icon>
      </div>
    `;
  }
  _clear(e) {
    e.stopPropagation();
    fireEvent(this, "clear");
  }
  static get styles() {
    return [
      css22`
        .field {
          position: relative;
          display: flex;
          align-items: center;
          gap: var(--ha-space-2);
          padding-inline-end: var(--ha-space-2);
          box-sizing: border-box;
          background-color: var(--ha-color-form-background);
          border-radius: var(--ha-border-radius-sm);
          border-end-end-radius: 0;
          border-end-start-radius: 0;
          cursor: pointer;
          --ha-ripple-color: var(--primary-text-color);
        }

        .field.disabled {
          background-color: var(--ha-color-form-background-disabled);
          opacity: 0.5;
          cursor: not-allowed;
        }

        .trigger {
          display: flex;
          flex: 1;
          min-width: 0;
          align-self: stretch;
          margin: 0;
          padding: 0;
          border: none;
          background: none;
          color: inherit;
          font: inherit;
          text-align: start;
          cursor: inherit;
          -webkit-tap-highlight-color: transparent;
        }

        /* The bottom line shows focus instead */
        .trigger:focus-visible {
          outline: none;
        }

        ha-combo-box-item {
          flex: 1;
          min-width: 0;
          --ha-combo-box-item-min-height: 56px;
          --ha-combo-box-item-two-line-min-height: 56px;
          --ha-combo-box-item-padding-block: 0px;
          --ha-combo-box-item-padding-inline-start: var(--ha-space-4);
          --ha-combo-box-item-padding-inline-end: 0px;
          --ha-combo-box-item-gap: var(--ha-space-2);
          --ha-combo-box-item-disabled-opacity: 0.5;
        }

        .field:after {
          display: block;
          content: "";
          position: absolute;
          pointer-events: none;
          bottom: 0;
          left: 0;
          right: 0;
          height: 1px;
          width: 100%;
          background-color: var(--ha-color-border-neutral-loud);
          transform:
            height 180ms ease-in-out,
            background-color 180ms ease-in-out;
        }

        .field:focus-within:after {
          height: 2px;
          background-color: var(--mdc-theme-primary);
        }

        :host([unknown]) .field {
          background-color: var(--ha-color-fill-warning-quiet-resting);
        }

        :host([invalid]) .field:after {
          height: 2px;
          background-color: var(--mdc-theme-error, var(--error-color, #b00020));
        }

        .clear {
          margin: 0 -8px;
          color: var(--secondary-text-color);
          --ha-icon-button-size: 32px;
          --ha-icon-button-padding-inline: var(--ha-space-1);
        }
        .arrow {
          --mdc-icon-size: 20px;
          width: 32px;
          flex: none;
          color: var(--secondary-text-color);
        }

        .placeholder {
          color: var(--secondary-text-color);
        }

        :host([invalid]) .placeholder {
          color: var(--mdc-theme-error, var(--error-color, #b00020));
        }

        .unknown {
          color: var(--ha-color-on-warning-normal);
        }
      `
    ];
  }
};
__decorateClass([
  property22({ type: Boolean, reflect: true })
], HaPickerField.prototype, "invalid", 2);
__decorateClass([
  property22({ type: String, attribute: "aria-label" })
], HaPickerField.prototype, "ariaLabel", 2);
__decorateClass([
  query4("#trigger", true)
], HaPickerField.prototype, "_trigger", 2);
__decorateClass([
  state5()
], HaPickerField.prototype, "_i18n", 2);
HaPickerField = __decorateClass([
  customElement21("ha-picker-field")
], HaPickerField);

// src/components/ha-select.ts
var HaSelect = class extends LitElement12 {
  constructor() {
    super(...arguments);
    this.clearable = false;
    this.required = false;
    this.disabled = false;
    this._opened = false;
    this._getValueLabel = memoizeOne2(
      (options, value) => {
        const valueStr = value !== void 0 ? String(value) : void 0;
        if (!options || !valueStr) {
          return valueStr;
        }
        for (const option of options) {
          const simpleOption = ["string", "number"].includes(typeof option);
          if (simpleOption && option === valueStr || !simpleOption && String(option.value) === valueStr) {
            return simpleOption ? option : option.label || option.value;
          }
        }
        return valueStr;
      }
    );
  }
  render() {
    if (this.disabled) {
      return html15`${this._renderField()}${this._renderHelper()}`;
    }
    return html15`
      <ha-dropdown
        placement="bottom"
        @wa-select=${this._handleSelect}
        @wa-show=${this._handleShow}
        @wa-hide=${this._handleHide}
      >
        ${this._renderField()}
        ${this.options ? this.options.map((option) => {
      const simpleOption = ["string", "number"].includes(
        typeof option
      );
      return html15`
                  <ha-dropdown-item
                    .value=${simpleOption ? option : option.value}
                    .disabled=${simpleOption ? false : option.disabled ?? false}
                    .selected=${this.value === (simpleOption ? option : option.value)}
                  >
                    ${option.iconPath ? html15`<ha-svg-icon
                            slot="icon"
                            .path=${option.iconPath}
                          ></ha-svg-icon>` : nothing9}
                    <div class="content">
                      ${simpleOption ? option : option.label || option.value}
                      ${option.secondary ? html15`<div class="secondary">
                              ${option.secondary}
                            </div>` : nothing9}
                    </div>
                  </ha-dropdown-item>
                `;
    }) : html15`<slot></slot>`}
      </ha-dropdown>
      ${this._renderHelper()}
    `;
  }
  _renderField() {
    const valueLabel = this._getValueLabel(this.options, this.value);
    return html15`
      <ha-picker-field
        slot="trigger"
        type="button"
        class=${this._opened ? "opened" : ""}
        compact
        aria-label=${ifDefined6(this.ariaLabel || this.label)}
        @clear=${this._clearValue}
        .label=${this.label}
        .value=${valueLabel}
        .required=${this.required}
        .disabled=${this.disabled}
        .hideClearIcon=${!this.clearable || this.required || this.disabled || !String(this.value)}
      >
      </ha-picker-field>
    `;
  }
  _renderHelper() {
    return this.helper ? html15`<ha-input-helper-text>${this.helper}</ha-input-helper-text>` : nothing9;
  }
  _handleSelect(ev) {
    ev.stopPropagation();
    const value = ev.detail.item.value;
    if (value === this.value) {
      return;
    }
    fireEvent(this, "selected", { value });
  }
  _clearValue() {
    if (this.disabled || !this.value) {
      return;
    }
    fireEvent(this, "selected", { value: void 0 });
  }
  _handleShow() {
    this.style.setProperty(
      "--select-menu-width",
      `${this._triggerField.offsetWidth}px`
    );
    this._opened = true;
  }
  _handleHide() {
    this._opened = false;
  }
};
HaSelect.styles = css23`
    :host {
      position: relative;
    }
    ha-picker-field.opened {
      --mdc-text-field-idle-line-color: var(--primary-color);
    }
    ha-dropdown-item .content {
      display: flex;
      gap: var(--ha-space-1);
      flex-direction: column;
    }

    ha-dropdown-item .secondary {
      font-size: var(--ha-font-size-s);
      color: var(--ha-color-text-secondary);
    }

    ha-dropdown::part(menu) {
      min-width: var(--select-menu-width);
    }

    ha-input-helper-text {
      display: block;
      margin: var(--ha-space-2) 0 0;
    }
  `;
__decorateClass([
  property23({ type: Boolean })
], HaSelect.prototype, "clearable", 2);
__decorateClass([
  property23({ attribute: false })
], HaSelect.prototype, "options", 2);
__decorateClass([
  property23()
], HaSelect.prototype, "label", 2);
__decorateClass([
  property23()
], HaSelect.prototype, "helper", 2);
__decorateClass([
  property23()
], HaSelect.prototype, "value", 2);
__decorateClass([
  property23({ type: Boolean })
], HaSelect.prototype, "required", 2);
__decorateClass([
  property23({ type: Boolean })
], HaSelect.prototype, "disabled", 2);
__decorateClass([
  state6()
], HaSelect.prototype, "_opened", 2);
__decorateClass([
  query5("ha-picker-field")
], HaSelect.prototype, "_triggerField", 2);
HaSelect = __decorateClass([
  customElement22("ha-select")
], HaSelect);

// src/components/ha-alert.ts
import {
  mdiAlertCircleOutline,
  mdiAlertOutline,
  mdiCheckboxMarkedCircleOutline,
  mdiClose as mdiClose3,
  mdiInformationOutline
} from "@mdi/js";
import { css as css24, html as html16, LitElement as LitElement13, nothing as nothing10 } from "lit";
import { customElement as customElement23, property as property24, state as state7 } from "lit/decorators.js";
import { classMap as classMap5 } from "lit/directives/class-map.js";

// src/common/util/estimate-direction.ts
var rtlRange = "\u0591-\u07FF\uFB1D-\uFDFD\uFE70-\uFEFC";
var ltrRange = "A-Za-z\xC0-\xD6\xD8-\xF6\xF8-\u02B8\u0300-\u0590\u0800-\u1FFF\u200E\u2C00-\uFB1C\uFE00-\uFE6F\uFEFD-\uFFFF";
var rtl = new RegExp(`^[^${ltrRange}]*[${rtlRange}]`);
var ltr = new RegExp(`^[^${rtlRange}]*[${ltrRange}]`);
function estimateDirection(value) {
  const source = String(value || "");
  return rtl.test(source) ? "rtl" : ltr.test(source) ? "ltr" : "neutral";
}

// src/components/ha-alert.ts
var ALERT_ICONS = {
  info: mdiInformationOutline,
  warning: mdiAlertOutline,
  error: mdiAlertCircleOutline,
  success: mdiCheckboxMarkedCircleOutline
};
var HaAlert = class extends LitElement13 {
  constructor() {
    super(...arguments);
    this.title = "";
    this.alertType = "info";
    this.dismissable = false;
    this.narrow = false;
  }
  render() {
    return html16`
      <div
        class="issue-type ${classMap5({
      [this.alertType]: true,
      ltr: estimateDirection(this.title) !== "rtl"
    })}"
        role="alert"
      >
        <div class="icon ${this.title ? "" : "no-title"}">
          <slot name="icon">
            <ha-svg-icon .path=${ALERT_ICONS[this.alertType]}></ha-svg-icon>
          </slot>
        </div>
        <div class=${classMap5({ content: true, narrow: this.narrow })}>
          <div class="main-content">
            ${this.title ? html16`<div class="title">${this.title}</div>` : nothing10}
            <slot></slot>
          </div>
          <div class="action">
            <slot name="action">
              ${this.dismissable ? html16`<ha-icon-button
                      @click=${this._dismissClicked}
                      .label=${this._localize?.("ui.common.dismiss_alert")}
                      .path=${mdiClose3}
                    ></ha-icon-button>` : nothing10}
            </slot>
          </div>
        </div>
      </div>
    `;
  }
  _dismissClicked() {
    fireEvent(this, "alert-dismissed-clicked");
  }
};
HaAlert.styles = css24`
    .issue-type {
      position: relative;
      padding: var(--ha-alert-padding, 8px);
      display: flex;
    }
    .icon {
      height: var(--ha-alert-icon-size, 24px);
      width: var(--ha-alert-icon-size, 24px);
    }
    .issue-type::after {
      position: absolute;
      top: 0;
      right: 0;
      bottom: 0;
      left: 0;
      opacity: 0.12;
      pointer-events: none;
      content: "";
      border-radius: var(--ha-border-radius-sm);
    }
    .icon.no-title {
      align-self: center;
    }
    .content {
      display: flex;
      justify-content: space-between;
      align-items: center;
      width: 100%;
      text-align: var(--float-start);
    }
    .content.narrow {
      flex-direction: column;
      align-items: flex-end;
    }
    .action {
      z-index: 1;
      width: min-content;
      --mdc-theme-primary: var(--primary-text-color);
    }
    .main-content {
      overflow-wrap: anywhere;
      word-break: break-word;
      line-height: normal;
      margin-left: 8px;
      margin-right: 0;
      margin-inline-start: 8px;
      margin-inline-end: 8px;
    }
    .title {
      margin-top: 2px;
      font-weight: var(--ha-font-weight-bold);
    }
    .action ha-icon-button {
      --mdc-theme-primary: var(--primary-text-color);
      --ha-icon-button-size: 36px;
    }
    .issue-type.info > .icon {
      color: var(--info-color);
    }
    .issue-type.info::after {
      background-color: var(--info-color);
    }

    .issue-type.warning > .icon {
      color: var(--warning-color);
    }
    .issue-type.warning::after {
      background-color: var(--warning-color);
    }

    .issue-type.error > .icon {
      color: var(--error-color);
    }
    .issue-type.error::after {
      background-color: var(--error-color);
    }

    .issue-type.success > .icon {
      color: var(--success-color);
    }
    .issue-type.success::after {
      background-color: var(--success-color);
    }
    :host ::slotted(ul) {
      margin: 0;
      padding-inline-start: 20px;
    }
    .ltr {
      direction: ltr;
    }
  `;
__decorateClass([
  property24()
], HaAlert.prototype, "title", 2);
__decorateClass([
  property24({ attribute: "alert-type" })
], HaAlert.prototype, "alertType", 2);
__decorateClass([
  property24({ type: Boolean })
], HaAlert.prototype, "dismissable", 2);
__decorateClass([
  state7()
], HaAlert.prototype, "_localize", 2);
__decorateClass([
  property24({ type: Boolean })
], HaAlert.prototype, "narrow", 2);
HaAlert = __decorateClass([
  customElement23("ha-alert")
], HaAlert);

// src/components/ha-expansion-panel.ts
import { mdiChevronDown } from "@mdi/js";
import { css as css25, html as html17, LitElement as LitElement14, nothing as nothing11 } from "lit";
import { customElement as customElement24, property as property25, query as query6, state as state8 } from "lit/decorators.js";
import { classMap as classMap6 } from "lit/directives/class-map.js";

// src/common/util/render-status.ts
var afterNextRender = (cb) => {
  requestAnimationFrame(() => setTimeout(cb, 0));
};
var nextRender = () => new Promise((resolve) => {
  afterNextRender(resolve);
});

// src/components/ha-expansion-panel.ts
var HaExpansionPanel = class extends LitElement14 {
  constructor() {
    super(...arguments);
    this.expanded = false;
    this.outlined = false;
    this.leftChevron = false;
    this.noCollapse = false;
    this._showContent = this.expanded;
  }
  render() {
    const chevronIcon = this.noCollapse ? nothing11 : html17`
          <ha-svg-icon
            .path=${mdiChevronDown}
            class="summary-icon ${classMap6({ expanded: this.expanded })}"
          ></ha-svg-icon>
        `;
    return html17`
      <div class="top ${classMap6({ expanded: this.expanded })}">
        <div
          id="summary"
          class=${classMap6({ noCollapse: this.noCollapse })}
          @click=${this._toggleContainer}
          @keydown=${this._toggleContainer}
          @focus=${this._focusChanged}
          @blur=${this._focusChanged}
          role="button"
          tabindex=${this.noCollapse ? -1 : 0}
          aria-expanded=${this.expanded}
          aria-controls="sect1"
          part="summary"
        >
          ${this.leftChevron ? chevronIcon : nothing11}
          <slot name="leading-icon"></slot>
          <slot name="header">
            <div class="header">
              ${this.header}
              <slot class="secondary" name="secondary">${this.secondary}</slot>
            </div>
          </slot>
          <slot name="event"></slot>
          ${!this.leftChevron ? chevronIcon : nothing11}
          <slot name="icons"></slot>
        </div>
      </div>
      <div
        class="container ${classMap6({ expanded: this.expanded })}"
        @transitionend=${this._handleTransitionEnd}
        role="region"
        aria-labelledby="summary"
        aria-hidden=${!this.expanded}
        tabindex="-1"
      >
        ${this._showContent ? html17`<slot></slot>` : ""}
      </div>
    `;
  }
  willUpdate(changedProps) {
    super.willUpdate(changedProps);
    if (changedProps.has("expanded")) {
      this._showContent = this.expanded;
      setTimeout(() => {
        this._container.style.overflow = this.expanded ? "initial" : "hidden";
      }, 300);
    }
  }
  _handleTransitionEnd() {
    this._container.style.removeProperty("height");
    this._container.style.overflow = this.expanded ? "initial" : "hidden";
    this._showContent = this.expanded;
  }
  async _toggleContainer(ev) {
    if (ev.defaultPrevented) {
      return;
    }
    if (ev.type === "keydown" && ev.key !== "Enter" && ev.key !== " ") {
      return;
    }
    ev.preventDefault();
    if (this.noCollapse) {
      return;
    }
    const newExpanded = !this.expanded;
    fireEvent(this, "expanded-will-change", { expanded: newExpanded });
    this._container.style.overflow = "hidden";
    if (newExpanded) {
      this._showContent = true;
      await nextRender();
    }
    const scrollHeight = this._container.scrollHeight;
    this._container.style.height = `${scrollHeight}px`;
    if (!newExpanded) {
      setTimeout(() => {
        this._container.style.height = "0px";
      }, 0);
    }
    this.expanded = newExpanded;
    fireEvent(this, "expanded-changed", { expanded: this.expanded });
  }
  _focusChanged(ev) {
    if (this.noCollapse) {
      return;
    }
    this.shadowRoot.querySelector(".top").classList.toggle(
      "focused",
      ev.type === "focus"
    );
  }
};
HaExpansionPanel.styles = css25`
    :host {
      display: block;
    }

    .top {
      display: flex;
      align-items: center;
      border-radius: var(--ha-card-border-radius, var(--ha-border-radius-lg));
    }

    .top.expanded {
      border-bottom-left-radius: 0px;
      border-bottom-right-radius: 0px;
    }

    .top.focused {
      background: var(--input-fill-color);
    }

    :host([outlined]) {
      box-shadow: none;
      border-width: 1px;
      border-style: solid;
      border-color: var(--outline-color);
      border-radius: var(--ha-card-border-radius, var(--ha-border-radius-lg));
    }

    .summary-icon {
      transition: transform 150ms cubic-bezier(0.4, 0, 0.2, 1);
      direction: var(--direction);
      margin-left: 8px;
      margin-inline-start: 8px;
      margin-inline-end: initial;
      border-radius: var(--ha-border-radius-circle);
    }

    #summary:focus-visible ha-svg-icon.summary-icon {
      background-color: var(--ha-color-fill-neutral-normal-active);
    }

    :host([left-chevron]) .summary-icon,
    ::slotted([slot="leading-icon"]) {
      margin-left: 0;
      margin-right: 8px;
      margin-inline-start: 0;
      margin-inline-end: 8px;
    }

    #summary {
      flex: 1;
      display: flex;
      padding: var(--expansion-panel-summary-padding, 0 8px);
      min-height: 48px;
      align-items: center;
      cursor: pointer;
      overflow: hidden;
      font-weight: var(--ha-font-weight-medium);
      outline: none;
    }
    #summary.noCollapse {
      cursor: default;
    }

    .summary-icon.expanded {
      transform: rotate(180deg);
    }

    .header,
    ::slotted([slot="header"]) {
      flex: 1;
      overflow-wrap: anywhere;
      color: var(--primary-text-color);
    }

    .container {
      padding: var(--expansion-panel-content-padding, 0 8px);
      overflow: hidden;
      transition: height 300ms cubic-bezier(0.4, 0, 0.2, 1);
      height: 0px;
    }

    .container.expanded {
      height: auto;
    }

    .secondary {
      display: block;
      color: var(--secondary-text-color);
      font-size: var(--ha-font-size-s);
    }
  `;
__decorateClass([
  property25({ type: Boolean, reflect: true })
], HaExpansionPanel.prototype, "expanded", 2);
__decorateClass([
  property25({ type: Boolean, reflect: true })
], HaExpansionPanel.prototype, "outlined", 2);
__decorateClass([
  property25({ attribute: "left-chevron", type: Boolean, reflect: true })
], HaExpansionPanel.prototype, "leftChevron", 2);
__decorateClass([
  property25({ attribute: "no-collapse", type: Boolean, reflect: true })
], HaExpansionPanel.prototype, "noCollapse", 2);
__decorateClass([
  property25()
], HaExpansionPanel.prototype, "header", 2);
__decorateClass([
  property25()
], HaExpansionPanel.prototype, "secondary", 2);
__decorateClass([
  state8()
], HaExpansionPanel.prototype, "_showContent", 2);
__decorateClass([
  query6(".container")
], HaExpansionPanel.prototype, "_container", 2);
HaExpansionPanel = __decorateClass([
  customElement24("ha-expansion-panel")
], HaExpansionPanel);
