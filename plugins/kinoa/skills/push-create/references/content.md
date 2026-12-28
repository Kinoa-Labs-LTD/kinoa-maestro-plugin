# Content: texts, language, tap action, placeholders

Sources: the push create rules and the code they link (PushContentLimits, PlaceholderLengthUtils), the Kinoa
MCP tool descriptions (snapshot push-create, 2026-12-07). In text for the operator say "app" and "user".

## Platforms and texts

`configs.ANDROID` and `configs.IOS`, each with `configsPerLanguage.<default language>.{title, text}`. Both platforms
always get the **same** title and text; one platform only when the operator asks for it.

- The language is the project's default language (`kinoa_language_list`), also `default_language_code`. Write the
  texts the operator gave in that language as given. Translations come later from Localization (a next request,
  once the push exists). Leave `localizedFieldNames` out: Kinoa fills it.
- **Limits:** title at most 65, text at most 110 on both platforms (Android allows 240; you keep 110 so the push
  reads the same everywhere). Count in UTF-16 units - most emoji count 2, some 4 or more - and leave `${...}`
  placeholders out of the count. Kinoa does not check these limits.
- Over a limit: say the limit, offer a shorter text, and save nothing before the operator's yes (or their own
  shorter text). The operator's exact words are never cut silently.
- Copy gaps in curly braces (`{price}`, `{discount}`, `{quantity}`, `{end_date}`) are replaced with real values
  before the save, or asked (Operations §8). `{reward}` stays: the app fills it.
- Images, icon, color, sound: only when the operator gives them. Never `bannerImage` (Kinoa refuses it).
- Extras (`extras[] {name, value}`, names unique): only when the operator gives them.

## Tap action (`clickAction`, the same on both platforms)

- `OPEN_THE_APP` - the default ("opens the app"), named in the result.
- `TRIGGER_IN_APP` with `clickActionParams.inAppId` - an in-app with trigger kind push, at least in review
  (SKILL.md §2). Kinoa refuses a draft in-app at the confirm.
- `DEEP_LINK` or `LINK_TO_WEB_URL` with `clickActionParams.webLink` - the URL always from the operator.

## Placeholders (`configs.<platform>.fields[]`)

Kinoa refuses a text whose `${name}` has no definition in `fields`, so every `${...}` gets one, on both platforms.

- **Common** (`placeholderType: COMMON`) - only in an event push, and only for a field the triggering P2P event has
  (`kinoa_event_p2p_list` detailed). Example: `${attacker_name} attacked your castle` on `castle_attacked`.
- **Personalized** (`PERSONALIZED`) - only when the operator names the user field (`kinoa_userfield_list`); the
  placeholder takes the user field's name.
- **Scheduled and flow pushes:** no common placeholders. A text like `${reward_amount} coins are waiting` gets a
  question for the real amount; the saved text has the number.
- A required placeholder with no value means that user gets no push: give a `default` when the operator gives one.
