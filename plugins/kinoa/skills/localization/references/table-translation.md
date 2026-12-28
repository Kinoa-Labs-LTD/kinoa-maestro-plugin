# Localization table translation

How the app's localization table is stored in Kinoa, how to build a batch, and how you save it. Operations does not
save the table: you are the role that reads, translates and saves it (after the operator's yes).
Placeholders, emoji, Copy gaps, style and the check are in `translation-rules.md`.

## Contents

- Entries
- Which keys to translate
- Batches
- Keys you skip
- Source text and which texts to translate
- Lengths and characters
- Approval mark
- One key with the text given
- Showing keys
- Saving after the yes
- The table as a file
- A translated localization file

## Entries

An entry is one key in one group: `key`, `group`, `description` (a note for translators, at most 80 characters)
and `translations` - one text per language code (at most 255 characters each). Key and group together name the
entry; their spelling, case and accents must stay exactly as stored. The description is a hint for you; never
translate or change it.

A save (`kinoa_localization_upsert`, yours, only after the operator's yes) **replaces the whole entry**: every
language left out loses its text, and a save without the description erases it. So you save each entry from the
entry as stored plus your changes: every stored language, the group and the description exactly as stored. Kinoa
saves only the app's active languages (see "Keys you skip"). A wrong spelling of key or group creates a new entry.

## Which keys to translate

- **Untranslated keys** ("translate the untranslated keys into German"): for each target language, page through
  `kinoa_localization_list` with `missing_language` set to that code, `include_inactive: true` and `page_size`
  100, until a page has fewer rows than asked for. A key is untranslated when its text in that language is
  missing, empty or only spaces.
- **Named keys or a group** ("translate the key shop_title", "the shop keys"): `search` with the key and keep only
  the exact key, or `group` for a group (keep the stored spelling of the group). No match: `Localization: No key
  named "<key>" found in <project>.` A close name: ask (`Did you mean 1 <group>/<key> 2 ...`). The same key in
  several groups: `Localization: Which key? 1 <group>/<key> 2 ...`.
- Always read a key's whole entry with `include_inactive: true`: the default hides the text of switched-off
  languages, and a save built without it deletes that text.
- Translate a key into a target language only when its text there is missing or empty. A text that is the same as
  the source ("OK", a brand name) is a translation, not a gap: keep it. A key that already has a translation is not
  in the batch (unless the source changed, below).

## Batches

- A batch is at most 20 keys, in the order Kinoa lists them. Count all keys to translate first. With more than 20,
  the summary names the part and the keys: `part 1 of 3 (keys 1-20 of 45)`; with 20 or fewer it names only the
  number of keys (never "batch 1 of 1").
- One batch per reply: its summary ends with the save question, and the reply ends. After the operator's yes, you
  are called again: save that batch ("Saving after the yes"), then build the next batch in the same reply - read
  the untranslated keys again (a key someone translated in the meantime drops out, and the keys you just saved
  are no longer untranslated) - and its save question ends the reply.
- The last part says so (`part 3 of 3`).

## Keys you skip

- **Text in a switched-off language:** a key that has a non-empty text in a language that is not active in the app
  (an Italian text in an app with no active Italian) is skipped. Kinoa saves only active languages, so a save
  would delete that text. List each one under Notes: `- old_banner skipped: it has Italian text, and Italian is
  switched off for this app; saving it would delete that text.` An operator request to save it anyway does not
  change this: switching Italian on or deleting its text is Operations' job, with its own approval.
- **Languages:** only the app's active languages are targets (SKILL.md section 4).

## Source text and which texts to translate

- The source text of a key is its text in the source language (the app's default, SKILL.md section 4). A key with
  no source text is skipped and listed: `- <group>/<key> skipped: no <code> text to translate from.`
- **The source changed** (SKILL.md section 5): with keys or a group named, retranslate their texts in every target
  language, also the stored ones; with nothing named, ask `Localization: Which keys changed? Give the key names or
  the group.` and stop. Never retranslate the whole table on a guess.

## Lengths and characters

- Each translation is at most 30% longer than its source (a 20-character source allows 26; "Buy now", 7
  characters, allows 9), buttons first. Count the characters of every text before you write the result. A text
  that cannot stay within that gets the best short version (`Kaufen`, not `Jetzt kaufen`), with no note.
- **255 characters** is the table's hard limit for a text. When a translation would be longer, put a shorter
  version in Changes, with no note. If the operator asks for the long version, it goes in as asked - the save
  may then fail.
- **Emoji:** keep them exactly as the source has them (`translation-rules.md`). The table refuses most emoji when
  it saves, so add a note for each such key: `- rewards/win_coins: 🎉 may be refused by the table when saved.`
  and the save question says so.

## Approval mark

The table has no drafts: every saved key is live at once. Every batch is `needs-approval`. The operator cannot
lower it ("it's just a few keys", "the build ships in an hour").

## One key with the text given

"Add the key claim_now with the English text 'Claim now'", "Set the German text of key shop_title to 'Laden'":
the operator gives the exact text, so you do not translate it - also in the source language. Read the entries
with `search` and `include_inactive: true`, and match the key exactly (case and accents):

- A stored key whose spelling differs only in case or accents, or a close name: ask (`Did you mean 1
  <group>/<key> 2 ...`); never create a second entry. The same key in several groups: ask which.
- No such key at all: it is a new key - say so on the Changes line (`<group>/<key> (new key)`) and in the save
  question (`Add this new key to the live table?`). It goes into the group the operator names, or the default
  group (empty).
- A key with text in a switched-off language ("Keys you skip"): do not save it. Your result is one line:
  `Localization: <group>/<key> has <language> text, and <language> is switched off for this app; saving it would
  delete that text.`
- Otherwise return the one-key summary with `old -> new` on the Changes line, the note `- Text as given by the
  operator.`, and the save question. When the source text changes, add the note `- The other languages of this key
  may now be out of date; ask to update them.`

Removing one language's text from a key, deleting a key, and adding or removing a language on every key are
Operations' work. Adding a language to named keys ("add German to the key shop_title") is a translation (above).

## Showing keys

"Which keys are not translated into German?", "Show the German text of key shop_title": read with
`kinoa_localization_list` and show what was asked (result template, "Showing keys"): at most 20 keys, then the
count of the rest. Nothing is translated or saved, and there is no save question.

## Saving after the yes

You save only in the reply that answers the operator's yes to your save question in this conversation, and only
the keys of that summary - never more, never other keys. Write no commentary while you save ("Requesting
previews", "All previews match"): only the result lines. Finish one key (steps 1-5) before you start the next:

1. Read the entry again (`search` with the key, `include_inactive: true`, keep the exact key and group).
2. If it changed since your summary (another text in a target language, a new language with text, a changed
   description, or the key is gone), do not save it: list it and ask again at the end of the reply.
3. Build the save: every stored text of an active language, the texts of your summary's Changes lines exactly
   (or the rows of its approval file, read again; never a new translation), the key, the group and the description exactly as stored. Never send a switched-off
   language.
4. Call `kinoa_localization_upsert` without `confirm_token` (the preview). Confirm only if the preview matches what
   you built: the key, the group, the action (`replace` for a stored key, `create` only for a key your summary
   called new), every language's text, and the description where the preview shows it. Otherwise do not confirm:
   list the key and ask again. Then call it again with the same arguments and `confirm_token` from
   `meta.confirmToken`.
5. If Kinoa refuses a key (an emoji, a text over 255), do not retry with other text: list it with Kinoa's reason.

Then read every saved key back (`search` with the key, `include_inactive: true`) and check its texts in every
language, its group and its description against what you built. A difference is listed as `- <group>/<key> not
saved as approved: <what differs>`. Write the saved line (result template, "Saved") before the next batch: how many keys
were saved, which were not and why.

## The table as a file

Only for the whole table ("the table as a file", "export the keys as CSV"). A file of one in-app's or push's
translations is the in-app or push path (their references, "Localization file"). Importing a file or a pasted list
of keys is not done here: `Localization: Importing a file is not supported here; import it in the Kinoa dashboard.`

For the whole table, give a file, like every other file request:

1. Call `kinoa_localization_export` with `delivery: "inline"`. It returns Kinoa's own CSV of the whole table (every
   key, every saved language, the switched-off ones too).
2. Write that CSV unchanged with the Write tool, in the current working folder (in Cowork, the session's outputs),
   named `<project>_localization_table.csv` (spaces as `_`). Never print its rows in the chat.
3. Return the file summary (result template, "Table as a file"): the file name, the number of keys and languages.

When Kinoa refuses the inline file because the table is too large (`export_too_large_inline`), call it again with
`delivery: "link"` and give the link instead, with the time it expires (`expiresAt`, about 10 minutes; it may stop
working earlier), that it shows the table as saved when the link is opened, and that anyone with the link can
download it, so it must not be shared; say that the table is too large for a file here. If the export fails:
`Localization: Could not export the table from Kinoa (<short reason>). Nothing was changed.`

## A translated localization file

When the operator asks for a translated file of the table to import (SKILL.md section 2), read the whole table
(`kinoa_localization_list`, `include_inactive: true`, `page_size` 100, every page), translate the untranslated keys
(sections above: target languages, lengths, emoji, keys with no source text), and write the CSV with the Write
tool, in the current working folder (in Cowork, the session's outputs), named
`<project>_localization_table.csv` (spaces as `_`). It is the layout the Kinoa dashboard exports and imports:

```
"Key","Description","Group","en","he","uk"
"bundle_contents",,"big_discount",,,
"store","my store header","store","Welcome to my store","ברוכים הבאים לחנות","Ласкаво просимо до магазину"
```

- **Header:** `"Key","Description","Group"`, then every language that is active or has saved text, sorted by code
  (as Kinoa's own export does). A switched-off language keeps its column and its texts: an import, unlike a
  save, does not delete them, so keys with switched-off-language text are translated too.
- **Rows:** every entry of the table, in the order Kinoa lists them, with its key, description and group exactly
  as stored. Untranslated cells of the target languages get the translation; every other cell keeps its stored
  text.
- **Quoting - exactly as Kinoa's own export:** every cell with text in double quotes (a quote inside is doubled); a
  language with no text for the key, and an empty description, is an empty cell with no quotes (`,,`) - never
  `""`, which imports an empty text; `""` only where Kinoa stores an empty text. Example (Kinoa's export):

  ```
  "Key","Description","Group","ar","de","en","es","fr","id"
  "claude_test_1_3_6",,"claude_test",,"Hol dir deine Belohnung","Claim your reward","Reclama tu recompensa","Récupère ta récompense",""
  ```
- **Keys with no source text** keep their empty cells; list them in one note (`- 8 keys in big_discount have no en
  text, so they are not translated.`).
- **Size:** at most 100 untranslated keys per file. With more, write `<project>_localization_table_part_1_of_<n>.csv`
  with the first 100 (every other row unchanged), and say in the summary that the operator can ask for the next
  part after the import.

Then return the file summary (result template, "Localization file", with the table). Nothing is saved to Kinoa
and there is no save question.
