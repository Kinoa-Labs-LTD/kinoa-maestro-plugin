# User fields

Source: Kinoa MCP tool descriptions (snapshot operations-abtest-audience-event, 2026-12-03).

- **Find and read:** `kinoa_userfield_list` (name part or exact id; hidden fields only with `hidden: true`;
  `response_format: "detailed"` for settings and `availableActions`). There is no get tool.
- **Create:** `kinoa_userfield_create` (`name` up to 30 characters, unique; `path`; `kind`): active at once. An
  external field needs its source configured first. **Change:** `kinoa_userfield_update` (omitted settings stay;
  `enum_values` replaces the list; kind and source never change).
- **Hide:** `kinoa_userfield_hide` keeps the field and its values. **Deactivate ("delete"):**
  `kinoa_userfield_delete` or `kinoa_userfield_status` `deleted` - stored values stay and it can be activated again;
  while audiences use the field the preview warns with `audiences_count` and Kinoa refuses the confirm. Show the
  count.
- **Copy to another app:** `kinoa_userfield_export`; with `submit_replace` the target definition is replaced
  (**irreversible**: an export with replace).
- **What uses it:** audiences (the count above); flows are not checked - say so.
