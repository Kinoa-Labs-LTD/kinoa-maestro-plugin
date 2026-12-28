# Canvas: shapes, units, limits

Sources: Flows - Customer Guide (v2), Confluence page 1011646468, version 1 (2026-10-12); Kinoa MCP tool
descriptions, snapshot flow-create (2026-12-06); kinoa_flow_complexity_limits and kinoa_flow_action_dictionary as
read on 2026-12-06. Words in the dashboard are in quotes.

## How a user moves

A step is EVENT -> CONDITION -> ACTION. The step 1 event lets a user **enter**; events of later steps move them
**forward**. A user is on one route at a time.

- **Events.** "OR" under an event: any one moves the user (separate event groups). "+" on an event: an AND chain -
  all events of the group, in any order, with no time limit; an event that passed its conditions stays counted.
  User events come from the app, P2P events move the user who **receives** them, flow events come from another flow's
  "Generate Flow Event" (a flow never waits for its own flow events; no circles between flows; at most 5 flows in a
  chain).
- **Conditions.** Several conditions in one box are AND. "OR" under a condition box adds a branch; branches are
  checked **from top to bottom and the first match wins** - order them as the operator said ("if ... else if ...
  else ..."). The last "else" is a branch with No Condition.
- **Set Count:** the event and its conditions must happen N times; the count is per user and starts again when the
  user re-enters the flow. "Every 3rd" needs a loop back to the same step to count again.
- **Didn't happen** (from step 2): a period from reaching the step; it runs only if **none** of the event's branches
  happened in time (an event that failed its conditions counts as not happened). In an AND group it moves the user on
  at once.
- **Since last Action** (from step 2): a window from the action that brought the user to the step: "On the next
  specific day" (day 1 = the next calendar day), "After x calendar days", "Time passed".
- **Actions.** One box holds up to 15 actions, run in order. **Immediate** or **Delayed**: with a delay the action
  waits, but **the user moves to the next step at once** (the next step's events and timers are already active).
  Cumulative rule when the event repeats while an action waits: "Send only the First", "Send only the Last" or
  "Send All" (the default).
- **Timed offers wait for the user.** A Didn't happen period, Since last Action and a delayed action run while the
  user may be offline; an in-app sent there lands in the inbox and its timer runs before the user sees it. An in-app
  with a timer or a time limit is sent only on a step whose event comes from the app (at least `session_start`): the
  time rule leads, with no action, to that step (SKILL.md, "A timed offer reaches the user only while they are in
  the app").
- **Probability groups:** up to 15, adding up to 100%; each has its own actions (or none) and its own next step; a new
  draw on every pass.
- **Links.** A condition can link to an existing action box on any step (a shared box). An action can link to one or
  more events on any step, earlier or later (the event that happens first wins). A link back repeats a step;
  "Amount of Iterations" on that link limits the repeats (no limit by default). To repeat N times and then go on,
  link back with N and also link forward.
- **Global parameters:** up to 5 per flow, whole numbers 0 or more, per user, starting again on re-entry. Usable in
  conditions, as a delay (seconds) and in in-app placeholders.

## Settings (a new flow; a step change only when the operator asked)

- **Segmentation**: `segments` (each audience or user list on its own, include or exclude, OR between them) and
  `segment_groups` (the dashboard's segment groups: a user matches a group when they match every included segment of
  it and none of its excluded ones). "All Players" = the app's real All Players audience (find it by name); at least
  one include; no repeats; groups and segments together count toward one cap of 5. "Existing Users but not Star
  League" is one group: `segment_groups: [{segments: [{id: <Existing Users>, type: "audience"}, {id: <Star League>,
  type: "audience", relation: "exclude"}]}]` - never an OR list and never a dashboard step. "Payers who are also in
  Europe" is one group with two includes. The plan row names it in words (`Segmentation | Existing Users AND NOT Star
  League | your request`). Each item is `{id, type, relation}` in lower case: `type` `audience` or `user_list`,
  `relation` `include` (the default) or `exclude` - never the step condition's shape (`operation: INCLUDE`, `type:
  AUDIENCE`, `audienceIds`): Kinoa checks the call against its schema and refuses it.
- **An audience the entry event breaks** - Segmentation is checked when the user enters, on the first step's
  event, after that event updated the user. Read the audience's rules (`kinoa_audience_get`): an inactivity audience
  ("Inactive 7+ days" = Last Login Time 7+ days ago) on a flow entered on `session_start` never matches - opening the
  app sets Last Login Time to now. Never target it or check it in a step: Segmentation All players (or an audience
  not built on Last Login Time) and step 1 `USER_FIELD` Previous Login Time (`days_past`, more than 7;
  conditions-actions.md, "Never check a value the step's own event has just changed"). The same audience stays right
  for the push that brings them back. Also when the operator names the audience: the plan says why in one line
  (`Segmentation: All players; step 1 checks Previous Login Time 7+ days ago - session_start resets Last Login Time,
  so "Win-back - Inactive 7+ days" would never match`). No Previous Login Time field: say so and ask.
- **A/B tests instead of audiences** (`ab_tests`): send `segments: []` and `segment_groups: []` with them - a flow
  targets either audiences or A/B tests, never both.
- **Exclusion flows** (`exclusion_flow_ids`): each must be active, scheduled or in review - a draft flow cannot be
  excluded; say so and leave it out.
- **Schedule:** `startTs`, `endTs` in Unix milliseconds (UTC); recurrence (`recurrent`) as the operator gives it. The
  MCP has no "start now": dates not given take the default (SKILL.md §2) - `startTs` = the current time in Unix milliseconds (UTC) at
  the save, no `endTs`. The preview names that date and time. **A flow that sends an in-app whose timer counts down to
  the end of the flow needs an `endTs`**: Kinoa refuses to start it without one. With no end date given, ask for it
  first (one question, before the plan) - never a flow that cannot start. Recurrence: never `CRON` (Kinoa refuses it);
  "every weekday" is `WEEK`, quantity 1, `weekDayNumbers` 1 to 5.
- **Entry limit:** none by default - send no `cooldown.totalLimit` (Kinoa's minimum is 1, so "no limit" is the
  field left out), and no row in the plan. Set it when the operator asks ("once per user" -> `totalLimit: 1`), and
  for a flow that gives a reward (a reward in-app, a resource or bundle grant): `totalLimit: 1` by default, a row
  `Entry limit | once per user | assumed` (SKILL.md §2).
- **Cooldown, frequency limit (at most 100 per period), flow duration, exit rules (up to 5 project events; a flow
  needs at least 2 steps for them), exclusion flows** - none by default; set only when the operator gives them (also
  as a change of a plan row) or approved them as assumed.
  Each object you send replaces the stored one.
- **Exit rules are checked before every step's conditions**: a user who meets an exit rule leaves the
  flow before any condition runs. So a step condition that repeats an exit rule - or the flow's end date (a
  `time_ms < <deadline>` on each step when the flow already ends or exits at that time) - is never added: it changes
  nothing for users and makes every later deadline change a change in many places. One deadline lives in one place:
  the schedule's end, or one exit rule.
- **"Users must leave at <time>, whatever step they are on" is an exit rule - the end date does not do it.** The schedule's
  `endTs` stops new entries; users already in a step stay in the flow. So when the request says users exit at a time
  ("all players exit the flow on 31 December at 00:00, no matter which step"), send `exit_rules` with the event
  `session_start` and the condition `time_ms` `GREATER_THAN_OR_EQUALS` that moment in Unix milliseconds (UTC) - exactly
  `{"rules": [{"eventName": "session_start", "order": 0, "parameters": [{"evaluationData": {"fieldPath": "time_ms", "fieldType": "NUMBER", "evaluationType": "GREATER_THAN_OR_EQUALS", "evaluationArgumentSourceType": "PREDEFINED_VALUE", "evaluationArgument": <ms>}}]}]}` - and keep the
  `endTs` too when the operator gave an end date. The plan has the row `Exit rule | session_start, time_ms >= <date time UTC> |
  your request`. Never write that the end date is enough for users already inside the flow. A flow needs at least 2 steps for exit rules.
- **A range in a filter** (`audience_filter`, exit-rule filters): one `between` rule with `{from, to}` ("level 5 to
  10" -> `{"from": 5, "to": 10}`), never a `>=` rule plus a `<=` rule and never the text `"5,10"`.
- Name up to 128 characters. A name the operator gave is saved as given; a different one only with Operations'
  "You said ...; I suggest ..." line and a yes. Without a name, follow the app's flow names; description up to 200 characters with the team roles
  and the goal (Operations §8).

## Units

| Value | Unit |
|---|---|
| schedule `startTs` / `endTs` | Unix milliseconds |
| design `otherwise.afterMs`, Didn't happen `AFTER_PERIOD`, Since last Action `TIME_PASSED` | milliseconds |
| "After x calendar days" (`AFTER_X_CALENDAR_DAYS`) | calendar days |
| action delay `postponedIntervalSecSourceValue` | **seconds** (48 hours = 172800) |
| global parameter as a delay | seconds |
| global parameter as a `TIME_PASSED` / `AFTER_PERIOD` time | **seconds** (a fixed value there is milliseconds) |

## Limits

30 steps; 5 events per AND group; 15 OR event groups per step; 5 conditions per box; 15 branches after one event;
15 actions per box; 15 probability groups (100% in total; Kinoa wants a sum between 0.99 and 1.00); **4 in-apps per
In-App Group**; 5 global parameters; 5 segments; 5 exit rules. Kinoa does not enforce the 4 in-apps and 15
probability groups: you do. Above a limit, say which limit and save nothing over it.
