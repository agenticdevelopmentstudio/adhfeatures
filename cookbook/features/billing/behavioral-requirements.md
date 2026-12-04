
### Packaging and entries

- **pkg-exports**: The package MUST export `.`, `./parse`, `./context`, `./claim` and `./sources.css`, and each of the last four MUST resolve to an existing file under its `development` (or plain) target.
- **pkg-barrel-values**: The barrel MUST export `BillingGroup` as its only runtime value and MUST re-export `BillingContextResolution`, `AccountRow`, `BillingContext`, `ClaimResult`, `EventRow`, `OfferBody`, `OfferRow`, `PriceRow` and `RedriveResult` as types only.
- **pkg-parse-directive-free**: `./parse` MUST NOT carry a `'use client'` directive; every other entry (`.`, `./context`, `./claim`) is client code.
- **pkg-entry-split**: The build MUST emit four entries (`src/index.ts`, `src/parse-path.ts`, `src/useBillingContext.ts`, `src/claim.ts`) so that reaching the context hook or `claimPurchase` does not load the five panes.
- **pkg-styles**: `sources.css` MUST import the sdk resource styles and the integrations pane styles by package name before any other at-rule, and MUST add this package's `src` and `dist` as Tailwind sources.
- **pkg-test-setup**: The package's vitest configuration MUST run `src/test/vitest-setup.ts`, which MUST clear the toolkit query client after every test, so one test's cached rows are not served to the next.

### URL grammar (./parse)

- **parse-members**: `BILLING_MEMBER_IDS` MUST be the ordered list `setup`, `stripe`, `offers`, `payers`, `events`, and `isBillingMemberId` MUST be true for exactly those five strings (case-sensitive, so `Setup` and `payer` are not members).
- **parse-empty**: `parseBillingPath` MUST answer `{ memberId: null, entityId: null }` for an absent path and for an empty path.
- **parse-member**: A path of one member segment MUST answer that member with a null `entityId`; any first segment that is not a member MUST answer null.
- **parse-entity**: A second segment MUST be admitted only under a member in `BILLING_MEMBERS_WITH_ENTITY` (`stripe`, `offers`, `payers`), and MUST answer null under `setup` and `events`.
- **parse-third-segment**: A path of three or more segments MUST answer null.
- **parse-entity-unvalidated**: The `entityId` MUST NOT be validated; any string is carried through unchanged.
- **parse-entity-helper**: `billingMemberTakesEntity` MUST be true for exactly the members of `BILLING_MEMBERS_WITH_ENTITY`, and every one of them MUST be a member in `BILLING_MEMBER_IDS`.

### Context (./context)

- **context-key**: `billingContextKey` MUST return `billing:context:<workspaceSlug>` with an empty slug when none is given, and the hook and the warmer MUST both use it.
- **context-loader**: `loadBillingContext` MUST return the context as a list of one.
- **context-hook-values**: `useBillingContext` MUST read `GET /billing/context` through `useResourceList` and MUST return `ecosystemId`, `billingEnabled`, `canManage`, `stripeStatus`, `webhookPath`, `isError` and `reload`.
- **context-hook-defaults**: While the read is in flight or failed, `billingEnabled` and `canManage` MUST read false, `stripeStatus` MUST read `unknown` and `ecosystemId` MUST be undefined.
- **context-hook-error**: `isError` MUST be true exactly when the list read carries an error.
- **context-hook-reports**: The hook MUST leave `reportErrors` at its default, so a failed read is filed as an incident.
- **warm-writes-key**: `warmBilling` MUST write the context, as a list of one, under the same query key the hook reads for that tenant and workspace slug.
- **warm-never-throws**: `warmBilling` MUST resolve to undefined when the loader rejects, and MUST leave no failed entry behind.
- **resolution-shape**: `BillingContextResolution` MUST carry optional `ecosystemId`, `webhookPath` and `reload`, so an embedded host that cannot re-read its resolution can omit `reload`.

### Group, gates and rail (BillingGroup)

