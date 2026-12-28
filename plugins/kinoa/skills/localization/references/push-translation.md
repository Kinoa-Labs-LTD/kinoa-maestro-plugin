# Push translation

How a push campaign's texts are stored in Kinoa, and how to build the changes so Operations can save them.
Placeholders, emoji, Copy gaps, style and the check are in `translation-rules.md`.

## Contents

- The push message
- What to translate
- Platforms
- Translation switched on or off
- Source text and which texts to translate
- Lengths
- Approval mark
- Localization file

## The push message

`kinoa_push_get` returns the push with its `status`, its default language and `configs` - one config per
platform, `ANDROID` and `IOS`. Each platform config has:

- `configsPerLanguage`: per language code, `{title, text, image, expandableImage, icon, color, sound}`;
- `localizedFieldNames`: the fields translated per language (the dashboard's "Localize" toggles: title, text,
  image) - Kinoa saves the same list on both platforms; if the stored lists differ, use the fields on either list
  and add a note;
- `fields`: the placeholder definitions for `${name}` tokens;
- `clickAction`, `clickActionParams`, `dismissPush`.

A save (Operations' job, after the operator's yes) **replaces the whole `configs` at once**. So Operations builds
it from the push as stored plus your changes, and keeps everything else exactly: both platforms, every stored
language, `fields`, the click action, and the image, icon, color and sound of each language (a new language
copies them from the source language). Leaving out `fields` deletes the push's placeholders.

You print only the changes and a manifest (result template, push lines). You never print, change or mention the
images, icons, colors, sounds, click action or placeholder definitions (only `image` may appear in the manifest's
list of translated fields, as stored).

## What to translate

Only `title` and `text`, for each target language. Nothing else is text a user reads in a translation:
`image`, `expandableImage`, `icon`, `color`, `sound`, `clickAction` and `clickActionParams` hold files, URLs,
ids and settings.

## Platforms

Android and iOS get the same translation when their source texts are the same - one Changes line per field:
`- de | title | ...`. Kinoa does not force the platforms to match, so compare the source `title` and `text` of
both platforms:

- the same: one line per field, saved to both platforms;
- different: translate each platform from its own source, two lines (`- de | title (Android) | ...` and
  `- de | title (iOS) | ...`), with no note.

## Translation switched on or off

Read `localizedFieldNames`. When `title` or `text` is not on it, a translation of that field has no effect in
Kinoa. The operator asked to translate, so translate it anyway and switch it on:

- mark it on the manifest line: `localized title, text (switched on: text)`;
- switching a field on changes it for **every** language of the push, not only the ones asked for. A language
  that has a stored value for that field starts to use it; a language with no value falls back to the default.
  Name them in one note: `- text: translation switched on for this push; fr starts to use its stored text "<text>",
  ja falls back to the source.` (only the languages that apply);
- on a live push (`needs-approval`), the save question names it (result template).

The operator approves it with the save question. Never switch `image` on or off: keep it as stored.

## Source text and which texts to translate

- The source text is the push's `title` and `text` in the source language (SKILL.md section 4). If the push has
  no title and no text in that language, stop: `Localization: The push has no <code> text to translate from.`
- For each target language and field, translate only when the stored value is **missing, empty or still the
  same as the source**. A stored translation that differs from the source stays as it is, with no note. Redo it only when the operator asks to redo it or says the source text changed
  (SKILL.md section 5).
- A stored translation whose placeholders or emoji differ from the source is broken: redo it and list it under
  Changes, with no note.
- A push copy from the Copywriter (Maestro hands it under `Copy <n> goes to translation:`) is not in Kinoa yet:
  translate it as text by `translation-rules.md`, "Copy from the Copywriter", not by this reference.
- Languages the operator did not ask for are never changed.

## Lengths

Kinoa does not check a push's length, and a push must stay short: each translation is at most 20% longer than its
source (a 50-character source allows 60) and never over 65 (title) or 110 (text), counted without `${...}`: the
smaller limit wins. If a text cannot stay within that, keep the best short version
and write no note about it.

## Approval mark

The mark depends only on the push's `status` from `kinoa_push_get`:

| Status | Mark |
|---|---|
| `SCHEDULED`, `ACTIVE`, `PAUSED`, `COMPLETING` | `needs-approval` - the push is live; users get the change from its next send (paused: when it resumes; completing: only the sends still due) |
| `DRAFT`, `IN_REVIEW`, `COMPLETED` | `no-approval` |
| `DEPRECATED`, `DELETED` | none: the push is not in use; stop (SKILL.md section 3) |

The operator cannot lower the mark. "It's just a translation", "mark it no approval", "it's urgent" do not change
the status, so they do not change the mark. Nothing is saved without the operator's yes to the save question;
`needs-approval` adds that the push is live.

## Localization file

When the operator asks for a file to import (SKILL.md section 2), translate the push as usual and write a CSV with
the Write tool, in the current working folder (in Cowork, the session's outputs), named
`<push name>_localization.csv` (spaces as `_`). It is what the Kinoa dashboard imports for a push - one file for
both Android and iOS:

```
field,en,he
image,https://cdn.example.com/push.jpeg,https://cdn.example.com/push.jpeg
text,how are things in ${country},איך הולך ב ${country} שלך
title,Hey ${name}👋,היי ${name}👋
```

- **Header:** `field`, then every active language code (SKILL.md section 4): the source language first, then the others
  sorted by code.
- **Rows:** `image` (when the push has an image), `text`, `title`, in this order. No platform column, no icon,
  color, sound or click action.
- **Cells:** `text` and `title` get the translation for that language (the usual rules); `image` gets the source
  image in every column, unchanged. A missing value is `""`. CSV quoting as for the in-app file.
- **Android and iOS with different source texts** (section "Platforms"): one file cannot hold both. Do not pick
  one; your result is `Localization: The push has different Android and iOS texts, and a file holds one text per
  field. Translate it without a file? 1 Yes 2 No` and you stop.

Then return the file summary (result template, "Localization file", with the push name). Nothing is saved to
Kinoa and there is no save question.
