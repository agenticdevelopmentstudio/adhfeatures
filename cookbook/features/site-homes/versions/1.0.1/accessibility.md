
- The helpers draw plain text, an `h2` heading in `ProfilePersonas`'s list and in the elsewhere pane (`ProfileProjects` and the empty persona block draw none), and one underlined link per persona with the visible label "View persona"; the visible text is the accessible name.
- The elsewhere pane puts its title in a heading and its explanation in a paragraph, so a screen reader reads the same two lines as a sighted viewer.
- State is carried by words ("Loading…", "has no public personas", "managed in the Agentic Developer Hub"), so no state rests on colour alone.
- Touch targets, focus order, keyboard paths and contrast belong to the shell, the placeholder and the features each model mounts; this package draws no interactive control other than the persona links, whose size is the browser's default for an inline link.

