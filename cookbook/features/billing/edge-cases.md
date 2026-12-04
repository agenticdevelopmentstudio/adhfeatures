
- **Null and empty**: An absent or empty URL path is the unselected group; an emptied days-until-due is null and an emptied grace period is 0; a null price amount reads "custom"; a null email reads "unknown" and a null stamp reads "—"; an empty ledger and an empty offers or payers list each have their own sentence. MUST.
- **Boundary**: Slug at most 128 characters, name and price and product ids at most 255, granted ecosystem id at most 36, day counts at most 2147483647; the ledger read is capped at 200 rows with at most 100 per request; the exact limits are accepted. MUST.
- **Concurrent access**: Switching payers while a resend is in flight drops the late result; two mounts of Setup on one page keep distinct caption ids; the redrive and resume buttons are disabled while one run is in flight; the module-level query client is shared across mounts, so tests clear it after each test. MUST.
- **Error states**: A 403 or 404 on a read is named, not shown as an empty list; a failed price read degrades to a text input; a saved flag whose refresh fails is reported as saved; a failed ledger re-read after a redrive does not read as a failed redrive; the context-read failure shows the workspace resolution error. MUST.
- **Offline**: The package has no offline mode. A lost network shows as a thrown error from the failing call and renders the sentence for that call; the warmer swallows its own failure and the Stripe member swallows a failed context reload (the failure still surfaces through the context's `isError`). SHOULD.
- **Ecosystem change**: Cache keys carry the ecosystem id, so two ecosystems visited in one session do not read each other's rows; the fetching members wait for the id rather than use a shared `billing:` bucket. MUST.
- **Missing flag row**: An ecosystem that has never had the `billing` flag has no row; the first switch-on creates it after the update 404s. MUST.
- **Claim failures**: The four server-side claim failures answer one 404, and the package does not tell them apart. MUST.
- **Unknown Stripe status**: `unknown` means the connection read threw; the pane says so and does not claim "Not connected". MUST.

