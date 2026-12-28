---
name: analytics-user-investigate
description: Sub-skill of the Kinoa "Analytics" role. Investigates why a Kinoa metric changed (retention, revenue, DAU, conversion, installs, ...) or why an in-app, push, flow or campaign did better or worse than expected (sends, impressions, clicks, conversion, offer purchases, flow step completion). Use for "why did D1 go up for Sunny Farm", "investigate the revenue drop last week", "what caused the DAU spike on 3 Dec", "why did the Black Friday in-app convert less than last year", "why do players leave the welcome flow at step 2". Not for reading or comparing a metric without a why (retrieve-and-compare), the daily KPI report, or A/B test plans and results without a why.
disable-model-invocation: true
---

# Investigate

An operator asks why a number moved: a game KPI, or how an in-app, push, flow or campaign did. Find the most likely explanation in Kinoa data, check the rivals, and tell it as a short story they can follow step by step and act on. The operator reads the story, not the work: they care what moved, why (as far as the data shows), what it is not, and what to do next.

## Rules

1. First, in one turn, read `rules.md`, `data.md`, `numbers.md` and `presentation.md` in the
   `analytics/references/` folder next to this skill's folder (`<skills folder>/analytics/references/`, where
   `<skills folder>` holds `analytics-user-investigate/`) and follow them. `data.md` says how to read data; the
   Run order below says when: no Kinoa data call before the page is published.

## Run order

1. Load the artifact tools and the Kinoa read tools of the Analytics rules with ToolSearch in one call (`guide`,
   `publish_files`, `publish_version`, `edit_version`, and every Kinoa tool on the rules' Access list, also the push, flow, in-app and A/B test tools
   used to rule out Kinoa changes); then call `guide` (topic `pages`) and read `assets/ladder.html` together.
2. Draft the plan from the question alone (2.), before any Kinoa data call, and publish the page with its steps, step 1 `running`, the rest `pending`, `summary` null. Write its link in the chat, once.
3. Step by step, in plan order: run only that step's calls, update the page (that step `done`, the next
   `running`) **before any call of the next step**. **A step is finished only when its page update is published.** Before
   every Kinoa call, check that each step you have a finding for is on the page; if one isn't, publish it
   first. Never hold back several steps for one update. When a finding changes the plan, add, rename or drop the
   pending steps in the same update.
4. End: `limits`, `summary` and `meta` (finished) on the page. Your closing message, also when the app asks for
   your answer: at most 2 sentences (what moved and the main explanation, with its key number); no grade,
   confidence, ruled-out items or third sentence; then `[Investigation page](<link>)` and *Investigated by Kinoa · Kinoa-tracked data · UTC · Testers excluded*. No bullets, ruled-out list, confidence or
   advice in the chat: the page holds them.

No artifact tools after step 1: same order, without the page (4. No page).

## 1. Scope

Pin down in step 1 (Confirm what moved):

- **Metric/s**: its exact form. "Retention" is D1, D7, D14 ... ; "revenue" is purchases, ads or both. For an
  item: which one (find it by name with its `_list` tool) and which funnel stage (sent, shown, clicked,
  converted, purchases from its offer; for a flow, completion of each step).
- **The move**: when it started, how big, against which baseline.

Start with the ready dataset (`kinoa_analytics_catalog`, `kinoa_analytics_data_get`, 60 days or so) to resolve what the request leaves open. If the look settles it (for "retention", only D1 moved), go on and say
the scope in the summary ("D1 only; D7 for these players can be measured from 11 Dec").

The game is the one on Maestro's `Project:` line. Ask only when several forms moved in different directions.
One question, plain text, numbered options, then stop.

If the move sits inside the metric's normal range (the same weekdays over past weeks, levels it has had before),
say so in step 1 (the numbers and one line chart of the range), drop the other steps from the page, write the
summary and stop.

If the move shows only against an unusual baseline (the period before was high or low against its own history),
the answer is what made that baseline unusual: check the Kinoa items and calendar for it in one step, then write
the summary and stop.

## 2. Plan, a draft on the page

