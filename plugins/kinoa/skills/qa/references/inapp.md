# QA - in-app

Read `triggerKind` first: `event` (this file, all sections), `flow`, `push` or `manual` (external link) - see
"Sent by a flow, a push or a link".

## Test type

| The in-app | Test type | Why |
|---|---|---|
| only the design or the timer changed | **Test Creative** | a test send shows the design; nothing else changed |
| new, or a change to triggers, CTAs, segmentation, capping or eligibility | **Test Functionality** | only the real trigger shows that these work |
| limits over time, schedule, time zone, external link | **Real delivery with All testers** | Test Functionality cannot show them |

**Test Creative** works in every state except `draft` (`send_test_message` in `availableActions`). QA sends the
in-app to the test user (`kinoa_inapp_test_send`). The operator checks design, texts, hidden elements, timer, the
overall look and the art mockup if there is one. A test send skips the trigger, audience, schedule, capping,
cooldown and eligibility, and does not count toward capping. Placeholder values typed for a test send do not prove the real
values work - that is Test Functionality. A test send of an inbox in-app replaces the test user's inbox copy.

**Test Functionality** needs the in-app `in_review` (Ignore Segments and Capping works only then). It has no Kinoa
MCP tool, so give the dashboard steps and wait:

> In the dashboard: open the in-app <name> -> Send Test -> Test Functionality -> add user <id> -> Ignore Segments
> and Capping <ON | OFF>. Say "done" when it is saved.

Ignore Segments and Capping is ON only when segmentation and capping are not tested. Run no check before "done".
Then the operator fires the real trigger in the app.

## Checks (only those the in-app has)

| Configured | Check |
|---|---|
| always | design and texts (Test Creative) |
| each Initial Trigger (`is_initial` true) | fire the event: the in-app shows; history has the event and `in_app_send` |
| a Reminder Trigger (`is_initial` false) | it never delivers the first time: it shows again only a copy already in the inbox. A reminder before any first delivery that shows nothing is **expected** |
| segmentation (`segmentsGroups`) | a user in the audience gets it, one outside does not, even when the trigger fires |
| capping, cooldown | fire until the limit: delivery stops, and comes back only after the cooldown |
| eligibility | claim N times, then it leaves the app and the inbox. Eligibility per Timer resets in the next timer window; Max Eligibility resets only when a recurring in-app starts a new cycle |
| more than one language with a Localization step | check the app language, switch it, delete the copy from the test inbox (a test action), trigger again; check the languages with the longest text |
| Main CTA (by action) | button text = the configuration (or the default when empty). Close: closes, grants nothing. Watch Ad: a full ad grants the items, a skipped ad nothing. Billing: price from the store in local currency; a purchase credits the items; a cancelled or failed purchase shows the unsuccessful message, returns to the offer, grants nothing; Package ID before Discount set: check that price and the discount badge. Collect: grants at once. Soft Billing: price with the currency icon; enough currency is deducted and the items credited; not enough: nothing. Internal Link: opens the right screen, grants nothing |
| Lobby Icon (`lobbyIcon.visible`) | its placement matches the configured Placement |
| placeholders | resolved in the app (not the Default row text) |

**The user outside the audience:** say which user fields would have to change (from `kinoa_audience_get` and the
user's fields) - you change none - or, when segmentation is not tested, offer Ignore Segments and Capping.

## In-app not shown

Decide by the test user's history (the user must be a tester):

| History | Where | Flag |
|---|---|---|
| no trigger event | the app did not send it | App Dev |
| trigger, no `in_app_send` | run Check Availability (audience, capping), count eligibility uses, check Initial vs Reminder and the placeholder Default row (not for a Flow in-app: its placeholders are Flow, filled by the flow). One explains it: configuration (or expected). None: Kinoa | Kinoa Dev with the findings |
| `in_app_send`, no `in_app_received` | Kinoa sent it, the app did not report receiving it | App Dev: "in_app_send at <time> without in_app_received" |
| `in_app_send` and `in_app_received` | the app got it | App Dev, with `in_app_impression`, `in_app_click`, `in_app_close` as evidence of how far the app got |

A limit already reached (Check Availability "Capping is not suitable", an earlier `in_app_send` in the window) is
expected: no escalation; a fresh test user or wait for the window. A did-not-work in-app check goes to check-in-app
(SKILL.md §9) - it runs these steps with Kinoa data.

## Sent by a flow, a push or a link

From the in-app itself only Test Creative is possible; its own triggers are reminders only. Flow placeholders are
typed by hand, so the visual shows those values.

- **Flow** (`flow`): real delivery is tested inside the flow test (`flow.md`).
- **Push** (`push`): Operations sets the in-app's audience to All testers, and the push's audience too (the push
  decides who gets the tap that opens the in-app).
  QA sends a test push, the operator taps it, the app opens and the in-app shows (a dismissed push shows no in-app).
  Then run the event in-app checks a push in-app can have, each only when configured: reminder triggers, capping and
  cooldown, eligibility, localization, Main CTA, Lobby Icon, in-app not shown, Ready for publishing. **No
  segmentation check.**
- **External link** (`manual`): Operations sets the audience to All testers, makes the schedule cover now and
  publishes. The operator opens the link, the app opens and the in-app shows; reminders show it again only after
  that. The link does not open the app: App Dev (deep link).
