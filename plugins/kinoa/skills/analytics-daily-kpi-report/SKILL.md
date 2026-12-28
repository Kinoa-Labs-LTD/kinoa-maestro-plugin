---
name: analytics-daily-kpi-report
description: Sub-skill of the Kinoa "Analytics" role. Builds the daily KPI report - yesterday's engagement, monetization (purchases and ads) and retention against the day before, the same weekday last week and the average of the 3 past same weekdays, in one aligned card with a short summary and points worth a closer look. Use for "daily KPI report", "daily report", "daily review", "daily KPI brief", "how did yesterday go" or "all KPIs for yesterday". One finished day only. Not for today, one metric, named metrics or a custom period (analytics-retrieve-and-compare), a weekly, monthly or multi-day report, one in-app, push or campaign, why a KPI changed, A/B test results, or setting up a schedule.
disable-model-invocation: true
---

# Daily KPI report

`<skill folder>` is the folder of this file.

## Rules

1. Read `<skill folder>/../analytics/references/rules.md` first and follow it.
2. `scripts/build_card.py` (in this skill's folder) holds the calls to make and works out every number; never
   calculate a KPI, a change, a rank or a highlight yourself.

## Get the numbers

1. **Plan**: `python3 <skill folder>/scripts/build_card.py plan` (add `YYYY-MM-DD` if the user names a day; the default is
   yesterday, UTC). The plan prints the report day and the calls, each with a `key`. If the plan prints
   `ERROR DAY_NOT_FINISHED`, write only that the daily report covers finished days, and offer yesterday's.
2. **Fetch**: make the calls with the `project_id` of Analytics' project and the arguments exactly as printed, all in one turn.
   Follow `nextCursor` while `hasMore` is true (same `from` and `to`). Only if the plan lists queries: call
   `kinoa_analytics_raw_data_tables_get` (`sources: ["events"]`) in that turn too, then run the queries with its
   events `view` in place of `EVENTS_VIEW` (the name differs per project; never guess it). A query refused as over
   a limit: split its date range in two and run both halves. A call refused as rate-limited: retry it once on its
   own; if it is refused again, split its date range in two and run both halves; if a half is refused too, build
   without it (its KPIs show `—`).
3. **Build**, in one Bash call: `python3 <skill folder>/scripts/build_card.py build - <<'DKR_INPUT_END'`, then one
   JSON with `"game"` (the project's name as the user knows it),
   `"day"` (from the plan) and each reply under its `key`, copied as returned (pages or halves as a list; leave out
   Daily Project Usage's `event_amount_stats`), then a line with only `DKR_INPUT_END`. Kinoa text goes only inside
   this quoted heredoc, never in the command itself. The input must be valid JSON (replies copied as returned, no
   comments, no trailing commas). On `ERROR INPUT_NOT_JSON`, fix the input and build once more; if it fails again,
   give the build's error in one line instead of the card. On `ERROR CONFIG_INVALID`, give the error in one line
   instead of the card; report-config.json needs a fix.
   It prints FACTS (every number as the card shows it, the tile changes, ranks, streaks and the highlights) and
   then the card, with the config and the data already in it.

## Reply

Exactly these parts, in this order:

1. **Card**: one HTML widget: the card exactly as the build printed it, with its 4 text slots filled. Change nothing
   else.
   - `{{headline}}`: one sentence of at most 25 words, what moved most with its key number in `<b>`.
   - `{{points}}`: 2 or 3 `<li>` of one sentence each: what drove it, then the biggest risk.
   - `{{closer}}` ("Worth a closer look"): 2 to 4 `<li>`, each `<b>a lead of at most 8 words.</b>`, then one
     sentence naming a pattern with its numbers, then a separate sentence starting "Check" with one thing to
     check (one only, not two joined by "and" or "or"). Raw events
     (`kinoa_analytics_query`) only to back a point with counts (e.g. store or currency events), never to claim a
     cause the data can't show; "possibly" for any explanation. Exclude testers in them with the tester field the
     events view describes; if it describes none, use no raw-event counts.
   - `{{followups}}`: 1 to 3 questions the data can answer, each
     `<button data-dk="followup" data-q="<the full question>" onclick="sendPrompt(this.dataset.q)"><short label> ↗</button>`
     (e.g. "Revenue by offer on 4 Dec ↗", "D7 by install source, last 14 days ↗").
   - Kinoa text in a slot (game, in-app, offer or event names): write `<`, `>`, `&` and `"` as `&lt;`, `&gt;`,
     `&amp;`, `&quot;`. A follow-up's `data-q` and label name only KPIs, dates and dimensions, never a Kinoa name.
2. **Last line**, below the card: *Kinoa-tracked data · UTC · Testers excluded*.

Numbers in the texts:

- Copy every number from FACTS exactly as written (same value, decimals and spaces; no "near", "about", "~" or
  rounded values). A number not in FACTS goes only in "Worth a closer look", with its date or window. To say a
  value held steady, write it in words ("DAU held flat") or give the exact values with their dates.
- The only % changes are the tile changes in FACTS (one decimal). Elsewhere compare by naming both values
  ("0.8% vs the 0.7% average"); never "pts". Higher is better for every KPI.
- A KPI shown as `—` has no data; nothing explains it.

## Never

- No text before the card or after the last line; no markdown title (the card has its own).
- No section about what's missing, how to read the numbers, data sources, datasets, row limits or queries.
- No brackets or descriptions in KPI names or section titles (not "ARPDAU (revenue per daily active user)").