# The six delivery steps

Check them in this order. For each step: what to read, what blocks delivery, and what is not a fault. Write down
what each check showed - it becomes the Evidence of the result.

## Contents

- Before step 1: the incident window
- Step 1 - schedule
- Step 2 - segmentation
- Step 3 - trigger
- Step 4 - content
- Step 5 - delivery
- Step 6 - rendering
- Trigger kinds that change the steps
- Nobody got it (no single player)
- Wrong language
- A test in-app did not arrive

## Before step 1: the incident window

- Name the window in UTC. No time given: the last 7 days (a post-mortem).
- Window fully inside the last 24 hours: today's checks count as evidence, and you may stop at a blocking step.
- Older: today's checks are weak evidence. Use the player's events from the window (history for a tester or debug
  player up to 30 days back; raw data for a regular player or an older window).

## Step 1 - schedule

- **Non-recurring** (`recurring` false): compare the incident time with `startTime` and `endTime` yourself. Before
  the start or after the end -> the in-app was not running. Do this also when the eligibility check says "suitable".
- **Recurring**: `endTime` is the end of the first window only, so never say "it had ended" from it. For now, trust
  "Scheduler is not suitable". For a past incident, the window then cannot be read (Kinoa MCP does not show it):
  judge from events, and escalate if it stays unclear.
- **Paused, scheduled or completed**: new triggers deliver nothing. But copies already in the inbox can still get
  reminders - that is not a fault.
- **Paused with "Pause also in InBox"** (`isInboxPaused` true): the inbox copy is hidden, triggers deliver nothing
  and reminders stop. Resume brings back the same copy without a new trigger.
- **Deleted**: never delivered again. Without "also from InBox" a copy may stay in the inbox (check it); with it the
  copy is removed. Kinoa MCP does not store which one was chosen: the inbox tells you.

## Step 2 - segmentation

- Read `segmentsGroups` (audiences), `abTests` and any user list the in-app uses.
- `kinoa_audience_check_user` says whether the player is in an audience now. "Segments is not suitable" plus a
  negative audience check is the evidence for step 2.
- `kinoa_audience_get` shows the rules. A filter on a **user field that is not published** (`kinoa_userfield_list`
  status `not_implemented`, or `deleted`) never matches: name that field as the cause.
- A/B test: `kinoa_abtest_check_user` (IN_TEST with the group, NOT_IN_TEST, EXCLUDED, or NOT_FOUND when Kinoa
  does not know the player in this test).
- Segments are live. For an incident older than 24 hours, use the player's state then (`level` and other values in
  the events of the window), not only today's check.
- Flow in-apps skip segmentation: the flow decides who gets them.
- Push, email and offline in-apps: the eligibility check does not look at their segments, and how delivery treats
  them is not confirmed. If the in-app has audiences, check them with `kinoa_audience_check_user` and report the
  result as evidence, not as a proven cause. If you cannot check, list segmentation under the could-not-check label.

## Step 3 - trigger

- **Event in-apps**: read the trigger events in `triggers[]` and their `rules`. Check yourself that the player sent
  the event in the window (`kinoa_user_history` with `types`, without `in_app_id`) and that the event is published
  (`kinoa_event_list`). The backend accepts any event name, so a name no event has never fires. The eligibility check
  does not look at triggers at all.
- **"Initial Only"** (`initial_only`): a repeated trigger sends nothing.
- **Reminder events** fire only for a player who already holds an inbox copy.
- **External Link** (`triggerKind` `manual`): the in-app exists only after the game calls "generate" when the player
  opens the link - look for `in_app_generated` (source external_link). None: the in-app was never created for this
  player. Before it, reminder events do nothing; capping can block a second generate.
- **Push** (`push`): the in-app is created only when the player opens the push. Judge only from push send and push
  click (raw data `push_sent` / `push_click`; the push from `pushIds` and `kinoa_push_get`). Unclear: escalate.
