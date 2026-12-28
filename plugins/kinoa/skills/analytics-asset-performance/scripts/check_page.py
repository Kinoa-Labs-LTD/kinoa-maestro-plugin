#!/usr/bin/env python3
"""Check the asset performance page's data lines before a publish or update.

usage: python3 check_page.py <page.html>
       python3 check_page.py build <data file> <page.html>
       python3 check_page.py image <page folder>   (the image's https URL on stdin, in a quoted heredoc)
       python3 check_page.py example
example: prints the template's data lines (a full made-up flow) and the comment above them, to copy their shapes
without reading the whole template.
build: copies assets/review.html to <page.html> with the lines of <data file> in place of its data lines, then checks
it. Either way: prints "OK: " and the sections in order (e.g. "meta, purpose, instance, funnel (counted), metric x2"),
or one line per problem and exits 1.
image: downloads the in-app's background image (JPEG, PNG, WebP or GIF, at most 5 MB) into <page folder> as bg.<ext>
(with "push": a push's image, as push.<ext>) and prints that file name, for the purpose outline's "bg" (a push's: "img"); publish it with the page (publish_files). Exits 1, and writes
the reason to bg.error (push.error), if there is no link or the download fails; a page with no image needs that file.

Checks every line between "<!-- DATA" and "<!-- END DATA -->": it is one <script type="application/json" class="d"
data-k="..."> line with a known key, its JSON parses, and it holds no raw "<" (write it as \\u003c), so Kinoa text
can't close the script tag. Also: the order is meta, purpose, instance, funnel, metric lines (the comparison ones, with
"baseline", last), compare, actions, limits, summary; each key but metric at most once; meta is there with "asset", every instance row names its card (GROUPS), a known icon (ICONS) and state (STATES) if it gives one,, "sample":true is gone and "url" is a
dashboard.kinoa.io link; the purpose sentence says the outcome the asset should bring, for whom and briefly how, never only how it works, and never repeats its KPI; the purpose outline has a "label", no slots, and "bg", if any, is a local image file name (a push's outline is its preview: "title" and "text", and "img" or "noImg"); funnel edges name existing states, users (n, v) and impressions (ni, vi) come in pairs, impressions start at the first step users see (never on the trigger or Received) and every step from there has them, is marked "once" (once per user, no impressions; never right after a step with impressions, an exit aside, unless its "why" says why) or says why not, a state without a user count says why, a step with more users than the step before it says why, the label never says its users are added up over windows a user can be in twice (distinct windows by first time may add up, and say so), and a state's details don't repeat its circle; each visual has the fields its type needs (line: x, series; bars: rows; table: columns, rows; cohort: cols, rows) and a cohort visual has one cell per column; a metric's "points" are findings that don't repeat its title or question, and only a
comparison metric (with "baseline") compares; a "vs" makes a metric a comparison; nothing is given per 1 000; an action's "at" names funnel states; the summary
has key-insight "points"; and the summary comes only when every other section is there.
"""
import ipaddress
import json
import os
import re
import socket
import sys
import urllib.error
import urllib.parse
import urllib.request

TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "review.html")

LINE = re.compile(r'^<script type="application/json" class="d" data-k="([a-z]+)">(.*)</script>$')
# The version reviewed: these rows for every type (page.md), then the type's "How" rows (its reference).
INSTANCE_ROWS = [("ID", "Asset", "id"), ("Version", "Asset", "version"), ("Status", "Asset", "status"),
                 ("Live", "When", "period"), ("Ran alongside", "When", "alongside"), ("Audience", "Who", "audience"),
                 ("Segments", "Who", "segments"), ("A/B test", "Who", "abtest")]
HOW_ROWS = {"push": [("Schedule", "How", "schedule"), ("Tap", "How", "steps")],
            "inapp": [("Shown", "How", "shown"), ("Trigger", "How", "trigger")],
            "flow": [("Entry", "How", "entry"), ("Steps", "How", "steps"), ("Exits", "How", "exits")]}
OUTCOME = (r"\b(?:pay(?:s|ing|er|ers|ment|ments)?|paid|purchas\w*|buy(?:s|ing|er|ers)?|bought|deposit\w*|ftds?|"
           r"conver\w*|revenue|spend\w*|return\w*|retain\w*|retention|back|reactivat\w*|re-?engag\w*|engag\w*|"
           r"subscri\w*|upgrad\w*|monetis\w*|monetiz\w*)\b")
