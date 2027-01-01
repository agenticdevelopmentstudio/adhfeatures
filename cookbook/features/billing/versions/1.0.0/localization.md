
The source has no localization mechanism; all strings are English literals in the components. The main ones are:

| String Key | Default (en) | Context |
|-----------|-------------|---------|
| none (literal) | Billing | Rail title |
| none (literal) | Setup / Stripe / Offers / Payers / Events | Rail member labels |
| none (literal) | Sell through this ecosystem | Setup switch caption |
| none (literal) | Connected / Not connected / Could not be checked | Stripe status |
| none (literal) | Nothing is for sale yet. | Empty offers rail |
| none (literal) | Nobody has bought anything yet. | Empty payers rail |
| none (literal) | No webhook events have arrived yet. | Empty ledger |
| none (literal) | Re-apply unprocessed events | Redrive button |
| none (literal) | Resend claim link | Payers button |

Dates and times use `toLocaleString()` in the browser's locale, and prices use `toLocaleString` with the currency style in the browser's locale.

