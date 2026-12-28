# User lists (static)

Source: Kinoa MCP tool descriptions (snapshot operations-abtest-audience-event, 2026-12-03).

- **Find and read:** `kinoa_user_list_list` (`search`, `%` and `_` wildcards; deprecated lists only when asked),
  `response_format: "detailed"` for one list (there is no get tool).
- **Create:** `kinoa_user_list_create` makes an active, empty list (name and key unique, also among deprecated
  lists, up to 255 characters). **Change:** `kinoa_user_list_update` (omitted fields stay).
- **Members** - Kinoa has two tool families; use the one that matches the ids the operator gives:
  - user ids: `kinoa_user_list_users_add`, `kinoa_user_list_users_remove`, `kinoa_user_list_users_import`,
    `kinoa_user_list_users_export` (with `project_id`);
  - player ids: `kinoa_user_list_players_add` and `kinoa_user_list_players_remove` (up to 100 ids per call; each id
    gets its own outcome, an id already in or not in the list never fails the batch), `kinoa_user_list_players_import`
    (a CSV, one id per line, no header, as `csv_content` or `csv_url` - a public https link up to 5 MB that Kinoa
    downloads **again** at confirm, so the file must not change before the yes), `kinoa_user_list_players_export`
    (a CSV; use `delivery: "link"` when the operator wants the file: the link is short-lived and works for anyone
    who has it, so say when it expires and that it must not be shared) - with `game_id`.
  Exact ids come from `kinoa_user_search`. Adding or removing members is a change to who gets the campaigns that use
  the list: one preview with the count and the list's name. Exports run 10 calls a minute and stop at 50,000 members.
- **Retire:** `kinoa_user_list_deprecate` removes **all members** and cannot be undone (**irreversible**). If it
  fails, read the list again: it may already be deprecated. There is no delete.
- **Copy to another app:** `kinoa_user_list_export` (no replace; members up to 50,000; a name or key already in the
  target blocks it).
- **What uses it:** pushes (`kinoa_push_list` detailed) and flows only by reading them: say what was not checked.
