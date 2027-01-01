
- **Layout**: A nested topic and detail rail titled "Billing" (the sdk's `StackGroupDetail`), each member drawn in the detail column. Setup, Payers and Events panes use `p-4` or `px-6` padding and `gap-4` or `gap-6` stacks; the source states no other sizes.
- **Icons**: 16 px lucide icons, decorative: Settings (Setup), CreditCard (Stripe), Tag (Offers, offer rows), Users (Payers, payer rows) and Radio (Events); Trash2 (no explicit size or `aria-hidden`) on the Delete button.
- **Colour**: Host tokens `apt-text-muted` for secondary text, `apt-input` for the endpoint chip and `apt-red` for a ledger row's error; errors use the sdk's error line.
- **Setup**: Three groups titled "Billing enabled", "Stripe connection" and "Webhook endpoint"; the endpoint sits in a `code` chip that breaks anywhere.
- **Events**: A list of rows, the type in monospace with the time at the far end, and the processed line and error beneath.
- **Styling**: Tailwind classes generated through `sources.css`; `lucide-react` icons; sdk form blocks (`Field`, `FieldGroup`, `Input`, `Select`, `Switch`, `Textarea`, `Button`).

