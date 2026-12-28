# Trigger, Segmentation, schedule, capping, countdown

Sources: the In-Apps page (PDF export of 01-12-2026), the Short Operations PRD v5, the Kinoa MCP tool descriptions
(snapshot inapp-create, 2026-12-06; trigger schema 2026-12-15).

## Trigger (`trigger`, fixed after create)

`kind`: `event` (default; user events show it - dashboard "Events"), `manual` (shown by its schedule), `flow` (only
a flow shows it - "Flows"), `push` (only a push opens it - "Pushes"), `offline_event`. Choose the kind the request
needs: the in-app a new flow sends is `flow`, the one a push opens is `push`. Never change it later.

`events[]`: `{name, initial_only?, reminder_only?, rules[]: {parameter, operator, value}}`. Only real, active,
non-debug events; every rule's `parameter` is one the event declares (`kinoa_event_list`). No event named for an event
in-app: `session_start` (a default, named in the result).

**Reminder events** (dashboard: "Reminder events" - the in-app shows again on that event after its first show,
for example `session_start` until the user opens it). The tools set them for every kind; never answer "unsure, I need
to investigate" and never send the operator to the dashboard for them:
- `event` in-app - each event has one role:
  - initial and reminder (the default, no flag): shows on the first occurrence and again on later ones;
  - initial only: `initial_only: true` - the first occurrence only;
  - reminder only: `reminder_only: true` - never the first show, only again later.
  "Trigger level_up, reminder session_start": `[{name: "level_up", initial_only: true}, {name: "session_start",
  reminder_only: true}]`. At least one event must not be `reminder_only` (Kinoa refuses the call otherwise), and
  `initial_only` and `reminder_only` never go on the same event.
- `flow`, `push`, `manual` or `offline_event` in-app: the flow, push, game code or offline mechanism shows it first;
  every event in `trigger.events` is a reminder. Send `trigger: {kind: "<kind>", events: [{name: "session_start"}]}`
  with no `initial_only` (Kinoa refuses it here) and no `reminder_only` (not needed).
