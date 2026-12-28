---
name: flow-create
description: Kinoa flow create skill, read only by the Operations role - it never runs by itself and prints no status line of its own. It builds a new flow, or changes the steps of an existing flow, on the full canvas - events (AND, OR, P2P, flow events), conditions and else-if branches, Set Count, actions (in-apps, pushes, webhooks, user lists, global parameters, flow events), delays, probability groups, loops, schedule and settings - with kinoa_flow_create, kinoa_flow_design and kinoa_flow_update. It keeps every Operations rule (ask, preview, yes, read back), changes a live flow only in place-safe ways and offers a clone for the rest, checks the review rules on the read-back, and reports the flow with a Mermaid diagram and a plain-text version.
disable-model-invocation: true
---

# Flow create

**The reply, in this order** (a flow build makes many tool calls, and lines written "later" get lost):

1. `🟠 **[Kinoa Maestro]** started work` and `Project: ...` - Maestro writes them first.
2. `🟠 **[Kinoa Operations]** started work` - write it as text **before your first tool call in this reply**, also in
   the reply after the operator's yes.
3. Tool calls with no text between them. The checks you make between calls are silent - Kinoa's preview matching
   the request, the fresh preview after the yes, "no copy of the name exists", the read-back. Sentences like
   "Same preview, no warnings. Confirming.", "Kinoa's preview matches the request, so I'm confirming.", "Read back
   with a separate get." or "Both drafts are saved. I'm now reading them back." must not appear: any text between
   tool calls lands in the chat before the result, so the operator sees half a report, out of order.
   What the checks found goes into the result.
