---
title: "Site Homes"
type: ingredient
version: 1.0.2
status: review
language: en
created: 2026-12-03
modified: 2027-01-01
author: mfullerton
copyright: 2026 mfullerton
license: MIT
summary: "The Site Homes package: one SiteHomeModel per fleet site (49), the data-only list of their ids, and the per-site entries the hub and each site mount as the workspace route."
platforms:
  - typescript
  - web
tags:
  - site-homes
  - sites
  - workspace
  - routes
  - web
depends-on: []
related:
  - 5b817ab4-0e67-40fa-a081-4c5d9dab6e62
  - 7662b73b-7d6e-4ba3-867d-bf3c168828cd
  - 7336bd7d-4c87-4fbb-aef1-abdb95eb0607
references:
  - packages/web/packages/site-homes/package.json
  - packages/web/packages/site-homes/tsup.config.ts
  - packages/web/packages/site-homes/vitest.config.ts
  - packages/web/packages/site-homes/src/index.ts
  - packages/web/packages/site-homes/src/__tests__/exports.test.ts
  - packages/web/packages/site-homes/src/sites/feature-panels.tsx
  - packages/web/packages/site-homes/src/sites/ProfilePersonas.tsx
  - packages/web/packages/site-homes/src/sites/ProfileProjects.tsx
  - packages/web/packages/site-homes/src/sites/academy.tsx
  - packages/web/packages/site-homes/src/sites/authentication.tsx
  - packages/web/packages/site-homes/src/sites/billing.tsx
  - packages/web/packages/site-homes/src/sites/codereviews.tsx
  - packages/web/packages/site-homes/src/sites/communities.tsx
  - packages/web/packages/site-homes/src/sites/community.tsx
  - packages/web/packages/site-homes/src/sites/consultants.tsx
  - packages/web/packages/site-homes/src/sites/consulting.tsx
  - packages/web/packages/site-homes/src/sites/cookbook.tsx
  - packages/web/packages/site-homes/src/sites/customers.tsx
  - packages/web/packages/site-homes/src/sites/dashboards.tsx
  - packages/web/packages/site-homes/src/sites/devices.tsx
  - packages/web/packages/site-homes/src/sites/devteam.tsx
  - packages/web/packages/site-homes/src/sites/docs.tsx
  - packages/web/packages/site-homes/src/sites/domains.tsx
  - packages/web/packages/site-homes/src/sites/ecosystems.tsx
  - packages/web/packages/site-homes/src/sites/education.tsx
  - packages/web/packages/site-homes/src/sites/games.tsx
  - packages/web/packages/site-homes/src/sites/gamification.tsx
  - packages/web/packages/site-homes/src/sites/help.tsx
  - packages/web/packages/site-homes/src/sites/hub-sdk.tsx
  - packages/web/packages/site-homes/src/sites/integrations.tsx
  - packages/web/packages/site-homes/src/sites/knowledgebases.tsx
  - packages/web/packages/site-homes/src/sites/messages.tsx
  - packages/web/packages/site-homes/src/sites/messaging.tsx
  - packages/web/packages/site-homes/src/sites/narratives.tsx
  - packages/web/packages/site-homes/src/sites/news.tsx
  - packages/web/packages/site-homes/src/sites/notebook.tsx
  - packages/web/packages/site-homes/src/sites/notifications.tsx
  - packages/web/packages/site-homes/src/sites/orgs.tsx
  - packages/web/packages/site-homes/src/sites/personabuilder.tsx
  - packages/web/packages/site-homes/src/sites/personas.tsx
  - packages/web/packages/site-homes/src/sites/products.tsx
  - packages/web/packages/site-homes/src/sites/projects.tsx
  - packages/web/packages/site-homes/src/sites/recipes.tsx
  - packages/web/packages/site-homes/src/sites/registries.tsx
  - packages/web/packages/site-homes/src/sites/registry.tsx
  - packages/web/packages/site-homes/src/sites/research.tsx
  - packages/web/packages/site-homes/src/sites/shipr.tsx
  - packages/web/packages/site-homes/src/sites/sites.tsx
  - packages/web/packages/site-homes/src/sites/storage.tsx
  - packages/web/packages/site-homes/src/sites/store.tsx
  - packages/web/packages/site-homes/src/sites/stores.tsx
  - packages/web/packages/site-homes/src/sites/support.tsx
  - packages/web/packages/site-homes/src/sites/teambuilder.tsx
  - packages/web/packages/site-homes/src/sites/teamregistry.tsx
  - packages/web/packages/site-homes/src/sites/testing.tsx
  - packages/web/packages/site-homes/src/sites/toolkit.tsx
  - packages/web/packages/site-homes/src/sites/tools.tsx
approved-by: ""
approved-date: ""
id: a7305edb-da84-4c28-8ef7-2cdf98baea89
---

# Site Homes

## Overview

`@adh-features/site-homes` holds every fleet site's workspace implementation: one `SiteHomeModel` per site, 49 of them. A model is the object `defineSiteHome` from `@adh-sdk/adh/home` builds, a `parse` function for the path below the workspace and a `render` function for what that path shows, and optionally a `workspaceHref` and a `profileSection`. Each site re-exports its own model as its workspace route, and the hub mounts the same objects as routes under `/<workspace>/<siteId>`, so one statement of what a site shows serves both hosts. The shell around a model (the workspace chooser, the gate, the route assembly) belongs to `@adh-sdk/adh/home` and is not part of this package; the package has no server and no HTTP client of its own, and every read and write is made by the feature a model mounts.

Each site is its own entry (`@adh-features/site-homes/<id>`) so that a consumer pulls only what it mounts, and the package deliberately has no barrel of models: a barrel would import all of them and defeat per-route code splitting. The `.` entry is data only: `FLEET_HOME_SITE_IDS`, the 49 ids as a readonly list, and the `FleetHomeSiteId` type over it. It imports nothing, so a caller that needs a model names it statically, the way a route does.

The central invariant is that the site list is written down four times and all four name the same 49 sites: the `FLEET_HOME_SITE_IDS` constant in `src/index.ts`; the subpath keys of `package.json` `exports` (every key but `.`, each `./<id>`); the `sites/<id>` entries of `tsup.config.ts`; and the file names in `src/sites` ending in `.tsx`, minus three helper modules (`feature-panels`, `ProfilePersonas`, `ProfileProjects`), which are 52 files less 3. A site added to one list and missed in another either never builds, cannot be imported, or is missing from the data consumers enumerate. `src/__tests__/exports.test.ts` is the one test and it checks exactly this.

