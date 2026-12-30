"""Sitemap index (sitemap.xml) + one child sitemap per topic, with a <lastmod> that only moves when the content does.

lastmod.json (site root) keeps {path: [content hash, date]} for every indexed page. The nightly deploy never commits, so
it first downloads the lastmod.json that is live (LASTMOD_LIVE=<file>, see deploy-cloudflare.yml) and falls back to the
committed copy: a page keeps its date while its hash matches either one, otherwise it gets the build day.

The hash covers what a reader came for: title, description and the text of <main>. Header, footer, breadcrumb, share bar,
ads, sidebar, tool cards, buttons and the "Dikemas kini" line are left out, so a design change never re-dates the site.
Clock and countdown widgets ("hari ini", "lagi 40 hari", 05:48) are left out too, except on the DAILY pages, where
today's times ARE the content."""
import datetime as dt
import hashlib
import html
import json
import os
import re

DAILY = ("waktu-solat/", "waktu-berbuka-puasa/", "waktu-imsak/", "kalendar-hijrah/")
DOA = ("doa-", "ayat-kursi/", "amanar-rasul/", "tahiyat-akhir/")
# (file, test on the path); the first match wins and "core" takes the rest
GROUPS = [
    ("surah", lambda p: p.startswith("surah-")),
    ("juz", lambda p: re.match(r"juz-\d+/", p)),
    ("solat", lambda p: p.startswith(("waktu-solat/", "waktu-berbuka-puasa/", "waktu-imsak/"))),
    ("masjid", lambda p: p.startswith("cari-masjid/")),
    ("zakat", lambda p: p.startswith("zakat-")),
    ("doa", lambda p: p.startswith(DOA)),
    ("nabi", lambda p: p.startswith("kisah-nabi/")),
    ("haji", lambda p: p.startswith("haji-umrah/")),
    ("belajar", lambda p: p.startswith(("belajar", "solat-sunat/", "solat-jamak-qasar/", "tahlil-ringkas/"))),
    ("nama", lambda p: p.startswith("nama-bayi-islam/")),
    ("core", lambda p: True),
]
ORDER = ["core", "surah", "juz", "solat", "masjid", "zakat", "doa", "nabi", "haji", "belajar", "nama"]
assert sorted(ORDER) == sorted(k for k, _ in GROUPS)


def group(path):
    return next(k for k, f in GROUPS if f(path))


_DROP = re.compile(r"<(style|script|button|select|nav|aside)\b.*?</\1>|<p class=\"meta2\">.*?</p>|<div class=\"share\".*?</div>"
                   r"|<section aria-labelledby=\"h-rel\">.*?</section>", re.S)
_BLN = "Januari|Februari|Mac|April|Mei|Jun|Julai|Ogos|September|Oktober|November|Disember|Jan|Feb|Apr|Jul|Ogo|Sep|Okt|Nov|Dis"
_HARI = "Ahad|Isnin|Selasa|Rabu|Khamis|Jumaat|Sabtu"
_CLOCK = re.compile(rf"\b\d{{1,2}}:\d{{2}}\b|(?:\b(?:{_HARI}),? )?\b\d{{1,2}} (?:{_BLN})\b(?: \d{{4}})?|\blagi \d+ hari\b|\b\d+ jam \d+ minit\b|\b(?:{_HARI})\b")
# blocks redrawn for "today" on pages that are not about today: Asmaul Husna's name of the day, the Ramadan countdown
_TODAY = re.compile(r'<div class="and" id="and">.*?</div>|<ul class="pop" aria-label="Ramadan">.*?</ul>', re.S)


def fingerprint(page, path):
    """Hash of the reader-facing content of a rendered page."""
    title = re.search(r"<title>(.*?)</title>", page, re.S).group(1)
    desc = re.search(r'<meta name="description" content="(.*?)">', page, re.S).group(1)
    main = page[page.index('<main id="utama">'):page.index("</main>")]
    daily = path.startswith(DAILY)
    if not daily:
        main = _TODAY.sub(" ", main)
    text = html.unescape(re.sub(r"<[^>]+>", " ", _DROP.sub(" ", main))).replace("▶ Dengar", " ")
    if not daily:
        text = _CLOCK.sub("#", text)
    return hashlib.sha256(" ".join(f"{title} {desc} {text}".split()).encode()).hexdigest()[:12]


def _load(path):
    try:
        d = json.load(open(path, encoding="utf8"))
        return {k: v for k, v in d.items() if isinstance(v, list) and len(v) == 2 and re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(v[1]))}
    except (OSError, ValueError, AttributeError):
        return {}


class LastMod:
    def __init__(self, repo, day=None):
        self.file = f"{repo}/lastmod.json"
        # the live copy first: it knows the date every visitor and crawler has already seen
        self.known = [d for d in (_load(os.environ.get("LASTMOD_LIVE", "")), _load(self.file)) if d]
        self.day = day or (dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=8)).date().isoformat()
        self.out, self.bumped = {}, []

    def date(self, path, page):
        fp = fingerprint(page, path)
        old = [d[path] for d in self.known if path in d]
        day = next((v[1] for v in old if v[0] == fp), None)
        if day is None:
            day = max([self.day] + [v[1] for v in old])  # never move a date backwards
            self.bumped.append(path)
        self.out[path] = [fp, day]
        return day

    def save(self):
        rows = ",\n".join(f"{json.dumps(k)}:{json.dumps(v)}" for k, v in sorted(self.out.items()))
        open(self.file, "w", encoding="utf8", newline="\n").write("{\n" + rows + "\n}\n")


def write(repo, site, urls):
    """urls: [(path, lastmod)] of every indexed page. Writes sitemap-<group>.xml and the index; returns {group: count}."""
    by = {k: [] for k in ORDER}
    for p, m in urls:
        by[group(p)].append((p, m))
    assert all(by.values()), [k for k in by if not by[k]]
    head = '<?xml version="1.0" encoding="UTF-8"?>\n'
    ns = 'xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"'
    for k, rows in by.items():
        open(f"{repo}/sitemap-{k}.xml", "w", newline="\n").write(
            f"{head}<urlset {ns}>\n" + "".join(f"  <url>\n    <loc>{site}{p}</loc>\n    <lastmod>{m}</lastmod>\n  </url>\n" for p, m in rows) + "</urlset>\n")
    open(f"{repo}/sitemap.xml", "w", newline="\n").write(
        f"{head}<sitemapindex {ns}>\n" + "".join(
            f"  <sitemap>\n    <loc>{site}sitemap-{k}.xml</loc>\n    <lastmod>{max(m for _, m in rows)}</lastmod>\n  </sitemap>\n" for k, rows in by.items())
        + "</sitemapindex>\n")
    return {k: len(v) for k, v in by.items()}
