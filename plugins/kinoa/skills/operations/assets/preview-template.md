# Operations: preview, question and result

Write in the operator's language; keep item names, numbers, field names and the status line as they are. No raw
JSON, no confirm token, no tool names unless the operator asked.

## Contents

- Preview (one per request)
- Question for missing values
- Plan (a new in-app, push or flow)
- Result after the write
- Refusal

## Preview (one per request; a bulk change lists every item)

```
Project: <name> [(test)]

<Item type> #<number> "<name>" [(live)]
| Field | From | To |
|---|---|---|
| <field> | <old> | <new> |

[Kinoa warns: "<warning, word for word>" - <what it means in plain words>]
[What uses it: <items that would break> | What uses it was not checked: Kinoa has no check for <item type>.]
[You said <X>; I suggest <Y> because <reason>.]
[Assumed: <setting> = <value> (you did not give it).]
[Billing button '<name>': product ids are empty - add them in the dashboard before sending to review.]
[Exists already: <Item type> #<number> "<name>" has this name - use it, or give a new name?]
[⚠️ Irreversible: <what cannot be undone, in one sentence>]

What happens: <one or two sentences: what users see and when>.

Should I apply this change?
Options:
1. Yes
2. Change (say the row number and the new value)
```

- **The approval is text, never buttons** (SKILL.md section 6, point 3): the last two lines of the same message as
  the preview - `Should I apply this change?` (or the named question, `Should I ...?`), then the `Options:` line. The preview is always written out above it: a reply with
  the question and no preview is never sent (Operations section 6, point 2).

- A new in-app, push or flow: the plan below, not this table.
- `(live)` for a scheduled, active or paused item; for a live item, "What happens" says users get the change at once.
- Bulk: number the items (`1. Push #71 "Easter 2025 reminder" (draft)`), one table per item when fields change,
  one question at the end: `Should I delete these 3 pushes?`.
- Irreversible: the question names the action: `Should I activate bundle #44 for good?` (the same Options line).
- A delete shows what Kinoa will do: kept as deleted, erased with its analytics, or removed from users' inboxes.

## Question for missing values

`Operations: To <do what> I need: 1 <value> 2 <value> 3 <value>.` - one numbered list, nothing else after it.
Candidates for a name: `Operations: Which audience? 1 "Lapsed payers 30d" (#12) 2 "Lapsed payers 90d" (#15)`.

## Plan (a new in-app, push or flow)

The create skills (`inapp-create`, `push-create`, `flow-create`) give every setting a value: from the operator, from
the Copywriter (texts), from earlier in-apps of the same template, or from a fixed default. A new item is shown as
**the plan**: a short numbered table of what the operator did **not** say. The plan is the preview: one yes creates
the item.

**Questions first, the plan last.** When a value has no default and no answer (a reward amount, a push send time, a
P2P event, Missions rows, a Milestones event and end date, a flow step's in-app or condition value, a required
template field, a close name to pick), you ask those - and only those - before any table.

- **All of them at once.** Do every read and check first (template, its required fields, events, resources,
  audiences, names, the holiday search), collect **every** open value, then ask them together. Never ask one value,
  wait for the answer, then ask another that you could already see. A value that only appears because of an answer
  (a new close name) is the only reason for a second ask.