KPI_STOP = {"per", "user", "users", "the", "and", "within", "after", "day", "days", "share", "rate", "shown", "sent",
            "who", "that", "from", "for", "with", "its"}
KEYS = ["meta", "purpose", "instance", "funnel", "metric", "compare", "actions", "limits", "summary"]
GONE = {"interpret": "How it compares is gone: give each comparison view as a \"metric\" with \"baseline\", and other comparison findings in \"compare\"",
        "insights": "Earlier insights is gone: drop the line"}
ORDER = {k: i for i, k in enumerate(KEYS)}
VISUALS = {"line", "bars", "table", "cohort"}
# The cards of the version reviewed; every instance row names one in "g".
GROUPS = ["Asset", "When", "Who", "How"]
# The row icons ("i") and status states ("state") the page draws.
ICONS = {"id", "version", "status", "period", "alongside", "changes", "audience", "segments", "abtest", "trigger",
         "schedule", "shown", "entry", "steps", "exits"}
STATES = {"active", "scheduled", "paused", "completed", "ended", "draft"}
IMAGES = {b"\xff\xd8\xff": "jpg", b"\x89PNG": "png", b"GIF8": "gif", b"RIFF": "webp"}

def counted_or_why(states):
    return any(s.get("v") is not None or (s.get("why") or {}).get("users") for s in states)


