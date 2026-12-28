# Reading Kinoa data

## Ready datasets first

1. **Find**: find the dataset in `kinoa_analytics_catalog`. Read its rows with `kinoa_analytics_data_get`, following
   `nextCursor` while `hasMore` is true. Never answer from some of the pages.
2. **Window**: pass `from` and `to` for the asked period (and the comparison), within the dataset's `maxDays`;
   without them you only get its default window, the catalog's `timeWindow` (usually the last 30 days). If the
   asked period starts before `maxDays`, say what the data covers instead of guessing.
3. **Coverage**: check that the rows cover the whole asked period (first and last day or hour present). If they
   don't, use another dataset with the same metric, or work it out from raw events, and use the same source for the
   comparison. When you use another dataset with the same metric, give its value as the metric; don't explain the
   difference. "Latest" means the newest complete period in any data.
4. **Raw events** only for what no ready dataset holds or covers: `kinoa_analytics_raw_data_tables_get`, then
   `kinoa_analytics_query` on the view it names (never guess a view, table or event name). Exclude testers, using
   the tester field the view describes.

## Limits

1. **Rate-limited**: retry the call once on its own. If it is refused again, break it up (shorter `from`–`to`
   ranges) and combine the parts in code. If that is refused too, work the metric out from raw events.
2. **Too big**: a raw-event query that is too big or incomplete is split (e.g. by week or segment) and the parts
   combined in code.
3. **Nothing covers it**: never guess. The sub-skill says how to reply.

## Speed

1. **One turn**: make independent reads in one turn.
2. **One query per metric**: work out a metric for all its groups (periods, segments, cohorts) in one
   `kinoa_analytics_query` with GROUP BY, not one query per group. Split it only when it is too big (Limits 2.).

## Dates

N is today (UTC).

- "Last week" / "last month": the previous full Mon–Sun week or calendar month.
- "The last week", "past 7 days", "last 7 days": N-7 to N-1. Same pattern for any number of days, and "the last
  month" is N-30 to N-1.
- "This week" / "this month": from its first day to N-1.
- Today is incomplete: use it only if asked, and say it's partial.
