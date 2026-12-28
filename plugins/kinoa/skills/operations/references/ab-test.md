# A/B tests

Source: Kinoa MCP tool descriptions (snapshot operations-abtest-audience-event, 2026-12-03). Analytics plans tests
and reads results; every change is yours. Putting a user into a group or taking them out (`kinoa_abtest_user`) is
QA's - never call it.

## Find and read

`kinoa_abtest_list` (`project_id`, `search` = name substring, `statuses`, `type`): COMPLETED and DELETED tests are
hidden unless you pass `statuses`. Check the exact name yourself. `kinoa_abtest_get` (`ab_test_id`): setup, groups,
goals, audiences, schedule, `connectedEntityIds`. Statuses: DRAFT, IN_REVIEW, SCHEDULED, ACTIVE, PAUSED,
COMPLETED, DELETED. Live: SCHEDULED, ACTIVE, PAUSED.

## Create and change

- `kinoa_abtest_create` (`name`, `type` GENERAL or PUSH - fixed after creation, `schedule` required, `goals`): a
  DRAFT. Groups and audiences need a second call, `kinoa_abtest_update`. Missing values (dates, groups and their
  shares, the audience) are asked, never assumed.
- `kinoa_abtest_update`: fields you leave out stay; `groups`, `goals` and `audience_ids` **replace the whole set** -
  pass each existing group's id to keep it and its users. At most 1 control group and 10 others; shares add up to
  1; at most 6 goals. COMPLETED and DELETED tests are read-only.
- `kinoa_abtest_clone` (soft or deep): a DRAFT that keeps the source schedule; push attachments are not copied. A
  failed confirm may leave the copy: look before you retry.

## Status

`kinoa_abtest_status` `operation`: from DRAFT only `TO_REVIEW` or `DELETE` (then `ACTIVATE` from review; it needs
a schedule and an audience); `PAUSE`, `RESUME`; `COMPLETE` (**irreversible**: a completed test is read-only and can
only be deleted). "Stop" without more: one preview (live) for a pause, the line `To end the test for good instead, answer
"complete" - that cannot be undone.`, and the question `Should I pause Price_Test?` with the line `Options:` then one option per line, `1. Yes` and `2. Change`. One answer,
never a separate question first. PUSH tests: Kinoa refuses a 10th scheduled or active push test.

## Delete

`kinoa_abtest_status` `DELETE`: a DRAFT, IN_REVIEW or SCHEDULED test is **erased** for good (**irreversible**); an
ACTIVE, PAUSED or COMPLETED one is soft-deleted, with no restore tool. The preview says which.

## Copy to another app

`kinoa_abtest_export`: copies the test and exports or reuses its audiences; no replace mode; unresolvable
conflicts stop it. Name the target app.

## What uses it

No check tool: read `connectedEntityIds` from the get, and pushes with `kinoa_push_list` (detailed). Say what was
not checked.
