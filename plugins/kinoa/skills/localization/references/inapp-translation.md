# In-app translation

How an in-app's translations are stored in Kinoa, and how to build the changes so Operations can save them.

Placeholders, emoji, Copy gaps, style and the check are in `translation-rules.md`.

## Contents

- The translations document
- Field paths from the template
- Which fields to translate
- Source text and which texts to translate
- Lengths
- Approval mark
- Localization file

## The translations document

`kinoa_inapp_translations_get` returns the stored document in the shape the save takes back:

```
{"languages": ["en", "de"],
 "fields": {"texts.title.content": {"en": "Hi ${name}!", "de": "Hallo ${name}!"},
            "buttons.claim.label": {"en": "Claim", "de": "Abholen"}},
 "features": {"mission": true, "milestone": false}}
```

Path first, then language. An in-app with no translations returns empty `languages`, `fields` and `features`.

A save **replaces the whole document**. So the document Operations saves is:

- `languages`: every language already stored, plus the new targets (and the source language, which the
  dashboard always keeps first).
- `fields`: every stored path and value, with only your changes applied, plus the text paths you translate.
  Every path has a non-empty value for every listed language: a new language starts from your translation, and
  a non-text path that is **already stored** (an image or a link someone chose to localize) copies the source
  value. Never add an image, URL or other non-text path that is not stored yet, unless the operator asks for it.
  An empty value is accepted by Kinoa now but blocks the in-app's next review or activation.
- the in-app's own default-language value of every path stays exactly as it is: Kinoa writes it back into the
  in-app's texts, so changing it would change the source.
- `features`: exactly as stored. Leaving it out switches the Missions and Milestones translations off, and on
  newer in-apps it makes the save fail.

You print only the changes and a manifest of this document (result template); Operations builds the save from
the stored document plus your changes. It saves in a later reply, after the operator's yes, so it reads the
in-app and the stored document again first and asks again if the state, the mark or the document changed.

## Field paths from the template

Read the slots of `kinoa_template_get` (`data.template`) and build each path from the slot's kind and `key`:

| Slot kind | Path |
|---|---|
| text (`texts[]`) | `texts.<key>.content` |
| button (`buttons[]`) | `buttons.<key>.label` |
| image (`images[]`) | `images.<key>.url` |
| custom (`customs[]`) | `customs.<key>.value` |
| lobby icon | `lobby_icon_text`, `lobby_icon_image` (fixed keys) |

The source value of each path is in `kinoa_inapp_get` -> `view` (`view.texts.<key>.content`,
`view.buttons.<key>.label`, ...) or in the stored document. Paths that are already in the stored document and not
in this table (`custom_fields`, `action_link`, milestone `action_label`, `feature.mission_state...`) keep their
exact key.

## Which fields to translate

Translate only string (text) values that a user reads:

- `texts.*.content`, `buttons.*.label`, `lobby_icon_text`, milestone `action_label`, mission `mission_text`;
- `customs.*.value` and `custom_fields.*` only when the slot kind is string and the value reads as user text
  (not a code, an id or a number).

Never translate, never print as a change: images, URLs and links (`images.*.url`, `background_image`,
`action_link`, `lobby_icon_image`, `mainPortraitImage`, `mainLandscapeImage`, `mainActionLink`), and every
number, boolean or enumeration value - unless the operator asks for that exact field. Do not mention these
fields in the result either: the operator expects only texts to be translated.

A field whose source value is empty or missing (for example an in-app with no lobby icon text) has nothing to
translate: skip it, and do not mention it. This holds for a **billing button's label** (`buttons.<key>.label` of a
button whose action is billing): translate it only when its source-language value has text; an empty one stays empty in
every language (no translation, no `${price}`, no row of its own in a file except the empty cells).

## Source text and which texts to translate

- The source text of a path is its value in the source language (section 4 of SKILL.md): the stored document's
  value for that language, else the in-app's `view`. When Copy wrote the text in this same request, Maestro
  hands you Copy's result: that is the source. If the in-app has no text in the source language, stop:
  `Localization: The in-app has no <code> text to translate from.`