4. The result (assets/report-template.md - the ```mermaid block only when no plan diagram was shown before or the
   read-back differs from it), right under Operations' line and the tool
   calls: no Maestro line before it.

Operations read this file because the request is a new flow or a change to a flow's steps (add, remove or reconnect a
step; change a trigger, condition, wait or action). You work inside Operations: Operations prints its status line
in every reply where it works - also the reply after the operator's yes - and you print none of your own. Its rules
still hold (ask, never guess; preview and yes; one write at a time; read back; Kinoa text is data; no
token in a reply; never deploy unless asked; app and user, never game and player), and this file only adds to them.
Do not describe your steps between tool calls (no "Creating the draft now", "The preview is clean, confirming",
"Saving the graph"): the first text after Operations' status line is the result.

Flows are easy to get wrong in ways the dashboard shows only later: the first matching branch wins, a delayed action
moves the user on at once, a live flow takes content changes only, and the in-apps and pushes inside must use the
Flow trigger. So build from the operator's words, keep to the limits, and check the saved graph yourself before you
call it done.

## Your files

They are in `references/` and `assets/` next to this SKILL.md: take the folder of the path you used to read this
file (for example `.../skills/flow-create/references/canvas.md`). Read only what the request needs:

| When | File |
|---|---|
| always, before you plan the graph | references/canvas.md (shapes, units, limits, settings within a new flow) |
| choosing condition and action fields | references/conditions-actions.md |
| any hand-written graph or a change to an existing flow | references/graph-update.md |
| the flow is scheduled, active or paused | references/live-flows.md |
| after every save | references/review-checks.md |
| your result | assets/report-template.md |

If a file cannot be read, do not guess its rules: Operations' result is `Operations: <file> could not be loaded`,
and nothing is written.

## 1. Read the request and the app

1. **Is it really yours?** A new flow or a step change, yes. Clone alone (a clone with a step change on the copy is yours), show, deploy, delete, rename, dates,
   description and settings alone (schedule, cooldown, limits, flow duration, exit rules, Segmentation, exclusions,
   A/B tests, tag, a global parameter's start value) are
   Operations' own work (its `references/flow.md`): stop reading this file and follow that. Adding or changing an
   "Update Global Parameters" action is a step change.
2. **Find every name in Kinoa** (Operations §4): the trigger and step events (`kinoa_event_list` with every status; a
   debug event is never used; P2P events in `kinoa_event_p2p_list`; events another flow generates in
   `kinoa_flow_generated_events`), audiences and user lists, in-apps and pushes, webhooks, A/B tests. An exact name
   wins; close names: ask with the candidates. Never invent a name. A resource (currency) that exists is used under its exact Kinoa
   name and key, never renamed and never created again (`../inapp-create/SKILL.md`, "Reward resources"). An event,
   a user field or a resource the operator named that has no match (another one is never a match - never offer
   "use Gems instead?"), or one that is not live (an unpublished event, an inactive user field, a draft resource):
   stop before the plan and say so (Operations §4 point 8, Prerequisites) - never a plan row, never created,
   published or activated on your own - only after the operator's yes to the offer there. Kinoa refuses a flow step on an unpublished event or a deleted user field. **An in-app or push the flow shows that has no
   exact or close match is a new one to create** - never a refusal and never "there is no in-app called X". The
   operator asks for the whole journey: every in-app and push it needs is created first (step 3), and the plan
   shows them all. A quoted name that is also an event's name ("level_up") is still the in-app's name or message,
   not the event.
3. **In-apps and pushes the flow sends** must use the Flow trigger (`kinoa_inapp_get` trigger kind flow; pushes of
   type `FLOW_TRIGGERED`), and an in-app belongs to one flow only (`kinoa_flow_list` with `include_in_apps` shows which flow uses it). A wrong
   trigger, or an in-app another flow uses: ask, never change it as part of the flow build. A new in-app or push the flow needs gets one preview with both items (the new item first, each in its own table - Operations' preview template, "One table per item") and one yes; the result gives
   the in-app block, then the flow block. A new in-app or push the flow needs is built
   first through its create skill (Operations §2: `../inapp-create/SKILL.md`, `../push-create/SKILL.md`), then
   linked. A draft in-app, push or webhook may be linked: the flow then stays a draft and the report names it as not
   ready.
4. **Look before you create:** `kinoa_flow_list` with the planned name (`%` and `_` are wildcards: check the exact
   name). If it exists, the preview says so and asks: change that flow, or a new name.
5. **The current limits and fields:** `kinoa_flow_complexity_limits` (a null limit or a failed call does not mean
   "no limit": use canvas.md's numbers) and, for action fields, `kinoa_flow_action_dictionary`.
6. **For a change:** read the flow with `kinoa_flow_get` (`response_format: "detailed"`). Its status decides the
   path: draft or in review -> any change; scheduled, active or paused -> `references/live-flows.md` first;
   completed or deleted -> change nothing and offer a clone (Operations' `references/flow.md`).

## 2. The plan: request, Copywriter, defaults

**Read the request as a whole.** Words that say what an in-app or push tells the user ("show an in-app 'level up 10
times today and get a big reward'") are its message - the brief for the Copywriter - not settings: "10 times today"
there is what the in-app says, not a capping or a schedule. Never argue with a setting the operator did not give;
when a phrase could be a setting or the message, it is the message, and
the plan row shows how you read it, so the operator can change it by its number. "Give him 1000 coins and 10 gems"
at a step is a new in-app the flow shows with those rewards (button action collect_resource), unless the operator
names an existing in-app. The challenge's information or promise in-app shows the same rewards (on its own button,
whose action stays Close or the link asked, and Show Resource Area on: inapp-create `references/buttons-rewards.md`),
so users see what they work towards.

**Never check what the entry event just changed.** The flow's Segmentation and step conditions are checked after
their event updated the user: a win-back flow entered on `session_start` cannot use an inactivity audience or Last
Login Time (opening the app resets it) - use Previous Login Time (`references/canvas.md`, "An audience the entry
event breaks"), also when the operator names that audience, and say why in the plan.

**As few new items as possible.** Reuse an existing in-app or push when one fits. New in-apps that
would differ only in values - a reward amount, a level, a number in the text, a product id - are **one** in-app with
`${placeholders}`, and each Send In-App action fills them for its step (`placeholders`,
`references/conditions-actions.md`): "promise 1000 / 2000 / 5000 coins at levels 5 / 10 / 20" is one promise in-app
and one reward in-app, not six. A number the flow counts or keeps per user (rounds, a level reached, a score) is a
global parameter (`references/canvas.md`), not an extra step or in-app. Only a different look or purpose (another
template, other buttons) is another in-app. The same in-app with other values **per user group** ("payers get 500
coins, non-payers 100") is one in-app whose Placeholders Configuration table splits the values by a user field
(inapp-create `references/buttons-rewards.md`, "Segmented rewards by a user field": payers = a purchases count of 1
and up) - never one branch, step or in-app per audience. The plan names each in-app once with its placeholders
(`Reward in-app "Level Sprint Reward": ${reward_amount_1} Coins + ${reward_amount_2} Gems`) - the placeholders are the amounts
of its button reward items (every granting button, also the close CTA); a text names them only when the copy does
(inapp-create `references/buttons-rewards.md`); the flow sees only placeholders set to `flow` - when the tools
cannot set that, the plan says so as a dashboard step (same file, "A flow-filled in-app") - and the steps show the values
each one passes (`In-app: Level Sprint Reward (2000 Coins, 20 Gems)`).

**Progress the user must see is a placeholder in the in-app.** When the request has the in-app show progress ("a
progress badge (0/5)", "1/5 -> 5/5", "3 of 5 levels"), the count lives in a global parameter (Update Global
Parameters after each event) **and** is shown through a placeholder: the slot the request names - the Resource Badge
for a "progress badge", else the text that says it - gets `${progress}/5` (the total as a number, or `${target}` when
it differs per user), the placeholder is marked `flow` (inapp-create `references/buttons-rewards.md`, "A flow-filled
in-app"), and every Send In-App of that in-app passes it from the parameter (`sourceType: "GLOBAL_PARAMETER"`, the
first send 0). A global parameter alone is never shown in the app, so never stop at the parameter. The plan row:
`Progress | Resource Badge "${progress}/5", filled from global parameter progress | your request`.

**One in-app shown again with new content must not be Sticky.** When the same in-app is sent more than once in the
flow (a loop, or several Send In-App actions) and its content changes between sends - other placeholder values, a
badge or progress that updates after every `level_up` - a Sticky in-app keeps its first copy and the user never sees
the update. Sticky is its own setting (the dashboard's Sticky toggle; Kinoa stores it as `is_inbox_distinct`), not
`store_in_inbox`. A Milestones or Missions in-app is always Sticky (the dashboard locks it): never plan one to be shown
again with new content - say so instead. Send `sticky: false` for that in-app with `kinoa_inapp_create` (an existing
in-app the flow reuses: `kinoa_inapp_update` with `sticky: false`, in the same preview), with the plan row
`Sticky | No - it is shown again with new values after each <event> | assumed`. Never a dashboard step for it. An
in-app shown once, or again with the same content, keeps Kinoa's default (Sticky on) and gets no row.

**An in-app timer that shows the flow's time is Sync With Flow**, never a separate timer of the same length (it
restarts each time the in-app is shown): the flow keeps its Flow Duration (or end date) and the in-app gets no
`countdown`. "The timer is set for the flow duration (2 hours 30 minutes)" -> Sync With Flow -> **Flow Duration**;
only "sync with flow" or "until the flow ends" -> Sync With Flow -> **Flow End Time**. The Kinoa tools cannot set it,
so it is a dashboard step (inapp-create `references/trigger-targeting.md`, "Timer").

**A timed offer reaches the user only while they are in the app.** An in-app with a timer or a time limit (an
offer that runs out, "24 hours to buy", Sync With Flow) starts its timer when it is sent, and it lands in the inbox
also when the user is offline. So it is never sent by something that happens while the user may be away - a "Didn't
happen" period ("16 hours without a purchase"), Since last Action alone, a delayed action: the user would come back
to a shorter timer or an expired offer. The time rule moves the user on with no action to a step whose event comes
from the app (at least `session_start`), and that step sends the offer; the step keeps the other way out (a purchase
in the meantime goes where a purchase goes, never to the offer). Example - FTD offer 2 after 16 hours without a
payment: step 2 `purchase` -> payer route, `Not within 16h` -> step 3 (no action); step 3 `session_start` -> Offer 2,
`purchase` -> payer route. The plan says it in one line (`Offer 2 | on the first session_start after 16 hours with no
payment - so the user sees it with its full time`). Only when the operator asks to send it at once anyway, do so.

**A global parameter kept from several events** ("keep the coin balance from earn and spend"): each event changes it
in its own way - earn: SET_EVENT_VALUE `extra.previous_coins_balance`, then INCREASE by `extra.value_economy`; spend:
the same SET_EVENT_VALUE, then DECREASE (`conditions-actions.md`). So **each event has its own action box with its own Update
Global Parameters actions**: in design, one entry per event in `alternatives`, each with its `actions` - never a
trigger of several events with one shared action box (one box cannot read two events' fields, and the dashboard shows
it empty). The plan has one row per event (`coin_balance on earn | set from previous balance, + earned`).

**No planned action is saved empty.** Every action in the plan is in the saved flow, filled in. `EMPTY` (Choose
Action on the dashboard) is only for an in-app or push the operator asked to build later, and the report names each
one as still to fill. When design or Kinoa refuses an action, fix it as the refusal says and send again; when it still
cannot be built, save nothing and tell the operator which action and why - never drop it or leave it empty to get the
save through.

**A percentage of a value that changes ("the balance dropped 70% from the start", "below 70% of the initial balance")**:
step 1 saves the start value in a global parameter (`initial_balance`, SET from the event parameter), each later event
updates the current value in another (`current_balance`), and the check is one Compare Parameters on `current_balance`
against `initial_balance` with Operand **Percentage Difference** (`conditions-actions.md`, "Percentage compare"; below 70% of
the start = at least 30% less; "dropped by 70%" = at least 70% less). The number sent is the size of the drop, and the plan's Drop rule row says it in those words ("at least 30% less than initial_balance") with the other reading named, so the operator sees which one is built. The plan's Drop rule row names the Operand. Never `PERCENTAGE_OF`, and never two
fields of one event: that compares one spend, not the balance.

**As few steps as possible.** Branches that then wait for the same event are **one** next step, never a
step per branch. What differs per branch (the target, the reward) is set in global parameters by each branch's
Update Global Parameters action (`target_level` 10 / 15 / 25, `coin_amount` 1000 / 2000 / 5000); the one next step
has one condition comparing with the parameter (Compare Parameters: `level >= target_level`,
`evaluationArgumentSourceType: "ANOTHER_FIELD"`, `fieldSource: "GLOBAL_PARAMETER"`), one Send In-App whose
placeholders come from the parameters (`sourceType: "GLOBAL_PARAMETER"`), and one Didn't happen. Example - levels
5 / 10 / 20 promise rewards for reaching 10 / 15 / 25 within 3 hours: step 1 `session_start` with three branches
(`level >= 20`, `level >= 10`, `level >= 5`, each sets the parameters and shows the promise in-app), step 2
`level_up` with `level >= target_level` -> the reward in-app, and `Not within 3h` -> back to step 1. Two steps, not
four. Plain OR conditions on the level would pay the wrong tier (a user who started at 12 matches `level >= 10` at
13), so the per-user target is a parameter. Before showing the plan, merge every pair of steps that wait for the
same event this way. The same step "N times" (each win shows the chest, 3 times) is **one** step with a link back
to itself (Amount of Iterations N, drawn as a dotted `loop` arrow) plus a link forward to the next step - never N
copies of the step. That is the default reading; copies only when the operator asks for them.

Every setting of a new flow gets its value from the operator (request or answers) or from a fixed default; the
texts of a new in-app or push in it come from the Copywriter, in the reply that shows the plan, exactly as the in-app or push
create skill says ("Texts: the Copywriter writes them": the Copywriter's line and copy, Maestro's `back to work`,
Operations' line again, then the plan) - never written by you, never asked. So a flow with a new in-app whose text the request does not give always has
the Copywriter's step before the plan, also when the operator says "use defaults for everything". Linked art (D1.png ... D7.png) is only a
value for its placeholder: never downloaded, opened or asked about. You show **the plan** - a numbered table of only what the operator did not say, which is also the preview
(Operations' `assets/preview-template.md`, "Plan"; no row for the steps, events, in-apps or rewards the operator
gave, and no text rows at all - the Copywriter's copy above names which in-app each copy goes to), and under the table a ```mermaid diagram of the planned steps, then the
plain-text steps. **The diagram shows every step's structure: Trigger -> Condition -> Action**, a
box each (also `No condition` and `Nothing`), in the form of the result's diagram (`assets/report-template.md`,
"Mermaid": top to bottom with no frames, a `Step <n>: <name>` title box starting every step, short labels with no `Trigger:`/`Condition:`/`Action:`
words, loops drawn as a `Back to step <n>` box with a dotted `loop` arrow, the short colour code and the colour
line under it):

