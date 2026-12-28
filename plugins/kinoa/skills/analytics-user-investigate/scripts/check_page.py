#!/usr/bin/env python3
"""Check the investigation page's data lines before a publish or update.

usage: python3 check_page.py <page.html>
       python3 check_page.py build <data file> <page.html>
build: copies assets/ladder.html to <page.html> with the lines of <data file> in place of its data lines, then checks
it. Either way: prints OK, or one line per problem and exits 1. Checks every line between "<!-- DATA" and "<!-- END DATA -->":
it is one <script type="application/json" class="d" data-k="..."> line with a known key, its JSON parses, and it
holds no raw "<" (write it as \\u003c), so Kinoa text can't close the script tag. Also: the order is meta, steps,
ruled, limits, summary; "sample":true is gone; and once the summary is filled in, every step is done.
"""
import json
import os
import re
import sys

TEMPLATE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "ladder.html")

LINE = re.compile(r'^<script type="application/json" class="d" data-k="([a-z]+)">(.*)</script>$')
ORDER = {"meta": 0, "step": 1, "ruled": 2, "limits": 3, "summary": 4}


def check(text):
    problems, keys, steps, summary = [], [], [], None
    start = text.find("<!-- DATA")
    end = text.find("<!-- END DATA -->")
    if start < 0 or end < 0 or end < start:
        return ["no <!-- DATA ... <!-- END DATA --> block"]
    body = text[start:end]
    close = body.find("-->")
    if close < 0:
        return ["the <!-- DATA comment is not closed"]
    lines = [s.strip() for s in body[close + 3:].splitlines() if s.strip()]
    for n, line in enumerate(lines, 1):
        m = LINE.match(line)
        if not m:
            problems.append(f"data line {n}: not one <script class=\"d\"> line")
            continue
        key, raw = m.groups()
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
        if key == "meta" and isinstance(value, dict) and value.get("sample") is True:
            problems.append(f"data line {n} (meta): \"sample\":true is still there")
        keys.append(key)
        if key == "step":
            steps.append((n, value.get("state") if isinstance(value, dict) else None, value))
        if key == "summary":
            summary = value
    if [ORDER[k] for k in keys] != sorted(ORDER[k] for k in keys):
        problems.append("data lines out of order: meta, step lines, ruled, limits, summary")
    for k in ("meta", "ruled", "limits", "summary"):
        if keys.count(k) != 1:
            problems.append(f"{k}: {keys.count(k)} lines, need 1")
    if "step" not in keys:
        problems.append("no step line")
    if summary is not None:
        for n, state, value in steps:
            if state != "done":
                title = value.get("title", "") if isinstance(value, dict) else ""
                problems.append(f"data line {n} (step {title!r}): {state!r} but the summary is filled in - finish "
                                "the step or remove its line")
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


USAGE = "usage: check_page.py <page.html> | check_page.py build <data file> <page.html>"


def main():
    args = sys.argv[1:]
    if len(args) == 3 and args[0] == "build":
        text = build(args[1], args[2])
    elif len(args) == 1:
        with open(args[0], encoding="utf-8") as f:
            text = f.read()
    else:
        sys.exit(USAGE)
    problems = check(text)
    if problems:
        print("\n".join(problems))
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