def check_funnel(value):
    problems = []
    states = value.get("states") or []
    ids = [s.get("id") for s in states if isinstance(s, dict)]
    if not ids:
        problems.append("funnel: no states")
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        problems.append(f"funnel: state ids used twice: {sorted(map(str, dup))}")
    if "audience" in value and not (isinstance(value["audience"], dict) and value["audience"].get("label")):
        problems.append("funnel: audience needs a label")
    label = str(value.get("label", ""))
    distinct = re.search(r"\bdistinct\b|\bby (?:their |each user's |the user's )?first\b", label, re.I)
    if re.search(r"(?:user|player)[- ](?:windows?|receipts?|sends?)|not unique (?:users|players)"
                 r"|counts? in both|(?:may )?counts? (?:a |the )?(?:returning |same )?(?:users?|players?) (?:again|twice)|\bcount(?:s|ed)? (?:again|twice)\b|\bupper bounds?\b",
                 label, re.I) or (not distinct and re.search(
                 r"(?:added up|summed) (?:over|across) (?:the )?(?:windows|days|weeks)", label, re.I)):
        problems.append("funnel: the label says its users are added up over windows a user can be in twice; users add up "
                        "only over distinct windows (each user in the window of their first time, and the label says so: "
                        "\"distinct\" or \"by first receipt\"), otherwise ask the helper for each step's unique users")
    if value.get("lead") not in (None, "impressions"):
        problems.append("funnel: \"lead\" is only \"impressions\" (when its users don't cover the whole period)")
    for s in states:
        if not isinstance(s.get("row", 0), int) or s.get("row", 0) < 0:
            problems.append(f"funnel: state {s.get('id')!r} needs a row number 0 or more")
        if "unit" in s:
            problems.append(f"funnel: state {s.get('id')!r}: no \"unit\"; give users as \"n\"/\"v\" and impressions as \"ni\"/\"vi\"")
        for shown_k, plain_k in (("n", "v"), ("ni", "vi")):
            if (s.get(shown_k) is None) != (s.get(plain_k) is None):
                problems.append(f"funnel: state {s.get('id')!r} needs both \"{shown_k}\" and \"{plain_k}\"")
            elif s.get(plain_k) is not None and not isinstance(s.get(plain_k), (int, float)):
                problems.append(f"funnel: state {s.get('id')!r}: \"{plain_k}\" is a plain number")
        shown = {str(x).strip().lower() for x in (s.get("n"), s.get("ni"), s.get("offer"), s.get("label")) if x not in (None, "")}
        for d in s.get("details") or []:
            if str(d.get("t", "")).strip().lower() in shown:
                problems.append(f"funnel: state {s.get('id')!r} details repeat what its circle shows: {d.get('t')!r}")
    counted = [s for s in states if s.get("v") is not None]
    for s in ([value["audience"]] if isinstance(value.get("audience"), dict) else []) + states:
        if counted and s.get("v") is None and not (s.get("why") or {}).get("users"):
            problems.append(f"funnel: {s.get('id') or 'audience'!r} has no unique user count; say why in \"why\": {{\"users\": ...}}")
    for s in states:
        if (s.get("kind") in ("entry", "trigger") or str(s.get("label", "")).strip().lower() == "received") and s.get("vi") is not None:
            problems.append(f"funnel: state {s.get('id')!r} comes before users see the asset; impressions start at the first step users see (e.g. Shown), so give it no \"ni\"/\"vi\"")
    seen = [s.get("row", 0) for s in states if s.get("vi") is not None]
    if counted and not seen:
        problems.append("funnel: no impression counts; count impressions from the first step users see (e.g. Shown) onwards, or say why in \"why\": {\"impressions\": ...} on that step")
    if seen:
        for s in states:
            if s.get("row", 0) >= min(seen) and s.get("vi") is None and not s.get("once") and not (s.get("why") or {}).get("impressions"):
                problems.append(f"funnel: state {s.get('id')!r} has no impression count; count its events (e.g. taps for the CTA, payments for Paid), mark a step that happens once per user \"once\": true, or say why it can't be counted in \"why\": {{\"impressions\": ...}}")
    for s in states:
        if s.get("once") and s.get("vi") is not None:
            problems.append(f"funnel: state {s.get('id')!r} happens once per user, so it has no impressions; drop its \"ni\"/\"vi\" so the two counts never mix")
    for s in states:
        if s.get("k") is not None and not (isinstance(s["k"], (int, float)) and isinstance(s.get("v"), (int, float)) and s["k"] <= s["v"]):
            problems.append(f"funnel: state {s.get('id')!r}: \"k\" (KPI conversions) is a plain number no larger than its \"v\"")
    if re.match(r"\s*(?:in|within|by|after|per|of)\b", str(value.get("kpi") or ""), re.I):
        problems.append(f"funnel: \"kpi\" {value.get('kpi')!r} is read after a share (\"5.0% ...\"); name what was done, e.g. \"FTD\" or \"paid\"")
    if any(s.get("k") is not None for s in states) and not value.get("kpi"):
        problems.append("funnel: states have \"k\"; name the KPI in \"kpi\" (e.g. \"FTD\")")
    if counted_or_why(states) and not any(isinstance(s.get("v"), (int, float)) for s in states if s.get("kind") not in ("entry", "trigger")):
        problems.append("funnel: no user counts on the steps users see; count them for the days the queries allow (the helper NOTEs the days covered) rather than a \"why\" on every step")
    by_id = {s.get("id"): s for s in states if isinstance(s, dict)}
    for e in value.get("edges") or []:
        a, b = by_id.get(e.get("from")), by_id.get(e.get("to"))
        if a and b and not e.get("loop") and e.get("from") != e.get("to") and a.get("vi") is not None \
                and b.get("once") and b.get("kind") != "exit" and not (b.get("why") or {}).get("impressions"):
            problems.append(f"funnel: {b.get('id')!r} comes after {a.get('id')!r}, which has impressions, so it can't be \"once\"; count its share of those events as \"ni\"/\"vi\", or say why in \"why\": {{\"impressions\": ...}}")
        for k, what, w in (("v", "users", "users"), ("vi", "impressions", "impressions")):
            if a and b and not e.get("loop") and e.get("from") != e.get("to") and isinstance(a.get(k), (int, float)) \
                    and isinstance(b.get(k), (int, float)) and b[k] > a[k] and not (b.get("why") or {}).get(w):
                problems.append(f"funnel: {b.get('id')!r} has more {what} ({b[k]}) than the step before it, {a.get('id')!r} ({a[k]}); count both for the same users and window (a repeating step counts each user once), send the helper back once, then say why in \"why\": {{\"{w}\": ...}} on {b.get('id')!r}")
    for e in value.get("edges") or []:
        for end in ("from", "to"):
            if e.get(end) not in ids:
                problems.append(f"funnel: edge {e.get('from')!r} -> {e.get('to')!r} names no state {e.get(end)!r}")
    return problems