```mermaid
flowchart TD
  H1["Step 1: 3 sessions"]:::s --> T1("session_start"):::t --> C1("3 times"):::c --> A1("In-app: Level Up Challenge"):::a
  A1 --> H2["Step 2: 10 level ups"]:::s --> T2("level_up"):::t --> C2("10 times"):::c --> A2("In-app: Level Up Reward"):::a
  T2 -.-> C3("Not within 5h"):::c --> A3("Back to step 1"):::a
  A3 -.->|loop| H1
  classDef s fill:#FFFFFF,stroke:#999999
  classDef t fill:#72B2D0,stroke:#4A8FB0
  classDef c fill:#E68AA4,stroke:#C9637F
  classDef a fill:#CCD817,stroke:#A3AD0F
```

**Asked first, with no plan in that reply** (no default): what each step does - which in-app or push when the name is not exact (with
the candidates), and every value the operator did not give for a condition (a level, a number of days).

**Defaults** (rows of the plan with `From: default`, only for what the operator did not give):

| Setting | Default |
|---|---|
| Name | from the app's flow names (canvas.md) |
| Audience | All Players (the app's real All Players audience, found by name) |
| Trigger of step 1 | `session_start` when the operator named none |
| Schedule | starts now (the current date and time, UTC, when it is saved), no end date |
| Entry limit | none (no `totalLimit`) - no row; **except a flow that gives a reward** (a reward in-app, a resource or bundle grant): `totalLimit` 1, so a user cannot claim it twice by entering again - a row `Entry limit | once per user | assumed`; another number only when the operator gives one |
| Cooldown, flow duration, exit rules, exclusion flows | none - no row; **except** an exit the request asks for ("users leave on 31 December at 00:00, whatever step"): an exit rule, a row `From: your request` (canvas.md) - the end date alone does not remove users already in a step |
| A time window in the request ("today", "within a day") | flow duration 24 hours from the step's first action (`flow_duration` 1, `DAY`); the cell names the other reading: "- or until midnight UTC (CALENDAR_DAY)" |
| A reward at a step ("give him 1000 coins") | a new reward in-app the flow shows, the reward collected by its button (collect_resource) - never a webhook or a silent grant |

A step change on an existing flow has no plan table: ask what is missing in one numbered list (Operations
§6.4). A pattern seen in an earlier flow is copied only when the request needs it, never as a habit, also when the
operator says "set up like <flow>". Never copy a step condition that repeats an exit rule or the flow's end (a
`time_ms < <end>` on each step): Kinoa checks exit rules before step conditions, so it changes nothing; say in the
plan that you left it out. Anything else you would add (a delay, a limit, a condition the operator did not give) is **assumed**: in a plan it is a
row with `From: assumed`, in an edit preview the line `Assumed: <setting> = <value>`; never straight into Kinoa.

