
| Check | Status | Category |
|-------|--------|----------|
| [adc.check.best-practices.separation-of-concerns](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/5ff14706-ab76-5c69-8a69-109919512b76) | passed | Best Practices |
| [adc.check.best-practices.unit-test-coverage](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/8c0c971b-350f-55ee-90ef-78b3863de437) | partial | Best Practices |
| [adc.check.best-practices.explicit-error-handling](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/0813f93d-65e6-5559-8d81-422b37af430a) | passed | Best Practices |
| [adc.check.accessibility.screen-reader-support](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/0720ed85-3747-546a-b2ed-6a909f44dd43) | passed | Accessibility |
| [adc.check.accessibility.keyboard-navigable](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/56755f54-b31f-59aa-a77d-eeb0cd87731a) | partial | Accessibility |
| [adc.check.performance.progress-indication](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/6ba6685b-9d35-5eb2-96e7-afbccd1e5848) | passed | Performance |

The client, the wire mappers, the live streams, the pure rules (selection, toolbar state, tree levels, freshness, environment flags, the export document and its plan) and the components are separate modules, and the components share no logic beyond the types, so separation of concerns passes. Tests cover the client, selection, toolbar state, tree, move destinations, run log, settle, forge catalogue, export and import, environment flags, the dialogs, the wizard, the ladder, the repository and folder views and the console; the status is partial because `live.ts`, `freshness.ts`, `LogLines.tsx`, `RepoReport.tsx`, `useRepoReport.ts`, `useRuns.ts`, `useRunningRepos.ts`, `toLevels.tsx`, `OrgDefaultsForm.tsx`, `SettingsForm.tsx` and `home.tsx` have no test file of their own. Every failure path in the source shows its message or hands it to the caller. Screen-reader support passes through the labelled toolbar, table, log and checkboxes; keyboard navigation is partial because the ladder's rows are plain rows unless a commit handler is given. Long operations show a spinner or busy label.

