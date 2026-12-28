#!/usr/bin/env python3
"""Daily KPI report: the fixed data calls and the card, so the model never derives a number itself.

  build_card.py plan [YYYY-MM-DD]   the report day (default: yesterday, UTC) and the exact Kinoa calls to make
  build_card.py build INPUT.json    every KPI, highlight and trend note, then FACTS (for the texts) and the card

INPUT.json holds the game's name, the report day and each call's reply, copied as returned (Daily Project Usage
rows may leave out event_amount_stats). A reply that came in several pages is given as a list of the pages:
  {"game": "My Game", "day": "2026-12-05",
   "Daily Project Usage": {...}, "Live Stats Daily": {...}, "Project Metrics Daily": {...},
   "Retention Daily": {...}, "cohorts": {...}}

The card is assets/card.html with assets/report-config.json and the data block put in; its text slots
({{headline}}, {{points}}, {{closer}}, {{followups}}) are left for the model. Each KPI's definition and
threshold is in report-config.json; how it is calculated is raw() below.
"""
import datetime as dt
import json
import os
import re
import sys


class ReportError(Exception):
    """A defined error: one line `ERROR <CODE>: <message>` on stderr, exit 2. SKILL.md says what to do per code."""
    DAY_NOT_FINISHED = "DAY_NOT_FINISHED"  # the report day is today or later (UTC): its numbers are partial
    INPUT_NOT_JSON = "INPUT_NOT_JSON"      # the build input is not valid JSON
    CONFIG_INVALID = "CONFIG_INVALID"      # report-config.json names a KPI the script can't work out

    def __init__(self, code, message):
        super().__init__(message)
        self.code = code

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
CONFIG = os.path.join(SKILL, "assets", "report-config.json")
TEMPLATE = os.path.join(SKILL, "assets", "card.html")

# The query reads the project's events view; its name differs per project: kinoa_analytics_raw_data_tables_get
# (sources ["events"]) gives it as "view", and the model puts it in place of EVENTS_VIEW.
# Project Metrics Daily would answer most KPIs in one read, but it has a known bug: until it is fixed, it gives only
# the ad revenue, and everything else comes from the other datasets (and, for stickiness, a fixed query over raw events).
# The ready datasets exclude testers; SQL_COHORTS does not yet. No stickiness KPI is configured, so it never runs.
# Before adding one, filter testers out here with the events view's tester field (the card says "Testers excluded").
SQL_COHORTS = (
    "SELECT install_date, countIf(a1) AS d1, countIf(a7) AS d7, countIf(a14) AS d14, "
    "countIf(a1 AND a7) AS d1_and_d7, countIf(a7 AND a14) AS d7_and_d14 "
    "FROM (SELECT user_id, install_date, max(n = 1) AS a1, max(n = 7) AS a7, max(n = 14) AS a14 "
    "FROM (SELECT user_id, install_date, dateDiff('day', install_date, event_date) AS n FROM EVENTS_VIEW "
    "WHERE install_date BETWEEN {from:Date} AND {to:Date} "
    "AND event_date BETWEEN {from:Date} + 1 AND {to:Date} + 14) "
    "WHERE n IN (1, 7, 14) GROUP BY user_id, install_date) "
    "GROUP BY install_date ORDER BY install_date")

WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
DEC = {"count": 0, "money": 2, "money3": 3, "percent": 1, "dec2": 2, "dec4": 4}
NB = "&nbsp;"


def iso(d):
    return d.isoformat()


# The KPIs this script can work out, and the calls (plan keys) each needs. A config KPI not listed here cannot be
# shown: add it here and to raw() in build() first.
DPU, LIVE, PMD, RET, COH = ("Daily Project Usage", "Live Stats Daily", "Project Metrics Daily",
                            "Retention Daily", "cohorts")
SOURCES = {
    "dau": {DPU}, "new_users": {LIVE}, "new_users_per_dau": {LIVE, DPU}, "sessions_per_dau": {LIVE, DPU},
    "gross_revenue": {LIVE, PMD}, "arpdau": {LIVE, PMD, DPU}, "purchase_share": {LIVE, PMD},
    "arpdau_purchase": {LIVE, DPU}, "arppu": {LIVE}, "ppu": {LIVE, DPU}, "average_check": {LIVE},
    "transactions_per_dau": {LIVE, DPU}, "arpdau_ads": {PMD, DPU},
    "d1": {RET, LIVE}, "d7": {RET, LIVE}, "d14": {RET, LIVE}, "s1_7": {COH}, "s7_14": {COH},
}
FORMATS = set(DEC)