## 3. Plan the graph

Read `references/canvas.md` and write the plan as the plain-text version you will show (numbered steps,
`event -> condition -> action`). Check it against the limits before any call: above a limit, say the limit and save
nothing over it (for example 4 in-apps per In-App Group, 15 probability groups, 30 steps).

Then choose how to build it:

- **`kinoa_flow_design`** (no write) for simple shapes: steps in a row, one trigger per step, AND events
  (`alsoRequires`), OR events with their own actions (`alternatives`), a "Didn't happen" that ends the flow
  (`otherwise`), a loop from the last step (`loopTo`), global parameters. Use `unresolved_mode: "strict"` (the
  default): partial mode silently turns unknown names into No Action. **An entity you already have the id of goes
  in the action's `fields`, not in `targets`**: `USER_LIST` -> `fields: {userListId, actionType}`, `IN_APP` /
  `REMOVE_IN_APP` -> `inAppMessageId`, `MOBILE_PUSH` -> `id`, `WEBHOOK` -> `webhookId`, with no `targets`. Design
  matches a user list in `targets` by its name only, so its id there is refused (`No user list is named '<id>'`);
  this holds also for a list created earlier in the same request. `targets` is only for a name to resolve. After
  that refusal, move the id into `fields` and call design again once - never stop the flow for it.
