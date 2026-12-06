
### Packaging and entries

- **pkg-exports**: The package MUST export `.`, `./topics` and `./sources.css`, and `./topics` MUST resolve under its `development` target to `src/topics.ts`, a file that exists.
- **pkg-topics-entry**: The build MUST emit two entries, `src/index.ts` and `src/topics.ts`, so that importing the rail does not load the feature.
- **pkg-barrel-values**: The barrel MUST export `ProductsFeature`, `PRODUCT_TOPIC_CONFIGS`, `ApplicationsGroup`, `warmProducts`, `PRODUCT_TOPICS`, `HOST_RENDERED_TOPIC_IDS`, `visibleProductTopics`, `runAtProductSite`, `CONSOLE_MOVED_TOPIC_IDS` and `CONSOLE_KEPT_USERS_MEMBERS` as values, and `ProductsFeatureProps`, `ProductSiteRailState` and `ProductTopicId` as types.
- **pkg-barrel-omits**: The barrel MUST NOT export `GamingGroup`, `GamingSettingsPane`, `PLACEHOLDER_TOPIC_IDS`, `PRODUCT_TOPIC_ALIASES` or `PRODUCT_MEMBER_MOVES`; `./topics` MUST export the last three.
- **pkg-topics-server-safe**: `topics.ts` MUST import nothing, so that a Server Component can read it.
- **pkg-styles**: `sources.css` MUST add this package's `src` and `dist` as Tailwind sources and MUST NOT register any sibling package's sources, so a host imports each sibling's `sources.css` itself.
- **pkg-test-preset**: The package's vitest configuration MUST be the `featureVitest()` preset with no overrides.

### Rail data (./topics)

- **topics-list**: `PRODUCT_TOPICS` MUST list thirty topics in this order by id: `notebook`, `docs`, `research`, `projects`, `narratives`, `teams`, `storage`, `integrations`, `messaging`, `applications`, `dashboards`, `invitations`, `roles`, `signup-list`, `sets`, `product-site`, `gaming`, `gamification`, `feature-flags`, `server-bags`, `sync`, `billing`, `communities`, `devices`, `domains`, `education`, `notifications`, `sites`, `stores`, `settings`.
- **topics-labels**: The labels MUST be Notes, Documents, Research, Planning, Narratives, Teams, Storage, Integrations, Messaging, Applications, Dashboards, Users, Product roles, Sign-up list, Sets, Product site, Gaming, Gamification, Feature flags, Server bags, Offline sync, Billing, Communities, Devices, Domains, Education, Notifications, Sites, Stores and Settings, in the order of `topics-list`.
- **topics-dividers**: `dividerAfter` MUST be true for `dashboards` and `stores` and false for every other topic.
- **topics-last-settings**: The last topic MUST be `settings`, which names no feature.
- **topics-features-one**: Every topic except `product-site` and `settings` MUST name exactly one catalog feature in `features`.
- **topics-structural-rows**: `product-site` and `settings` MUST be the only topics with no `features` key, so the feature manager draws them for every product.
- **topics-no-included-features**: No topic MUST name a feature that comes with another feature (`storage-access-tokens`, `user-authentication`, `email-signup`, `signin-apps`), because the Manage features dialog lists no row for it.
- **topics-users-features**: `invitations`, `roles`, `signup-list` and `sets` MUST each name the `users` feature, and `invitations` MUST carry the label Users.
- **topics-hub-data-types**: `notebook`, `docs`, `research`, `projects` and `narratives` MUST carry `types` of `personal` and `organization`, and stand on the catalog keys `notes`, `documents`, `research`, `planning` and `narratives` in that order.
- **topics-teams-type**: `teams` MUST carry `types` of `organization` alone and the `teams` feature.
- **topics-product-site-type**: `product-site` MUST carry `types` of `product` alone.
- **topics-typed-set**: The topics carrying `types` MUST be exactly the five hub-data rows, `teams` and `product-site`, in that order.
- **topics-id-type**: `ProductTopicId` MUST be the union of the ids of `PRODUCT_TOPICS`.
- **seam-host-rendered**: `HOST_RENDERED_TOPIC_IDS` MUST be the ten ids `notebook`, `docs`, `research`, `projects`, `narratives`, `teams`, `dashboards`, `billing`, `all-data` and `email-signup`.
- **seam-host-real-ids**: Every id in `HOST_RENDERED_TOPIC_IDS` MUST be a `PRODUCT_TOPICS` id except `all-data` and `email-signup`, which are members of the Storage and Users groups.
- **seam-no-unowned**: Every `PRODUCT_TOPICS` id MUST be claimed by the package's pane switch, be in `HOST_RENDERED_TOPIC_IDS`, or be one of `storage`, `invitations` and `settings`, which the ecosystems feature renders itself.
- **seam-no-double-claim**: The pane switch MUST NOT claim any id in `HOST_RENDERED_TOPIC_IDS`.
- **seam-placeholders**: `PLACEHOLDER_TOPIC_IDS` MUST be `communities`, `devices`, `domains`, `education`, `notifications` and `stores`, each a `PRODUCT_TOPICS` id, and none in `HOST_RENDERED_TOPIC_IDS`.
- **seam-sites-not-listed**: `sites` MUST be in neither `PLACEHOLDER_TOPIC_IDS` nor `HOST_RENDERED_TOPIC_IDS`, because the package renders it.
- **aliases-map**: `PRODUCT_TOPIC_ALIASES` MUST map `signin-apps` to `applications` and `admin-site` to `product-site`, and MUST NOT map `auth`.
- **member-moves-map**: `PRODUCT_MEMBER_MOVES` MUST map `authentication.signin-apps` to `applications` and `gaming.catalog`, `gaming.levels` and `gaming.custom-events` to `gamification`, and MUST hold no entry for `invitations` and none for `authentication.auth`.
- **moves-target-topics**: Every alias target and every non-null member-move target MUST be a `PRODUCT_TOPICS` id.
- **console-moved-ids**: `CONSOLE_MOVED_TOPIC_IDS` MUST be `invitations`, `roles`, `signup-list` and `sets`, and `CONSOLE_KEPT_USERS_MEMBERS` MUST be `email-signup` and `auth`.
- **console-run-at-site**: `runAtProductSite` MUST be true exactly when the site is defined, its `consoleLive` is true and the topic id is in `CONSOLE_MOVED_TOPIC_IDS`.
- **console-unknown-keeps-all**: `visibleProductTopics` MUST return every topic, in order, when the site is undefined and when `consoleLive` is false.
- **console-live-filter**: With `consoleLive` true, `visibleProductTopics` MUST drop `roles`, `signup-list` and `sets` and keep every other topic in order, including `product-site`.
- **console-live-users**: With `consoleLive` true, `visibleProductTopics` MUST keep `invitations` with `members` set to `CONSOLE_KEPT_USERS_MEMBERS`, and MUST give it no `members` key while the console is not live or unknown.

