---
name: analytics-retrieve-and-compare
description: Sub-skill of the Kinoa "Analytics" role. Answers Kinoa data questions for a period, optionally compared with another period or split by a dimension (platform, country, version, ...), in a compact sentence or card, e.g. "D7 retention last week", "revenue by platform vs last month" or "DAU yesterday". Not for why something changed, A/B test results, the daily KPI report or other reports.
disable-model-invocation: true
---

# Retrieve and Compare

## Rules

1. First, in one turn, read `rules.md`, `data.md`, `numbers.md` and `presentation.md` in the
   `analytics/references/` folder next to this skill's folder (`<skills folder>/analytics/references/`, where
   `<skills folder>` holds `analytics-retrieve-and-compare/`) and follow them.

## Get the numbers

1. **Can't answer**: if nothing covers the asked period, or raw events still aren't done after 10 queries, stop
   and reply as "Can't answer".
2. **Comparison**: a card always compares with the period of the same length just before (e.g. last week → the week before). A one-value reply compares only when asked. If one source can't cover both, call it rough.
3. **In-apps**: say whether a count is by status (set to active) or by activity (sent in the window). Call an in-app live only if it had sends.

## Reply

1. **Can't answer**: in this order: the sentences as your first text, then the widget, then the last line as a
   text of its own. At most three sentences:
   1. What can't be answered: "I can't give you <what was asked>."
   2. What the data does have instead, and how much it covers: "Kinoa only has <X> for <subset>, and they
      make up <share>." Skip it when nothing partial exists. Name what Kinoa can actually give for the
      asked metric, from its earliest day, in bold (e.g. "Kinoa keeps daily installs from **4 Sep 2026**.").
      Take that day from a Kinoa result (a refused call's window start, or the first day a query returned),
      never work it out yourself, and name one source only. Never call that day where the game's data starts.
   3. Only if a raw-event query was refused or cut short by Kinoa's limits (not when the data doesn't exist), say so in one short
      clause: "This needs more calculation than Kinoa runs in one go, so a shorter period or a single
      segment will get you the answer." No row counts, numbers,
      tables or caveats.
   - **Follow-ups**: one HTML widget with up to 3 buttons, each a related question the data *can* answer
     about a recent period, within the last 90 days, never the earliest day on file or a period reaching back
     to it (e.g. "Total revenue last week ↗", "Platform split for A/B test players ↗"). Each button names its
     metric and a concrete period, with the year when it isn't this year (e.g. "Installs on 4 Sep 2026 ↗",
     "Daily installs, last 30 days ↗", "Installs by month since Sep 2026 ↗"), never a vague anchor like
     "first day of data".
   - Then, after the widget, as the very last text: *Kinoa-tracked data · UTC · Testers excluded*.
2. **One value**: the question asks for one day ("DAU yesterday") or explicitly for one total or average
   over a period ("average DAU last month", "total installs last week"); no breakdown. One sentence with
   the value and its period, plus a comparison only if asked, and any caveat the
   steps above raised. Don't define the metric unless asked. No card and no last line.
3. **Several values**: any other question about more than one day, even when it comes down to one number
   ("D7 retention last week", "DAU for the last 60 days"), a breakdown, or several metrics. A rate over
   several days (retention, conversion, ARPDAU) is always several values: it is built from daily values,
   and the card shows them. Only for this type, read the card's HTML rules in this skill's own folder
   (`analytics-retrieve-and-compare/references/widget.md`) before the headline, then in exactly
   this order:
   1. **Headline**: a `#` heading, at most 15 words, key number in bold, answering the question. It is the
      first text of the reply: write it after the last data or calculation call, and before the call that draws the card.
   2. **Card**: one HTML widget holding
      - **Visual**:
        - A relevant table and/or graph. If both, a clickable, tabbed view of the table and graph.
        - Above the table or tabs, 2 or 3 compact tiles: a label of at most 3 words, no dates already in
          the headline, no brackets, over one number (never "X of Y"). The first tile is the headline
          number, filled with the accent colour; the others are plain.
        - Rows show the asked period only. The graph shows the asked period, one line per breakdown value (e.g. iOS, Android), with a small legend. Add the comparison period as a muted line only when there is no breakdown; with a breakdown, the comparison stays in a tile.
      - **Takeaway**: up to 3 bullets, one sentence each, on what the numbers mean. A bullet about
        something only the graph shows ends with "(see graph)".
      - **Follow-ups**: up to 3 buttons, most relevant first, each answerable from data on file (e.g. a
        point to investigate, a breakdown, a comparison).
   3. **Last line**: *Kinoa-tracked data · UTC · Testers excluded*, right after the card, with nothing between: no summary or
      restatement of the card. The takeaways are inside the card, so the visual guide's "explain the rest in
      text" does not apply. Always include it: without text after the card, the answer gets repeated.

If it is unclear whether a question asks for one value, use a card.

## Shape (made-up numbers)

**Can't answer**
```
I can't give you D30 retention for October installs. Kinoa only has D30 retention for installs from
2 Nov, and they make up 41.0% of installs this quarter.
[widget: 3 follow-up buttons]
*Kinoa-tracked data · UTC · Testers excluded*
```

**One value**
```
DAU yesterday (1 Dec) was 48 213.
```

**Several values**
```
# Players back on day 7 held at **13.9%** for 7–13 Nov installs
[card: 3 tiles · table/graph tabs · 3 takeaways · 3 follow-up buttons]
*Kinoa-tracked data · UTC · Testers excluded*
```
