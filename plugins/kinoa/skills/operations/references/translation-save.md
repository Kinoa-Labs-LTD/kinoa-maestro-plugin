# Saving Localization's in-app or push translations

Read this only in the reply that answers yes to Localization's save question ("Save these translations? 1 Yes 2
No", also the live variants), or in the reply after the yes to the in-app create skill's preview for Copy's copy
saved into a new in-app: there the Changes are Localization's copy translation lines (`<code> | <field name> | <text>`),
with each field name mapped to its slot key as the in-app create skill did for the default language. The summary above in the conversation is what the operator approved: work from it,
never change it. A no: write nothing (Maestro answers "Translations not saved.").

## The summary you save

Localization's summary has a team line, an approval mark (`no-approval` for a draft, `needs-approval` for a live
item), a `Document:` line naming the item and its languages, and the Changes: one line per field path and
language with the new text. Copy each text exactly as it is - placeholders, emoji, punctuation and spaces.
A large summary has its Changes in an approval file (`Changes: <n> texts in <m> languages, in <file>.csv`): read
that file and save its rows (`language`, `field`, `translation`) as the Changes lines. If it cannot be read, or its
rows differ from what Localization wrote in this chat, do not save: say so and ask Localization's summary again.

## Before the save

1. Read the item again: `kinoa_inapp_get` and `kinoa_inapp_translations_get` (in-app), or `kinoa_push_get` (push).
2. Compare with the summary: the state (and so the mark), and the stored texts the summary said it kept or
   replaced. If something changed (the item went live, someone saved other translations, a source text changed),
   do not save: show what changed as a new preview (`assets/preview-template.md`) and ask again.
3. A yes covers only this save. If the request also asked to activate, schedule or change something else, that
   step gets its own preview and its own yes after the save.

## In-app

`kinoa_inapp_translations_update` (`translations`) **replaces the whole document**: send every language that is
stored now plus the new ones, **and the `features` map** as stored (an absent features map turns all feature
localization off). Placeholders in the texts must exist on the in-app.

## Push

There is no push translations tool: use `kinoa_push_update` with the **whole `configs`** from the re-read push plus
the Changes lines: both platforms (Android and iOS), every language (stored and new, in `configsPerLanguage`), the
placeholder `fields`, the click action, and each language's image, icon, color and sound. Different localization
toggles per platform are refused. Leaving `fields` out loses the push's placeholders.

## Write and read back

Preview call, then confirm (SKILL.md section 7) with exactly the preview call's arguments - copy them, never rebuild
`configs` between the preview and the confirm; a refused confirm is not retried in this reply (`Re-run only ...?`); then read the translations back (`kinoa_inapp_translations_get`
or `kinoa_push_get`) and show them: one line per language with the saved title / text, and a note for any text
that differs from the summary. Team line: `Ops: saved <languages> translations of In-app #<n>.`