- **group-error**: When `context.isError` is true, `BillingGroup` MUST render `WorkspaceResolutionError` and no rail.
- **group-not-manageable**: When `ecosystemId` is set and `canManage` is false, `BillingGroup` MUST render `WorkspaceNotManageable` for the feature "Billing" and no rail.
- **group-no-gate-on-flag**: `BillingGroup` MUST NOT gate on `billingEnabled` being false, and MUST render the full rail for a flag-off ecosystem.
- **group-resolving-no-notice**: While `ecosystemId` is undefined, `BillingGroup` MUST NOT show the not-manageable notice, because `canManage` reads false until the context resolves.
- **group-awaiting-scope**: While `ecosystemId` is undefined, the rail MUST still render, and the Stripe, Offers, Payers and Events members MUST show "Loading…" in place of their pane; Setup MUST render its pane.
- **group-rail**: The rail MUST be titled "Billing" with level id `billing-group`, MUST list the members in `BILLING_MEMBER_IDS` order with the labels Setup, Stripe, Offers, Payers and Events, and Offers and Payers MUST lead to a list.
- **group-unselected**: The group MUST open with no member selected unless `urlSelection` names one.
- **group-url-selection**: When `urlSelection` is given, the group MUST open the member it names and route selection through it.
- **group-sub-leaf**: Stripe, Offers and Payers MUST be handed the sub-leaf only when the host passed `renderSubLeaf`, and MUST be handed undefined otherwise, so they use internal selection on a host that cedes no URL segment.
- **group-open-stripe**: Setup's open-Stripe callback MUST select the `stripe` member through the group's own setter, so it works with and without `urlSelection`.
- **group-stripe-delegation**: The Stripe member MUST mount the integrations pane filtered to the `stripe` provider with level title "Stripe" and the resolved `ecosystemId`.
- **group-stripe-reload**: The Stripe member MUST re-read the billing context when the integrations pane reports a change, and MUST swallow a rejected reload.
- **group-setup-reload**: The Setup member MUST hand `context.reload` back to Setup as a returned promise (not a discarded one) so Setup can await it.
- **group-host-boundary**: `BillingGroup` MUST wrap its rail in `RailHostBoundary`, so it draws a rail on a bare feature site as well as under the hub.

### Setup (SetupPane)

- **setup-toggle**: Flipping the switch MUST write the `billing` ecosystem flag for `context.ecosystemId` with the new value and the description "Sell offers through Stripe and track who is paying.", then await `onChanged`.
- **setup-toggle-disabled**: The switch MUST be disabled when `canManage` is false, when `ecosystemId` is missing, and while a write is in flight; a change with no `ecosystemId` MUST do nothing.
- **setup-switch-name**: The switch MUST be named by its visible caption "Sell through this ecosystem" through `aria-labelledby`, with the text "On" or "Off" beside it.
- **setup-switch-hint**: The footnote under the switch MUST say offers can be created and payers, prices and events are readable when on, and that offers cannot be created and the views report billing is not enabled when off, noting it is not exempted for platform admins.
- **setup-toggle-failure**: A failed flag write MUST show the error message (or "Could not change this setting.") and MUST leave the switch driven by the unchanged context.
- **setup-refresh-failure**: When the write succeeds but `onChanged` rejects, Setup MUST show "The setting was saved, but this page could not be refreshed. Reload to see it." and MUST NOT report the write as failed.
- **setup-status-text**: The Stripe status row MUST read "Connected", "Not connected" or "Could not be checked" for `connected`, `not_connected` and `unknown`.
- **setup-status-action**: The status button MUST read "Manage", "Connect Stripe" or "Open Stripe settings" for the three states, and MUST NOT render when no `onOpenStripe` is given.
- **setup-status-hint**: The hint under the status MUST name the Stripe topic as where keys are entered for `connected` and `not_connected`, and for `unknown` MUST say the stored key could not be read and that the server's encryption key is usually missing or rotated.
- **setup-no-credential**: Setup MUST NOT render any credential field.
- **setup-webhook**: Setup MUST show the webhook endpoint (the browser origin followed by `webhookPath`, or the path alone with no window, or "…" with neither) with a copy button labelled "Copy webhook URL", whatever the flag state.
- **setup-events**: Setup MUST list `checkout.session.*`, `customer.subscription.*`, `invoice.*` and `charge.refunded` as the events to subscribe to, with the hint "Anything outside this list is stored and never applied."

### Offers (OffersPane, OfferDetail, PriceSelect, format-price)