def config():
    """report-config.json, checked: every KPI shown must be one this script works out, with a known format."""
    with open(CONFIG) as f:
        cfg = json.load(f)
    errors = []
    for mid in used(cfg) + cfg.get("tiles", []):
        m = cfg["metrics"].get(mid)
        if mid not in SOURCES:
            errors.append("%s: not a KPI the script works out (%s)" % (mid, ", ".join(SOURCES)))
        elif m is None:
            errors.append("%s: missing from metrics" % mid)
        elif m.get("format") not in FORMATS or "name" not in m or "threshold" not in m:
            errors.append("%s: needs a name, a threshold and a format (%s)" % (mid, ", ".join(FORMATS)))
    if errors:
        raise ReportError(ReportError.CONFIG_INVALID, "report-config.json: " + "; ".join(dict.fromkeys(errors)))
    return cfg


def used(cfg):
    return [m for s in cfg["sections"] for m in metrics_of(s)]


def windows(D, cfg):
    """Days back from D that the comparisons and the trend need, and how far before that the cohorts go."""
    back = max([n for c in cfg["comparisons"] for n in c["days_back"]] + [cfg.get("trend_days", 15) - 1])
    coh = max([cfg["metrics"][m].get("cohort_days", 0) for m in used(cfg)] + [0])
    return back, coh


def metrics_of(s):
    return [m for u in s["subsections"] for m in u["metrics"]] if "subsections" in s else s["metrics"]


def plan(day):
    cfg = config()
    D = dt.date.fromisoformat(day) if day else dt.datetime.now(dt.timezone.utc).date() - dt.timedelta(days=1)
    if D >= dt.datetime.now(dt.timezone.utc).date():
        raise ReportError(ReportError.DAY_NOT_FINISHED, "%s is not a finished day (UTC)" % iso(D))
    back, coh = windows(D, cfg)
    first, end = D - dt.timedelta(days=back), D + dt.timedelta(days=1)
    need = set().union(*(SOURCES[m] for m in used(cfg)))
    get = lambda key, start: {"tool": "kinoa_analytics_data_get", "key": key,
                              "arguments": {"dataset": key, "from": iso(start), "to": iso(end)}}
    # Live Stats also gives each retention cohort's size (new users), coh days further back.
    retention = coh if RET in need else 0
    calls = [get(DPU, first), get(LIVE, first - dt.timedelta(days=retention)), get(PMD, first), get(RET, first)]
    calls = [c for c in calls if c["key"] in need]
    sticky = [cfg["metrics"][m]["cohort_days"] for m in used(cfg) if SOURCES[m] == {COH}]
    if sticky:  # stickiness on day d uses the cohort installed cohort_days before d
        calls.append({"tool": "kinoa_analytics_query", "key": COH,
                      "arguments": {"sql": SQL_COHORTS, "parameters": {
                          "from": iso(first - dt.timedelta(days=max(sticky))), "to": iso(D - dt.timedelta(days=min(sticky)))}}})
    out = {"day": iso(D), "calls": calls}
    if any(c["tool"] == "kinoa_analytics_query" for c in calls):
        out["events_view"] = ("Call kinoa_analytics_raw_data_tables_get (sources [\"events\"]) with the data reads; run "
                              "the query with its \"view\" in place of EVENTS_VIEW.")
    print(json.dumps(out, indent=1, ensure_ascii=False))


# ---------------------------------------------------------------------------------------------------------------
def plain(text):
    """Kinoa text for the card, with tags and < > & " removed. js() escapes them, but the model can turn
    \u003c back into < when it copies the card, so the card must hold nothing it could make into HTML."""
    return re.sub(r"\s+", " ", re.sub(r'[<>&"]', "", re.sub(r"<[^>]*>", "", str(text)))).strip()


