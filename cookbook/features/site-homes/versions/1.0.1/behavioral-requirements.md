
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

