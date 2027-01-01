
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