VERDICT = re.compile(r"\b(?:working|mixed|underperforming|overperforming|too early)\b", re.I)
PER_THOUSAND = re.compile(r"per\s*1[\s\u00a0,.]?000\b|per\s+thousand", re.I)
COMPARES = re.compile(r"\bagainst\b|\bcompared (?:to|with)\b|\b(?:better|worse|higher|lower) than (?:before|without|the)\b|\bin line with\b", re.I)


def check_metric(n, m):
    problems = []
    if m.get("vs") and not m.get("baseline"):
        problems.append(f"data line {n} (metric): with-and-without tiles make it a comparison view; give its \"baseline\" (what it is compared against)")
    if m.get("grade") and m.get("grade") not in ("better", "in line", "worse", "mixed", "can't compare"):
        problems.append(f"data line {n} (metric): \"grade\" is better, in line, worse, mixed or can't compare")
    if "text" in m:
        problems.append(f"data line {n} (metric): \"text\" is now \"points\", a list of short findings shown as bullets under the graph")
    pts = m.get("points")
    if not (isinstance(pts, list) and pts and all(isinstance(p, str) and p.strip() for p in pts)):
        if "text" not in m:
                problems.append(f"data line {n} (metric): \"points\" needs 1 or more findings, each a string")
        return problems
    head = {str(m.get(k, "")).strip().lower().rstrip(".?") for k in ("title", "question")} - {""}
    vis = m.get("visual") or {}
    for p in pts:
        if p.strip().lower().rstrip(".?") in head:
            problems.append(f"data line {n} (metric): a point repeats the title or question: {p!r}")
        if COMPARES.search(p) and not m.get("baseline"):
            problems.append(f"data line {n} (metric): {p!r} compares with a baseline; say what the metric shows, or make it a comparison view with \"baseline\" (Comparison section)")
    if isinstance(vis, dict) and str(vis.get("label", "")).strip().lower() in head:
        problems.append(f"data line {n} (metric): the visual's label repeats the title or question")
    return problems


def check_visual(n, v):
    if v is None:
        return []
    t = v.get("type") if isinstance(v, dict) else None
    if t not in VISUALS:
        return [f"data line {n} (metric): visual type {t!r} - use one of {sorted(VISUALS)}"]
    need = {"line": ("x", "series"), "bars": ("rows",), "table": ("columns", "rows"), "cohort": ("cols", "rows")}[t]
    missing = [k for k in need if not isinstance(v.get(k), list) or not v.get(k)]
    if missing:
        return [f"data line {n} (metric): a {t!r} visual needs {', '.join(repr(k) for k in missing)}"
                + (" (x and series make a 'line')" if t == "bars" and v.get("series") else "")]
    if t in ("table", "bars") and len(v["rows"]) < 2:
        return [f"data line {n} (metric): a {t!r} of one row is no visual: put its numbers as tiles on the card they belong to "
                "(e.g. revenue on the primary KPI's card), never a card of their own (page.md)"]
    if t == "bars":
        return [f"data line {n} (metric): bars row {i} needs \"label\", \"t\" and \"v\""
                for i, r in enumerate(v["rows"]) if not (isinstance(r, dict) and r.get("label") and "t" in r and "v" in r)]
    if t == "cohort":
        cols = len(v.get("cols") or [])
        return [f"data line {n} (metric): cohort row {r.get('label')!r} has {len(r.get('cells') or [])} cells, "
                f"need {cols}" for r in v.get("rows") or [] if len(r.get("cells") or []) != cols]
    if t == "line":
        x = len(v.get("x") or [])
        return [f"data line {n} (metric): series {s.get('name')!r} has {len(s.get('values') or [])} values, need {x}"
                for s in v.get("series") or [] if len(s.get("values") or []) != x]
    return []


