# In-app messages

Source: Kinoa MCP tool descriptions (snapshot operations-inapp-push-flow, 2026-12-03). A new in-app is built by
the in-app create skill (SKILL.md section 2); this file covers everything else.

## Find and read

- `kinoa_inapp_list` (`game_id`, `page`, `page_size` up to 100, `states`) has **no name search**. Page through
  every page and match the name yourself. Always `page_size: 100` (the default is 20: five times the calls); read page 1,
  then all other pages in one parallel step. With more than 2 pages use the read-only helper (`helper-brief.md`).
  Deleted in-apps are in the list: leave them out unless the request is about them. Trust each item's `state`
  field, not the `states` filter.
- `kinoa_inapp_get` (`game_id`, `in_app_id`): state, `availableActions`, trigger kind, template, schedule
  (`start_ts`, `end_ts`), the linked flow and pushes, targeting, A/B tests. Also `kinoa_inapp_translations_get`
  and `kinoa_inapp_placeholders_get` when the request touches texts or placeholders.
- States: `draft`, `in_review`, `scheduled`, `active`, `paused`, `completed`, `deleted`. Live: `scheduled`,
  `active`, `paused`. Only do what `availableActions` allows.

## Change

- `kinoa_inapp_update` changes only the arguments you send: `name`, `description`, `start_ts`, `end_ts` (ISO-8601;
  no offset means UTC), `view`, `capping`, `recurrent`/`recurring`, `countdown`, `resources`, `store_in_inbox`,
  `trigger`, `lobby_icon`, `show_on_trigger`, `sticky` (Sticky: `false` when the same in-app is shown again with new
  content, so the new copy replaces the old one), `order`, `tag_id` (only when the operator names a tag: its id from
  `kinoa_tag_list`; `null` removes the tag; never on a flow or push in-app - it has its parent's tag). A `view` slot sent as null is deleted; a `trigger` replaces every
  stored trigger event: read `triggers` with `kinoa_inapp_get` first and send each stored event again (rules,
  `initial_only` / `reminder_only`, capping) with the change. Reminder events work on every kind, never a dashboard step for them: event in-app - the
  reminder gets `reminder_only: true`, the initial event `initial_only: true` (never both on one event, at least one
  event not `reminder_only`); flow, push, manual, offline in-app - every event is a reminder, `{name}` with no flag.
- An image in `view.images.<key>` has `kind` `text`, `web_url`, `local_path` or `addressable` (an image URL is
  `web_url`). Kinoa may store `"url"` from an older create and then refuse it on an update: send it back as `web_url`
  and say so in the preview.
- **Never send `trigger` to change its kind** (event, manual, flow, push): the trigger type is fixed after
  creation. A lobby icon gets a Placement ID only when the operator gives a number (a range: its lowest number; never a default number), and you cannot remove it later (the operator can, in the
  dashboard - it is not irreversible): adding one is always a preview with that note and its own yes, never an
  `⚠️ Irreversible:` line. No note at all when the same request removes the in-app later (a flow's `Remove In-App`
  step on it, or its end date): the icon goes with the in-app.
- **"Remove the lobby icon" of an existing in-app:** no Kinoa tool clears it (`lobby_icon` cannot be cleared, and
  its content cannot be empty), so change nothing and answer with exactly these lines, in the operator's language:
  `Operations: I can't remove the lobby icon of in-app "<name>": the Kinoa tools cannot clear it. Nothing was changed.`
  and `Dashboard step: open in-app "<name>" and turn off Lobby Icon (Design step), then save.` The dashboard's Lobby
  Icon toggle is what removes it (off: the app gets no lobby icon). Never tell the operator to delete the icon's
  text or image instead. These two lines are the whole result: no line about the icon's content, its text or image,
  where it came from ("looks like leftover test input") or what keeps it on. A billing button's label stays empty (no text, no `${price}`; the app shows
  the store price) or is a label the operator gives, used as given; never invent a price.
