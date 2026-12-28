---
name: analytics-asset-performance
description: Sub-skill of the Kinoa "Analytics" role. Evaluates how one Kinoa asset - an in-app, a flow or a push - performs against its purpose: infers the purpose and its primary KPI, pins down the version evaluated, then reviews it with the metrics for its type from that type's reference file. Use for "review the Black Friday in-app", "how is the Monday payers in-app doing", "evaluate the welcome flow", "is the comeback push working". Not for why a game KPI moved (analytics-user-investigate), a metric for a period (analytics-retrieve-and-compare) or the daily KPI report.
disable-model-invocation: true
---

# Asset performance

An operator asks how one asset is doing: an in-app, a flow or a push. Judge it against what it is for, show where
users get through and where they stop, and end with what to change: whether it moves its KPI, whether it can be
optimised, how it compares with what came before, and what to do next.

## Rules

1. First, in one turn, read `rules.md`, `data.md`, `numbers.md` and `presentation.md` in
   `<skills folder>/analytics/references/` (the folder next to this skill's) and follow them.
2. **User counts with every rate**, next to it. A group under 200 users is small.
3. **Type reference.** Only once step 1 has found the asset, never before, read `references/inapp.md`, `flow.md`
   or `push.md` and follow it: how users are grouped over time, the funnel and the metrics (step 3).
   Without one, use these rules and never mention the missing reference on the page.
4. **Segments.** When the audience mixes groups expected to respond differently (new and returning users, payers
   and non-payers), measure each apart, never pooled. Name them in the instance (Steps 2.) and give the primary KPI per segment. If
   the data can't tell them apart, say so in the limits.
5. **With and without.** Show the primary KPI for users with the asset against comparable users without it,
   over the same time after getting it (or becoming eligible) and in the same segment. Use the first that exists:
   1. an A/B control or holdout;
   2. the same audience in the weeks before the asset started, at the same days since first session or eligibility;
   3. eligible users who did not get it, labelled as biased.

   Say which was used; with 2. or 3., add a limit that seasonal or selection effects can't be ruled out.
6. **The KPI, not a proxy.** Before calling the primary KPI unmeasurable, work it out from the counts already read
   (e.g. an asset that ends on its KPI makes every conversion of its steps a KPI conversion). Only if that fails,
   say so and give the closest proxy, labelled as a proxy, with what it misses.
7. **Names and links.** Write Kinoa names readably ("Monday_Payers_clone" → "Monday Payers clone"), the Kinoa name
   in `meta.kinoaName`, and link the asset:
   - in-app: `https://dashboard.kinoa.io/communications/feature/in-app/update/<in-app id>`
   - flow: `https://dashboard.kinoa.io/flows/edit/<flow id>`
   - push: `https://dashboard.kinoa.io/communications/push-notifications/update/<push id>`
8. **Only users who could reach the step.** Count each step only for users who started early enough to reach it
   and have its follow-up (at most 7 days after the step, never past the asset's own limit in its type reference), in
   the funnel and the KPI. Each step has its own cut-off: never leave a user out because they could not reach a
   later step or the end. A step later than 7 days is counted too, for the users who could reach it. Users are
   not expected to reach an asset's last step: one who leaves after the goal is a success, never a drop-off. Say the
   cut-off in the funnel's `label`. A longer KPI window (e.g. first deposit by day 7) goes in a metric, counted as an event that
   happens once per user, never by following each user that long.
9. **Windows on the page.** Raw events are read by helpers in cohort windows (Rules 11.). Count the funnel from the asset's own events;
   a trigger step that only `extra` holds (ran out of a currency) gets `why`, not a count.
   Whenever smaller windows are used, the page says so where their numbers are shown: the funnel's `label`, or a
   metric's points (its visual's label is not shown), with how many windows, how long, the follow-up, and "sampled"
   when they don't cover the whole period. Users add up over windows only when the windows are distinct: each
   user is counted in the one window of their first time (first receipt, entry, first send) since the start of the
   days counted, so no user is in two (`references/helper-brief.md`); otherwise a step's users are its unique users
   over those days, never a sum. When the whole period's users don't fit (e.g. an in-app: its events can't be read
   apart from the game's), the funnel leads with the whole period's impressions (`"lead": "impressions"`: impressions,
   taps and payments, from a ready dataset when one has them) and its users cover the longest span, ending with the period, that one helper can count
   distinctly; its `label` names both (e.g. "Impressions: 23 Nov – 22 Dec. Users: those who first got it 16–22 Dec, in
   distinct windows by first receipt, added up; each followed for its 24 h countdown").
   Within each count (users, or impressions), every step comes from the same users and days. A step the period's rows
   can't give stays missing, with `why`: never since-launch totals, passes or another window's numbers instead.
10. **Missing data.** Call a value missing only after the dataset's and the raw view's columns were checked (a
   helper's NOTE names them).
11. **Helpers for the heavy lifting.** The heavy reads run in read-only helpers (`references/helper-brief.md`):
   what ran alongside, the counts for the funnel, the comparison and each other metric, and any raw-event read of more
   than a few hours or more than one query. You keep the run order, the page, every publish and every rate. A small
   read you may make yourself, once the bare funnel is published, to write a helper's job well or to check an answer:
   a dataset's catalog entry, the raw views' columns, one page of a ready dataset, or one raw query over at most an
   hour (e.g. which event names or `extra` keys the asset logs). A few such reads, never a count for the page, and
   never instead of a helper: **even when the analytics tools are already loaded, a count goes to a helper** while
   the Agent tool exists. Make a heavy read yourself only when there is no Agent tool or its helper answered
   `ERROR`, each as its helper would (the brief's rules), and the run order still holds: every checkpoint
   publish, the soft rules before the funnel's counts, one section per publish. A list tool only to find the asset
   (Steps 1.). A short answer in the chat is still the full review.

## Run order

1. In one call, load with ToolSearch the artifact tools (`guide`, `publish_files`, `edit_version`,
   `declare_capabilities`) and only
   `kinoa_inapp_list`, `kinoa_flow_list`, `kinoa_push_list`, `kinoa_inapp_get`, `kinoa_flow_get`, `kinoa_push_get`,
   `kinoa_template_get` and `kinoa_audience_list`, no analytics or calendar tool (`kinoa_analytics_*`,
   `kinoa_*_analytics`, `kinoa_calendar_get`): load one only for a small read once the bare funnel is published;
   the helpers load their own (Rules 11.). Then call
   `guide` (topic `pages`), read `references/page.md` and `references/helper-brief.md`, and run
   `python3 ${CLAUDE_SKILL_DIR}/scripts/check_page.py example`. Read no other reference now: each only at the step
   that names it (the type reference after step 1, the soft rules once the bare funnel is published). Never read `assets/review.html` or
   the built page. If the artifact tools aren't found: skip `guide`, every publish and the page itself (no data
   file, no build), and run everything else here as it stands, helpers included (Rules 11.); at the end every
   section goes in the chat as widgets, in page order (Reply).
2. Before any Kinoa data call, publish the page with only the `meta` line (`game` from Maestro's `Project:` line,
   `asset` as named in the request) and write its link in the chat, once. Then declare its one capability, so
   the page can save itself as an image or a PDF: `declare_capabilities` with the slug and
   `{"downloads": true}`, once per page, never another capability. Then go straight on to step 1 in the same
   turn: the link is no place to stop (Reply).
3. Steps 1 and 2, then step 3. After each step, publish its lines **before any call of the next step**, **one
   section per publish** (one line besides `meta`). Checkpoints, never skipped or merged:
   - step 1: `meta` (readable name, `kinoaName`, `url`, `type`) and `purpose`, before any step 2 call;
   - step 2: `period` in `meta`, and `instance` with what ran alongside (its helper's answer);
   - the bare `funnel` (states and edges from the asset already read; no `n`, `v`, `t` or `weak`) before any
     analytics call (`kinoa_analytics_*`, `kinoa_*_analytics`);
   - then read `references/soft-rules.md` (Steps 3.), before any helper of the funnel or the metrics: the leads
     that fit this case go into their jobs (a split to confirm one, e.g. new and returning users);
   - the counted `funnel` (counts, `why` and `weak`) before any `metric` line; a bare funnel is still section 3.

   Then publish each `metric` line as soon as its numbers are worked out, the first the primary KPI (per segment
   when Rules 4. applies), the comparison views (with `baseline`)
   last, then `compare`. **As each helper answers, publish every section it completes, in page order, before
   anything else**: never wait for another helper to publish a section its own answers already fill (the counted
   funnel needs only its own: the funnel helper's, and the comparison's when it leads with impressions). A section that must come later in page order waits only for the
   sections before it. Every publish sets `meta.now` to what comes next in a few words; remove it at the end.
   Go straight on from one section to the next in the same turn (Reply).
4. End: `actions`, `limits` and `summary`, and `finished` in `meta`. Then the closing message (Reply).

Never open the page in a browser or take a screenshot of it, to check it or for any other reason: check the figures
in the data file and with `check_page.py build`; the published page is what the user sees.

No artifact tools (Run order 1.): "publish" means "have the section's line ready" (nothing is shown before the
end), so the helpers start at the same points (`references/helper-brief.md`): what ran alongside once the purpose is
ready, the soft rules and then the funnel's and the metrics' helpers once the bare funnel is ready.

## Steps

### 1. Purpose

Find the asset from its ID or dashboard link, else yourself with one list call of its type filtered by the name
(in-apps: states active, paused, completed and scheduled, then deleted and draft if it isn't there; flows with
`keyword`, pushes with `search`; no type named: each type's list). Then read it yourself. No exact match:
ask which one as buttons (AskUserQuestion: up to 3 close names, and "None of these"); as text only when
that tool is missing, in Maestro's two lines (5a): the question, then `Options: 1 ... / 2 ...`. No close name, or "None of
these": add `notFound` and `finished` to `meta` (`page.md`), publish, and close with that sentence and the link. Infer its purpose from its name, audience, offers and rewards, and for a flow its exits (a flow for non-payers that
ends on a payment is for the first deposit). For an in-app, also draw its template's outline (`page.md`).

The purpose sentence says why the asset exists: the outcome it should bring, for whom, and how in a short phrase of a
few words, no details such as contents, prices or times (e.g. "Get users who reach level 10 to buy their first
pack with a starter discount"),
never only how it works (its trigger, what it shows or sells), and
never the primary KPI's name: the page shows the KPI under it. Then give the purpose one primary KPI with its
exact form, e.g.:
- a payer offer in-app: **conversion per user shown**, the share of users who saw it and bought it;
- a first-deposit flow: **FTD conversion**, the share of an entry cohort who first deposit within N days;
- a push: what its purpose names, over the game per cycle, on days with it against days without; most pushes aim
  at sessions (**sessions per day**), others at something else (e.g. a sale push: payments per day).

The KPI measures the outcome itself (e.g. sessions, payments, return) over its own span, against the same users or
hours without the asset. Never a step of the asset's own funnel (a view, a tap) or a window the asset sets (e.g. the
time limit its text promises): those go in the funnel and the Chain metrics.

If the clues don't settle it, ask "What is <asset> for?" as buttons (AskUserQuestion), as text only when that
tool is missing, in Maestro's two lines (5a): the question, then `Options: 1 ... / 2 ... / 3 ...`. Its options are the 2 or 3 likeliest purposes, each with its KPI. Then stop.

### 2. Instance

Pin down the version evaluated. The period is the last 30 days (N-30 to N-1, data.md: Dates), cut to the days the
asset was live; the operator's period when they name one ("last week"). Give its facts as rows in their cards (`page.md`): ID (linked),
version (and what it was cloned from), status, period, audience (`kinoa_audience_list`), segments (Rules 4.), how
it's shown (pop-up, inbox, lobby icon), trigger or schedule (a flow: entry, steps and exits), A/B
test (or "None; no holdout"), and what ran alongside for the same audience (a helper, Rules 11.).

A change while live splits the users: mark its date and compare the users before and after apart, never pooled.

### 3. The review for the type

Follow the type reference. Without one, fill the remaining sections (`page.md`) from these rules, graded against
earlier runs or similar assets of the type, with the helpers (`references/helper-brief.md`). Once the bare
funnel is published, and before its helpers start (Run order 3.), read `references/soft-rules.md` and check the
version and template against it: each rule that applies is a lead, and the helpers' jobs ask for the numbers that
would confirm it. Use a lead in a finding or an action only once its number confirms it.

## Reply

The chat holds only the page's link (Run order 2.), `Section <n> of 7: <section title>` when the app asks for an
update (`<n>` is the first section not yet finished, a bare funnel included; publish any finished section first),
and the closing message. Nothing else: no notes on what you are doing or waiting for (`meta.now` says it on the
page). End the turn only with a question or the closing message, never with a note on what you have so far ("I
found the flow, but no numbers yet" ends the review). The closing message: at most 2 sentences (the primary KPI with its number and the top action, never a verdict, even when asked "is it
working?": the number answers it), then
`[Performance page](<link>)` and the last line.

No artifact tools: the same sections in the chat, in page order, as built-in widgets (`visualize` `read_me` once,
modules `chart` and `interactive`), the funnel as an HTML widget with boxes and arrows. End with the last line.