def rows(reply):
    """The rows of a reply as returned (one page or a list of pages), or of a bare row list."""
    if reply is None:
        return []
    if isinstance(reply, list):
        if reply and isinstance(reply[0], dict) and ("data" in reply[0] or "rows" in reply[0] or "ok" in reply[0]):
            return [r for page in reply for r in rows(page)]
        return reply
    if "data" in reply:
        reply = reply["data"]
    return reply.get("rows") or []


def by_date(reply, key):
    return {str(r.get(key))[:10]: r for r in rows(reply) if r.get(key)}


def num(x):
    try:
        return None if x is None else float(x)
    except (TypeError, ValueError):
        return None


def div(a, b, k=1.0):
    return None if a is None or b in (None, 0) else k * a / b


def build(path):
    cfg = config()
    try:  # "-": the JSON comes through stdin (a quoted heredoc), so no Kinoa text is in the command line
        if path == "-":
            inp = json.load(sys.stdin)
        else:
            with open(path) as f:
                inp = json.load(f)
    except json.JSONDecodeError as e:
        raise ReportError(ReportError.INPUT_NOT_JSON, "line %d, column %d: %s" % (e.lineno, e.colno, e.msg))
    D = dt.date.fromisoformat(inp.get("day") or inp.get("date"))
    back, _ = windows(D, cfg)
    day = lambda n: iso(D - dt.timedelta(days=n))

    dpu = by_date(inp.get(DPU), "day")
    live = by_date(inp.get(LIVE), "step")
    pmd = by_date(inp.get(PMD), "event_date")
    ret = by_date(inp.get(RET), "step")
    coh = by_date(inp.get(COH), "install_date")
    g = lambda table, d, col: num((table.get(d) or {}).get(col))

    # Ad revenue only from a dataset that has it; missing on any day needed -> purchases only (config fallback).
    fallback = any(g(pmd, day(n), "total_ad_revenue") is None for n in range(back + 1))

    def raw(d):
        """Every KPI on activity day d (ISO date), None where the data is missing."""
        dd = dt.date.fromisoformat(d)
        at = lambda n: iso(dd - dt.timedelta(days=n))
        dau, purchase = g(dpu, d, "DAU"), g(live, d, "gross")
        ads = None if fallback else g(pmd, d, "total_ad_revenue")
        gross = purchase if fallback else (None if purchase is None or ads is None else purchase + ads)
        v = {
            "dau": dau, "new_users": g(live, d, "new_users"),
            "new_users_per_dau": div(g(live, d, "new_users"), dau, 100),
            "sessions_per_dau": div(g(live, d, "sessions"), dau),
            "gross_revenue": gross, "arpdau": div(gross, dau),
            "purchase_share": None if fallback else div(purchase, gross, 100),
            "arpdau_purchase": div(purchase, dau), "arppu": div(purchase, g(live, d, "paying_users")),
            "ppu": div(g(live, d, "paying_users"), dau, 100),
            "average_check": div(purchase, g(live, d, "transactions")),
            "transactions_per_dau": div(g(live, d, "transactions"), dau),
            "arpdau_ads": div(ads, dau),
            "s1_7": div(g(coh, at(7), "d1_and_d7"), g(coh, at(7), "d1"), 100),
            "s7_14": div(g(coh, at(14), "d7_and_d14"), g(coh, at(14), "d7"), 100),
        }
        for n in (1, 7, 14):  # DN on day d: players of the cohort installed on d-N back on d, of its new users
            v["d%d" % n] = div(g(ret, d, "day_%d" % n), g(live, at(n), "new_users"), 100)
        return v

    def base(mid, d):
        """The cohort size behind a retention KPI on day d, for "small cohort"."""
        m = cfg["metrics"][mid]
        cd = m.get("cohort_days")
        if not cd:
            return None
        at = iso(dt.date.fromisoformat(d) - dt.timedelta(days=cd))
        if mid == "s1_7":
            return g(coh, at, "d1")
        if mid == "s7_14":
            return g(coh, at, "d7")
        return g(live, at, "new_users")

    N = cfg.get("trend_days", 15)
    days = {n: raw(day(n)) for n in range(back + 1)}
    HI = next((i for i, c in enumerate(cfg["comparisons"]) if c.get("highlight")), 0)

    def mean(xs):
        return None if any(x is None for x in xs) else sum(xs) / len(xs)

    def rnd(x, f):
        if x is None:
            return None
        # 6 significant digits: rounding to the card's decimals here would round twice (9.647 -> 9.65 -> 9.7)
        r = float("%.6g" % x)
        return int(r) if r == int(r) else r

    values, facts = {}, {}
    for mid in used(cfg):
        m, f = cfg["metrics"][mid], cfg["metrics"][mid]["format"]
        x = days[0].get(mid)
        comps = [mean([days[n].get(mid) for n in c["days_back"]]) for c in cfg["comparisons"]]
        trend = [days[n].get(mid) for n in range(N - 1, -1, -1)]
        if x is None and all(c is None for c in comps):
            continue
        known = [t for t in trend if t is not None]
        best = x is not None and len(known) > 1 and x >= max(known)
        worst = x is not None and len(known) > 1 and x <= min(known)
        # rank among the trend days (1 = best), and the run of rises or drops ending on D
        rank = 1 + sum(1 for t in known if x is not None and t > x)
        low = 1 + sum(1 for t in known if x is not None and t < x)
        run, sign = 0, 0
        for a, b in zip(trend[::-1][1:], trend[::-1]):
            if a is None or b is None or a == b:
                break
            s = 1 if b > a else -1
            if sign and s != sign:
                break
            sign, run = s, run + 1
        c = comps[HI]
        change = None if x is None or c in (None, 0) else (x - c) / c * 100
        v = {"day": rnd(x, f), "comparisons": [rnd(y, f) for y in comps], "trend": [rnd(t, f) for t in trend]}
        b = base(mid, day(0))
        if b is not None and b < 100:
            v["small_cohort"] = True
        if fallback and m.get("fallback"):
            v["fallback"] = True
        values[mid] = v
        facts[mid] = {"change": change, "best": best, "worst": worst, "rank": rank, "low": low,
                      "run": run if run >= 2 else 0, "sign": sign, "n": len(known)}

    # Highlights: change against the highlight comparison at least the threshold (either way), or best / worst in
    # the trend days; never a KPI with "highlight": false. At most 5: largest moves first, revenue and DAU on ties.
    cand = [mid for mid in values if cfg["metrics"][mid].get("highlight", True) is not False and
            ((facts[mid]["change"] is not None and abs(facts[mid]["change"]) >= cfg["metrics"][mid]["threshold"])
             or facts[mid]["best"] or facts[mid]["worst"])]
    cand.sort(key=lambda mid: (-abs(facts[mid]["change"] or 0), mid not in ("gross_revenue", "dau")))
    for mid in cand[:5]:
        fx = facts[mid]
        up = fx["change"] > 0 if fx["change"] else fx["best"]
        values[mid]["highlight"] = "up" if up else "down"
        values[mid]["note"] = note(mid, cfg, fx, N, up, head(cfg["comparisons"][HI], D))

    data = {"game": plain(inp.get("game", "")), "date": iso(D), "values": values}
    print_facts(cfg, D, data, facts)
    print(card(cfg, data))