The 49 models fall into three groups. Twenty-nine are placeholders: `parse` is `noSubPath` and `render` draws `SiteHomePlaceholder` for the site's own id, two of them (`messages`, `narratives`) with an explanatory blurb. One (`shipr`) has no sub-path and mounts the [adhfeatures.ingredient.features.shipr](cookbook:7336bd7d-4c87-4fbb-aef1-abdb95eb0607) console. Nineteen mount a real feature behind their own URL grammar: `authentication`, `billing`, `dashboards`, `docs`, `ecosystems`, `games`, `gamification`, `integrations`, `knowledgebases`, `notebook`, `orgs`, `personabuilder`, `personas`, `products`, `projects`, `registries`, `research`, `storage` and `teamregistry`. The `billing` model mounts the group described by [adhfeatures.ingredient.features.billing](cookbook:5b817ab4-0e67-40fa-a081-4c5d9dab6e62), and the `products` model mounts the feature described by [adhfeatures.ingredient.features.products](cookbook:7662b73b-7d6e-4ba3-867d-bf3c168828cd). Three helper modules sit beside the sites: `feature-panels` answers the Products feature's required seam for the `products` model, and `ProfilePersonas` and `ProfileProjects` are the `profileSection` of `personas` and `projects`.

The source is hard-coded English, has no analytics or logger of its own, and holds no secrets. The package depends on `@adh-features/billing`, `@adh-features/products`, `@adh-features/shipr`, `@adh-integrations/pane` and nineteen `@adh-sdk/*` packages, all as peers.

## Behavioral Requirements

### Packaging and the 49-site invariant

- **ids-count**: `FLEET_HOME_SITE_IDS` MUST list exactly 49 ids, each once.
- **ids-order**: `FLEET_HOME_SITE_IDS` MUST list the ids in ascending alphabetical order, `academy` first and `tools` last.
- **ids-type**: `FleetHomeSiteId` MUST be the union of the ids in `FLEET_HOME_SITE_IDS`.
- **ids-data-only**: `src/index.ts` MUST import nothing and MUST NOT grow a model, so that the `.` entry costs a consumer no feature package.
- **ids-no-barrel**: The package MUST NOT export a barrel of models; each model MUST be reachable only through its own `./<id>` subpath.
- **exports-match-ids**: The keys of `package.json` `exports`, with `.` removed and the leading `./` stripped, MUST equal `FLEET_HOME_SITE_IDS` as sets.
- **exports-shape**: Each `./<id>` export MUST give `types` as `./dist/sites/<id>.d.ts`, `development` as `./src/sites/<id>.tsx` and `import` as `./dist/sites/<id>.js`.
- **exports-dot**: The `.` export MUST give `types` as `./dist/index.d.ts`, `development` as `./src/index.ts` and `import` as `./dist/index.js`.
- **tsup-match-ids**: The `sites/<id>` keys of the `tsup.config.ts` entry map MUST equal `FLEET_HOME_SITE_IDS` as sets.
- **tsup-entries**: The build MUST emit one entry per site, each `sites/<id>` mapped to `src/sites/<id>.tsx`, and one `index` entry mapped to `src/index.ts`, so mounting one model never pulls the others.
- **tsup-preset**: `tsup.config.ts` MUST pass its entry map to `featureTsup`, which builds ESM for the browser with code splitting, preserved `use client` and `use server` directives, and `react`, `next`, the `@adh-sdk`, `@adh-integrations` and `@adh-features` scopes and `lucide-react` external.
- **sources-match-ids**: The names of the `.tsx` files in `src/sites`, less `feature-panels`, `ProfilePersonas` and `ProfileProjects` and less the extension, MUST equal `FLEET_HOME_SITE_IDS` as sets.
- **sources-helpers**: The three helper modules MUST have no `exports` subpath, no `tsup.config.ts` entry and no place in `FLEET_HOME_SITE_IDS`.
- **pkg-test-preset**: The package's vitest configuration MUST be the `featureVitest()` preset with no overrides.
- **pkg-side-effects**: `package.json` MUST declare `sideEffects` as a list holding the one glob `**/*.css`.
- **pkg-peers**: The package MUST declare as peer dependencies `@adh-features/billing`, `@adh-features/products`, `@adh-features/shipr`, `@adh-integrations/pane`, `next` (>=15), `react` and `react-dom` (^19.0.0) and these `@adh-sdk/` packages: `adh`, `adh-ecosystem-panes`, `adh-registries`, `adh-registry`, `auth`, `authentication`, `dashboards`, `data`, `ecosystems`, `games`, `gamification`, `knowledgebases`, `notebook`, `organizations`, `personas`, `projects`, `research`, `resource` and `teams`.

### Model contract (every site)

- **model-declared**: Every site module MUST build its model with `defineSiteHome`, giving it a `parse` and a `render`.
- **model-client**: Every site module MUST begin with the `use client` directive, because a model carries functions that cannot cross from a Server Component into the client shell.
- **model-exports**: Every site module MUST export its model by name as the camel-cased id followed by `Home` (`academyHome`, `hubSdkHome`), except `codereviews` (`codeReviewsHome`), `knowledgebases` (`knowledgeBasesHome`), `personabuilder` (`personaBuilderHome`), `teambuilder` (`teamBuilderHome`) and `teamregistry` (`teamRegistryHome`), and MUST also default-export that same object.
- **model-parse-grammar**: A model's `parse` MUST be the URL grammar of the feature it mounts (for the feature sites) or `noSubPath` (for the sites with no sub-path), so that the same grammar module reads the same URL in every host.
- **model-parse-server-safe**: A feature site MUST import its grammar from the feature package's server-safe `parse` subpath, never from the barrel, whose built file is a client module; `authentication` is the one site that does not, importing `parseTokensPath` from the `@adh-sdk/authentication` barrel because that package has no `parse` subpath.
- **model-view-spread**: A feature site MUST pass its parsed view to the feature as props, except `registries`, which passes it whole as `selection`, and `billing` and `storage`, which pass its `memberId` and `entityId` through `urlSelection` and `renderSubLeaf`.
- **model-host-seams**: A model whose `render` takes a second parameter MUST treat every field of it as optional, because a mount that supplies none passes an empty object.
- **model-base**: A feature site MUST give the feature the shell's `scopedBase` as its `basePath`, except `billing` and `storage` (which pass no `basePath` and push selections through `useBasePathRoute` against it), `research` (which derives its bases from it), `shipr` and the placeholders, which are described below.

### Placeholder sites (29)

