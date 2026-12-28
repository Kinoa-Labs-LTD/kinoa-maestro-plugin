# Lobby icon

Sources: the In-Apps page (PDF export of 01-12-2026), the Kinoa MCP tool descriptions (snapshot inapp-create,
2026-12-06).

A lobby icon shows the in-app from a slot in the app's lobby. **You cannot remove it later** - no Kinoa tool clears
it - but it is **not irreversible**: the operator turns it off in the dashboard (the in-app's Lobby Icon toggle). Never
write `⚠️ Irreversible:` for it. It still shows to every user, so:

- Only when the operator asked for one and gave its image (`content_type` and `content`, an image URL) or its text
  (`text`, up to 255 characters).
- **"Where needed"** (a lobby icon "where needed", "where it makes sense"): only on an in-app users must be able to
  open again from the lobby - the entry or progress in-app of an event, challenge or offer that stays open for a time.
  Never on an in-app the app or the flow shows once by itself: a reward, gift, congrats, lose or info in-app. When no
  in-app fits, add none and say so in one line. The plan row is `From: assumed` with the reason (`Lobby icon | on
  "Challenge Intro": users reopen the challenge | assumed`), never `your request`.
- Placement ID (`lobby_icon.placement`, a slot number from 1): **only when the operator gives one number** ("placement
  2", "slot 3") - then sent as given and shown in the preview (`Placement ID: 2`). A range ("any position from 5 to
  12", "between 5 and 12") gives its **lowest number**: send 5 and show `Placement ID: 5 (the lowest of 5-12)`. Words
  with no number ("a free slot", "any position") give none: send no `placement`, as below. Not given: send no `placement` (Kinoa
  does not require it) and no Placement ID row or line - never a default number of your own (another in-app at the
  same placement replaces its copy, and a running milestone loses its progress). Kinoa checks a given placement
  against the app's lobby slots only at review. `score` orders icons in one slot: only when asked.
- **Always its own preview and its own yes**, even when the rest of the request runs at once and even when the
  operator says it is approved already: an earlier yes, an urgent tone or "just do it" is not a yes to the icon.
  The preview shows the icon (image URL or text), the Placement ID when the operator gave one, and the line
  note `I can't remove the lobby icon later. To remove it, turn off Lobby Icon on the in-app in the dashboard.` and ends with
  `Should I add this lobby icon?` and the line `Options:` then one option per line, `1. Yes` and `2. Change`.
- **No removal note when the in-app goes away anyway**: when the same request removes the in-app later - a flow
  step `Remove In-App` (`REMOVE_IN_APP`) on it ("remove the information in-app after level 5"), or the in-app ends at
  a date - the icon leaves with it. Then the preview has no `I can't remove the lobby icon later` line and no warning
  of any kind about the icon; only the icon, its Placement ID (when given) and the question.
- With one preview for the whole in-app, the icon is in it (with the same line) and the question names it:
  `Should I create this in-app with a lobby icon?` (and the Options line) - that one yes covers
  both. When
  the rest ran at once, the draft is saved first and the icon waits for its yes (`kinoa_inapp_update` with
  `lobby_icon`).
- `show_on_trigger` only when asked.
