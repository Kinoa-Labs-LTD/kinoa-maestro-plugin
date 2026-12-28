# Card widget

How the card's HTML is built. The numbers, tables, graphs and follow-ups follow the Analytics `numbers.md` and
`presentation.md`.

## Table/graph tabs

Two separate icon buttons at the top left of the visual, icon-only (inline SVG, 16px): a grid icon for the table, a
chart icon matching the graph type. Each has a tooltip and `aria-label`. Use this markup, swapping in the icons:

```html
<div style="display:inline-flex;gap:6px">
   <button aria-label="Table" title="Table" style="padding:4px 8px;border:1px solid var(--accent);border-radius:6px;background:var(--accent);color:#fff">…</button>
   <button aria-label="Graph" title="Graph" style="padding:4px 8px;border:1px solid var(--border);border-radius:6px;background:none">…</button>
</div>
```

The active button gets the accent fill; the other has none.

## Tables

1. Make table values extractable: the table has small icon-only Copy (pastes into a spreadsheet as cells) and
   Download CSV buttons, with tooltips, at its bottom right; no copy-as-image. Copy uses
   `navigator.clipboard.writeText` with tab-separated rows, falling back to a hidden textarea +
   `document.execCommand('copy')`; the icon shows a tick for 1.5s on success.
2. Bars: work out each bar's width in code (value ÷ the column's largest value) and write it into the HTML as a
   fixed `width: NN%`, like the other values. The bar grows from the same edge the value is aligned to
   (right-aligned numbers: from the cell's right edge), in the accent colour at 30% opacity, visible in light and
   dark mode. Show the best value in that column in the accent colour, not bold; the totals row stays plain text.
3. Build tables in HTML with hard-coded final values (no JavaScript calculations); markdown only where HTML doesn't
   render.
4. On screen: the asked metric and its two explaining columns only. Everything else goes in Copy and CSV only.
