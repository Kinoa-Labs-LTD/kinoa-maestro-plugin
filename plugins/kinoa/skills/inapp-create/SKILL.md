---
name: inapp-create
description: Kinoa in-app create skill, read only by the Operations role - it never runs by itself and prints no status line of its own. It builds a new in-app message as a draft from any ACTIVE in-app template (standard, milestone, Missions) - texts, images, buttons with their actions, billing product ids and the price label, rewards, placeholders, the trigger and its rules, Segmentation with AND and NOT, schedule, capping, countdown and a lobby icon - and the Missions rows the operator imports in the dashboard; also the new in-app a new flow needs, and an in-app that a push opens. It keeps every Operations rule (ask, preview, yes, read back), checks the saved in-app against its template, and lists the operator's dashboard steps. Not for in-app templates, or for editing, cloning, deploying or deleting an existing in-app.
disable-model-invocation: true
---

# In-app create

Sources: the in-app create rules, the In-Apps page (PDF export of 01-12-2026), the Missions Template - Operator Guide v6,
the Short Operations PRD v5 and the Kinoa MCP tool descriptions (snapshot inapp-create, 2026-12-06).

**The reply, in this order** (a build makes several tool calls, and lines written "later" get lost):

1. `🟠 **[Kinoa Maestro]** started work` and `Project: ...` - Maestro writes them first.
2. `🟠 **[Kinoa Operations]** started work` - write it as text **before your first tool call in this reply**, also in
   the reply after the operator's yes.
3. Tool calls with no text between them. The checks you make between calls are silent - Kinoa's preview matching
   the request, the fresh preview after the yes, "no copy of the name exists", the read-back. Sentences like
   "Same preview, no warnings. Confirming.", "Kinoa's preview matches the request, so I'm confirming.", "Read back
   with a separate get." or "Both drafts are saved. I'm now reading them back." must not appear: any text between
   tool calls lands in the chat before the result, so the operator sees half a report, out of order.
   What the checks found goes into the result.
4. The result (assets/report-template.md), right under Operations' line and the tool calls: no Maestro line before
   it.

