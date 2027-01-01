---
title: "Products"
type: ingredient
version: 2.0.1
status: review
language: en
created: 2026-12-03
modified: 2027-01-01
author: mfullerton
copyright: 2026 mfullerton
license: MIT
summary: "The Products feature: the ecosystems feature presented as Products, with adh's topic rail as data, the pane each topic opens, the Applications and Gaming groups, the console-aware rail filter and the idle warmer."
platforms:
  - typescript
  - web
tags:
  - products
  - ecosystems
  - topics
  - rail
  - web
depends-on: []
related:
  - e5c0d856-2aa0-45f3-b171-c548098fbdfb/fe75c37d-af15-4409-8a51-fb9a8d87d88d
  - eb43aec5-c57d-48c2-acc5-f3ebae99aec1/2cb51edd-84c5-448a-a5dc-134d3f8b6c1c
references:
  - packages/web/packages/products/package.json
  - packages/web/packages/products/sources.css
  - packages/web/packages/products/tsup.config.ts
  - packages/web/packages/products/vitest.config.ts
  - packages/web/packages/products/src/index.ts
  - packages/web/packages/products/src/ProductsFeature.tsx
  - packages/web/packages/products/src/topics.ts
  - packages/web/packages/products/src/warm.ts
  - packages/web/packages/products/src/ApplicationsGroup.tsx
  - packages/web/packages/products/src/GamingGroup.tsx
  - packages/web/packages/products/src/GamingSettingsPane.tsx
approved-by: ""
approved-date: ""
id: 7662b73b-7d6e-4ba3-867d-bf3c168828cd
---

# Products

## Overview

`@adh-features/products` is the Products feature of the adh platform. A Product is what adh calls an ecosystem, and this package is that presentation: `@adh-sdk/ecosystems`' `EcosystemsFeature` in `listFirst` mode with Product labels, adh's own topic rail laid over it, and the pane each of those topics opens. The ecosystem machinery stays in `@adh-sdk/ecosystems`, where a host that has never heard of adh can still mount it; this package is the adh vocabulary over it. It has no server and no HTTP client of its own: every read and write is made by a pane it composes or by an `@adh-sdk/*` data call.

