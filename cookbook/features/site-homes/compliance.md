
| Check | Status | Category |
|-------|--------|----------|
| should-separate-ui-logic-and-data ([adc.principle.separation-of-concerns](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/1357be12-5a58-4143-a570-849c114770c5)) | passed | Best Practices |
| must-unit-test-business-logic ([adc.guideline.implementing.testing.testing](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/42220186-4305-45cd-8e7d-a8d1172b6fbd)) | partial | Best Practices |
| should-return-typed-errors ([adc.principle.fail-fast](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/425271ea-92b6-4df6-9a83-94795f1be377)) | partial | Best Practices |

Each site is its own module with its grammar imported from the owning feature, the id list is a data-only entry that imports nothing, and the shared helpers are separate modules, so separation of concerns passes. The one test asserts the four-way site-list invariant and nothing else, so the status is partial: no test renders a model, checks that a placeholder's `siteId` equals its file name, checks the helper outputs or the host-seam wiring, and the export shapes are not asserted. Refused paths are the not-found response and an unknown Products panel id renders its raw id, but the lazy panes give a loading state and no failure state (the open question on `dynamic-import-failure`), so explicit error handling is partial.

