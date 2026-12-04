
- The Setup switch is a labelable switch named by its visible caption through `aria-labelledby` (no separate `aria-label`, which would break voice control); the Offers Active switch carries `aria-label="Active"`.
- Setup's status, endpoint and the Payers claim-link rows are built by hand rather than as `Field`, because a `Field` label would forward a click on inert text to the first button inside it (the copy button, Connect or Manage, or Resend).
- The five rail icons and the offer and payer row icons are `aria-hidden`; the Delete button's Trash2 icon sets no aria attribute of its own; the copy button is labelled "Copy webhook URL".
- Failures render through the sdk's inline error line, which the source comment says carries `role="alert"`; a successful resend is plain text.
- Colour is never the only signal: states and verdicts carry text ("not processed", "Not connected", "unclaimed").
- The `useId` caption id keeps two mounts on one page from sharing a label id.
- **touch-target-size**: NEEDS REVIEW: Not implemented in source. Behavior undefined. The package states no minimum target size for its own controls: the buttons use the sdk's small outline button, and the rail rows, switches and the Delete button state no size of their own. Whether those targets are large enough is a design decision, settled by a minimum hit-area spec for the rail rows and the small buttons.