def check(text, folder=None):
    problems, keys, not_found, asset_type = [], [], False, None
    start = text.find("<!-- DATA")
    end = text.find("<!-- END DATA -->")
    if start < 0 or end < 0 or end < start:
        return ["no <!-- DATA ... <!-- END DATA --> block"]
    body = text[start:end]
    close = body.find("-->")
    if close < 0:
        return ["the <!-- DATA comment is not closed"]
    lines = [s.strip() for s in body[close + 3:].splitlines() if s.strip()]
    seen_cmp = False
    funnel_ids = None
    funnel_counted = False
    for n, line in enumerate(lines, 1):
        m = LINE.match(line)
        if not m:
            problems.append(f"data line {n}: not one <script class=\"d\"> line")
            continue
        key, raw = m.groups()
        if key in GONE:
            problems.append(f"data line {n}: {GONE[key]}")
            continue
        if key not in ORDER:
            problems.append(f"data line {n}: unknown key {key!r}")
            continue
        if "<" in raw:
            problems.append(f"data line {n} ({key}): raw '<' - write it as \\u003c")
        try:
            value = json.loads(raw)
        except ValueError as e:
            problems.append(f"data line {n} ({key}): not valid JSON ({e.msg} at char {e.pos})")
            continue
        keys.append(key)
        if key == "meta" and isinstance(value, dict):
            if value.get("sample") is True:
                problems.append(f"data line {n} (meta): \"sample\":true is still there")
            if not value.get("asset"):
                problems.append(f"data line {n} (meta): no \"asset\" (the readable name)")
            if value.get("notFound") and (value.get("url") or not isinstance(value["notFound"], str)):
                problems.append(f"data line {n} (meta): \"notFound\" is one sentence, with no \"url\"")
            if value.get("url") and not re.match(r"^https://dashboard\.kinoa\.io/[A-Za-z0-9/_-]+$", value["url"]):
                problems.append(f"data line {n} (meta): \"url\" is not a dashboard.kinoa.io link")
        if key == "meta" and isinstance(value, dict):
            not_found = bool(value.get("notFound"))
            asset_type = value.get("type")
        if key == "instance" and isinstance(value, dict):
            rows = [f for f in value.get("facts") or [] if isinstance(f, dict)]
            for f in rows:
                if f.get("g") not in GROUPS:
                    problems.append(f"data line {n} (instance): row {f.get('l')!r} needs \"g\", one of {GROUPS}")
                if "i" in f and f["i"] not in ICONS:
                    problems.append(f"data line {n} (instance): row {f.get('l')!r} icon {f['i']!r} - use one of {sorted(ICONS)}")
                if "state" in f and f["state"] not in STATES:
                    problems.append(f"data line {n} (instance): row {f.get('l')!r} state {f['state']!r} - use one of {sorted(STATES)}")
            if "outline" in value:
                problems.append(f"data line {n} (instance): the outline goes in the purpose line")
            want = [(l, g, i) for l, g, i in INSTANCE_ROWS] + HOW_ROWS.get(asset_type, [])
            got = [(f.get("l"), f.get("g"), f.get("i")) for f in rows]
            if asset_type in HOW_ROWS and got != want:
                problems.append(f"data line {n} (instance): the rows are " + ", ".join(f"{l} ({g}, {i})" for l, g, i in want)
                                + f", in that order (page.md and the {asset_type} reference); got " + ", ".join(str(r[0]) for r in got))
        if key == "purpose" and isinstance(value, dict) and value.get("kpi") and value.get("purpose"):
            kpi, text = str(value["kpi"]).strip().lower(), str(value["purpose"]).lower()
            words = [w for w in re.findall(r"[a-z0-9]+", kpi) if len(w) > 2 and w not in KPI_STOP]
            outcome = re.sub(r"\bnon[- ]?pay\w*|\bnever paid\b", " ", text)
            if len(kpi) > 6 and kpi in text:
                problems.append(f"data line {n} (purpose): the purpose sentence repeats the primary KPI ({value['kpi']!r}), which "
                                "the page shows under it; say the outcome the asset should bring instead (page.md)")
            elif not (any(w[:6] in outcome for w in words) or re.search(OUTCOME, outcome)):
                problems.append(f"data line {n} (purpose): the purpose sentence says how the asset works, not what it is for; "
                                "say the outcome it should bring, for whom, and in a few words how (page.md)")
        if key == "purpose" and isinstance(value, dict) and asset_type == "inapp" and "outline" not in value:
            problems.append(f"data line {n} (purpose): an in-app's purpose has its template outline in \"outline\" (page.md): \"label\", \"cta\", and \"bg\" or \"noBg\"")
        if key == "purpose" and isinstance(value, dict) and asset_type == "push" and "outline" not in value:
            problems.append(f"data line {n} (purpose): a push's purpose has its preview in \"outline\" (page.md): the title and text as sent, and \"img\" or \"noImg\"")
        if key == "purpose" and isinstance(value, dict) and "outline" in value:
            o = value["outline"] if isinstance(value["outline"], dict) else {}
            if asset_type == "push":
                problems += check_push_outline(n, o, folder)
            elif not o.get("label"):
                problems.append(f"data line {n} (purpose): outline needs \"label\" (the template's name)")
            if asset_type != "push" and ("slots" in o or "hidden" in o):
                problems.append(f"data line {n} (purpose): outline shows only \"label\", \"cta\" and \"bg\" (or \"noBg\"); drop \"slots\" and \"hidden\"")
            bg = None if asset_type == "push" else o.get("bg")
            if bg and not re.match(r"^[\w.-]+\.(jpe?g|png|webp|gif)$", bg, re.I):
                problems.append(f"data line {n} (purpose): outline \"bg\" must be the file name check_page.py image printed")
            elif bg and folder is not None and not os.path.exists(os.path.join(folder, bg)):
                problems.append(f"data line {n} (purpose): outline \"bg\" {bg!r} is not in the page folder; download it with check_page.py image and publish it with the page")
            if asset_type == "inapp" and not bg:
                problems += no_image(n, "noBg", o.get("noBg"), folder, "bg",
                                     "download it from the in-app's view.images.background_image.url with check_page.py image <page folder> (it needs no OK; with no link, or if the call was refused, run it with nothing on stdin)")
        if key == "funnel" and isinstance(value, dict):
            problems += check_funnel(value)
        if key == "metric" and isinstance(value, dict):
            problems += check_visual(n, value.get("visual"))
            problems += check_metric(n, value)
            if not funnel_counted:
                problems.append(f"data line {n} (metric): the funnel is still bare; publish its counts (or \"why\" for each missing count) before any metric")
            if "metric" not in keys[:-1] and (value.get("group") != "Outcome" or value.get("baseline")):
                problems.append(f"data line {n} (metric): the first metric is the primary KPI on its own: \"group\": \"Outcome\" and no \"baseline\"")
            if value.get("baseline"):
                seen_cmp = True
            elif seen_cmp:
                problems.append(f"data line {n} (metric): comparison metrics (with \"baseline\") come after the others")
        if key == "funnel" and isinstance(value, dict):
            funnel_ids = {st.get("id") for st in value.get("states") or []}
            funnel_counted = any(st.get("v") is not None or (st.get("why") or {}).get("users") for st in value.get("states") or [])
        if key == "actions" and isinstance(value, list):
            for i, x in enumerate(value, 1):
                at = x.get("at") if isinstance(x, dict) else None
                if isinstance(x, dict) and x.get("issue") is not None and (not at or len(str(x["issue"])) > 40):
                    problems.append(f"data line {n} (actions): action {i} \"issue\" is at most 40 characters and needs \"at\"")
                if isinstance(x, dict) and x.get("point") not in (None, "circle"):
                    problems.append(f"data line {n} (actions): action {i} \"point\" is \"circle\" or left out")
                if isinstance(x, dict) and at and not x.get("issue"):
                    problems.append(f"data line {n} (actions): action {i} has \"at\" but no \"issue\" for its note on the funnel")
                for sid in ([at] if isinstance(at, str) else at or []):
                    if funnel_ids is not None and sid not in funnel_ids:
                        problems.append(f"data line {n} (actions): action {i} \"at\" names no funnel state {sid!r}")
        if key == "compare" and isinstance(value, dict):
            for x in value.get("points") or []:
                if not (isinstance(x, str) or (isinstance(x, dict) and x.get("t"))):
                    problems.append(f"data line {n} (compare): each point is a string, or {{\"t\": ..., \"vs\": [...]}} when its numbers need tiles")
        if key == "summary" and isinstance(value, dict):
            if VERDICT.search(str(value.get("headline", ""))):
                problems.append(f"data line {n} (summary): no verdict in the headline; give the primary KPI and the main finding")
            pts = value.get("points")
            if not (isinstance(pts, list) and 2 <= len(pts) <= 5 and all(isinstance(x, str) and x.strip() for x in pts)):
                problems.append(f"data line {n} (summary): \"points\" needs 2 to 5 key insights, each a string")
        if PER_THOUSAND.search(json.dumps(value, ensure_ascii=False)):
            problems.append(f"data line {n} ({key}): no \"per 1 000\"; give it as a share (e.g. 0.04% of sends paid)")
    if [ORDER[k] for k in keys] != sorted(ORDER[k] for k in keys):
        problems.append("data lines out of order: " + ", ".join(KEYS))
    for k in KEYS:
        if k != "metric" and keys.count(k) > 1:
            problems.append(f"{k}: {keys.count(k)} lines, need at most 1")
    if "meta" not in keys:
        problems.append("no meta line")
    if not_found and keys != ["meta"]:
        problems.append("meta has \"notFound\": the page has only the meta line")
    if "summary" in keys:
        missing = [k for k in KEYS if k != "summary" and k not in keys]
        if missing:
            problems.append(f"summary is filled in, but these sections are missing: {', '.join(missing)}")
    return problems