- **Email** (`email`): Kinoa MCP does not describe this kind. Say so and escalate.
- **A kind that is empty or not in the table at the end of this file**: you cannot read how the in-app is
  triggered. Say so and escalate.
- **Offline** (`offline_event`): served only by the Offline SDK. Do not call the eligibility check (it always says "In
  App was not found"); judge from events.

## Step 4 - content

- **Placeholders**: when the in-app uses placeholders, `kinoa_inapp_placeholders_get`. No row matches the player
  (the `filters`, for example country) and there is no Default row (`defaults` empty; not for a Flow in-app - its placeholders are Flow, filled by the flow) -> the in-app is not sent. The
  eligibility check reports it as "Placeholders configuration is not suitable".
- **Feature configuration**: check it only when the content comes from one and all earlier steps passed, or when the
  request mentions wrong feature-setting data. Say only which configuration the content came from; why the player got
  that configuration is another QA scenario ("which feature configuration a player gets, and why").

## Step 5 - delivery

- `in_app_send` for this player and in-app **in the incident window** -> Kinoa delivered it. Go to step 6. A send
  before the window is an earlier delivery, not this one - it often explains why capping blocked the later attempt.
- **Capping and eligibility** block delivery and also reminders: a limit per period, a cooldown, Eligibility per
  Timer and Max Eligibility. Evidence: "Capping is not suitable" and the earlier `in_app_send` in the same period, or
  `in_app_use` with the uses left. Max Eligibility counts per player across copies and resets only when a new
  recurrence starts.
- **Sticky** is `isSticky` in `kinoa_inapp_get`. On: a new trigger only reminds about the copy the player holds
  (`reminder_in_app`, or the copy's `command.action` `in_app_reminder`); off: a new copy replaces it
  (`inbox_message_replace`, `command.action` `in_app_replaced`). **Placement ID** is not shown: judge it from the
  copy's `placement.id`; if the cause depends on it and that does not show it, escalate.
- **A copy that was removed**: name what removed it, from its event - client delete by uuid
  (`in_app_inbox_instance_deleted`), inbox clear (`in_app_inbox_cleared`), eligibility used up (`in_app_use` = 0 and
  the copy is gone), replacement by another in-app at the same Placement ID (`inbox_message_replace`, and the new
  copy's `in_app_send` with `command.replaced_uuid`), or pause or delete with the inbox option. Use the extra history
  call from `kinoa-tools.md` to find these events.
- **Offline delivery**: `is_triggered_offline` true on the delivered copy is the evidence for "Support offline mode".

## Step 6 - rendering

Showing the in-app is the game's job. When Kinoa delivered it, say so, and tell the operator to contact the game
developers or KINOA with the summary. A wrong language has its own checks first: see "Wrong language" below.

## Trigger kinds that change the steps

| `triggerKind` | Step 2 | Step 3 | Eligibility check |
|---|---|---|---|
| `event` | yes | trigger events + rules | full |
| `manual` (External Link) | yes | `in_app_generated` | yes |
| `flow` | skipped (the flow targets) | hand-off to the flow role, unless it came from there | general capping only |
| `push` | check the audiences yourself | push send / click | no segments |
| `email` | check the audiences yourself | escalate | no segments |
| `offline_event` | check the audiences yourself | events only | never call it |

## Nobody got it (no single player)

The operator says nobody, or many players, did not get the in-app. The causes are often the same as for one player
(a wrong or empty audience, a trigger that never fires), but you check the in-app, not a player. No player tools
and no eligibility check here (they need a player).

1. **Schedule**: `state`, the dates against the window, a pause (step 1 above).
2. **Segmentation**: for each audience of the in-app, `kinoa_audience_get`: `usersCount` 0 means the audience is
   empty (the number is cached and may lag); read the rules for a filter on an unpublished user field
   (`kinoa_userfield_list`), which matches nobody.
3. **Trigger**: is each trigger event published (`status` active) and does the game still send it
   (`activityStatus`)? (`kinoa_event_list`)
4. **Delivery**: count the `in_app_send` events of this in-app in the window in raw data - one SELECT on the
   `events` view by `in_app_message_id` and the time window, with the number of sends and of different players
   (`kinoa-tools.md`, Raw data).
   - **No sends at all**: the cause is in points 1-3; name it with the evidence. If nothing there explains it, say
     so and escalate.
   - **There are sends**: Kinoa delivered the in-app to that many players in the window, so "nobody" is not what
     the data shows. Say so, and ask for the ID of one player who did not get it (end the result with this
     question); with a player you run the normal six steps.

## Wrong language

The player got the in-app, but not in their language. Localized texts follow the player's language at the moment
the copy is built, so check in this order:

1. **The player's language now**: `kinoa_user_summary` -> `identity.languageCode`.
2. **The in-app's localizations**: `kinoa_inapp_translations_get` -> `translations.languages` and the texts per
   field; the in-app's `defaultLanguage` is in `kinoa_inapp_get`. No texts for the player's language (or only some
   fields) -> that is the cause: the in-app has no localization for this language. Next step: "To add the
   translation, ask Localization; to put it into the in-app, ask Operations."
3. **The localization exists**: find when the copy was delivered (`in_app_send`, the copy's `sent_time`), then read
   the player's `session_start` events around that time in raw data (`kinoa-tools.md`, Raw data: the view's column
   list shows where the language is - a language column or a value in `extra`). The language was different when
   the copy was built and changed later -> that is the cause: the copy keeps the language it was built with.
   If the view does not show the language, say so under the could-not-check label.
4. **The language matched at delivery too**: Kinoa built the copy in the right language as far as the data shows;
   showing it is the game's job. Escalate with the summary.

Other content questions (wrong text, wrong layout) are not judged by this role: say they belong to QA.

## A test in-app did not arrive

Two different cases; the operator's words tell which one. If they do not, ask once: "1. You used Send test for this
in-app  2. The player is a test player of the in-app and triggered it".

1. **A test send** ("I sent a test in-app", "Send test"): it shows how the in-app looks; it is not the real
   trigger logic. A test send is a real delivery that skips the in-app's schedule, segmentation and triggers, so
   never name step 1, 2 or 3 as the cause. Check delivery only: `in_app_send` for this player and in-app around
   the time of the test, and the inbox copy (`kinoa_user_inbox`, `kinoa_user_inbox_get`).
   - There is a send: Kinoa delivered the test copy; showing it is the game's job (step 6).
   - There is no send: Kinoa has no delivery for this player - the test send did not reach this player ID (check
     the ID that was used) or did not go through. Next step: "To send the test again, ask QA (test send)."
2. **A test player triggered it** ("I added the player as a tester and triggered the in-app"): investigate it like
   any live in-app - the six steps above, in order. For an In Review in-app the operator's word that the player is
   a test player is taken as given (Kinoa MCP does not show the list): say so under the could-not-check label. For
   an In Review in-app and its test player the eligibility check skips segments, schedule and capping and looks
   only at placeholders, so check the trigger and the delivery yourself.

## In-app not shown in a QA test

QA called you inside a test (SKILL.md section 1). Decide by the test user's history:

- the trigger event is not in history: the app did not send it - client app (App Dev);
- the trigger is there, no `in_app_send`: run Check Availability, count eligibility uses, check Initial vs Reminder
  trigger and the placeholder Default row. One explains it: configuration (or expected, when a limit is reached).
  None does: Kinoa (Kinoa Dev, with these findings);
- `in_app_send` without `in_app_received`: client app (App Dev) - "in_app_send at <time> without in_app_received";
- `in_app_send` and `in_app_received`: client app (App Dev), with `in_app_impression`, `in_app_click` and
  `in_app_close` as evidence of how far the app got.

A test send skips trigger, audience, schedule and capping: check delivery only (section "A test in-app did not
arrive").
