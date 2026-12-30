#!/usr/bin/env python3
"""Checks the built site (run after tools/build.py): sitemap index, canonicals, breadcrumbs, ayah anchors and every
internal link. Exits 1 with the list of problems. Standard library only; about 20 seconds.

python3 tools/validate_site.py"""
import html
import json
import os
import re
import sys
from collections import Counter, deque

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
import links as LK
import sitemaps

SITE = "https://quran.ilmualam.com/"
SKIP = {"tools", "dist", "node_modules", "assets", "worker", "engine", "data-surah", "micro", "feed"}
AYAT = {n: len(json.load(open(f"{REPO}/data-surah/surah-{n}.json", encoding="utf8"))) for n in LK.SLUG}
errs = []


def err(page, msg):
    errs.append(f"/{page}: {msg}")


def load():
    pages = {}
    for d, dirs, files in os.walk(REPO):
        rel = os.path.relpath(d, REPO).replace(os.sep, "/")
        if rel == ".":
            dirs[:] = [x for x in dirs if x not in SKIP and not x.startswith(".")]
        for f in files:
            p = f if rel == "." else f"{rel}/{f}"
            if f == "index.html":
                pages[p[:-10]] = open(os.path.join(d, f), encoding="utf8").read()
            elif rel == "." and f == "dasar-privasi.html":  # served at /dasar-privasi
                pages[f[:-5]] = open(os.path.join(d, f), encoding="utf8").read()
    return pages


def sitemap_urls():
    idx = open(f"{REPO}/sitemap.xml", encoding="utf8").read()
    kids = re.findall(rf"<loc>{re.escape(SITE)}(sitemap-[a-z]+\.xml)</loc>", idx)
    if "<sitemapindex" not in idx or len(kids) != idx.count("<loc>") or len(kids) != len(sitemaps.ORDER):
        err("sitemap.xml", f"not a clean index of {len(sitemaps.ORDER)} child sitemaps")
    out = {}
    for k in kids:
        t = open(f"{REPO}/{k}", encoding="utf8").read()
        rows = re.findall(r"<loc>([^<]*)</loc>\s*<lastmod>(\d{4}-\d\d-\d\d)</lastmod>", t)
        if len(rows) != t.count("<url>"):
            err(k, "an entry has no <lastmod>")
        want = max(m for _, m in rows)
        if f"{k}</loc>\n    <lastmod>{want}<" not in idx:
            err(k, "index <lastmod> is not the newest of its pages")
        for u, m in rows:
            if u in out:
                err(k, f"{u} is listed twice")
            out[u] = m
    return kids, out