- **placeholder-ids**: These 29 sites MUST render a placeholder and nothing else: `academy`, `codereviews`, `communities`, `community`, `consultants`, `consulting`, `cookbook`, `customers`, `devices`, `devteam`, `domains`, `education`, `help`, `hub-sdk`, `messages`, `messaging`, `narratives`, `news`, `notifications`, `recipes`, `registry`, `sites`, `store`, `stores`, `support`, `teambuilder`, `testing`, `toolkit` and `tools`.
- **placeholder-parse**: A placeholder site's `parse` MUST be `noSubPath`, which refuses any path below the workspace with the not-found response.
- **placeholder-render**: A placeholder site's `render` MUST draw `SiteHomePlaceholder` with a `siteId` equal to the site's own id.
- **placeholder-blurb-default**: A placeholder site other than `messages` and `narratives` MUST pass no blurb, so the shared placeholder shows its default text.
- **placeholder-messages-blurb**: `messages` MUST pass the exported `MESSAGES_PAUSED_BLURB`, which reads "Direct messages are paused while the per-product Messaging tool ships — you'll find email and SMS to a product's customers under Product ▸ Messaging in the meantime."
- **placeholder-narratives-blurb**: `narratives` MUST pass the exported `NARRATIVES_UNSCOPED_BLURB`, which reads "Narratives is being rebuilt to be scoped to the workspace you're in — the view here was a single published bundle that showed every visitor the same stories, whichever user or organization they opened it as."
- **placeholder-blurbs-exported**: The two blurbs MUST be exported as named strings, because the hub also renders each feature as an embedded pane that cannot reach `render`, and the two surfaces must give one reason.
- **placeholder-no-provider**: A placeholder site MUST NOT mount a query provider or any feature.

### Console site (shipr)

- **shipr-no-subpath**: `shipr` MUST parse with `noSubPath`.
- **shipr-render**: `shipr` MUST render `ShiprHome` from [adhfeatures.ingredient.features.shipr](cookbook:7336bd7d-4c87-4fbb-aef1-abdb95eb0607) with `fetcher` set to `authedFetch` from `@adh-sdk/auth/client`, `workspaceSlug` set to the workspace's slug and `rootLabel` set to the workspace's name.
- **shipr-no-provider**: `shipr` MUST NOT mount a query provider.

### Feature sites with a query provider

- **provider-sites**: `authentication`, `billing`, `ecosystems`, `games`, `gamification`, `integrations`, `orgs`, `personabuilder`, `personas`, `products` and `storage` MUST wrap their feature in the toolkit's `ToolkitQueryProvider` from `@adh-sdk/data/query`, because a host-built query client cannot serve the toolkit's hooks.
- **provider-absent**: `dashboards`, `docs`, `knowledgebases`, `notebook`, `projects`, `registries`, `research` and `teamregistry` MUST NOT mount a `ToolkitQueryProvider` of their own.
- **ecosystems-site**: `ecosystems` MUST mount `EcosystemsFeature` with `topics` set to `IN_PACKAGE_TOPICS` and the parsed view, parsing with `parseEcosystemsPath`, and MUST NOT pass a workspace slug.
- **games-site**: `games` MUST parse with `parseEcosystemsPath` and mount `GamesFeature` with `workspaceSlug`, `workspace` and the parsed view.
- **gamification-site**: `gamification` MUST parse with `parseGamificationPath` and mount `GamificationFeature` with `workspaceSlug`, `workspace`, `helpFor` from `@adh-sdk/adh/help/store` and the parsed view.
- **integrations-site**: `integrations` MUST parse with `parseIntegrationsPath` and mount `IntegrationsFeature` from `@adh-integrations/pane` with the whole workspace row and no workspace slug, so the first destination reads from the workspace's `kind`.
- **orgs-site**: `orgs` MUST parse with `parseOrganizationsPath` and mount `OrganizationsFeature` with `workspaceSlug`, `workspaceKind` set to the workspace's `kind`, `workspaceName` set to its `name`, `helpFor` and the parsed view.
- **authentication-site**: `authentication` MUST parse with `parseTokensPath` and mount `TokensFeature` with `section` and `tokenId` from the view and the workspace slug.
- **personabuilder-site**: `personabuilder` MUST parse with `parsePersonasPath` and mount `PersonasFeature` with `profileUrlFor` set to `personaProfileUrl` and `renderKnowledgeBases` returning the knowledge-bases pane for the given ecosystem, and MUST NOT pass a workspace slug or declare a `profileSection`.
- **personas-site**: `personas` MUST parse with `parsePersonasPath`, mount `PersonasFeature` with the same `profileUrlFor` and `renderKnowledgeBases`, and forward the host's `renderChatPane`, `renderProject`, `renderTransferOwnership` and `renderIntegrations`.
- **personas-scope**: `personas` MUST pass the workspace slug to the feature only when the host sets `scopeToWorkspace`, and undefined otherwise.
- **personas-profile**: `personas` MUST declare a `profileSection` that renders `ProfilePersonas` for the principal.
- **kb-pane-lazy**: `personabuilder` and `personas` MUST load the knowledge-bases pane through `next/dynamic`, with a loading state of the text "Loading…".
- **kb-tables**: `personabuilder` and `personas` MUST compute the persona-memory tables once at module scope with `personaMemoryTables()`.
- **products-site**: `products` MUST parse with `parseEcosystemsPath` and mount `ProductsFeature` from [adhfeatures.ingredient.features.products](cookbook:7662b73b-7d6e-4ba3-867d-bf3c168828cd) with `basePath`, `workspaceSlug`, `workspace`, the host's `renderTransfer`, `renderTransferOwnership` and `labels`, and the parsed view.
- **products-panel-default**: `products` MUST pass `renderFeaturePanel` as the host's own function when the host gives one, and as `productFeaturePanelRenderer` for the workspace slug otherwise.
- **products-panel-replaces**: A host's `renderFeaturePanel` MUST replace the site's wholesale, never be merged with it.
- **storage-site**: `storage` MUST mount `StorageGroup` with a `scope` from `useWorkspaceHubScope`, the workspace slug, a `urlSelection` whose `selectedId` is the member id and whose `onSelect` pushes a segment, a `renderSubLeaf` giving the entity id as `leafId` and a nested push as `onSelect`, and the host's `renderTransfer` and `renderAllData`.
- **storage-parse**: `storage` MUST parse with `parseStoragePath` and turn its null answer into the not-found response.
- **billing-site**: `billing` MUST mount `BillingGroup` from [adhfeatures.ingredient.features.billing](cookbook:5b817ab4-0e67-40fa-a081-4c5d9dab6e62) with `context` from `useBillingContext` for the workspace slug, a `urlSelection` whose `selectedId` is the member id and whose `onSelect` pushes a segment, and a `renderSubLeaf` giving the entity id as `leafId` and a nested push as `onSelect`.
- **billing-parse**: `billing` MUST parse with `parseBillingPath` and turn its null answer into the not-found response.
- **push-semantics**: `billing` and `storage` MUST push selections through `useBasePathRoute` against the shell's `scopedBase`.

### Feature sites without a query provider