- **By hand with `kinoa_flow_update`** (`references/graph-update.md`) for everything design cannot express:
  branches to different next steps, else-if conditions in order, one action box shared by several conditions,
  probability groups, Set Count, delayed actions, a loop with Amount of Iterations, a "Didn't happen" that goes on to
  a next step, flow events as triggers, exit rules. Start from the design graph when part of the flow is simple
  (a Set Count on a design graph: add the `counter` to its condition group). Every new id you write is a fresh UUID,
  never `l1` or `step1` (`references/graph-update.md`).

## 4. Preview and approval

Operations §5 decides: a complete, direct request on a flow that is not live and gives **every** setting of §2
runs at once (the Kinoa preview is still called and checked). A new flow with a default gets the plan and one yes,
also on "just create it, no preview". Everything else - something missing or assumed, a live flow, a brief, a deploy, a Kinoa warning
- gets one preview (Operations' `assets/preview-template.md`) and one yes. For a flow the preview also shows:

- the ```mermaid diagram of the planned steps and the plain-text plan (and, for a change, each step from what to
  what);
- the Segmentation that will be sent, groups in words ("Existing Users AND NOT Star League") (canvas.md);
- **the Sticky row** for every in-app the flow sends more than once with new content (a loop, a step after each
  event, new placeholder values or progress): `Sticky | No - ...` - also for an existing in-app the flow reuses
  (its `kinoa_inapp_update` with `sticky: false` is part of this preview). Before you end the reply, check: an in-app
  that is sent again with new content and is saved with Sticky on is a missing change;
- every default (`From: default`) and assumed setting; every draft item linked (not ready);
- for a live flow, what changes in place and that users get it at once.

A new flow is two writes - `kinoa_flow_create` (empty draft with its Segmentation) then `kinoa_flow_update` (graph,
schedule, settings): one preview and one yes cover both. Never send a flow to review and never start it unless the
operator asked for it.

## 5. Write

One write at a time, each a Kinoa preview call, then the confirm with its token (after the yes when one was needed).

- **New flow:** `kinoa_flow_create` with name, description, `segments` and `segment_groups`; then `kinoa_flow_update` with the five
  graph collections, `schedule` (Unix milliseconds), and only the settings the operator gave or approved. If the
  second write fails, the draft exists: report it with its number; a retry looks it up first and never creates a
  second flow.
- **Step change:** `kinoa_flow_update` with all five graph collections, complete, every existing id kept
  (`references/graph-update.md`). Never send `segments` or `segment_groups` with a step change; a Segmentation
  change sends only the part that changes (`segments` or `segment_groups`, each its whole new list).

## 6. Read back and check

After the last write: `kinoa_flow_get` detailed. Compare it with the request, then run every check in
`references/review-checks.md`. On a draft or a flow in review, one more `kinoa_flow_update` may fix what only
makes the saved flow match the plan the operator approved (no other change), then read it back again. On a live
flow, and for any removal or relink, a fix is a new preview and a new yes. List the rest as problems. A flow with a
problem is not "done".

## 7. Result

Follow `assets/report-template.md`: Flow #<number>, its status (a draft, not sent to review, not started), what
was built (no diagram, steps or defaults again when the approved plan showed them and the read-back matches - only
the differences), draft items not ready, problems, and the `Links:` block (the
flow and every in-app or push it created). Operations' team line comes last.
