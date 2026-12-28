# Writing the graph with kinoa_flow_update

Source: kinoa_flow_update input schema and description (snapshot flow-create, 2026-12-06).

## The five collections

- `steps`: `{id, name, order, pointIds}` - every event group, condition group and action group of the step is in
  `pointIds`. Users enter at the lowest `order`.
- `event_groups`: `{id, name, order, events: [{id, name, type (the event name), source, order, extra}]}` - one group =
  one AND chain; several groups in a step = OR (lowest `order` wins when they complete together). `source`: PROJECT
  for an app event, USER for a P2P event (from `kinoa_event_p2p_list`); a flow event uses type `GENERATE_FLOW_EVENT`, source `FLOW_ACTION`, `extra {flowId, eventName}`
  from `kinoa_flow_generated_events`.
- `condition_groups`: `{id, name, order, counter, conditions}` - `order` is the else-if order of the groups linked
  from one event: the first that passes runs.
- `action_groups`: `{id, name, order, probability, actions}`; each action is `{id, name, order, type, fieldValues}`,
  plus `postponedIntervalSecSourceType`, `postponedIntervalSecSourceValue` and `postponedCumulativeStrategy` for a
  delayed action (`conditions-actions.md`, "Delayed action") - never drop them when you write or rewrite an action.
  The action's values go in **`fieldValues`** (`paramName`, `operation`, `value` / `fieldPath`; `inAppMessageId`; ...),
  as `kinoa_flow_get` returns them (design's input key `fields` is refused here). Kinoa checks the required values only
  when the flow leaves draft, so in a draft an action sent with empty `fieldValues`, or as `EMPTY`, is saved empty - the
  dashboard shows Choose Action. Send every planned action filled in (flow-create SKILL.md, "No planned action is saved
  empty").
- `links`: `{id, fromPointType, fromPointId, toPointType, toPointId, order, maxPassing}`. Only these pairs exist:
  EVENT -> CONDITION_GROUP, CONDITION_GROUP -> ACTION_GROUP, ACTION_GROUP -> EVENT_GROUP. `maxPassing` = "Amount of
  Iterations" on a link back; omitted = no limit.

Every new id (a step, an event group, an event, a condition group, a condition, an action group, an action, a
link) is a **fresh UUID** (`3f2b8c1e-7d4a-4e9b-9c2f-5a1d6e8b0c47` form), never a short or readable id (`l1`,
`step1`, `cg-a`): Kinoa refuses short link ids as repeating. No id repeats anywhere in the
five collections. Best: start from `kinoa_flow_design`'s `graphPayload` - it mints the ids - and add only what design
cannot express (Set Count, a delay) with new UUIDs. Point names and step names are yours and must not repeat in the
flow: **every** name - steps, event groups, events, condition groups, conditions, action groups, actions - is unique
across the whole flow, also the ones design made (Kinoa refuses `point_name_duplicate`). The same check in two places
(`level >= 10` in step 1 and again in step 2 or an exit rule) gets the step in its name: `S1 level >= 10`,
`S2 level >= 10`. Before every `kinoa_flow_update`, list all names of the five collections and rename any repeat
this way; a `point_name_duplicate` refusal is fixed the same way (only the name changes) and offered as
`Fix and re-run`.

## Rules that keep a flow intact

1. **Each collection you send replaces the stored one.** For any change to an existing flow, read it detailed first
   and send **all five** collections back, complete, with every existing id and name unchanged, plus your new or
   changed points. Never send part of the graph.
2. **Never send `segments`** (or other settings) with a step change: the read-back flattens dashboard AND/NOT groups,
   so sending them back would change who enters. Send settings only for a new flow or when the operator asked.
3. **Branches to different next steps:** each condition group links to its own action group, and each action group
   links to its own next event group.
4. **Else-if:** one event links to several condition groups with `order` 1, 2, 3 in the operator's order; the last
   "else" has No Condition (and `NO_ACTION` when it does nothing).
5. **Shared action box:** two condition groups link to the **same** action group - never two copies of it. Only when
   the action is the same for both: an action that reads an event parameter (`extra.<name>`, for example the balance
   on earn and on spend) gets one action group per event.
6. **A "Didn't happen" that goes on:** keep the condition group design made and add a link from its action group to the
   next step's event group.
7. Every event links onward; every condition group has a link in and out; every action group has a link in.
