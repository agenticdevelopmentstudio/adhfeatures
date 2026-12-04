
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

**Decision**: Counts written as 48 in prose comments are stale and are left as written in source.
**Rationale**: The comments in `src/index.ts`, `package.json` and `tsup.config.ts` mention 48 sites while the lists and the test hold 49; the requirements here follow the lists and the test, and the stale comments are recorded so that no implementation copies the wrong number.
**Approved**: pending

