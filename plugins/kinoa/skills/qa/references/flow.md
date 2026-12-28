# QA - flow

## Explain the flow first

Read it with `kinoa_flow_get` (`response_format: "detailed"`) and explain each step in plain words, in order:
event (what the user does), condition (which values pass), action (what the user gets) - an action by its item's
name: read each in-app (`kinoa_inapp_get`) and push (`kinoa_push_get`) the actions point to, never only an ID. Also name exit rules,
limits (entry limit, cooldown, flow duration), audience and exclusion flows when set. Example: "Step 1: the user
levels up to level 5 or more -> gets the Level Gift in-app. Step 2: 24 hours after that -> gets the 'Come back for
your gift' push."

## Test type: Flow step test

A test user goes through the flow step by step. Adding works only while the flow is `in_review`, `scheduled` or
`active`, and always puts the user at step 1 (also a user already in the flow). After adding, check the position
with `kinoa_flow_user`.

Flow test users **skip** the audience, the entry cooldown, exclusion flows and "stop new entries". They do **not**
skip flow duration.

## Checks (only those the flow has)

| Configured | Check |
|---|---|
| each step, positive | the operator sends the event with values that meet the conditions: the user moves on (`kinoa_flow_user`) and the action arrives |
| each step, negative | values that do not meet the conditions: the user stays, no action |
| OR conditions | each branch on its own |
| a time condition (Since Last Action) | QA moves the test user to the next step - one line first; the move skips the actions of skipped steps and cannot be undone, so it is a test action with a `⚠️ Irreversible:` line in the plan - or Operations shortens Since Last Action for the test (§8 of SKILL.md) |
| exit rules | a matching event removes the user, a non-matching one does not; each rule |
| entry limit, entry cooldown, flow duration | **not with a test user** (test users skip limits and cooldown): Operations sets the audience to All testers and publishes the flow; the operator uses a user who was NOT added as a flow test user |
| an in-app or push action | its real delivery is checked here; its content with `inapp.md` / `push.md` |

A move: read the moves `kinoa_flow_user` offers, use one complete move with `kinoa_flow_user_op`.

## Why no flow action (while qa-why-no-flow-action is a stub)

Read the flow and the user's position (`kinoa_flow_user`), then say where the user is and what the next step waits
for: the step's event (in history, for a tester), its condition values, a time condition not reached yet, an exit
rule that removed the user, limits (a regular user, not a test user). Name the cause as configuration, Kinoa or
client app (SKILL.md §9). An in-app action that was sent but not shown: check-in-app.

## A check did not work

- The user did not move although the event was sent with passing values: check the event is in history (tester),
  then the condition; nothing explains it: Kinoa Dev with flow, step, user, event and time.
- The event is not in history: App Dev.
- The action's in-app did not show: check-in-app; the push did not arrive: `push.md`.
- An Operations flow change during the test can reset or remove the test user: re-add them on "continue the test".
