---
title: "shipr Console"
type: ingredient
version: 1.0.1
status: review
language: en
created: 2026-12-03
modified: 2027-01-01
author: mfullerton
copyright: 2026 mfullerton
license: MIT
summary: "The web shipr console: a repository rail, a per-repository branch ladder and live run output over the /api/v1/shipr endpoints, with deploy, register, import/export and settings dialogs."
platforms:
  - typescript
  - web
tags:
  - shipr
  - deployment
  - pipeline
  - console
  - web
depends-on: []
related:
  - e5c0d856-2aa0-45f3-b171-c548098fbdfb/fe75c37d-af15-4409-8a51-fb9a8d87d88d
references:
  - packages/web/packages/shipr/package.json
  - packages/web/packages/shipr/sources.css
  - packages/web/packages/shipr/src/index.ts
  - packages/web/packages/shipr/src/home.tsx
  - packages/web/packages/shipr/src/ShiprConsole.tsx
  - packages/web/packages/shipr/src/RepoView.tsx
  - packages/web/packages/shipr/src/GroupDetailPane.tsx
  - packages/web/packages/shipr/src/client.ts
  - packages/web/packages/shipr/src/shipr-wire.ts
  - packages/web/packages/shipr/src/types.ts
  - packages/web/packages/shipr/src/live.ts
  - packages/web/packages/shipr/src/selection.ts
  - packages/web/packages/shipr/src/freshness.ts
  - packages/web/packages/shipr/src/dialogSurface.ts
  - packages/web/packages/shipr/src/activity/LogLines.tsx
  - packages/web/packages/shipr/src/activity/useRunLog.ts
  - packages/web/packages/shipr/src/activity/useRunningRepos.ts
  - packages/web/packages/shipr/src/activity/useRuns.ts
  - packages/web/packages/shipr/src/configure/ConfigureDialog.tsx
  - packages/web/packages/shipr/src/configure/ConnectionsDialog.tsx
  - packages/web/packages/shipr/src/configure/OrgDefaultsForm.tsx
  - packages/web/packages/shipr/src/exchange/apply.ts
  - packages/web/packages/shipr/src/exchange/document.ts
  - packages/web/packages/shipr/src/exchange/files.ts
  - packages/web/packages/shipr/src/exchange/ImportDialog.tsx
  - packages/web/packages/shipr/src/exchange/plan.ts
  - packages/web/packages/shipr/src/forge/existence.tsx
  - packages/web/packages/shipr/src/forge/useForgeCatalogue.ts
  - packages/web/packages/shipr/src/ladder/columns.ts
  - packages/web/packages/shipr/src/ladder/Ladder.tsx
  - packages/web/packages/shipr/src/report/RepoReport.tsx
  - packages/web/packages/shipr/src/report/useRepoReport.ts
  - packages/web/packages/shipr/src/settings/env.ts
  - packages/web/packages/shipr/src/settings/SettingsDialog.tsx
  - packages/web/packages/shipr/src/settings/SettingsForm.tsx
  - packages/web/packages/shipr/src/toolbar/actions.ts
  - packages/web/packages/shipr/src/toolbar/dialogs.tsx
  - packages/web/packages/shipr/src/toolbar/RegisterWizard.tsx
  - packages/web/packages/shipr/src/toolbar/Toolbar.tsx
  - packages/web/packages/shipr/src/tree/levels.ts
  - packages/web/packages/shipr/src/tree/RailMenu.tsx
  - packages/web/packages/shipr/src/tree/toLevels.tsx
  - packages/web/packages/shipr/src/tree/useTree.ts
approved-by: ""
approved-date: ""
id: 7336bd7d-4c87-4fbb-aef1-abdb95eb0607
---

# shipr Console

## Overview

`@adh-features/shipr` is the web console for shipr, the pipeline that moves a repository's branches from main through prepared and ship to the testing, staging and production environments. It is a set of React components, a typed HTTP client, two live-stream helpers and one stylesheet. It has no server of its own: everything goes to `/api/v1/shipr` on the host site.

`ShiprHome` is the one-call entry. A host gives it an already authenticated `fetcher` and a workspace slug; it builds the client, reads the forge connections and renders `ShiprConsole`. `ShiprConsole` is the surface itself: a rail of folders and repositories on the left, with a detail pane on the right that shows one repository (its branch ladder and the output of its latest run) or a folder (one such section per repository filed under it). A toolbar starts Status, Prepare and Deploy runs on the selection, Cancel stops them, Configure opens the registered-repository manager and Integrations opens the forge accounts.

Pieces that do not need a browser are separate entries so a server component or a route handler can use them: `./types` and `./client` carry no `'use client'` directive and are deliberately not re-exported from the barrel. `./sources.css` is imported once by the host and chains the stylesheets the components rely on.

The source is hard-coded English, has no analytics, flags or logging of its own, and holds no secrets: credentials live in the forge integrations, which the console only opens.

## Behavioral Requirements

### Entry and wiring (ShiprHome, ShiprConsole)

- **home-client**: `ShiprHome` MUST build one client from `fetcher` and `workspaceSlug` and MUST rebuild it only when either changes.
- **home-connections**: `ShiprHome` MUST read the forge connections on mount (and again whenever the client is rebuilt), keep `connections` undefined until the first read lands, and MUST pass `onConnectionsChanged` so a dialog can ask for a re-read.
- **home-connections-failure**: When the connections read fails, `ShiprHome` MUST record only the error and MUST leave an already-loaded list in place. A read that settles after unmount MUST NOT update state.
- **console-keyed**: `ShiprConsole` MUST remount its whole state when the client's workspace changes, so no selection, queue or error from one workspace survives into the next.
- **console-detail-pane**: With a repository focused the detail pane MUST be `RepoView` with live following on; with a folder focused it MUST be `GroupDetailPane` under a title naming the folder and counting "1 repository" or "N repositories"; with nothing focused it MUST show the hint "Choose a repository to see where its branches are standing, or a folder to see what was last run across everything in it."
- **console-layout**: The rail and the detail MUST sit side by side on a desktop column and MUST fold to a single pane at phone width, in both directions and when the window starts narrow. The detail has a minimum width of `32rem`.
- **console-select**: Choosing a row MUST set the focus and truncate the folder path to that row (a folder extends it). Batch selecting turned on MUST seed the ticked set with the current focus; turned off MUST clear the batch.

### Runs started from the toolbar

- **console-run-fanout**: Status and Prepare MUST post runs sequentially, one per target scope per operation, in selection order. The press MUST mark the action pressed (remounting the detail pane) before the first request is awaited.
- **console-run-partial**: When a later run in a sequence fails to start, the console MUST show the error and MUST still queue the runs already started.
- **console-deploy-order**: A deploy request MUST post the prepare run first when requested, then one `deploy` run per chosen environment, in the order the request lists them. The deploy dialog hands the environments over in ladder order (testing, staging, production), whatever order they were ticked in. Each of these steps goes out once per target scope.
- **console-queue-handoff**: The console MUST keep the ids of the runs it started as a queue. When the head run is finished it MUST be dropped and the tree and panes re-read; the active-action marker MUST clear when the queue empties.
- **console-cancel**: Cancel MUST cancel the queued runs one at a time in queue order and MUST stop at the first failure and show it. Only runs actually stopped MUST leave the queue.
- **console-auto-status**: When exactly one repository is focused, the Status action is enabled, its last read is stale and it has not been asked about within the hour, the console MUST start a `status` run on it by itself. The console MUST remember, per repository and for its own lifetime, when it last asked, so it MUST NOT fire again within the hour (which covers the time that read is out), MUST NOT fire for a caller who may not read, and MUST NOT spend a run on a read less than an hour old.
- **console-walk-refresh**: When the set of repositories being worked on changes, the console MUST re-read the tree but not the detail panes.
- **console-error-alert**: A fault MUST be raised once as a dismissable alert titled "shipr hit a problem" (tone error). After dismissal the same live fault MUST re-raise only after 60 seconds. A fault with an empty message MUST NOT raise.

