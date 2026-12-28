# Flow review

Read once step 1 of `SKILL.md` has found that the asset is a flow. "Rules n." points to `SKILL.md`'s Rules.

## Cohorts by entry

Count every rate over a flow per entry cohort: the users who entered on the same day or week, each step for the
cohorts old enough to reach it (Rules 8.).
- Leave out the cells of a cohort too young to have reached that step, never the whole cohort (Rules 8.).
- Give each cohort's size next to its rates.
- Measure the backlog a flow takes in on launch apart from the users who enter afterwards.

## Version reviewed

The "How" rows (`page.md`), in this order:

| Label (`l`) | Icon (`i`) | Text (`t`) |
|---|---|---|
| Entry | `entry` | what makes a user enter, and how often (e.g. "Session start, once per user") |
| Steps | `steps` | the steps in order, with their waits and any loop |
| Exits | `exits` | each exit, and any time limit |

## Funnel

Steps, waits, branches and loops, with in-app or push actions and exits, drawn from `kinoa_flow_get`. When steps
come on fixed days after entry, a step's date gives the entry date: count each step's users and KPI conversions
from daily totals up to the entry cut-off plus that step's day, with no per-user follow-up, and its impressions
from the same days. A step that repeats (an offer picked each day from day 7) counts each user once, at their first
time on it, among the cohorts that could reach it, with its impressions and conversions from the same users. `kinoa_flow_analytics`
counts passes, so it gives users only for steps a user passes once.

A user enters once, so entry cohorts never share a user and add up. Give the funnel's numbers to one helper per
7 days of entries in the period, all started together (`references/helper-brief.md`): each counts the users who
entered in its days, followed for the follow-up, per step (users, impressions, first deposits). Add their rows
up yourself. Each step's first deposits made on that step's day are its `k`, and each random offer's are its own.

## Metrics

- **Outcome:** the primary KPI by entry cohort, besides the per-step card (`page.md`).
- **Move-on rate:** of those who reached step n, the share who reached step n+1.
- **Reach rate:** the share of a cohort that reached step n by day n.
- **Iterations:** how many times users went round a loop, and conversion per round.
- **Exit reasons:** KPI reached, timed out, left the audience.
