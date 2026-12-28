# Push create: result

Sources: the push create rules (report).

Write in the operator's language; names, numbers and texts stay as they are. No raw JSON, no token. The link is in the `Links:` block above the `Ops:` line, built from the id Kinoa returned (Operations'
`assets/preview-template.md`, "Result after the write").

```
Push #<number> "<name>" - a draft: not sent to review, not scheduled, not sent.
[Only when no plan was shown before (a run at once):] Built: <type>; title "<title>", text "<text>" (no counts), Android and iOS, <language>; tap: <opens the app |
opens In-app #<n> | <link>>; <audience / user list / A/B test / "from the flow">; <send time with its zone and date |
"sent by the flow" | "on <P2P event>">[; repeat <...>].
[Defaults used (only after a run at once): name | audience All Players | a push sent on a schedule | a tap that opens the app | UTC (only when the request gave no time zone) | no repeat | no cap, cooldown or lifespan | the app's default language | no conversion event - only the ones used.]
[Assumed: <setting> = <value> (approved in the preview).]
[Local time: each user gets it at <time> their time if the app sends user time zones to Kinoa, otherwise at <time> UTC.]
[Problems: <each review check that failed, in plain words>.]
[Before scheduling: In-app #<n> must be active or scheduled.]
[Next: <the real next steps in words, for example: say "schedule it" to send it to review and schedule it, or ask me to translate it.> - text, never buttons (Maestro 5a).]

Links:
- [Push "<name>"](https://dashboard.kinoa.io/communications/push-notifications/update/<push id>)

Ops: created Push #<number> (draft).
```

A push that opens a new in-app whose review Kinoa refused ends at the in-app instead: `In-app #<n> is still a draft:
Kinoa refused to send it to review (<what it names>). The push is not created.`