- **The event that shows an event in-app is its initial trigger** (the dashboard's "Set as Initial Trigger"). Kinoa
  saves that box only for an event with a role flag: an event sent with no flag still shows the in-app (Kinoa uses it
  as initial and reminder), but its `is_initial` is stored empty and the dashboard shows the box unchecked. So:
  - "show it once", "only once", "the first time", "one time only": `initial_only: true` on the showing event (box
    checked, it never shows again on a later occurrence); plan row `Trigger | level_up (level = 10), once (initial
    only) | your request`.
  - with a reminder: `initial_only: true` on the showing event and `reminder_only: true` on the reminder (above).
  - one event, no "once" and no reminder: no flag (it may show again on later occurrences). The result says
    `"Set as Initial Trigger" shows unchecked in the dashboard: Kinoa still shows the in-app on <event>, the first time
    and later ones.`
  Read it back (`kinoa_inapp_get`, `triggers[].is_initial`): never write that the initial trigger is set ("Set as
  Initial Trigger is on", "the trigger is set up correctly") unless the showing event reads back `is_initial: true`.
- In the plan: a `Reminder` row (`Reminder | session_start | your request`); for an event in-app the `Trigger` row
  names the initial event.
- **Adding or changing a reminder on an existing in-app** (`kinoa_inapp_update`): a sent `trigger` replaces every
  stored event. Read the in-app first (`kinoa_inapp_get`, its `triggers`) and send every stored event again, with its
  rules, `initial_only` / `reminder_only` and capping, plus the new one. Leave out `kind` or send the stored one:
  the kind never changes. The preview shows the full new event list. A stored event reads back as `is_initial`,
  `initial_only`, `set_capping`, `capping`: on an event in-app `is_initial: false` is sent as `reminder_only: true`,
  `initial_only: true` as `initial_only: true`, and a stored `capping` with `set_capping: true` goes back unchanged.
- **A cap on one event** (its own cooldown or limit, "reminder on session_start at most once every 5 minutes"):
  `capping: {cool_down: {units: "MINUTE", period: 5}}` (or `recurrent_limit: {units, amount, period}`) with
  `set_capping: true` on that event only - never the in-app's top-level `capping`, which limits every event. A plan
  row names it (`Reminder | session_start, at most once every 5 minutes | your request`).

The rule `operator` is free text that Kinoa validates against the dashboard's vocabulary, which the tool does not
list. Use the dashboard's symbol form: `==`, `!=`, `>`, `>=`, `<`, `<=`. `==` is confirmed by a create (a real
app, 2026-12-07; `eq` is refused with "not a supported comparison operator"), and the dashboard itself saves a
rule as `{"parameter": "level", "operator": ">=", "value": "100"}`.
"level > 100" is `{parameter: "level", operator: ">", value: 100}`. Say nothing about the operator in the plan
(no note, no "Kinoa may refuse it"): the trigger row shows the rule. Only if Kinoa really refuses an operator,
report its words and ask; never try a third form on your own.

## Segmentation

- **Flow and push in-apps get none** - no `segments`, no `segment_groups`, no In-App Order: they come from the flow
  or the push. Kinoa refuses them.
- Otherwise, at create: `segments[]` (a flat OR list, `{id, type: audience | user_list, relation: include |
  exclude}`) or `segment_groups[]` (groups joined by OR in order; inside a group AND, and `exclude` = AND NOT; at
  least one include in each group). Never both. Example: Existing Users AND NOT Star League = one group
  `[{20, include}, {21, exclude}]`.
- No audience given: All Players, sent as the app's real All Players audience (found by name). Never send empty
  Segmentation: Kinoa does not treat it as all users.
- The segmentation CSV is always asked when the operator wants users from a file.
- **A/B test Segmentation:** create without audience targeting, then `kinoa_inapp_abtest_change` with the A/B test
  and its group ids. Attaching an A/B test clears audience targeting, and a later Segmentation update detaches the
  A/B test - say so in the preview. Not for Missions in-apps (Kinoa refuses A/B and feature settings there).

## Schedule

`start_ts`, `end_ts` (ISO-8601; no offset = UTC). Dates the operator gives are sent; none given: the default is
"starts when activated, no end" - leave both out (SKILL.md §4). Recurrence only when asked: `recurring:
true` with `recurrent{...}` (Kinoa refuses `recurrent` without `recurring`; `start_ts` must fall on one of the
week days). No recurrence by default. Specific weekdays ("every Saturday", "Monday to Friday") are
`recurrence_type: CUSTOM`, `quantity_type: WEEK`, `quantity: 1`, `week_days` 0-6 where 0 = Monday (Saturday = 5) -
never WEEKLY, which repeats every 7 days from the start; `start_ts` is on one of those days (move it to the first such
day on or after the operator's date and say so in the plan).

## Capping and eligibility

`capping.recurrent_limit{units, amount <= 100, period}` (Limit to), `capping.cool_down{units, period}`,
`total_limit <= 100`, `eligibility_limit <= total_eligibility`. None by default, and no plan row
while it is none; never suggest one - **except a reward in-app** (its main CTA collects a reward, no price) shown by an
event, manual or offline trigger: `recurrent_limit {units: "LIFETIME", amount: 1}` (no `period`), so each user claims
it once; plan row `Capping | once per user | assumed`. A repeated gift ("daily gift", "every day") is once per its
period: `{units: "DAY", amount: 1, period: 1}`, row `Capping | once per user per day | assumed`. None when the
request shows it again on purpose (a reminder event, "show it until they collect"): a cap would stop the reminder. A Flow or push in-app gets no capping (the flow's entry limit
does it). An operator change such as "capping: 2 per day" is `recurrent_limit {units: "DAY", amount: 2, period: 1}`. Capping applies to all events;
capping per event is a dashboard step (only when asked).

## Timer (countdown)

`countdown.kind`: `timer` (Duration, `timer_seconds`), `till_date` (`till_ts`), `scheduler` (Schedule end time:
needs `end_ts`), `end_of_day` (00:00 GMT). Default: **never none** (SKILL.md §4 defaults table): earlier in-apps of the template, then the time the request gives
the user ("level 10 in 3 hours" -> `timer` 3 hours), then the end date (`scheduler`) when there is one, else
`timer` 24 hours. The plan calls it "Timer" and always has its row, also when the operator gave it (`From: your request`); "none" only when
the operator asks for no timer. **A reward in-app** (main CTA collects a reward, no price): `show: false` (the timer is
hidden) unless the request asks to show it, and no 24 hours of your own - its length comes from the request, the
earlier in-apps of the template or the end date (`scheduler`), else it is asked (SKILL.md, "Asked first"). A Flow reward in-app with a
Duration timer sends `countdown {kind: "timer", timer_seconds, show: false}`.

**The dashboard's Timer options** (what the operator sees):

| In-app | Options |
|---|---|
| a Flow in-app | **Sync With Flow** (then **Flow End Time** or **Flow Duration**, plus **Minimal Timer**), **Duration**, **End of Day** |
| an event, manual or offline in-app | **Schedule** (counts to the in-app's end date; needs one; plus **Minimal Timer**), **Duration**, **End of Day** |
| a Push or email in-app | **Duration**, **End of Day** (no Schedule: it shows whenever it is sent) |

Sync With Flow and Schedule are the same kind (`scheduler`); `till_date` exists only in the API. **Minimal Timer**
(`scheduler_timer`): when less than that time is left, the timer shows that time instead; the dashboard default is 0.

**Sync With Flow** (a Flow in-app only) - the in-app's timer shows the flow's own time, stored as `sync_with_flow`:

- **Flow Duration** (`duration`): counts down each user's Flow Duration (the flow must have one). Use it when the
  request ties the timer to the flow's duration: "the timer is set for the flow duration (2 hours 30 minutes)", "timer =
  flow duration", "the in-app timer shows the time they have left in the flow".
- **Flow End Time** (`end_time`): counts to the flow's end date (the flow needs one and is not a draft). Use it when
  the request only says "sync with flow" / "timer synced to the flow", or "until the flow ends".

Never a separate `timer` (Duration) of the same length: it restarts each time the flow shows the in-app, so users
do not see the flow's real time left - also when the request gives the length ("2 hours 30 minutes" is the flow's
Flow Duration, not the in-app's timer). **The Kinoa tools cannot set Sync With Flow** (no `sync_with_flow` argument,
and a `scheduler` countdown needs an end date a Flow in-app does not have): send **no `countdown`** for this in-app,
the plan row is `Timer | Sync With Flow -> Flow Duration | request` (or `-> Flow End Time`), and the plan and the
result carry `Dashboard step: in-app "<name>": set Timer to Sync With Flow -> Flow Duration (Minimal Timer 0).` (or
`-> Flow End Time`). When the tools offer `sync_with_flow` (read the schema), send `countdown` kind `scheduler` with
`sync_with_flow` and no dashboard step.

**Schedule (sync with the end time) and "hide it"** - an event, manual or offline in-app whose timer counts to its end date:
`countdown {kind: "scheduler", show}` with the in-app's `end_ts`. "Hide it" / "don't show the timer" is `show: false`: the
countdown stays, users do not see it (a plan row `Timer | Schedule, hidden | your request`); it is not "no timer".
**Minimal Timer (`scheduler_timer`) is always sent as 0**: the tool needs it for kind `scheduler` (read its schema), and 0 is
allowed (`quantity` minimum 0) - it is the dashboard default, so the countdown ends exactly at the end date. Send
`scheduler_timer: {unit: "MINUTE", quantity: 0}`. Never a bigger value on your own: the operator did not ask for one.
Only a Minimal Timer the operator names ("show the end soon, at the last 10 minutes") is sent as given. It gets no plan
row, no note and no dashboard step; the plan row is just `Timer | Schedule, hidden | your request` (or `Schedule`). If the
tool schema you read says `quantity` is at least 1 (an older tool), send the smallest value, `{unit: "MINUTE", quantity: 1}`,
and say it in the plan row (`Minimal Timer | 1 minute | assumed`) and in the result.

## In-App Order

`order` (the dashboard's In-App Order; Kinoa's default is 0): send `order: 1` (or the operator's number) on
`kinoa_inapp_create` for an event, manual or offline_event in-app - a default, never a dashboard step. Flow and push
in-apps: no `order` (they have no In-App Order). A change to an existing in-app's order is `kinoa_inapp_update` with
`order`.
