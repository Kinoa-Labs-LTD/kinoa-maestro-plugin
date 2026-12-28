# Review checks

Sources: the push create rules and the code they link (what Kinoa checks only at review, or never).

Run checks 2-10 on the planned call before the create, and all of them on the read-back (`kinoa_push_get`). Kinoa stores a draft almost as it gets it, so a check that fails here
is a problem the operator would meet at review, or after the push went out.

1. The status is `DRAFT`, the type is the one planned, nothing was sent to review, scheduled or test-sent.
2. Title within 65 and text within 110 on both platforms, without `${...}`, in UTF-16 units.
3. Both platforms are filled with the same title and text, unless the operator asked for one platform.
4. The default language is the project's; every language in the push has a title or a text (a new push has only
   the default language).
5. Every `${...}` has a field definition on both platforms and is allowed (common only in an event push, for a
   field of its P2P event; personalized only for a named user field).
6. A tap action on each platform; an in-app it opens is push-triggered and at least in review; a link has its URL.
7. A scheduled push has a start in the future with its zone; a repeat only when asked.
8. An event push has at least one trigger from a P2P event.
9. Segmentation follows the rules (a flow push has none; one user list at most, not with audiences or local time;
   an A/B test alone); a scheduled or event push has an audience, a user list or an A/B test, never empty.
10. Caps, cooldown, lifespan, extras and conversion events only as the operator gave them; every conversion event has
    a rule.

Fix as SKILL.md §7 says: on the draft, one more update that only makes it match what the operator approved, then
read back again. List the rest under "Problems" in the result, in plain words, and do not call the push done.
