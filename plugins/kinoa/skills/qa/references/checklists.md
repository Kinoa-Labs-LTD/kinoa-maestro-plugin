# QA - Ready for publishing and cleanup

Show the checklist of the item's type with each line marked `✅` (worked), `❌` (did not work), `⏸` (not run) or
`—` (not configured, with the reason). The item is called ready to publish only when every configured line is ✅.
Publishing is Operations' work.

## In-app (by event)

- visual passed (design, texts, timer)
- trigger works (history shows the right trigger event and time)
- Main CTA works
- placeholders resolved
- inbox matches the configuration
- segmentation, capping and cooldown, eligibility, localization, lobby icon - each when configured
- test data cleaned (cleanup below)

## In-app sent by a flow, a push or a link

- visual passed; delivered through the flow, the push tap or the link
- the push in-app checks that are configured (reminders, capping and cooldown, eligibility, localization, Main CTA,
  lobby icon)
- test data cleaned
- **Reminder:** Operations sets the audience back to the real target before launch (when it was All testers).

## Flow

- every step moves forward and stays put as expected
- every action delivered
- exit rules tested (when set); limits, cooldown and duration tested (when set)
- test user removed
- **Reminder:** Operations must set the audience back to the real target before launch.

## Feature configuration

- JSON right for each row
- the app uses the values
- segment move checked (when segmentation is used)
- test players removed

## Push

- received on iOS and Android
- content right; each localized language
- Click Action right; an attached in-app opens only after the tap
- schedule or flow delivery
- advanced settings (limits, cooldown, lifespan) checked when set
- **Reminder:** Operations sets the audience back to the real target before launch (when it was All testers).

## Cleanup

After each test - also one that stopped - so the next test starts clean. These are test actions on the test user
only; show them as one preview with a yes first:

- flow: remove the test user (`kinoa_flow_test_user`, `op` remove) - `⚠️ Irreversible: it also clears user <id>'s
  flow state, which cannot be restored`;
- feature configuration: remove the test player (`kinoa_feature_config_test_player`, `op` remove);
- in-app: delete the tested in-app's copy from the test user's inbox (`kinoa_user_inbox_delete` with only that
  copy's `uuid` from `kinoa_user_inbox`) - `⚠️ Irreversible: the copy cannot be restored`. Never other copies, never
  the whole inbox;
- in-app Test Functionality: a dashboard step - open the in-app -> Send Test -> Test Functionality -> remove user
  <id>. Warn: removing also clears the user's capping counts for this in-app.

After the actions, read back (`kinoa_user_inbox`, `kinoa_flow_user`, `kinoa_feature_config_list` with `config_id`)
and say that no test user stays on the test.
