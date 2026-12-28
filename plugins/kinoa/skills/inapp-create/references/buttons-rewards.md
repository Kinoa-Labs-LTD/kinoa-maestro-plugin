# Buttons, billing, rewards and placeholders

Sources: the In-Apps page (PDF export of 01-12-2026), the Kinoa MCP tool descriptions (snapshot inapp-create,
2026-12-06), and the dashboard code the ticket links (billing packages and label).

## Button actions

Dashboard words: Close, Link to Web URL (`web_link`, needs `action_link`), Internal Link (`deep_link`, a route in
the app, needs `action_link`), Collect Resource (`collect_resource`, needs rewards), Billing (`billing`), Show Ad.
Only the actions in the slot's `clickActionType`. Each button's action has a default (SKILL.md §4): the slot's only action, or
the action that fits what the in-app is for, among the slot's `clickActionType`. Read the request as a whole, not
one word: a sale, an offer, a pack or a price -> `billing`; a daily bonus, a gift, a free reward, a login or event
reward -> `collect_resource`; an ad for a reward -> `show_ad`; a news or info popup -> `close` (or the link the
operator gives). The plan shows the action with `From: default`, so the operator can change it. A `web_link` or `deep_link` needs its link: the link is
asked. Copy's `Assumed CTA action` is an assumed value: the button's action row has `From: assumed` (no separate
`Assumed:` line under the plan).

## Billing

Each billing button (neither the label nor the product ids are ever asked):

