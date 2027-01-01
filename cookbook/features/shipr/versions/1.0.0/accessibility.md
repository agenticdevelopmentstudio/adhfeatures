
- The toolbar is `role="toolbar"` labelled "Pipeline actions"; a disabled button's accessible name carries its reason ("Deploy — A run is already in flight."), and the running one reads "<label> — running".
- The rail's gear menu is labelled "Folder and selection actions"; each item carries its reason in its name.
- The ladder is a table labelled "Pipeline ladder" with rows; unlit cells are `aria-hidden`.
- The log is `role="log"`, focusable, and deliberately not a live region, so a streaming deploy does not read out line by line. The output section is labelled "Latest output".
- Row checkboxes are labelled "Select <name>"; a working repository's spinner is labelled "<name> is running"; the status dot has a text label.
- Deploy checkboxes carry their own `aria-label` because the wrapping label names only labelable elements; the environments sit in a `fieldset` with a legend.
- The wizard's organisation menu, filter and list are labelled "Organization", "Filter repositories" and "Repositories".
- Colour is never the only signal: states and verdicts carry text.
- **touch-target-size**: NEEDS REVIEW: Not implemented in source. Behavior undefined. Only dialog buttons have a stated minimum (the `2.25rem` by `5.5rem` floor); the toolbar buttons use the sdk's small button, and the rail gear (a 16 px icon with `p-0.5` padding), the row checkboxes and the ladder rows state no target size. Whether those targets are large enough is a design decision, settled by a minimum hit-area spec for the rail and ladder controls.

