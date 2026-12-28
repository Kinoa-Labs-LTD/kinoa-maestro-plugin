# Bundles (rewards)

Source: Kinoa MCP tool descriptions (snapshot operations-templates-bundles-other, 2026-12-03). Rewards cannot be
taken back once users get them.

- **Find and read:** `kinoa_bundle_list` (`name` = literal part or exact id; deprecated ones only with `statuses`).
  `kinoa_bundle_get` (`id`): resources and the test version.
- **Create:** `kinoa_bundle_create` (`name` up to 100, `key` up to 30 `^[a-zA-Z][a-zA-Z0-9_-]*$`, both unique also
  among deprecated bundles; resources up to 40, each `resource_key` of an **ACTIVE** resource template, amount 1 or
  more). Before the create, read each template with `kinoa_resource_template_get`: a field left out takes its
  default, a required field with no default (or a blank-text default) needs a value in `field_values` - ask for it;
  unknown field names are refused. Every amount comes from the operator: when one is missing, ask `Operations: How many <resource> should
  the bundle give?` Never use an amount from another item yourself (reward history is Analytics' research).
- **Change a draft:** `kinoa_bundle_update` (`resources` replaces the whole list - send every resource).
- **Change an active bundle:** through its test version: `kinoa_bundle_test_edit`, then `kinoa_bundle_publish`.
  Which users get the test version (`test_user_ids`) is QA's work: never send `test_user_ids`; leave them as they are.
  Publishing replaces the live content for every user (**irreversible**, no undo).
- **Activate:** `kinoa_bundle_status` `activate` - **irreversible**: the content locks. Never activate an empty
  bundle: ask for its resources first. **Deprecate:** `deprecate` with a reason (up to 128) - **irreversible**.
- **Delete a draft:** `kinoa_bundle_delete` - **irreversible**.
- **Clone:** `kinoa_bundle_clone` makes a draft; a repeated confirm makes another copy: never repeat it, and look
  for the copy before a retry. The copy keeps resources of a deprecated resource template as they are: read the
  source's templates (`kinoa_resource_template_list`) first and name each deprecated one in the preview.
- **What uses it:** no check tool (in-apps, flows and feature configs are not checked): say so. No export tool.
