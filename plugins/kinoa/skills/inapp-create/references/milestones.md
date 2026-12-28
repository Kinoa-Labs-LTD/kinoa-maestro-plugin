# Milestones

Sources: the Check In-App role's milestone rules (Kinoa support: `skills/check-in-app/references/
milestones.md`), the Kinoa MCP tool descriptions (snapshot inapp-create, 2026-12-06). In text for the operator say
"app" and "user".

A Milestones template (`featureType: milestone`) shows one progress bar: users collect score and get a reward at each
milestone. It is the right template when the idea is a single track with rewards at thresholds; different tasks are
Missions (`missions.md`).

## When Milestones fits

- rewards by level: "100 coins at level 5, 200 at level 10, 10 gems at level 20";
- a points or loyalty track: "collect 100 / 300 / 500 points";
- a spend track: score from an event parameter (coins spent, purchase amount) with tiers;
- an event pass with one bar and tiered rewards.

When you offer it, say in one line why it fits.

## Building it

- The milestones go in at create, in the template's milestone feature (the template's `features` show its fields):
  for each milestone its score and its reward (an ACTIVE `resource_key`, the operator's amount, an expiration). Kinoa
  refuses a create without them (`milestone_data_required`). The progression table and the milestone view are not
  written by the Kinoa MCP: they are the operator's dashboard step.
- Scores rise from milestone to milestone. Progress stops at the last milestone's score; extra score is lost. One event
  can reach several milestones.
- **It progresses only as an inbox copy with a countdown:** `store_in_inbox: true` and a `countdown` (the end date by
  default). Without them it is a one-off popup that never progresses - never save it that way. So a Milestones in-app has
  no "no end" default: its end date is always asked (first, before the plan), and its countdown is synced to it.
- How score is earned (the progression events, "Increase Score by" a fixed amount or an event parameter, reset events,
  progression filters) is not shown by the Kinoa MCP. Ask the operator which event counts and by how much; when it
  cannot be sent, list it in the result as a dashboard step.
- A new in-app at the same Placement ID replaces the milestone copy and its progress: never give a lobby icon the
  Placement ID of a running milestone in-app without saying so.
