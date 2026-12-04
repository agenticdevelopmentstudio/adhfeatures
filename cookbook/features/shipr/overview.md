
`@adh-features/shipr` is the web console for shipr, the pipeline that moves a repository's branches from main through prepared and ship to the testing, staging and production environments. It is a set of React components, a typed HTTP client, two live-stream helpers and one stylesheet. It has no server of its own: everything goes to `/api/v1/shipr` on the host site.

`ShiprHome` is the one-call entry. A host gives it an already authenticated `fetcher` and a workspace slug; it builds the client, reads the forge connections and renders `ShiprConsole`. `ShiprConsole` is the surface itself: a rail of folders and repositories on the left, with a detail pane on the right that shows one repository (its branch ladder and the output of its latest run) or a folder (one such section per repository filed under it). A toolbar starts Status, Prepare and Deploy runs on the selection, Cancel stops them, Configure opens the registered-repository manager and Integrations opens the forge accounts.

Pieces that do not need a browser are separate entries so a server component or a route handler can use them: `./types` and `./client` carry no `'use client'` directive and are deliberately not re-exported from the barrel. `./sources.css` is imported once by the host and chains the stylesheets the components rely on.

The source is hard-coded English, has no analytics, flags or logging of its own, and holds no secrets: credentials live in the forge integrations, which the console only opens.