- **docs-site**: `docs` MUST parse with `parseNotebookPath` and mount `DocsFeature` with `basePath`, `workspaceSlug` and the parsed view.
- **notebook-site**: `notebook` MUST parse with `parseNotebookPath` and mount `NotebookFeature` with `basePath`, `workspaceSlug` and the parsed view, so that an organization workspace shows the organization's notes.
- **dashboards-site**: `dashboards` MUST parse with `parseDashboardsPath` and mount `DashboardsFeature` with `basePath`, the parsed view, `reservedSlugs` and the host's `renderTransferOwnership`.
- **dashboards-reserved**: `dashboards` MUST compute `reservedSlugs` once at module scope from `reservedWorkspaceSlugs()`.
- **dashboards-scope**: `dashboards` MUST pass the workspace slug only when the host sets `scopeToWorkspace`, and undefined otherwise.
- **knowledgebases-site**: `knowledgebases` MUST parse with `parseKnowledgeBasesPath` and render `KnowledgeBasesFeature` with `basePath`, the parsed view, the persona-memory `tables` and a `scopeEcosystemId`, inside `WorkspaceKnowledgeBases` for the workspace slug, which supplies the ecosystem id to its child.
- **projects-site**: `projects` MUST parse with `parseProjectsPath` and mount `ProjectsFeature` with `basePath`, `workspaceSlug`, the host's `renderTransferOwnership` and the parsed view.
- **projects-profile**: `projects` MUST declare a `profileSection` that renders `ProfileProjects` for the principal.
- **registries-site**: `registries` MUST parse with `parseRegistriesPath` and mount `RegistriesFeature` with `basePath` and `selection` set to the parsed view.
- **teamregistry-site**: `teamregistry` MUST parse with `parseTeamsPath` and mount `TeamsFeature` with `basePath` and the parsed view, passing the workspace slug only when the host sets `scopeToWorkspace`.
- **research-site**: `research` MUST parse with `parseResearchPath` and mount `ResearchFeature` with the parsed view, passing the workspace slug only when the host sets `scopeToWorkspace`.
- **research-bases**: `research` MUST give the feature `basePath` as `scopedBase` and leave `docBasePath` undefined when the host sets `baseIsFeatureRoot`; otherwise it MUST give `basePath` as `scopedBase` followed by `/home` and `docBasePath` as `scopedBase` followed by `/edit`.
- **research-workspace-href**: `research` MUST declare `workspaceHref` as a module-level function returning `/<slug>/home` for a slug.

### Host seams

- **seams-exported**: The models with seams MUST export their seam types: `DashboardsHostSeams`, `PersonasHostSeams`, `ProductsHostSeams`, `ProjectsHostSeams`, `ResearchHostSeams`, `StorageHostSeams` and `TeamsHostSeams`.
- **seams-scope-boolean**: `dashboards`, `personas`, `research` and `teamregistry` MUST name the workspace-scoping decision as the boolean `scopeToWorkspace` and MUST NOT take the slug as a seam, because the slug is already in the render context.
- **seams-omitted-degrade**: A seam the host omits MUST degrade to the feature's own default (no transfer section, no chat facet, token scoping), never to an error.

### Shared helper: feature-panels (the Products seam)

- **fp-seam**: `productFeaturePanelRenderer` MUST return a function from a feature id (and optional options) to a node, built for one workspace slug.
- **fp-unknown-id**: The returned function MUST return the raw feature id as the node for any id outside `HOST_RENDERED_TOPIC_IDS`.
- **fp-exhaustive**: The switch over the host-rendered ids MUST be exhaustive, so that an id added to `HOST_RENDERED_TOPIC_IDS` is a compile error in this file.
- **fp-dashboards**: For `dashboards` it MUST render `DashboardsFeature` with the workspace slug and no `basePath`, `reservedSlugs` or `renderTransferOwnership`.
- **fp-billing**: For `billing` it MUST render `BillingGroup` with a context from `useBillingContext` for the workspace slug and no `urlSelection`.
- **fp-all-data**: For `all-data` it MUST render `AllDataPane` with `workspace` set to the workspace slug and `ecosystemId` taken from the options.
- **fp-heavy-lazy**: `DashboardsFeature`, `AllDataPane` and `BillingGroup` MUST be loaded through `next/dynamic` with a loading state of the text "Loading…".
- **fp-billing-context-import**: The billing context hook MUST be imported from `@adh-features/billing/context` and not from the barrel, so that a static import does not load all billing panes.
- **fp-hub-data**: For `notebook`, `docs`, `research`, `projects` and `narratives` it MUST render the elsewhere pane titled Notes, Documents, Research, Planning and Narratives respectively, located in "Agentic Developer Hub" with scope "ecosystem".
- **fp-teams**: For `teams` it MUST render the elsewhere pane titled "Teams", located in "Agentic Developer Hub" with scope "organization".
- **fp-email-signup**: For `email-signup` it MUST render the elsewhere pane titled "Email Signup", located in "Agentic Developer Hub" with the default scope "product".
- **fp-elsewhere-text**: The elsewhere pane MUST show the title as a heading and the sentence "<title> for this <scope> is managed in the <where>."
- **fp-no-opts**: The returned function's declared type MUST NOT declare the options parameter's contents beyond `ecosystemId`, and none of the three hosted panes MUST receive a sub-path.

### Shared helpers: ProfilePersonas and ProfileProjects

- **profile-subject**: Both helpers MUST name the subject "This organization" when the principal's kind is `organization` and "This user" otherwise.
- **pp-empty**: `ProfilePersonas` MUST render "<subject> has no public personas." when the principal's persona list is empty.
- **pp-list**: `ProfilePersonas` MUST otherwise render the heading "Public personas" and one item per persona, in the order given, showing its name and a link labelled "View persona", and MUST NOT filter the list by visibility.
- **pp-href**: Each link MUST be the persona registry address for the principal's slug and the persona's slug, resolved with `siteUrl` for the client host once it is known and with `siteProdUrl` before that.
- **pp-no-fetch**: `ProfilePersonas` MUST NOT fetch anything; it MUST read the personas already carried on the principal.
- **pj-empty**: `ProfileProjects` MUST always render "<subject> has no public projects." and MUST NOT fetch or read anything but the principal's kind.

## Appearance

- **Layout**: Site homes draw no layout of their own. A feature site fills the shell's content area with its feature. A placeholder site fills it with the shared `SiteHomePlaceholder`, which shows the site's label from the site registry and the blurb (or its default). The three helpers draw small blocks: the elsewhere pane is a centred flex column with `p-8` padding and a `gap-2` stack, a `text-lg font-medium` heading and body text capped at `max-w-prose`; the profile sections are `section` elements with `mt-8`.
- **Loading text**: The lazy panes show a single paragraph "Loading…" in `p-4 text-sm` muted text.
- **Profile personas**: A `font-mono` heading at `0.6rem`, uppercase, with `0.1em` tracking in the dim text colour; each persona is a rounded bordered item (`rounded-lg border`, `px-4 py-3`) on the surface colour with the name in `font-medium` and a muted, underlined link.
- **Colour**: Host tokens `apt-text`, `apt-text-muted`, `apt-text-dim`, `apt-border` and `apt-surface`; the source states no colour values.
- **Styling**: Tailwind utility classes; the package ships no stylesheet of its own.

