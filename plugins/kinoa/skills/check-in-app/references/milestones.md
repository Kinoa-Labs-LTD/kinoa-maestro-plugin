# Milestone in-apps

A milestone in-app has milestones in its design (`view.features.<key>.milestones[]`, each with a `score`) and its
copy has `data.feature.type` = `milestones`. Its setup (progression events, reset events, "Increase Score by",
progression filters) is not visible in Kinoa MCP: judge from what happened in the events. If you cannot tell which
event should have counted, escalate.

"Suitable" from the eligibility check does not mean the player can progress.

## Contents

- No copy, no progress
- Repeated trigger
- Progress
- What silently stops progress
- Collect and reward
- Reset
- Eligibility

## No copy, no progress

A milestone in-app progresses only with an inbox copy, and a copy needs "Store in Inbox" **and** a countdown
(`countdownKind` set). Without a countdown it is a one-off popup: it never progresses.

## Repeated trigger

- Sticky on and the event is also a reminder trigger: a reminder, progress kept.
- An "Initial Only" trigger repeated: nothing is sent.
- Sticky off: a new copy replaces the old one and progress starts over.
- A new copy of **any** in-app at the same Placement ID deletes the milestone copy and its progress
  (`inbox_message_replace`).

Read Sticky from `isSticky` in `kinoa_inapp_get`.

## Progress

- Each progression event adds a fixed amount or a number from an event parameter. A missing parameter adds nothing,
  silently.
- Progress stops at the last milestone's score; extra score is lost.
- One event can reach several milestones.
- The milestone scores are fixed on the player's copy when it is built (`data.feature.steps[i].score`).
- Evidence: the copy's `data.feature.progress` and step scores, `progress_milestones` (`progression_score`,
  `progression_increment`, `trigger_event`) and `reach_milestone` (`milestone_index`, starting at 0: index 2 is
  milestone 3).

## What silently stops progress

The countdown has ended, the in-app is deleted or paused in the inbox, or the player fails the progression filters.
Evidence: no `progress_milestones` after a progression event, plus the copy's countdown or the in-app's state.

## Collect and reward

- Collecting marks reached steps as collected, in any order. `collect_milestones` is logged on every request
  (`collected[]`, `not_collected[]` are indexes from 0).
- Kinoa does not give the reward. A collected step means Kinoa did its part; the reward is the game's job.
- Collecting still works during the "extra life" after the countdown and while the in-app is paused.

## Reset

Each step of the copy has one status: `closed` (not reached yet), `reached` (reached, not collected) or `collected`.

A reset event sets progress to 0 and sets every step back to `closed`, collected ones too, so rewards can be earned
again; eligibility does not change (`reset_milestones`). It does **nothing** - no `reset_milestones` event - when no
step has the status `closed` (for example all steps are `reached`), after the countdown, while paused in the inbox,
or when the player fails the progression filters.

When progress went back to 0, name the `reset_milestones` event and its reason, and say whether eligibility changed:
a reset event does not change it; `reset_by_eligibility` means one use was spent (`in_app_use` shows the uses left).

## Eligibility

- "Use" is refused for milestone in-apps (422 `milestone_in_app_not_allowed`).
- Eligibility drops on the collect that leaves all steps collected, and only when the copy has Eligibility per Timer
  (`in_app_use` with the uses left).
- Uses left and the countdown running: the same copy starts over (`reset_milestones` with reason
  `reset_by_eligibility`).
- Otherwise the copy is deleted, with no event of its own: only `in_app_use` = 0 and a missing copy (or, when there
  was nothing left to spend, just a missing copy). When you see this, say it plainly: the copy was deleted because
  its eligibility was used up.
- Without an eligibility limit, a fully collected copy is stuck until it expires.
- New triggers are blocked only when Max Eligibility is used up: then no new copy comes until the next recurrence.
  With only a per-timer limit, the next trigger builds a fresh copy.
- The client's inbox update can also lower eligibility (`in_app_instance_update`).
