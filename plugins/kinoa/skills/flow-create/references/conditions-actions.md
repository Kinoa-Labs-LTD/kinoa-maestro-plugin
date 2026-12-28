# Conditions and actions: dashboard word -> tool fields

Sources: Flows - Customer Guide (v2), page 1011646468 v1; kinoa_flow_update and kinoa_flow_design input schemas and
kinoa_flow_action_dictionary (snapshot flow-create, 2026-12-06). Use ids from Kinoa, never names, inside the graph.

## Conditions (`condition_groups[].conditions[]`, `evaluationSource` + `evaluationData`)

| Dashboard | evaluationSource | evaluationData |
|---|---|---|
| No Condition | `NO_CONDITION` | `{}` - must be the only condition in its box |
| Event Parameters | `EVENT_FIELD` | `eventFieldPath` = `extra.<parameter>` for a custom parameter of the event (`extra.level`, `extra.episode`), the bare name for a system parameter (`time_ms`), as `kinoa_event_list` marks them; `eventFieldType`, `evaluationType` (EQUALS, GREATER_THAN, BETWEEN, ...), `evaluationArgument` |
| In Segment (user field) | `USER_FIELD` | `eventFieldPath` = the field's `path` from `kinoa_userfield_list`, never its name ("Level" may have the path `progress.level`); `eventFieldType` = its kind (`NUMBER`, `STRING`, ...), plus `evaluationType` and `evaluationArgument`. The dashboard finds the field by path and type: a name there shows as "undefined". (Audience `rules.field` is the other way: the field's name.) |
| In Segment / Exclude Segment | `AUDIENCE` or `USER_LIST` | `audienceIds` / `userListIds`, `operation` INCLUDE / EXCLUDE |
| Global Parameters | `GLOBAL_PARAMETER` | `eventFieldPath` = the parameter name |
| Compare Parameters | any of the above | `evaluationArgumentSourceType: "ANOTHER_FIELD"` and `evaluationArgument: {fieldPath, fieldSource}`, **always** with `evaluationType` (the operand) and `eventFieldType` (`NUMBER` for numbers) - without them the dashboard shows "Compare /" with an empty Operand |
| Percentage compare ("dropped by 30%", "below 70% of", "fell to 70%", "at least 30% more than") | Compare Parameters | **Always** as the dashboard saves it: `evaluationType: "PERCENTAGE_DIFFERENCE"` (the Operand), `modifier: "PERCENTAGE_LESS_THAN"` or `PERCENTAGE_GREATER_THAN`, `modifierArgument` the percent, `evaluationArgumentSourceType: "ANOTHER_FIELD"` with the other value in `evaluationArgument` (`eventFieldType: "NUMBER"`). The canvas reads "current_balance at least 30% less than initial_balance". Balance below 70% of the start = at least 30% less than it. **Never** `PERCENTAGE_OF` alone and **never** leave `evaluationType` out, although the tool text says a percentage modifier compares without one: the dashboard then shows an empty Operand ("Compare /"). Compare the current value with the saved start value: both are flow global parameters (`GLOBAL_PARAMETER`), not two fields of one event |
| Since last Action | `USER_STATE` | `type`: `TIME_PASSED` (ms since the user arrived at the step), `AFTER_X_CALENDAR_DAYS` (day N **or later**), `ON_THE_DAY` (**exactly** day N) - UTC calendar days, the arrival day is day 0, checked when an event comes in. "On day 3" / "exactly 3 days later" is `ON_THE_DAY` 3; "after 3 days" / "from day 3" is `AFTER_X_CALENDAR_DAYS` 3 |
| Didn't happen | build with design `otherwise` (`afterMs`); a hand-written `USER_STATE AFTER_PERIOD` guard is refused by design - keep the one design made and only add its onward link (graph-update.md) |
| Set Count | on the condition **group**: `counter: N` (omitted = once) |

**`evaluationArgument` is a plain value for one value** (`5`, `"gold"`), never `{from: 5}`: Kinoa refuses the object. Only `BETWEEN` takes `{from, to}`. On a step change, a stored condition holding `{from: X}` is rewritten as the plain `X` in the same call, or Kinoa refuses the whole update.