### Registration, import, provisioning

- **console-register**: Registering from the wizard MUST call `configure` once per body, sequentially, and MUST re-read everything in a `finally`. It MUST NOT queue a run, because it provisions nothing.
- **console-provision**: Provisioning a development repository MUST run `register` with scope kind `dev_repo`, queue the run, wait for it to settle, then re-read. A failed run MUST reject with the run's last error line.
- **console-import**: An import MUST apply the plan, then queue the runs of the registrations. When applying fails part-way the console MUST queue the runs already started, re-read, and re-throw the error.
- **console-remove**: Removing a repository from Configure MUST run `unregister` with scope kind `dev_repo`.
- **console-folders**: Creating a folder MUST post it under the folder the rail is listing. Rename MUST work on exactly one folder. Delete MUST be sequential and stop at the first refusal; in a `finally`, when at least one folder was deleted, it MUST truncate the path at the first deleted folder on it, clear the focus only if the focused row was a deleted folder, untick only the deleted folders, and re-read.
- **console-move**: Move MUST be sequential and stop at the first refusal. In a `finally`, when at least one row moved, it MUST untick only the rows that moved and re-read.
- **console-settings-save**: Saving settings MUST make one `updateRepo` per repository carrying only the keys that changed, MUST skip an empty body, and MUST re-read if anything was written. Saving organisation defaults MUST NOT re-read the tree.
- **console-connections-hash**: The console MUST open the connections dialog on mount when the address carries `#connections`, and MUST write that fragment while the dialog is open.

### HTTP client (createShiprClient)

- **client-base-path**: Every call MUST go under `/api/v1/shipr` on the site, not the backend mount.
- **client-workspace**: The client MUST hold its workspace fixed from construction and MUST append `?workspace=<slug>` to the tree read, the folder calls, register and configure, the organisation-defaults calls, run creation and the runs list. It MUST NOT append it to a call on an item an id already names (a repository, a run, its events or a connection), and MUST omit the parameter entirely when the slug is absent or empty.
- **client-connections-unscoped**: Reading the forge connections MUST be sent without a workspace, even when the client has one.
- **client-escape-ids**: Ids placed in a path MUST be escaped.
- **client-content-type**: A JSON content type MUST be sent only when there is a body.
- **client-snake-case**: Request bodies MUST be written in snake_case and responses mapped back to the camelCase domain explicitly, field by field. Updating a repository or a folder MUST be a POST on the item.
- **client-run-times**: A mapped run's `createdAt` MUST come from the Unix `created` field, and `updatedAt` MUST be `finished_at`, else `started_at`, else `createdAt`. Step timestamps MUST be null.
- **client-queued-run**: A queued run MUST be answered as `runId`, for run creation and for the per-repository operations alike. Registering MUST answer the queued run's id together with the mapped development repository, and cancelling MUST map the run the server returns.
- **client-configure**: `configure` MUST send `provision: false` and MUST map the answer to the development repository, its deployment rows and the optional notes. No run id is read, because no run is queued.
- **client-unregister**: Unregistering a repository through the client MUST be a DELETE on the repository with no body, answered as a queued run id.
- **client-events-cursor**: An events request MUST send its cursor explicitly even at zero, and MUST drop an absent limit or repository.
- **client-declaration**: Reading a connection's declaration MUST be an `include[]=declaration` read of the connection.
- **client-errors**: A non-ok response MUST become an `Error` whose message is the backend's `error.message` envelope when present, else the raw body text, else the status and status text. A fetcher that rejects is not caught: its own error reaches the caller unchanged.
- **client-delete-tombstone**: A successful delete MUST resolve without reading the body, and a refused delete MUST throw rather than resolve.
- **client-retry**: The client MUST NOT retry or back off. A rejected fetcher or a non-ok answer on any call is thrown once to the caller, which decides what to show.

### Live streams (watchRun, watchWorkspaceRuns, useRunLog, useRuns)

- **live-run-stream**: `watchRun` MUST open one server-sent-event stream for a run carrying `line`, `state` and `end` events, MUST close it on `end`, and MUST pass `after` (only when above zero) and `repo` (only when given) as query parameters plus an `onPoll` fallback. A `state` event and the final `end` event both report the run's state.
- **live-malformed**: A frame that does not parse MUST be dropped rather than thrown.
- **live-workspace-stream**: `watchWorkspaceRuns` MUST subscribe to `run` events on `/runs/stream`; a tick carries identity and state, never output.
- **runlog-no-initial-fetch**: A live `useRunLog` MUST open no subscription without a run id and MUST NOT fetch a first page; the stream replays from zero itself.
- **runlog-dedup**: A line the poll and the stream both delivered MUST be rendered once; a line only the poll saw MUST be picked up; polling MUST resume from the mark already reached.
- **runlog-cap**: The log MUST keep at most `MAX_LINES` (5000) lines, drop the oldest first and count what it dropped.
- **runlog-narrow**: A repository id MUST narrow the stream and the poll server-side to that repository's slice, dropping run-level narration; none keeps everything.
- **runlog-finished**: With `live` false the hook MUST open no stream and MUST page to the end, stopping on a done page, on a pass that moved the mark nowhere, or on a failed read.
- **runlog-identity**: The hook MUST reset and resubscribe when the run, the repository or the live flag changes, MUST NOT resubscribe merely because the client object was recreated, and MUST close on unmount.
- **runlog-error**: A failed poll SHOULD be surfaced as the log's error without discarding the lines already held.
- **runs-live-list**: `useRuns` MUST read the workspace's runs, apply a tick's state and update time to the run it names, and re-read when a tick names a run it has never seen. It MUST NOT invent fields a tick does not carry.
- **runs-workspace-guard**: Runs read for another workspace MUST read as no runs, and a tick arriving after the workspace changed MUST be ignored.
- **runs-finished**: A run is finished only when it is known and terminal; an unknown run MUST read as not finished.
- **runs-running-repos**: A queued or running run in the console's queue scoped to one repository (`deploy_repo`) MUST count as that repository working. For a queued run of any other scope (a folder, a development repository or everything) the console MUST poll the run's steps (every 750 ms, and only while such a run is out), take that run's running step, else its highest-ordinal step, and MUST leave the spinners as they were when a poll fails.
- **settle-resolve**: `useSettle` MUST resolve when the run reaches `succeeded`, including a run already terminal, and MUST NOT settle while the run is going.
- **settle-reject**: It MUST reject with the run's last `err` line (read across pages), with "The run was cancelled before it finished." for a cancelled run without reading its log, and with a sentence pointing at the activity list when no error line is found or the log cannot be read.
- **settle-orphans**: A wait parked against a stream that ends (workspace change or unmount) or that a second wait on the same run displaces MUST reject rather than hang.

### Selection, toolbar state and tree

