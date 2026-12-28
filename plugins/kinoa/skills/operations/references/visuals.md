<!-- Copy of kinoa-liveops v1.16.1 skills/kinoa-liveops/visuals.md (Kinoa-Labs-LTD/kinoa-liveops-plugin-src @ af8af6e), kept by Operations. In text for the operator say "app" and "user". -->

# Showing pushes, flows and the calendar

Where cards render (claude.ai, Claude Desktop), draw the card as HTML or SVG. Use the host's theme colours so it
reads in light and dark, and the accent colour for highlights. Cards are hidden in shared Cowork chats and some
other clients, so every visual also has a plain text version. Write that text in the reply whether or not you
draw the card. The card never replaces it.

Operations (a role in the main chat) prints the plain text version in its result, under its status line.

Every number on a card is in the text too, with the same value. Never draw a number you did not read or count.

## Push preview

Use it whenever push copy is shown: any push before a create or an update.

- Two lock screens side by side, iOS and Android. Use generic phone frames, the app's name for the app and a
  plain rounded square for the icon. No Apple, Google or other brand marks.
- Mark where the text is cut: the title at about 40 characters and the body at about 90. The text after the
  cut stays visible but faded.
- Under each field, a counter. Title x/65. Body x/110 on both platforms (Android allows 240; Maestro keeps 110); most emoji count 2, some 4 or more. A counter turns red when
  the text is over. An emoji counts as 2. A placeholder shows its default value, highlighted; a Kinoa ${name} field does not count, a {price}-style gap counts at its real value's length.
- Several variants: one column each, at most 3. Label each with its number and its angle.

In plain text: a table of each text (no counts: a text over its limit is said in words).

## Flow diagram

Use it when the user asks to see, explain, build or check a flow, and when you report a problem in one.

- Draw it as a Mermaid `flowchart TD` in a code block: everything from top to bottom, no frames, each step
  starting with a `Step <n>: <name>` title box, then its Trigger, Condition and Action boxes under each other (rounded boxes, short labels with no
  `Trigger:`/`Condition:`/`Action:` words, the short colour code and the colour line, loops as a `Back to step <n>` box with a dotted `loop` arrow) - the flow
  create skill's report template ("Mermaid") has the form. Draw it from
  the flow as Kinoa returns it in detail, with the plain-text version below it. Never draw a step that isn't in it.
- The entry at the top, then the steps (waits, conditions with their branches, in-app and push actions, exits),
  joined by arrows.
- A header as a text line above the block: flow name, status, audience, start date and number of steps.
- Problems as nodes labeled `Problem: ...`: an action with nothing attached, an item that is not live, a deleted
  audience or event.
- Over 15 steps, group repeated branches and say so.

In plain text: numbered steps, event → condition → action.

## Calendar view

Use it when the user asks what is on, or for an overview of the calendar or a period.

Place every item by day first, in code, and check the grid against that list. Then draw the card once. Never
draw a second card, and never say a card was redrawn or which one is right.

- A header: the app, the period, and two or three tiles: items in the period, clashes, always-on items.
- A week grid, Monday to Sunday, one row per week. Each day lists what starts, is sent, ends, pauses or
  resumes that day, as a short chip: type icon, name, start time. Today is outlined. Days with nothing stay
  empty.
- Under it, a timeline of the items that run over several days: one row per item or campaign, a bar from
  start to end, cut at the period's edges with an arrow when it runs on.
- One colour per type (in-app, push, flow, A/B test, feature config, event), with a small legend. Clashes in
  orange, with a short label.
- Always-on items are one line under the grid: counts by type, no names.
- Each chip and bar is clickable where the card supports it. It asks about that item by name.
- Over 40 chips, keep the grid and show the timeline for campaigns only, and say so.
- Times in the user's time zone when known, else UTC, said once in the header.

In plain text: one line per day with something on it, date first, then each item with its type and time;
the always-on counts last.
