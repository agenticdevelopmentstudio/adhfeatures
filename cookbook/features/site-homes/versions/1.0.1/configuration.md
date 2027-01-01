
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

