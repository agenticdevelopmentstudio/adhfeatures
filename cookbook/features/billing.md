---
title: "Billing"
type: ingredient
version: 1.0.1
status: review
language: en
created: 2026-12-03
modified: 2027-01-01
author: mfullerton
copyright: 2026 mfullerton
license: MIT
summary: "The Billing feature: a Setup, Stripe, Offers, Payers and Events rail to connect Stripe, declare offers and see who pays, plus URL, context and claim helpers."
platforms:
  - typescript
  - web
tags:
  - billing
  - stripe
  - offers
  - payers
  - web
depends-on: []
related:
  - e5c0d856-2aa0-45f3-b171-c548098fbdfb/fe75c37d-af15-4409-8a51-fb9a8d87d88d
references:
  - packages/web/packages/billing/package.json
  - packages/web/packages/billing/sources.css
  - packages/web/packages/billing/tsup.config.ts
  - packages/web/packages/billing/vitest.config.ts
  - packages/web/packages/billing/src/index.ts
  - packages/web/packages/billing/src/BillingGroup.tsx
  - packages/web/packages/billing/src/SetupPane.tsx
  - packages/web/packages/billing/src/OffersPane.tsx
  - packages/web/packages/billing/src/OfferDetail.ts
  - packages/web/packages/billing/src/PriceSelect.tsx
  - packages/web/packages/billing/src/PayersPane.tsx
  - packages/web/packages/billing/src/EventsPane.tsx
  - packages/web/packages/billing/src/format-price.ts
  - packages/web/packages/billing/src/parse-path.ts
  - packages/web/packages/billing/src/useBillingContext.ts
  - packages/web/packages/billing/src/claim.ts
  - packages/web/packages/billing/src/api/billing.ts
  - packages/web/packages/billing/src/api/feature-flags.ts
  - packages/web/packages/billing/src/test/vitest-setup.ts
approved-by: ""
approved-date: ""
id: 5b817ab4-0e67-40fa-a081-4c5d9dab6e62
---

# Billing

## Overview

`@adh-features/billing` is the Billing feature of the adh platform: an operator connects Stripe, declares what is for sale and sees who is paying. It is one React rail component (`BillingGroup`) with five members (Setup, Stripe, Offers, Payers, Events), a typed HTTP client for the `/api/v1/billing` routes, a URL grammar, a context hook with an idle warmer, and the buyer-side claim call. It has no server of its own: every call goes through `@adh-sdk/auth`'s authenticated fetchers to `/api/v1/billing` and `/api/v1/feature_flags` on the host site.

`BillingGroup` is mounted by three hosts: the billing site's own workspace route (with URL selection), the hub's workspace rail and the products site's product topic (both with internal selection). It takes an injected `BillingContextResolution` rather than reading the context itself, so the gate (what each outcome shows) is one decision and not three. The Stripe member is not billing code: it mounts the integrations pane, filtered to the `stripe` provider, described by the [adhintegrations pane recipe](cookbook:e5c0d856-2aa0-45f3-b171-c548098fbdfb/fe75c37d-af15-4409-8a51-fb9a8d87d88d). Billing owns no credential field, validation call or second store for the Stripe key.

The package has four entries, split by who imports what. The barrel (`.`) is the panes: it holds `BillingGroup` and re-exports types only. `./parse` is the URL grammar, directive-free so a host route or Server Component can call it and answer 404 before any pane exists. `./context` holds `useBillingContext`, `loadBillingContext`, `billingContextKey` and `warmBilling` for a host shell that must decide what to render before the rail mounts. `./claim` holds `claimPurchase` for the public claim page, which shows no operator surface. `./sources.css` is imported once by the host.

The source is hard-coded English, has no analytics or logger of its own, and holds no secrets. The one feature flag it touches is the ecosystem flag `billing`, which the Setup member writes.

## Behavioral Requirements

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

## Appearance

