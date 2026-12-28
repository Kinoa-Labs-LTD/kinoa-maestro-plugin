# Template slots

Sources: the In-Apps page (KW space, PDF export of 01-12-2026), the Kinoa MCP tool descriptions (snapshot
inapp-create, 2026-12-06). In text for the operator say "app" and "user".

## What `kinoa_template_get` gives

`data.template`: `name`, `key`, `status` (use only `active`), `featureType` (`standard`, `milestone`, `mission`),
`features`, and three slot families - `texts`, `images`, `buttons`. Each slot has a `key` (what you send), a
`name` (what the dashboard and Copy show), and its rules:

- `textLimit` - the most characters the text may have (texts and button labels). Count them yourself: Kinoa does
  not check it.
- `canBeHidden` - false means the slot must be filled. A hideable slot you do not fill is sent as `{hidden: true}`
  or left out.
- `nullable` - a text that may be empty.
- `clickActionType` (buttons) - the actions this button allows. Any other action is wrong.
- a required number of reward items on a button, when the template gives one - send that many.
- `size` (images) - the image size the template expects; mention it when you ask for an image URL.
- `customFields` - extra fields on a text, button, image or custom element (and on `features.milestone` /
  `features.mission`), each `{key, name, kind, nullable, defaultValue?, description}`: for example One CTA's
  Resource Badge has "Badge Color" and "Text Color". **`nullable: false` means required**: the dashboard shows
  "Required Field" and the in-app cannot go to review without it. The same holds for a custom element (`customs`)
  with `nullable: false`.

## Required custom fields

Read every `customFields` item (and every `customs` element) of the template. For each field on a slot the in-app
shows (not hidden), the value comes from, in this order:

1. the operator's value;
2. the reference in-app's value (SKILL.md §4, "The reference in-app fills the pack"): a plan row `From: "<its name>"`; an element
   hidden there stays hidden;
3. the template's `defaultValue`, when it is not empty (`From: default`; "Text Color #FFFFFF");
4. for a required field of kind `string` whose description says it is text the user reads: the Copywriter writes it
   with the other texts;
5. **The resource area of an in-app that gives a reward is shown** (the dashboard's "Show Resource Area", the custom
   element `show_resource_area`: Kinoa lists the button's rewards there, the Item step). **Whenever the in-app has
   rewards** - any button with `resources`, whatever its action: Collect Resource, a Billing pack, Show Ad, or Close /
   a link on an information in-app that shows what users work towards - send
   `view.customs.show_resource_area: {"value": true}`, unless the operator said to hide it. No rewards: `false`. **The Resource Badge is not the resource area**: it is a small text for a short
   label ("+50%", "BONUS", "x2"). Never write the rewards into it ("2,500 Coins + 5 Daubers" duplicates the resource
   area). A progress badge the request asks for ("0/5") is a placeholder label, `${progress}/5`, that the flow
   fills (flow-create SKILL.md, "Progress the user must see"). Hide it (`{"hidden": true}`, no row) unless the
   operator gives a label or asks for a badge; then the label
   is the operator's (or the Copywriter's, a few characters), and its required colour with no default is a plan row
   "Badge colour" with `From: assumed` (a plain pick, such as `#FFD700`). Without a reward the rule below applies.
6. a **required** field with none of these (a colour, a code, a number):
   - the element `canBeHidden` and the operator did not ask for it (no badge, no label they named): **hide the
     element** - no question and no plan row (the template's own look); the result says it was hidden and why;
   - the operator asked for the element, or it cannot be hidden: **ask it first, before the plan**, with the field and its
     element named, as one question of the open-values ask (Operations' preview-template, "Questions first"):
     options such as `#FFD700 (Recommended)` - "gold", the operator's own code (Other), and `Hide the element` when
     it can be hidden.

Only a field with `nullable: true` may be skipped: with no value it is left out. A field the operator gave ("#FFD700") or a
template default is used and is not a row. Never send a required field empty, never invent its
value, and never leave it for the read-back to find.

## The `view` you send

`kinoa_inapp_create.view` is a free object - Kinoa checks nothing in it, so build it from the template:

- `view.texts.<key>.content` - the text; `{hidden: true}` for a hidden slot.
- `view.images.<key>` - `{url, kind: "web_url"}` for an image URL (the dashboard's "URL" option). `kind` is one of
  `text`, `web_url`, `local_path`, `addressable`: Kinoa took `"url"` on a create but refused it on the next update
  (a real app, 2026-12-07), so never send `"url"`. Image URLs come from the operator; none given: the default is the
  template's own image (leave the slot out of `view`, a row of the plan). Never invent a URL; art and
  mockups come from the `kinoa-inapp-mockup` skill, never from you.
- `view.buttons.<key>` - `{action, action_link?, label?, packages?, resources?}` (buttons-rewards.md).
- custom fields go inside their slot: `view.texts.<key>.custom_fields.<field key>` (the same under `buttons` and
  `images`); a custom element is **always an object** `view.customs.<key>: {"value": <value>}` (plus `"hidden": true`
  when hidden), also for a boolean: `"show_resource_area": {"value": true}`, never `"show_resource_area": true`.
  Kinoa stores a bare value, but the dashboard then cannot save the in-app (422 `property '/customs/<key>' is not of
  type: object`). An in-app that reads back with a bare custom value (or a reference in-app's view that has
  one) is fixed or copied in the object form: `kinoa_inapp_update` with `view.customs.<key>: {"value": <value>}`.

Every non-hideable text and button slot is in the view, with every required custom field of a shown slot. A milestone in-app also needs its milestone data at create: Kinoa refuses
a view without a `features` entry that holds a non-empty `milestones` array (`milestone_data_required`). The
progression table and milestone view are finished in the dashboard editor (milestones.md).

## Image URLs are values, not something to look at

A background, main or icon image URL in the request (also per-day images a flow puts into a placeholder) is only a
value to save. Never download it, open it, fetch it or ask about what it shows; the texts come from the request or
the Copywriter as usual, and every text slot is filled with them.

**A screenshot of an in-app to rebuild is not a background**: it shows the whole in-app as it should look, so every
visible element is set up, its text included - nothing is hidden because the screenshot shows it.

## Copy's names -> slot keys

Copy writes `- <field name>: <text>` with the template's display `name`. Match each name to the slot with that
`name` and send its `key`. A name that matches no slot, or matches two: ask. Copy's `(empty)` is only allowed
where the slot is `nullable` or hideable.

## Names and description

Name the in-app after the app's existing in-app names (`kinoa_inapp_list`), up to 255 characters. The description
names the team roles and the goal (Operations §8), for example `Kinoa AI team (LiveOps, Copy, Ops). Goal: weekend
sale.`