**Never check a value the step's own event has just changed.** A condition is checked when its event arrives,
after that event updated the user: `session_start` sets Last Login Time to now, a purchase raises the purchase count
and LTV, `level_up` raises the level. So a step on `session_start` never checks "inactive 7+ days" through Last Login
Time or an audience built on it (the user is no longer inactive at that moment, the condition always fails and nobody
gets the reward). Check the value from before the event instead: a **Previous Login Time** user field (the login
before this session; read `kinoa_userfield_list` and the audience's rules with `kinoa_audience_get`) as `USER_FIELD`,
its `path`, `eventFieldType: "DATE"`, `modifier: "days_past"`, `GREATER_THAN` (or `GREATER_THAN_OR_EQUALS`) 7. The same
audience still targets the push that brings them back, where it is right. The flow's own Segmentation is checked at
entry too: a win-back flow entered on `session_start` is not targeted to that audience either (All players, or an
audience not built on the reset field). No "previous" field: say so in the plan and ask. The plan says it in one
line (`Step 1 checks Previous Login Time 7+ days ago - session_start resets Last Login Time, so the Win-back audience
would always fail there`).

A refusal's hint lists the operators a field type allows: follow it, never guess another.

## Actions (`action_groups[].actions[]`, `type` + `fieldValues`)

| Dashboard | type | fieldValues |
|---|---|---|
| Send In-App | `IN_APP` | `inAppMessageId`; `placeholders` - one per placeholder the in-app leaves to the flow (`configuration_type` flow in `kinoa_inapp_get`), every one filled; mark them flow first with `kinoa_inapp_placeholders_update` (inapp-create `references/buttons-rewards.md`) |
| Send In-App Group | `IN_APPS_GROUP` | `inApps`: up to **4** `{inAppMessageId, actionType SHOW/REMOVE, order, placeholders}` |
| Remove In-App | `REMOVE_IN_APP` | `inAppMessageId` |
| Mobile Push | `MOBILE_PUSH` | `id` = the push campaign (type FLOW_TRIGGERED) |
| Generate Flow Event | `GENERATE_FLOW_EVENT` | `eventName` |
| Webhook | `WEBHOOK` | `webhookId` (always send it), `placeholderValues` for each of the webhook's placeholders |
| User List | `USER_LIST` | `userListId`, `actionType` ADD / REMOVE |
| Update Global Parameters | `GLOBAL_PARAM_CHANGE` | `paramName` (declared in `global_params`), `operation`: **by a number** `INCREMENT` / `DECREMENT` with `value`, `SET` with `value`; **by an event parameter** `INCREASE` / `DECREASE` with `fieldPath` = `extra.<event parameter>` (the dashboard saves `extra.value_economy`, with the `extra.` prefix; its "Increase / Decrease by event parameter"); `SET_EVENT_VALUE` needs `fieldPath`; `SET_STATE_VALUE` needs a user field in `fieldPath`. **Never `INCREMENT` / `DECREMENT` with a `fieldPath`**, although the tool text allows it: the dashboard then shows "Decrease by undefined" and the amount is lost. "Balance = previous balance minus the spend" = `SET_EVENT_VALUE` of the previous balance, then `DECREASE` by the spend parameter |
| No Action | `NO_ACTION` | - |

Never add `EMAIL` (not implemented). `EMPTY` is only for a draft. Never add `PO` (payment offer): Kinoa no longer takes
it - a payment offer is a flow in-app sent with `IN_APP`.

**Delayed action:** `postponedIntervalSecSourceType: "PREDEFINED_VALUE"` and `postponedIntervalSecSourceValue` in
**seconds** (or `GLOBAL_PARAMETER` / `EVENT_PARAMETER` with its name); `postponedCumulativeStrategy` ONLY_FIRST /
ONLY_LAST / ALL ("Send All" is the default). Omit both delay fields for an immediate action.

**Probability:** on each action **group** of a condition: `probability` as a fraction (0.2, 0.3, 0.5), sum 0.99-1.00;
a 50% "nothing" group is an action group with `NO_ACTION`. One action group alone: omit `probability`.
