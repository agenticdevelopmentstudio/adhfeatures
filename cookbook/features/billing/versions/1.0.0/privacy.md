
- **Data collected**: Offer definitions (slug, name, description, Stripe price and product ids, collection and lapse settings), and read-only payer details the server returns (payer email, Stripe customer, checkout session and subscription ids, period and claim times), sent to and from the billing API. No Stripe key is handled here: it is entered in the integrations pane.
- **Storage**: Nothing is stored in the browser by this package; rows live in the shared query cache for the session and the cache is cleared between tests only.
- **Transmission**: Only to the host's own `/api/v1/billing` and `/api/v1/feature_flags` endpoints through the authenticated fetchers.
- **Retention**: None in the package; a deleted offer is a server-side tombstone and its slug is freed.
- **claim-token-handling**: `claimPurchase` posts the claim token in a JSON request body through the authenticated fetcher and does not store or log it; the source comment makes the caller responsible for keeping the token across a sign-in redirect, and the token's lifetime and revocation belong to the backend, not to this package.