def main():
    pages = load()
    kids, sm = sitemap_urls()
    canon_other, meta, ids, out = [], {}, {}, {}
    for p, t in pages.items():
        url = SITE + p
        c = re.findall(r'<link rel="canonical" href="([^"]*)">', t)
        noindex = 'name="robots" content="noindex' in t
        if len(c) != 1 or "#" in c[0]:
            err(p, f"canonical {c}")
        self_canon = c == [url]
        if not self_canon:
            canon_other.append(p)
            if not c[0].startswith("https://www.ilmualam.com/"):
                err(p, f"canonical points to {c[0]}")
        if (url in sm) != (self_canon and not noindex):
            err(p, "in a sitemap but not indexable" if url in sm else "indexable but in no sitemap")
        if url in sm and f'<meta property="article:modified_time" content="{sm[url]}">' not in t and p:
            err(p, "sitemap lastmod differs from article:modified_time")
        ids[p] = re.findall(r'\sid="([^"]+)"', t)
        dup = [i for i, n in Counter(ids[p]).items() if n > 1]
        if dup:
            err(p, f"duplicate id {dup[:3]}")
        ids[p] = set(ids[p])
        # breadcrumb: same trail in the JSON-LD and on the page, every step a real page
        ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', t, re.S).group(1))["@graph"]
        bc = next(x for x in ld if x["@type"] == "BreadcrumbList")["itemListElement"]
        if [b["position"] for b in bc] != list(range(1, len(bc) + 1)) or bc[-1]["item"] != url:
            err(p, "BreadcrumbList positions or last item")
        meta[p] = [b["item"] for b in bc]
        if p:
            nav = re.search(r'<nav class="crumb".*?</nav>', t, re.S)
            shown = re.findall(r'<a href="/([^"]*)"', nav.group(0)) if nav else None
            if shown != [b[len(SITE):] for b in meta[p][:-1]]:
                err(p, f"visible breadcrumb {shown} differs from JSON-LD")
        body = re.sub(r"<(script|style)\b.*?</\1>", "", t, flags=re.S)
        out[p] = {html.unescape(h) for h in re.findall(r'<a\b[^>]*?\shref="([^"]*)"', body)}

    # a page's trail must be its parent's trail plus itself
    for p, trail in meta.items():
        if len(trail) < 3 or trail[-2].endswith("#surah"):
            continue
        parent = trail[-2][len(SITE):]
        if parent not in meta:
            err(p, f"breadcrumb parent /{parent} does not exist")
        elif meta[parent] != trail[:-1]:
            err(p, f"breadcrumb skips a level: /{parent} has the trail {[x[len(SITE):] for x in meta[parent]]}")

    # links: clean, live, no hash URL where a static page exists, no dead-end masjid zone
    graph = {}
    for p, hrefs in out.items():
        graph[p] = set()
        for h in hrefs:
            if h.startswith(SITE):
                h = "/" + h[len(SITE):]
            if h.startswith("#"):
                h = f"/{p}{h}"
            elif not h.startswith("/") or h.startswith("//"):
                continue
            path, _, frag = h[1:].partition("#")
            path = path.split("?")[0]
            if re.match(r"(surah|juz)-\d", frag) and not (frag in ids.get(path, ())):
                err(p, f"crawlable hash link {h}")
            if path in pages:
                graph[p].add(path)
                if frag and "=" not in frag and frag not in ids[path]:
                    err(p, f"{h}: no such anchor")
                if path.startswith("cari-masjid/") and path != p and 'content="noindex' in pages[path]:
                    err(p, f"links to the unsynced zone {h}")
            elif not os.path.isfile(f"{REPO}/{path}"):
                err(p, f"dead link {h}" + (" (missing trailing slash)" if path + "/" in pages else ""))
    # every ayah of every surah has its own anchor
    for n, s in LK.SLUG.items():
        if not {f"ayat-{a}" for a in range(1, AYAT[n] + 1)} <= ids[s + "/"]:
            err(s + "/", "an ayah has no id")
        if pages[s + "/"].count('class="cpa"') != AYAT[n]:
            err(s + "/", "an ayah has no copy-link button")
    # click depth from the home page
    depth, q = {"": 0}, deque([""])
    while q:
        p = q.popleft()
        for x in graph[p]:
            if x not in depth:
                depth[x] = depth[p] + 1
                q.append(x)
    for u in sm:
        p = u[len(SITE):]
        if p not in depth:
            err(p, "orphan: no link path from the home page")
        elif depth[p] > 3:
            err(p, f"{depth[p]} clicks from the home page")
    for p in pages:
        if p.startswith(sitemaps.DOA) and depth.get(p, 99) > 2:
            err(p, "a doa page more than 2 clicks from the home page")
    # robots.txt and scripts
    if f"Sitemap: {SITE}sitemap.xml\n" not in open(f"{REPO}/robots.txt").read():
        err("robots.txt", "sitemap index not declared")
    cta = open(f"{REPO}/assets/js/surah-cta.js").read()
    if re.search(r'<a[^>]*href="[^"]*#surah', cta) or not all(f'"{s}"' in cta for s in LK.SLUG.values()):
        err("assets/js/surah-cta.js", "a surah link is not path-based")

    if errs:
        print(f"{len(errs)} problem(s):")
        print("\n".join(errs[:60]))
        sys.exit(1)
    print(f"Site OK: {len(pages)} pages, {len(sm)} URLs in {len(kids)} sitemaps, {len(canon_other)} pages with a canonical on www.ilmualam.com, "
          f"deepest indexed page {max(depth[u[len(SITE):]] for u in sm)} clicks from home")


if __name__ == "__main__":
    main()
