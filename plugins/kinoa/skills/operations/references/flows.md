<!-- Copy of kinoa-liveops v1.16.1 skills/kinoa-liveops/flows.md (Kinoa-Labs-LTD/kinoa-liveops-plugin-src @ af8af6e), kept by Operations. In text for the operator say "app" and "user". -->

# Flows: dashboard words

Read this when you change or explain a flow. Where it differs from the Kinoa tool descriptions, the descriptions win. Event names below are examples: use the app's own.

## Dashboard words

| Word | What it means for the user |
|---|---|
| Didn't happen | A timer starts when the user reaches the step. If no branch of that event passed in time, this branch runs. An event that fails its conditions counts as not happened. Good for reminders and win-back. |
| Since last Action | A window counted from the action that brought the user here. Modes: "On the next specific day" (day 1 is the next calendar day), "After x calendar days" (any time from that day on), "Time passed" (days, hours, minutes, seconds). The step's event inside the window: the regular branch runs; outside it: this branch runs. |
| Set Count | The user moves on only after the event happened N times. "On the 3rd win, show a bonus." The count restarts if the user re-enters. |
| Compare Parameters | Two values against each other, such as event level against a stored starting level. |
| Probability Group | A random split into groups that add up to 100%; a group can have no action. A new draw on every pass. It does not measure results: for that, use an A/B test. |
| Delayed | The action waits, but the user moves to the next step at once. The next step's timers already run. |
| Cumulative action | What happens when the event repeats while an action waits: send only the first, only the last, or all (default). |
| Amount of Iterations | On a link back to an earlier step: how many times the loop repeats. Link forward too, and the user moves on after the last repeat. With no number set, the loop has no limit. |
| Global parameters | Whole numbers, 0 or greater, kept per user. They reset to the starting number when the user re-enters. |
| Exit rules | Events that remove the user from the flow at once, such as a payment. |

## Caps

A cap or cooldown the brief gives to an in-app goes on that in-app only. Put a cooldown or limit on the flow only when the brief asks for one, like once per user; otherwise it is assumed: preview it first.

## Turn off a branch on a live flow

Set its condition to Exclude Segment "All Players" (the app's real All Players audience, found by name; the kinoa-liveops copy said "All Users"). Nobody matches, so the branch stops running. On a live flow you can edit what is inside a box, but not remove branches or steps.

## Recipes

- Offer with a reminder: level_up, level over 20, sends the offer. Next step: purchase sends a thank-you; Didn't happen on purchase after 1 day sends a push.
- Every 3rd match: win_match with Set Count 3 sends a bonus chest.
- Progress since entry: step 1 stores the level in a global parameter. Step 2: level_up where event level is greater than the stored one gives a reward.
- Daily reward, 5 times: daily_login sends the reward and links back to itself with Amount of Iterations 5, and forward to a "streak complete" step.
