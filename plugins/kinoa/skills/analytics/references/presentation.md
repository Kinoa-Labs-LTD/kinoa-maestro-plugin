# Presentation

## Tables

1. Total rate rows are recalculated from the row totals.
2. The asked metric's column (revenue, D7 retention, conversion) gets the bar, never a supporting column; the best
   value in it is marked.
3. Show the asked metric (with its share and change, where they apply) plus the two columns that best explain it
   (revenue → Avg DAU, ARPDAU; conversion → impressions, clicks), fetching their data if needed. Leave one out only
   when its data doesn't exist.

## Graphs

1. Data over time is a line, one line per segment (iOS and Android, old and new version), with the x-axis at the
   data's time grain (hour or day). Use bars only when there is no time axis (a same-day comparison, a single total
   per segment), where a line would suggest a trend that isn't there.

## Follow-ups

1. Each button calls `sendPrompt()` with its full question, and its label ends in ↗.
2. A follow-up names only metrics, dates and dimensions, never a Kinoa name (in-app, offer, event).
