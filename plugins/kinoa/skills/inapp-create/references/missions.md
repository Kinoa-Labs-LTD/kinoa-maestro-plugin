# Missions

Sources: Missions Template - Operator Guide, version 6 (Confluence page 927072258), the Kinoa MCP tool descriptions
(snapshot inapp-create, 2026-12-06). In text for the operator say "app" and "user".

A Missions template (`featureType: mission`) makes only a shell: the missions live in an Excel table that the
operator imports in the dashboard. The Kinoa MCP import takes only a public link, so **you write the rows, not a
file**: the operator pastes them into the file they export in the dashboard.

## When Missions fits

One Missions in-app can carry many ideas that look like custom templates. Offer it when the request is:

- **tasks for rewards** - "play 5 levels, win 3 matches, get coins for each": Parallel, one row per task;
- **daily or weekly challenges** - one mission set per day or week (the timer is split equally across the sets);
- **a quest chain, onboarding checklist or tutorial** - Sequential: each mission unlocks the next
  (`placement_number`);
- **a streak or "come back N days"** - a mission on the login or session event with `goal_score` N;
- **"collect / spend / earn N"** - `bind_with_event_parameter` adds up a number parameter (coins spent, score)
  instead of counting events;
- **tiered rewards, milestones, a season-pass-like track** - the progress bar: each mission gives
  `progress_bar_score`, each milestone gives its reward;
- **a purchase or ad task** - a mission whose CTA is `billing` (with both package ids) or `show_ad`.

It does not fit a single popup with no tasks (a sale, a welcome message, a one-time gift): use a standard template.
One progress bar with rewards at thresholds and no separate tasks ("100 coins at level 5, 200 at level 10") is the
Milestones template (`milestones.md`), not Missions.
Missions has no A/B test and no eligibility. When you offer it, say in one line why it fits and what the operator
does in the dashboard (the import, the number of sets).

## What you do

1. Create the in-app as usual (SKILL.md), without A/B tests or eligibility (not supported for Missions).
2. Read the template's `features.missions`: `layout` (`parallel` - all missions active, any order; `sequential` -
   one at a time, in `placement_number` order) and `progressBar` (`none`, per mission set, all sets combined).
3. From the operator's words, write one table per mission set (`Mission Set 1`, `Mission Set 2`, ...) with the
   14 columns below, and a Progress Bar table when the template has one. The rows are always asked: the missing
   rewards, goals and links are asked first, before the plan (SKILL.md §4); a CTA action defaults
   to the template's preset, and billing package ids are not asked (buttons-rewards.md, "Billing").
4. Check the rows (below) before you show them.
5. The result gives the rows and the operator's steps; the in-app is not "done" before the import.

## Missions columns (one row per mission, filled left to right)

| Column | Rule |
|---|---|
| `placement_number` | 0 or more; on every row when the layout is sequential (the unlock order) |
| `mission_text` | the text with `[]` where the goal shows, for example `Play [] levels`; keep `[]` |
| `mission_event` | a real event of the app (`kinoa_event_list`) |
| `event_parameter` | a parameter of that event, or `null` |
| `condition` | fits the parameter's type; `null` when the parameter is `null` |
| `value` | fits the parameter's type; `null` when the parameter is `null` |
| `bind_with_event_parameter` | a number parameter to add up instead of counting events, or `null` |
| `goal_score` | 0 or more, or `null` |
| `progress_bar_score` | 0 or more, or `null` |
| `mission_active_progress_cta` | `close`, `web_link`, `deep_link` or `show_ad` |
| `mission_completion_cta` | `close`, `collect_resource`, `billing`, `web_link`, `deep_link` or `show_ad` |
| `google_package_id` | only when a CTA on the row is `billing`, else `null` |
| `apple_package_id` | the same |
| `link` | only for `web_link` or `deep_link`, else `null` |

Numeric cells are never blank: a number or `null`. The `_`-sheets of the exported file (event lists, CTAs) are never
edited: values come from their dropdowns, and yours must match them exactly.

## Rewards and extra columns

The 14 columns hold no reward amount. A mission's completion reward (`collect_resource`) and the template's custom
elements come as **extra columns** of the exported file (for example `Resource: coins.amount`, like the Progress
Bar's). Write them as extra columns after `link`, named as the operator will see them in the export, and say in the
result: "fill the reward in the export's resource column; if the file has none, set it in the dashboard". Never drop
a reward the operator asked for without saying where it goes. With a progress bar per mission set, there is one
Progress Bar sheet per set (`progress_bar_set_1`, `progress_bar_set_2`, ...).

## When the operator gives a filled file

When the operator gives an https link to a filled Missions or Progress Bar file, import it after the create in the
same preview through Operations' `inapp.md` (`kinoa_inapp_config_import`; the file must not change before the yes;
read back with `kinoa_inapp_config_export`). Otherwise write the rows.

## Progress Bar columns (one row per milestone)

`milestone` (1, 2, 3, ...), `score` (higher than the previous one; the top one reachable from the sum of the
missions' `progress_bar_score`), `action_type` (`collect_resource` only), and one column per resource
(`Resource: coins.amount`): the amount or `null`. No empty cells.

## Checks before you show the rows

One table per set; numbers 0 or more, or `null`; `placement_number` on every row for sequential; a billing row has
both package ids; a web or deep link row has a link; `mission_text` keeps `[]`; progress milestones rise and the top
one is reachable. Fix what you can; list the rest as problems.

## The operator's steps (in the result)

1. In the dashboard, set the number of mission sets (it decides how many sheets the export has), and any of: sub-
   missions, segment filters, lock after first view, per-set settings the request needs - the Kinoa MCP cannot set
   them.
2. Export the Missions file (and the Progress Bar file) in the in-app's Missions step.
3. Paste the rows into the matching sheets, keep the `_` sheets as they are, and import the file.
4. Send the in-app to review.

The countdown is split equally across the mission sets. Mission texts are translated by Localization after the
import (keys `msn<set>_pn<placement>`).
