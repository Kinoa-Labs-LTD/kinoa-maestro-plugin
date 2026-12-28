# Test plan template

Fill it in the operator's language (item names, tool names and event names stay as they are). Leave out every line
that does not apply; never list a check for a setting the item does not have.

```
**Test plan: <item name>** (<item type>, <state>, ID <id>)
Test user: <user id> (<tester | not a tester: history checks not confirmed by Kinoa>)

Test type: <Test Creative | Test Functionality | Flow step test | Real delivery with All testers> - <one line why>

Before the checks:
- <a dashboard step, for example: add user 123 in Send Test -> Test Functionality, Ignore Segments and Capping ON>
- <an Operations change, for example: Operations sets the audience to All testers - why>

Checks (one at a time; after each one I ask "1 Worked / 2 Did not work"):
1. <check> - <what you do in the app, what you should see>
2. ...

Test actions I run (this approval covers each one once):
- <action> on user <id>
  ⚠️ Irreversible: <what cannot be undone, for example: a real delivery to the device; a second send needs a new yes>

Cleanup at the end (asked separately): <remove the test user / delete the tested copy from the inbox / dashboard step>

Should I start this test (<the test actions in a few words, for example: 1 test send to user 123>)?
Options:
1. Yes
2. Change
```

The question names the test actions (conventions: the approval question names the action). With no test action:
`Should I start this test (no test action, only checks)?` (and the Options line).

Irreversible lines: every test send ("a real delivery to the device; it cannot be called back"), a push test send
("also counts toward user <id>'s push limits"), a flow move ("skips the actions of the skipped steps; cannot be
undone"), an inbox delete ("the copy cannot be restored"), removing a flow test user ("also clears the user's flow
state; it cannot be restored"). Warning lines without ⚠️: adding a flow test user ("puts user <id> back at step
1"); adding a feature configuration test player ("takes user <id> off the other configurations of the same setting
version while the test runs").
