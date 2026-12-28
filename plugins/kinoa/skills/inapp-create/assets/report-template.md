# In-app create: result

Sources: the in-app create rules (report) and the dashboard code they name (45-day draft clean-up).

Write in the operator's language; names, numbers and texts stay as they are. No raw JSON, no token. The link is in the `Links:` block above the `Ops:` line, built from the id Kinoa returned (Operations'
`assets/preview-template.md`, "Result after the write").

```
In-app [#<number> ]"<name>" - a draft, not sent to review, not active. Template: <template>.
[Only when no plan was shown before (a run at once):] Built: <trigger and its event(s)>, <audience or "Segmentation from the flow/push">, <dates>, <buttons and rewards in
one line>.
[Defaults used (only after a run at once): <audience Payers (earlier in-apps) | trigger session_start | timer 24 hours | X button hidden | texts by Copywriter | ...>. To change one, tell me.]
[Assumed: <setting> = <value> (approved in the preview).]
[Billing button '<name>': product ids are empty - add them in the dashboard before sending to review.]
[Lobby icon[: placement <n>, only when the operator gave a number or a range (its lowest)] - to remove it later, turn it off in the dashboard.]
[Problems: <each review check that failed, in plain words>.]

Your steps in the dashboard (the Kinoa MCP cannot do them):
1. [Add the App Store and Google Play product ids to the billing button '<name>'.]
2. [Missions: set <n> mission sets, export the Missions file, paste the rows below, import it.]
3. [<a dashboard-only setting the operator asked for, such as conversion events>.]
4. [Missions only: send the in-app to review.]

[Missions rows: one table per set, then the Progress Bar table.]

Kinoa deletes a draft automatically after 45 days without an update.

Links:
- [In-app "<name>"](https://dashboard.kinoa.io/communications/feature/in-app/update/<in-app id>)

Ops: created In-app #<number> (draft)[; saved placeholders; saved <langs> translations; added the lobby icon].
```

Only the steps that apply, numbered in order. A dashboard-only setting appears only when the operator asked for it.
