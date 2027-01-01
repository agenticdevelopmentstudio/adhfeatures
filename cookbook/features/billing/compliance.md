
| Check | Status | Category |
|-------|--------|----------|
| should-separate-ui-logic-and-data ([adc.principle.separation-of-concerns](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/1357be12-5a58-4143-a570-849c114770c5)) | passed | Best Practices |
| must-unit-test-business-logic ([adc.guideline.implementing.testing.testing](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/42220186-4305-45cd-8e7d-a8d1172b6fbd)) | partial | Best Practices |
| should-return-typed-errors ([adc.principle.fail-fast](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/425271ea-92b6-4df6-9a83-94795f1be377)) | passed | Best Practices |
| must-fully-support-screen-readers ([adc.guideline.implementing.accessibility.accessibility](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/3d970d6a-2d71-48f3-9f84-69c1d823d6e8)) | passed | Accessibility |
| must-show-progress-past-200ms ([adc.guideline.implementing.ui.always-show-progress](cookbook:00bf1936-4bb6-4ba2-ba0a-6fc9a3697cd0/8d52028b-d358-4965-93a1-030fc8405068)) | passed | Performance |

The wire client, the feature-flag client, the URL grammar, the context hook, the offer rules, the price helpers and the five panes are separate modules, and the panes share no logic beyond the types and the format helper, so separation of concerns passes. Tests cover the wire mappers, the flag client, the parser, the warmer, the exports, the offer rules, the price helpers, PriceSelect, SetupPane, PayersPane (load errors only) and BillingGroup; the status is partial because `OffersPane.tsx`, `EventsPane.tsx`, `claim.ts` and the `useBillingContext` hook itself have no test of their own, and PayersPane's resend flow is untested. Every failure path in the source shows its message or hands it to the caller, or is swallowed where the source comment names the other surface that reports it, so explicit error handling passes. Screen-reader support passes through the named switches, the labelled copy button, the decorative icons hidden from assistive technology and the error line that announces. Reads show "Loading…" and writes disable their control while in flight, so progress indication passes.

