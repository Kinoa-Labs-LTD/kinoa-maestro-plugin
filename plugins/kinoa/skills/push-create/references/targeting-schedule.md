# Type, Segmentation, schedule, triggers, caps, conversion events

Sources: the push create rules and the code they link, the Push Notifications page (PDF export of
01-12-2026: "Scheduled from a flow", "Send at User Time Zone", "custom recurrence", Advanced Settings), the Kinoa
MCP tool descriptions (snapshot push-create, 2026-12-07).

## Type (`type`, fixed after create)

- `TIME_TRIGGERED` - sent on a schedule (the default).
- `EVENT_TRIGGERED` - sent when a user's P2P event matches (needs at least one trigger).
- `FLOW_TRIGGERED` - sent by a flow (the push a new flow needs). **No Segmentation and no schedule**: Kinoa ignores
  them, and the flow decides who and when.

## Segmentation

- `audience_ids` - several audiences reach a user in any of them (OR). No audience given: All Players, the app's
  real All Players audience found by name (Kinoa does not treat empty targeting as all users).
- `user_list_ids` - at most one user list, and never together with audiences or with the user's local time.
- `ab_tests {<testId>: [groupIds]}` - an A/B test of type PUSH with at least one of its own groups; never mixed with
  audiences or a user list.
- A request that mixes them: say which rule it breaks and ask.

## Send time (`schedule`)

- `start` - the send time, ISO-8601 with an offset (`2026-12-12T18:00:00Z`). Without a repeat the push is sent
  once. `end` only for a repeat, after `start`.
- **No zone given:** UTC. The reply names the zone and the date ("Saturday 12 December 2026, 18:00 UTC"). A weekday
  means the next one from today.
- **The user's local time** only when the operator asks ("18:00 local time"): `splitByTimeZone: true` and the
  start saved as the clock time with Z (`18:00:00Z`). The reply says each user gets it at 18:00 their time if the
  app sends user time zones to Kinoa, otherwise at 18:00 UTC. Not with a user list.
- A start in the past cannot be scheduled: ask for a new time. "Now" is not a time: ask for one. The send time is never a
  default: it is asked first, before the plan.
- **Repeat** (`recurrent`) only when asked. Weekly on a day: `quantity: 1`, `quantityType: WEEK`,
  `weekDayNumbers: [<1-7, Monday = 1>]`, with `start` on that day. Never MILLISECOND, CRON or CALENDAR_DAY.

## Event triggers (`triggers[]`, event pushes)

At least one group: `{name: <P2P event>, rules: [...]}`, the event from `kinoa_event_p2p_list` (only P2P events
trigger a push). Rules on its fields only when the operator gives them.

## Caps, cooldown, lifespan

Only when the operator gives them, never as a default: `total_limit_per_user`, `period_limit_per_user` (at most 100)
with `limit_period`, `cooldown`, `lifespan` (ISO-8601 durations like `PT6H`, `P1D`; values 1 or more). Kinoa has no
app-wide daily push limit.

## Conversion events (`conversion_events[]`)

`{name: <event>, rules: [{parameter, type, operator, value}]}` - at least one rule each. The operator gives the
rule; when they name only the event ("count purchases"), ask which parameter, operator and value count. Never
make one up.