### Pane switch (productTopicPaneRenderer)

- **render-claims**: `productTopicPaneRenderer` MUST return a pane for `applications`, `integrations`, `messaging`, `tokens`, `feature-flags`, `server-bags`, `sync`, `gaming`, `gamification`, `buckets`, `access`, `users`, `roles`, `signup-list`, `sets`, `product-site`, `auth` and `sites`.
- **render-placeholder**: It MUST return the Coming soon pane for every id in `PLACEHOLDER_TOPIC_IDS`.
- **render-decline**: It MUST return null for every other id, so the ecosystems feature hands the id to the host's `renderFeaturePanel`.
- **render-before-resolve**: A topic the switch claims MUST return an element and not null when `ecosystemId` is undefined, because null reads as a decline.
- **render-keyed**: The `sync`, `roles`, `signup-list`, `sets` and `product-site` panes, and the ADH Sites feature once mounted for a manager, MUST be keyed on the ecosystem id, so a selection does not survive a switch to another product.
- **render-help**: Panes MUST receive help copy from the unified help store under `ecosystems/<key>`: `integrations`, `messaging`, `feature-flags`, `server-bags`, `sync`, `access`, `users`, `signup-list`, `sets`, `product-site`, `applications`, `gaming/settings`, with `schemas` for the `buckets` member and `client-auth` for the `auth` member.
- **render-tokens-owner**: The `tokens` pane MUST be given the ecosystem id and the workspace slug, so an organization workspace lists and mints the organization's tokens for the product.
- **render-auth-link**: The `auth` pane MUST be given a Sign-up list link of the base path, the ecosystem id and `signup-list` joined by slashes when both the base path and the ecosystem id are present, and no link otherwise.
- **render-transfer**: `renderTransfer` MUST reach the Applications and Buckets panes and no others.
- **render-product-name**: The `product-site` pane MUST be given the open ecosystem's name as `productName`.
- **render-sites-wait**: The `sites` topic MUST render a "Loading…" empty state when `ecosystemId` is missing or `canManage` is undefined.
- **render-sites-not-manager**: The `sites` topic MUST render an empty state titled "You don't manage this ecosystem's sites", described "Its sites are managed by the people who manage the ecosystem.", when `canManage` is false, and MUST NOT decline to the host.
- **render-sites-feature**: The `sites` topic MUST mount ADH Sites with the workspace slug, the ecosystem id, the path from `sitesPathFromLeaf` and a `navigate` through `navigateSitesLeaf` when `canManage` is true.
- **sites-path-read**: `sitesPathFromLeaf` MUST answer an empty list for an absent or null first segment, a one-element list for a first segment alone, and a two-element list when the segment below the first is also set, asking for that segment by the first segment's id.
- **sites-path-navigate**: `navigateSitesLeaf` MUST select null on the leaf for an empty path, select the first segment on the leaf for one segment, and select the second segment on the sub-leaf of the first for two segments when a sub-leaf lookup exists.
- **coming-soon**: The Coming soon pane MUST show the topic title as a heading only when the detail strip has not taken it, the text "Coming soon", and "<title> for this product will be configured here."
- **rail-icons-total**: Every `PRODUCT_TOPICS` topic MUST have an icon in `PRODUCT_TOPIC_CONFIGS`.
- **rail-config-order**: `PRODUCT_TOPIC_CONFIGS` MUST carry the topics' ids, labels and `dividerAfter` values in `PRODUCT_TOPICS` order, with `features` and `types` carried through for the topics that have them and `types` absent for the others.
- **rail-help**: Each `PRODUCT_TOPIC_CONFIGS` entry MUST take its description from the help store under `ecosystems/<topic id>`.

