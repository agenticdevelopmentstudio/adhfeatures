
Subsystem: not applicable (web) | Category: `gaming-group` and `gaming-settings`

The package has no logger. Failures are shown as text, and unexpected realm config and game save failures are filed through `reportUnexpectedAuthError` under the two feature names above, while a 403 is shown as a sentence and not filed.

| Event | Level | Message |
|-------|-------|---------|
| Realm config read failed unexpectedly | error | Reported with feature `gaming-group` and step `load` |
| Realm config read failed unexpectedly (settings pane) | error | Reported with feature `gaming-settings` and step `load` |
| Game save failed unexpectedly | error | Reported with feature `gaming-settings` and step `save-game` |