- **selection-targets**: The targets MUST be empty with no selection; the focused row when batch selecting is off; the ticked batch when batch selecting is on and anything is ticked; the focus when it is on and nothing is ticked. A leftover batch MUST be ignored while batch selecting is off.
- **selection-keys**: A row's key MUST be its kind and id together so a folder and a repository with the same id stay distinct; ticking MUST preserve tick order and return a new array.
- **toolbar-pending**: While the caller's access verbs are unknown every verb-gated button MUST be pending with the reason "Still reading what you may do in this workspace."
- **toolbar-reasons**: A disabled button MUST always carry a reason, and a missing verb MUST be named ahead of a missing target. The reasons are listed under Configuration.
- **toolbar-pipeline**: Status MUST need the R verb; Prepare and Deploy MUST need U. All three MUST need a selection and MUST be disabled while a run is in flight.
- **toolbar-cancel**: Cancel MUST be enabled only while work is out and the caller has U.
- **toolbar-always**: Configure, Integrations and Batch Select MUST always be enabled with no reason, even with no selection, no verbs and a run in flight.
- **toolbar-register**: Register MUST need C regardless of the selection. Unregister MUST need D and at least one repository. Both MUST be disabled while a run is in flight.
- **toolbar-folders**: New folder MUST need C. Rename MUST need U and exactly one folder, and MUST refuse a batch holding a repository. Delete MUST need D and at least one folder, MUST refuse when a repository is in the batch, and MUST say that Unregister removes a repository. Move MUST need U, a selection and at least one folder to move into. Settings MUST need a selection of one target.
- **toolbar-scope**: A folder MUST scope a run as `group` and a repository as `deploy_repo`.
- **tree-order**: Folders MUST sort by position then name, repositories by position then slug then shard; only direct children of the asked folder MUST be listed.
- **tree-orphans**: A repository whose folder the caller cannot see MUST surface at the root, and MUST NOT once its folder is visible. `flattenGroups` MUST drop folders no root reaches.
- **tree-levels**: `planLevels` MUST always return the root rail (id `shipr-root`, titled by its `rootTitle` option, default "Repositories"; the console passes "Projects"), one rail per opened folder (id `shipr-group-<id>`), and MUST truncate a stale path when a folder was deleted or moved out from under it. `pathToGroup` MUST stop on a cycle.
- **tree-descendants**: `descendantsOf` MUST read in rail order, a folder's own repositories before its sub-folders' contents, name each repository by the folders between it and the start joined by a slash, include orphans from the root, and be empty for an unknown or empty folder.
- **tree-read**: `useTree` MUST read the whole tree in one request, count only reads that landed, and on a failed read keep the previous tree only for the same workspace. Rows MUST be tagged with their workspace so another workspace reads as null.
- **tree-move-destinations**: Move destinations MUST exclude every moving folder and all its descendants at any depth, MUST be listed in rail order, and MUST drop folders no root reaches.
- **tree-rows**: A repository row MUST be labelled by `displayName`, else the short name of its development slug, else of its own slug. An unregistered row (`registeredAt` null) MUST be marked blocked with a warning icon. A row working MUST show a spinner, else a status dot: muted "never read", green "settled", orange "behind".
- **freshness-window**: A status read MUST be stale when it is absent, unparseable, or older than one hour (`STATUS_MAX_AGE_MS`).

### Detail views (RepoView, GroupDetailPane, Ladder, RepoReport, LogLines)

- **repo-view-heading**: `RepoView` MUST head the pane with the repository's label and the latest run's finish time on the same row; standalone it MUST be an `h2` that also names its folder, stacked inside a folder it MUST step down to `h3` and prefix the sub-folders between the folder and the repository.
- **repo-view-reads**: `useRepoDetail` MUST re-read when the runner arrives and again when it leaves, and MUST NOT re-read while other repositories are being walked. An error MUST render as error text; no detail yet MUST render a spinner reading "Reading the repository…".
- **repo-view-ladder-null**: A null ladder (never read) MUST say "Never read — run status to see where this repository’s branches are standing." and MUST stay distinct from a read ladder with no rows.
- **repo-view-pending**: While the latest run is not terminal and the ladder was read before that run was created, the ladder MUST be hidden. It MUST return as soon as the ladder's read is at or after the run's creation, and a finished run's ladder MUST NOT be hidden however old.
- **group-pane-stack**: `GroupDetailPane` MUST be labelled "<title> activity", draw no title bar of its own, and draw one `RepoView` per descendant in rail order without live following; only the section whose repository is working MUST re-read. An empty folder MUST say "Nothing is filed in this folder yet. Add a directory or register a repository from the gear menu above."
- **ladder-shape**: `Ladder` MUST be a table labelled "Pipeline ladder" with a row per commit and one fixed-width cell per column the backend sent; a rung not at that commit MUST stay blank and `aria-hidden`, never omitted.
- **ladder-colour**: Columns MUST be coloured main text, prep blue, ship green, test teal, stag gold, prod pink; an unknown column MUST fall back to the text colour. The sha MUST be green only on the last row and only when the pipeline is settled, otherwise gold.
- **ladder-layout**: The age (`when`) MUST be padded to the widest one drawn, and an empty ladder MUST say "No history to show — run status to read this repository’s branches."
- **ladder-select**: Rows MUST be buttons returning the sha only when a commit handler is given, and MUST be plain rows otherwise.
- **report-latest**: A report MUST show the output of the repository's latest run, narrowing to the repository unless the run is `deploy_repo` scoped to exactly it, fetching runs only when none were passed in, and streaming only a run that is not terminal.
- **report-silent**: A report MUST render nothing when there is no error, it is not loading, and either there is no run or its log is done with no lines. It MUST NOT label the output with the operation. It is a section labelled "Latest output"; empty reads "Waiting for output…" and an error renders in red.
- **loglines-follow**: `LogLines` MUST be a focusable `role="log"` without `aria-live`, say "… N earlier lines dropped" for dropped lines, pin to the end when following, release the pin at 8 px or more from the end, and offer "Jump to the end" while following but not pinned.
- **loglines-style**: Output lines MUST read as text, error lines red, meta lines muted and italic; run states MUST be coloured queued muted, running blue, succeeded green, failed red, cancelled orange.

### Dialogs and forms

