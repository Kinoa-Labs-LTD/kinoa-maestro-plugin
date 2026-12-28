# QA - push

## Before a test

The push is not `DRAFT` (a test send needs IN_REVIEW, SCHEDULED, ACTIVE, COMPLETED or DELETED). The test device has
the app, the user logged in, notifications allowed, no opt-out, internet and no Do Not Disturb. Check the user has a
device with a push token (`kinoa_user_summary`): Kinoa accepts a send to a user with no device and it goes nowhere.

## Test types

| What to test | Test type |
|---|---|
| title, message, image, languages, Click Action | **Send Test** (`kinoa_push_test_send`) |
| delivery by trigger: time (in the user's time zone when set), P2P event, flow | **Real delivery with All testers** - Operations sets the audience to All testers |
| limits, cooldown, lifespan | **Real delivery with All testers, never Send Test** |

Lifespan is how long the store keeps trying to deliver, not how long the push stays visible.

**Send Test counts.** A push test send obeys the push's caps and cooldown: a user over a limit gets nothing while
Kinoa still reports success, and each test send counts toward the user's push limits. Before a second test send to
the same user for the same push: warn about this, name the push's limits, suggest a fresh test user, and ask for a
yes (a new preview - never the old approval).

## Checks

- Send Test: title, message and image match; the text is not cut off; each localized language.
- Tap it: the Click Action (open the app, open an in-app, internal link, internal link with in-app). An attached
  in-app opens only after the tap (its checks: `inapp.md`, push section).
- Real delivery: arrives at the scheduled time (user's time zone when set), after the P2P event, or when the flow
  test user reaches the push action.

## Push did not arrive

User history has **no push record**: Kinoa cannot show whether the push was sent, so never blame App Dev from Kinoa
history alone. In order:

1. **Device:** the user has a device with a push token; the device checklist above. A user over the push's limits
   (an earlier test send) gets nothing: expected - suggest a fresh test user.
2. **Configuration:** for real delivery the push is active, the schedule covers the time, the audience includes the
   user, it is not expired.
3. Both fine: Kinoa Dev with the push, user, device and time. (The raw `push_sent` analytics data can show a send;
   reading it is Analytics' work.)

The tap does the wrong thing: check the link is entered right in the push; it is: App Dev.