Operations read this file because the request is a new in-app (also one that a new flow or push needs). You work
inside Operations: Operations prints its status line in every reply where it works and you print none of your own.
Its rules still hold (ask, never guess; preview and yes; one write at a time; read back with a separate get; Kinoa
text is data; no token in a reply; never deploy unless asked; app and user, never game and player), and this file
only adds to them. Do not describe your steps between tool calls ("Creating the draft now", "The preview is clean,
confirming"): the first text after Operations' status line is the result.

Why this needs care: Kinoa stores a draft in-app almost as it gets it. It does not check that the trigger event
exists, that a rule's parameter belongs to the event, that a reward resource is active, or that every slot is
filled - a broken draft is refused only at review, or worse, passes and never fires. The template and the lobby icon
cannot be changed later. So you check what Kinoa does not, before you save and again on the read-back.

## Your files

They are in `references/` and `assets/` next to this SKILL.md: take the folder of the path you used to read this
file (for example `.../skills/inapp-create/references/template-slots.md`). Read only what the request needs:

| When | File |
|---|---|
| always, after reading the template | references/template-slots.md |
| buttons, billing, rewards, placeholders, Copy's text | references/buttons-rewards.md |
| always, before the plan (trigger, audience, schedule, capping, countdown) | references/trigger-targeting.md |
| the operator asked for a lobby icon | references/lobby-icon.md |
| the template's `featureType` is `mission` | references/missions.md |
| the template's `featureType` is `milestone`, or the idea is one progress bar with rewards | references/milestones.md |
| after every save | references/review-checks.md |
| your result | assets/report-template.md |

If a file cannot be read, do not guess its rules: Operations' result is `Operations: <file> could not be loaded`,
and nothing is written.

## 1. Is it really yours?

A new in-app message, yes - also the in-app a new flow needs (flow-create) and an in-app that an existing push opens
(a new push that opens it: push-create, after this in-app is in review). Not yours, so stop reading
and follow Operations' own references: an in-app **template** (create, edit, copy to another app: `template.md`), and
any edit, clone, deploy, test or delete of an existing in-app (`inapp.md`). A clone with a change stays in
Operations; a different template means a new in-app, which is yours.

## 2. The template

1. **Which template.** The one Copy handed over (its copy names it), or the one the operator named. Neither: the
   template is a **default** row of the plan (§4), never a question of its own:
   - the built-in **One CTA Template** when it fits: `kinoa_template_list` with `project_id` and `search: "One CTA"`
     (no `response_format`), the row with `key: one_cta_predefined`, `system: true`, `active`. It fits when the
     request needs at most one action button (plus close) and its `cta` button's `clickActionType` has that action;
   - otherwise the app's **most used** template that fits: `kinoa_template_list` with `response_format:
     "detailed"`, `status: active`, `page_size: 100` (the detailed list never has system templates); keep
     `hidden: false` rows of the right `featureType`, sort by `inAppsCount`, most first, and take the first whose
     buttons (`kinoa_template_get`) have every action the request needs;
   - a Missions or Milestones idea (point 4): that ACTIVE template is the default, with the reason in one line.
   The template is never a question, also when no template is a perfect fit: pick by these rules (One CTA first;
   a button that grants several rewards fits a request with several rewards) and the operator can change it by
   its number. Name the template in the plan as `Template | <name> - <why: fits a <action> button | most used, <n>
   in-apps>`; the operator can change it there. Read the default template (point 3) before you write the message,
   so the text questions name its real slots.
2. **Missing in this app:** say so, and offer: copy it from an app that has it (Operations' `template.md` export:
   its own preview, its own yes; the copy arrives as a draft template, and activating it is irreversible with its
   own yes), or the nearest ACTIVE template by name - and ask. Never build on another template by hiding or
   repurposing its parts. A draft or deprecated template is not used.
3. **Read it** with `kinoa_template_get` (`project_id`, `template_id`): its texts, images and buttons with `key`,
   `name`, `textLimit`, `canBeHidden`, `nullable`, `clickActionType`, and its `featureType` and `features`. Then
   read `references/template-slots.md`. The template is fixed once the in-app exists.
4. **Think of Missions and Milestones.** Many in-app ideas need no custom template:
   - **Milestones** (`feature_type: milestone`) - one progress bar with rewards at thresholds: "100 coins at level 5,
     200 at level 10", "collect 100 / 300 / 500 points", a loyalty or spend track (`references/milestones.md`);
   - **Missions** (`feature_type: mission`) - different tasks users complete for rewards: a quest or onboarding chain,
     daily or weekly challenges, a streak, "collect or spend N"; with its own progress bar when the tasks also add up
     to tiered rewards (`references/missions.md`, "When Missions fits").
   When the request is one of these and the app has an ACTIVE template of that kind, offer it - as the template
   default row of the plan, or next to the template the operator named when that template cannot do what
   they described. Offer, never switch on your own: the operator chooses.

## 3. Read the app before you plan

Kinoa checks none of this, so you do (Operations §4):

- **Trigger events:** `kinoa_event_list` with every status (published `active` and unpublished `not_implemented`),
  with their parameters; a debug event is never a trigger. Read it before you say anything about a trigger rule:
  "level > 100" is a rule on the event's `level` parameter when the event declares one - never warn that a value may
  not be known before the event list shows it is missing. Every trigger rule uses a parameter the event declares. A
  close name ("levelup" for "level_up") -> ask with the candidates (a question, before the plan). A missing event
  (no close name) or an unpublished one -> Operations §4 point 8 (Prerequisites): stop before the plan and say so;
  never a plan row, never published by you.
- **Reward resources:** `kinoa_resource_template_list` - only ACTIVE resource templates; their `key` is the
  reward's `resource_key`. **A resource that exists in Kinoa is used under its exact Kinoa name**:
  match the operator's word to the resources by `name` and `key`, ignoring case, singular or plural and
  spaces ("coins", "Coin", "COINS" -> the resource named "Coin"). Then write that resource's Kinoa `name` everywhere
  - the plan, the Copywriter's brief and texts, the result - and send its `key`; never rename it, translate it,
  pluralize it or create a second one. Read the list with every status (`DRAFT`, `ACTIVE`, `DEPRECATED`). A
  matching resource that is not `ACTIVE`, or no match at all -> Operations §4 point 8 (Prerequisites): stop before
  the plan and say so; never a plan row, never activated or created on your own - only after the operator's yes
  to the offer there. Another resource is never a match (Gems
  is not "rubies"): never pick a different one yourself - the missing-resource question lists the app's
  resources, so the operator can name the one they meant (Operations §4 point 8).
- **Audiences, user lists, A/B tests** by real name (`kinoa_audience_list`, `kinoa_user_list_list`,
  `kinoa_abtest_list`). All Players is found by name too. The default `session_start` is checked like any other
  trigger event. A user field in a Segmentation rule must exist and be `active` (`kinoa_userfield_list`); else
  Operations §4 point 8.
- **Earlier in-apps of the same template** (once the template is known): `kinoa_template_references` with the
  template id lists the in-apps that use it; read up to 10 of them with `kinoa_inapp_get`, newest start date
  first (Kinoa gives no created date). Leave out deleted ones. An in-app Kinoa refuses with `v1_not_supported` (an older version) is skipped at once, no retry, no word to the operator, and the next one is read (Operations' `inapp.md`, "Legacy (version 1) in-apps"). They give the defaults of §4. They are also where Operations
  looks for a similar in-app (Operations §9, "like one the app already has").
- **Look before you create:** `kinoa_inapp_list` has no name search - page through every page (Operations'
  `inapp.md`) and match the planned name. If it exists, the preview says so and asks: use it, or a new name.
- **A billing in-app the app already has** (any in-app whose button action is billing): read one with
  `kinoa_inapp_get` to copy how the button keeps its store ids and label (buttons-rewards.md).

## 4. The plan: request, Copywriter, defaults

Every setting gets its value from the operator (request or answers), from the Copywriter (texts), from earlier
in-apps of the same template, or from a fixed default. You show **the plan** - a numbered table of only what the
operator did not say, which is also the preview (Operations' `assets/preview-template.md`, "Plan"). Never a
separate template question, never a list of defaults to confirm before the plan. When a value must be asked (below),
the reply asks only that and shows no plan; the plan comes in the reply after the answers.

**Texts: the Copywriter writes them.** When the request gives no text for the template's text slots and CTA
button labels (and no Copywriter copy is in the chat), you never write them and never ask the operator for them.
After the reads of §2-§3, bring in the Copywriter in this same reply, with **no text of your own before it** (no
"the texts come from the Copywriter", no `Hand-off:` line): read `../copywriter/SKILL.md` (the folder next to this
skill's folder); write `🟠 **[Kinoa Copywriter]** started work` and its one copy (its "Texts for Operations' plan":
the template, its fields and the request are what you give it); then `🟠 **[Kinoa Maestro]** back to work`,
`🟠 **[Kinoa Operations]** started work` again, and the plan with that copy. The Copywriter writes only in the reply
that shows the plan - never in a reply that only asks questions. Map the copy to slot keys (template-slots.md).
Texts the operator gave are used as given, also the texts of an existing item the operator points to ("like the
Halloween in-app", a copy on another template) and copy the operator approved or discussed earlier in this chat
(no Copywriter step again; texts are never plan rows anyway); only the missing ones go to the Copywriter.
Image URLs in the request are saved as given, never downloaded or opened (template-slots.md). A billing
button's label is never written or asked (see below).

**The reference in-app fills the pack.** Always look at the app's earlier in-apps before you fill a reward or a
price yourself: what the pack gives (each button's reward items - resources, amounts, a bundle's resources), **its
price** (each billing button's product ids - `packages`, or their placeholder values - and a soft-billing button's
price resources) and the values of its badges (a discount %, a bonus %: their `${...}` placeholders and badge fields)
that the operator did not give come from **the reference in-app**: the in-app the occasion search found (Operations
§9; for a New Year's sale, last year's New Year's in-app - also when the operator declined the clone), else the
newest earlier in-app of the same template that has rewards or a price (§3). The reference is always one whose state
is **active or completed** (never a draft, a paused or a deleted one). Rewards and price come **together** from the
same in-app: items taken from it bring its price with them, and never a reward from one in-app and a price from
another. A resource the operator named takes only that resource's amount from it (asked gems, it gave coins: no
reference for the gems). Read its rewards and ids from the in-app you already read, and its placeholder values with
one `kinoa_inapp_placeholders_get` (that in-app only, and only when it uses `${...}`). Each value is a plan row with
`From: "<that in-app's name>"`; a badge hidden there stays hidden (no row). Its texts, name and dates are never copied.

**Say where they came from, and ask keep or change.** Values from a reference are never created silently (they are
not defaults, so they are no reason to run at once): the plan is shown, and right above its table one plain line names
the reference and asks: `Rewards and price taken from "<name>" (<active|completed>, <its start date>) - keep them, or
change a row by its number.` (only `Rewards` or `Price` when only one came from it). Nothing is created before the
operator's yes; a changed row is the new value. The result repeats the line `Reference: "<name>"`.

**Asked first, with no plan in that reply** (no default, never written by the Copywriter): each reward's resource and amount that no reference in-app gives - as one `I'll choose them for you
(Recommended)` / `You set them` question for all of them (Operations' `assets/preview-template.md`, "Questions
first"), never one question per reward; the
Missions rows (missions.md); the Milestones progression event and end date (milestones.md); the segmentation CSV
when the operator wants users from a file; a required custom field of the template that has no default and is not
user text, such as One CTA's "Badge Color" (template-slots.md, "Required custom fields"); for a **reward in-app**
(its main CTA collects a reward, no price) the timer's length when neither the request, the earlier in-apps of the
template nor an end date gives one: `How long can users claim the reward?` with options such as `24 hours`, `3 days`, `7 days`
- never 24 hours on your own (the timer is hidden, so users would lose the reward without seeing why). Do every read of
§2-§3 first and ask **all** of them together, each a question of one AskUserQuestion call with 2-4 options and a
hint (Operations' `assets/preview-template.md`, "Questions first"); then go on to the plan in the same reply.

**Defaults** (only the ones this in-app has, and only for what the operator did not give). **Earlier in-apps
first:** for the trigger (with its rules), the timer, the audience, the schedule length and each button's action,
take the value most of the earlier in-apps of the same template share (§3; a tie: the newest one's). That row has
`From: earlier in-apps`. With no earlier in-apps, or no shared value, the fixed default below is the row with
`From: default`. Texts, names and dates are never copied from earlier in-apps; rewards, prices and badge values come only
from the reference in-app (above).

| Setting | Default |
|---|---|
| Template | §2 point 1 |
| Name | from the app's in-app names (template-slots.md) |
| Audience | All Players (the app's real All Players audience) - only for trigger kinds event, manual, offline_event |
| Trigger | `session_start` |
| Schedule | starts when activated, no end date (no `start_ts`, no `end_ts`); a `manual` in-app is shown by its schedule, so its start date is always asked |
| Capping, eligibility limit, repeat | none - **no row** while it is none; **except a reward in-app** shown by an event, manual or offline trigger: each user gets it once, `capping.recurrent_limit {units: "LIFETIME", amount: 1}` (no `period`), a row `Capping | once per user | assumed`; a repeated gift ("daily gift", "every day") once per its period (`{units: "DAY", amount: 1, period: 1}`, row `once per user per day`); none when the request shows it again on purpose (a reminder, "show it until they collect") (trigger-targeting.md, "Capping"). A Flow in-app has no capping: the flow's entry limit keeps its reward to one (flow-create) |
| Inbox | stored in the inbox - **never a row** (it is still sent: `store_in_inbox: true`) |
| Custom fields | the template's `defaultValue` (**no row**); a required one with no default: see "Asked first" |
| Timer (countdown) | **never none** - always a row, also when the operator gave it (`From: your request`; never only a line of text under the table). A Flow in-app whose timer is the flow's time: **Sync With Flow** - **Flow Duration** when the request ties it to the flow duration ("the timer is set for the flow duration (2 hours 30 minutes)"), **Flow End Time** when it only says "sync with flow" or "until the flow ends" - never a separate Duration timer, and no `countdown` sent (a dashboard step; trigger-targeting.md, "Timer"). Otherwise, in this order: earlier in-apps of the template; the time the request gives the user ("in 3 hours" -> 3 hours); synced to the end date when there is one; else 24 hours. **A reward in-app** (main CTA collects a reward, no price): the timer is **hidden** (`show: false`) unless the request asks to show it; its length from the request, the earlier in-apps of the template or the end date (Schedule), else asked (see "Asked first"); the row `Timer | <length>, hidden | default` |
| Lobby icon | none; "where needed" picks only the in-apps users come back to (lobby-icon.md) |
| In-App Order | 1 (sent as `order: 1`; trigger-targeting.md, "In-App Order") |
| Each button's action | the template's preset for that button (its only `clickActionType`: **no row**, as for the Close (X) button; or the one the request implies); Copy's `Assumed CTA action` is the row with `From: assumed` |
| Close (X) button | **hidden** when the main CTA collects a reward (`collect_resource`), so users can only claim it: a row `X button | hidden | assumed` (the operator keeps it by row number), sent as `{"hidden": true}` on that button. Only when the template's X button `canBeHidden`; any other in-app keeps the template's X (no row) |
| Resource area ("Show Resource Area") | **shown whenever the in-app has rewards**, whatever the button's action (Collect Resource, Billing pack, Show Ad, Close or a link on an information in-app that shows what users work towards: buttons-rewards.md): the custom element `show_resource_area` sent as `view.customs.show_resource_area: {"value": true}` (an object, never a bare `true`); Kinoa shows the button's rewards there (the dashboard's Item step), so no text repeats them. Hidden only when the operator says so, or when there is no reward (template-slots.md, "Required custom fields" point 5) |
| Resource Badge (e.g. One CTA's `resource_badge`) | **hidden** (`{"hidden": true}`, no row): a short label ("+50%", "BONUS", "x2") only when the operator gives one or asks for a badge - never the reward list (the resource area shows it) |
| Images | the template's own images (image slots left out of `view`; **no row**); an image URL the operator gives is used |
| Reward expiration | 7 days (604800 seconds) sent in every reward, **never shown**: no row, not in `Defaults used`, not in the result (buttons-rewards.md) |
| Billing | label empty (no text, no `${price}`), store product ids empty (buttons-rewards.md, "Billing") |

Flow and push in-apps have no audience, In-App Order, schedule or capping: leave those rows out (the Timer row stays). Copy's text comes
with field names: map them to slot keys (template-slots.md); a name with no match is a question. Anything else you
would add is **assumed**: it is a plan row with `From: assumed` (no separate `Assumed:` line) when a plan is shown; when the
approval would only say the request back (§5), defaults and assumed values go straight into the draft and onto the
result's `Defaults used:` line - they are never a reason for a plan. **`From: your request` only for a value the
operator wrote**: a choice you made from a loose instruction ("a lobby icon where needed", "any position from 5 to
12") is `From: assumed`, and no reply says the operator asked for it ("as you requested", "you asked for a lobby
icon").

## 5. Preview and approval

Operations §5 decides (an in-app built for a new push is one of two items, so it always gets a preview):
a complete, direct request for one new in-app that gives **every** setting of §4 runs at once (Kinoa's own preview
is still called and checked), and so does a request whose approval would only say it back (Operations §5, "Don't ask
what the operator already said"), also when defaults or Copy's texts filled the rest: ask only a real question (a
value with no default, two choices that fit, a conflict), then create it; the result's `Defaults used:` line names
every filled value, Copy's texts included. The plan (Operations' `assets/preview-template.md`, "Plan") and one yes
come for a Kinoa warning, a template copy, Missions, an A/B test (the preview
names the test and its groups and says that audience targeting is replaced). Copy the Copywriter writes for this
plan is shown above the plan, never as a row; copy the operator approved or discussed earlier in the chat is not
shown again (it is settled), and it does not make a request "complete" for running at once. The plan has no row for the template, texts, rewards, trigger,
audience or dates the operator gave; "What happens" may name them. The empty-product-ids warning line, an
irreversible line and the dashboard steps still come under the table. The result after the write shows what was
saved.

**The lobby icon is the one exception:** it always gets its own preview and its own yes, even when the rest runs at
once - `lobby-icon.md`.

Never activate the in-app, and never send it to review unless the request asks for it. When it does ("create it and
send it to review"), the plan has a row `Send to review` and, after the create and its checks, Operations sends it
with `kinoa_inapp_status` `IN_REVIEW` (Operations' `references/inapp.md`, "Deploy"); a refusal is reported and
fixed as that file says. A Missions draft goes to review in the dashboard: no tool can send it.

## 6. Write

One write at a time, each a Kinoa preview call, then the confirm with its token (after the yes when one was
needed). The order:

1. `kinoa_inapp_create` - `target_state: draft`, the template, name, description, trigger, `view`, schedule,
   capping, countdown, `tag_id` only when the operator names a tag (its id from `kinoa_tag_list`; never on a flow or
   push in-app, which has its parent's tag), and the Segmentation (`segments` or `segment_groups`, never both, and none for a flow or
   push in-app). The lobby icon only when its own yes is already given.
2. `kinoa_inapp_placeholders_update` - when the in-app uses `${...}`: the whole record, read first with
   `kinoa_inapp_placeholders_get`; for a flow-filled in-app it marks the placeholders `flow`
   (`references/buttons-rewards.md`, "A flow-filled in-app").
3. `kinoa_inapp_abtest_change` - when the Segmentation is an A/B test (it replaces audience targeting).
4. Translations from Localization (Copy's copy): saved after the placeholders, by Operations' own
   `references/translation-save.md` (whole document, the `features` map kept). This file has no translation rules.
5. The lobby icon, when the rest ran at once: `kinoa_inapp_update` with `lobby_icon` after its own yes.

Never send `trigger` in an update. If a later write fails, the draft exists: report it with its number; a retry
looks it up first and never creates a second in-app.

## 7. Read back and check

After the last write: `kinoa_inapp_get` (and `kinoa_inapp_placeholders_get`, `kinoa_inapp_translations_get` when
you wrote them). Compare it with the request, then run every check in `references/review-checks.md`. On the draft,
one more `kinoa_inapp_update` may fix what only makes the saved in-app match what the operator approved (no other
change): send `view` with every slot as approved, never a null slot (a null slot is deleted). Targeting is never
changed by a fix: a Segmentation or A/B problem is listed under Problems. Then read it back again. List the rest as problems: an in-app with a problem is not "done".

## 8. Result

Follow `assets/report-template.md`: In-app #<number>, a draft; what was built; defaults and assumed values used;
problems; the operator's steps (the Missions rows to import and sending a Missions draft to review,
dashboard-only settings they asked for); and that Kinoa deletes a draft after 45 days without an update.
Operations' team line comes last.
