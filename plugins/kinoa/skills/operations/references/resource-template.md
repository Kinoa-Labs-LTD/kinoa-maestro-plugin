# Resource templates

Source: Kinoa MCP tool descriptions (snapshot operations-templates-bundles-other, 2026-12-03; the create and update
`body` argument, 2026-12-17). Bundles use only ACTIVE resource templates.

- **Find and read:** `kinoa_resource_template_list` (`name`; draft and active by default),
  `kinoa_resource_template_get` (body and fields).
- **Create a draft:** `kinoa_resource_template_create` (`name` up to 100, `key` up to 30, unique also among
  deprecated ones; without `body`, Kinoa builds the body from the fields: each field name is its body key and
  `${name}` placeholder). **The amount is built in**: every resource gets its amount where it is given (the in-app
  reward, the bundle), so never add an `amount` field and never ask about one. **Default: no fields** (an empty
  `fields` list) - extra fields only when the operator asks for them (an icon URL, a rarity). A new resource for a
  reward is offered with the prerequisite offer (SKILL.md section 4, point 8): the fields are never a separate
  question.
- **Change:** `kinoa_resource_template_update`: an active template accepts only name, key and description; a key
  change also updates in-app and bundle references. `fields` replaces the whole list; `fields` without `body`
  rebuilds the body from the field names. **Any save can delete related in-apps** (legacy body rebuild) even without
  `fields`: always show Kinoa's in-app warning in a preview.
- **Activate / deprecate:** `kinoa_resource_template_status` - both **irreversible** (activation locks the fields;
  enumeration values are needed before it). **Delete a draft:** `kinoa_resource_template_delete` - **irreversible**.
- **Clone:** `kinoa_resource_template_clone` - every confirm makes a new copy.
- **Copy (export) to another app:** no export tool, so copy it like the dashboard's export does:
  1. Read the source with `kinoa_resource_template_get` (body and fields).
  2. Look in the target app with `kinoa_resource_template_list` for the same key or name. Found: read it; if its body
     and fields are the same, say it is already there and change nothing; if not, show what differs and ask: use the
     one that is there, or copy under a new name and key.
  3. Create a draft in the target app with `kinoa_resource_template_create`: the same name, key and description, the
     **`body` exactly as read** (every key, static value and `${...}` placeholder unchanged) and every field with its
     **name unchanged**. Only the property names change: `fieldType` -> `field_type`, `defaultValue` -> `default`,
     `enumerationValues` -> `enumeration_values`; `required` and `description` stay. Never rename a field after a
     body key, never drop a static value or turn it into a field, never leave `body` out (Kinoa would rebuild it from
     the field names).
  4. Stop and say why, before any write, when a field has `fieldType` null (Kinoa does not say its type) or is an
     enumeration with no values (ask for them: activation needs them).
  5. A copy is one draft, so it runs at once unless SKILL.md section 5 asks for a preview (then the preview shows
     the body and the fields as they will be created). Read the copy back and compare body and fields with the
     source; the result lists the fields and says each difference. The copy is a draft: activating it is a
     separate, irreversible step that locks the fields.
- **What uses it:** in-apps only through preview warnings; bundles are not checked - say so.
