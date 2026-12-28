# Flow create: result

Write in the operator's language; names, numbers and the Mermaid code stay as they are. No raw JSON, no token. The links are in the `Links:` block above the `Ops:` line, built from the ids Kinoa returned (Operations'
`assets/preview-template.md`, "Result after the write").

```
Flow #<number> "<name>" - <draft | the clone of Flow #<n>, a draft>; <not sent to review, not started | sent to review | started>.
[Changed: <step / box>: <from> -> <to>]   (for a change)

[<Mermaid diagram, from the read-back>      (only when no diagram was shown before - see below)

1. <event> -> <condition> -> <action> [-> step N]
2. ...]

[Defaults used: ... / Assumed: ...]   (only when no plan was shown before: a run at once)
[New in-apps (always, when the flow created them): In-app #<n> "<name>", ...]
[Not ready: In-app #<n> is a draft - ask me to send it to review.]
[Problems: <each review check that failed, in plain words>.]

Links:
- [Flow "<name>"](https://dashboard.kinoa.io/flows/edit/<flow id>)
- [In-app "<name>"](https://dashboard.kinoa.io/communications/feature/in-app/update/<in-app id>)   (each in-app or push the flow created)

Ops: built Flow #<number>.
```

**Never show again what the operator already approved.** When the plan with its diagram was shown in this chat and
Kinoa's read-back matches it, the result has no diagram, no plain-text steps and no `Defaults used` / `Assumed`
lines: the first line says it was built as planned (`Flow #40 "Level Up 10x Challenge" is saved as planned - a
draft, not sent to review, not started.`). Show the diagram and the steps only when no plan was shown (a run at
once), for a change to an existing flow (the steps as they are now), or when the read-back differs from the plan -
then the diagram from the read-back and one line per difference (`Differs from the plan: step 2 waits 6h, not
5h`). The next step is one short `Next:` text line (Maestro's section 5a), never buttons.

## Mermaid

**Layout:** `flowchart TD` - everything from top to bottom, with **no frames** (no `subgraph`: Mermaid sizes a
frame by what is in it, so steps would differ in size). Each step starts with its title box
`H<n>["Step <n>: <name>"]:::s` (the event group's `name` in Kinoa, "3 sessions"; in the plan, the name you will save;
only `Step <n>` when it has none) - every step has its number. Then the step's boxes go down: title -> Trigger ->
Condition -> Action. The arrow to the next step goes from the step's last box to the next step's title box
(`A1 --> H2`). **Loops are drawn**: a loop or a "Didn't happen" path back is an Action box that says where it goes
(`Back to step 1`, `Back to step 2, 5 rounds`) **and** a dotted arrow from that box to the title box of the step it
goes to, labeled `loop` (`A3 -.->|loop| H1`). Write the loop arrows last, after every forward arrow. Branches
(else-if conditions, OR triggers, several actions) sit side by side under the box they come from; the "Didn't
happen" branch is a dotted arrow from the Trigger box to its Condition box. **Every box is a rounded box `( )`** -
never a diamond `{ }`.
**Short labels** - the colour says what a box is, so a label has no `Trigger:`, `Condition:` or `Action:` word and
no repeat of what the colour or the arrow already says; at most about 30 characters plus a name. Plain text: never
`&nbsp;`, HTML or padding.

| Box | Label |
|---|---|
| Trigger | the event: `level_up`; AND events in one box `session_start + purchase`; OR events, one box each |
| Condition | `No condition`; with a Set Count `10 times`; a rule `level > 20` (with a count `level > 20, 3 times`); else-if boxes `Else if ...`, the last one `Else`; a "Didn't happen" condition `Not within 5h` |
| Action | `In-app: Level Up Reward`, `Push: Comeback`, `Nothing`, `Back to step 1`, `End`; a delayed action `Push: Comeback (after 48h)`, and its arrow to the next step is labeled `at once`, because the user moves on while the action waits |

**Short code** (the operator may copy it): every box gets its colour inline - `:::s` (step title), `:::t` (trigger),
`:::c` (condition), `:::a` (action, also `Nothing`, `Back to step ...` and `End`) - and the diagram ends with exactly
the four `classDef` lines of the example (step title white, Trigger #72B2D0, Condition #E68AA4, Action #CCD817).
No `subgraph`, no `class` lines, no `direction`, no comments, no styles beyond these. Right under the
block, one line: `Blue: trigger, pink: condition, green: action.` (translated like the rest of the reply).

 In the plan, draw it from the plan; in the result, only what the read-back
holds (never an edge back to the same box). Problems: a node label `Problem: ...`. The header (flow name, status,
audience, dates, number of steps) is a text line above the block.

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

The plain-text version always comes with the diagram, because the chat may show the Mermaid code as text.