Draft the plan from the question alone, before any Kinoa data call: 4 to 6 steps in the order you expect to
run them, the first always "Confirm what moved", each a short phrase the operator understands ("Compare old
and new game versions on the same days"). It is a draft: the pending steps change as findings come in. The
plan lives on the page only: no task list (TodoWrite or the client's plan tool) and no plan in the chat. With
no page (4. No page), use the task list instead.

A typical plan:

1. Confirm what moved (size, start, how long it held, history)
2. Line it up with releases and Kinoa changes on a timeline
3. Compare the segment that changed with one that didn't, on the same days
4. Check supporting behaviour (tutorial, first session, store) for the segment
5. Rule out the rest (A/B tests, pushes, flows, in-apps, install mix, seasonality)

A typical plan for an in-app, push, flow or campaign:

1. Confirm it ran as intended (status, schedule, audience and its size, against the calendar)
2. Find where the funnel dropped (sent, shown, clicked, converted; each flow step)
3. Compare with similar past items and the same item's earlier runs, on the same audience size and weekday
4. Rule out what ran alongside it (overlapping in-apps, pushes or flows, sales, events)

## 3. Investigate

- **Progress.** The page shows the progress. If the app asks for an update anyway, first publish any finished step that isn't on the page, then answer with only
  `Step <n> of <N>: <step title>`. Never describe failed calls, row limits, filters you tried, or workarounds.
- **Real or only counted?** First check whether the move is real or a change in how it is counted (tracking,
  events sent without a field, testers, a dataset change). Say a counting change in plain words and keep it
  apart from what players did: "from 20 Oct, 9 218 users a day stopped being counted: they came from
  events sent without the game's version, not from players in the game client. A tracking change, not players
  leaving."
- **Plain names.** Name every segment by what it means to the operator, never by a data field or its empty
  value ("no game version", "unknown", "null", "is_tester = 0"). When the data defines a group only by a field,
  say what it most likely is and that this can't be checked.
- **Supporting context.** Back the main explanation with behaviour that should move with it, using the game's
  own events (`kinoa_analytics_raw_data_tables_get`, `kinoa_event_list`): tutorial or onboarding steps for
  early retention, store and offer events for revenue, session events for DAU. Find the event names in the
  data; never guess them.
- **Before concluding**, check the traps that fake a cause: a cohort that isn't complete yet (the newest
  install day has no day 1); a small segment (give the player count with every rate); a mix shift (recompute
  the total with last period's segment shares: if most of the move goes, the players changed, not their
  behaviour); a single baseline (compare with several past periods; a level the metric had before is a
  recovery, not a new high).
- **Grade each explanation** on one scale: `main driver`, `contributes`, `unlikely`, `ruled out` or
  `can't check`, with the evidence for it. `main driver` needs matching timing, the matching segment and a
  same-day comparison or supporting behaviour. Where you can, say how much of the move it explains ("64% of
  the rise").
- **Overall confidence**, separate from the grades: `high`, `medium` or `low`, with its reason ("medium: the
  version gap is clear, but release-day players may not be typical").

## 4. Live page and reply

The page draws the tabs, bar widths and Copy buttons itself; the Analytics `numbers.md` and `presentation.md`
cover the values you write into its data lines, the chat lines and the summary. In a cell, `t` is the shown text
and `v` the plain number (48213). `bar` goes on the asked metric's column; `hl` marks the row that matters.

### Live page

The investigation is told on one page, an artifact that opens in the right pane and fills in step by step.
Build it from `${CLAUDE_SKILL_DIR}/assets/ladder.html`: never change its layout, style or script, only the
data lines between `<!-- DATA` and `<!-- END DATA -->`. The page is private to the operator; never change who
can see it.

The template's data lines are a full example: copy their shapes, and follow the comment above them (line
order, escaping). What the example can't show:

- `meta`: delete `"sample":true`.
- `step`: one line per plan step, as many as the plan has, in plan order. `state` is `pending`, `running` or
  `done`; `text`, `grades`, `backs` and `visual` come only when done. `grades` holds only `main driver`,
  `contributes` or `can't check`; `backs` is the number of the step whose explanation this one supports.
  `visual` is `line` (over time; `markers` for release dates and Kinoa changes, `shade` for the changed period),
  `bars` (a same-day comparison) or `table` (a breakdown or funnel). A step that only rules things out has
  `text` and no visual; its items go in `ruled`.
- `ruled`: explanations graded `unlikely` or `ruled out`, added as checks finish.
- `limits`: at most 3, only gaps in the data that weaken the conclusion (no platform field, one source only, too
  early for D7). Never tool limits, queries or row counts. Filled at the end.
- `summary`: `null` until the end; then the lead (the main explanation with its grade and key number),
  confidence and its reason, 2 or 3 bullets, and 3 tiles (after, before, change; the first the headline number).

The page works out the status line, the bar widths, the Copy buttons and the table/graph tabs itself. Kinoa
names and texts go in as plain text.
The page's text is in the operator's language; only *Investigated by Kinoa* stays in English.

Publishing: keep the page in a local file, written and changed with Write and Edit only, never with Bash. For the first publish, write the data lines to a file with Write, then run
`python3 ${CLAUDE_SKILL_DIR}/scripts/check_page.py build <data file> <page file>`; it builds the page from the template and checks it. Publish it with `publish_files` (otherwise `publish_version`), title
= the question. Update it by changing the lines in the local file and running the check, then republishing
(`publish_files` with the slug and the version from the last publish) or sending the same lines with
`edit_version`. Before each publish or update, run
`python3 ${CLAUDE_SKILL_DIR}/scripts/check_page.py <file>`; publish only if it says OK. When to publish: Run order.

### No page

No artifact tools: same run order, without the page. Put each finished step in the chat as its sentences and
visual (built-in widgets: `visualize` `read_me` once, modules `chart` and `interactive`), then the summary as
one highlighted widget (accent border, the same content as the page's summary), then the last line.

### Chat

Only: the page's link (once, after the first publish), `Step <n> of <N>: <step title>` when the app asks for an
update, and the closing message (Run order 4.). No plan, findings or follow-ups: the page holds the
investigation.

## Never

- No cause stated without its grade.