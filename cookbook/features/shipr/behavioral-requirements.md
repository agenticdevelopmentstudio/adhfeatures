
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