- `packages.android_package_id` and `packages.ios_package_id` - the product ids in Google Play and the App Store.
  The operator's ids are sent when given (an existing billing in-app shows the shape: `kinoa_inapp_get`, its
  `view.buttons`). Not given: send no `packages`, and the preview and the result carry the line
  `Billing button '<button name>': product ids are empty - add them in the dashboard before sending to review`.
  If Kinoa refuses the create without them, report Kinoa's words and only then ask for both ids.
  The ids come, in this order, from the operator, then the reference in-app (SKILL.md §4, "The reference in-app
  fills the pack": its billing button's ids are the price), else they stay empty as above.
  **A segmented billing in-app gets placeholders, and only that one.** Segmented = different users get different
  products from this one in-app (value rows by a user field, or the request says per segment, level, payer type or
  audience). Then the Google field is `${android_package_id}` and the Apple field `${ios_package_id}` - exactly these
  two names, never `${package_id}` or another name - and their values per segment are the placeholder value rows
  (A configured in-app, below), with the reference's or the operator's ids as the defaults. **Not segmented: no
  placeholders** - the real ids go straight into both fields. A flow-filled in-app keeps its own rule (the flow passes
  the ids, "A flow-filled in-app" below) and uses the same two names.
- the label - **empty**: send no `label` for a billing button, and no placeholder (not `${price}`); the app shows the
  store price on its own. Copy's `(empty)` for the button stays empty. Never invent a price. A label the operator gives
  (for example `3,99`) is used as given.

## Rewards

`view.buttons.<key>.resources[]`: `{resource_key, amount, order, body, expiration}`.

- `resource_key` - the `key` of an ACTIVE resource template (`kinoa_resource_template_list`). Kinoa does not check
  it: a wrong key means the reward never grants.
- `amount` - from the operator; ask when missing. Rewards cannot be taken back. In an in-app a flow fills (or one
  reused with different values), the amount is a placeholder with a generic name, never a resource's name: `${reward_amount}`, and with several
  rewarded resources `${reward_amount_1}`, `${reward_amount_2}` in the button's order; with
  the operator's first value as its default row in a reused or configured in-app - a flow-filled in-app has no
  default rows ("A flow-filled in-app" below); the flow's Send In-App action passes each step's value. Kinoa
  takes `"amount": "${reward_amount}"` on a button reward (tested in Cowork); its default row is a number
  (below). If Kinoa still refuses the row, report Kinoa's words - never guess another form.
  **The placeholder is on the items.** What the user gets is the button's `resources[].amount`, so in a flow-filled
  in-app every button that grants the reward - the main CTA and the close CTA when the template gives items on
  close - carries the placeholder as its amount, one resource per rewarded resource (`${reward_amount_1}` Coins,
  `${reward_amount_2}` Gems). The texts need no placeholder: most texts don't name the amount. Only when the copy itself
  shows the amount (`${reward_amount}` in Copy's text) does the text use the same placeholder - never add one to a
  text the copy didn't write. Before the create, check: no reward of this in-app has a fixed number, and any amount
  placeholder in a text is the amount of a button reward.
- **The reward is a bundle** ("the reward: Bundles - Challenge", "give the Winter bundle"): the in-app tools have no
  argument for a bundle, so the bundle's resources become the button's rewards. Never put the bundle's name or key
  into `resource_key`, and never create the in-app with an empty or invented reward.
  1. Find it: `kinoa_bundle_list` with `name` (the words of the request, a dash or an en dash is the same), then
     `kinoa_bundle_get` for its resources. Several bundles fit: ask which one (numbered, with their names). None
     found: stop with `Operations: I can't find a bundle "<name>" - nothing was created.`
  2. Read its resources: `{key, amount}` each. No resources: stop with `Operations: Bundle "<name>" has no
     resources - nothing was created.` A resource whose template is not ACTIVE in `kinoa_resource_template_list`:
     stop and name it.
  3. One reward row per resource on the main CTA, in the bundle's order: `resource_key` = its `key`, `amount` = its
     amount, `order` 0, 1, 2 ..., `expiration` as below. Close CTA: only when the template gives items on close.
  4. The plan **always has** one row for it, although the operator named the bundle (the operator did not say its
     amounts, so they must be seen before the yes): `Reward | Bundle "<name>": <Golden Tickets x2, Daubers x5, ...> | your request`
     (the resource template names, then the amounts). The result lists the same and says the in-app holds a copy of the
     bundle's content at this moment: a later change of the bundle does not change it.
- **An information in-app that shows what users can earn** (the intro or progress in-app of a challenge, a promise
  "reach level 20 for 500 coins") shows those rewards too: the same resources (or their placeholders, in a
  flow-filled in-app) on its main button, the button keeping the action the request gives or its default (`close`,
  `deep_link`, never changed to `collect_resource`), and `view.customs.show_resource_area: {"value": true}` when the
  template has that element. A plan row `Rewards shown | 500 Coins + 5 Gems (shown, not collected here) | your
  request`. Without rewards named in the request, an information in-app has none.
- `expiration` - seconds; **required**. Kinoa takes a reward without it on a draft and refuses it at review. Not
  given: send the default 7 days (`604800`) **without mentioning it**: no plan row, no part of a button row, not on the
  `Defaults used:` line, not in the result, and never "Kinoa requires an expiration" - the operator did not ask for it
  and it is not a choice they need to approve. Say the expiration only when the operator gave one (`From: your request`
  in a plan, or in the result). A change they ask for later ("expire after 3 days") is applied as asked.
- `body` and other optional fields are JSON strings; an empty one is `"{}"`.
- Top-level `resources` on create is only for event triggers on the old backend: use the view's button rewards.

## Placeholders

- Kinoa's own `${name}` fields in a text, a button reward amount or a product id become placeholders. Kinoa
  lists them itself (`kinoa_inapp_placeholders_get`, `placeholders`: name, type, `configuration_type`).
- **The record's shape** (an invented field was refused with "placeholder configuration_type is not
  valid"). `configuration` holds **value rows only**: one object per row, keyed by placeholder name, plus
  `filter: <user field>` columns when the rows depend on a user field (`{"filter: Level": 5, "coin_amount": 1000}`).
  A row never carries `name`, `type` or `configuration_type`. `defaults` is one object keyed by placeholder name - except on a
  milestone in-app, where `defaults` is the row list `kinoa_inapp_placeholders_get` returned: send it back as it came.
  Read the record first with `kinoa_inapp_placeholders_get` and send the **whole** record back:
  - with every `configuration` change, the stored `filters`, `defaults` and `use_ranges` go back exactly as the
    read returned them (changed only when the operator changes them) - Kinoa clears any of them left out, so a
    forgotten `filters` wipes the table's user field;
  - `placeholders` rows are copied from the read: each stored `name` with its stored `type` as given (never a type
    you guess from the value or the name); only `configuration_type`
    changes, and only for the placeholders the change is about. No `placeholders` row list when nothing in it
    changes;
  - **nothing to change, no write**: when the read already shows what you would send (every placeholder already
    `flow` with `configuration: []`, or the same rows), skip the call and say the record is already set.
- **Where a placeholder's value comes from** - only on an in-app a flow shows (trigger Flow). On an event,
  manual, push or offline in-app never mention it (no plan row, no column): the value is the table's. On a flow
  in-app each placeholder is one of three, a plan row per placeholder (`Value source | coins: Flow | ...`):
  - **Configuration** - the Placeholders Configuration table only (`configuration_type: "configuration"`);
  - **Flow** - the flow canvas's Send In-App fills it (`"flow"`, below);
  - **Both** - the table gives the default and the flow canvas may change it. The Kinoa MCP cannot set Both (its
    `configuration_type` takes only `configuration` or `flow`): save the table rows with the placeholder as
    `configuration`, and list a dashboard step `In-app <name>, Items step: set <placeholder> to Both`.
  The request decides: "the flow sets the amount" = Flow; "from the table" = Configuration; "the table's value
  unless the flow changes it" = Both. Not said, and the in-app is shown by a flow that passes values: Flow.
- **A flow-filled in-app** (trigger Flow; the flow's Send In-App passes the values). Only placeholders set to
  `flow` appear in the flow canvas's Send In-App; a `configuration` one (Kinoa's default) is invisible to the flow.
  The dashboard sets every placeholder of a Flow in-app to Flow by itself when its Items step is saved, with no
  value rows and no defaults - the values live in the flow. So:
  - **No defaults, no value rows.** Defaults or rows on a Flow in-app make the dashboard's Items step demand a user
    field ("User Field Identifier is required") and the in-app can't be saved there (Cowork).
  - `kinoa_inapp_placeholders_update` with `placeholders`: one row per stored placeholder (`name` and `type` copied
    from `kinoa_inapp_placeholders_get`, `configuration_type: "flow"`) and `configuration: []`, no `defaults` - none
    of it when the read already shows every placeholder `flow` (no write); read back with `kinoa_inapp_get` (each shows
    `"configuration_type": "flow"`). Then the flow's Send In-App fills every one. Never a dashboard step for it.
- A configured in-app (values by user field, no flow): value rows as above, read first with
  `kinoa_inapp_placeholders_get`. Kinoa refuses rows for placeholders the in-app does not use.
- **Segmented rewards by a user field** ("coins by LTV tier", "skips by level"): the user field's exact `name` from
  `kinoa_userfield_list` (not found: ask, never invent one), then one `kinoa_inapp_placeholders_update` with the whole
  record - never a dashboard step. **One user field only** on a regular in-app (`filters` has one name, whatever the
  Segmentation is): a request by two fields ("by LTV and level") gets one question - which field the rows go by -
  before the plan; only a Missions in-app takes up to 5 (its Items step, each range or exact).
  Ranges (the dashboard's Range Columns box) only for a number field; a text or list field is exact values.
  **A user group in words** ("payers and non-payers", "new and old users", "whales") is turned into a user field
  the project has: read `kinoa_userfield_list` and pick the field that defines the group - payers / non-payers =
  a purchases count (`Purchases count`, payments count, total purchases): non-payers `0 - 0`, payers
  `1 - null`; or the revenue / LTV field (`0 - 0` and above 0) when there is no count. Say which field and why in
  a plan row (`Segmented by | Purchases count: 0 = non-payers, 1 and up = payers | assumed`). No field fits (an
  audience only, such as a "Payers" audience): say so and ask - an audience cannot be a table row:
  - `filters` is a list of field names as plain text (`["LTV"]`, never `[{"name": "LTV"}]`): the row columns are
    built from it. A stored record's `filters` goes back exactly as `kinoa_inapp_placeholders_get` returned it.
  - **Tiers (ranges)** - `filters: ["<field>"]`, `use_ranges: true`, one row per tier with
    `"filter: <field>:from"` and `"filter: <field>:to"` plus every placeholder:
    `{"filter: LTV:from": 0, "filter: LTV:to": 49.99, "coins": 100, "skips": 1}`. Both ends are inclusive and tiers
    must not overlap (Kinoa refuses "Ranges intersect"): "under 50 / 50-200 / over 200" is 0-49.99, 50-199.99,
    200-`null` (`null` = no limit; a whole-number field uses whole numbers: 1-4, 5-9, 10-`null`).
  - **Exact values** ("level 5 gets 1000") - `filters: ["<field>"]`, `use_ranges: false`, rows with
    `"filter: <field>": <value>`.
  - **Use Default** (the dashboard's box): `defaults` is what users in the in-app's Segmentation who fall in no
    row get. Sent (an object with a value for every placeholder) = the box on; left out = off. The operator's
    "everyone else gets ..." turns it on with those values. Not said: one question before the plan - default values
    for users in no row, or no default - never invented values. The plan always has the row
    (`Default (users in no row) | coins 50, skips 0` or `Default | off`). Numbers stay numbers. The plan shows the tiers as a table (field
    range, then each placeholder); the read-back with `kinoa_inapp_placeholders_get` must show the same rows,
    `filters` and `use_ranges`.
- Copy's amount placeholders (`${reward_amount}`) get the operator's amount in their row (not in a
  flow-filled in-app: the flow passes it).
- **A number placeholder gets a number.** A placeholder Kinoa types as a number - every one used as a reward
  `amount`, a count, a level - takes its default (and configuration values) as a JSON number with no quotes:
  `"defaults": {"coin_amount": 1000}`, never `"1000"` (Kinoa refuses the text form). Text placeholders keep strings.
  The tool's own example (`{"reward_amount": "100"}`) is the text form: do not copy it for a number.
- Copy gaps in curly braces (`{price}`, `{discount}`, `{quantity}`, `{end_date}`) are replaced with real values
  before the save, or asked (Operations §8). `{reward}` stays: the app fills it for each user.
- Placeholders that a flow in-app leaves to the flow are filled by the flow, not here.
