# Kinoa tools for Check In-App

Tool names may carry a server prefix in your client (for example `mcp__..._kinoa_inapp_get`). `project_id` and
`game_id` are both the ID of the selected project.

## Contents

- Read tools you may call
- Fields to read
- Event names
- Eligibility check messages
- Raw data
- Errors
- Tools you never call

## Read tools you may call

| Question | Tool | Parameters that matter |
|---|---|---|
| Which project (direct call only) | `kinoa_projects_list` | - |
| Current time (call once at the start) | `kinoa_system_ping` | `serverTime` is now, UTC |
| Find the player | `kinoa_user_search` | `query` = ID or name, **`tester_filter: "all"`** (the default `real` hides testers) |
| Player's flags, fields, lists, A/B groups now | `kinoa_user_summary` | `user_id` (10 calls/min) |
| Player's events | `kinoa_user_history` | `user_id`, `hours_back` (1-720, default 168), `in_app_id` (the in-app ID, not a copy uuid), `types` (event names) |
| Player's inbox copies | `kinoa_user_inbox` | `user_id`, `status` (`all`) |
| One copy in detail | `kinoa_user_inbox_get` | `user_id`, `inbox_uuid` |
| List in-apps (no name search) | `kinoa_inapp_list` | `game_id`, `page`, `page_size` (max 100); deleted ones are included |
| One in-app | `kinoa_inapp_get` | `game_id`, `in_app_id` |
| Eligibility check now | `kinoa_inapp_check_player` | `game_id`, `in_app_id`, `player_id` (10 calls/min); only when the in-app's `availableActions` has `check_player_suitable` |
| Payload the game gets | `kinoa_inapp_client_dto` | not for draft or deleted |
| Placeholder rows and Default row | `kinoa_inapp_placeholders_get` | `game_id`, `in_app_id` |
| The in-app's localizations (wrong-language questions) | `kinoa_inapp_translations_get` | `game_id`, `in_app_id`; returns `translations.languages` and the texts per field and language |
| Audience rules / is the player in it | `kinoa_audience_get`, `kinoa_audience_check_user` | `audience_id`, `user_id` (check: 10 calls/min) |
| User list membership | `kinoa_user_list_check_player` | `user_list_id`, `player_id` |
| A/B test group | `kinoa_abtest_check_user` | `ab_test_id`, `user_id` (10 calls/min) |
| Flow (only to confirm the flow that sends the in-app) | `kinoa_flow_get` | `flow_id` |
| Push linked to the in-app | `kinoa_push_get`, `kinoa_push_list` | `campaign_id` from the in-app's `pushIds`; `kinoa_push_list` (`search`) only when the operator names the push |
| Feature configuration | `kinoa_feature_config_check_player`, `kinoa_feature_config_list` | only when `steps.md` step 4 says so (10 calls/min) |
| Is an event or user field published | `kinoa_event_list`, `kinoa_userfield_list` | `search`; hidden items only with `hidden: true` |
| Raw data | `kinoa_analytics_raw_data_tables_get`, `kinoa_analytics_query` | `project_id`, `sql` (one read-only SELECT) |

## Fields to read

**In-app** (`kinoa_inapp_get` -> `inApp`):