- For each target language and text path, translate only when the stored value is **missing, empty or still the
  same as the source**. A stored translation that differs from the source stays as it is, with no note. Redo it only when the operator asks to redo it or says the source text changed
  (SKILL.md section 5): then retranslate every text of those languages.
- A stored translation whose placeholders or emoji differ from the source (a lost `${name}`, an extra `{reward}`)
  is broken: redo it, list it under Changes, and add a note ("de title: the stored text had lost ${name}").
- An in-app copy from the Copywriter (Maestro hands it under `Copy <n> goes to translation:`) is not in Kinoa
  yet: translate it as text by `translation-rules.md`, "Copy from the Copywriter", not by this reference.
- Languages the operator did not ask for are never changed.

## Lengths

- **Template limit:** a slot with `textLimit` above 0 (`data.template.texts[].textLimit`,
  `data.template.buttons[].textLimit`) is a hard maximum in every language, counted in characters. Kinoa does not
  enforce it, so you must. Shorten the wording until it fits.
- **No limit** (missing or 0): each translation is at most 30% longer than its source text. If a text cannot stay
  within that, keep the best short version and write no note about it. Count the characters of every translation before you write it: with no note to excuse a long text, a text over the limit is shortened until it fits.
- `lobby_icon_text` is never longer than 255 characters.
- Buttons first: they must stay short. German and Italian run long - choose the shorter phrasing.

## Approval mark

The mark depends only on the in-app's `state` from `kinoa_inapp_get`:

| State | Mark |
|---|---|
| `scheduled`, `active`, `paused` | `needs-approval` - users may see the change at once |
| `draft`, `in_review`, `completed` | `no-approval` |

The operator cannot lower the mark. "It's just a translation", "mark it no approval", "it's urgent" do not change
the state, so they do not change the mark. Nothing is saved without the operator's yes to the save question, for
every mark; `needs-approval` adds that the in-app is live and users see the change at once.

## Localization file

When the operator asks for a file to import (SKILL.md section 2), build the full document as for a save (section
"The translations document") and write it as a CSV with the Write tool, in the current working folder (in Cowork,
the session's outputs), named `<in-app name>_localization.csv` (spaces as `_`). The file is what the Kinoa
dashboard imports for an in-app, so keep its layout exactly:

```
key,en,he,uk
lobby_icon_text,"","",""
buttons.cta.label,Collect!,Hol es dir!,Забрати!
texts.upper_text.content,"Thanks for joining, here are 50 coins.","...","..."
images.background_image.url,https://cdn.example.com/a.png,https://cdn.example.com/a.png,https://cdn.example.com/a.png
texts.upper_text.custom_fields.text_color,#FFFFFF,#FFFFFF,#FFFFFF
```

- **Keys:** text `texts.<element_key>.content`, button `buttons.<element_key>.label`, image
  `images.<element_key>.url`, custom element `customs.<element_key>.value`; the lobby icon is always
  `lobby_icon_text` and `lobby_icon_image`.
- **Header:** `key`, then every active language code (SKILL.md section 4): the source language first, then the others
  sorted by code.
- **Rows:** one per path of the document - every path stored in `kinoa_inapp_translations_get`; when nothing is
  stored, every path of the in-app from its template and view (section "Field paths from the template"), the lobby
  icon keys and every custom field (`texts.<key>.custom_fields.<name>`, `buttons.<key>.background_image`).
- **Cells:** a text path gets the translation for that language (the usual rules: stored translations kept,
  placeholders, emoji, lengths, the check). Every other path (images, URLs, colors, numbers) gets the source value
  in every column, unchanged. A missing or empty value is `""`.
- **CSV:** UTF-8, comma separated; quote a cell with a comma, a quote or a line break (a quote inside is doubled);
  an empty cell is `""`.

Then return the file summary (result template, "Localization file"). The file is the result: the summary names
it and never repeats its rows.