## States

| State | Appearance change |
|-------|------------------|
| Placeholder site | The shared placeholder for the site's label, with the default blurb |
| `messages` or `narratives` | The placeholder with that site's reason as its blurb |
| Placeholder or `shipr` site opened below the workspace | Not-found response from `noSubPath` |
| `billing` or `storage` site opened on a path its grammar refuses | Not-found response |
| Lazy pane loading (knowledge bases, dashboards, all data, billing in Products) | "Loading…" |
| Products panel for a hub-data, Teams or Email Signup topic | The elsewhere pane naming the hub |
| Products panel for an id outside the seam | The raw id as text |
| Profile section with no personas | "<subject> has no public personas." |
| Profile section for projects | "<subject> has no public projects." always |
| Research on a host whose base is not the feature root | List under `/home`, editor under `/edit` |

## Accessibility

- The helpers draw plain text, an `h2` heading in `ProfilePersonas`'s list and in the elsewhere pane (`ProfileProjects` and the empty persona block draw none), and one underlined link per persona with the visible label "View persona"; the visible text is the accessible name.
- The elsewhere pane puts its title in a heading and its explanation in a paragraph, so a screen reader reads the same two lines as a sighted viewer.
- State is carried by words ("Loading…", "has no public personas", "managed in the Agentic Developer Hub"), so no state rests on colour alone.
- Touch targets, focus order, keyboard paths and contrast belong to the shell, the placeholder and the features each model mounts; this package draws no interactive control other than the persona links, whose size is the browser's default for an inline link.

## Conformance Test Vectors

| ID | Requirements | Input | Expected |
|----|-------------|-------|----------|
| site-homes-001 | ids-count | `exports.test.ts` "FLEET_HOME_SITE_IDS names 49 sites, each once" | The constant has length 49 and its set has size 49 |
| site-homes-002 | exports-match-ids | `exports.test.ts` "package.json's subpath exports name the same sites" | The sorted `exports` keys minus `.`, with `./` stripped, equal the sorted constant |
| site-homes-003 | tsup-match-ids | `exports.test.ts` "tsup.config.ts's sites/<id> entries name the same sites" | The sorted ids matched by the pattern `sites/<id>` followed by a colon in `tsup.config.ts` equal the sorted constant |
| site-homes-004 | sources-match-ids, sources-helpers | `exports.test.ts` "src/sites/*.tsx, minus the helpers, names the same sites" | The sorted `.tsx` file names in `src/sites`, less `feature-panels`, `ProfilePersonas` and `ProfileProjects`, equal the sorted constant |
| site-homes-005 | ids-order, ids-type | `src/index.ts` read from source (no test asserts order) | The list reads `academy`, `authentication`, `billing` and on in ascending order to `testing`, `toolkit`, `tools`; `FleetHomeSiteId` is derived from the list |
| site-homes-006 | ids-data-only, ids-no-barrel | `src/index.ts` and `package.json` read from source (no test) | `index.ts` has no import statement; `exports` has the `.` key and 49 `./<id>` keys and no other |
| site-homes-007 | exports-shape, exports-dot | `package.json` read from source (no test asserts the three targets) | Every `./<id>` entry has `types` `./dist/sites/<id>.d.ts`, `development` `./src/sites/<id>.tsx`, `import` `./dist/sites/<id>.js`; `.` has the same three at `index` |
| site-homes-008 | tsup-entries, tsup-preset, pkg-test-preset | `tsup.config.ts` and `vitest.config.ts` read from source (no test) | The entry map has `index` and 49 `sites/<id>` keys, each to `src/sites/<id>.tsx`, passed to `featureTsup`; vitest is `featureVitest()` |
| site-homes-009 | placeholder-ids, placeholder-parse, placeholder-render | The 29 placeholder files read from source (no test) | Each has `parse: noSubPath` and `render` drawing `SiteHomePlaceholder` with `siteId` equal to its own file name |
| site-homes-010 | placeholder-messages-blurb, placeholder-blurbs-exported | `messages.tsx` read from source (no test) | `MESSAGES_PAUSED_BLURB` is exported and passed as `blurb` |
| site-homes-011 | placeholder-narratives-blurb, placeholder-blurb-default | `narratives.tsx` and `help.tsx` read from source (no test) | `NARRATIVES_UNSCOPED_BLURB` is exported and passed as `blurb`; `help` passes `siteId` only |
| site-homes-012 | shipr-no-subpath, shipr-render, shipr-no-provider | `shipr.tsx` read from source (no test) | `parse` is `noSubPath`; `render` returns `ShiprHome` with `fetcher` `authedFetch`, the slug and the workspace's name as `rootLabel`, and no provider |
| site-homes-013 | billing-parse, storage-parse | `billing.tsx` and `storage.tsx` read from source (no test), input a path their grammar answers null for | The model's `parse` calls the not-found response instead of returning |
| site-homes-014 | research-bases | `research.tsx` read from source (no test), once with `baseIsFeatureRoot` true and once absent, `scopedBase` `/acme` | True: `basePath` `/acme`, `docBasePath` undefined. Absent: `basePath` `/acme/home`, `docBasePath` `/acme/edit` |
| site-homes-015 | personas-scope, dashboards-scope, seams-scope-boolean | `personas.tsx` and `dashboards.tsx` read from source (no test), workspace slug `acme`, host `scopeToWorkspace` true and then absent | The feature receives `acme` when true and undefined when absent |
| site-homes-016 | products-panel-default, products-panel-replaces | `products.tsx` read from source (no test), host with and without `renderFeaturePanel` | With one, the feature receives the host's function; without, it receives the site's `productFeaturePanelRenderer` result; the two are never combined |
| site-homes-017 | fp-unknown-id, fp-exhaustive | `feature-panels.tsx` read from source (no test), feature id `unknown-topic` | The renderer returns the string `unknown-topic` |
| site-homes-018 | fp-hub-data, fp-teams, fp-email-signup, fp-elsewhere-text | `feature-panels.tsx` read from source (no test), ids `notebook`, `teams`, `email-signup` | Titles Notes, Teams and Email Signup; sentences "Notes for this ecosystem is managed in the Agentic Developer Hub.", "Teams for this organization is managed in the Agentic Developer Hub." and "Email Signup for this product is managed in the Agentic Developer Hub." |
| site-homes-019 | fp-all-data, fp-dashboards, fp-billing | `feature-panels.tsx` read from source (no test), workspace `acme`, `all-data` with options `ecosystemId` `eco_1` | `AllDataPane` gets `workspace` `acme` and `ecosystemId` `eco_1`; `dashboards` gets `workspaceSlug` `acme` and no `basePath`; `billing` gets no `urlSelection` |
| site-homes-020 | pp-empty, profile-subject | `ProfilePersonas.tsx` read from source (no test), a principal of kind `organization` with no personas | The block reads "This organization has no public personas." |
| site-homes-021 | pp-list, pp-href, pp-no-fetch | `ProfilePersonas.tsx` read from source (no test), a user principal `ada` with personas `a` and `b` | Two items in order with the heading "Public personas"; each link "View persona" to the persona registry address for `ada` and that persona; no fetch is made |
| site-homes-022 | pj-empty, profile-subject | `ProfileProjects.tsx` read from source (no test), a user principal | The block reads "This user has no public projects." |
| site-homes-023 | provider-sites, provider-absent | The 19 feature files read from source (no test) | The 11 provider sites wrap in `ToolkitQueryProvider`; the 8 listed in `provider-absent` do not |
| site-homes-024 | model-exports, model-client | All 49 site files read from source (no test) | Each begins with `use client` and default-exports the named model; five names differ from the camel-cased id as `model-exports` lists |

