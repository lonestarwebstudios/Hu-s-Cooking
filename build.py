#!/usr/bin/env python3
"""Builds index.html from template.html and data/menu.py. No dependencies."""
import hashlib, html, pathlib, re, unicodedata
from data.menu import MENU, LUNCH, CATERING, PHOTOS, START, SPICE

ROOT = pathlib.Path(__file__).parent
e = html.escape

def money(p):
    return "$" + (p if "." not in p or len(p.split(".")[1]) == 2 else p + "0")

def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

BY_NAME = {d["en"]: d for _, _, _, items in MENU for d in items}
for name in [*PHOTOS, *START, *(n for level in SPICE for n in level)]:
    assert name in BY_NAME, "unknown dish: " + name

def chilies(n):
    if not n:
        return ""
    icons = '<svg aria-hidden="true"><use href="#chili"/></svg>' * n
    return f'<span class="heat" role="img" aria-label="Spice level {n} of 3">{icons}</span>'

def dish(d):
    zh = f'<span class="zh" lang="zh">{e(d["zh"])}</span>' if d["zh"] else ""
    numb = '<span class="numb">numbing</span>' if d["numb"] else ""
    desc = f'<p>{e(d["desc"])}</p>' if d["desc"] else ""
    photo, cls = "", ""
    if d["en"] in PHOTOS:
        img, cls = PHOTOS[d["en"]], ' class="has-photo"'
        photo = (f'<a class="thumb" href="assets/img/v-{img}.webp" data-name="{e(d["en"])}" aria-label="Photo of {e(d["en"])}">'
                 f'<img src="assets/img/t-{img}.webp" width="80" height="80" loading="lazy" alt=""></a>')
    return (f'<li id="d-{slug(d["en"])}"{cls} data-heat="{d["heat"]}">{photo}<div class="top"><h4>{e(d["en"])}</h4>'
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

def card(name):
    d = BY_NAME[name]
    short = name.replace(" (fried)", "").replace(" (no meat)", "").replace(" (half)", ", half")
    return (f'<li><a href="#d-{slug(name)}" data-dish="d-{slug(name)}"><img src="assets/img/c-{PHOTOS[name]}.webp" width="800" height="600" loading="lazy" alt="{e(short)}">'
            f'<span class="name">{e(short)}</span><span class="price">{money(d["price"])}</span>'
            f'<span class="sub-zh"><span lang="zh">{e(d["zh"])}</span>{chilies(d["heat"])}</span></a></li>')

def pick(name):
    short = name.replace(" (fried)", "").replace(" (no meat)", "").replace(" (half)", ", half")
    return (f'<li><a href="#d-{slug(name)}" data-dish="d-{slug(name)}"><span>{e(short)}</span>'
            f'<span>{money(BY_NAME[name]["price"])}</span></a></li>')

start = "".join(card(n) for n in START)
picks = "".join(f'<ul class="picks" data-level="{i}">{"".join(pick(n) for n in names)}</ul>' for i, names in enumerate(SPICE))

page = (ROOT / "template.html").read_text(encoding="utf-8")
for key, val in {"MENU": menu, "TABS": tabs, "LUNCH": lunch, "CATERING": catering, "START": start, "PICKS": picks}.items():
    page = page.replace("{{" + key + "}}", val)
assert "{{" not in page, "unfilled template slot"
# Version the stylesheet and script so a returning visitor never mixes a new page with a cached old file.
for asset in ("styles.css", "script.js"):
    stamp = hashlib.sha1((ROOT / asset).read_bytes()).hexdigest()[:8]
    assert f'"{asset}"' in page, "missing link to " + asset
    page = page.replace(f'"{asset}"', f'"{asset}?v={stamp}"')

(ROOT / "index.html").write_text(page, encoding="utf-8")
print(f"index.html: {sum(len(c[3]) for c in MENU)} menu items")
