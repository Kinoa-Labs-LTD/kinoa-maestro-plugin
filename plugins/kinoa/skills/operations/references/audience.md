# Audiences (segments)

Source: Kinoa MCP tool descriptions (snapshot operations-abtest-audience-event, 2026-12-03).

- **Find:** `kinoa_audience_list` (`search`; `%` and `_` are wildcards; `status` active or inactive). Check the exact
  name yourself. **Read:** `kinoa_audience_get` (rules tree). The built-in "All players" audience has no rules and
  cannot be changed or deleted.
- **No draft:** an audience is active as soon as `kinoa_audience_create` is confirmed (`name` 2-255, unique;
  `description` up to 255; `rules` with at least one group). Rules the operator did not give are asked. A preview
  does not prove the rules match the users the operator means: say so when the rules are your translation of their
  words.
- **Time words become open-ended rules.** "Haven't played in the last 7 days", "inactive for a week", "lapsed 7+
  days" = Last Login Time `days_past` **7 or more** (`greater_than_or_equals` 7, no upper end): everyone who has been
  away at least that long. "Played in the last 7 days" = `days_past` less than 7. A closed window (`between` 7 and 8:
  only the users who reached 7 days today) is a different audience - use it only when the operator asks for it, or
  ask first when the send repeats daily (`a) Everyone inactive 7+ days` / `b) Only users who reached 7 days today -
  with a daily send each user gets it once`). The preview says the rule in words next to the field (`Last Login Time:
  7 or more days ago`), and the name matches it (`Inactive 7+ days`, never `7-8 days` for an open rule).
- **Change:** `kinoa_audience_update`: `rules` **replaces the whole tree**; name and description are saved first in
  a separate request, so if the rules part fails the rename may already be saved - read the audience back before
  any retry. An audience used by live campaigns changes who gets them at once: treat that as a live change.
- **Clone:** no tool: get + create a new one with a new name.
- **Delete:** `kinoa_audience_delete` soft-deletes (it stays readable; there is **no restore**). The preview does not
  check usage.
- **What uses it:** pushes - `kinoa_push_list` with `audience_ids`. Flows, A/B tests and in-apps have no check:
  say plainly `What uses it was not checked for flows, A/B tests and in-apps: Kinoa has no check for audiences.`
- **Copy to another app:** no export tool (only together with an A/B test export).
- Characters above U+FFFF (most emoji) are not supported in names.