## Edge Cases

- **Null and empty**: The placeholder sites take no sub-path, so an empty segment list is their only valid path; a persona roster that is empty gives the empty sentence rather than a heading; an absent host seam leaves the feature's own default in place (no transfer section, no chat facet, token scoping); an absent `ecosystemId` option makes the all-data pane span the whole workspace. MUST.
- **Boundary**: Forty-nine ids, 49 export keys, 49 tsup site entries and 49 site files, with three helpers making 52 files; the `.` entry is the only one outside the 49. A 50th site added to one list and not the others fails the matching test. MUST.
- **Concurrent access**: Module-level values (`RESERVED_SLUGS`, the persona-memory tables, the research `workspaceHref`) are computed once and read-only; each model is a plain object shared by every mount and holds no state. MUST.
- **Error states**: A path the grammar refuses is the not-found response (`noSubPath`, `billing`, `storage`); a Products panel id outside the seam renders the raw id so that the gap names itself; load failures belong to the features a model mounts. MUST.
- **Offline**: The package does no network work of its own. Nothing in a model reacts to connectivity; the composed features own their reads. SHOULD.
- **Counts in prose**: The comments in `src/index.ts` and `package.json` say 49, as the lists and the tests do; `tsup.config.ts`'s "the other 48" counts every site but the one being mounted. MUST.
- **dynamic-import-failure**: NEEDS REVIEW: Not implemented in source. The lazy panes (the knowledge-bases pane in `personabuilder` and `personas`, and the dashboards, all-data and billing panes in `feature-panels`) give `next/dynamic` a loading component only and no error fallback, so what a viewer sees when the chunk fails to load is not defined here; a decision from the owner of the shell's error boundary, or a test that fails a chunk, would settle it.
- **Helper placement**: A helper left in `src/sites` that is not on the helper list in the test would be read as a site and fail the sources check. MUST.

## Configuration

Site catalogue. Placeholder sites (29), each `parse: noSubPath` and `render` as `SiteHomePlaceholder` for its own id:

| Sites | Blurb |
|-------|-------|
| `academy`, `codereviews`, `communities`, `community`, `consultants`, `consulting`, `cookbook`, `customers`, `devices`, `devteam`, `domains`, `education`, `help`, `hub-sdk`, `messaging`, `news`, `notifications`, `recipes`, `registry`, `sites`, `store`, `stores`, `support`, `teambuilder`, `testing`, `toolkit`, `tools` | default |
| `messages` | `MESSAGES_PAUSED_BLURB` |
| `narratives` | `NARRATIVES_UNSCOPED_BLURB` |

Console and feature sites (20):

| Site | Grammar | Mounts | Provider | Host seams |
|------|---------|--------|----------|-----------|
| `shipr` | `noSubPath` | `ShiprHome` | no | none |
| `authentication` | `parseTokensPath` | `TokensFeature` | yes | none |
| `billing` | `parseBillingPath` or not found | `BillingGroup` | yes | none |
| `dashboards` | `parseDashboardsPath` | `DashboardsFeature` | no | `scopeToWorkspace`, `renderTransferOwnership` |
| `docs` | `parseNotebookPath` | `DocsFeature` | no | none |
| `ecosystems` | `parseEcosystemsPath` | `EcosystemsFeature` | yes | none |
| `games` | `parseEcosystemsPath` | `GamesFeature` | yes | none |
| `gamification` | `parseGamificationPath` | `GamificationFeature` | yes | none |
| `integrations` | `parseIntegrationsPath` | `IntegrationsFeature` | yes | none |
| `knowledgebases` | `parseKnowledgeBasesPath` | `KnowledgeBasesFeature` in `WorkspaceKnowledgeBases` | no | none |
| `notebook` | `parseNotebookPath` | `NotebookFeature` | no | none |
| `orgs` | `parseOrganizationsPath` | `OrganizationsFeature` | yes | none |
| `personabuilder` | `parsePersonasPath` | `PersonasFeature` | yes | none |
| `personas` | `parsePersonasPath` | `PersonasFeature`, `profileSection` | yes | `scopeToWorkspace`, `renderChatPane`, `renderProject`, `renderTransferOwnership`, `renderIntegrations` |
| `products` | `parseEcosystemsPath` | `ProductsFeature` | yes | `renderFeaturePanel`, `renderTransfer`, `renderTransferOwnership`, `labels` |
| `projects` | `parseProjectsPath` | `ProjectsFeature`, `profileSection` | no | `renderTransferOwnership` |
| `registries` | `parseRegistriesPath` | `RegistriesFeature` | no | none |
| `research` | `parseResearchPath`, with `workspaceHref` | `ResearchFeature` | no | `baseIsFeatureRoot`, `scopeToWorkspace` |
| `storage` | `parseStoragePath` or not found | `StorageGroup` | yes | `renderTransfer`, `renderAllData` |
| `teamregistry` | `parseTeamsPath` | `TeamsFeature` | no | `scopeToWorkspace` |

Seam types: `DashboardsHostSeams` (`scopeToWorkspace?`, `renderTransferOwnership?` taking a group of id and name), `PersonasHostSeams` (`scopeToWorkspace?`, `renderChatPane?` taking a persona, `renderProject?` taking a persona id, `renderTransferOwnership?` taking a persona, `renderIntegrations?` taking an ecosystem id), `ProductsHostSeams` (the four props of `ProductsFeature` it forwards), `ProjectsHostSeams` (`renderTransferOwnership?` taking a project of id and name), `ResearchHostSeams` (`baseIsFeatureRoot?` default false, `scopeToWorkspace?`), `StorageHostSeams` (`renderTransfer?`, `renderAllData?` taking an ecosystem id or undefined), `TeamsHostSeams` (`scopeToWorkspace?`).

Package: ESM, Apache-2.0, version 0.1.0; scripts `build` (tsup then declaration emit with `tsconfig.build.json`), `dev`, `clean`, `lint` (`tsc --noEmit`) and `test` (`vitest run`). The `exports` entries carry a `development` condition pointing at `src` so `next dev` gets hot reload, and production resolves `dist`.

