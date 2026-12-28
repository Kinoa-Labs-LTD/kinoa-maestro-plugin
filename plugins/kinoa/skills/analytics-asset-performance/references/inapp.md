# In-app review

"Rules n." points to `SKILL.md`'s Rules.

## Users over time

The in-app's own limit (Rules 8.) is its countdown after receipt, or its expiry. The funnel counts unique users
over the period on every step (received, shown, tapped, paid), each user once, at their first receipt in the
period; never users per receipt day added up, never user-receipts. A user who gets it again adds impressions,
taps and payments, never users. Raw events can't be read for one in-app apart from the game's (its id filter
prunes nothing), so a users query rarely covers 30 days: the funnel then leads with the period's impressions, from "In-App
Analytics Daily" (impressions, clicks, payments and revenue; the comparison helper's read), and its users
cover the longest span that one helper counts distinctly (Rules 9.), ending with the period.

## Version reviewed

The "How" rows (`page.md`), in this order:

| Label (`l`) | Icon (`i`) | Text (`t`) |
|---|---|---|
| Shown | `shown` | where and how it shows (inbox, a lobby icon, a pop-up) and its countdown or expiry |
| Trigger | `trigger` | what makes a user get it, and how often (e.g. "Spending the last energy point (balance 0); once per user") |

## Funnel

The trigger, Received, Shown, the CTA tap, the KPI (e.g. Paid), and Closed as an exit when it is counted.
Impressions (`ni`/`vi`) start at Shown.

## Metrics

- **Outcome:** conversion per user shown, per segment when a soft rule's split confirms a gap, with revenue and
  revenue per payment as tiles.
- **Chain:** the step that loses most users (shown of received, tapped of shown, paid of tapped) and how it moves
  over the period, by week of receipt (users in distinct windows when they fit, else impressions, taps and
  payments).
- **Support:** time from receipt to the first view and to payment, against the countdown; impressions per user
  shown (how often it is seen again before a decision).
- **Guardrails:** closes without a tap, and users who get it again (ran out again) without paying.