def build(data_path, page_path):
    """The template with its data lines replaced by the lines of data_path; written to page_path."""
    with open(TEMPLATE, encoding="utf-8") as f:
        tpl = f.read()
    with open(data_path, encoding="utf-8") as f:
        data = [s.strip() for s in f.read().splitlines() if s.strip()]
    start = tpl.index("<!-- DATA")
    head_end = tpl.index("-->", start) + 3
    end = tpl.index("<!-- END DATA -->")
    page = tpl[:head_end] + "\n" + "\n".join(data) + "\n" + tpl[end:]
    with open(page_path, "w", encoding="utf-8") as f:
        f.write(page)
    return page


def no_image(n, key, reason, folder, base, how):
    """No image on the page: only after check_page.py image was run and failed (<base>.error), and the page says why."""
    err = None if folder is None else os.path.join(folder, f"{base}.error")
    if err and not os.path.exists(err):
        return [f"data line {n} (purpose): no image, and no download was tried; {how}"]
    if err:
        with open(err, encoding="utf-8") as f:
            first = f.readline()
        if not first.startswith(STAMP):
            return [f"data line {n} (purpose): {base}.error was not written by check_page.py image; never write it yourself. "
                    f"{how}"]
    if not reason:
        return [f"data line {n} (purpose): no image; say why in \"{key}\" (the script's error in {base}.error)"]
    return []


