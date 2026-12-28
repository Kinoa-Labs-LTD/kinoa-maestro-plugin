# Push review

"Rules n." points to `SKILL.md`'s Rules.

## Users over time

A push's own limit (Rules 8.) is the end of the send day (UTC). The funnel counts unique users over the period on
every step (sent, delivered, tapped), each at their first send day; never user-sends.

## Purpose

The purpose's `outline` is the push's preview (`page.md`): its title, text and image as sent.

## Version reviewed

Live (`page.md`) adds how many sends (e.g. "18 Sep – 5 Oct 2026, 18 daily sends"); Version names the platforms
and languages (the title, text and image are in the preview, never in these rows). The "How" rows, in this order:

| Label (`l`) | Icon (`i`) | Text (`t`) |
|---|---|---|
| Schedule | `schedule` | when it is sent, in UTC, and whether local time zones apply |
| Tap | `steps` | what a tap opens (the app, an in-app by name, a link) |

## Funnel

Sends and taps from the raw views `push_sent` and `push_click`; "In-App Analytics Daily" has only in-app activity
linked to the push (`push_id`), e.g. an in-app it leads to. Delivered (why sends didn't go out, e.g. notifications
not allowed, in its `details`), Tapped, and the step the push's text promises when it names one (e.g. "Tapped
within the hour"). Views of a push are not recorded, so its impressions are tap events. The funnel's `label` says
both: that taps stand in for impressions, and the cut-off (each send day's taps, to the end of that day, UTC).
