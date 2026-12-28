# Review checks

Sources: the in-app create rules, the dashboard code they name (what Kinoa checks only at review, or never), the
In-Apps page (PDF export of 01-12-2026) and the Missions Template - Operator Guide v6.

Run these on the read-back (`kinoa_inapp_get`), against the template (`kinoa_template_get`). Kinoa stores a draft
as it gets it, so a check that fails here is a problem the operator would meet at review, or never notice.

1. The state is `draft`, the template is the one planned, the trigger kind is the one planned.
2. Every text and button slot that cannot be hidden is filled; every hidden slot is hideable. An image slot left
   out of `view` (the template's image, a default shown in the preview) is not a problem.
3. Every text and button label is within the slot's `textLimit`.
4. Every button's action is one of the slot's `clickActionType`, and has the template's number of reward items.
5. Every web link and deep link button has its `action_link`.
6. Every billing button has both store ids, or none when the preview carried the line "product ids are empty"
   (then the result repeats that line); its label is empty (no `label`, no `${price}`) or the operator's label.
7. Every reward has `expiration`, an ACTIVE resource key and the operator's amount. In a flow-filled in-app every button
   reward (main CTA and close CTA) has its placeholder as the amount, not a fixed number; an amount placeholder the
   copy put in a text is the same one a button grants.
8. Every `${...}` in the texts has a placeholder row, except the placeholders of a flow-filled in-app: those have no rows and no defaults (buttons-rewards.md).
9. The trigger events exist and are active; each rule's parameter belongs to its event.
10. A flow or push in-app has no Segmentation; any other in-app has an audience or user list (All Players at least)
    or an attached A/B test, never empty.
11. A lobby icon only if the operator said yes to it; a placement only when the operator gave a number (a range: its lowest).
12. Nothing was activated.
13. A milestone in-app has its milestones (rising scores, each with a reward), `store_in_inbox` true and a countdown.
14. Every custom field and custom element with `nullable: false` on a shown slot has a value (template-slots.md,
    "Required custom fields").

Fix as SKILL.md §7 says: on the draft, one more update that only makes it match what the operator approved, then
read back again. List the rest under "Problems" in the result, in plain words, and do not call the in-app done.