def check_push_outline(n, o, folder):
    """A push's outline is its preview: the notification's title and text as sent, and its image, if any."""
    out = []
    extra = set(o) - {"title", "text", "img", "noImg"}
    if extra:
        out.append(f"data line {n} (purpose): a push preview has only \"title\", \"text\" and \"img\" (or \"noImg\"); drop " + ", ".join(sorted(extra)))
    if not (o.get("title") or o.get("text")):
        out.append(f"data line {n} (purpose): the push preview needs the push's \"title\" and \"text\" as sent")
    img = o.get("img")
    if img and not re.match(r"^[\w.-]+\.(jpe?g|png|webp|gif)$", img, re.I):
        out.append(f"data line {n} (purpose): push preview \"img\" must be the file name check_page.py image <folder> push printed")
    elif img and folder is not None and not os.path.exists(os.path.join(folder, img)):
        out.append(f"data line {n} (purpose): push preview \"img\" {img!r} is not in the page folder; download it with check_page.py image <folder> push and publish it with the page")
    if not img:
        out += no_image(n, "noImg", o.get("noImg"), folder, "push",
                        "download the push's image with check_page.py image <page folder> push (it needs no OK; with no image link, or if the call was refused, run it with nothing on stdin)")
    return out


STAMP = "check_page.py image: "  # first line of every <base>.error the image command writes