def ordinal(n):
    return "%d%s" % (n, "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th"))


def note(mid, cfg, fx, N, up, hhead):
    """The trend note, at most 8 words, from the data only."""
    what = "cohort" if cfg["metrics"][mid].get("cohort_days") else "day"
    parts = []
    if fx["best"]:
        parts.append("Best %s in %d" % (what, N))
    elif fx["worst"]:
        parts.append("Lowest %s in %d" % (what, N))
    elif up and fx["rank"] <= 3:
        parts.append("%s best %s in %d" % (ordinal(fx["rank"]), what, N))
    elif not up and fx["low"] <= 3:
        parts.append("%s lowest %s in %d" % (ordinal(fx["low"]), what, N))
    if fx["run"]:
        parts.append("%s %s in a row" % (ordinal(fx["run"]), "rise" if fx["sign"] > 0 else "drop"))
    if not parts and fx["change"] is not None:
        parts.append("%s%.1f%% vs %s" % ("+" if fx["change"] > 0 else "", fx["change"], hhead))
    s = ", ".join(parts)
    if len(s.split()) > 8:  # both parts would pass 8 words ("Best day in 15, 2nd rise in a row"): the rank only
        s = parts[0]
    return s[0].upper() + s[1:]


# --- formatting, the same as the card's script ------------------------------------------------------------------
def fmt(v, f):
    if v is None:
        return "—"
    s = "%.*f" % (DEC[f], abs(v))
    a, _, b = s.partition(".")
    a = re.sub(r"\B(?=(\d{3})+(?!\d))", NB, a)
    s = a + ("." + b if b else "")
    sg = "-" if v < 0 else ""
    return sg + "$" + s if f in ("money", "money3") else sg + s + "%" if f == "percent" else sg + s