- **offers-read**: Offers MUST read the offers list and the prices list through `useResourceList` under keys `billing:<ecosystemId>:offers` and `billing:<ecosystemId>:prices`, both with `reportErrors` false.
- **offers-rail**: Each offer MUST be listed by its name with the slug as sublabel (the slug followed by " · inactive" when the offer is not active), under level id `billing-offers` titled "Offers" with the create label "New offer", and the empty rail MUST read "Nothing is for sale yet." unless a load problem applies.
- **offers-problem**: A 403 on the offers read MUST read "Offers are not visible here. Either billing is not enabled for this ecosystem, or your role does not include it."; any other read error MUST read "Offers could not be loaded."; the same sentence MUST be used by the rail and the detail.
- **offers-detail-empty**: With no offer selected the detail MUST read "Select an offer, or create one."
- **offers-fields**: The offer form MUST offer Name, Slug, Description, Purpose (Access, Service, Goods), Stripe price, a read-only Stripe product, Collection (Charge automatically, Send invoice), When it lapses (Nothing, Read only, No access), Grace period (days) and Active.
- **offers-days-field**: The Days until due field MUST show only when the collection method is Send invoice.
- **offers-grants-field**: The Grants access to ecosystem field MUST show only when the purpose is Access.
- **offers-purpose-clears-grant**: Changing the purpose to anything other than Access MUST set the granted ecosystem to null.
- **offers-collection-days**: Switching collection to Send invoice MUST keep the existing days until due or default it to 30, and switching to Charge automatically MUST set it to null.
- **offers-price-product**: Choosing a price MUST set the draft's product id to that price's product id, and a null price (hand entry, blank option, missing price) MUST set it to null.
- **offers-number-input**: An emptied days-until-due field MUST become null, and an emptied grace-period field MUST become 0.
- **offers-save-error**: A save or delete failure carried by the form MUST be shown inside the detail.
- **offers-delete**: The detail MUST offer a Delete button, disabled unless the form can delete, that runs the form's confirm flow with "Delete the offer “<name>”? Existing payers keep their accounts; nothing new can be bought through it."
- **offers-write-bodies**: Create and update MUST send only the twelve writable fields through `createOffer` and `updateOffer`.
- **offer-blank**: A new offer draft MUST start as empty slug and name, null description, purpose `access`, empty price id, null product id, `charge_automatically`, null days until due, null granted ecosystem, lapse `none`, grace 0 and active true.
- **offer-input-explicit**: `offerToInput` MUST copy exactly the twelve editable fields, key by key, and MUST NOT carry `id`, `ecosystemId`, `ownerKind`, `ownerId`, `createdAt`, `updatedAt` or `deletedAt` even when the row object holds them at runtime.
- **offer-normalize**: `offerNormalize` MUST trim slug, name and price id, and MUST turn an empty or whitespace description, product id or granted ecosystem id into null.
- **offer-differs**: `offerDiffers` MUST compare normalized drafts with sorted keys, so null versus an empty string, surrounding whitespace and key order are not edits, and a changed value is.
- **offer-validate-required**: `offerValidate` MUST refuse a missing name ("A name is required."), then a missing slug ("A slug is required."), then a missing price ("Choose the Stripe price this offer sells.").
- **offer-validate-slug**: `offerValidate` MUST refuse a slug longer than 128 characters and a slug another offer in `others` already uses.
- **offer-validate-widths**: `offerValidate` MUST refuse a name or price id over 255 characters, a product id over 255 and a granted ecosystem id over 36, and MUST accept exactly those lengths.
- **offer-validate-invoice**: `offerValidate` MUST require days until due for Send invoice ("Invoiced offers need a number of days until due.") and MUST refuse days until due on any other method ("Days until due applies only to invoiced offers.").
- **offer-validate-grants**: `offerValidate` MUST refuse a granted ecosystem on a non-access offer ("Only an access offer can grant an ecosystem.").
- **offer-validate-days**: `offerValidate` MUST refuse a days-until-due or grace value that is not a finite whole number, that is negative, or that exceeds 2147483647.
- **price-options**: With prices loaded, `PriceSelect` MUST list each price as "<product name or product id> — <formatted price>" under a first option reading "Choose a price…" (or "Loading…" while prices are null).
- **price-degrade**: When `error` is set, `PriceSelect` MUST render a text input with placeholder `price_…` instead of a select, and MUST NOT render a combobox.
- **price-degrade-words**: The sentence beside the input MUST be chosen by status: 404 names the Setup switch, 409 names the Stripe topic, 403 says prices are visible to owners only, and anything else (including null) says prices could not be loaded.
- **price-unresolved**: A stored price id absent from the loaded prices MUST stay selectable as "<id> — missing in Stripe" and MUST show "This offer’s price is missing in Stripe, so it currently sells nothing."
- **price-format**: `formatPrice` MUST return "custom" for a null amount, otherwise the amount in its currency divided by the currency's minor-unit factor, followed by "/<interval>" when an interval exists.
- **price-minor-unit**: `minorUnitFactor` MUST be 10 raised to the currency's maximum fraction digits (100 for USD, 1 for JPY, 1000 for KWD) and MUST be 100 for a code the platform rejects.

### Payers (PayersPane)