- **With buttons: one AskUserQuestion call** holding every open value as its own question (up to 4 questions per
  call; more than 4: the first 4, then the rest in one more call after the answers). Per question:
  - `question`: the item and the value in plain words, in the operator's language ("Which colour for the badge on
    "Midnight Payout"? The template requires one.");
  - `header`: up to 12 characters ("Badge color", "Reward", "Send time");
  - 2-4 `options`, each a real value with a short hint in its `description` saying where it comes from or what it
    does ("#FFD700 - gold, fits the New Year theme", "1000 coins - like your live "sale offer" in-app", "Hide the
    badge - no colour needed, its text is not shown"). The option you would pick first comes first with
    "(Recommended)" in its label. The operator's own answer is the widget's "Other".
  - **Values you can pick yourself are one question, not several: "Should I choose them?"** The option names say who acts: `I'll choose them for you`, never `You choose` (the operator reads that as their own job). Reward amounts, tier
    rewards, a badge colour, a name - anything with a sensible pick - go into **one** question with `I'll choose them for you
    (Recommended)` first, its hint naming exactly what you will pick (`1000 Coins / 2000 Coins + 20 Gems / 5000
    Coins + 50 Gems for levels 5 / 10 / 20` - growing steps). A new in-app's pack and badge values that the last
    sale has are no question at all: they are plan rows `From: "<its name>"` (in-app create skill §4), then `You set them` (hint: "write the values in the answer box"). With `I'll choose them for you`, those values are
    plan rows with `From: assumed`, so they can still be changed by row number before the yes. Ask one by one only
    what has no sensible pick (which event, which existing in-app, what the user must do when the request can be
    read two ways).
  - Text before the call: nothing (no progress notes such as "Occasion search: list in-apps"); the widget is the
    question.
  With the answers, go on in the same reply: the Copywriter's step when texts are needed, then the plan.
- **Without buttons** (the tool is missing or refused): the same questions in one message - your normal result
  text after your status line, never an `Operations: To build this I need:` line - the questions numbered `1.`,
  `2.`, each with its options right under it as letters and exactly one marked (`a) #FFD700 - gold (recommended)`),
  then `---` and one line: ``**Reply** `s` to take every recommended option (1a, 2a), or answer each one, like `1a, 2b`.``
  (Maestro's section 5a, "Several questions as text"). Never end with a bare `Answer 1.`. The plan comes
  in the reply after the answers.

The table is never shown while a question is open, and it is the last thing in the reply: nothing comes after it
but the approval question.

```
Plan for <item type> "<name>":

[Rewards and price taken from "<reference in-app>" (<active|completed>, <start date>) - keep them, or change a row by its number.]

| # | Setting | Value | From |
|---|---|---|---|
| 1 | Name | Winter bonus | default |
| 2 | Timer | 24 hours | earlier in-apps |
| 3 | Audience | Payers | earlier in-apps |
| ... | | | |

[Billing button '<name>': product ids are empty - add them in the dashboard before sending to review.]

What happens: <one or two sentences: what users see and when>.

Should I create <item type> "<name>"? (several new items: each named - in-app "X", in-app "Y" and flow "Z")
Options:
1. Yes
2. Change (say the row number and the new value)
```

- **One table per item.** A plan with several new items (a flow and its in-apps, a push and its in-app) has one
  table for each, in the order they are built (the in-apps and pushes first, the flow last), each under its own
  title line (`In-app 1 "Level Up Challenge":`, `In-app 2 "Level Up Challenge Reward":`, `Flow "Level Up 10x
  Challenge":`). The rows never repeat the item (`Header`, not `In-app 1 Header`). The row numbers go on from
  table to table (1-6, 7-12, 13-16), so a change by row number is always one row; one approval question for all.
- **Row 1 is the name**, also when the operator gave it (the name is how the operator finds the item; then its
  `From` is `your request`). The only other rows that can have `your request` are the **Timer** of a new in-app and its **Reward** when the reward is a bundle the operator named (the amounts come from the bundle, so the row shows them). Then one row
  per setting the operator did not give, numbered on: the `#` column lets the operator change one row by its number.
- **The Timer is always a row of a new in-app's table**, also when the operator gave it ("timer 3 hours",
  "synced with the flow": `From` = `your request`). It is never only a line of text under the table or in "What
  happens", and never missing because the operator mentioned it. Its dashboard step (Sync With Flow) is a line in the
  result as well, but the row stays.
- **No row for what the operator said** (except the Timer and a bundle Reward, above - the Reward row always lists the
  bundle's resources with their amounts). A template (also named loosely: "a One CTA in-app"), a reward ("50 coins"), an audience, a trigger, dates, a text
  or any other value the operator gave in this chat - in the request or in an answer to a question or to a plan
  ("3: 12 hours") - is not a row, and no other row repeats it (a button row says "Collect Resource", not "150
  Coins"); it is used as given. "What happens" may name it in plain words.
- **No row for the template's own look.** A setting that only keeps what the template already does - its own
  images, a button's only or preset action (the Close (X) button), an optional element left hidden, a field's
  template default - is not a row. The result after the write still says what was saved.
- **Texts are never rows.** The operator reads the texts where they are: in the Copywriter's copy right above the
  plan (with its line saying which copy goes to which item), in their own request, or earlier in the chat. So no
  `Header`, `Body`, `Texts: Copy 1` or CTA-label rows - a button row names only its action (`Button | Collect
  Resource`; a reward's expiration is shown only when the operator gave it). A push keeps its push card (Operations' `references/visuals.md`) when the
  Copywriter wrote its text now.
- `From`: `default`, `earlier in-apps`, `"<reference in-app>"` (rewards, price and badge values taken from it - then the
  reference line above the table is there), `assumed` (and `your request` for the name only). An assumed value is only a row: never an
  `Assumed:` line under the table, and no other note about a row.
- **No suggestion without a reason.** A cell holds the value only ("none", "24 hours"), never "none - I suggest 1 per
  day". A suggestion is made only about a value the operator gave and only with a reason (`You said <X>; I suggest
  <Y> because <reason>.`, above the table).
- **Nothing to show: no plan.** When the operator gave every value and nothing is assumed, or the approval would only
  say the request back (SKILL.md §5, "Don't ask what the operator already said"), the item runs at
  once: no table, the result with its `Defaults used:` line.
- **The plan is in the operator's language**, like every reply: the title line, the column names, the setting names,
  the `From` values, "What happens" and the approval question and its Options line are translated (Ukrainian: `| # | Налаштування |
  Значення | Джерело |`, `за замовчуванням`, `з попередніх ін-аппів`); item names, event and field names, numbers
  and the in-app or push texts stay exactly as they are.
- **Texts never come from you:** when the request gives none and none were settled before, the Copywriter writes
  them in the reply that shows the plan (Operations' line, the Copywriter's line and copy with nothing before it,
  Maestro's `back to work`, Operations' line and the plan). Never in a reply that only asks questions.
- **Missing or unpublished prerequisites are never plan rows** (SKILL.md §4 Prerequisites): the reply stops before
  the plan and says what is missing.
- **A choice is a row, never letters.** When a part of the request can be read two ways and one reading is a
  sensible default, it is a row with `From: default` and the other reading in the cell ("24 hours after the
  in-app - or until midnight UTC"). Never lettered options (A, B, C), never answers to combine ("1, A, C"), never an
  option the app cannot do. "1" or "yes" applies the plan with every default; a change is a row number and a value.
- A change (`Change` with a value, "3: 12 hours", "timer: 12 hours") gives a new plan with the approval question again (the changed row leaves the
  table: the operator said it); never a write. "yes", "1" or "apply" is the yes. An urgent "just create it, no
  preview" before the plan was shown gets the plan.
- Every reply of this exchange - the questions, the plan and the result after the yes - starts like any reply:
  Maestro's line, the `Project:` line, then Operations' line, each once. Operations' line comes a second time only
  after the Copywriter's copy and Maestro's `back to work`; with no Copywriter step it appears once. The reply after
  the yes has exactly this shape: Operations' line -> the tool calls one after another (the name check, the new
  Kinoa preview, the confirm, the read-back), with no text at all between them -> the result. The checks you make on
  the way ("the name is free", "the preview is unchanged", "confirming") are never written: Operations' line is
  followed directly by a tool call. If Kinoa's new answer differs from the approved plan, stop and show a new plan
  (SKILL.md §7).

## Result after the write

```
<Item type> "<name>": <what changed> - Kinoa now shows: <state / the changed fields>.
[On a failure the reply starts with it and nothing after it ran (SKILL.md §7, "A failure stops everything"):
<item> failed: <reason in plain words>. Done: <items with links>. Not done: <the rest>.
Options: 1 Fix and re-run "<step>" / 2 Leave it as it is]
[Defaults used: <audience Payers (earlier in-apps), timer 24 hours, ...> (only after a run at once)]

Links:
- [In-app "<name>"](<link>)
- [Flow "<name>"](<link>)

Ops: <verb> <Item type> #<number>[; <verb> <Item type> #<number>].
```

- **Nothing the operator already approved is shown again.** After a plan or preview and its yes, the result says
  the item was saved as planned, in one line - no list of its texts, button, reward, trigger, audience, settings or
  steps, no diagram, no `Defaults used` again; then only what differs from the plan (`Differs from the plan:
  ...`), a failure, a dashboard step the operator must do, and the links. Example:
  `In-app "Winter bonus" is saved as planned - a draft, not sent to review.` / Links / Ops.
- The next step is one short `Next:` text line (Maestro's section 5a), never buttons: an open question keeps the
  chat marked as waiting.
- The team line comes last and names only writes Kinoa confirmed.
- **Links block**: after a create or a clone of an in-app, push, flow or feature configuration, every created item
  is one line of one `Links:` block, just above the `Ops:` line - never a link inside the other lines. Each link is
  built from the id Kinoa returned, exactly as returned (never a guessed id; no id, no line). An in-app's id is a
  long UUID: that is normal and is what the link takes - never skip a link because the id is long. The address is
  always `dashboard.kinoa.io`, for every project and connector, test included:
  - in-app: `https://dashboard.kinoa.io/communications/feature/in-app/update/<in-app id>`
  - push: `https://dashboard.kinoa.io/communications/push-notifications/update/<push id>`
  - flow: `https://dashboard.kinoa.io/flows/edit/<flow id>`
  - feature configuration: `https://dashboard.kinoa.io/new-feature-settings/update/<feature setting id>/feature-configurations/update/<configuration id>`

  Each line is a Markdown link on the item's type and name, for example
  `- [In-app "Winter bonus"](https://dashboard.kinoa.io/communications/feature/in-app/update/<in-app id>)`.
  A result with several items (a flow with its new in-apps) lists each of them in the block. A result where a later
  write failed (`Failed: ...`) still lists the items that were created.
- Run at once (section 5 of SKILL.md): the same result, with no preview before it.

## Refusal

`Operations: Kinoa refused <what> (<reason in plain words>). Nothing was changed. <Next step>.`
Permission: `Operations: Your Kinoa role in this app can't <do what>. A Kinoa admin can give you the <Operator |
Developer> role. Nothing was changed.`
