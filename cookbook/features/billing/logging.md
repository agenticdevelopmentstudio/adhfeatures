
Subsystem: not applicable (web) | Category: `billing`

The package has no logger. Failures are shown as text beside the control that raised them, and read failures are filed by the data layer's own error reporting where `reportErrors` is left on (the context read) and are not filed where it is off (offers, prices, accounts and events).

| Event | Level | Message |
|-------|-------|---------|
| Any failure | error | Shown on screen; nothing is written to a log by this package |

