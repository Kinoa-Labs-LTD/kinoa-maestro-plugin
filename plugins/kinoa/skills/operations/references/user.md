# Users: find and delete

Source: Kinoa MCP tool descriptions (snapshot operations-templates-bundles-other, 2026-12-03). Changes for one user -
their inbox messages, their place or progress in a flow, a reward - are kept by QA; test users are QA's
too. Deleting a user touches one real person: always a preview and a yes.

- **Find:** `kinoa_user_search` (`query` = the complete value: user id, native id or email; `tester_filter` is
  `real` by default).
- **Delete a user:** `kinoa_user_delete` - **irreversible**. With `remove_related_devices: true` it also deletes the
  other users who share the device; Kinoa's count may be unknown or only a lower bound: show it as Kinoa gives it.
  Event history is not erased. Kinoa refuses the confirm if the set of users changed after the preview. Read back
  with `kinoa_user_search`.
