
**Decision**: The topic rail, its icons, its help copy and the topic-to-pane switch live in one package that both hosts mount.
**Rationale**: Two hosts rendering "Products" from two copies of the switch is two features with one name; each host passes only what is its own (where it is mounted, the workspace and the seams it can answer).
**Approved**: pending

**Decision**: The rail is plain data in its own directive-free entry, `./topics`.
**Rationale**: The barrel is a client module and the build hoists that directive over its chunk, so a Server Component that only needs a topic's id or label would otherwise pull the feature onto the client.
**Approved**: pending

**Decision**: The package is classed as vocabulary, while the ecosystem machinery stays in `@adh-sdk/ecosystems`.
**Rationale**: A Product is a hub concept, not ecosystem machinery; keeping the machinery apart lets a host that is not adh mount it. The package's `comment:tier` says that because it composes `@adh-sdk/adh-ecosystem-panes` and `@adh-sdk/adh`'s help store, both vocabulary, it sits on the vocabulary side of adhsdk's boundary line, in its own tier in `.abstractr.json`.
**Approved**: pending

**Decision**: The pane switch returns null for the topics it does not own and answers placeholders itself.
**Rationale**: Null is the decline that routes a topic to the host's `renderFeaturePanel`; the placeholder list stays off that seam so two hosts do not write the same "coming soon" for each of six topics, and a test asks the real switch which ids it claims so a removed case fails loudly instead of rendering the raw topic id.
**Approved**: pending

**Decision**: `HOST_RENDERED_TOPIC_IDS` is exported data and `renderFeaturePanel` is a required prop.
**Rationale**: Those topics are on the rail unconditionally, so a host that omitted the seam would ship blank surfaces with nothing to say so, and the list is the only way a host learns what it will be asked for.
**Approved**: pending

**Decision**: Every topic but Settings and Product site stands on exactly one catalog feature, and none stands on a feature that comes with another.
**Rationale**: The feature manager draws a row only while the product holds its feature, so every drawn row is a ticked row in the dialog and a new product shows Settings and Product site alone; a feature that comes with another has no row to tick.
**Approved**: pending

**Decision**: Once a product's console is live, Product roles, Sign-up list and Sets leave the hub, and Users narrows to Email Signup and Authentication.
**Rationale**: The console runs the people but has no page for waitlists or sign-in settings, so dropping the whole Users row would leave those two nowhere; an unknown or failed site read keeps every pane so a slow read never hides a surface.
**Approved**: pending

**Decision**: Product site is typed to `product` alone and named for no feature.
**Rationale**: Every product is given an address when made, so the row is structural, but the backend answers 404 for any other ecosystem type, so on a personal, organization or container ecosystem the pane could never load.
**Approved**: pending

**Decision**: Applications is one list, and retired addresses are forwarded with replace.
**Rationale**: The row must not open onto a second list holding an "Applications" entry; opening an application opens everything about it. Replace, not push, so Back still leaves rather than bouncing into the redirect.
**Approved**: pending

**Decision**: Gaming and Gamification are two rows, each a host-owned group whose members follow the realm's mode, which defaults to `none` while loading.
**Rationale**: The ecosystems feature's own group machinery is static by design, and teaching it gaming config would put gaming knowledge in a package that has none; defaulting to `none` means the common case, a product that is not a game, renders right the first time and never flashes the full list.
**Approved**: pending

**Decision**: The Gaming switch is a feature switch, and Gaming settings shows no mode dropdown.
**Rationale**: The realm's mode follows the product's features and is set by the backend when a feature is added or removed, so the switch adds or removes the feature (the same write as Manage features) and the pane reads the resulting mode only to decide what else to show.
**Approved**: pending

**Decision**: The realm config loader is copied in `GamingGroup` and `GamingSettingsPane`, sharing only the cache key.
**Rationale**: The games package keeps its loader package-internal and exports only the cache key; sharing the key points all three readers at one entry so a mode change reaches the rail, the pane and the realm section together.
**Approved**: pending

**Decision**: The Sites topic waits for, and answers, the manager flag itself and never declines.
**Rationale**: The pane gate renders a pane while the ecosystem's row is still loading and ADH Sites takes a named ecosystem as its manager's, so a plain member deep-linking in would get the manager's controls and a wall of 403s; declining would fall through to the host's panel for Sites, which is the workspace's Sites.
**Approved**: pending

**Decision**: Rail icons are copied from the hub's feature table, not imported.
**Rationale**: The hub's table lives in the hub site, which is not a package and cannot be imported here, so the two copies match today by hand and a glyph changed in one is not noticed in the other.
**Approved**: pending

