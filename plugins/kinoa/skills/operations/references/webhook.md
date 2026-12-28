# Webhooks

Source: Kinoa MCP tool descriptions (snapshot operations-templates-bundles-other, 2026-12-03). A webhook test is a
real request and QA's work - `kinoa_webhook_test` is never yours.

- **Find and read:** `kinoa_webhook_list` (`search`, `key`; deprecated ones hidden unless asked), `kinoa_webhook_get`.
- **Create:** `kinoa_webhook_create` (`name` up to 50, `key` up to 50, `url_template` up to 256, `request_method`):
  every declared field must be used, every placeholder declared.
- **Change:** `kinoa_webhook_update` (headers merge by name, fields replace). An active webhook keeps its name, key,
  URL, method, headers and fields; a deprecated one is read-only - clone it to change it.
- **Clone:** `kinoa_webhook_clone` (a draft, also from a deprecated one).
- **Status:** `kinoa_webhook_status` ACTIVE, DEPRECATED (**irreversible**, reason 1-128), DELETED (a draft only,
  **irreversible**).
- **What uses it:** no check (flows that call it are not listed): say so. Copy to another app: no tool.
