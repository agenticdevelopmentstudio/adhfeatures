
| Check | Status | Category |
|-------|--------|----------|
| should-separate-ui-logic-and-data ([adc.principle.separation-of-concerns](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/1357be12-5a58-4143-a570-849c114770c5)) | passed | Best Practices |
| must-unit-test-business-logic ([adc.guideline.implementing.testing.testing](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/42220186-4305-45cd-8e7d-a8d1172b6fbd)) | partial | Best Practices |
| should-return-typed-errors ([adc.principle.fail-fast](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/425271ea-92b6-4df6-9a83-94795f1be377)) | passed | Best Practices |
| must-fully-support-screen-readers ([adc.guideline.implementing.accessibility.accessibility](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/3d970d6a-2d71-48f3-9f84-69c1d823d6e8)) | passed | Accessibility |
| must-support-keyboard-and-switch-control ([adc.guideline.implementing.accessibility.accessibility](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/3d970d6a-2d71-48f3-9f84-69c1d823d6e8)) | partial | Accessibility |
| must-show-progress-past-200ms ([adc.guideline.implementing.ui.always-show-progress](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/8d52028b-d358-4965-93a1-030fc8405068)) | passed | Performance |

The client, the wire mappers, the live streams, the pure rules (selection, toolbar state, tree levels, freshness, environment flags, the export document and its plan) and the components are separate modules, and the components share no logic beyond the types, so separation of concerns passes. Tests cover the client, selection, toolbar state, tree, move destinations, run log, settle, forge catalogue, export and import, environment flags, the dialogs, the wizard, the ladder, the repository and folder views and the console; the status is partial because `live.ts`, `freshness.ts`, `LogLines.tsx`, `RepoReport.tsx`, `useRepoReport.ts`, `useRuns.ts`, `useRunningRepos.ts`, `toLevels.tsx`, `OrgDefaultsForm.tsx`, `SettingsForm.tsx` and `home.tsx` have no test file of their own. Every failure path in the source shows its message or hands it to the caller. Screen-reader support passes through the labelled toolbar, table, log and checkboxes; keyboard navigation is partial because the ladder's rows are plain rows unless a commit handler is given. Long operations show a spinner or busy label.

