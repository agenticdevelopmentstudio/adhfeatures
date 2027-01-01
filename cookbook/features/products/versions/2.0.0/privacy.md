
- **Data collected**: None of its own. The package renders and routes; names, ecosystem ids and realm and game settings pass through the composed panes and the `@adh-sdk/data` calls to the host's own backend.
- **Storage**: Nothing is stored in the browser by this package; the realm config and game read live in the shared query cache for the session, and the warmer writes the owned ecosystem list there.
- **Transmission**: Only to the host's own endpoints through the data and auth packages; the one write made here is the game update from Gaming settings.
- **Retention**: None in the package; turning Gaming off keeps the game's configuration, per the switch's description.

