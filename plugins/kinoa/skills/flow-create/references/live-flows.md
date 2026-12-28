# Live flows (scheduled, active, paused)

Sources: Flows - Customer Guide (v2) page 1011646468 v1 ("live" editing); the flow create rules and the engineer's
decision (2026-12-06); the `kinoa_flow_update` description (2026-12-15). Kinoa now lists what a live flow refuses:
event groups cannot be added or removed, `schedule.startTs` cannot change once the flow has started a run, and
`schedule.splitByTimeZone` cannot change. The rules below are stricter: they also keep users' routes.

## In place (live preview marked live, then the yes; users get it at once)

- edit what is inside a box: another in-app or push in an action, a value in a condition, a delay;
- change a step's trigger event (its type or content; Kinoa allows it in place): users already waiting there wait
  for the new event - the preview says so;
- add a condition, an action or a branch (a new condition group from an existing event, with its action box). A
  new branch goes after the existing ones (the highest order): the first match wins, so any other place changes
  which branch users get and is a relink.

Send all five graph collections back complete (graph-update.md), with every existing point and link unchanged.

## Never in place: the clone offer

Any removal (a condition, an action, an event of an AND group, a branch, a step, an event group), adding a step,
and any relinking. Change nothing in the live flow. The preview says why ("a live flow takes content changes only:
<what> would change the route users are on") and offers: `Should I clone flow #<n> into a new draft "<copy name>" with this change?`, then the line
`Options:` then one option per line, `1. Yes` and `2. Change`. After the yes: clone it as Operations' `references/flow.md` "Clone and repeat" says (look up the copy's
name before the first clone and name it in the offer; deep copy when the flow sends in-apps, look before a retry; this file and that one are both next to your folders), then make
the change on the draft copy and read it back. The live flow stays as it was.

To switch a branch off on a live flow without removing it, the guide's way is to set its condition to Exclude Segment
"All Players" - offer it as an option when the operator wants a branch stopped now.