## Deep Linking

| Platform | URL Pattern |
|----------|-------------|
| Apple | Not applicable: no native app uses this package |
| Android | Not applicable: no native app uses this package |
| Web | A site's own host mounts its model at `/<workspace>` and, for the workspace-less entry every cross-site link names, at `/home`; the hub mounts the same model at `/<workspace>/<siteId>`. Below the workspace the grammar is the feature's own: a placeholder site, and `shipr`, accept nothing; `storage` accepts a member and an entity (two segments, the first naming a real member); `billing` accepts a member and, under `stripe`, `offers` and `payers` only, an entity; `integrations` accepts a destination and an optional config id; `orgs` accepts an organization slug and a topic with a tail; `notebook` and `docs` accept a category chain and an open note behind a separator; `gamification` accepts the ecosystems grammar (product, topic, leaf, entity); `research` on a site host puts the list at `/<workspace>/home` and the editor at `/<workspace>/edit`, and on a host whose base is the feature root puts the list at the base and an open paper at `/<base>/<docId>` |

## Localization

The source has no localization mechanism; all strings are English literals in the helpers and the two blurb constants, and every other string comes from the features and the placeholder the models mount.

| String Key | Default (en) | Context |
|-----------|-------------|---------|
| none (literal) | Loading… | Lazy pane loading text |
| none (literal) | Public personas | Profile personas heading |
| none (literal) | View persona | Profile personas link |
| none (literal) | <subject> has no public personas. | Empty persona roster, subject This user or This organization |
| none (literal) | <subject> has no public projects. | Projects profile section |
| none (literal) | <title> for this <scope> is managed in the <where>. | Elsewhere pane |
| none (literal) | Notes / Documents / Research / Planning / Narratives / Teams / Email Signup | Elsewhere pane titles |
| none (literal) | Agentic Developer Hub | Where a surface is managed |
| none (literal) | Direct messages are paused while the per-product Messaging tool ships — you'll find email and SMS to a product's customers under Product ▸ Messaging in the meantime. | `messages` blurb |
| none (literal) | Narratives is being rebuilt to be scoped to the workspace you're in — the view here was a single published bundle that showed every visitor the same stories, whichever user or organization they opened it as. | `narratives` blurb |

## Accessibility Options

| Option | Behavior |
|--------|----------|
| Reduce Motion | The package adds no animation of its own |
| Increase Contrast | Not handled in this package; colours come from the host's tokens |
| Differentiate Without Color | Every state in this package is carried by text, so colour is never the only signal |

## Feature Flags

Not applicable: the package reads no feature flag. Whether a site is mounted at all, and which workspaces may open it, is decided by the hub's routes and the shell, not by the models.

## Analytics

| Event | Properties | When |
|-------|-----------|------|
| none | n/a | The source emits no analytics events |

## Privacy

- **Data collected**: None of its own. The models route and compose; names, slugs, personas and everything else pass through the mounted features and `@adh-sdk/*` calls to the host's backend.
- **Storage**: Nothing is stored by this package.
- **Transmission**: Only through the mounted features; the one fetcher the package supplies is `authedFetch` from `@adh-sdk/auth/client` to `shipr`, a Bearer-authed fetch that refreshes the access token once on a 401.
- **Retention**: None in the package.

## Logging

Subsystem: not applicable (web) | Category: none

The package has no logger and files no incident; failures belong to the mounted features.

| Event | Level | Message |
|-------|-------|---------|
| none | n/a | The source logs nothing |

## Platform Notes

- **SwiftUI**: Not applicable: Apple apps do not use this package. A port would keep the site list as a Swift enum, one case per site, and give each a view builder; placeholder sites would share one `ContentUnavailableView`, and a feature site would parse its remaining path components into a typed selection before building its view.
- **Compose**: Not applicable: this package is not used on Android. A port would hold the site list as a sealed interface or enum, a navigation graph with one destination per site that reads its path arguments into a typed selection, and one empty-state composable for every placeholder.
- **React/Web**: The source platform. `src/index.ts` is the directive-free id list, `src/sites/<id>.tsx` is one client module per site, and `feature-panels.tsx`, `ProfilePersonas.tsx` and `ProfileProjects.tsx` are the helpers; the build emits one chunk per site with the `use client` directive preserved. Keep the four lists in step: adding a site means adding its id to the constant, its subpath to `package.json`, its entry to `tsup.config.ts` and its file to `src/sites`, which the test then confirms. Follow WCAG 2.1 AA for contrast and focus in whatever a model mounts. The Billing, Products and Shipr sites mount [adhfeatures.ingredient.features.billing](cookbook:5b817ab4-0e67-40fa-a081-4c5d9dab6e62), [adhfeatures.ingredient.features.products](cookbook:7662b73b-7d6e-4ba3-867d-bf3c168828cd) and [adhfeatures.ingredient.features.shipr](cookbook:7336bd7d-4c87-4fbb-aef1-abdb95eb0607).
- **AppKit / UIKit**: Not applicable: Apple apps do not use this package. A native port starts from a sidebar source list of sites in an `NSSplitViewController` or `UISplitViewController`, with one detail view controller per site and a single placeholder view controller shared by the 29 placeholder sites.
- **WinUI 3**: Build a site registry as a static dictionary from site id to a page type, 49 entries, with the id list as an array that a unit test compares against the registry keys and against the files in the Pages folder (the same four-way check the web test makes). Host the sites in a `NavigationView` whose `MenuItems` are generated from the registry, with a `Frame` as content that navigates on `SelectionChanged`. A feature site is a `Page` whose `OnNavigatedTo` receives the path below the workspace as the navigation parameter, parses it into a typed selection (a record) and refuses an invalid path by navigating to a not-found page, as `noSubPath` and the billing and storage grammars do. The placeholder is one `Page` with a centred `StackPanel` holding a `TextBlock` for the site label and a wrapped `TextBlock` with `MaxWidth` for the blurb, parameterised by site id and optional blurb. Host seams become constructor-injected delegates or an interface on the page's view model, each optional, with the page hiding its transfer or chat section when the delegate is null. The persona profile section is a `UserControl` with an `ItemsControl` whose template is a `Border` (`CornerRadius` 8, `BorderThickness` 1) holding the name and a `HyperlinkButton` labelled "View persona"; the empty case is a `TextBlock`. Lazy panes use a `ProgressRing` while the page loads, and a failed load should show an `InfoBar` with `Severity` Error, which the web source does not do.

## Reference Implementations

| Platform | Location | Conformance |
|----------|----------|-------------|
| web | `packages/web/packages/site-homes/src/` | confirmed (1.0.0) |

## Design Decisions