def head(c, D):
    if len(c["days_back"]) == 1:
        d = D - dt.timedelta(days=c["days_back"][0])
        return "%s %d %s" % (WD[d.weekday()], d.day, d.strftime("%b"))
    return (c.get("label") or "Avg of {n} days").replace("{n}", str(len(c["days_back"]))).replace(
        "{wd}", WD[D.weekday()])


def print_facts(cfg, D, data, facts):
    heads = [head(c, D) for c in cfg["comparisons"]]
    HI = next((i for i, c in enumerate(cfg["comparisons"]) if c.get("highlight")), 0)
    print("FACTS (numbers exactly as the card shows them; copy them as written)")
    print("Report day: %s %d %s %d (UTC)" % (WD[D.weekday()], D.day, D.strftime("%b"), D.year))
    print("Columns: day | " + " | ".join(heads) + ". Tiles: " + ", ".join(cfg["tiles"]) +
          " (the only % changes allowed, against " + heads[HI] + ")")
    groups = [(u["name"], u["metrics"]) for s in cfg["sections"] for u in (s.get("subsections") or [s])]
    for group, mids in groups:
        for mid in mids:
            m, v, fx = cfg["metrics"][mid], data["values"].get(mid), facts.get(mid)
            name = (m.get("fallback") or {}).get("name") if v and v.get("fallback") else m["name"]
            if not v:
                print("- %s: —" % name)
                continue
            line = "- %s (%s): %s | %s" % (name, group, fmt(v["day"], m["format"]),
                                         " | ".join(fmt(c, m["format"]) for c in v["comparisons"]))
            if mid in cfg["tiles"] and fx["change"] is not None:
                line += " | tile change %s%.1f%%" % ("+" if round(fx["change"], 1) > 0 else "", fx["change"])
            if m.get("cohort_days"):
                d = D - dt.timedelta(days=m["cohort_days"])
                line += " | cohort installed %d %s" % (d.day, d.strftime("%b"))
            tags = []
            if fx["best"]:
                tags.append("best in %d" % fx["n"])
            if fx["worst"]:
                tags.append("lowest in %d" % fx["n"])
            if fx["run"]:
                tags.append("%s %s in a row" % (ordinal(fx["run"]), "rise" if fx["sign"] > 0 else "drop"))
            if v.get("small_cohort"):
                tags.append("small cohort")
            if tags:
                line += " | " + ", ".join(tags)
            if v.get("highlight"):
                line += " | HIGHLIGHT %s: %s" % (v["highlight"], v["note"])
            print(line)
    print()


def js(v):
    """JSON safe inside <script>: Kinoa text (the game name) can hold "</script>", so < > & are escaped."""
    return (json.dumps(v, ensure_ascii=False)
            .replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026"))


def card(cfg, data):
    """The template with the config and the data put in; HTML comments dropped (they are for maintainers)."""
    with open(TEMPLATE) as f:
        html = f.read()
    html = re.sub(r"\s*<!--[\s\S]*?-->", "", html).lstrip()
    c = js(cfg)
    lines = ['  %s: %s' % (js(k), js(v)) for k, v in data["values"].items()]
    d = ('{"game": %s, "date": %s, "values": {\n%s\n}}' %
         (js(data["game"]), js(data["date"]), ",\n".join(lines)))
    return html.replace("{{config}}", c).replace("{{data}}", d)


if __name__ == "__main__":
    try:
        if len(sys.argv) >= 2 and sys.argv[1] == "plan":
            plan(sys.argv[2] if len(sys.argv) > 2 else None)
        elif len(sys.argv) == 3 and sys.argv[1] == "build":
            build(sys.argv[2])
        else:
            sys.exit(__doc__)
    except ReportError as e:
        print("ERROR %s: %s" % (e.code, e), file=sys.stderr)
        sys.exit(2)
