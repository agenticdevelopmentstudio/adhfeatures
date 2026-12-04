
`ProductsFeature` props:

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `basePath` | string | required | Where the feature is mounted (the hub's `/<slug>/products`, the products site's workspace base) |
| `workspaceSlug` | string | required | The workspace whose owned ecosystems are the list, and the owner every per-product pane binds writes to |
| `workspace` | the ecosystems feature's `workspace` type | none | The workspace as the host holds it, naming the organization's row on first render |
| `activeTopic`, `activeEcoId`, `activeLeafId`, `activeMemberEntityId` | string | none | The URL selection: topic, product, leaf and the fifth segment (the inner entity of an open group member) |
| `renderFeaturePanel` | function from feature and options to node | required | The panes for `HOST_RENDERED_TOPIC_IDS` |
| `renderTransfer` | function | none | Transfer Ownership for an open bucket or application; omitted means no section |
| `renderTransferOwnership` | function from `{ id, identifier }` to node | none | Transfer Ownership for the product on its Settings topic; omitted means no section |
| `labels` | `{ singular, plural }` | Product and Products | What one entry is called (the hub passes Ecosystem and Ecosystems) |

`ApplicationsGroup` props: `ecosystemId?`, `title?`, `leaf?`, `subLeafFor?`, `helpFor` and `renderTransfer?`. `GamingGroup` props: `part` (`gaming` or `gamification`), `ecosystemId?`, `leaf?`, `subLeafFor?` and `helpFor`. `GamingSettingsPane` props: `ecosystemId?` and `help?`. `productTopicPaneRenderer` takes `workspaceSlug`, optional `renderTransfer` and optional `basePath`; `sitesPathFromLeaf` and `navigateSitesLeaf` are exported from `ProductsFeature.tsx` for tests and are not re-exported from the barrel.

Constants: the rail `PRODUCT_TOPICS` (thirty topics), `PRODUCT_TOPIC_ALIASES`, `PRODUCT_MEMBER_MOVES`, `HOST_RENDERED_TOPIC_IDS`, `PLACEHOLDER_TOPIC_IDS`, `CONSOLE_MOVED_TOPIC_IDS`, `CONSOLE_KEPT_USERS_MEMBERS`, the hub-data types `personal` and `organization`, the warm path segment `products`, the group level ids `ecosystem-gaming` and `ecosystem-gamification`, and the feature key `gaming` on the switch.

Package: ESM, Apache-2.0, version 0.1.0; `lucide-react` is the one dependency; peers are `@adh-integrations/pane` and these `@adh-sdk/` packages: `adh`, `adh-ecosystem-panes`, `adh-sites`, `auth`, `authentication`, `data`, `ecosystem-config`, `ecosystems`, `games`, `gamification`, `resource` and `ui`, plus next, react and react-dom. The package is classed as vocabulary, not mechanism, because it carries the hub concept of a Product and composes adh vocabulary packages (its `comment:tier` says it must carry the `adh-` prefix for the boundary guard, a comment written when the directory was `adh-products`).

