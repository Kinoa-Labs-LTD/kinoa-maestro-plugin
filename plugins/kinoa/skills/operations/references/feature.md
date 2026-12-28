# Feature schemas, settings and configs

Source: Kinoa MCP tool descriptions (snapshot operations-templates-bundles-other, 2026-12-03). A feature config
test player is QA's (`kinoa_feature_config_test_player` is never yours).

## Schemas

- **Find and read:** `kinoa_feature_schema_list` (`name`, `%` `_` wildcards; `schema_id` for one; the list shows the
  settings using each schema). **Create:** `kinoa_feature_schema_create` (`name` up to 255, `fields`).
- **Change:** `kinoa_feature_schema_update` is refused for a version any config uses; add a version instead
  (`kinoa_feature_schema_version_create`, at most 20). `fields` replaces every field: send each field to keep, in
  order (read them first; the preview lists any field that goes). A new version copies nothing: send all its fields.
  A version with user-field filters cannot get new fields through the MCP: the dashboard. **Clone:** `kinoa_feature_schema_clone` (every copied
  version is ACTIVE, also deprecated ones - say so).
- **Status:** `kinoa_feature_schema_status`: deprecate and delete are **irreversible** and refused while a setting
  uses the schema. One version cannot be retired through the MCP (dashboard).

## Settings

- **Find and read:** `kinoa_feature_setting_list`, `kinoa_feature_setting_get`. **Create:**
  `kinoa_feature_setting_create` (`key` 2-30, `name` up to 100, an ACTIVE schema).
- **Change:** `kinoa_feature_setting_update`: a **key change** means clients that ask for the old key get nothing -
  treat it as a live change. **Delete:** `kinoa_feature_setting_delete` - **irreversible**: its configs stop
  reaching users at once (the preview counts them; Kinoa refuses the confirm if the count changed). No clone tool.
- **What uses it:** `kinoa_feature_config_list` with `setting_id`.

## Configs

- **Find and read:** `kinoa_feature_config_list` (`name`, `setting_id`, `config_id`; deprecated ones need
  `statuses`). **Create:** `kinoa_feature_config_create` (segments up to 5 **or** A/B tests); the result lists the new configuration in its `Links:` block (`assets/preview-template.md`, "Result after the write").
- **Change:** `kinoa_feature_config_update`: rows, segments, A/B tests and filters each replace the whole set; a
  column a row leaves out is stored as null; a change to an ACTIVE config reaches users at once (live). Kinoa
  refuses the confirm if the config changed after the preview.
- **Default:** `kinoa_feature_config_default`: marking drops its A/B tests and makes a SCHEDULED config ACTIVE -
  say both in the preview.
- **Status:** `kinoa_feature_config_status` (submit, publish, pause, resume; deprecate is **irreversible**; delete
  erases a DRAFT or IN_REVIEW config - **irreversible**). **Clone:** `kinoa_feature_config_clone` (a draft).
- **Export the rows:** `kinoa_feature_config_export` (read only; 10 calls a minute) gives the CSV the dashboard
  downloads. Use `delivery: "link"` when the operator wants the file (a short-lived link that works for anyone who
  has it: say when it expires and that it must not be shared); an inline file over 64 KB is refused, never cut. To
  show rows in the chat use `kinoa_feature_config_list` with `config_id`.
- **Import:** `kinoa_feature_config_import` runs in the background: check `kinoa_feature_config_import_status`; a
  FAILED status can still have saved rows - read the config back.
- Copy to another app: no tool (rule: do not rebuild).