def image(folder, base="bg"):
    """Download the image whose https URL is on stdin into folder as <base>.<ext>; return the file name. Every
    attempt is recorded: a failure (no link included) writes its reason to <base>.error, which "noBg"/"noImg"
    needs; a success removes it."""
    err = os.path.join(folder, f"{base}.error")

    def fail(why):
        with open(err, "w", encoding="utf-8") as f:
            f.write(STAMP + why + "\n")
        sys.exit(why)

    def public_https(link):
        """The link is https and its host resolves only to public addresses (never this machine or a private
        network): the link comes from Kinoa text, so it is checked before the first request and every redirect."""
        if not re.match(r"^https://[^\s]+$", link):
            return "not an https URL"
        host = urllib.parse.urlsplit(link).hostname
        if not host:
            return "no host in the link"
        try:  # a literal address is checked as it is
            ip = ipaddress.ip_address(host)
            return None if ip.is_global and not ip.is_multicast else "the link's host is not a public address"
        except ValueError:
            pass
        if host.lower() == "localhost" or host.lower().endswith((".localhost", ".local", ".internal")):
            return "the link's host is not a public address"
        if urllib.request.getproxies().get("https"):
            return None  # behind a proxy the host may not resolve here; the proxy resolves it
        try:
            addrs = {a[4][0] for a in socket.getaddrinfo(host, 443, proto=socket.IPPROTO_TCP)}
        except OSError as e:
            return f"host not found: {e}"
        for a in addrs:
            ip = ipaddress.ip_address(a.split("%")[0])
            if not ip.is_global or ip.is_multicast:
                return "the link's host is not a public address"
        return None

    class Redirects(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            why = public_https(newurl)
            if why:
                raise urllib.error.URLError(f"redirect refused: {why}")
            return super().redirect_request(req, fp, code, msg, headers, newurl)

    url = sys.stdin.read().strip()
    if not url:
        fail("no image link")
    why = public_https(url)
    if why:
        fail(why)
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "kinoa-asset-performance"})
        with urllib.request.build_opener(Redirects).open(req, timeout=20) as r:
            data = r.read(5 * 1024 * 1024 + 1)
    except Exception as e:  # network, HTTP or TLS error: the reason is what noBg/noImg says
        fail(f"download failed: {e}")
    if len(data) > 5 * 1024 * 1024:
        fail("image over 5 MB")
    ext = next((e for magic, e in IMAGES.items() if data.startswith(magic)), None)
    if not ext or (ext == "webp" and data[8:12] != b"WEBP"):
        fail("not a JPEG, PNG, WebP or GIF image")
    name = f"{base}.{ext}"
    with open(os.path.join(folder, name), "wb") as f:
        f.write(data)
    if os.path.exists(err):
        os.remove(err)
    return name


def sections(text):
    """The data lines in order, e.g. "meta, purpose, instance, funnel (counted), metric x2"; a funnel is counted
    once any state has users ("v")."""
    keys, counted = [], False
    for s in text.splitlines():
        m = LINE.match(s.strip())
        if not m:
            continue
        keys.append(m.group(1))
        if m.group(1) == "funnel":
            try:
                counted = any(st.get("v") is not None for st in json.loads(m.group(2)).get("states", []))
            except (ValueError, AttributeError):
                pass
    out = []
    for k in dict.fromkeys(keys):
        n = keys.count(k)
        out.append(k + (f" ({'counted' if counted else 'bare'})" if k == "funnel" else "") + (f" x{n}" if n > 1 else ""))
    return ", ".join(out)


USAGE = ("usage: check_page.py <page.html> | check_page.py build <data file> <page.html> | "
         "check_page.py image <page folder> [push] (URL on stdin)")


def main():
    args = sys.argv[1:]
    if args == ["example"]:
        with open(TEMPLATE, encoding="utf-8") as f:
            tpl = f.read()
        a = tpl.index("<!-- DATA")
        print(tpl[a:tpl.index("<!-- END DATA -->", a)].rstrip())
        return
    if len(args) in (2, 3) and args[0] == "image" and (len(args) == 2 or args[2] in ("bg", "push")):
        print(image(*args[1:]))
        return
    if len(args) == 3 and args[0] == "build":
        text = build(args[1], args[2])
        folder = os.path.dirname(os.path.abspath(args[2]))
    elif len(args) == 1:
        folder = os.path.dirname(os.path.abspath(args[0]))
        with open(args[0], encoding="utf-8") as f:
            text = f.read()
    else:
        sys.exit(USAGE)
    problems = check(text, folder)
    if problems:
        print("\n".join(problems))
        sys.exit(1)
    print("OK: " + sections(text))


if __name__ == "__main__":
    main()
