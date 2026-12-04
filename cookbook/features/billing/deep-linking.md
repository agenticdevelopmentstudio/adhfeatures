
| Platform | URL Pattern |
|----------|-------------|
| Apple | Not applicable: no native app uses this package |
| Android | Not applicable: no native app uses this package |
| Web | A host route passes its catch-all segments to `parseBillingPath`: nothing, `<member>`, or `<member>/<entity>` for `stripe`, `offers` and `payers`, where member is `setup`, `stripe`, `offers`, `payers` or `events`; any other path is a 404 for the host to answer. The public claim page reads a `token` query parameter itself (`/claim?token=…`); the package owns only the call |

