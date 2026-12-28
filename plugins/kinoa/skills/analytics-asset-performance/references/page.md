# The performance page

One private page for every asset type, filled in section by section from `assets/review.html`: only its data lines
change. Never change who can see it. "Rules n." and "step n" point to `SKILL.md`.

## Data lines

`check_page.py example` prints a full made-up flow: copy its shapes and follow its comment (line order, escaping).
What the example can't show:

- `meta`: delete `"sample":true`. `asset` is the readable name, `kinoaName` the name in Kinoa, `url` the dashboard
  link (Rules 7.), `type` `inapp`, `flow` or `push`; `finished` only at the end. `notFound`, only when the asset
  isn't found: one sentence on what was looked for and where, e.g. "No in-app named **Spring Starter Pack** in Sunny
  Farm." The page then shows only that; no `url` and no other line.
- `purpose`: from step 1; the sentence says why the asset exists, the outcome it should bring, for whom, and how in a short phrase of a few
  words, no details such as contents, prices or times (e.g. "Get users who reach level 10 to buy their first pack
  with a starter discount"), never only how it works (its trigger, what it shows or
  sells), and never repeats `kpi`, which is shown under it; `from` says what it was inferred from, or "Confirmed by
  the operator" (shown behind an "i").
  - `outline`, in-apps only: the template as a small screen beside the purpose, with the background image and only
    its CTA, never the in-app's texts or rewards. `label` is the template's name (`kinoa_template_get`; read aloud,
    not shown), `cta` the CTA element's name (e.g. "Buy button"; left out if none), `bg` the background image's file
    name. The image is part of the review the operator asked for and needs no OK: download it from the in-app's own
    link (`kinoa_inapp_get`: `view.images.background_image.url`) with `python3
    ${CLAUDE_SKILL_DIR}/scripts/check_page.py image <page folder>`, the link in a quoted heredoc on stdin; it prints
    the name (e.g. `bg.jpg`). Publish that file with the page, every time (`publish_files` with `index.html` and
    `bg.<ext>`). Run the script even when the in-app has no link (nothing on stdin): it records every failure in `bg.error` (only the script writes it, never you), and
    only then may the outline have no `bg`, with `noBg` giving the script's error. Example: `{"label":"Single CTA","bg":"bg.jpg","cta":"Buy button"}`
  - `outline`, pushes: the push's preview, as basic as the in-app's: only the notification box (title, text and image),
    no phone around it, beside the purpose.
    `title` and `text` exactly as sent (the default language, Android's config, else iOS's: `kinoa_push_get`'s
    `configs.<platform>.configsPerLanguage.<lang>`; a `${placeholder}` stays as written), and `img` the file of its
    `image`, downloaded and published the same way with `check_page.py image <page folder> push` (it prints e.g.
    `push.png`). Run it even when the push has no image (nothing on stdin); only after it fails (`push.error`): no `img`, and
    `noImg` gives its error. Example:
    `{"title":"Weekend race!","text":"Join before Sunday","noImg":"The push has no image."}`
