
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

