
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

