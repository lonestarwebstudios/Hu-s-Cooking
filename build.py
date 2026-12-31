#!/usr/bin/env python3
"""Builds index.html from template.html and data/menu.py. No dependencies."""
import html, json, pathlib
from data.menu import MENU, LUNCH, CATERING

ROOT = pathlib.Path(__file__).parent
e = html.escape

def money(p):
    return "$" + (p if "." not in p or len(p.split(".")[1]) == 2 else p + "0")

def chilies(n):
    if not n:
        return ""
    icons = '<svg aria-hidden="true"><use href="#chili"/></svg>' * n
    return f'<span class="heat" role="img" aria-label="Spice level {n} of 3">{icons}</span>'

def dish(d):
    zh = f'<span class="zh" lang="zh">{e(d["zh"])}</span>' if d["zh"] else ""
    numb = '<span class="numb">numbing</span>' if d["numb"] else ""
    desc = f'<p>{e(d["desc"])}</p>' if d["desc"] else ""
    return (f'<li data-heat="{d["heat"]}"><div class="top"><h4>{e(d["en"])}</h4>'
            f'<span class="price">{money(d["price"])}</span></div>'
            f'<div class="meta">{zh}{chilies(d["heat"])}{numb}</div>{desc}</li>')

menu = "".join(
    f'<section class="cat" id="m-{k}" aria-labelledby="h-{k}"><h3 id="h-{k}">{e(n)} <span lang="zh">{z}</span></h3>'
    f'<ul>{"".join(dish(d) for d in items)}</ul></section>'
    for k, n, z, items in MENU)
tabs = "".join(f'<button type="button" data-cat="m-{k}">{e(n)}</button>' for k, n, _, _ in MENU)

lunch = "".join(
    f'<div><h3>{e(g)}</h3><ul>' +
    "".join(f'<li>{e(n)} <span class="zh" lang="zh">{z}</span>{chilies(h)}</li>' for n, z, h in items) +
    "</ul></div>" for g, items in LUNCH.items())

catering = "".join(
    f'<div><h3>{e(g)}</h3><dl>' +
    "".join(f'<div><dt>{e(n)}<small>{e(s)}</small></dt><dd>${p}</dd></div>' for n, s, p in items) +
    "</dl></div>" for g, items in CATERING)

page = (ROOT / "template.html").read_text(encoding="utf-8")
for key, val in {"MENU": menu, "TABS": tabs, "LUNCH": lunch, "CATERING": catering}.items():
    page = page.replace("{{" + key + "}}", val)
assert "{{" not in page, "unfilled template slot"
(ROOT / "index.html").write_text(page, encoding="utf-8")
print(f"index.html: {sum(len(c[3]) for c in MENU)} menu items")
