# Localization keys and app languages

Source: Kinoa MCP tool descriptions (snapshot operations-templates-bundles-other, 2026-12-03). Translating keys,
adding a key or setting a key's text with a text given, and saving them, are Localization's work. Yours: deleting
a key, removing one language's text from a key, a language on every key, and the app's languages.

- **Find a key:** `kinoa_localization_list` (`search`, `group`) with `include_inactive: true`, so the texts of
  switched-off languages are visible. Keep only the exact key; the same key in several groups: ask which.
- **Delete keys:** `kinoa_localization_delete` (`id`, `key`, `group`), one key per call - **irreversible**, no
  restore. Several keys: one preview listing every key with its texts, one yes, then one call each.
- **Remove one language's text from one key:** there is no tool for it. Read the key with `include_inactive: true`
  and save it with `kinoa_localization_upsert` **without that language**, with every other stored language, the
  group and the description exactly as stored. Upsert keeps only active app languages: if the key also has text in
  a switched-off language, stop and say the save would delete that text too. The preview shows
  `<lang>: "<old text>" -> removed` and marks it irreversible. After the save, read the key back.
- **Add a language to every key:** `kinoa_localization_language_add` (an empty text on every key; the language must
  be enabled first with `kinoa_language_set`). **Remove a language from every key:**
  `kinoa_localization_language_remove` - **irreversible** (every key loses that text; the language stays active in
  the app).
- **The app's languages:** read `kinoa_language_list`; change `kinoa_language_set` (`add`, `remove`, or `languages`
  = the complete new set - a language left out is switched off; `default_language`). It changes what users see:
  always a preview. A failed call can leave part of the change applied: read the languages back and report.
- **What uses a key:** no check tool. Copy to another app: no tool.