### Feature component (ProductsFeature)

- **feature-listfirst**: `ProductsFeature` MUST mount the ecosystems feature in `listFirst` mode.
- **feature-labels**: `ProductsFeature` MUST label entries Product and Products unless the host passes `labels`.
- **feature-passthrough**: `ProductsFeature` MUST pass `basePath`, `workspaceSlug`, `workspace`, `activeTopic`, `activeEcoId`, `activeLeafId`, `activeMemberEntityId`, `renderFeaturePanel`, `renderTransferOwnership` and the unified help lookup to the ecosystems feature unchanged, together with `PRODUCT_TOPIC_ALIASES` as `topicAliases` and `PRODUCT_MEMBER_MOVES` as `memberMoves`.
- **feature-console-filter**: `ProductsFeature` MUST read the open product's site and pass the rail through `visibleProductTopics`, treating a site that has not answered as unknown.
- **feature-pane-stable**: `ProductsFeature` MUST give the ecosystems feature the same pane renderer across renders while `workspaceSlug`, `renderTransfer` and `basePath` are unchanged.
- **feature-host-panels-required**: `renderFeaturePanel` MUST be a required prop, because the topics in `HOST_RENDERED_TOPIC_IDS` are on the rail unconditionally.

### Idle warmer (warm)

- **warm-key**: `warmProducts` MUST write the workspace's owned ecosystem list under the ecosystems list key for the base path of the context's route root plus `/products`, where the route root is the context's `basePath` or `/<slug>`.
- **warm-loader**: `warmProducts` MUST read the owned list for the context's slug through the workspace list call and MUST NOT call the manageable list.
- **warm-other-keys**: `warmProducts` MUST NOT write the key of a different route root.
- **warm-never-throws**: `warmProducts` MUST resolve to undefined when the loader rejects and MUST leave no failed entry behind.

### Applications row (ApplicationsGroup)

- **apps-one-list**: `ApplicationsGroup` MUST render the applications pane alone, with no group rail and no trailing second list.
- **apps-pane-props**: It MUST pass the applications pane the ecosystem id, the title, the `ecosystems/applications` help and `renderTransfer`.
- **apps-old-list-ids**: A leaf id of `settings`, `signin-apps` or `auth` MUST select null on the leaf with replace, so Back still leaves, and MUST show the pane with no application selected.
- **apps-old-list-no-sublookup**: For those three ids it MUST NOT ask for the sub-leaf.
- **apps-old-apps-member**: A leaf id of `apps` MUST select the sub-leaf's id (null when the host passed no sub-leaf lookup) on the leaf with replace, and MUST show the pane with that application selected.
- **apps-old-app-settings**: An application leaf whose sub-leaf id is `settings` MUST select the application's id on the leaf with replace.
- **apps-current-address**: An application leaf with no old sub-leaf MUST NOT cause any selection.

### Gaming and Gamification rows (GamingGroup)

