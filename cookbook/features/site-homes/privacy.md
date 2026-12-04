
- **Data collected**: None of its own. The models route and compose; names, slugs, personas and everything else pass through the mounted features and `@adh-sdk/*` calls to the host's backend.
- **Storage**: Nothing is stored by this package.
- **Transmission**: Only through the mounted features; the one fetcher the package supplies is `authedFetch` from `@adh-sdk/auth/client` to `shipr`, a Bearer-authed fetch that refreshes the access token once on a 401.
- **Retention**: None in the package.

