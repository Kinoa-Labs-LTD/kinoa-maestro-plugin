# In-app templates

Source: Kinoa MCP tool descriptions (snapshot operations-templates-bundles-other, 2026-12-03).

- **Find and read:** `kinoa_template_list` (`search`, case-insensitive; hidden ones need `include_hidden: true` and
  `response_format: "detailed"`). `kinoa_template_get`: elements, features, `availableActions`.
- **What uses it:** always run `kinoa_template_references` before a change or a delete, and name every in-app it
  returns in the preview.
- **Create / clone:** `kinoa_template_create` (`name` 2-50 unique, `key`, description up to 50); a clone is
  `clone_from` alone, in the same app; edit the copy afterwards.
- **Change:** `kinoa_template_update`: omitted fields stay; each supplied section (`texts`, `buttons`, ...)
  **replaces that whole section** - read first and send it back complete. Changing the structure of existing
  elements can **delete the content of the in-apps that use it**: on a draft Kinoa needs `accept_destructive`,
  which you send only after the operator's yes to a preview that names those in-apps and marks it irreversible. On
  an active template a restructuring change is refused. Deprecated and system templates cannot be edited.
- **Status:** `kinoa_template_status` ACTIVE (publishing is **irreversible**: fields lock), DEPRECATED (**irreversible**),
  HIDDEN / VISIBLE, DELETED. A delete (with or without `force`) can delete the in-apps that use the template: always
  treat it as **irreversible** and name those in-apps.
- **Copy to another app:** `kinoa_template_export` (`target_project_id`): creates a draft or adds missing parts;
  existing target parts are kept (no replace). It can delete the in-apps that use the target template: if Kinoa
  warns, mark it irreversible. Name the target app.
- **Missing template:** the preview says so and offers to copy it from an app that has it, or names the nearest
  template and asks. Never repurpose another template.
