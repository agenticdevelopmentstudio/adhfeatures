
- **Layout**: Site homes draw no layout of their own. A feature site fills the shell's content area with its feature. A placeholder site fills it with the shared `SiteHomePlaceholder`, which shows the site's label from the site registry and the blurb (or its default). The three helpers draw small blocks: the elsewhere pane is a centred flex column with `p-8` padding and a `gap-2` stack, a `text-lg font-medium` heading and body text capped at `max-w-prose`; the profile sections are `section` elements with `mt-8`.
- **Loading text**: The lazy panes show a single paragraph "Loading…" in `p-4 text-sm` muted text.
- **Profile personas**: A `font-mono` heading at `0.6rem`, uppercase, with `0.1em` tracking in the dim text colour; each persona is a rounded bordered item (`rounded-lg border`, `px-4 py-3`) on the surface colour with the name in `font-medium` and a muted, underlined link.
- **Colour**: Host tokens `apt-text`, `apt-text-muted`, `apt-text-dim`, `apt-border` and `apt-surface`; the source states no colour values.
- **Styling**: Tailwind utility classes; the package ships no stylesheet of its own.

