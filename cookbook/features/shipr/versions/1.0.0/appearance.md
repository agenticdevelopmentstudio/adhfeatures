
- **Layout**: A rail of folders and repositories beside a detail pane (the hierarchical topic block from the sdk). The toolbar is a wrapping row with Integrations pushed to the far end by a spacer.
- **Ladder**: One row per commit: a fixed-width label per column, the sha, a padded age and the subject, in monospace. A lit cell shows the column key in its colour; an unlit one is blank.
- **Colour**: Design tokens from the host (`apt-text`, `apt-text-muted`, `apt-border`) plus blue, green, gold, orange, red, teal and pink for states and columns; the source states no sizes beyond the `32rem` minimum detail width, `h-[80vh]` dialogs, the `2.25rem` by `5.5rem` button floor and the 16 px gear icon.
- **Dialogs**: Configure is `max-w-7xl`, Integrations `max-w-5xl`, Import `max-w-2xl` with a `max-h-[80vh]` scrolling plan list.
- **Styling**: Tailwind classes generated through `sources.css`; `lucide-react` icons.