It holds seven things. `ProductsFeature` is the React component a host mounts, with `PRODUCT_TOPIC_CONFIGS` (the rail with each topic's icon and help copy resolved). `topics.ts` is the rail as plain data: `PRODUCT_TOPICS`, the old-address maps, the two seam lists (`HOST_RENDERED_TOPIC_IDS`, `PLACEHOLDER_TOPIC_IDS`) and the console filter (`visibleProductTopics`, `runAtProductSite`). `ApplicationsGroup` is the Applications row, one list of applications that also forwards retired addresses. `GamingGroup` builds the Gaming and Gamification rows, whose members depend on the realm's mode. `GamingSettingsPane` is the Gaming settings member. `warmProducts` is the idle warmer for the rail item's first read. `productTopicPaneRenderer` is the switch from topic id to pane.

It exists because two hosts mount "Products": the hub at `/<workspace>/products` and the products site at its home route. Two hosts building it from two copies of one topic switch would be two features with one name, so the switch, the rail, the icons and the help copy live here, and each host passes only what is its own: where it is mounted, the workspace, and the seams it can answer (`renderFeaturePanel`, `renderTransfer`, `renderTransferOwnership`, `labels`).

The package has three entries: the barrel (`.`), `./topics` and `./sources.css`. The barrel is a client module end to end (the feature composes client panes, and the build hoists the directive over its chunk). The rail is plain data, so `./topics` is its own directive-free entry that a Server Component can import to read a topic's id or label without loading the feature onto the client.

The Integrations topic mounts the integrations pane described by the [adhintegrations pane recipe](cookbook:e5c0d856-2aa0-45f3-b171-c548098fbdfb/fe75c37d-af15-4409-8a51-fb9a8d87d88d). The Product site row, `visibleProductTopics` and `runAtProductSite` are the rail half of the console rule that adhsdk's [Product Admin Site recipe](cookbook:eb43aec5-c57d-48c2-acc5-f3ebae99aec1/2cb51edd-84c5-448a-a5dc-134d3f8b6c1c) describes; that recipe names this package's `topics.ts` as the source.

The source is hard-coded English, has no analytics or logger of its own, and holds no secrets.

## Behavioral Requirements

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
- **topics-labels**: The labels MUST be Notes, Documents, Research, Planning, Narratives, Teams, Storage, Integrations, Messaging, Applications, Dashboards, Users, Product roles, Sign-up list, Sets, Product site, Gaming, Gamification, Feature flags, Server bags, Sync, Billing, Communities, Devices, Domains, Education, Notifications, Sites, Stores and Settings, in the order of `topics-list`.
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

## Appearance

- **Layout**: A hierarchical topic and detail rail drawn by the ecosystems feature: the product list first, then the open product's topic rail, each topic's pane in the detail column. Dividers fall after Dashboards and Stores. The Coming soon pane is a centred column with `p-8` padding and a `gap-2` stack; the settings panes cap their width at `max-w-3xl` with `pb-6` and `pt-6` around a border. The source states no other sizes.
- **Icons**: Every rail icon is a 16 px lucide icon with `aria-hidden`. NotebookText (Notes), FileText (Documents), FlaskConical (Research), FolderKanban (Planning), ScrollText (Narratives), UsersRound (Teams and Users), HardDrive (Storage), Plug (Integrations), MessageCircle (Messaging), AppWindow (Applications), LayoutDashboard (Dashboards), ShieldCheck (Product roles), ListChecks (Sign-up list), Layers (Sets), Globe (Product site and Domains), Gamepad2 (Gaming), Trophy (Gamification), Flag (Feature flags), Server (Server bags), RefreshCw (Sync), CreditCard (Billing), Users (Communities), MonitorSmartphone (Devices), School (Education), Bell (Notifications), LayoutTemplate (Sites), Store (Stores), Settings (Settings). Gaming members use Cpu (Engine), Boxes (Content), Waypoints (Connections) and Zap (Effects); Gamification members use Award (Catalog), TrendingUp (Levels) and Sparkles (Custom Events, kept off Zap because Effects shares the rail with it in a game); both rows end in Settings.
- **Colour**: Host tokens `apt-text` for the placeholder heading, `apt-text-dim` for the "Coming soon" caption, `apt-text-muted` for secondary text and `apt-border` for the section rules; the source states no colour values.
- **Coming soon**: A heading (only when the detail strip has not hoisted the title), the caption "Coming soon" in monospace uppercase with wide tracking, and a sentence in muted text capped at `max-w-prose`.
- **Styling**: Tailwind classes generated through `sources.css`; `lucide-react` icons; sdk blocks (`EmptyState`, `ErrorText`, `StackGroupDetail`, `DetailsPane`).

## States

| State | Appearance change |
|-------|------------------|
| Product site unknown (in flight or failed with no answer) | Every topic shown, Users whole |
| Console not live (off, or on and not answering) | Every topic shown, Users whole |
| Console live | Product roles, Sign-up list and Sets leave the rail; Users shows Email Signup and Authentication only |
| Placeholder topic | The Coming soon pane for "<title> for this product" |
| Sites, ecosystem or manager flag unresolved | "Loading…" empty state |
| Sites, viewer does not manage | "You don't manage this ecosystem's sites" empty state |
| Host-rendered topic, host declines | The host's own fallback; the package returns null |
| Gaming realm config loading, failed or absent | Gaming row lists Settings only |
| Gaming mode `game` | Gaming row lists Engine, Content, Connections, Effects, Settings |
| Gaming settings, mode unknown | Switch and "Loading…" |
| Gaming settings, mode `none` | Switch and the "no gaming" sentence |
| Gaming settings, mode `gamification` | Switch and the realm settings |
| Gaming settings, mode `game` | Switch, realm settings and the game's operational fields |
| Gaming settings, realm read failed | Switch and the error text |
| Applications opened on a retired address | The list, with the address replaced in history |

## Accessibility

- Every rail and group icon sets `aria-hidden`, so the label is the accessible name.
- The Gaming switch is the shared feature switch of the ecosystems package, which owns its own naming; this package passes the label "Gaming".
- Status text is words ("Loading…", "Coming soon", the "no gaming" sentence), so no state rests on colour alone.
- The Coming soon pane gives the title one heading, either in the detail strip or in the pane, never both.
- Touch targets, focus order and keyboard paths belong to the ecosystems feature, the group stack and the panes it composes; this package draws no interactive control of its own.

## Conformance Test Vectors

| ID | Requirements | Input | Expected |
|----|-------------|-------|----------|
| products-001 | pkg-exports | `exports.test.ts` "./topics maps to src/topics.ts" | The `development` target of `./topics` resolves to `src/topics.ts` and the file exists |
| products-002 | pkg-exports, topics-list | `exports.test.ts` "./topics exposes the product topic rail" | `PRODUCT_TOPICS` is non-empty and `visibleProductTopics` is a function |
| products-003 | pkg-exports, pkg-barrel-values, pkg-barrel-omits, pkg-topics-server-safe | `package.json` and `index.ts` read from source (no test asserts the `.` and `./sources.css` entries) | `exports` holds `.`, `./topics` and `./sources.css`; the barrel names the ten values and three types; it omits `GamingGroup`, `GamingSettingsPane`, `PLACEHOLDER_TOPIC_IDS`, `PRODUCT_TOPIC_ALIASES` and `PRODUCT_MEMBER_MOVES`; `topics.ts` has no import |
| products-004 | pkg-topics-entry, pkg-styles, pkg-test-preset | `tsup.config.ts`, `sources.css` and `vitest.config.ts` read from source (no test) | Entries are `src/index.ts` and `src/topics.ts`; `sources.css` holds the two `@source` globs and no `@import` rule (one appears only inside its header comment); vitest is `featureVitest()` |
| products-005 | warm-key, warm-loader | `warm.test.ts` "writes the workspace's owned ecosystem list under the hub's products base path" with tenant `t1`, slug `acme`, `listForWorkspace` resolving one row | The query data under the key for `/acme/products` is the one-row list; `listForWorkspace` was called with `acme`; `list` was not called |
| products-006 | warm-key, warm-other-keys | "keys the list by the host's route root when the context names one" with `basePath` `/admin/acme` | The data is under the key for `/admin/acme/products` and the `/acme/products` key has no state |
| products-007 | warm-never-throws | "never throws when the loader fails, and leaves no failed entry behind" with `listForWorkspace` rejecting | `warmProducts(ctx)` resolves to undefined and the query state for the key is undefined |
| products-008 | rail-icons-total | `topics.test.tsx` "gives every topic an icon" | The list of ids in `PRODUCT_TOPIC_CONFIGS` with no icon is empty |
| products-009 | rail-config-order, topics-list, topics-labels | "carries every topic through to the rail config, in order" | Ids and labels of `PRODUCT_TOPIC_CONFIGS` equal those of `PRODUCT_TOPICS`, in order |
| products-010 | rail-config-order, topics-dividers | "keeps every dividerAfter, which is what groups the rail visually" | The `dividerAfter` list of the config equals that of `PRODUCT_TOPICS` |
| products-011 | seam-host-real-ids | "names only real topics (plus the group members that are not ones)" | The ids of `HOST_RENDERED_TOPIC_IDS` that are not topic ids are `all-data` and `email-signup` |
| products-012 | seam-no-unowned, seam-no-double-claim, render-claims | "leaves no topic unowned" with `workspaceSlug` `acme` and ecosystem `eco_1` | Topics claimed by the switch, plus `storage`, `invitations` and `settings`, plus the host list, cover every topic id; no id in `HOST_RENDERED_TOPIC_IDS` is claimed |
| products-013 | render-before-resolve | "still claims its topics before the ecosystem id resolves" | Every topic claimed with an ecosystem id is also non-null with `ecosystemId` undefined |
| products-014 | seam-placeholders | "names only real topics" | Placeholder ids not in `PRODUCT_TOPICS` are an empty list |
| products-015 | seam-placeholders | "is disjoint from the host-rendered seam" | Placeholder ids found in `HOST_RENDERED_TOPIC_IDS` are an empty list |
| products-016 | render-placeholder | "is claimed by the package's own pane renderer" | Every placeholder id renders non-null |
| products-017 | topics-no-included-features | "names no feature that comes with another" | No named feature is `storage-access-tokens`, `user-authentication`, `email-signup` or `signin-apps` |
| products-018 | topics-features-one, topics-structural-rows | "gives every row but Settings and Product site exactly one" | Rows other than `product-site` and `settings` have one feature each; the rows with no `features` key are exactly `product-site` and `settings` |
| products-019 | aliases-map, member-moves-map, moves-target-topics | "send a retired row or member to the group that holds it now" | Every alias and non-null move target is a topic id; `signin-apps` maps to `applications`; `admin-site` to `product-site`; `auth` is not aliased; no `invitations` moves; `authentication.auth` unmoved; `gaming.levels` goes to `gamification` |
| products-020 | console-unknown-keeps-all, console-live-users | `visibleProductTopics` "not known yet: every pane, the Product site row among them" with an undefined site | Ids equal all topic ids and include `product-site` |
| products-021 | console-unknown-keeps-all | "console not live: every pane, the Product site row among them" with `consoleLive` false | Ids equal all topic ids |
| products-022 | console-live-filter | "console live: the people rows leave for the console, the Product site row stays" | Ids equal all ids minus `roles`, `signup-list` and `sets` (`invitations` kept); `product-site` is present |
| products-023 | console-live-users, console-moved-ids | "console live: Users keeps Email Signup and Authentication, and nothing else" | The `invitations` entry's `members` are `email-signup`, `auth`; `CONSOLE_KEPT_USERS_MEMBERS` is that pair; `CONSOLE_MOVED_TOPIC_IDS` is `invitations`, `roles`, `signup-list`, `sets` |
| products-024 | console-live-users | "leaves the Users row whole until the console is live" with undefined and `consoleLive` false | The `invitations` entry's `members` is undefined in both |
| products-025 | console-run-at-site | "runAtProductSite: the moved topics, only while the console is live" | True for the four moved ids when live; false for `auth`, `email-signup`, `product-site` and `storage` when live; false for `roles` with `consoleLive` false and with an undefined site |
| products-026 | topics-hub-data-types, topics-typed-set | "are typed to personal and organization, and every other typed row is Teams or Product site" | The typed ids are the five hub-data ids, `teams`, `product-site`; the five carry `personal`, `organization` |
| products-027 | topics-teams-type, seam-host-rendered | "draw Teams in the Organization ecosystem only, on the `teams` key, for the host to render" | `teams` types are `organization`, features `teams`, and `teams` is in the host list |
| products-028 | topics-product-site-type | "draw Product site for products only" | `product-site` types are `product`, in the topic list and in the config |
| products-029 | topics-hub-data-types, rail-config-order | "stand on the catalog's keys, and reach the rail config with their types" | Feature keys are `notes`, `documents`, `research`, `planning`, `narratives`; the `notebook` config types are `personal`, `organization`; the `storage` config types are undefined |
| products-030 | seam-host-rendered | "are the host's to render" | Each of the five hub-data ids is in `HOST_RENDERED_TOPIC_IDS` |
| products-031 | seam-sites-not-listed, render-claims | "is no longer a placeholder, and the package claims it" with `canManage` true | `sites` is in neither list and renders non-null |
| products-032 | render-sites-feature | "opens the Sites feature on the product's ecosystem" | The element's props hold `ecosystemId` `eco_1`, `workspaceSlug` `acme` and `path` of an empty list |
| products-033 | render-sites-wait | "waits for the ecosystem's row before opening Sites as its manager" with `canManage` omitted | The element has no `ecosystemId` and its title is "Loading…" |
| products-034 | render-sites-not-manager | "answers a viewer the row says is not a manager itself, never declining to the workspace's Sites" with `canManage` false | The result is non-null, has no `ecosystemId`, and its title is "You don't manage this ecosystem's sites" |
| products-035 | sites-path-read | "reads the Sites path from the topic's two leaf segments" | An absent leaf and two null segments give an empty list; `narratives-run` alone gives one element; with `settings` below it gives two, and `subLeafFor` was called with `narratives-run` |
| products-036 | sites-path-navigate | "navigates a Sites path through the same two segments" | An empty path selects null; `new` selects `new` on the leaf; `narratives-run` then `layout` asks for the sub-leaf of `narratives-run` and selects `layout` on it |
| products-037 | gg-gamification-members, gg-group-shell, gg-settings-last | `groups.test.tsx` GamingGroup "gives the Gamification row its own members, whatever the mode" with mode `none` | The group title is "Gamification" and the members are `catalog`, `levels`, `custom-events`, `settings` |
| products-038 | gg-gaming-not-game, gg-group-shell | "gives the Gaming row only Settings until the product is a game" with mode `gamification` | The group title is "Gaming" and the members are `settings` |
| products-039 | gg-gaming-game, gg-settings-last | "gives a game's Gaming row the engine members, and none of Gamification's" with mode `game` | No `catalog`; `engine` present; the last member is `settings` |
| products-040 | apps-one-list | ApplicationsGroup "is the applications list itself, with nothing after it — no second list" | No group rail renders and the pane's prop names do not include `trailing` |
| products-041 | apps-old-list-ids, apps-old-list-no-sublookup | "sends the old %s id on to the list" for `settings`, `signin-apps` and `auth` | The pane shows no selection, `onSelect` was called with null and replace, and the sub-leaf lookup was not called |
| products-042 | apps-old-apps-member | "sends an old apps/<appId> link on to the application" with sub-leaf id `app_123` | The lookup was asked for `apps`, the pane shows `app_123` and `onSelect` was called with `app_123` and replace |
| products-043 | apps-old-app-settings | "sends an old <appId>/settings link on to the application" with leaf `app_9` and sub-leaf `settings` | The lookup was asked for `app_9`, the pane shows `app_9` and `onSelect` was called with `app_9` and replace |
| products-044 | apps-current-address | "leaves an application's address alone" with leaf `app_9` and a null sub-leaf | The pane shows `app_9` and `onSelect` was not called |
| products-045 | gs-no-dropdown | `gamingSettingsPane.test.tsx` "has no Gaming support dropdown" with mode `game` | No label "Gaming support" and no combobox |
| products-046 | gs-switch-first, gs-realm-section, gs-game-section, gs-one-bar | "puts the switches first and the status box after them, under one bar" with mode `game` | The Gaming switch precedes the realm settings, which precede the game status; exactly one "Save" button |
| products-047 | gs-realm-section, gs-game-section | "shows only the realm settings for a gamification product" with mode `gamification` | The realm settings render and the game status does not |
| products-048 | gs-mode-none, gs-switch-first | "says how to turn gaming on when the product has none" with mode `none` | "Turn Gaming on above" is shown, the Gaming switch is present and the realm settings are absent |
| products-049 | render-claims, render-auth-link, render-keyed, render-product-name, render-help, render-tokens-owner, render-transfer | `productTopicPaneRenderer` read from source (the tests ask only whether a pane is claimed) | The listed ids render a pane; `auth` gets a Sign-up list link only with a base path and an ecosystem id; the six keyed panes are keyed on the ecosystem id; `product-site` gets the ecosystem's name; help keys are as listed; `tokens` gets the workspace slug |
| products-050 | gg-selection, gg-lists, gg-sub-leaf, gg-mode-default, gg-settings-description, gg-settings-panes, gg-load-forbidden, gg-load-other, gg-load-quiet | `GamingGroup` read from source (the stub never invokes members or the loader) | Level id is `ecosystem-<part>`; selection is the leaf's id or null; sub-leaves are undefined without `subLeafFor`; mode is `none` until loaded; a 403 throws "You don't have access to this product's gaming settings." unreported; other failures are reported with `gaming-group` and `load` |
| products-051 | gs-switch-description, gs-switch-reread, gs-loading, gs-load-error, gs-game-draft, gs-game-save, gs-game-save-guard, gs-game-save-forbidden, gs-game-save-other, gs-game-load, gs-names-not-here | `GamingSettingsPane` and its game section read from source (the tests stub the section's collaborators) | Save sends the normalized whole input, writes the cache under the ecosystem id and commits; guards, the 403 sentence, the reported failure with `gaming-settings` and `save-game`, and the loading texts are as listed |
| products-052 | feature-listfirst, feature-labels, feature-passthrough, feature-console-filter, feature-pane-stable, feature-host-panels-required | `ProductsFeature` read from source (no test mounts it) | The ecosystems feature is mounted with `listFirst`, Product and Products labels, the host props, both old-address maps, a pane renderer memoized on slug, transfer and base path, and the rail filtered by the product site's `consoleLive` |
| products-053 | coming-soon, topics-last-settings, topics-id-type, topics-users-features | `ComingSoonPane` and `topics.ts` read from source (no test) | The pane shows the title heading only when not hoisted, "Coming soon" and the "for this product" sentence; `settings` is last with no feature; the `users` feature stands behind `invitations`, `roles`, `signup-list` and `sets` |

## Edge Cases

- **Null and empty**: An undefined product site keeps every topic and leaves Users whole; an undefined `ecosystemId` still returns an element for every claimed topic (and the Sites topic reads "Loading…"); a missing leaf leaves Gaming selection null; an absent sub-leaf lookup hands the Gaming list members undefined and reads the old `apps` member as null; a missing base path or ecosystem id gives the Authentication pane no link; a missing realm config reads as mode `none`. MUST.
- **Boundary**: Thirty topics, two dividers, ten host-rendered ids, six placeholder ids, four console-moved ids and two kept Users members, each the exact list stated above; an unknown topic id answers null, not a placeholder. MUST.
- **Concurrent access**: The module-level topic data is read-only and shared across mounts; the pane renderer is memoized per host, so two mounts with different slugs each hold their own; the realm config cache entry is shared by `GamingGroup`, `GamingSettingsPane` and the realm pane on purpose, so a mode change re-read by the switch reaches all three. MUST.
- **Error states**: A failed realm config read shows as error text in the settings pane and does not break the Gaming row (it collapses to Settings); a 403 is a sentence, not an incident; a failed product site read keeps every pane; a failed warm leaves no failed entry. MUST.
- **Offline**: The package has no offline mode. A lost network shows as the thrown error of the failing read, rendered by the composed pane; the warmer swallows its own failure. SHOULD.
- **Retired addresses**: Old links (`signin-apps`, `admin-site`, `apps/<appId>`, `<appId>/settings`, the Settings, Client Auth and Users Settings ids, and the Gamification members under Gaming) land on their new row or member; applications redirects replace history so Back still leaves. MUST.
- **Console live**: The people rows leave but Email Signup and Authentication stay under Users, and the Product site row stays in every case. MUST.
- **Host seam gaps**: A topic that is neither claimed by the package nor in the host list would render the raw topic id on a host; the package's own test fails on that. MUST.
- **Non-manager on Sites**: A plain member deep-linking to Sites sees the not-manager notice and never the manager's controls, and is never declined to the workspace's Sites. MUST.

## Configuration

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

## Deep Linking

| Platform | URL Pattern |
|----------|-------------|
| Apple | Not applicable: no native app uses this package |
| Android | Not applicable: no native app uses this package |
| Web | `<basePath>/<ecosystemId>/<topic>/<leaf>/<entity>`, where the topic is a `PRODUCT_TOPICS` id, the leaf is the inner selection of a group or list (an application id, a Gaming member) and the fifth segment is a group member's inner entity. Applications is `…/applications/<appId>`; Sites is `…/sites/<site>/<settings or layout>`; the Authentication pane links to `<basePath>/<ecosystemId>/signup-list`. Retired addresses are accepted and replaced: `signin-apps`, `admin-site`, `apps/<appId>` and `<appId>/settings` |

## Localization

The source has no localization mechanism; all strings are English literals in the components, and rail labels are literals in `topics.ts`. The main ones are:

| String Key | Default (en) | Context |
|------------|-------------|---------|
| none (literal) | Product / Products | Default `labels` |
| none (literal) | Coming soon | Placeholder caption |
| none (literal) | <title> for this product will be configured here. | Placeholder sentence |
| none (literal) | You don't manage this ecosystem's sites | Sites, viewer is not a manager |
| none (literal) | Its sites are managed by the people who manage the ecosystem. | Sites, not-manager description |
| none (literal) | Gaming / Gamification | Group titles |
| none (literal) | Engine / Content / Connections / Effects / Catalog / Levels / Custom Events / Settings | Group member labels |
| none (literal) | This product has no gaming. Turn Gaming on above, or add Gamification under Manage features. | Gaming settings, mode `none` |
| none (literal) | You don't have access to this product's gaming settings. | Realm config read, 403 |

## Accessibility Options

| Option | Behavior |
|--------|----------|
| Reduce Motion | The package adds no animation of its own |
| Increase Contrast | Not handled in this package; colours come from the host's tokens |
| Differentiate Without Color | Every state in this package is carried by text, so colour is never the only signal |

## Feature Flags

Not applicable: the package reads no feature flag. Its topics' `features` name catalog features the Manage features dialog lists (a row is drawn only while the product holds its feature), which are product features and not flags, and the Feature flags topic only mounts the ecosystem-config pane that manages a product's own flags. The one feature the package writes is `gaming`, through the shared feature switch in Gaming settings, the same write as Manage features.

## Analytics

| Event | Properties | When |
|-------|-----------|------|
| none | n/a | The source emits no analytics events |

## Privacy

- **Data collected**: None of its own. The package renders and routes; names, ecosystem ids and realm and game settings pass through the composed panes and the `@adh-sdk/data` calls to the host's own backend.
- **Storage**: Nothing is stored in the browser by this package; the realm config and game read live in the shared query cache for the session, and the warmer writes the owned ecosystem list there.
- **Transmission**: Only to the host's own endpoints through the data and auth packages; the one write made here is the game update from Gaming settings.
- **Retention**: None in the package; turning Gaming off keeps the game's configuration, per the switch's description.

## Logging

Subsystem: not applicable (web) | Category: `gaming-group` and `gaming-settings`

The package has no logger. Failures are shown as text, and unexpected realm config and game save failures are filed through `reportUnexpectedAuthError` under the two feature names above, while a 403 is shown as a sentence and not filed.

| Event | Level | Message |
|-------|-------|---------|
| Realm config read failed unexpectedly | error | Reported with feature `gaming-group` and step `load` |
| Realm config read failed unexpectedly (settings pane) | error | Reported with feature `gaming-settings` and step `load` |
| Game save failed unexpectedly | error | Reported with feature `gaming-settings` and step `save-game` |

## Platform Notes

- **SwiftUI**: Not applicable: Apple apps do not use this package. A port would keep the topic table as a Swift enum with label, icon and feature requirement, draw the product list and topic rail with `NavigationSplitView`, and filter topics by the product's console state; the old-address maps, the host-rendered list and the console rule carry over unchanged.
- **Compose**: Not applicable: this package is not used on Android. A port would use a list-detail scaffold with a `LazyColumn` rail built from the same topic table, a `ViewModel` holding the product site and realm mode as `StateFlow`, and an empty-state composable for the placeholder and the not-manager notice.
- **React/Web**: The source platform. `ProductsFeature.tsx` holds the component, the icon table, the pane switch and the two Sites helpers; `topics.ts` is the directive-free data entry; `ApplicationsGroup.tsx`, `GamingGroup.tsx` and `GamingSettingsPane.tsx` are client components; `warm.ts` is the warmer. The barrel is a client module and `./topics` is built as its own entry so a Server Component can read the rail. Tailwind classes come through `sources.css`, which a host imports once along with each sibling package's `sources.css`. Follow WCAG 2.1 AA for contrast and focus. The Integrations topic is the integrations pane described by the [adhintegrations pane recipe](cookbook:e5c0d856-2aa0-45f3-b171-c548098fbdfb/fe75c37d-af15-4409-8a51-fb9a8d87d88d), and the rail's Product site row and console filter pair with the [Product Admin Site recipe](cookbook:eb43aec5-c57d-48c2-acc5-f3ebae99aec1/2cb51edd-84c5-448a-a5dc-134d3f8b6c1c), which keeps naming adhsdk's own copy of `topics.ts` as its source until Phase 8 of the repo split; this package's `topics.ts` is a copy made from it.
- **AppKit / UIKit**: Not applicable: Apple apps do not use this package. A native port starts from an `NSSplitViewController` or `UISplitViewController` with a source list of topics grouped by the two dividers, and a detail view controller per topic with a placeholder view controller for the six coming-soon topics.
- **WinUI 3**: Build the rail as a `NavigationView` in `PaneDisplayMode` Left whose `MenuItems` are generated from the topic table, one `NavigationViewItem` per visible topic with a `FontIcon` or `SymbolIcon` (marked with `AutomationProperties.AccessibilityView` Raw so the label names it) and a `NavigationViewItemSeparator` after Dashboards and Stores. Bind the item list to a view model that applies the console rule: when the product site's `ConsoleLive` is true, remove Product roles, Sign-up list and Sets and narrow Users to a two-member sub-list (Email Signup and Authentication) using a nested `NavigationViewItem` with `MenuItems`; when the site is unknown or loading keep every item. Hide a typed item (`personal`, `organization`, `organization` alone, `product` alone) with `Visibility` bound to the open ecosystem's type. The detail is a `Frame` that navigates on `SelectionChanged` to a page per topic; the Coming soon page is a `StackPanel` centred with a `TextBlock` heading, a caption `TextBlock` with `CharacterSpacing` and uppercase text, and a wrapped `TextBlock` with `MaxWidth`. The Sites page shows an `InfoBar` (`Severity` Informational, `IsClosable` false) reading "You don't manage this ecosystem's sites" for a non-manager, and a `ProgressRing` while the manager flag is unresolved. The Gaming and Gamification rows are second-level `NavigationView`s or a `TabView` with `IsAddTabButtonVisible` false, whose item list is rebuilt when the realm mode changes (Settings alone until mode is `game`). The Gaming settings page is a `ScrollViewer` holding a `ToggleSwitch` named through `AutomationProperties.LabeledBy`, then `Expander`s for the realm settings and the game's fields under a single `CommandBar` with Save and Cancel; mode `none` shows an `InfoBar` with the "no gaming" sentence. Retired addresses are handled in the navigation service by replacing the back-stack entry (`Frame.BackStack` edit) so Back still leaves.

## Reference Implementations

| Platform | Location | Conformance |
|----------|----------|-------------|
| web | `packages/web/packages/products/src/` | confirmed (2.0.0) |

## Design Decisions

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

## Compliance

| Check | Status | Category |
|-------|--------|----------|
| should-separate-ui-logic-and-data ([adc.principle.separation-of-concerns](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/1357be12-5a58-4143-a570-849c114770c5)) | passed | Best Practices |
| must-unit-test-business-logic ([adc.guideline.implementing.testing.testing](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/42220186-4305-45cd-8e7d-a8d1172b6fbd)) | partial | Best Practices |
| should-return-typed-errors ([adc.principle.fail-fast](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/425271ea-92b6-4df6-9a83-94795f1be377)) | passed | Best Practices |

The rail data, the pane switch, the feature component, the warmer, the Applications row and the Gaming row and settings pane are separate modules, and the data module imports nothing, so separation of concerns passes. Tests cover the exports, the rail data and its invariants, the pane switch's claims, the Sites path helpers, the warmer, the Gaming and Applications groups and the Gaming settings pane; the status is partial because no test mounts `ProductsFeature`, the group test stubs the members and the realm loader so the load-error and sub-leaf paths are untested, the settings pane tests stub the game section's collaborators so save and its failure paths are untested, and nothing asserts that the icon table matches the hub's. A failed realm config read is a sentence, a 403 is never filed as an incident, unexpected failures are reported, a failed save is rethrown with its message, and the warmer swallows its own failure, so explicit error handling passes.

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 2.0.1 | 2027-01-01 | Mike Fullerton | Compliance cites guideline rules in place of the retired compliance checks |
| 2.0.0 | 2026-12-06 | Mike Fullerton | The sync topic's label is Sync (was Offline sync), the hub's one name for it (admin workspaces phase 4, D11) |
| 1.0.2 | 2026-12-04 | Mike Fullerton | Overview: adhsdk's Product Admin Site recipe now names this package as the source |
| 1.0.1 | 2026-12-03 | Mike Fullerton | Prose matches the source comments: the tier and boundary note, and 49 sites |
