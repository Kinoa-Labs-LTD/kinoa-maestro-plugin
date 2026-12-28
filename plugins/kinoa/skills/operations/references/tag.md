# Tags and tag categories

Source: Kinoa MCP tool descriptions (snapshot operations-templates-bundles-other, 2026-12-03).

- **Find:** `kinoa_tag_category_list` (`search`; every status by default; `include: [ATTACHMENTS]` with detailed
  shows tags and their attached items that have a schedule), `kinoa_tag_list`.
- **Before creating or reordering a category:** `kinoa_tag_category_used_values` shows the colors and priorities
  already used and the next free priority (it reserves nothing). Use it to pick a free priority and avoid shifting
  other categories; if the operator gave a used one, the preview says which categories would move.
- **Create:** `kinoa_tag_category_create` (`name` up to 100, `color` #RRGGBB, `priority` 1-9999), `kinoa_tag_create`.
  Both start ACTIVE unless you give a status. A priority already used shifts other categories down: show Kinoa's
  warning.
- **Change:** `kinoa_tag_category_update`, `kinoa_tag_update` (a priority change can shift others again).
- **Retire:** `kinoa_tag_category_status` DEPRECATED - **irreversible**; `kinoa_tag_status` - a retired tag can be
  active again. There is no delete tool for tags or categories, and no clone.
- **What uses it:** only scheduled attachments (above); other uses are not checked - say so. Copy to another app: no tool.