**Decision**: Every site is its own entry, with no barrel of models, and the `.` entry is data only.
**Rationale**: A barrel that imported all 49 to build a lookup would hand every consumer the whole fleet's feature packages in one chunk, which is the one thing per-entry splitting buys; a caller that needs a model names it statically, the way a route does.
**Approved**: pending

**Decision**: The site list is written four times (constant, exports, tsup entries, files) and a test asserts they agree.
**Rationale**: Each list serves a different consumer (enumeration, import, build, source), and a site added to one and missed in another either never builds, cannot be imported, or is invisible to consumers that enumerate; the test is the only check that covers all four.
**Approved**: pending

**Decision**: The three helper modules live in `src/sites` but are named in the test's helper list, and are not sites.
**Rationale**: The helpers are shared by sites (`feature-panels` by `products`, the profile sections by `personas` and `projects`), and the test subtracts them from the file list instead of moving them to another directory.
**Approved**: pending

**Decision**: The profile sections live in this package and not in the feature packages (`@adh-sdk/personas`, `@adh-sdk/projects`).
**Rationale**: They import the adh vocabulary tier (`@adh-sdk/adh/profile`, `@adh-sdk/adh-registry`, `@adh-sdk/adh/header`), which a portable feature package may not do; a site is a consumer of that vocabulary and this component's whole job is one site's `profileSection`.
**Approved**: pending

**Decision**: `ProfileProjects` renders only the empty state.
**Rationale**: The source states that the project table has no visibility column, so no project can be public today and "no public projects" is the honest answer for every principal; the component is to grow a client fetch keyed on the principal's slug when a visibility column arrives.
**Approved**: pending

**Decision**: `ProfilePersonas` renders addresses and not attributes, and does not filter by visibility.
**Rationale**: The user card above it already lists each persona's name, visibility and description, so this section adds the address; the roster arrives already audience-filtered by the backend, so a link is not a promise the recipient can open it (a `hub`-visibility persona resolves for a signed-in viewer and is not found for an anonymous one).
**Approved**: pending

**Decision**: `ProfilePersonas` takes its host from `useClientHost` and falls back to the production address before mount.
**Rationale**: A client component still renders on the server first, where `location` is undefined; reading it directly would make the server and the first client render disagree on every link and log a hydration error. `siteProdUrl` is a correct absolute address in every environment, only not the environment-local one, until the post-mount render.
**Approved**: pending

**Decision**: `scopeToWorkspace` is a boolean seam and not a slug.
**Rationale**: The slug is already in the render context, so what a host contributes is the decision, and naming the decision keeps the open question of how the workspace scopes the list legible instead of settling it by copying one host's behaviour into a shared model.
**Approved**: pending

**Decision**: `research` takes `baseIsFeatureRoot` as a host seam, defaulting to the site's own two-base layout.
**Rationale**: On the site, `/<workspace>` is an author's public paper index, so the gated list is one segment down at `/home` and the editor is its own route at `/edit`; the shell computes one base per site, so the second must be derived. It is a fact about the host's URL space, not a preference, because a wrong value publishes links the host's route tree does not have.
**Approved**: pending

**Decision**: `products` lets a host replace the site's `renderFeaturePanel` wholesale.
**Rationale**: The seam is one function over `HOST_RENDERED_TOPIC_IDS`, and a host that has real panes for those ids has them for all of them (the hub's is its workspace feature-panel registry); merging the two would give a surface that is neither host's.
**Approved**: pending

**Decision**: `feature-panels` declares no sub-path parameter for the three panes it hosts and returns the raw id for an unknown topic.
**Rationale**: Dashboards and all-data keep their selection internal and billing is mounted without a URL selection, so declaring the parameter and dropping it would promise a deep link the site cannot honour; the raw id is ugly but names the gap, where nothing would read as a bug.
**Approved**: pending

**Decision**: `feature-panels` imports the billing context hook from the `./context` subpath and loads the heavy panes through `next/dynamic`.
**Rationale**: A hook cannot go through `next/dynamic`, and a static import from the barrel would load every billing pane and the integrations pane on the page, so the deferral would defer nothing.
**Approved**: pending

**Decision**: `messages` and `narratives` export their blurbs as strings.
**Rationale**: The hub renders both features as embedded panes that cannot reach a model's `render`, so a shared string, and not a shared component, keeps the page and the pane from giving different reasons.
**Approved**: pending

**Decision**: The `narratives` placeholder replaced an embedded bundle and keeps `noSubPath`.
**Rationale**: The source's own comment states that the old view was one published bundle that showed every visitor the same stories in every workspace, which a workspace chooser misstates, so the embed was removed and the site waits for a workspace-scoped rebuild; with nothing to deep-link into, a wide grammar would send any path to the same placard.
**Approved**: pending

**Decision**: `community` keeps the placeholder after its forum board moved to `/forum`.
**Rationale**: The source's comment states that `/home` is the family's redirect signal, so the board moved rather than redirect and diverge from the other sites.
**Approved**: pending

**Decision**: `ToolkitQueryProvider` is mounted by the site for the features that read through the toolkit's query cache.
**Rationale**: A linked package gets its own physical copy of the query library, so a host-built client is invisible to the toolkit's hooks; the surfaces that hold data in plain component state (`notebook`, as the source notes) mount none.
**Approved**: pending

**Decision**: Counts in prose comments match the lists: 49 sites.
**Rationale**: A comment that disagrees with the lists misleads a reader into thinking a site is missing; `src/index.ts` and `package.json` say 49, and `tsup.config.ts`'s "the other 48" is every site but the one being mounted.
**Approved**: pending

## Compliance

| Check | Status | Category |
|-------|--------|----------|
| should-separate-ui-logic-and-data ([adc.principle.separation-of-concerns](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/1357be12-5a58-4143-a570-849c114770c5)) | passed | Best Practices |
| must-unit-test-business-logic ([adc.guideline.implementing.testing.testing](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/42220186-4305-45cd-8e7d-a8d1172b6fbd)) | partial | Best Practices |
| should-return-typed-errors ([adc.principle.fail-fast](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/425271ea-92b6-4df6-9a83-94795f1be377)) | partial | Best Practices |

Each site is its own module with its grammar imported from the owning feature, the id list is a data-only entry that imports nothing, and the shared helpers are separate modules, so separation of concerns passes. The one test asserts the four-way site-list invariant and nothing else, so the status is partial: no test renders a model, checks that a placeholder's `siteId` equals its file name, checks the helper outputs or the host-seam wiring, and the export shapes are not asserted. Refused paths are the not-found response and an unknown Products panel id renders its raw id, but the lazy panes give a loading state and no failure state (the open question on `dynamic-import-failure`), so explicit error handling is partial.

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.2 | 2027-01-01 | Mike Fullerton | Compliance cites guideline rules in place of the retired compliance checks |
| 1.0.1 | 2026-12-03 | Mike Fullerton | Prose matches the source comments: the tier and boundary note, and 49 sites |
