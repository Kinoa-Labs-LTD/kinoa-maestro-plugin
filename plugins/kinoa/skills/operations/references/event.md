# Events and P2P events

Source: Kinoa MCP tool descriptions (snapshot operations-abtest-audience-event, 2026-12-03).

## Events

- **Find and read:** `kinoa_event_list` (name part or exact id; `%` and `_` are plain text; hidden events only with
  `hidden: true`; `response_format: "detailed"` for parameters). There is no get tool.
- **Create:** `kinoa_event_create`: active at once; name snake_case `^[a-z][a-z0-9]*(_[a-z0-9]+)*$`, 2-60
  characters, unique (case and spaces ignored). **Change:** `kinoa_event_update`: a parameter list **replaces the
  whole set** - parameters you leave out are deleted with their values (the preview lists the losses). A Kinoa system
  event can get a new id: use it in later calls.
- **Publish / unpublish:** `kinoa_event_status` (unpublishing also hides the user fields linked to the event).
  **Hide:** `kinoa_event_hide` (also stops the BigQuery feed). Say these side effects in the preview.
- **Delete:** `kinoa_event_delete` is **permanent** (**irreversible**); flows and in-apps keep broken references and
  the tool does not check usage. Say `What uses it was not checked: Kinoa has no check for events; flows and in-apps
  that use it will keep a broken reference.` A system event Kinoa never saved is refused (`system_event_not_deletable`); deleting a saved system event resets it
  to the catalogue default - its custom parameters, hidden flag and status are lost: say that in the preview instead
  of "permanent".
- **Copy to another app:** `kinoa_event_export`; with `submit_replace` the target event is replaced with a new id and
  references to it can break (**irreversible**).
- Event changes need the Developer role in Kinoa.

## P2P events

- **Find and read:** `kinoa_event_p2p_list` (search also matches parameter names: check the exact name; detailed for
  parameters). **Create:** `kinoa_event_p2p_create` (2-50 characters, snake_case), active at once.
- **Change:** `kinoa_event_p2p_update`: the parameters are the **complete set**; send each stored parameter with its
  id, or it is deleted (and one sent without id is created again each call). A deprecated P2P event cannot change.
- **Retire:** `kinoa_event_p2p_status` deprecate - **irreversible** (no reactivation). There is no delete, hide or clone.
- **Copy to another app:** `kinoa_event_p2p_export` (no replace mode).
