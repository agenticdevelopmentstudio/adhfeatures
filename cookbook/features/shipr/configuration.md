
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