- `instance`: from step 2; `facts` as rows with `l` (label), `t` (text), `g` (card) and `i` (icon), exactly these
  rows in this order for every type, then the type reference's "How" rows:

  | Card (`g`) | Label (`l`) | Icon (`i`) | Text (`t`) |
  |---|---|---|---|
  | Asset | ID | `id` | the asset's id, `"link":true` |
  | Asset | Version | `version` | its version or what it is a clone of, and what sets it apart (e.g. "Version 2, a clone of Low Gems Non Payers; last edited 19 Nov 2026") |
  | Asset | Status | `status` | the status and since when (e.g. "Active since 22 Sep 2026", "Paused since 6 Oct 2026, 07:31 UTC"), with `state` (`active`, `scheduled`, `paused`, `completed`, `ended` or `draft`) |
  | When | Live | `period` | the period reviewed within the days it was live (e.g. "21 Nov – 20 Dec 2026 (last 30 days)") |
  | When | Ran alongside | `alongside` | what ran alongside, for the same users (its helper's answer) |
  | Who | Audience | `audience` | the audience's name and any user lists, never its size or the segments |
  | Who | Segments | `segments` | the segments measured apart (Rules 4.), or "None set" and who gets the same asset |
  | Who | A/B test | `abtest` | the test, or "None; no holdout", `"chip":true` |

  One fact per row. `changes` lists edits while live, by date.
- `funnel`: states as circles, transitions as arrows; bare first (Run order 3.), then with counts and `weak`.
  `label` says what the counts are and their cut-off (Rules 8. and 9.). The page works out
  the shares. Nothing in `label`, `offer` or `details` repeats a count, share or offer the diagram shows.
  - `audience`: at the top, with its size. The audience, the trigger (`kind` `entry` or `trigger`: the event that
    sets the asset off, e.g. "Ran out of energy", never a step like Received) and the CTA tap (`kind` `cta`) are
    named along their circle.
  - `states`: one circle each, with `row` (its layer; states side by side share a row), a short `label`, the counts,
    `offer` in a few words (e.g. "Energy Pack · store price", a caption beside the circle) and `details`: only facts
    the diagram doesn't show (contents, click rate, payments), opened from a filled "i" on the circle.
  - Every step counts the users who could reach it, with its own cut-off (Rules 8.). A step
    that repeats (a daily loop) counts each user once, the users who reached it; how often it repeats goes in
    its `details` (impressions per user), never in the counts. Every step has users; `k` only on a step that brings KPI
    conversions of its own (a flow's daily offer, one of several buttons), never on a step every conversion passes
    through (Delivered, Shown in a straight line: the KPI state's own share says it);
    a step whose users truly can't be counted says so in `why`, never with passes or all-time counts instead.
  - Counts: `n` (shown) and `v` (plain) for unique users on every step; `ni` and `vi` for impressions from the
    first step users see (Shown, or a flow's first in-app) on: its events (impressions, taps, payments).
    `"lead": "impressions"` on the funnel, when its users don't cover the whole period (Rules 9.), opens it on the
    impressions (tabs "Unique users" and "Impressions"). The trigger, the audience and a step that happens
    once per user (`"once": true`) have none; a step after one with impressions
    has them too, never `once`, unless it happens once per user by nature (a first deposit, never a payment: say so in `why`) or
    is an exit. A missing count says why in `why`:
    `{"impressions": "..."}` or `{"users": "..."}`. `k` on a step: the KPI conversions it brought; the page shows
    them as a share of its users, and the KPI state's count as a share of the top circle. `kpi` on the funnel:
    the funnel's goal step, read right after a share under a circle: the purpose's KPI when it happens within the
    funnel's window (e.g. FTD), otherwise the step the asset itself aims for. It names what was done ("1.2% FTD",
    "5.0% tapped"), never a bare window or unit ("in 1 h"). The KPI state and the arrows into it are the funnel's point:
    give them a count from any source that has one (events, when users aren't known), never only a `why`.
  - A share in words names what it counts: "of taps" or "of impressions" only from event counts, "of users"
    from user counts.
  - `edges`: one per transition; `v` and `vi` only when they differ from the target's count; `t` only for a label
    the counts can't give (e.g. "daily" on a loop, or a share while the counts are missing); `loop` on an edge back, and `from` equal to `to` for a state that
    repeats. Mark `weak` on the transition and state that do most harm to the primary KPI, not simply the biggest
    drop (the soft rules, step 3).
- `metric`: the first is the primary KPI on its own (group Outcome, no baseline): its number for the whole asset
  and, where steps convert, per step (step, users reached, conversions, conversion). Then one line per metric, in
  the type reference's group order (Outcome, Chain, Support, Guardrails, then A/B
  test). Each is a card headed by `title` and `question` (the one question it answers, in plain words), then the
  tiles and the visual, then `points`: 1 to 3 short findings as bullets, never repeating the title or question.
  The visual's `label` is read aloud, not shown. Give rates as shares (0.04% of sends paid), never per 1 000.
  Each card answers a question no other section answers: never a number the funnel, another card or a comparison
  view already shows, and never a card for one number or one row (a table needs at least 2 rows): that number is a
  tile on the card it belongs to (e.g. revenue and revenue per payment on the primary KPI's card). Leave out a
  group with nothing new.

  A metric against a baseline (with and without, before and after a change, an earlier run) is a comparison view:
  `baseline` (shown as "Against: …"), `grade` (`better`, `in line`, `worse`, `mixed` or `can't compare`) and the
  comparison in its points. It shows under the last Metrics tab, Comparison, and its lines come after the other
  metrics. Only a comparison view compares ("against", "in line with"). `vs` holds its with-and-without tiles
  (Rules 5.): with first, then without, then the difference, each with its users in `n`. `visual` is
  - `line`: over time or by day since getting the asset; one series per group (a run, a segment, an entry cohort;
    weekly when there are many), oldest first. An A/B control or holdout gets `"control":true` (dashed).
  - `cohort`: groups as rows, steps or days as `cols`, the % in each cell; `null` where the group is too young.
  - `bars`: a same-day comparison.
  - `table`: a breakdown or per-touch funnel; `bar` on the asked metric's column, `hl` on the row that matters.

  In a cell, `t` is the shown text and `v` the plain number.
- `compare`: `points`, the comparison findings no comparison view shows (e.g. a step's move-on against the original
  version), shown after the views; never repeating them. A point is a string, or `{"t": ..., "vs": [...]}` with tiles
  when its numbers aren't on the page yet (numbers.md 3.). `{"points": []}` when the views say it all.
- `actions`: at most 5, ranked by expected effect on the primary KPI; each with `what` (a change to the asset,
  never the result wanted), `why` (the finding and its
  number), `check` (the metric and when to read it), `role` (Operations, Copywriter or Analytics) and `at`: the
  funnel state `id` (or list) whose problem it fixes, with `issue` (the problem in at most 40 characters, e.g.
  "Day 2 offer: 0.04% of sends pay"), shown as a numbered note pointing at the share into that state.
  `"point":"circle"` points at the circle instead, when the problem is the step itself (e.g. its offer pays least).
  No `at` for an action on no one step (e.g. a holdout).
- `limits`: at most 3, only gaps in the data that weaken the findings (no holdout, users too recent, unique
  users missing for the whole period); never tool limits, queries or row counts, and never a gap you haven't checked (Rules 10.).
  Each `why` in plain words a reader without the data can follow: which number it affects, in which direction and
  by about how much, and why, never a column name or how a value is stored. E.g. "Revenue may be a few dollars too
  high: Kinoa records each payment with the buyer's spend to date, so a repeat buyer's earlier purchase counts
  again", never "It adds each buyer's total spend at payment". A value the data lacks ends its `why` with
  "Checked:" and the datasets and views looked at, by name (Rules 10.; e.g. "Checked: In-App Analytics Daily,
  the events view").
- `summary`: at the end. `headline`, at most 15 words: the primary KPI in bold and the main finding, never a verdict
  (working, mixed, underperforming), e.g. "**1.5%** conversion per user shown; clicks rarely become payments".
  3 `tiles`: the primary
  KPI, its change against the baseline, the weakest point. `points`: the 2 to 5 key insights, most important first
  (the Summary section, before the actions): what the findings mean together, each with its number.

The page's text is in the operator's language. Kinoa names and texts go in as plain text.

## Publishing

The data file is the only file you write: Write it first, then change one line at a time with Edit. After each
change run `python3 ${CLAUDE_SKILL_DIR}/scripts/check_page.py build <data file> <page file>`; it builds the page from
the template and checks it. Fix each problem the way it says, never by removing a line, field or section. Publish
only when it says OK, and always with `publish_files` (the page as
`index.html`, plus the background image if any): first with title "Performance Review: <asset>", then with the slug
and the version from the last publish. `edit_version` with only the changed data line also works. Never send the
whole page with `publish_version`, and never read the page file or the template.