- **dialog-surface**: Every `DialogContent` and `AlertModal` in the package MUST carry `SHIPR_DIALOG_SURFACE`, which names a minimum button height of `2.25rem` and width of `5.5rem`, because dialogs are portalled out of the console.
- **dialog-submit**: A submitting dialog MUST show busy while its promise is out, close on success, and stay open showing the error message on failure.
- **dialog-name**: The name dialog MUST disable submit for a blank (trimmed) name and MUST submit the trimmed name.
- **dialog-confirm**: A confirmation MUST be a destructive alert with the confirm label and Cancel, and MUST show a failure beneath its text.
- **dialog-deploy**: The deploy dialog MUST open with every box clear and Deploy disabled, enable on any single tick (Prepare alone is complete), offer All and None that leave Prepare alone, hand environments back in ladder order, submit on Return only when enabled, and clear its ticks each time it opens.
- **dialog-move**: The move dialog MUST offer "(top level)" first, indent destinations by depth, and submit null for the top level.
- **wizard-catalogue**: The register wizard MUST read nothing itself (the catalogue is a prop), show one organisation's repositories at a time, keep every organisation in the menu including one whose read failed, filter on the whole slug, and offer an already-registered repository disabled labelled "already registered".
- **wizard-empty**: When there is nothing to pick, the wizard MUST say why in the right words: connections unreadable, that organisation unreadable, no installation connected, or no repositories granted; and MUST offer an Integrations button when one is wired. A stored list MUST stay shown under its refresh error.
- **wizard-submit**: OK MUST stay disabled until a repository is ticked, MUST send all ticked repositories in one call sorted by slug with each one's own connection id and default branch as the main branch, MUST read "Add N" when more than one is ticked, MUST submit on Enter in the filter only with something ticked, and MUST close on Escape without anything above hearing it.
- **forge-catalogue**: `useForgeCatalogue` MUST read every connection unprompted, first from the stored list and then from a forge refresh that replaces it, keep the stored list when the refresh fails with the reason beside it, keep a failed account in the list, hold accounts as unread until connections land, and not re-read on a re-render that changed nothing.
- **forge-verdict**: `verdictFor` MUST answer checking until the forge answers, no-installation when no organisation matches the owner, present when the slug is listed, unreadable when absent and the read errored, and absent otherwise.
- **configure-dialog**: The Configure dialog MUST list accounts, then their repositories, then a detail pane; mark a repository whose deployment repository was added but never made, on the row and on its account; confirm before unregistering and name the row; and arm a press made before the verbs landed rather than drop it.
- **configure-gate**: A bar button the gate refuses MUST look like an ordinary button, and pressing it MUST say why.
- **connections-dialog**: The Integrations dialog MUST write `#connections` when it opens leaving path and query alone, remove it when it closes or unmounts, give back a fragment it displaced, and hand Next a null history state.
- **connections-states**: The dialog MUST say "Loading…" while the workspace's ecosystem resolves, keep the pane when a later re-read fails, and say so when the first read failed or the workspace has no infrastructure ecosystem.
- **export-document**: An export MUST be a `shipr-config-export` document (schema version 1, config version 4, exported by "shipr console"), one entry per deployment repository that has a development source, with its folder and config, and MUST read back through its own parser.
- **export-parse**: Parsing MUST refuse, naming the fault, text that is not JSON, a document of another schema, a different schema version (saying "newer shipr" when it is higher), no projects list, or a project with no directory; and MUST carry unknown config keys through.
- **import-plan**: Each project MUST be planned as new (no deployment repository here), differs (ship branch, environments or folder differ), same, or blocked (names no development repository or deployment repository, or the source is here under another deployment name). A main or prepared branch that differs MUST be noted and left alone, an environment the console does not deploy to MUST be dropped with a note, and a folder name matching more than one folder MUST be planned as a new folder rather than guessed between.
- **import-apply**: Applying MUST create missing folders first, register each new row, patch only the settings that differ, never attempt a blocked row, and on failure MUST throw an error that carries the result of what was already done.
- **import-dialog**: The import dialog MUST NOT import until a file has been read, MUST show the plan and who wrote the file before anything happens, MUST ask for a GitHub App installation only when something will be registered, and MUST stay open showing the failure.
- **settings-flags**: Environment boxes MUST be ticked from the branches a repository names; reticking MUST keep an existing branch name and invent one (the environment's own name) only for an environment with none; untouched environments MUST stay as they were; a folder's box MUST read mixed when its repositories disagree and an empty folder MUST read all-off.
- **settings-save**: Settings Save MUST stay disabled until a box moves and again when it moves back, MUST send the whole desired map, and for a folder MUST write only a touched box to repositories not already that way.
- **provision-button**: A provision or doctor button MUST stay busy for the whole run rather than the request that queued it, draw the run's own failure under itself, say "Checking…" when re-running against an existing pipeline, and clear a previous verdict when pressed again.
- **org-defaults**: The organisation defaults form MUST NOT be drawn before the stored defaults were read, MUST refuse to save with no environment ticked, and MUST say defaults could not be read rather than overwrite them.

### Styles and packaging

- **pkg-exports**: The package MUST export `.` (a client barrel), `./types` and `./client` (without the `'use client'` directive and not re-exported from the barrel) and `./sources.css`.
- **pkg-styles**: `sources.css` MUST chain the sdk component styles, the resource styles and the pane styles by their package names, and MUST add this package's `src` and `dist` as Tailwind sources.

## Appearance

- **Layout**: A rail of folders and repositories beside a detail pane (the hierarchical topic block from the sdk). The toolbar is a wrapping row with Integrations pushed to the far end by a spacer.
- **Ladder**: One row per commit: a fixed-width label per column, the sha, a padded age and the subject, in monospace. A lit cell shows the column key in its colour; an unlit one is blank.
- **Colour**: Design tokens from the host (`apt-text`, `apt-text-muted`, `apt-border`) plus blue, green, gold, orange, red, teal and pink for states and columns; the source states no sizes beyond the `32rem` minimum detail width, `h-[80vh]` dialogs, the `2.25rem` by `5.5rem` button floor and the 16 px gear icon.
- **Dialogs**: Configure is `max-w-7xl`, Integrations `max-w-5xl`, Import `max-w-2xl` with a `max-h-[80vh]` scrolling plan list.
- **Styling**: Tailwind classes generated through `sources.css`; `lucide-react` icons.

## States

| State | Appearance change |
|-------|------------------|
| Nothing focused | Hint sentence in the detail pane; Status, Prepare, Deploy disabled with "Select a repository or a folder first." |
| Reading verbs | Verb-gated buttons pending with "Still reading what you may do in this workspace." |
| Loading repository | Spinner "Reading the repository…" |
| Never read | Ladder replaced by the never-read sentence |
| Ladder pending | Ladder hidden while a newer run has not yet read this repository |
| Working | Spinner on the repository row; the pressed toolbar button shows a spinner and "running" |
| Run in flight | Status, Prepare, Deploy disabled "A run is already in flight."; Cancel enabled |
| Batch selecting | Checkboxes on rows; menu entry reads "Finish Batch Selecting" |
| Unregistered | Row marked blocked with a warning icon |
| Empty folder | "Nothing is filed in this folder yet…" |
| Error | Alert "shipr hit a problem"; inline error text in dialogs |
| Output empty | "Waiting for output…" |
| Output truncated | "… N earlier lines dropped" |

## Accessibility

- The toolbar is `role="toolbar"` labelled "Pipeline actions"; a disabled button's accessible name carries its reason ("Deploy — A run is already in flight."), and the running one reads "<label> — running".
- The rail's gear menu is labelled "Folder and selection actions"; each item carries its reason in its name.
- The ladder is a table labelled "Pipeline ladder" with rows; unlit cells are `aria-hidden`.
- The log is `role="log"`, focusable, and deliberately not a live region, so a streaming deploy does not read out line by line. The output section is labelled "Latest output".
- Row checkboxes are labelled "Select <name>"; a working repository's spinner is labelled "<name> is running"; the status dot has a text label.
- Deploy checkboxes carry their own `aria-label` because the wrapping label names only labelable elements; the environments sit in a `fieldset` with a legend.
- The wizard's organisation menu, filter and list are labelled "Organization", "Filter repositories" and "Repositories".
- Colour is never the only signal: states and verdicts carry text.
- **touch-target-size**: NEEDS REVIEW: Not implemented in source. Behavior undefined. Only dialog buttons have a stated minimum (the `2.25rem` by `5.5rem` floor); the toolbar buttons use the sdk's small button, and the rail gear (a 16 px icon with `p-0.5` padding), the row checkboxes and the ladder rows state no target size. Whether those targets are large enough is a design decision, settled by a minimum hit-area spec for the rail and ladder controls.

## Conformance Test Vectors

| ID | Requirements | Input | Expected |
|----|-------------|-------|----------|
| shipr-001 | client-base-path, client-workspace, client-escape-ids | Tests "mounts under the site rewrite prefix, not the backend mount", "appends the workspace slug when the client has one", "omits the parameter entirely rather than sending an empty slug" and "escapes an id rather than pasting it into the path" | Paths start `/api/v1/shipr`; `?workspace=` present only for a non-empty slug; ids are escaped |
| shipr-002 | client-snake-case, client-content-type, client-run-times | Tests "updates a repository and a folder with POST on the item, in snake_case", "maps a /v1 repository back to the camelCase domain row", "sends a JSON content-type only when there is a body" and "cancels with POST and returns the run mapped from /v1" | POST on the item with snake_case keys; the row is camelCase; no content type on a body-less call; a run's `createdAt` is the ISO form of its Unix `created` |
| shipr-003 | client-queued-run, client-configure, client-unregister | Tests "answers a queued run as runId", "registers on POST /v1/shipr/repos and maps the accepted run", "configures with provision:false" and "unregisters with DELETE on the repository and no body" | `runId` returned; the register answer is mapped; configure sends `provision: false`; unregister is a bodiless DELETE |
| shipr-004 | client-connections-unscoped, client-declaration | Tests "asks for the connections WITHOUT a workspace, even when it has one" and "reads a declaration as an include of the connection" | Connections call has no workspace parameter; declaration is an `include[]=declaration` read |
| shipr-005 | client-events-cursor | Tests "carries the cursor on an events page and drops an absent limit" and "sends the cursor explicitly even at zero — only absent values are dropped" | `after=0` is sent; an undefined limit is not |
| shipr-006 | client-errors, client-delete-tombstone | Tests "unwraps the backend envelope, because a refusal is the interesting answer", "falls back to the raw text when the body is not the envelope", "throws on a refused delete rather than resolving" and "resolves a delete tombstone without reading it" | The envelope message is thrown; else the raw text; a refused delete throws; a tombstone resolves |
| shipr-007 | selection-targets | Tests "is empty when nothing is selected", "lets the batch win over the highlighted row", "falls back to the highlight when select mode is on but nothing is ticked" and "ignores a leftover batch while select mode is off" | Targets follow the four rules |
| shipr-008 | selection-keys | Tests "keeps the two id spaces apart", "preserves tick order, because that is the order the runs are queued in", "does not confuse a folder with a repository of the same id" and "returns a new array rather than mutating the old one" | Keys carry kind; order kept; no mutation |
| shipr-009 | toolbar-pending, toolbar-reasons, toolbar-pipeline | Tests in `actions.test.ts` "stands status, prepare and deploy down with NOTHING selected", "stands them down while a run is in flight, and says why", "never leaves a disabled button without a reason", "offers prepare and deploy only to a caller who may move branches" and "names the missing verb ahead of the missing target" | Every disabled button has a reason; the verb reason wins over the target reason |
| shipr-010 | toolbar-always, toolbar-cancel | Tests "is live in every state — it is how a selection is MADE", "is live with nothing selected, no verbs at all, and a run in flight" and "carries no reason, because it never refuses"; in `Toolbar.test.tsx` "stands the verbs down and Cancel up while work is out" | Configure, Integrations and Select enabled without reason; Cancel enabled only with work out |
| shipr-011 | toolbar-register, toolbar-folders, toolbar-scope | Tests "offers register regardless of the selection", "withholds register from a caller without create", "requires a target for unregister", "renames exactly one folder, and says so when asked for more", "refuses rename when a repository is in the batch", "deletes folders only, and names the repositories as the obstacle", "will not offer move when there is nowhere to move to" and "opens settings for one thing at a time"; `scopeOf` | Each button follows its verb and target rule; a folder scopes as `group`, a repository as `deploy_repo` |
| shipr-012 | tree-order, tree-orphans | Tests in `levels.test.ts` "sorts by position, then breaks ties by name", "breaks a position tie by slug, then by shard", "surfaces a repository whose folder the caller cannot see at the root" and "does not surface it at the root once its folder IS visible" | Order and orphan rules hold |
| shipr-013 | tree-levels | Tests "always returns the root rail, even with an empty tree", "returns one rail per opened folder, plus the folder itself", "truncates on a folder that was deleted while it was open", "truncates on a folder that was MOVED out from under the path", "uses the caller-supplied root title for the outermost rail" and "stops rather than looping if the rows somehow describe a cycle" | Root always present; stale paths truncate; cycles terminate |
| shipr-014 | tree-descendants | Tests "reads in rail order: a folder’s own repositories, then its sub-folders’", "joins nested folder names with a slash", "walks the whole workspace from the root, orphans included", "is empty for a folder id the tree has never heard of" and "is empty for a folder that is genuinely empty" | Descendants are ordered and named as specified |
| shipr-015 | tree-read | Tests in `useTree.test.ts` "counts a landed read, and counts the next one even when nothing changed" and "does not count a read that threw — the old tree is still what is on screen" | The counter moves only on a landed read |
| shipr-016 | tree-move-destinations | Tests in `moveDestinations.test.ts` "removes the moving folder itself", "removes descendants at every depth, not just the direct children", "finds a grandchild listed BEFORE its parent in the flat rows", "orders siblings by position and then name — never by the uuid in `path`" and "drops a folder whose parent is not in the rows" | Destinations exclude the moving subtree and follow rail order |
| shipr-017 | live-run-stream, runlog-no-initial-fetch | Tests in `useRunLog.test.ts` "opens no subscription at all without a run", "does not fetch a first page — the stream replays from zero itself" and "appends lines as they arrive" | No subscription without a run; no first fetch; lines append |
| shipr-018 | runlog-dedup, runlog-error | Tests "drops a line the poll and the stream both delivered", "picks up a line only the poll saw", "polls from the mark it has already reached, not from zero" and "surfaces a failed poll without discarding the log" | One copy of each line; the error is surfaced and lines kept |
| shipr-019 | runlog-cap | Test "drops the OLDEST lines past the cap and counts what it dropped" | Lines past 5000 drop oldest first; `dropped` counts them |
| shipr-020 | runlog-narrow, runlog-identity | Tests "subscribes the stream to that repository", "leaves the stream un-narrowed when there is no repository", "asks the poll fallback for the same slice", "resets and resubscribes when the run being watched changes", "does not resubscribe merely because the client object was recreated" and "closes the subscription on unmount" | Narrowing is server-side; identity is the run, repository and live flag |
| shipr-021 | runlog-finished | Tests "opens no EventSource and pages to the end instead", "stops on a pass that moved the mark nowhere, however the page answers", "stops on a failed read rather than hammering the backend" and "starts streaming when the same run becomes live" | A finished run is paged, never streamed, and always terminates |
| shipr-022 | settle-resolve, settle-reject | Tests in `useSettle.test.tsx` "does not settle while the run is still going", "resolves when the run reaches succeeded", "rejects with the run’s last error line when it fails", "takes the LAST error line, across pages", "points at the log when the run failed without writing to err", "says so plainly when the run was cancelled, and reads no log", "answers a run that is ALREADY terminal, with no further render" and "still reports the failure when the log cannot be read" | Resolve on success; reject with the verdict text in each failure shape |
| shipr-023 | settle-orphans | Test "settles each waiting run on the render that finishes it" together with the rejection paths in the hook's source for a displaced or orphaned wait | A displaced or orphaned wait rejects; each run settles on its own render |
| shipr-024 | runs-live-list, runs-running-repos, runs-finished, runs-workspace-guard | Behavior of `useRuns` and `useRunningRepos` read from source (neither has a test file of its own): the 750 ms step poll, the tick merge and the workspace guards | A tick updates the run it names; an unknown run is not finished; another workspace's rows read as none |
| shipr-025 | console-run-fanout, console-detail-pane | Tests in `ShiprConsole.test.tsx` "asks for a choice before it shows anything", "shows the chosen repository’s ladder, and nothing under it to say there is nothing", "will not run anything while nothing is selected" and "runs the chosen repository once a row is picked" | Hint with no focus; no run without a selection; a run on the chosen repository |
| shipr-026 | console-deploy-order | Tests "opens a form, and stays dead until something is ticked", "turns prepare + two environments into three runs, in that order" and "runs nothing when the form is cancelled" | Prepare then each environment in order; cancelling runs nothing |
| shipr-027 | console-layout | Tests "shows rail and detail together on a desktop column", "folds to one pane when the window is dragged down to a phone", "lands narrow when the phone is the width it STARTS at, not only when dragged there" and "comes back to two panes when the window is dragged wide again" | Two panes on desktop, one on a phone, in both directions |
| shipr-028 | console-error-alert | Tests "raises the failure as a dismissable alert" and "raises nothing at all for a failure that carries no message" | Alert for a real fault; none for an empty message |
| shipr-029 | console-auto-status, freshness-window | Tests "reads one nobody has ever read", "reads one last read more than an hour ago", "spends nothing on one read a minute ago", "does not fire again while the read it started is still out" and "reads nothing on behalf of an operator who may not read" | A stale or never-read single repository is read once; a fresh one and an unauthorised caller are not |
| shipr-030 | console-connections-hash | Tests "reopens Connections when the address names it", "opens Connections from Integrations on the bar, with nothing selected" and "leaves Configure shut on an ordinary load" | `#connections` opens the dialog; an ordinary load does not |
| shipr-031 | connections-dialog | Tests in `ConnectionsDialog.test.tsx` "writes the hash when it opens, leaving the path and query alone", "takes the hash back out when it closes", "takes the hash back out when it is unmounted rather than closed", "takes somebody else's fragment, and gives it back when it closes" and "hands Next a null history state, not the entry Next itself stamped" | The fragment is written, removed and restored as specified |
| shipr-032 | connections-states | Tests "does not draw the pane while it is closed", "keeps the pane when a re-read fails behind the resolved ecosystem" and "says so when the first read failed with no answer" | States render as specified |
| shipr-033 | repo-view-ladder-null, repo-view-pending | Tests in `RepoView.test.tsx` "says nobody has looked yet, rather than throwing, when the ladder is null", "keeps ‘we looked and found nothing’ distinct from ‘nobody has looked’", "hides a ladder older than the run in flight", "shows it again the moment the run has read THIS repository", "leaves a finished run’s ladder alone however old the read is" and "clears a never-read repository too while a run is in flight" | Null ladder sentence; pending hides the ladder; a finished run never hides it |
| shipr-034 | repo-view-heading, repo-view-reads | Tests "puts the time on the heading row, not in a sub-line under it", "shows no time at all for a repository nothing has ever been run against", "heads the pane and names its folder when it stands alone", "steps down a level and drops the folder inside a folder’s stack", "prefixes the sub-folders between the folder and the repository", "re-reads when the runner arrives and again when it leaves" and "sits still while OTHER repositories are being walked" | Heading levels and prefixes; re-reads on the two edges only |
| shipr-035 | report-latest, report-silent | Tests "draws no output block at all when there is nothing to report", "ends in the report when the last run wrote something" and "does not label the output with the run’s operation" | Silent when empty; the report ends the pane; no operation label |
| shipr-036 | group-pane-stack | Tests in `GroupDetailPane.test.tsx` "draws no title bar of its own", "draws each section as the SAME view a repository gets on its own", "re-reads only the section the runner is inside, not all of them", "keeps rail order", "asks each repository for its own latest run" and "says where to start when the folder is empty" | One section per repository in rail order; the empty sentence |
| shipr-037 | ladder-shape, ladder-colour, ladder-layout, ladder-select | Tests in `Ladder.test.tsx` "gives prep and ship different colours", "renders an unknown column plainly rather than invisibly", "tells the operator to run status when there is no history", "keeps a rung that is not at this commit as BLANK, never omitted", "draws only the columns the backend sent", "pads the age so the subjects line up", "greens the LAST row only, and only when the pipeline is settled", "leaves every row ungreened when the pipeline is not settled", "hands the sha back when a commit is chosen" and "offers no buttons at all when there is nowhere to go"; `whenWidth` tests "measures the widest age actually being drawn" and "is zero for an empty ladder" | Ladder rendering, colouring and selection as specified |
| shipr-038 | loglines-follow, loglines-style | Behavior of `LogLines` read from source (it has no test file of its own): the 8 px pin threshold, the dropped notice, the jump button and the stream and state colours | Pinned follow, release at 8 px, jump button, colours as listed |
| shipr-039 | dialog-surface | Tests in `dialogButtonFloor.test.ts` "names a minimum height and width" and "is carried by every DialogContent and AlertModal in the package" | The floor constant exists and every dialog carries it |
| shipr-040 | dialog-deploy | Tests in `DeployDialog.test.tsx` "opens with every box clear, and Deploy dead", "wakes on a single tick — prepare alone is a complete request", "goes dead again when the last box is cleared", "ticks every environment without touching Prepare", "hands back the environments in LADDER order, not tick order", "stays open, saying why, when the request is refused", "sends the request on Return", "does nothing on Return while Deploy is dead", "leaves on Escape without running anything" and "clears last time’s ticks when it opens again" | Deploy dialog follows each rule |
| shipr-041 | dialog-submit, dialog-name, dialog-confirm, dialog-move | `useSubmit`, `NameDialog` and `MoveDialog` behavior read from source (no test file of their own); `ConfirmDialog` as exercised by `ConfigureDialog.test.tsx` "asks before it unregisters, and names the row in the question" and "unregisters nothing when the question is cancelled" | Busy, close on success, stay open with the error on failure |
| shipr-042 | wizard-catalogue, wizard-empty | Tests in `RegisterWizard.test.tsx` "shows one owner’s repositories at a time, and switches on the menu", "keeps every account in the menu, including one whose read failed", "matches the whole slug, so the owner still filters", "offers an already registered repository disabled rather than omitting it", "says the installations read failed, and why", "sends a read-and-empty account to the Test button", "sends an account-less workspace to Integrations to connect one" and "shows a stored list under its reason rather than replacing it with the reason" | Wizard lists and empty sentences as specified |
| shipr-043 | wizard-submit | Tests "holds OK until a repository is ticked", "registers the slug, the installation that granted it, and the forge’s own branch", "adds every ticked repository in ONE call, across accounts", "counts the ticks on the button", "submits on Enter once something is ticked", "does not submit on Enter with nothing ticked", "cancels on Escape, and lets nothing above it hear the press" and "says why the add failed, and stays open on the answers that were given" | One call, per-repository connection and branch, Enter and Escape handled |
| shipr-044 | forge-catalogue, forge-verdict | Tests in `useForgeCatalogue.test.tsx` "reads every installation, unprompted, rather than asking which one", "leaves the stored list standing when the refresh fails, with the reason beside it", "keeps an installation whose read failed in the list, with its own reason", "holds the accounts unread rather than empty until the connections land", "does not spend a round trip on a re-render that changed nothing" and "stays ‘checking’ until the FORGE answers, not until the cache does"; `forgePrecache.test.tsx` "asks about every installation as the console mounts, with nothing opened" | Catalogue reads and verdicts as specified |
| shipr-045 | configure-dialog, configure-gate | Tests in `ConfigureDialog.test.tsx` "opens on the accounts, and names each repository without repeating its account", "marks what was added but never made, on the row AND on the account above it", "marks nothing when every deployment repository has been made", "looks like an ordinary button and SAYS SO when the gate refuses", "arms a press made before the verbs landed rather than dropping it" and "says why when a refused bar button is pressed" | Marks, gate and armed press as specified |
| shipr-046 | console-provision, provision-button | Tests in `ProvisionButton.test.tsx` "stays busy for the whole run, not just the request that queued it", "draws the run’s own failure under the button that was pressed", "says Checking… while re-running against a pipeline that already exists" and "clears a previous verdict when it is pressed again" | Busy for the whole run; failure drawn under the button |
| shipr-047 | export-document, export-parse | Tests in `exchange.test.ts` "reads a file the CLI wrote", "carries a config key it has never heard of through unchanged", "refuses a file that is not one of ours, by name", "refuses a newer schema rather than reading the fields it recognizes", "refuses an entry with nowhere to go", "builds one entry per deployment repository, with its folder and its config", "skips a mirror whose source this caller never reached" and "is read back by its own parser" | Documents build, parse and refuse as specified |
| shipr-048 | import-plan | Tests "marks a project this console has never seen as a registration", "marks a project that is already exactly as written", "names what differs, and patches only that", "says out loud what it will not carry rather than dropping it", "makes a folder rather than guessing between two of the same name", "refuses a source that is here under a differently-named deployment repository" and "refuses an entry that names no development repository" | Plan states, notes and refusals as specified |
| shipr-049 | import-apply, console-import | Tests "makes the folders first, so the registrations have one to go in", "writes only the settings that differ, and touches nothing that is already right", "keeps the runs it already started when a later call fails" and "never attempts a blocked row, and says which it left" | Folders first; minimal patches; partial results kept |
| shipr-050 | import-dialog | Tests in `ImportDialog.test.tsx` "will not import until a file has been read", "says what is wrong with a file it will not read, and offers nothing to press", "shows the plan before anything happens, and only then imports it", "asks which installation only when something will be registered" and "stays open on a failure, saying which one" | Plan before import; installation picker only when needed |
| shipr-051 | settings-flags, settings-save | Tests in `env.test.ts` "ticks only what every repository agrees on", "reads an EMPTY folder as all-off, not all-on", "KEEPS a branch name a box was merely reticked over", "invents a branch only for an environment that had none" and "leaves every environment the operator did not touch exactly as it was"; `SettingsDialog.test.tsx` "is dead until a box moves, and dead again when the box moves back", "says a folder disagrees rather than picking one repository’s answer" and "writes a folder's touched box to every repository that is not already that way" | Flag arithmetic and Save gating as specified |
| shipr-052 | org-defaults, console-settings-save | Tests in `ConfigureDialog.test.tsx` "draws them in the detail pane when the account itself is selected", "will not draw the form before the stored defaults have been read" and "draws nothing to save when the host wired no save"; saving defaults without a tree re-read is read from `ShiprConsole` source | Defaults form gated on the read; no form without a save |
| shipr-053 | toolbar-pipeline, toolbar-always | Tests in `Toolbar.test.tsx` "opens Configure for a viewer who may not change a thing", "puts the refusal in the accessible name of a dead button", "hides no button a caller lacks the verb for — it explains it instead", "opens the deploy form rather than firing straight at an environment" and "will not open the deploy form while a run is in flight" | Refusals are explained, never hidden |
| shipr-054 | console-select, toolbar-folders | Tests in `RailMenu.test.tsx` "files what it adds in the folder the rail is listing, not at the root", "greys the four selection verbs, each with its own reason", "keeps Rename dead on a repository", "turns Batch Select into Finish Batch Selecting, and leaves the way out open" and "fires nothing at all from a disabled entry" | Menu entries follow the toolbar state |
| shipr-055 | tree-rows | Behavior of `repoLabel` and the row builder read from source (`toLevels.tsx` has no test file of its own); `RailMenu` and console tests render rows | Label precedence, blocked mark, spinner and dot as listed |
| shipr-056 | pkg-exports, pkg-styles | Test in `exports.test.ts` "sources.css chains the pane by its @adh-integrations name, not the old @adh-sdk one" | The stylesheet imports the pane by its `@adh-integrations` name |
| shipr-057 | home-client, home-connections, home-connections-failure, console-keyed | Behavior of `ShiprHome` and the `ShiprConsole` wrapper read from source (`home.tsx` has no test file of its own); `forgePrecache.test.tsx` mounts the console and asks about every installation | One client per workspace; a connections read on mount and whenever one is asked for; a failure keeps the old list |
| shipr-058 | live-malformed, live-workspace-stream, runs-live-list | Behavior of `live.ts` and `useRuns` read from source (no test file of their own): a frame that does not parse returns null; the workspace channel carries `run` events | Malformed frames dropped; ticks carry identity and state |
| shipr-059 | client-retry | A fetcher that rejects or answers non-ok on a routine call | The client neither retries nor backs off: one call is made and its error is thrown to the caller |

## Edge Cases

- **Null and empty**: A null ladder (never read) differs from a ladder with no rows; an empty folder, an empty tree and an empty import each have their own sentence; a blank folder name cannot be submitted. MUST.
- **Boundary**: The log keeps 5000 lines and says how many it dropped; a status read is stale at exactly one hour; the pin on the log releases at 8 px from the end; the whole-repo shard is the string `all` and MUST be compared with `===`, never by truthiness. MUST.
- **Concurrent access**: A second wait on a run rejects the first; a second press while a run is in flight is refused by the disabled buttons; a tick that names an unknown run triggers a re-read; two runs started in one press are queued in order. MUST.
- **Error states**: A failed poll keeps the lines already held; a failed delete or move stops the sequence but, if anything succeeded, re-reads in a `finally`; a failed import keeps the runs already started; a failed registration re-reads and surfaces the error. A non-ok answer becomes an `Error`; a rejected `fetcher` passes its own error through. MUST.
- **Offline**: The package has no offline mode. A lost network shows as a thrown error from the failing call (an alert, or inline text in a dialog), the old tree stays on screen for the same workspace, and the live streams fall back to polling through `onPoll`. SHOULD.
- **Workspace change**: Rows, runs and ticks from one workspace MUST NOT appear in the next; the console remounts and the hooks tag their rows.
- **Orphans**: A repository whose folder is not visible appears at the root; a folder whose parent is missing is dropped from move destinations. MUST.
- **Stale path**: A folder deleted or moved while open truncates the path rather than showing an empty rail. MUST.
- **Display name**: A null `displayName` means "no opinion" and the label falls back to the slug; it is a label only and never changes a slug. MUST.
- **Unregistered row**: `RegisterRequest` with `provision: false` writes rows with `registeredAt` null; `RepoPatch.slug` is accepted only while `registeredAt` is null, otherwise the server answers 409. MUST.
- **Same file twice**: The import file input is cleared each time the dialog opens so choosing the same file again still fires. SHOULD.

## Configuration

`ShiprHome` props:

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `fetcher` | `Fetcher` | required | Already authenticated, for example the host's `authedFetch`; may return a non-ok `Response` or throw |
| `workspaceSlug` | string | required | Workspace the client is fixed to |
| `rootLabel` | string | none | Breadcrumb root handed to the hierarchical block, meant to be the workspace's name; the outermost rail itself is titled "Projects" |
| `className` | string | `"min-h-0 flex-1"` | Class on the console root |

`ShiprConsole` props: `client`, `connections`, `connectionsError`, `onConnectionsChanged`, `rootLabel` (the breadcrumb root; default `"Repositories"`), `className`.

Constants: base path `/api/v1/shipr`; `STATUS_MAX_AGE_MS` 3600000; `MAX_LINES` 5000; the re-raise delay for a dismissed fault is 60000 ms; the step poll is 750 ms; the whole-repo shard is `all`.

Types: environments are testing, staging and production; operations are status, prepare, deploy, register and unregister; scope kinds are deploy_repo, dev_repo, group and all; run states are queued, running, succeeded, failed and cancelled (the last three are terminal); access verbs are C, R, U, D and M.

Toolbar refusal reasons: "You cannot read these repositories.", "You cannot move branches in this workspace.", "Select a repository or a folder first.", "A run is already in flight.", "Nothing is running.", "You cannot stop runs in this workspace.", "You cannot register repositories here.", "You cannot unregister repositories here.", "Select a repository to unregister.", "You cannot add folders here.", "You cannot rename folders here.", "Select a folder to rename.", "Rename works on one folder at a time.", "You cannot delete folders here.", "Select a folder to delete.", "Unregister removes a repository — delete only removes folders.", "You cannot move things in this workspace.", "Select something to move.", "There are no folders to move into yet." and "Settings opens one at a time.".

Package: ESM, Apache-2.0, version 0.1.0; peers are `@adh-integrations/pane`, `@adh-sdk/auth`, `@adh-sdk/data`, `@adh-sdk/resource`, `@adh-sdk/ui`, next and react.

## Deep Linking

| Platform | URL Pattern |
|----------|-------------|
| Apple | Not applicable: no native app uses this package |
| Android | Not applicable: no native app uses this package |
| Web | The only address state is the fragment `#connections`, which reopens the Integrations dialog; the package defines no path grammar |

## Localization

The source has no localization mechanism; all strings are English literals in the components. The main ones are:

| String Key | Default (en) | Context |
|-----------|-------------|---------|
| none (literal) | Pipeline actions | Toolbar label |
| none (literal) | Folder and selection actions | Rail menu button |
| none (literal) | Batch Select / Finish Batch Selecting | Rail menu entry |
| none (literal) | shipr hit a problem | Error alert title |
| none (literal) | New folder / Rename folder / Delete folder | Folder dialog titles |
| none (literal) | Choose a repository to see where its branches are standing, or a folder to see what was last run across everything in it. | No selection |
| none (literal) | Never read — run status to see where this repository’s branches are standing. | Null ladder |
| none (literal) | Waiting for output… | Empty log |
| none (literal) | Import configuration | Import dialog title |

Times in the heading use the host's timestamp parser; the export file name is `shipr-config-export.json`.

## Accessibility Options

| Option | Behavior |
|--------|----------|
| Reduce Motion | The only animation is the sdk spinner; the package adds none of its own |
| Increase Contrast | Not handled in this package; colours come from the host's tokens |
| Differentiate Without Color | The status dot carries a text label, the ladder carries column keys and settled state has a word, so colour is never the only signal |

## Feature Flags

| Flag Key | Default | Description |
|----------|---------|-------------|
| none | n/a | The source has no feature flags |

## Analytics

| Event | Properties | When |
|-------|-----------|------|
| none | n/a | The source emits no analytics events |

## Privacy

- **Data collected**: Repository slugs, folder names and branch names the operator types or the forge reports, sent to the shipr API. No credential is handled here: forge accounts are managed by the integrations pane.
- **Storage**: Nothing is stored in the browser except the address fragment `#connections` while that dialog is open.
- **Transmission**: Only to the host's own `/api/v1/shipr` endpoints through the supplied `fetcher`.
- **Retention**: None in the package.
- **Export**: An export file holds folder names, repository slugs and branch configuration, and no secret.

## Logging

Subsystem: not applicable (web) | Category: `shipr`

The package has no logger. Faults are shown to the operator, as an alert from the console or as text in the dialog that raised them, and failures to read a run's output are shown as the log's error.

| Event | Level | Message |
|-------|-------|---------|
| Any failure | error | Shown on screen; nothing is written to a log |

## Platform Notes

- **SwiftUI**: Not applicable: Apple apps do not use this package. A port would hold the tree, runs and selection in `@Observable` models, draw the rail with `NavigationSplitView`, and stream run output with `URLSession` bytes on the same events; the wire shapes and the toolbar rules carry over unchanged.
- **Compose**: Not applicable: this package is not used on Android. A port would use a `ViewModel` exposing `StateFlow` of the tree and the run queue, a list-detail scaffold, and an OkHttp event-source for the log.
- **React/Web**: The source platform. Components are client components behind a `'use client'` barrel; `./types` and `./client` are separate entries so a server component or route handler can import them. Tailwind classes come through `sources.css`, which the host imports once. Follow WCAG 2.1 AA for contrast and focus.
- **AppKit / UIKit**: Not applicable: Apple apps do not use this package. A native port starts from an `NSSplitViewController` or `UISplitViewController` with a source-list outline of folders and repositories and a monospaced text view for the log.
- **WinUI 3**: Build the rail as a `TreeView` of folders and repositories (checkboxes while Batch Select is on) beside a `ScrollViewer` detail holding a `ListView` for the ladder rows and a read-only monospaced `RichTextBlock` for the log. Put the verbs in a `CommandBar` of `AppBarButton`s (Status, Prepare, Deploy, Cancel, Configure, Integrations), disabling one with its refusal as a `ToolTip` and `AutomationProperties.HelpText`, and give the log `AutomationProperties.LiveSetting="Off"`. Show the deploy form, register wizard, import and settings as `ContentDialog`s with a minimum button size matching the web floor, and stream runs with `HttpClient` reading `text/event-stream`.

## Reference Implementations

| Platform | Location | Conformance |
|----------|----------|-------------|
| web | `packages/web/packages/shipr/src/` | confirmed (1.0.0) |

## Design Decisions

**Decision**: Every disabled toolbar button carries a reason and is never hidden, and a missing verb is named ahead of a missing target.
**Rationale**: A viewer who cannot deploy is better served by "You cannot move branches in this workspace." than by a missing button, and the reason is also the accessible name.
**Approved**: pending

**Decision**: The detail pane's output is a stream for a run in flight and a paged read for a finished one.
**Rationale**: A folder's report can hold forty sections at once; forty event sources against a connection limit of six would stall, and a finished run has nothing to wait for.
**Approved**: pending

**Decision**: Log narrowing by repository happens on the server, not by a list of step ids resolved in the browser.
**Rationale**: A run opens its steps as it reaches each repository, so a list captured at mount was empty and dropped every line of the deploy. Membership is a question about rows still being written, so the side holding the rows answers it.
**Approved**: pending

**Decision**: The workspace slug is fixed when the client is built, and the console remounts on a change.
**Rationale**: Rows, runs and ticks are per tenant; holding the rows and their workspace together makes leaving stale rows on screen unrepresentable.
**Approved**: pending

**Decision**: A press that starts a run owns the whole run, not just the 202 that queued it, for provisioning.
**Rationale**: A button that resolved on queueing reported success for runs that went on to fail, and the failure landed behind the dialog it was pressed in; settling rejects with the run's own last error line.
**Approved**: pending

**Decision**: Sequences (delete, move, register, import, deploy) stop at the first failure, keep what already succeeded and re-read so the screen shows it.
**Rationale**: A partial success must show the true state, and runs already started must be tracked rather than orphaned.
**Approved**: pending

**Decision**: A status older than an hour is re-read automatically for a single focused repository, throttled per repository.
**Rationale**: A ladder that silently shows yesterday's state is worse than one extra read, and the throttle keeps one repository from being read in a loop.
**Approved**: pending

**Decision**: `./types` and `./client` are directive-free entries not re-exported from the barrel, and every dialog carries a shared button floor class.
**Rationale**: The barrel is a client module, so a server component importing the client from it would be pulled across the client boundary; dialogs are portalled outside the console, so the floor must be on each dialog rather than inherited.
**Approved**: pending

## Compliance

| Check | Status | Category |
|-------|--------|----------|
| should-separate-ui-logic-and-data ([adc.principle.separation-of-concerns](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/1357be12-5a58-4143-a570-849c114770c5)) | passed | Best Practices |
| must-unit-test-business-logic ([adc.guideline.implementing.testing.testing](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/42220186-4305-45cd-8e7d-a8d1172b6fbd)) | partial | Best Practices |
| should-return-typed-errors ([adc.principle.fail-fast](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/425271ea-92b6-4df6-9a83-94795f1be377)) | passed | Best Practices |
| must-fully-support-screen-readers ([adc.guideline.implementing.accessibility.accessibility](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/3d970d6a-2d71-48f3-9f84-69c1d823d6e8)) | passed | Accessibility |
| must-support-keyboard-and-switch-control ([adc.guideline.implementing.accessibility.accessibility](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/3d970d6a-2d71-48f3-9f84-69c1d823d6e8)) | partial | Accessibility |
| must-show-progress-past-200ms ([adc.guideline.implementing.ui.always-show-progress](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/8d52028b-d358-4965-93a1-030fc8405068)) | passed | Performance |

The client, the wire mappers, the live streams, the pure rules (selection, toolbar state, tree levels, freshness, environment flags, the export document and its plan) and the components are separate modules, and the components share no logic beyond the types, so separation of concerns passes. Tests cover the client, selection, toolbar state, tree, move destinations, run log, settle, forge catalogue, export and import, environment flags, the dialogs, the wizard, the ladder, the repository and folder views and the console; the status is partial because `live.ts`, `freshness.ts`, `LogLines.tsx`, `RepoReport.tsx`, `useRepoReport.ts`, `useRuns.ts`, `useRunningRepos.ts`, `toLevels.tsx`, `OrgDefaultsForm.tsx`, `SettingsForm.tsx` and `home.tsx` have no test file of their own. Every failure path in the source shows its message or hands it to the caller. Screen-reader support passes through the labelled toolbar, table, log and checkboxes; keyboard navigation is partial because the ladder's rows are plain rows unless a commit handler is given. Long operations show a spinner or busy label.

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.1 | 2027-01-01 | Mike Fullerton | Compliance cites guideline rules in place of the retired compliance checks |
