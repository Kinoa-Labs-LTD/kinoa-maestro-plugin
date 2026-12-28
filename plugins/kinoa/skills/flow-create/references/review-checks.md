# Review checks on the saved flow

Source: the flow create rules; Flows - Customer Guide (v2) page 1011646468 v1. Kinoa saves a draft with light checks
only and runs the full checks when the flow goes to review, so check the read-back (`kinoa_flow_get` detailed)
yourself.

1. No "Didn't happen" on step 1. A "Didn't happen" is alone in its condition box and is not the only branch after its
   event.
2. Every event links onward; every condition box has a link in and out; every action box has a link in.
3. All events of one AND group lead to the same action boxes.
4. When a condition has several action boxes, their probabilities add up to 100%.
5. No loop between flows through flow events, and at most 5 flows in a chain (`kinoa_flow_references`).
6. No global parameter is set from an event of an AND group. An action box that reads an event parameter
   (`extra.<name>`) is reached from one event only - several events each have their own box.
6a. No planned action is empty: no `EMPTY` action and no action box without actions where the plan has an action
   (only an in-app or push the operator asked to build later, named in the report as still to fill). Every Update
   Global Parameters action has its `paramName`, `operation` and operand (`conditions-actions.md`).
7. Only published, non-debug events; in-apps and pushes with the Flow trigger.
8. Limits (canvas.md), including 4 in-apps per In-App Group.
9. No two points or steps share a name (graph-update.md) - checked on the payload before the write too.
10. No step condition repeats an exit rule or the flow's end (canvas.md): exit rules run first.
11. **The saved flow is the plan.** Compare the read-back with the plan's diagram, box by box and arrow by arrow:
    every condition has its operand and values (a Compare Parameters box shows both parameters and the operand - for a percentage the Operand reads "Percentage Difference", never empty), every
    action is the planned one, and the links are exactly the plan's arrows - a loop goes from where the plan's loop
    starts to the step the plan names ("step 2 back to step 2"), with no extra loop links. Build a loop with
    design's `loopTo` on the last step (the target step's label), not with hand-added links. A difference is fixed on
    the draft (one more `kinoa_flow_update`, then read back again); what cannot be fixed is listed under Problems -
    the flow is not "done".
12. A request that users leave at a time ("exit on <date>, whatever step") has an exit rule (`session_start`, `time_ms` >= that moment), not only the schedule's end date (canvas.md).
9. The saved graph matches the request: the branches in the operator's order, a shared box where one action serves
   several conditions, delays and iteration counts as asked, Segmentation untouched by a step change.

Fix as SKILL.md §6 says: on a draft or in review, one more update that only makes the flow match the approved plan,
then read back again; on a live flow, or a removal or relink, a new preview and yes. List the rest under "Problems" in the result, in plain words, and do not call the flow done.
