
- **Data collected**: Repository slugs, folder names and branch names the operator types or the forge reports, sent to the shipr API. No credential is handled here: forge accounts are managed by the integrations pane.
- **Storage**: Nothing is stored in the browser except the address fragment `#connections` while that dialog is open.
- **Transmission**: Only to the host's own `/api/v1/shipr` endpoints through the supplied `fetcher`.
- **Retention**: None in the package.
- **Export**: An export file holds folder names, repository slugs and branch configuration, and no secret.

