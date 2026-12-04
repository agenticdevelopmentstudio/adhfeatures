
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