- `kinoa_inapp_segmentation_update`, `kinoa_inapp_placeholders_update`: each **replaces the whole** stored record.
  Read it first and send everything back with your change: for placeholders the stored `filters`, `defaults` and
  `use_ranges` with every `configuration` change, and `placeholders` rows with their stored `name` and `type`
  (in-app create skill, `references/buttons-rewards.md`, "The record's shape"). A read that already shows the
  change: no write. Segmentation is not allowed for flow or push in-apps;
  attaching segments detaches an A/B test (Kinoa warns).
- **The Placeholders Configuration table** (the dashboard's name for it; use it with the operator): the
  in-app's placeholder values by one user field, read with `kinoa_inapp_placeholders_get` (`configuration`,
  `filters`, `use_ranges`, `defaults`, `placeholders`). **Show it** as one table: the user field's column (`from - to`
  when `use_ranges`, else the value; `null` = no limit), then one column per placeholder, then the Default row
  (`defaults`, or `off`); on an in-app a flow shows, a value-source line per placeholder (Configuration, Flow - filled by the flow canvas -
  or Both - the table's value unless the flow canvas changes it); on any other in-app say nothing about it. Both
  cannot be set with the Kinoa MCP (only `configuration` or `flow`): a dashboard step on the Items step. **Change it** as asked - a value in
  a row, a tier added, removed or split, the Default row on, off or changed, ranges on or off (a number field only),
  another user field (every row is rebuilt: ask the new rows) - and send the whole record back: every untouched row
  as read, `filters`, `use_ranges`, `defaults` and `placeholders` as stored unless the change is theirs. Tiers must
  still not overlap. The preview shows the table before and after (changed cells marked); a live in-app gets the
  live-item preview and yes. Read it back and show the saved table.
- **Placeholder values by a user field** (reward tiers by LTV, level, ...) are set with the Kinoa MCP, never a
  dashboard step. One user field per regular in-app (two asked: ask which one; up to 5 only on a Missions in-app);
  ranges only for a number field; a group in words is mapped to a user field the project has (payers /
  non-payers = a purchases count: `0 - 0` and `1 - null`; no field fits: ask): `kinoa_inapp_placeholders_update` with `filters: ["<user field name from kinoa_userfield_list>"]` (plain text names,
  never objects),
  `use_ranges: true` and rows `{"filter: LTV:from": 0, "filter: LTV:to": 49.99, "coins": 100}` for tiers (both ends
  inclusive, no overlap, `null` = no limit), or `use_ranges: false` and `"filter: <field>": <value>` for exact values;
  `defaults` is the Use Default box (sent = on: what users in no row get; left out = off; not said: ask). Send `defaults`, `filters` and `use_ranges` with every `configuration` change, or
  Kinoa clears them.
- Translations: only after a yes to Localization's save question - `translation-save.md`. Copy's copy with its
  translations, saved into a new in-app: the in-app create skill's one preview and yes covers them. An exact text in one
  language that the operator gives word for word is a normal change through the same file's rules.

## A/B test, feature config, Missions file

- `kinoa_inapp_abtest_change` attaches or detaches an A/B test: attaching **clears the in-app's audience and user
  list targeting**. Always a preview that shows the targeting that will be lost.
- `kinoa_inapp_feature_config_update` replaces the in-app's feature configuration (refused for Missions in-apps).
- `kinoa_inapp_config_import` (Missions or Progress Bar table, an https link to a file up to 5 MB): Kinoa downloads
  the file **again** when you confirm - the preview says the file must not change before the yes. Read the table
  back with `kinoa_inapp_config_export`.

## Deploy

- `kinoa_inapp_status` `target`: `ACTIVE` (publish an in_review in-app; Kinoa usually answers `scheduled`, which
  is success), `PAUSED` (option `pause_in_inboxes`), `RESUME`, `IN_REVIEW` (send a draft to review, or take a live
  in-app back to review). A check can still refuse after the preview: report it.
- **Send a draft to review** with `kinoa_inapp_status` `IN_REVIEW` when the operator asks: a deploy, so its preview
  and yes. Kinoa checks the draft then (the view against the template, trigger events, capping, recurrence, a
  countdown's end time): when it refuses, say what it names, fix it with `kinoa_inapp_update` after a yes, and send
  it again. Only a draft made from a Missions template goes to review in the dashboard (no tool can).
- An in-app attached to a flow or a push cannot be paused or deleted with the in-app tools: a flow's in-app goes
  through the flow (`flow.md`); for a push's in-app say that no tool can do it and point to the dashboard.

## Clone and repeat

`kinoa_inapp_clone` (`name` required, up to 255 characters) makes a draft copy; new dates need a second call,
`kinoa_inapp_update` on the clone. Every confirmed call makes another copy: never repeat a confirm; after a failed
clone look for the copy by name first.

## Legacy (version 1) in-apps

Older in-apps (flat audiences, "version 1") are refused by `kinoa_inapp_get`, `kinoa_inapp_update`, `kinoa_inapp_clone`
and the other in-app tools with `VALIDATION_FAILED`, path `in_app_id`, rule `v1_not_supported`. It is a fact about that
in-app, not a glitch: **never retry it**, with the same id or another argument, and never show the error text to the
operator.

- **A read you only needed as a reference** (the earlier in-apps of a template, a similar in-app, the occasion search's
  clone candidate, a last sale): skip that in-app silently and take the next one. No line about it, no row, no failure
  in the result. If every candidate is legacy, go on as with "no earlier in-app".
- **A request about that in-app** (change it, clone it, pause it, translate it, test it): stop at the first refusal,
  change nothing, and say it in plain words: `In-app "<name>" is an older version of in-app (version 1). Kinoa's tools
  can't read or change it.` Then one numbered question: `1 Create a new in-app with the same content (I'll read what the
  list shows and ask for the rest) / 2 Change it in the dashboard (I'll tell you which field) / 3 Nothing`. Say nothing
  about "v1_not_supported", the hint or the violation.
- The list still shows the in-app (name, state, dates), so a name search, a clean-up list or a count may include it:
  mark it `(older version, not editable here)` and never offer it for a change.

## Occasion search

For a new in-app that names an occasion (SKILL.md section 9). Kinoa has no name search and no created date for
in-apps, so:

1. Read every page of `kinoa_inapp_list` (`page_size` 100 and `states` `active`, `completed`; page 1, then the other
   pages in one parallel step; more than 2 pages: the helper, job "find in-apps whose name matches "<occasion word>"",
   with the occasion word, its other forms and the request's theme words as "Words to match") and keep the in-apps whose name has the occasion or theme word in any
   language or form ("Halloween", "halloween_sale", "Хелловін"); leave out `deleted` ones.
2. Keep those whose time window (`end_ts`, else `start_ts`) ended in the last 12 months. An in-app with no dates,
   or one still running, never counts.
3. Several matches: offer the newest one by start date only (no list of the others).
4. The clone (after the yes): `kinoa_inapp_clone` with the new name (the old name with this year, or the occasion
   and this year), then `kinoa_inapp_update` on the clone with `start_ts` and `end_ts` moved by whole years (same
   day and month), and a timer bound to the end date moved with them. Read the clone back with `kinoa_inapp_get`.
   The result lists what the clone kept and the operator's next step (ask me to send it to review).

## Similar search

For a new in-app (SKILL.md section 9, "like one the app already has"): the in-app create skill already reads the
in-apps of the chosen template (`kinoa_template_references`, then `kinoa_inapp_get` on up to 10). Compare their
names and headers with the planned name and header - at least two shared main words, or the same header. Leave
out deleted ones and those whose time window ended more than 12 months ago. Keep the best match only.

## Delete

`kinoa_inapp_delete`: the in-app stays listed as deleted (it can still be cloned). With `remove_from_inboxes: true`
the copies in users' inboxes are removed too - **irreversible**: users lose the message and anything it still
offered. Kinoa has no restore for in-apps.

## What uses it

`kinoa_inapp_get` shows the linked flow and pushes. Kinoa has no other check: say so for anything else.

## Names and limits

Name up to 255 characters. Capping limits up to 100.
