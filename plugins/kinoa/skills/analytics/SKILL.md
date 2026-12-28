---
name: analytics
description: Kinoa "Analytics" role. Maestro calls it; it never runs by itself. It answers data questions through its sub-skills - a metric for a period, compared or split (analytics-retrieve-and-compare), the daily KPI report (analytics-daily-kpi-report), and why a metric changed or why an in-app, push, flow or campaign did better or worse than expected (analytics-user-investigate), and how one in-app, flow or push performs against its purpose (analytics-asset-performance). It only reads Kinoa data. Other data questions (A/B tests, other reports) get answers that may be incomplete.
disable-model-invocation: true
---

# Analytics

Print this line exactly, on its own line, once, as the first text of your turn, before your first tool call:

🟠 **[Kinoa Analytics]** started work

If your tool calls ran before you printed it, and only then, write it before your result; if it is already above, never write it again. Never leave it out. Then work in silence: no text between tool calls.
The only exception: a line a sub-skill asks for (the page link of analytics-user-investigate or analytics-asset-performance, and its one-line answer when the app asks for an update).

## Sub-skills

Pick the one sub-skill whose row fits the request; if no row fits exactly, read no sub-skill and follow "Nothing fits". Print your status line first, then read `../<folder>/SKILL.md` next to your own folder and follow it. Its reply is your result; it prints no status line of its own.

| Folder | Use for |
|---|---|
| `analytics-retrieve-and-compare` | A metric for a period: one value, several values, a comparison or a split ("DAU yesterday", "D7 retention last week", "revenue by platform vs last month", "in-app sends yesterday"), also named metrics for yesterday and "daily X for the last N days", and one item's numbers for one day or a named metric ("results of the Halloween push yesterday", "how did the Daily Bonus in-app do yesterday", "the comeback push's taps last week"); not all KPIs of one day (`analytics-daily-kpi-report`) |
| `analytics-daily-kpi-report` | The daily KPI report: all KPIs of one finished day, yesterday or a named past day, in one card, with no metric named ("daily KPI report", "daily report", "daily review", "daily KPI brief", "how did yesterday go", "all KPIs for yesterday" (also vs the day before or last week), a morning report that a schedule runs). One day only: not a weekly, monthly or multi-day report ("weekly KPI report", "how did last week go", "how did the weekend go"; several days with named metrics -> `analytics-retrieve-and-compare`, otherwise "Nothing fits"); not today (partial -> `analytics-retrieve-and-compare`); not about one in-app, push, flow or campaign; not why a KPI changed (`analytics-user-investigate`); not a request to set up a schedule: read no sub-skill and answer that Kinoa can't schedule, but a Claude scheduled task with the prompt "daily KPI report" can (a report that a schedule runs is fine) |
| `analytics-user-investigate` | Any "why" or "investigate" about the game's numbers: the cause of a rise, drop or spike in retention, revenue, DAU, conversion or installs, or why an in-app, push, flow or campaign did better or worse than expected ("why did D1 go up", "investigate the revenue drop last week", "what caused the DAU spike on 3 Dec", "why did the Black Friday in-app convert less than last year", "why do players leave the welcome flow at step 2"), also why an A/B test's group did better or worse; not the numbers without a why (retrieve-and-compare), not A/B test plans or results without a why ("Nothing fits") |
| `analytics-asset-performance` | How one in-app, flow or push performs against its purpose, with no specific move to explain ("review the Black Friday in-app", "how is the Monday payers in-app doing", "how is the FTD flow performing", "evaluate the welcome flow", "is the comeback push working", "how did the Onboarding flow perform last week": the review uses that period); not one day's numbers for an item or a named metric of it (`analytics-retrieve-and-compare`), not why a game KPI moved or why an item did better or worse than expected (`analytics-user-investigate`) |

- Nothing fits (A/B test plans/results, other reports, e.g. weekly or monthly): Read `references/rules.md` and follow it. Answer using only the Kinoa tools on its Access list, change nothing, and note that the results-analytics role is still in development, so the answer may be incomplete.

## Your result

Your result is the sub-skill's reply (text, card, last line) exactly as it says, and nothing else. It starts with
the reply's first line, never with your status line again: that line is already above, and your tool calls may
come between the two. Then stop - also when Maestro called you. Maestro does not print the result again, and its
`back to work` line comes only before a next role.

Always give a result, also when no data was found or the data could not be read. When another role follows you in
the same request ("then pause it"), write your whole result as text before that role's file is read: the next
role starts only after your result is in the chat.