- **Layout**: A nested topic and detail rail titled "Billing" (the sdk's `StackGroupDetail`), each member drawn in the detail column. Setup, Payers and Events panes use `p-4` or `px-6` padding and `gap-4` or `gap-6` stacks; the source states no other sizes.
- **Icons**: 16 px lucide icons, decorative: Settings (Setup), CreditCard (Stripe), Tag (Offers, offer rows), Users (Payers, payer rows) and Radio (Events); Trash2 (no explicit size or `aria-hidden`) on the Delete button.
- **Colour**: Host tokens `apt-text-muted` for secondary text, `apt-input` for the endpoint chip and `apt-red` for a ledger row's error; errors use the sdk's error line.
- **Setup**: Three groups titled "Billing enabled", "Stripe connection" and "Webhook endpoint"; the endpoint sits in a `code` chip that breaks anywhere.
- **Events**: A list of rows, the type in monospace with the time at the far end, and the processed line and error beneath.
- **Styling**: Tailwind classes generated through `sources.css`; `lucide-react` icons; sdk form blocks (`Field`, `FieldGroup`, `Input`, `Select`, `Switch`, `Textarea`, `Button`).

## States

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

## Accessibility

- The Setup switch is a labelable switch named by its visible caption through `aria-labelledby` (no separate `aria-label`, which would break voice control); the Offers Active switch carries `aria-label="Active"`.
- Setup's status, endpoint and the Payers claim-link rows are built by hand rather than as `Field`, because a `Field` label would forward a click on inert text to the first button inside it (the copy button, Connect or Manage, or Resend).
- The five rail icons and the offer and payer row icons are `aria-hidden`; the Delete button's Trash2 icon sets no aria attribute of its own; the copy button is labelled "Copy webhook URL".
- Failures render through the sdk's inline error line, which the source comment says carries `role="alert"`; a successful resend is plain text.
- Colour is never the only signal: states and verdicts carry text ("not processed", "Not connected", "unclaimed").
- The `useId` caption id keeps two mounts on one page from sharing a label id.
- **touch-target-size**: NEEDS REVIEW: Not implemented in source. Behavior undefined. The package states no minimum target size for its own controls: the buttons use the sdk's small outline button, and the rail rows, switches and the Delete button state no size of their own. Whether those targets are large enough is a design decision, settled by a minimum hit-area spec for the rail rows and the small buttons.

## Conformance Test Vectors

| ID | Requirements | Input | Expected |
|----|-------------|-------|----------|
| billing-001 | pkg-exports | `exports.test.ts` "./parse, ./context, ./claim, ./sources.css points at a file that exists" | Each subpath's `development` (or plain) target exists on disk |
| billing-002 | pkg-exports, pkg-entry-split | `exports.test.ts` "./claim exposes claimPurchase", "./parse exposes the server-safe URL grammar" and "./context exposes the billing context hook and its loaders" | `claimPurchase`, `parseBillingPath`, `useBillingContext`, `loadBillingContext` and `warmBilling` are functions and the member list is non-empty |
| billing-003 | pkg-barrel-values, pkg-parse-directive-free, pkg-styles, pkg-test-setup | Source of `index.ts`, `parse-path.ts`, `sources.css` and `vitest.config.ts` (no test asserts these) | `index.ts` exports only `BillingGroup` as a value and the nine names as types; `parse-path.ts` has no directive; `sources.css` imports `@adh-sdk/resource/sources.css` and `@adh-integrations/pane/sources.css` before the two `@source` globs; vitest lists `./src/test/vitest-setup.ts` in `setupFiles` and that file clears the toolkit query client after each test |
| billing-004 | parse-empty | `parse-path.test.ts` "admits the group unselected": `parseBillingPath()` and `parseBillingPath([])` | Both answer `{ memberId: null, entityId: null }` |
| billing-005 | parse-members, parse-member | "admits every member in the list, and only those" and `isBillingMemberId` "is true for exactly the five members" | Each of the five ids answers itself with a null entity; `bogus`, `Setup` and `payer` answer null; `isBillingMemberId("")` is false |
| billing-006 | parse-entity | "admits one entity below a member", "admits a second segment under exactly the members that have an inner record" and "refuses an entity under a member that has no inner record" | `["offers","of_1"]`, `["stripe","cfg_1"]` and `["payers","acct_1"]` are admitted; `["setup","anything"]` and `["events","evt_1"]` are null |
| billing-007 | parse-third-segment | "refuses a third segment": `["offers","of_1","anything"]` and a six-segment path | Both answer null |
| billing-008 | parse-entity-unvalidated | "does not validate the entity id": `["payers","🙂"]` | `{ memberId: "payers", entityId: "🙂" }` |
| billing-009 | parse-entity-helper | `billingMemberTakesEntity` "is true for exactly the three members with an inner record" and "names only members that exist" | Filtering the member list by the helper equals `BILLING_MEMBERS_WITH_ENTITY`; each is a member id |
| billing-010 | context-key, context-loader, warm-writes-key | `warmBilling.test.ts` "writes the context, as a list of one, under the key the hook reads" with tenant `t1` and slug `acme` | `billingContextKey("acme")` is `billing:context:acme`; the query data under the resource-list key is the list holding the mocked context |
| billing-011 | warm-never-throws | "never throws when the loader fails, and leaves no failed entry behind" with `getBillingContext` rejecting | `warmBilling(ctx)` resolves to undefined and `getQueryState(KEY)` is undefined |
| billing-012 | context-hook-values, context-hook-defaults, context-hook-error, context-hook-reports, resolution-shape | `useBillingContext` read from source (no test exercises the hook): before the list lands, with a list error, and with a list of one | Defaults false, false, `unknown` and undefined id; `isError` true only when `error` is non-null; values come from the first list item; `reportErrors` is not overridden |
| billing-013 | group-error | `BillingGroup.test.tsx` "shows the resolution error when the context read failed" with `isError: true` | No "Setup" text; "Couldn't load this workspace" is shown |
| billing-014 | group-not-manageable | "shows the not-manageable notice for a viewer" with `canManage: false` | "You don't have admin access to Billing" is shown and no "Offers" button |
| billing-015 | group-rail, group-resolving-no-notice | "shows the rail, and no such notice, for someone who CAN manage" | The notice is absent and the "Offers" button is present |
| billing-016 | group-no-gate-on-flag | "renders the full rail when billing is disabled" with `billingEnabled: false` | "Setup" and "Stripe" are shown |
| billing-017 | group-awaiting-scope | "shows the rail but holds the fetching members while the context is in flight" with `ecosystemId` undefined | The "Offers" button exists; after clicking it the offers pane is absent and "Loading…" shows; after clicking "Setup" the setup pane shows |
| billing-018 | group-unselected, group-url-selection | "opens unselected" and "opens the member named by urlSelection" with `selectedId: "setup"` | Unselected shows no setup pane; with `urlSelection` the setup pane shows |
| billing-019 | group-host-boundary, group-rail | "opens a member when its rail row is clicked" on the internal-selection mount | Clicking the "Setup" row shows the setup pane with no host rail supplied |
| billing-020 | group-open-stripe, group-stripe-delegation | "routes Setup's Connect Stripe to the Stripe member" | Clicking the open-Stripe button shows the integrations pane and removes the setup pane |
| billing-021 | group-sub-leaf | "lets the Stripe member keep its inner selection local", "lets a list member keep its inner selection local" and, with `renderSubLeaf` passed, "still cedes Stripe's inner selection when the host DOES pass renderSubLeaf" and "still cedes the inner selection when the host DOES pass renderSubLeaf" | Without `renderSubLeaf`, Stripe and Offers report internal selection; with it, both report URL-driven |
| billing-022 | group-stripe-reload, group-setup-reload | `BillingGroup` read from source (the stubs do not call `onChanged`) | Setup's `onChanged` returns `context.reload?.()`; the Stripe member's `onChanged` wraps the reload in `Promise.resolve(...).catch` so a rejection is swallowed |
| billing-023 | setup-toggle, setup-switch-name | `SetupPane.test.tsx` "writes the flag through setEcosystemFlag and re-reads the context" clicking the switch named /sell through this ecosystem/ | `setEcosystemFlag` is called with `eco_1`, `billing`, true and a description string; `onChanged` is called |
| billing-024 | setup-webhook | "shows the webhook endpoint even with billing disabled" | The text `webhooks/stripe/eco_1` is shown with `billingEnabled: false` |
| billing-025 | setup-status-text, setup-no-credential | "reports the Stripe connection rather than editing it" | "Not connected" is shown and no field labelled /restricted/ exists |
| billing-026 | setup-status-text, setup-status-action | "does not report an unreadable Stripe key as 'not connected'" with `stripeStatus: "unknown"` | "Could not be checked" shown; no exact "Not connected"; no "Connect Stripe" button |
| billing-027 | setup-status-action | "offers Manage rather than Connect once a key is stored" with `connected` | A "Manage" button is shown |
| billing-028 | setup-toggle-failure | "surfaces a failed flag write instead of leaving the switch looking flipped" with a 403 error "nope" | "nope" is shown |
| billing-029 | setup-refresh-failure, setup-toggle-disabled, setup-status-action, setup-status-hint, setup-switch-hint, setup-events | `SetupPane` read from source (no test): `onChanged` rejecting; `canManage` false; no `onOpenStripe`; the events list | The saved-but-not-refreshed sentence shows with no write error; the switch is disabled; no status button renders; the four event patterns and the hint render |
| billing-030 | payers-load-error, payers-load-error-places, payers-read | `PayersPane.test.tsx` "names a 403 rather than rendering it as an empty customer list" inside a rail host | "owners only" appears twice (rail caption and detail) and "nobody has bought" does not appear |
| billing-031 | payers-load-error | "says billing is not enabled on a 404, which is the one 4xx an owner can act on" | "not enabled" is shown |
| billing-032 | payers-read-only, payers-rail, payers-detail, payers-resend, payers-resend-success, payers-resend-failure, payers-resend-race | `PayersPane` read from source (the tests cover only load errors) | Rail rows read email or "unknown" with status and " · unclaimed"; detail fields show "—" for null; resend is disabled when claimed or busy; success and failure render differently; a result for a deselected payer is dropped |
| billing-033 | price-options | `PriceSelect.test.tsx` "offers the loaded prices by product name and amount" | An option matching /Pro/ exists |
| billing-034 | price-degrade, price-degrade-words | "degrades to a text input and names the reason on a 409" and "points at the Setup switch on a 404, not at Stripe" | A textbox and no combobox, with Stripe text on 409; "not enabled" text on 404 |
| billing-035 | price-unresolved | "keeps an unresolvable stored price visible rather than blank" with `price_gone` | An option "price_gone — missing in Stripe" and the text "currently sells nothing" |
| billing-036 | price-format | `format-price.test.ts` "renders a whole-unit amount", "appends the interval when there is one" and "says "custom" for a null amount rather than rendering a zero" | 2500 USD matches /25/; a month interval ends in `/month`; a null amount is exactly `custom` |
| billing-037 | price-minor-unit | "is 100 for a two-place currency", "is 1 for a zero-decimal currency", "is 1000 for a three-decimal currency" and "falls back to 100 for a code Intl rejects" | USD 100, JPY 1, KWD 1000, NOPE 100 |
| billing-038 | offer-validate-required | `OfferDetail.test.ts` "requires a name, a slug and a price" | The blank draft names the name, then the slug, then the price |
| billing-039 | offer-validate-slug | "refuses a slug another offer already holds" | A colliding slug returns a message matching /already/; a different slug returns null |
| billing-040 | offer-validate-invoice | "ties daysUntilDue to send_invoice in both directions" | Invoice without days, and days without invoice, both mention days; invoice with 30 is null |
| billing-041 | offer-validate-grants | "allows grantsEcosystemId only when the purpose is access" | `goods` with a grant names access; `access` with a grant is null |
| billing-042 | offer-validate-days | "refuses a negative grace period" and "refuses a day count that is not a finite whole number" | -1 names grace; NaN, 1.5 and Infinity say "whole number"; 2147483648 says "at most"; 30 is null |
| billing-043 | offer-validate-widths | "refuses text wider than its column" | 256-character name, 255+ price id, 256 product id and 37-character ecosystem id are refused with their limits; 255 and 36 are accepted |
| billing-044 | offer-input-explicit, offers-write-bodies | "carries exactly the fields a blank draft has, and no server-owned passengers" and "copies the twelve editable values through unchanged" | The key set equals the blank draft's; none of the seven server-owned keys is present; the twelve values are unchanged |
| billing-045 | offer-blank, offer-normalize | "trims, and turns an emptied optional field into null rather than an empty string" | Name and slug trimmed; whitespace description and empty ecosystem id become null |
| billing-046 | offer-differs | "does not call a null field edited when the input hands back an empty string", "does not call a field edited when only surrounding whitespace changed", "ignores key order" and "still reports a real edit" | The first three return false; a changed name or grace returns true |
| billing-047 | offers-read, offers-rail, offers-problem, offers-detail-empty, offers-fields, offers-days-field, offers-grants-field, offers-purpose-clears-grant, offers-collection-days, offers-price-product, offers-number-input, offers-save-error, offers-delete | `OffersPane` read from source (no test file of its own) | Rail, problem sentences, conditional fields, the grant cleared on purpose change, days defaulting to 30 and nulling, product id following the price, emptied-number rules and the confirm text are as listed |
| billing-048 | events-read, events-rows, events-load-error, events-redrive, events-redrive-failure, events-resume, events-refresh-after | `EventsPane` read from source (no test file of its own) | 200 rows requested; row text; load-error sentences; the counts line; a failure keeps the offset; "Continue from N" appears only with a next offset; a failed re-read is not a failed redrive |
| billing-049 | api-base, api-context-map | `billing-wire.test.ts` "maps the snake_case context onto the camelCase app type" | `authedJson` is called with `/api/v1/billing/context` and the result is the camelCase context |
| billing-050 | api-list-map | "drains the offers list and maps rows" | `listAllV1` is called with `/api/v1/billing/offers`; the first row has `stripePriceId` `price_1`, `graceDays` 3 and `isActive` true |
| billing-051 | api-offer-write | "updates an offer with a POST carrying a snake_case body" | URL `/api/v1/billing/offers/o1`, method POST, body containing `stripe_price_id`, `grace_days` and `is_active` |
| billing-052 | api-created | "turns the unix-second `created` into an ISO createdAt" | `created: 1700000000` becomes `2023-11-14T22:13:20.000Z` and `offerId` is `o1` |
| billing-053 | api-resend | "resends a claim on the snake_case path and camel-cases the answer" | POST to `/api/v1/billing/accounts/a1/resend_claim`; answer `{ ok, accountId, expiresAt }` |
| billing-054 | api-redrive | "redrives with snake_case query params and maps the counts" with `includeProcessed` true and offset 5 | URL `/api/v1/billing/events/redrive?include_processed=true&offset=5`, method POST; `stillPending` 2 and `nextOffset` 5 |
| billing-055 | api-claim | "claims a purchase on /accounts/claim" | POST to `/api/v1/billing/accounts/claim`; answer `{ ok: true, ecosystemId: "e1", offerId: "o1" }` |
| billing-056 | api-claim-errors, api-offer-delete, api-events-paging | `claimPurchase`, `deleteOffer` and `listEvents` read from source (no test) | A rejecting fetcher's error propagates from `claimPurchase`; `deleteOffer` sends DELETE; `listEvents(200)` pages at 100 with `starting_after` and returns at most 200 rows |
| billing-057 | flag-update-first | `feature-flags.test.ts` "updates the flag in place when its row already exists, and does not create" | One call to `/api/v1/feature_flags/billing`, POST, body `{ ecosystem: "eco_1", enabled: true }` |
| billing-058 | flag-create-on-404 | "falls back to create on the update's 404, carrying the key in the body" | Two calls; the second to `/api/v1/feature_flags` with `ecosystem`, `key`, `enabled` and `description` |
| billing-059 | flag-rethrow | "rethrows any status other than 404 rather than creating a second row" with status 403 | Rejects with "nope" after exactly one call |

## Edge Cases

- **Null and empty**: An absent or empty URL path is the unselected group; an emptied days-until-due is null and an emptied grace period is 0; a null price amount reads "custom"; a null email reads "unknown" and a null stamp reads "—"; an empty ledger and an empty offers or payers list each have their own sentence. MUST.
- **Boundary**: Slug at most 128 characters, name and price and product ids at most 255, granted ecosystem id at most 36, day counts at most 2147483647; the ledger read is capped at 200 rows with at most 100 per request; the exact limits are accepted. MUST.
- **Concurrent access**: Switching payers while a resend is in flight drops the late result; two mounts of Setup on one page keep distinct caption ids; the redrive and resume buttons are disabled while one run is in flight; the module-level query client is shared across mounts, so tests clear it after each test. MUST.
- **Error states**: A 403 or 404 on a read is named, not shown as an empty list; a failed price read degrades to a text input; a saved flag whose refresh fails is reported as saved; a failed ledger re-read after a redrive does not read as a failed redrive; the context-read failure shows the workspace resolution error. MUST.
- **Offline**: The package has no offline mode. A lost network shows as a thrown error from the failing call and renders the sentence for that call; the warmer swallows its own failure and the Stripe member swallows a failed context reload (the failure still surfaces through the context's `isError`). SHOULD.
- **Ecosystem change**: Cache keys carry the ecosystem id, so two ecosystems visited in one session do not read each other's rows; the fetching members wait for the id rather than use a shared `billing:` bucket. MUST.
- **Missing flag row**: An ecosystem that has never had the `billing` flag has no row; the first switch-on creates it after the update 404s. MUST.
- **Claim failures**: The four server-side claim failures answer one 404, and the package does not tell them apart. MUST.
- **Unknown Stripe status**: `unknown` means the connection read threw; the pane says so and does not claim "Not connected". MUST.

## Configuration

`BillingGroup` props:

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `context` | `BillingContextResolution` | required | The injected resolution of `GET /billing/context` |
| `urlSelection` | `{ selectedId: string or null, onSelect }` | none | Omit for internal selection (hub and products embeds) |
| `renderSubLeaf` | function from member id to `{ leafId, onSelect }` | none | Cedes the segment below the member to the host so an offer, payer or integration is deep-linkable |

Pane props: `SetupPane` takes `context`, `onChanged` and an optional `onOpenStripe`; `OffersPane` and `PayersPane` take `ecosystemId` and an optional `leaf`; `EventsPane` takes `ecosystemId`; `PriceSelect` takes `value`, `onChange`, `prices`, `error` and `errorStatus`.

`BillingContextResolution`: `ecosystemId?`, `billingEnabled`, `canManage`, `stripeStatus` (`connected`, `not_connected` or `unknown`), `webhookPath?`, `isError` and `reload?`.

Constants: base path `/api/v1/billing`; flag path `/api/v1/feature_flags`; flag key `billing`; context cache prefix `billing:context`; ledger read size 200; ledger page size 100; default days until due on switching to invoicing 30; level ids `billing-group`, `billing-offers` and `billing-payers`.

Package: ESM, Apache-2.0, version 0.1.0; peers are `@adh-integrations/pane`, `@adh-sdk/auth`, `@adh-sdk/data`, `@adh-sdk/resource`, `@adh-sdk/ui`, next, react and react-dom; `lucide-react` is the one dependency. The package is classed as vocabulary, not mechanism, because its shapes are columns of adh's billing schema.

## Deep Linking

| Platform | URL Pattern |
|----------|-------------|
| Apple | Not applicable: no native app uses this package |
| Android | Not applicable: no native app uses this package |
| Web | A host route passes its catch-all segments to `parseBillingPath`: nothing, `<member>`, or `<member>/<entity>` for `stripe`, `offers` and `payers`, where member is `setup`, `stripe`, `offers`, `payers` or `events`; any other path is a 404 for the host to answer. The public claim page reads a `token` query parameter itself (`/claim?token=…`); the package owns only the call |

## Localization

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

## Accessibility Options

| Option | Behavior |
|--------|----------|
| Reduce Motion | The package adds no animation of its own |
| Increase Contrast | Not handled in this package; colours come from the host's tokens |
| Differentiate Without Color | Status, processing state and claim state carry text, so colour is never the only signal |

## Feature Flags

| Flag Key | Default | Description |
|----------|---------|-------------|
| `billing` | off until set (an ecosystem with no row reads `billingEnabled` false) | The per-ecosystem kill switch the Setup member writes through `setEcosystemFlag`; "Sell offers through Stripe and track who is paying." is the description stamped when its row is first created |

The package itself has no other flags. The flag is evaluated by the server, which the pane texts say is not exempted for platform admins.

## Analytics

| Event | Properties | When |
|-------|-----------|------|
| none | n/a | The source emits no analytics events |

## Privacy

- **Data collected**: Offer definitions (slug, name, description, Stripe price and product ids, collection and lapse settings), and read-only payer details the server returns (payer email, Stripe customer, checkout session and subscription ids, period and claim times), sent to and from the billing API. No Stripe key is handled here: it is entered in the integrations pane.
- **Storage**: Nothing is stored in the browser by this package; rows live in the shared query cache for the session and the cache is cleared between tests only.
- **Transmission**: Only to the host's own `/api/v1/billing` and `/api/v1/feature_flags` endpoints through the authenticated fetchers.
- **Retention**: None in the package; a deleted offer is a server-side tombstone and its slug is freed.
- **claim-token-handling**: `claimPurchase` posts the claim token in a JSON request body through the authenticated fetcher and does not store or log it; the source comment makes the caller responsible for keeping the token across a sign-in redirect, and the token's lifetime and revocation belong to the backend, not to this package.

## Logging

Subsystem: not applicable (web) | Category: `billing`

The package has no logger. Failures are shown as text beside the control that raised them, and read failures are filed by the data layer's own error reporting where `reportErrors` is left on (the context read) and are not filed where it is off (offers, prices, accounts and events).

| Event | Level | Message |
|-------|-------|---------|
| Any failure | error | Shown on screen; nothing is written to a log by this package |

## Platform Notes

- **SwiftUI**: Not applicable: Apple apps do not use this package. A port would put the context, offers, accounts and ledger in `@Observable` models, draw the five members with `NavigationSplitView`, and keep the same wire shapes; the gates, the 403 and 404 sentences and the validation rules carry over unchanged.
- **Compose**: Not applicable: this package is not used on Android. A port would use a `ViewModel` exposing `StateFlow` for the context and each list, a list-detail scaffold for the rail, and a snackbar or inline text for the failure sentences.
- **React/Web**: The source platform. `BillingGroup` and the panes are client components (each pane file carries `'use client'`, and the built barrel chunk keeps it); `./parse` is directive-free and `./context` and `./claim` are separate entries so a host route, shell or public page does not pull the panes. Tailwind classes come through `sources.css`, which the host imports once and which chains the resource and integrations pane styles. Follow WCAG 2.1 AA for contrast and focus. The Stripe member is the integrations pane, described by the [adhintegrations pane recipe](cookbook:e5c0d856-2aa0-45f3-b171-c548098fbdfb/fe75c37d-af15-4409-8a51-fb9a8d87d88d).
- **AppKit / UIKit**: Not applicable: Apple apps do not use this package. A native port starts from an `NSSplitViewController` or `UISplitViewController` with a source list of the five members and form views (`NSForm`, `UITableView` grouped) for Setup and the offer editor.
- **WinUI 3**: Build the rail as a `NavigationView` with five `NavigationViewItem`s (Setup, Stripe, Offers, Payers, Events) and a `Frame` for the detail, with `IsPaneOpen` bound to the host. Setup is a `StackPanel` of three `Expander`s holding a `ToggleSwitch` (named by `AutomationProperties.LabeledBy` pointing at its caption `TextBlock`), a status `TextBlock` with a `Button`, and a `TextBox` with `IsReadOnly` plus a copy `Button`. Offers is a `ListView` beside an editor of `TextBox`, `ComboBox` and `NumberBox` (with `Minimum` 0) controls where the days field has `Visibility` bound to the collection method; the price picker degrades to a `TextBox` with a `TextBlock` reason when its read fails. Payers is a `ListView` plus read-only labelled `TextBlock`s and one `Button` that shows an `InfoBar` (`Severity` Success or Error) for the resend outcome. Events is a `ListView` with a `Button` and an `InfoBar` for the counts. Gate failures use an `InfoBar` in place of the rail, and a disabled control keeps its reason in `ToolTipService.ToolTip` and `AutomationProperties.HelpText`.

## Reference Implementations

| Platform | Location | Conformance |
|----------|----------|-------------|
| web | `packages/web/packages/billing/src/` | confirmed (1.0.0) |

## Design Decisions

**Decision**: The rail takes an injected context resolution instead of reading the context itself.
**Rationale**: Three hosts fetch the context from three places while the gate (error, not manageable, in flight) must be one decision, not three.
**Approved**: pending

**Decision**: The group is not gated on `billingEnabled`, and it renders the rail while the context is in flight.
**Rationale**: Turning billing on is the first thing Setup is for; a gate on the flag is a dead end with nothing to click. Only the panes that fetch wait for the ecosystem id, because their cache keys would otherwise share a common bucket between two ecosystems.
**Approved**: pending

**Decision**: Stripe, Offers and Payers receive the sub-leaf only when the host passed `renderSubLeaf`.
**Rationale**: With no host segment the group hands members a truthy local sentinel with a null id and a no-op setter, and each pane chooses URL-driven mode by that object's truthiness, which pinned the rows at "nothing selected" on the hub and products mounts.
**Approved**: pending

**Decision**: The Stripe member mounts the integrations pane and billing owns no credential code; Setup reports the connection and never edits it.
**Rationale**: Two edit surfaces for one credential is what the design avoids; setting Stripe up here or under Integrations writes the same provider record through the same routes.
**Approved**: pending

**Decision**: `stripeStatus` has three states, and `unknown` is not shown as "Not connected".
**Rationale**: `unknown` means the connection read threw (typically a missing or rotated server encryption key); calling it "Not connected" sends the operator to re-paste a key that was never the problem.
**Approved**: pending

**Decision**: A failed read is named by its status and never rendered as an empty list; a failed price read degrades to a text input.
**Rationale**: For most members a 403 on payers, offers and events is the ordinary answer, and "nobody has bought anything" or an empty price select would be a confident claim the reader cannot disprove, and the select cannot hold an id the operator already has.
**Approved**: pending

**Decision**: Offer write bodies are built key by key from twelve fields, and the form restates the table's CHECK constraints and column widths.
**Rationale**: The server's body schemas strip unknown keys silently and accept the ecosystem id, so only an explicit literal keeps passengers out; the database constraint violations otherwise surface as a 500 naming a constraint the operator never saw. The database remains the authority.
**Approved**: pending

**Decision**: Setting a feature flag is update-then-create, and any status other than 404 is rethrown.
**Rationale**: The routes are split so a "new flag" with an existing key is a visible 409; turning a never-used flag on therefore needs the update to 404 first, and a 403 must not be retried as a create.
**Approved**: pending

**Decision**: Setup, Payers and the Stripe row are built by hand rather than as `Field`.
**Rationale**: A `Field` wraps its content in a label that forwards a click on inert text to its first button, which here would toggle billing, copy the endpoint or mail a customer a second claim link.
**Approved**: pending

**Decision**: The redrive is never looped, and its resume offset survives a failure; the ledger re-read sits outside the redrive's error handling.
**Rationale**: A redrive can mint and email claim links, so repeating it is the operator's action; a failed re-read is a stale table, not a failed redrive, and reporting it as one invites a costly retry.
**Approved**: pending

**Decision**: The package has four entries, with the parser directive-free.
**Rationale**: The barrel is one bundled module, so importing any export pulls all five panes and the integrations pane; a route that must answer 404, a shell that must decide what to render and the public claim page each get their own entry.
**Approved**: pending

**Decision**: The claim call does not distinguish failure causes.
**Rationale**: The backend answers one 404 for four failure modes because telling them apart tells a prober which tokens exist, and none is actionable by the claimant.
**Approved**: pending

## Compliance

| Check | Status | Category |
|-------|--------|----------|
| should-separate-ui-logic-and-data ([adc.principle.separation-of-concerns](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/1357be12-5a58-4143-a570-849c114770c5)) | passed | Best Practices |
| must-unit-test-business-logic ([adc.guideline.implementing.testing.testing](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/42220186-4305-45cd-8e7d-a8d1172b6fbd)) | partial | Best Practices |
| should-return-typed-errors ([adc.principle.fail-fast](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/425271ea-92b6-4df6-9a83-94795f1be377)) | passed | Best Practices |
| must-fully-support-screen-readers ([adc.guideline.implementing.accessibility.accessibility](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/3d970d6a-2d71-48f3-9f84-69c1d823d6e8)) | passed | Accessibility |
| must-show-progress-past-200ms ([adc.guideline.implementing.ui.always-show-progress](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/8d52028b-d358-4965-93a1-030fc8405068)) | passed | Performance |

The wire client, the feature-flag client, the URL grammar, the context hook, the offer rules, the price helpers and the five panes are separate modules, and the panes share no logic beyond the types and the format helper, so separation of concerns passes. Tests cover the wire mappers, the flag client, the parser, the warmer, the exports, the offer rules, the price helpers, PriceSelect, SetupPane, PayersPane (load errors only) and BillingGroup; the status is partial because `OffersPane.tsx`, `EventsPane.tsx`, `claim.ts` and the `useBillingContext` hook itself have no test of their own, and PayersPane's resend flow is untested. Every failure path in the source shows its message or hands it to the caller, or is swallowed where the source comment names the other surface that reports it, so explicit error handling passes. Screen-reader support passes through the named switches, the labelled copy button, the decorative icons hidden from assistive technology and the error line that announces. Reads show "Loading…" and writes disable their control while in flight, so progress indication passes.

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.1 | 2027-01-01 | Mike Fullerton | Compliance cites guideline rules in place of the retired compliance checks |
