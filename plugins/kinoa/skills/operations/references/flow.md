# Flows

Source: Kinoa MCP tool descriptions (snapshot operations-inapp-push-flow, 2026-12-03). A new flow and any change to
a flow's steps are the flow create skill's work (SKILL.md section 2). Dashboard words: `flows.md`. Showing, building
or checking a flow: your result includes the flow as plain text - numbered steps, each `event -> condition ->
action` - built from `kinoa_flow_get` (detailed) with the words of `flows.md` and the layout of `visuals.md`.

## Find and read

- `kinoa_flow_list` (`project_id`, `keyword`, `statuses`, `include_deleted`, `include_in_apps`): `keyword` matches
  a name substring (ignoring case) or an exact id; `%` and `_` are wildcards. **Names may repeat**: list the
  candidates with their numbers. Completed and deleted flows are left out unless asked.
- `kinoa_flow_get` with `response_format: "detailed"` for the graph and the settings.
- Statuses: `draft`, `in_review`, `scheduled`, `active`, `paused`, `completed`, `deleted`. Live: `scheduled`,
  `active`, `paused`.

## Edits that keep the steps

A new flow and any step change are the flow create skill's (`../flow-create/SKILL.md`, read from SKILL.md §2).
Settings alone stay here: schedule, cooldown, limits, flow duration, exit rules, Segmentation and a global
parameter's start value. Adding or changing an "Update Global Parameters" action is a step change.

`kinoa_flow_update`: fields you leave out keep their values. To keep the steps, send **none** of `steps`,
`event_groups`, `condition_groups`, `action_groups`, `links` - any of them is a step change and belongs to the
flow create skill. Allowed here: `name`, `description` (at most 200 characters), `schedule` (Unix
**milliseconds**), `cooldown`, `flow_duration`, `flow_duration_type`, `exit_rules`, `global_params`, `segments`,
`audience_filter`, `exclusion_flow_ids`, `ab_tests`, `tag_id`. Each settings object you send replaces that whole
object: read it first and send it back complete. Which fields a live flow accepts depends on its status; a refusal
is reported, never worked around.

**An exit at a date and time is an exit rule** ("add an exit rule: all users leave on 31 December 2027 at 00:00,
whatever step"). Kinoa's exit rules are events with conditions, so the time is a condition on the event:
`exit_rules` with the event `session_start` and its condition `time_ms` `GREATER_THAN_OR_EQUALS` that moment in Unix
milliseconds (UTC) - users leave on their first session at or after it. Exactly this shape (the tool's; the read-back
may show it as `events` / `filters`, which is not what you send):
`{"rules": [{"eventName": "session_start", "order": 0, "parameters": [{"evaluationData": {"fieldPath": "time_ms", "fieldType": "NUMBER", "evaluationType": "GREATER_THAN_OR_EQUALS", "evaluationArgumentSourceType": "PREDEFINED_VALUE", "evaluationArgument": <ms>}}]}]}`. Send the whole `exit_rules` object (read it
first; keep the rules already there). The preview row is `Exit rules | <before> | session_start, time_ms >= <date time
UTC>`. Never say exit rules cannot use a time, and never move the schedule's end instead: the end date only stops new
entries, users already in a step stay (flow-create's canvas.md). Change the end date as well only when the operator
asks. A flow needs at least 2 steps for exit rules.

Segmentation: `segments` (include or exclude, OR between them) and `segment_groups` (AND / AND NOT groups: "A but
not B" is one group with A included and B excluded). Groups and segments share one cap of 5. `kinoa_flow_get` returns
`segments` and `segmentGroups`; on `kinoa_flow_update` each replaces only its own part, so send only the one that
changes (the whole new list of it). A/B tests
(`ab_tests`) replace audiences: send `segments: []` and `segment_groups: []` with them. An exclusion flow
(`exclusion_flow_ids`) must be active, scheduled or in review. A range in `audience_filter` is one `between` rule
with `{from, to}`.

## Deploy

`kinoa_flow_status` `operation`: `TO_REVIEW`, `START` (it schedules the flow; it is not active at once), `PAUSE`,
`RESUME`, `DRAIN` (stop new entries), `DELETE`. Pausing can also pause the flow's in-apps
(`attached_in_app_ids` with `remove_from_inbox`). **Pausing a flow removes its test users**: say so in the preview's "What happens". Report the returned
status.

## Clone and repeat

`kinoa_flow_clone` (`mode`, `in_apps`, `name`): the default **soft** copy drops the send-in-app actions; a **deep**
copy also copies the in-apps and needs every in-app id in `in_apps`. Use deep when the flow sends in-apps, and say
which in-apps are copied. A failed call may still leave a copy: look before you retry. New dates: `kinoa_flow_update`
on the copy. A copy's description follows SKILL.md section 8, at most 200 characters.

## Delete

- `kinoa_flow_status` `DELETE`: a draft is **erased**; another flow is kept as deleted and **cannot be restored**;
  its users' progress is lost; its in-apps are not deleted. **Irreversible.**
- `kinoa_flow_delete_hard` (`attached_in_app_ids`, `remove_from_inbox`, both required): also deletes the chosen
  in-apps, and their inbox copies when asked. **Irreversible.** Use it only when the operator asked to delete the
  in-apps too.

## What uses it

`kinoa_flow_references` finds only flows that wait for events this flow generates - not every dependency. Run it
before a pause or a delete and say what it found and that other uses were not checked.

## Users in a flow

Moving or resetting a user in a flow (`kinoa_flow_user_op`) is kept by QA, and test users of a flow are
QA's (`kinoa_flow_test_user`): neither is yours.

## Names and limits

Name up to 128 characters (names may repeat in Kinoa; avoid it). Description up to 200. At most 5 segments.