- `state`: draft, in_review, scheduled, active, paused, completed, deleted.
- `version`: 3 = mission in-app.
- `triggerKind`: `event`, `manual` (External Link), `flow` (with `flowId`), `push` (with `pushIds`),
  `offline_event` (offline), `email` (not in the tool's description, but it can come back).
- `startTime`, `endTime`, `recurring`, `recurrent`. For a recurring in-app, `endTime` is only the end of the
  **first** window.
- `isInboxPaused`: true = paused with "Pause also in InBox".
- `storeInInbox`, `countdownKind` (timer, till_date, scheduler, end_of_day), `countdownTimer`.
- `lobbyIconPlacement` = the Placement ID (a new copy at the same placement replaces the old one).
- `triggers[]`: for event in-apps, each trigger event with `is_initial`, `initial_only`, `rules` and its own
  `capping`; for other kinds only the reminder events.
- `capping`: `recurrent_limit` (amount per period), `cool_down`, `eligibility_limit` (Eligibility per Timer: uses per
  player per copy), `total_eligibility` (Max Eligibility).
- `segmentsGroups` (audience IDs), `abTests`, `view` (the design: `view.features.<key>.milestones[]` with each
  milestone's `score`, or `view.features.missions`).

`kinoa_inapp_get` also shows Sticky (`isSticky`) and the in-app's order (`order`).

Not shown by Kinoa MCP: the in-app's test players, the next recurrence window, "Support offline
mode", "Delete also from InBox", the milestone setup (progression and reset events, score amount, filters), reminder
trigger capping. Judge them from their effects or escalate.

**Inbox copy** (`kinoa_user_inbox_get` -> `message`, snake_case):

- `uuid` (the copy), `message_id` (the in-app), `sent_time` (epoch seconds).
- `countdown_timer.end_timestamp`, `extra_life_time`.
- `is_triggered_offline`: true = delivered from an offline event ("Support offline mode").
- `placement.id`, `command.action` (`in_app_reminder`, `in_app_replaced` with `replaced_uuid`, ...).
- `capping.eligibility_limit.actual` = uses left (`original` = at the start).
- Milestones: `data.feature.type` (`milestones` or `missions`), `data.feature.progress`, `data.feature.steps[i]`
  with `status` (closed, reached, collected) and `score`.

`kinoa_user_inbox` lists the copies only (no progress, placement or flags): open a copy with `kinoa_user_inbox_get`.

## Event names

History groups events into sessions; each event has `name`, `timeMs`, `inAppMessageId` and its parameters in `extra`.

| Event | Means | Parameters (`extra`) |
|---|---|---|
| `in_app_send` | Kinoa delivered a copy | `in_app_uuid`, `command` (`in_app_replaced` + `replaced_uuid` when it replaced a copy) |
| `reminder_in_app` | a reminder for an existing copy | `in_app_uuid` |
| `inbox_message_replace` | a copy was replaced (carries the OLD in-app's ID) | `message_id` = old copy |
| `in_app_inbox_instance_deleted` | the client deleted a copy by uuid | `uuid` |
| `in_app_inbox_cleared`, `inbox_messages_remove` | inbox cleared / copies removed | IDs inside a list |
| `in_app_instance_update`, `in_app_instance_update_by_client` | a copy was updated (can lower eligibility) | |
| `in_app_generated` | an External Link in-app was created on the game's call | `in_app_creation_source` = external_link |
| `in_app_use` | one eligibility use spent | `actual_eligibility` = uses left |
| `progress_milestones` | milestone progress added | `progression_score`, `progression_increment`, `trigger_event` |
| `reach_milestone` | a milestone was reached | `milestone_index` (starts at 0: index 2 = milestone 3) |
| `collect_milestones` | a collect request | `collected[]`, `not_collected[]` (indexes) |
| `reset_milestones` | progress set to 0 | `reason` (for example `reset_by_eligibility`) |
| `in_app_received` | the app reports it received the copy (a debug event the app sends) | |
| `in_app_click`, `in_app_close`, `in_app_impression` | sent by the game client | |

There are no events called `in_app_reminder` or `in_app_replaced`: those are commands on a copy.

The `in_app_id` filter does not find `in_app_inbox_cleared`, `inbox_messages_remove` and the client delete, and a
replace shows under the old in-app's ID. When the copy is missing or replaced, make one more history call **without**
`in_app_id`, with `types` = `in_app_send`, `inbox_message_replace`, `inbox_messages_remove`, `in_app_inbox_cleared`,
`in_app_inbox_instance_deleted`, `in_app_instance_update_by_client`, and match the copy's uuid yourself.

`hours_back` always ends now: to cover an incident window, go back far enough and keep only the events in the window.

## Eligibility check messages

`kinoa_inapp_check_player` returns `suitable` and one `message`, from the first check that fails, in this order:

1. "Player was not found"
2. "In App was not found" - also always for an offline in-app (`offline_event`)
3. "Segments is not suitable" - checked only for `event` and `manual` in-apps
4. "Scheduler is not suitable" - recurring windows and the in-app's time state
5. "Capping is not suitable" - general capping; per-trigger capping only for `event` in-apps
6. "Placeholders configuration is not suitable"
7. otherwise "Player is suitable"

A "no verdict" from the backend also comes back as `suitable: false`. The check does **not** look at trigger events
and their rules, Sticky, Placement ID or feature configuration, and it shows only the state **now**.

## Raw data

For a regular player (Kinoa keeps user history only for tester and debug players), an incident older than 30 days,
or when history lacks an expected event.
The ready analytics datasets hold no single player's events, so this role reads the raw `events` view directly:

1. `kinoa_analytics_raw_data_tables_get` - find the `events` view and its columns (`event_time`, `player_id`,
   `event_name`, `in_app_message_id`, `extra.names`, `extra.values`, ...). Push sends and clicks are in the
   `push_sent` and `push_click` views.
2. `kinoa_analytics_query` - one SELECT on that view, filtered by `player_id`, the time window and the in-app ID or
   event names. The result says whether it is complete.

## Errors

| Error | Meaning |
|---|---|
| `VALIDATION_FAILED` with rule `user_not_found`, `not_found`, `inbox_message_not_found`, `audience_not_found` | that object does not exist (there is no NOT_FOUND code) |
| `RATE_LIMITED` ("limited to N call(s) per PT1M") | wait: do other checks, then retry (SKILL.md section 8) |
| `PERMISSION_DENIED` | "Your Kinoa role can't do this; ask the Kinoa team." |
| `TOOL_EXECUTION_FAILED` | a Kinoa service failed; nothing changed; list the check under "Could not check" |

## Tools you never call

Any Kinoa tool that is not in the table "Read tools you may call" is not yours, whatever its name. The ones
below send, change or delete; some are irreversible or a real delivery to a player.

- In-apps: `kinoa_inapp_test_send`, `kinoa_inapp_status`, `kinoa_inapp_update`, `kinoa_inapp_delete`,
  `kinoa_inapp_clone`, `kinoa_inapp_create`, `kinoa_inapp_abtest_change`, `kinoa_inapp_placeholders_update`,
  `kinoa_inapp_translations_update`, `kinoa_inapp_segmentation_update`, `kinoa_inapp_feature_config_update`,
  `kinoa_inapp_config_import`, `kinoa_inapp_config_export`.
- Players and inbox: `kinoa_user_inbox_update`, `kinoa_user_inbox_delete`, `kinoa_user_inbox_clear`,
  `kinoa_user_delete`, `kinoa_user_list_players_add`, `kinoa_user_list_players_remove`.
- Flows, A/B tests, pushes, feature configs: `kinoa_flow_user_op`, `kinoa_flow_test_user`, `kinoa_abtest_user`,
  `kinoa_push_test_send`, `kinoa_feature_config_test_player`, and every `*_create`, `*_update`, `*_status`,
  `*_delete` tool.
