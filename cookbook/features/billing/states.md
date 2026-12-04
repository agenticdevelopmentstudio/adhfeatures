
| State | Appearance change |
|-------|------------------|
| Context in flight | Rail shown; Stripe, Offers, Payers and Events read "Loading…"; Setup switch disabled |
| Context failed | The workspace resolution error replaces the rail |
| Not an admin | The not-manageable notice for "Billing" replaces the rail |
| Billing off | Full rail; Setup switch reads "Off" with the kill-switch hint |
| Nothing selected | The rail alone; each list pane reads its select hint |
| Saving flag | Setup switch disabled until the write and the refresh settle |
| Flag saved, refresh failed | Setup error "The setting was saved, but this page could not be refreshed. Reload to see it." |
| Stripe unknown | Status "Could not be checked", button "Open Stripe settings" and the unreadable-key hint |
| Offers loading | The rail reads "Nothing is for sale yet." (the pane always supplies that caption, so there is no "Loading…" caption); a failed read shows its problem sentence |
| Price list failed | Price field becomes a text input with the reason by status |
| Price missing in Stripe | Stored id stays as "<id> — missing in Stripe" with an explanatory line |
| Payer claimed | Resend claim link disabled with the irreversible-binding hint |
| Resending | Resend claim link disabled |
| Redrive running | Both redrive buttons disabled |
| Redrive has more | "Continue from <offset>" button |
| Ledger empty | "No webhook events have arrived yet." |

