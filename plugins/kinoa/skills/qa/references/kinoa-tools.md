# QA - Kinoa tools

Use the project ID from Maestro's `Project:` line (`game_id` and `project_id` are the same ID). Read this before your
first Kinoa call.

## Reads (any time, no approval)

| Question | Tool and what matters |
|---|---|
| Find an in-app by name | `kinoa_inapp_list` has **no name search**: page through it (`page_size` 100) and match names yourself, ignoring case. Narrow with `states` (for a test: `in_review`, then the others). More than 5 pages: ask for the in-app's ID. Trust each item's `state`. |
| Read an in-app | `kinoa_inapp_get`: `state`, `availableActions` (`send_test_message` = a test send is possible), `triggerKind` (`event`, `flow`, `push`, `manual` = external link), `triggers` (`is_initial` true = Initial, false = Reminder), `capping`, `segmentsGroups`, `lobbyIcon`, `view` (buttons, CTA), `placeholders`, `storeInInbox`, `defaultLanguage`. |
| Placeholders, languages | `kinoa_inapp_placeholders_get` (the Default row); `kinoa_inapp_translations_get` (`languages`). |
| What the app receives | `kinoa_inapp_client_dto`. |
| Check Availability | `kinoa_inapp_check_player` (`in_app_id`, `player_id`): `suitable` and `message` (for example "Capping is not suitable"). "Suitable" is not proof of delivery. Not for a draft. 10 calls a minute. |
| Find a flow | `kinoa_flow_list` with `keyword` (and `statuses`). |
| Read a flow | `kinoa_flow_get` with `response_format: "detailed"`: steps, event groups, conditions, actions, exit rules, limits, segments. |
| A user's place in a flow | `kinoa_flow_user` (`flow_id`, `user_id`): current step, test-user flag, the moves offered. Not a history. |
| Find a push | `kinoa_push_list` with `search` (`%` and `_` are wildcards: compare the name yourself). |
| Read a push | `kinoa_push_get`: `status`, `type`, `configs` (texts per language, `clickAction`), `audienceIds`, `schedule`, limits. |
| Feature configurations | `kinoa_feature_config_list`: no ID = all configurations of the app; `config_id` = one in detail (`columns`, `filters`, `rows`, `testPlayers`, `segments`, `isDefault`). Use `response_format: "detailed"` for all rows. |
| Configuration JSON for a user | `kinoa_feature_config_check_player`: the rows whose filters match the user. It does **not** apply targeting, test players, status, priority or the default: it does not say what the app really gets. 10 calls a minute. |
| A user | `kinoa_user_search` with **`tester_filter: "all"`** always - the default (`real`) hides testers, so a test user looks "not found". Then `kinoa_user_summary`: `flags.isTester`, `flags.isDebug`, devices (push token), user fields. |
| History | `kinoa_user_history` (`user_id`, `hours_back`, `in_app_id`): only tester and debug users have history; a regular user's is empty - that is not evidence. Read every page. |
| Inbox | `kinoa_user_inbox` (items with `uuid`), `kinoa_user_inbox_get` (one copy). |
| Audiences | `kinoa_audience_list` (`search: "All testers"` finds the built-in All testers audience: `is_tester == true`), `kinoa_audience_get` (rules), `kinoa_audience_check_user` (does the user match). |
| Event and field names | `kinoa_event_list`, `kinoa_userfield_list`. |

## Events in history

| Event | Type | Means |
|---|---|---|
| the trigger event (for example `shop_open`) | user | the app sent it |
| `in_app_send` | debug | Kinoa sent the in-app to the user |
| `in_app_received` | debug | the app reports it received the in-app (sent by the app) |
| `in_app_impression`, `in_app_click`, `in_app_close` | predefined | the app showed it, the user tapped, the user closed it |

No push event is in user history: Kinoa history cannot show whether a push was sent.

## Test actions (only on the test user, only after a yes)

Each is called first without `confirm_token` (Kinoa's preview), then with it. One confirm = one action.

| Action | Tool | Warn |
|---|---|---|
| In-app test send | `kinoa_inapp_test_send` (`in_app_id`, `player_ids: ["<test user>"]`) | a real delivery; not for a draft; skips trigger, audience, schedule, capping, cooldown and eligibility; an inbox in-app **replaces** the user's inbox copy; Kinoa may say "sent" when nothing shows (an inbox copy that stays, a bad placeholder) |
| Push test send | `kinoa_push_test_send` (`campaign_id`, `player_id`) | a real push; not for DRAFT, PAUSED, COMPLETING, DEPRECATED; it obeys the push's caps and cooldown and **counts toward the user's push limits**; a blocked send still reports success; 10 a minute |
| Flow test user | `kinoa_flow_test_user` (`op` add or remove) | adding puts the user at step 1 (also when already in the flow); only in review, scheduled or active |
| Move in a flow | `kinoa_flow_user_op` with one move from `kinoa_flow_user` | ⚠️ skips the actions of skipped steps; cannot be undone |
| Configuration test player | `kinoa_feature_config_test_player` (`op` add or remove) | adding takes the user off any other configuration of the same setting version |
| Delete the tested copy | `kinoa_user_inbox_delete` (`user_id`, `inbox_uuids` = only the tested item's copy) | ⚠️ cannot be restored |

**Missing tool:** the in-app test player (Test Functionality, Ignore Segments and Capping, remove) has no Kinoa MCP
tool: it is a dashboard step (`inapp.md`). Never call `kinoa_user_inbox_clear`.
