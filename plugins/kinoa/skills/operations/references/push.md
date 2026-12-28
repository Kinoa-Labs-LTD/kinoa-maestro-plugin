# Push campaigns

Source: Kinoa MCP tool descriptions (snapshot operations-inapp-push-flow, 2026-12-03). A new push is built by the
push create skill (SKILL.md section 2); this file covers everything else.

## Find and read

- `kinoa_push_list` (`game_id`, `search`, `status`, `type`, `audience_ids`, `page`, `page_size`): `search` is a
  substring with `%` and `_` as wildcards, and also matches an exact id. Check the exact name yourself. DELETED
  and COMPLETED pushes are hidden unless you pass `status`.
- `kinoa_push_get` (`game_id`, `campaign_id`): the per-platform `configs` (per language), targeting, schedule,
  caps, type, status.
- Statuses: `DRAFT`, `IN_REVIEW`, `SCHEDULED`, `ACTIVE`, `PAUSED`, `COMPLETING`, `COMPLETED`, `DELETED`,
  `DEPRECATED`. Live: `SCHEDULED`, `ACTIVE`, `PAUSED`.

## Change

- `kinoa_push_update` (`game_id`, `campaign_id`, plus the fields): `configs`, `audience_ids`, `user_list_ids`,
  `audience_filter`, `extras`, `ab_tests`, `triggers`, `conversion_events` and `schedule` are **replaced whole**.
  Always read the push first and send the whole object back with your change: both platforms, every language,
  the placeholder `fields`, the click action and each language's media. Leaving `fields` out loses the push's
  placeholders.
- Kinoa refuses some stored values on write (a PROXIED config, `bannerImage`, MILLISECOND / CRON / CALENDAR_DAY
  recurrence). If the push has one, the preview says it will be dropped - never drop it silently.
- Dates are ISO-8601 with an offset (an epoch number is refused). A push update is last-write-wins: the re-read
  before the confirm (SKILL.md section 7) matters.
- Saving a live push, or scheduling it, is refused while an in-app it opens is not active or scheduled.
- Translations: only after a yes to Localization's save question - `translation-save.md`.

## Deploy

`kinoa_push_status` `target`: `IN_REVIEW` (from DRAFT), `SCHEDULED` (from IN_REVIEW or PAUSED; this is also
"resume"), `PAUSED` (from SCHEDULED or ACTIVE), `IN_REVIEW` from DELETED (restore). `ACTIVE` is never a target;
an event-triggered push asked to SCHEDULED becomes ACTIVE. Read the returned status and report it. An
event-triggered push without triggers cannot go to review.

## Clone and repeat

`kinoa_push_clone`: the copy is DRAFT only when the source is DRAFT; otherwise it is **IN_REVIEW**, and deleting it
then erases it. So a clone of a non-draft push always gets a preview that says the copy will be IN_REVIEW and that
deleting it would erase it. New dates need `kinoa_push_update` with the whole `schedule`.

## Delete

`kinoa_push_delete` (or `kinoa_push_status` DELETED): a push **in review is erased** for good with its analytics
(**irreversible**); another push is soft-deleted and can be restored to IN_REVIEW. The preview says which. Refused
for DELETED, DEPRECATED and COMPLETING; a COMPLETED push allows only DELETED.

## Copy to another app

`kinoa_push_export` (`target_game_id`): dependencies that exist in the target are reused, resolvable conflicts are
merged, an unresolvable conflict refuses the export. There is **no replace mode**. Name the target app in the
preview.

## Not yours

Test sends are QA's (`kinoa_push_test_send` is never yours). Push A/B test setup is `ab-test.md`.

## What uses it

Kinoa has no check for pushes. A flow that sends the push can only be found by reading flows: say that what uses
the push was not checked.

## Names and limits

Name up to 128 characters, unique in the app, no emoji in the name or the description. Title at most 65 and text at
most 110 on both platforms (Android allows 240; Maestro keeps 110), counted without `${...}` in UTF-16 units: an
edit is checked like a create. Targeting: audiences (OR), or one user list, or one PUSH A/B test - never mixed; a
user list never with the user's local time. Pointing a push's tap to an in-app (`clickAction` TRIGGER_IN_APP): the
in-app is push-triggered and at least in review (active or scheduled before the push is scheduled).