- **gg-group-shell**: `GamingGroup` MUST render one stack group titled "Gaming" or "Gamification" by `part`, with level id `ecosystem-gaming` or `ecosystem-gamification`.
- **gg-selection**: It MUST open the member named by the leaf's id (null when no leaf) and route selection through the leaf's `onSelect`, doing nothing when there is no leaf.
- **gg-gamification-members**: The Gamification row MUST list `catalog`, `levels`, `custom-events` and `settings` in that order, whatever the realm's mode.
- **gg-gaming-not-game**: The Gaming row MUST list `settings` alone while the realm's mode is not `game`, including `none` and `gamification`.
- **gg-gaming-game**: The Gaming row MUST list `engine`, `content`, `connections`, `effects` and `settings` in that order when the mode is `game`, with none of Gamification's members.
- **gg-settings-last**: `settings` MUST be the last member of both rows.
- **gg-mode-default**: The mode MUST read `none` while the realm config is loading, failed or absent, so the Gaming row never shows the full list before collapsing.
- **gg-lists**: `content`, `connections` and `effects` MUST lead to a list.
- **gg-sub-leaf**: Content, Connections and Effects MUST be handed their sub-leaf only when the host passed `subLeafFor`, and undefined otherwise.
- **gg-settings-description**: The Gaming settings member MUST read "Surfaces, seasons and the game's status." in mode `game` and "This product's gaming settings." otherwise.
- **gg-settings-panes**: The Gamification settings member MUST mount the gamification settings pane, and the Gaming settings member MUST mount `GamingSettingsPane` with the `ecosystems/gaming/settings` help.
- **gg-load-forbidden**: A 403 on the realm config read MUST throw an error reading "You don't have access to this product's gaming settings." and MUST NOT be reported as an incident; the group draws no error text itself, so the mode stays `none`.
- **gg-load-other**: Any other failure of the realm config read MUST be reported through the auth error reporter with feature `gaming-group` and step `load`, then rethrown as the error itself or, for a non-error value, "Failed to load this product's gaming settings."
- **gg-load-quiet**: The realm config read MUST pass `reportErrors` false and read under the games package's shared realm config cache key, so the group, the settings pane and the realm pane see the same entry.

### Gaming settings pane (GamingSettingsPane)

- **gs-no-dropdown**: `GamingSettingsPane` MUST NOT render a "Gaming support" field or any combobox, because the mode follows the product's features.
- **gs-switch-first**: It MUST render the Gaming feature switch first, always, labelled "Gaming".
- **gs-switch-description**: The switch's description MUST say that turning it on gives the product a game and gamification and backfills existing members, and that turning it off keeps the game's configuration, deletes nothing and resumes the same game when turned back on.
- **gs-switch-reread**: When the switch applies, the pane MUST re-read the realm config and write it to the shared cache, doing nothing when no ecosystem id is present.
- **gs-loading**: While the mode is unknown and no load error exists, the pane MUST show "Loading…".
- **gs-load-error**: A failed realm config read MUST be shown in the pane's error text.
- **gs-mode-none**: In mode `none` the pane MUST show "This product has no gaming. Turn Gaming on above, or add Gamification under Manage features." and MUST NOT render the realm settings.
- **gs-realm-section**: In mode `gamification` and `game` the pane MUST render the realm settings after the switch.
- **gs-game-section**: In mode `game` only, the pane MUST render the game's operational fields after the realm settings, and in mode `gamification` it MUST NOT.
- **gs-one-bar**: The pane MUST present one Save control for all of its sections.
- **gs-game-draft**: The operational fields section MUST resolve the product's one game, edit a draft of it and treat structurally equal inputs as not dirty.
- **gs-game-save**: Saving MUST send the whole normalized game input to the game update call, write the result to the game cache under the ecosystem id, and commit the draft.
- **gs-game-save-guard**: Saving MUST do nothing when the ecosystem id, the game or the draft is missing or the draft fails validation, and a validation error MUST block save with that reason.
- **gs-game-save-forbidden**: A 403 on save MUST be rethrown as "You don't have access to change this game's settings." and MUST NOT be reported.
- **gs-game-save-other**: Any other save failure MUST be reported with feature `gaming-settings` and step `save-game`, then rethrown with its message or, for a non-error value, "Failed to save this game's settings."
- **gs-game-load**: The operational fields section MUST show the game's load error and, until a draft exists and no load error exists, "Loading…".
- **gs-names-not-here**: The pane MUST NOT render the product's name, slug or description.

