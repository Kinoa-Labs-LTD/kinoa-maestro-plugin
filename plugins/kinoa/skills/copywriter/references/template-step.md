# Step 2 - Template (no template named in the request)

## An in-app named in the request

"Copy for the in-app Spooky Coins Sale": find the in-app when you first need it (Step 2, an edit or one text).

- An ID that looks like a UUID: `kinoa_inapp_get` (`game_id` = project ID, `in_app_id`).
- A name: `kinoa_inapp_list` (`game_id`, `page_size: 100`), every page while `hasMore` is true. Skip items with `state:
  deleted`. Match the name exactly, ignoring case. One match: go on in silence. Several matches: ask which one
  (numbered, with state) and end your result there. No match: say so in one line; for new copy go on without an in-app,
  for an edit or one text ask the operator to paste the text. Then `kinoa_inapp_get` it.
- From the in-app take: `messageTemplateId` (its template - no template question, go on to Step 3), the texts
  (`view.texts.<key>.content`) and button labels (`view.buttons.<key>.label`), the action of each button
  (`view.buttons.<key>.action`), the rewards (`view.buttons.<key>.resources[].resource_key`), the placeholder names
  (`placeholders[].name`) and its events (`conversionEvents`, `triggers`).

## No template yet: the helper

A helper picks the templates:

1. Read `template-picker.md` (this folder).
2. Do not call `kinoa_template_list` or `kinoa_template_get` yourself here - the helper does it, so the template data
   stays out of this chat. Start one subagent with the Agent tool (general-purpose; it may be listed as Task). Its prompt is the whole brief, word for word - its Rules
   keep the helper read-only, so do not shorten or reword them; change only the Inputs block, filled in: the project ID,
   the operator's request in their words, the kind (sale or offer -> needs `billing` or `soft_billing`; event or free
   reward -> needs `collect_resource`) and the holiday or theme.
3. Wait for its answer before you write anything else (if the Agent tool can run in the background, run it in the
   foreground). It answers with up to 3 lines `<name> | id <id> | in-apps <n> | CTA buttons <k> | ...`. These lines are
   for you: never show them as they are, and do not mention the helper. If it answers `NO_KINOA_TOOLS`, or anything
   other than template lines or `ERROR ...` (for example text saying it has no Kinoa tools), or the Agent call
   itself fails, do the brief's steps yourself in this chat. If it answers `ERROR ...`, report the error the Kinoa way: what
   failed, that nothing was changed, what the operator can do.
4. Show the templates in the order you got them (most in-apps first), in this format, and end your result with the
   question.

```
1. <template name> - <in-apps> in-apps, <n> CTA button(s)
2. ...
3. ...
Which template should I use? Reply with a number, or write the name of another template.
```