- **payers-read-only**: Payers MUST be read-only: no create, no edit of an account, and its one write MUST be resending a claim link.
- **payers-read**: Payers MUST read accounts (key `billing:<ecosystemId>:accounts`) and offers (for the offer-name join) with `reportErrors` false.
- **payers-load-error**: A 404 MUST read "Billing is not enabled for this ecosystem. Turn it on under Setup.", a 403 MUST read "Payer details are visible to this ecosystem's owners only.", any other error MUST read "Payer details could not be loaded.", and a failed read MUST NOT render as an empty list.
- **payers-load-error-places**: The load error MUST show above the detail whether or not a row is selected, and as the rail's empty caption.
- **payers-rail**: Each payer MUST be listed by its email (or "unknown") with the status as sublabel (suffixed " · unclaimed" when not claimed), under level id `billing-payers` titled "Payers", and the empty rail MUST read "Nobody has bought anything yet." once loaded.
- **payers-detail**: A selected payer MUST show its offer name (else the offer id), Stripe customer, checkout session and subscription (or "—"), and Current period end, Lapsed at, Claimed at and Created at as local date-times (or "—"); with none selected the detail MUST read "Select a payer."
- **payers-resend**: Resend claim link MUST be disabled while a resend is in flight or when the account is already claimed, and an already-claimed account MUST show "Already claimed. Binding is irreversible, so a fresh link cannot be issued."
- **payers-resend-success**: A successful resend MUST show "A fresh claim link was sent. It expires <local date-time>." as plain muted text.
- **payers-resend-failure**: A failed resend MUST show the error message (or "Could not re-issue the claim link.") as an error line, not as the success paragraph.
- **payers-resend-race**: A resend result that settles after the operator selected a different payer MUST be dropped, and selecting a payer MUST clear any notice.

### Events (EventsPane)

- **events-read**: Events MUST read the newest 200 ledger rows under key `billing:<ecosystemId>:events` with `reportErrors` false.
- **events-rows**: Each row MUST show the type, the received time, "processed <time>" or "not processed", and the row's error in red when present; the states MUST read "Loading…" while null and "No webhook events have arrived yet." when empty.
- **events-load-error**: A 404 MUST read "Billing is not enabled for this ecosystem. Turn it on under Setup.", a 403 "The event ledger is visible to this ecosystem's owners only.", any other error "The event ledger could not be loaded.", and the load error MUST replace the list.
- **events-redrive**: Re-apply unprocessed events MUST call the redrive once, show "examined N · applied N · terminal N · still pending N · unreadable N · failed N" and be disabled while busy.
- **events-redrive-failure**: A failed redrive MUST show the error message (or "The redrive could not be run."), MUST clear the previous counts when a run starts, and MUST keep the resume offset.
- **events-resume**: When the answer carries a next offset, a button "Continue from <offset>" MUST appear and MUST redrive from that offset; the pane MUST NOT repeat a redrive on its own.
- **events-refresh-after**: After a redrive that ran, the pane MUST re-read the ledger, and a failure of that re-read MUST NOT be shown as a failed redrive.

### HTTP client (api/billing, api/feature-flags)

- **api-base**: Every billing call MUST go under `/api/v1/billing`, and the flag calls under `/api/v1/feature_flags`.
- **api-context-map**: `getBillingContext` MUST read `/api/v1/billing/context` and map `ecosystem_id`, `billing_enabled`, `can_manage`, `stripe_status` and `webhook_path` to camelCase.
- **api-list-map**: `listOffers`, `listAccounts` and `listPrices` MUST drain their list with `listAllV1` and map every row field by field to camelCase.
- **api-created**: A mapped account's `createdAt` MUST be the ISO form of the Unix-seconds `created` field.
- **api-offer-write**: `createOffer` MUST POST to `/offers` and `updateOffer` MUST POST to `/offers/<id>`, each with a snake_case body built key by key from the twelve writable fields.
- **api-offer-delete**: `deleteOffer` MUST send DELETE to `/offers/<id>`.
- **api-events-paging**: `listEvents` MUST page with `limit` (at most 100 per page, never more than still needed) and `starting_after`, stop when the page has no more, the limit is reached or a page is empty, and return at most `limit` rows.
- **api-redrive**: `redriveEvents` MUST POST to `/events/redrive`, MUST add `include_processed=true` only when asked and `offset` only when non-zero, and MUST map `still_pending` and `next_offset` to camelCase.
- **api-resend**: `resendClaim` MUST POST to `/accounts/<id>/resend_claim` and map `account_id` and `expires_at`.
- **api-claim**: `claimPurchase` MUST POST `{ token }` to `/accounts/claim` with a JSON content type and map `ecosystem_id` and `offer_id`.
- **api-claim-errors**: `claimPurchase` MUST NOT distinguish failure causes; an error from the authenticated fetcher MUST reach the caller as thrown.
- **flag-update-first**: `setEcosystemFlag` MUST first POST `{ ecosystem, enabled }` to `/api/v1/feature_flags/<key>` and stop there on success.
- **flag-create-on-404**: When the update fails with status 404, `setEcosystemFlag` MUST POST `{ ecosystem, key, enabled }` (plus `description` only when given) to `/api/v1/feature_flags`.
- **flag-rethrow**: Any other failure, including a status other than 404 and an error with no status, MUST be rethrown without creating a row.

