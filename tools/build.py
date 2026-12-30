import json, re, hashlib, html, sys, os
import datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from surahs import S, MADANI, ALIAS, POPULAR, ARTICLES
from pages import build_pages, tool_cards, hero, meta_line
from pages2 import build_pages2
from pages3 import build_state_pages
from pages4 import build_pages4, r_phase
import ramadan
from pages5 import build_masjid_pages
from pages6 import build_pages6
from pages7 import build_pages7
from pages8 import build_jamak
from pages9 import build_pages9
from pages10 import build_zp
from pages11 import build_pages11
from pages12 import build_faraid
from pages13 import build_pages13
from pages14 import build_pages14
from pages15 import build_pages15, PATH as SURAH_PAGE, INDEXED as SURAH_INDEXED
from pages16 import build_pages16
from pages17 import build_pages17
# Cloudflare serves foo.html at /foo (foo.html answers 307), so canonical/sitemap use the extensionless URL
def clean(path): return path[:-5] if path == "dasar-privasi.html" else path
from pages18 import build_pages18
from pages19 import build_pages19
from pages20 import build_pages20
from pages21 import build_pages21
from pages22 import build_pages22
from pages23 import build_pages23
import links as LK
import masjid
import sitemaps
from urllib.parse import quote, urlparse

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCR = os.path.dirname(os.path.abspath(__file__))
SITE = "https://quran.ilmualam.com/"
MAIN = "https://www.ilmualam.com/"
TODAY = "2026-10-18"
DATE_TOK = "@@LASTMOD@@"  # replaced by stamp() once the page body, and so its content hash, is known
BULAN = ["Januari", "Februari", "Mac", "April", "Mei", "Jun", "Julai", "Ogos", "September", "Oktober", "November", "Disember"]
TODAYMS = f"{int(TODAY[8:])} {BULAN[int(TODAY[5:7]) - 1]} {TODAY[:4]}"
OGIMG = "https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhJxqp-Slnk0sIXWrsKrRUlkwOb7NZPN-JVM3fRd5hg4RN6Ppx9k2X0jMNzMhz3Z6JS1vXNpZqEBCA4MyAuwJDs_FZD6wbPG-YiL2_znJmH6880F69I_bZbxUw7HT7xCM79S9KF_MrPcmXLHNPkpyxQiXRHSx0OhfIEyxqiVbOQ142DUKEDaS8BnNzss44/w1200-h630-p-k-no-nu/al-quran-online-baca-digital.webp"
TITLE = "Baca Al-Quran Online (Penuh 30 Juz) dengan Audio & Terjemahan"
DESC = "Baca Al-Quran online penuh 30 juzuk percuma: 114 surah dengan teks Arab, Rumi, terjemahan Bahasa Melayu & audio 5 qari. Mudah dibaca di telefon."

# ---- Google AdSense: paste the publisher ID and up to 3 ad-unit slot IDs, then rebuild ----
# Empty client = no ad code at all. Ads are never placed inside the surah reader.
ADS_CLIENT = "ca-pub-0182550701431501"
ADS_SLOTS = ["9461174464", "3127379609", "8148092792"]  # quran-1, quran-2, quran-3: after the surah list, after "Konteks Malaysia", after the FAQ

URLS = ARTICLES
MISSING = [n for n in range(1, 115) if n not in URLS]

# ---- Quran data integrity (counts, ids, empty fields, pinned checksums) before anything is generated ----
import validate_quran
validate_quran.main()

# ---- ayah counts straight from the data ----
AYAT = {}
for i in range(1, 115):
    AYAT[i] = len(json.load(open(f"{REPO}/data-surah/surah-{i}.json", encoding="utf8")))
assert sum(AYAT.values()) == 6236, sum(AYAT.values())

def normk(s):
    return re.sub(r"\s+", " ", re.sub(r"[\-'’`‘.,:()]", " ", s.lower())).strip()


def normq(s):
    return re.sub(r"[\s\-'’`‘.]", "", s.lower())

def e(s):
    return html.escape(s, quote=True)

# ---- surah cards ----
cards = []
items = []
for n in range(1, 115):
    ar, ru, mean, juz = S[n]
    kind = "d" if n in MADANI else "k"
    kn = "Madaniyyah" if kind == "d" else "Makkiyyah"
    meta = f"{kn} · Juz {juz}"
    q = normq(f"{n} {ru} {mean} {ar} {ALIAS.get(n, '')}")
    links = ([f'<a href="/{SURAH_PAGE[n]}">Teks penuh</a>'] if n in SURAH_PAGE else []) + ([f'<a href="{URLS[n]}" rel="noopener">Artikel penuh ↗</a>'] if n in URLS else [])
    art = f'<span class="x">{" · ".join(links)}</span>' if links else ""
    cards.append(
        f'<li class="sc" data-n="{n}" data-t="{kind}" data-q="{e(q)}" data-ar="{e(ar)}" data-name="{e(ru)}" data-mean="{e(mean)}" data-ayat="{AYAT[n]}" data-meta="{meta}">'
        f'<a class="m" href="{LK.surah(n)}"><span class="num">{n}</span><span class="nm">{e(ru)}</span>'
        f'<span class="sa" lang="ar" dir="rtl">{e(ar)}</span>'
        f'<span class="sd">{e(mean)} · {AYAT[n]} ayat · {meta}</span></a>{art}</li>'
    )
    items.append({"@type": "ListItem", "position": n, "name": f"Surah {ru}", "url": SITE + SURAH_PAGE[n] if n in SURAH_INDEXED else URLS.get(n, SITE + SURAH_PAGE[n])})
GRID = "\n".join(cards)

POP = "".join(f'<li><a href="{LK.surah(n)}" data-r="{n}">{e(S[n][1])}</a></li>' for n in POPULAR)

FAQ = [
 ("Adakah sah membaca Al-Quran secara online?",
  "Ya. Membaca Al-Quran melalui laman web atau aplikasi adalah sah dan diterima jumhur ulama selagi teksnya tepat dan tidak diubah. Ganjaran dikira bagi setiap huruf yang dibaca, walau pun melalui mushaf fizikal atau skrin."),
 ("Perlukah berwuduk untuk membuka dan membaca Al-Quran di telefon?",
  "Tidak diwajibkan. Ulama kontemporari umumnya menganggap skrin telefon bukan mushaf sebenar, jadi wuduk tidak menjadi syarat. Namun berwuduk tetap digalakkan sebagai adab terhadap kalam Allah."),
 ("Bolehkah wanita haid atau nifas menggunakan Al-Quran online ini?",
  "Melihat dan membaca dalam hati umumnya dibenarkan, dan mendengar audio qari diharuskan oleh jumhur ulama. Bacaan dengan suara dengan niat tilawah semasa haid atau nifas diperselisihkan; dalam mazhab Syafi'i ia ditegah, manakala sebahagian mazhab lain membenarkannya. Rujuk mufti atau pejabat agama negeri anda untuk keputusan yang tepat bagi keadaan anda."),
 ("Adakah teks Al-Quran di laman ini tepat?",
  "Teks Arab dan terjemahan dimuatkan terus daripada dataset 114 surah yang disimpan dalam laman ini tanpa sebarang suntingan pada paparan. Untuk kepastian tambahan, sentiasa rujuk mushaf bercetak yang disahkan, dan laporkan sebarang kesilapan kepada kami melalui ilmualam.com."),
 ("Boleh saya dengar bacaan daripada qari yang berbeza?",
  "Boleh. Pilihan qari ialah Mishary Rashid Alafasy, Abdul Rahman As-Sudais, Mahmoud Khalil Al-Husary, Abdul Basit dan Saad Al-Ghamadi. Audio dimainkan ayat demi ayat dan boleh disambung secara automatik."),
 ("Bolehkah saya menanda dan menyambung bacaan terakhir?",
  "Boleh. Tanda ayat dan kedudukan bacaan terakhir disimpan secara setempat dalam pelayar (localStorage) di peranti anda sahaja. Tiada akaun diperlukan, dan data itu akan hilang jika anda mengosongkan data pelayar."),
 ("Adakah pahala membaca Al-Quran digital sama dengan mushaf fizikal?",
  "Ya, ganjaran dikira berdasarkan setiap huruf yang dibaca dengan niat ibadah, tanpa mengira medium sama ada mushaf fizikal atau paparan digital. Wallahu a'lam."),
 ("Bolehkah laman ini mengajar tajwid?",
  "Laman ini berfungsi sebagai alat bantu: anda boleh mendengar bacaan qari ayat demi ayat dan mengulanginya. Namun belajar tajwid dan makhraj paling baik secara bertalaqqi dengan guru yang bertauliah."),
]

HUKUM_TITLE = "Hukum Membaca Al-Quran Secara Digital (Mengikut Mazhab Syafi'i)"

def sha(s):
    import base64
    return "sha256-" + base64.b64encode(hashlib.sha256(s.encode()).digest()).decode()

THEME_JS = 'try{var t=localStorage.getItem("ilmq:theme");if(t){t=JSON.parse(t);if(t==="light"||t==="dark")document.documentElement.setAttribute("data-theme",t)}}catch(e){}'

# Google Tag Manager. Shared tahlil links carry the deceased's name in the hash (#nama=...), and GA4 can record the
# full URL, so those views load no tags. Deferred like AdSense: GTM (and the GA4 tag it loads, ~190 KB) starts on the
# first tap, key, scroll or touch, or 3.5 s after the load event, so it never competes with first paint (mobile
# Lighthouse: ~300-600 ms less blocking time). Visitors who leave within ~5 s without touching the page are not counted.
# The snippet's hash goes in the CSP, so any edit here is picked up by the build.
GTM_ID = "GTM-WSR3DZ2D"
GTM_JS = ("if(!/[#&]nama=/.test(location.hash))(function(w,d,i){var on=0,ev=['pointerdown','keydown','scroll','touchstart'];"
          "function go(){if(on)return;on=1;ev.forEach(function(e){w.removeEventListener(e,go,true)});"
          "w.dataLayer=w.dataLayer||[];w.dataLayer.push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
          "var j=d.createElement('script');j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i;d.head.appendChild(j)}"
          "ev.forEach(function(e){w.addEventListener(e,go,{capture:true,passive:true})});"
          "w.addEventListener('load',function(){setTimeout(go,3500)})})"
          f"(window,document,'{GTM_ID}');")

from cssbuild import build as build_css, mini
css = build_css(f"{SCR}/home.css", f"{REPO}/assets/css/quran.min.css")
# tool/info pages: landing styles + tool styles, without the reader widget CSS
css_page = mini(open(f"{SCR}/home.css", encoding="utf8").read()) + mini(open(f"{SCR}/tools.css", encoding="utf8").read())

graph = {
 "@context": "https://schema.org",
 "@graph": [
  {"@type": "Organization", "@id": MAIN + "#org", "name": "The Ilmu Alam", "url": MAIN,
   "logo": {"@type": "ImageObject", "url": SITE + "assets/icons/icon-512.png", "width": 512, "height": 512},
   "sameAs": ["https://www.facebook.com/ilmualam", "https://twitter.com/ilmualam", "https://www.youtube.com/@theilmualam", "https://ilmualam.bsky.social/"]},
  {"@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": "Al-Quran Online – Ilmu Alam", "inLanguage": "ms-MY", "publisher": {"@id": MAIN + "#org"}},
  {"@type": "WebPage", "@id": SITE + "#webpage", "url": SITE, "name": TITLE, "description": DESC, "inLanguage": "ms-MY",
   "isPartOf": {"@id": SITE + "#website"}, "about": {"@type": "Thing", "name": "Al-Quran"},
   "primaryImageOfPage": {"@type": "ImageObject", "url": OGIMG, "width": 1200, "height": 630},
   "breadcrumb": {"@id": SITE + "#crumbs"}, "datePublished": TODAY, "dateModified": DATE_TOK,
   "mainEntity": {"@id": SITE + "#surah-list"}, "publisher": {"@id": MAIN + "#org"},
   "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".lead", "#utama .box"]}},
  {"@type": "BreadcrumbList", "@id": SITE + "#crumbs", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "Ilmu Alam", "item": MAIN},
    {"@type": "ListItem", "position": 2, "name": "Al-Quran Online", "item": SITE}]},
  {"@type": "WebApplication", "@id": SITE + "#app", "name": "Al-Quran Online", "url": SITE, "applicationCategory": "EducationalApplication",
   "operatingSystem": "Any (web browser)", "inLanguage": "ms-MY", "isAccessibleForFree": True,
   "offers": {"@type": "Offer", "price": "0", "priceCurrency": "MYR"}, "publisher": {"@id": MAIN + "#org"},
   "featureList": ["114 surah (30 juzuk)", "Teks Arab, Rumi dan terjemahan Bahasa Melayu", "Audio 5 qari ayat demi ayat", "Tanda ayat dan sambung bacaan", "Mod gelap"]},
  {"@type": "ItemList", "@id": SITE + "#surah-list", "name": "Senarai 114 Surah Al-Quran", "numberOfItems": 114, "itemListOrder": "https://schema.org/ItemListOrderAscending", "itemListElement": items},
  {"@type": "FAQPage", "@id": SITE + "#faq", "inLanguage": "ms-MY",
   "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
 ],
}
JSONLD = json.dumps(graph, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

faq_html = "\n".join(
    f'<details class="q"><summary><h3>{e(q)}</h3></summary><div class="an"><p>{e(a)}</p></div></details>' for q, a in FAQ
)

ICON_LINKS = ('<link rel="icon" href="/favicon.ico" sizes="48x48">\n'
              '<link rel="icon" href="/assets/icons/favicon-96.png" type="image/png" sizes="96x96">\n'
              '<link rel="apple-touch-icon" href="/assets/icons/apple-touch-icon.png">')

def share_bar(url, text):
    u, t = quote(url, safe=""), quote(text, safe="")
    links = [("wa", "WhatsApp", f"https://wa.me/?text={quote(text + ' ' + url, safe='')}"),
             ("tg", "Telegram", f"https://t.me/share/url?url={u}&amp;text={t}"),
             ("fb", "Facebook", f"https://www.facebook.com/sharer/sharer.php?u={u}"),
             ("x", "X", f"https://x.com/intent/post?text={t}&amp;url={u}")]
    a = "".join(f'<a class="sbtn {k}" href="{h}" target="_blank" rel="noopener nofollow">{n}</a>' for k, n, h in links)
    return (f'<div class="share" role="group" aria-label="Kongsi laman ini"><span class="shl">Kongsi:</span>{a}'
            f'<button class="sbtn cp" type="button" data-share="copy" data-url="{e(url)}">Salin pautan</button>'
            f'<button class="sbtn nt" type="button" data-share="native" data-url="{e(url)}" data-title="{e(text)}" hidden>Lagi…</button></div>')

# Sulvo (surge.sulvo.com): phone sticky ad only; AdSense keeps the in-page spots, where Sulvo has earned far less per view.
# Both tags are used exactly as Sulvo gives them, with the head tag straight in <head> (never delayed or wrapped).
SULVO_HEAD = ('<link rel="preload" as="script" href="https://live.demand.supply/up.js">\n'
              '<script async data-cfasync="false" type="text/javascript" src="https://live.demand.supply/up.js"></script>\n')
SULVO_STICKY = '<div data-ad="ilmualam.com_sticky_mobile_bottom_1" data-devices="m:1,t:1,d:0"   class="demand-supply"></div>'
def sulvo(page):
    """Add the phone sticky ad to pages that already have ads, unless the page is for reciting or tapping."""
    if 'class="ad"' not in page:
        return page
    if 'id="bacaan"' in page or 'id="surah"' in page or f'canonical" href="{SITE}tasbih-digital/"' in page:
        return page
    page = page.replace("<title>", SULVO_HEAD + "<title>", 1)
    return re.sub(r"(<body[^>]*>)", lambda m: m[1] + SULVO_STICKY, page, count=1)

def ad(i):
    if not ADS_CLIENT or not ADS_SLOTS[i]:
        return ""
    return (f'<aside class="ad" aria-label="Iklan"><span class="adl">Iklan</span><ins class="adsbygoogle" data-ad-client="{e(ADS_CLIENT)}" '
            f'data-ad-slot="{e(ADS_SLOTS[i])}" data-ad-format="auto" data-full-width-responsive="true"></ins></aside>')

ADS_ON = bool(ADS_CLIENT and any(ADS_SLOTS))
if ADS_ON:
    # AdSense loads scripts, frames and pixels from many rotating Google hosts, so the strict policy is relaxed
    # No script hashes here: browsers ignore 'unsafe-inline' when a hash is present, which blocks inline code inside ad frames
    csp = (f"default-src 'self'; script-src 'self' 'unsafe-inline' 'unsafe-eval' https:; style-src 'unsafe-inline' https:; "
           "img-src 'self' data: https:; font-src 'self' https:; frame-src https:; connect-src 'self' https:; worker-src 'self'; "
           "media-src 'self' https: blob:; object-src 'none'; base-uri 'self'; form-action 'self' https://api.follow.it")
else:
    # Google hosts from developers.google.com/tag-platform/security/guides/csp: GTM, its preview mode, and GA4 with Ads endpoints (.com.my = Malaysian visitors).
    # Inline code stays blocked, so GTM Custom HTML tags and Custom JavaScript variables will not run.
    G_HITS = "https://www.googletagmanager.com https://*.google-analytics.com https://*.google.com https://*.google.com.my https://*.g.doubleclick.net"
    csp = (f"default-src 'none'; script-src 'self' '{sha(THEME_JS)}' '{sha(GTM_JS)}' https://www.googletagmanager.com https://tagmanager.google.com; "
           "style-src 'unsafe-inline' https://www.googletagmanager.com https://tagmanager.google.com https://fonts.googleapis.com; "
           f"img-src 'self' data: {G_HITS} https://ssl.gstatic.com https://www.gstatic.com; font-src 'self' data: https://fonts.gstatic.com; worker-src 'self'; "
           f"media-src https://everyayah.com; connect-src 'self' https://www.e-solat.gov.my https://overpass-api.de https://overpass.kumi.systems {G_HITS} https://pagead2.googlesyndication.com; "
           "frame-src https://www.googletagmanager.com; manifest-src 'self'; base-uri 'self'; form-action 'self' https://api.follow.it")
ADMETA = f'<meta name="google-adsense-account" content="{e(ADS_CLIENT)}">\n' if ADS_CLIENT else ""
HEADER = open(f"{SCR}/header.html", encoding="utf8").read()
FOOTER = open(f"{SCR}/footer.html", encoding="utf8").read()

def render(tpl, rep):
    for k, v in rep.items():
        tpl = tpl.replace(k, v)
    assert "{{" not in tpl, re.findall(r"\{\{\w+\}\}", tpl)
    return tpl

# countdown line under the homepage buttons, from 120 days before Ramadan until its last day (refreshed by the nightly deploy)
def ramadan_line(day):
    s = ramadan.season(day)
    if not s["start"] - dt.timedelta(120) <= day < s["start"] + dt.timedelta(s["n"]):
        return ""
    return f'<ul class="pop" aria-label="Ramadan"><li><a href="/waktu-berbuka-puasa/">{r_phase(s, day)}</a></li></ul>\n'

PAGE = open(f"{SCR}/page.html", encoding="utf8").read()
rep = {
 "{{HEADER}}": HEADER, "{{FOOTER}}": FOOTER, "{{ICONS}}": ICON_LINKS, "{{ADMETA}}": ADMETA,
 "{{SHARE}}": share_bar(SITE, "Baca Al-Quran online percuma – 114 surah, audio & terjemahan Melayu:"),
 "{{AD1}}": ad(0), "{{AD2}}": ad(1), "{{AD3}}": ad(2),
 "{{CSP}}": csp, "{{TITLE}}": e(TITLE), "{{DESC}}": e(DESC), "{{SITE}}": SITE, "{{MAIN}}": MAIN, "{{OGIMG}}": OGIMG,
 "{{CSS}}": css, "{{THEMEJS}}": THEME_JS, "{{GTMJS}}": GTM_JS, "{{JSONLD}}": JSONLD, "{{GRID}}": GRID, "{{POP}}": POP,
 "{{RAMADAN}}": ramadan_line(dt.date.fromisoformat(os.environ.get("SOLAT_DATE") or TODAY)),
 "{{TOOLS}}": tool_cards(""), "{{POPIDS}}": ",".join(map(str, POPULAR)), "{{FAQ}}": faq_html, "{{HUKUM}}": e(HUKUM_TITLE), "{{TODAYMS}}": TODAYMS, "{{TODAY}}": DATE_TOK,
}
PAGE = render(PAGE, rep)

# ---- every other page: tools/layout.html around bodies from tools/pages.py (+ privacy.html, 404) ----
import plans, og
ORG, WEBSITE = graph["@graph"][0], graph["@graph"][1]
LAYOUT = open(f"{SCR}/layout.html", encoding="utf8").read()
FONT_PRELOAD = '<link rel="preload" href="/assets/fonts/amiri-arabic-400-normal.woff2" as="font" type="font/woff2" crossorigin>\n'
PUBLISHED = "2026-10-17"  # first publication of the tool/info pages; dateModified follows TODAY


def header_for(path):
    href = f'<a href="/{path}">'
    return HEADER.replace(href, f'<a href="/{path}" aria-current="page">') if path and href in HEADER else HEADER


def page_graph(pg, url, ogimg, mod):
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Al-Quran Online", "item": SITE}]
    crumbs += [{"@type": "ListItem", "position": i, "name": n, "item": SITE + p if p is not None else url} for i, (n, p) in enumerate(pg["crumbs"], 2)]
    wp = {"@type": pg.get("schema", "WebPage"), "@id": url + "#webpage", "url": url, "name": pg["title"], "description": pg["desc"],
          "inLanguage": "ms-MY", "isPartOf": {"@id": SITE + "#website"}, "breadcrumb": {"@id": url + "#crumbs"},
          "primaryImageOfPage": {"@type": "ImageObject", "url": ogimg, "width": 1200, "height": 630},
          "dateModified": mod, "author": {"@id": MAIN + "#org"}, "publisher": {"@id": MAIN + "#org"},
          "about": [{"@type": "Thing", "name": a} for a in pg.get("about", [])] + ([{"@id": pg["about_ref"]}] if pg.get("about_ref") else []),
          "speakable": {"@type": "SpeakableSpecification", "cssSelector": ["h1", ".box"]}}
    if pg["path"] != "dasar-privasi.html":
        wp["datePublished"] = pg.get("published", PUBLISHED)
    nodes = [ORG, WEBSITE, wp, {"@type": "BreadcrumbList", "@id": url + "#crumbs", "itemListElement": crumbs}] + pg.get("nodes", [])
    if pg.get("app"):
        a = pg["app"]
        wp["mainEntity"] = {"@id": url + "#app"}
        nodes.append({"@type": "WebApplication", "@id": url + "#app", "name": a["name"], "url": url,
                      "applicationCategory": "LifestyleApplication" if pg["path"] == "tasbih-digital/" else "EducationalApplication",
                      "operatingSystem": "Any (web browser)", "browserRequirements": "Requires JavaScript", "inLanguage": "ms-MY",
                      "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "MYR"},
                      "featureList": a["features"], "image": ogimg, "publisher": {"@id": MAIN + "#org"}})
    if pg.get("itemlist"):
        il = pg["itemlist"]
        wp["mainEntity"] = {"@id": url + "#list"}
        nodes.append({"@type": "ItemList", "@id": url + "#list", "name": il["name"], "numberOfItems": len(il["items"]), "itemListElement": il["items"]})
    if pg.get("faq"):
        nodes.append({"@type": "FAQPage", "@id": url + "#faq", "inLanguage": "ms-MY", "isPartOf": {"@id": url + "#webpage"},
                      "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pg["faq"]]})
    return json.dumps({"@context": "https://schema.org", "@graph": nodes}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


PRIV_DATE, PRIV_DATEMS = "2026-11-27", "27 November 2026"  # effective date: change when the policy text changes
PRIV_BODY = render(open(f"{SCR}/privacy.html", encoding="utf8").read(), {"{{MAIN}}": MAIN, "{{TODAYMS}}": PRIV_DATEMS, "{{TODAY}}": PRIV_DATE})
NOTFOUND = ('<div class="hero sm"><div class="wrap"><h1>Halaman Tidak Dijumpai (404)</h1><p class="lead">Pautan ini mungkin telah berubah. '
            'Cuba salah satu pautan di bawah.</p></div></div><div class="wrap mn pg1"><div class="ct"><section aria-labelledby="h-404">'
            '<h2 id="h-404">Mungkin anda mencari</h2>' + tool_cards(None, "tcards big") +
            '<p><a class="btn3" href="/">📖 Ke laman utama Al-Quran Online</a></p></section></div></div>')
# the monthly prayer-time sync rebuilds with SOLAT_DATE=<today in MYT> so the state pages' month facts stay current
SOLAT_DAY = os.environ.get("SOLAT_DATE") or TODAY
PAGES = build_pages2({"TODAY": TODAY, "TODAYMS": TODAYMS, "share": share_bar, "ad": ad}) + build_pages4({"TODAY": TODAY, "TODAYMS": TODAYMS, "SOLAT_DAY": SOLAT_DAY, "share": share_bar, "ad": ad}) + build_state_pages({"TODAY": TODAY, "TODAYMS": TODAYMS, "SOLAT_DAY": SOLAT_DAY, "share": share_bar, "ad": ad}) + build_masjid_pages({"TODAY": TODAY, "TODAYMS": TODAYMS, "SOLAT_DAY": SOLAT_DAY, "share": share_bar, "ad": ad}) + build_pages14({"TODAY": TODAY, "TODAYMS": TODAYMS, "SOLAT_DAY": SOLAT_DAY, "share": share_bar, "ad": ad}) + build_pages6({"TODAY": TODAY, "TODAYMS": TODAYMS, "SOLAT_DAY": SOLAT_DAY, "share": share_bar, "ad": ad}) + build_pages7({"TODAY": TODAY, "TODAYMS": TODAYMS, "SOLAT_DAY": SOLAT_DAY, "share": share_bar, "ad": ad}) + build_jamak({"TODAY": TODAY, "TODAYMS": TODAYMS, "SOLAT_DAY": SOLAT_DAY, "share": share_bar, "ad": ad}) + build_pages9({"TODAY": TODAY, "TODAYMS": TODAYMS, "SOLAT_DAY": SOLAT_DAY, "share": share_bar, "ad": ad}) + [build_zp({"TODAY": TODAY, "TODAYMS": TODAYMS, "share": share_bar, "ad": ad})] + build_pages11({"TODAY": TODAY, "TODAYMS": TODAYMS, "share": share_bar, "ad": ad}) + [build_faraid({"TODAY": TODAY, "TODAYMS": TODAYMS, "share": share_bar, "ad": ad})] + build_pages13({"TODAY": TODAY, "TODAYMS": TODAYMS, "share": share_bar, "ad": ad}) + build_pages15({"TODAY": TODAY, "TODAYMS": TODAYMS, "share": share_bar, "ad": ad}) + build_pages16({"TODAY": TODAY, "TODAYMS": TODAYMS, "share": share_bar, "ad": ad}) + build_pages17({"TODAY": TODAY, "TODAYMS": TODAYMS, "share": share_bar, "ad": ad}) + build_pages18({"TODAY": TODAY, "TODAYMS": TODAYMS, "share": share_bar, "ad": ad}) + build_pages19({"TODAY": TODAY, "TODAYMS": TODAYMS, "share": share_bar, "ad": ad}) + build_pages20({"TODAY": TODAY, "TODAYMS": TODAYMS, "SOLAT_DAY": SOLAT_DAY, "share": share_bar, "ad": ad}) + build_pages21({"TODAY": TODAY, "TODAYMS": TODAYMS, "SOLAT_DAY": SOLAT_DAY, "share": share_bar, "ad": ad}) + build_pages22({"TODAY": TODAY, "TODAYMS": TODAYMS, "SOLAT_DAY": SOLAT_DAY, "share": share_bar, "ad": ad}) + build_pages({"TODAY": TODAY, "TODAYMS": TODAYMS, "share": share_bar, "ad": ad}) + [
    dict(path="dasar-privasi.html", kind="info", data=False, arabic=False, modified=PRIV_DATE, title="Dasar Privasi – Al-Quran Online | Ilmu Alam",
         ogtitle="Dasar Privasi – Al-Quran Online",
         desc="Dasar privasi Al-Quran Online (quran.ilmualam.com): data yang disimpan dalam pelayar anda, kuki, iklan (AdSense, Sulvo) dan hak anda di bawah PDPA 2010.",
         crumbs=[("Dasar Privasi", None)], body=PRIV_BODY, faq=[], about=["Dasar privasi"],
         llms="Dasar privasi: tiada akaun; tetapan, tanda bacaan, kiraan tasbih dan kemajuan khatam disimpan dalam localStorage; borang hubungi (nama dan e-mel, dihantar melalui Cloudflare Email Routing); pihak ketiga (Google AdSense, Sulvo, EveryAyah.com, Cloudflare); hak di bawah PDPA 2010."),
    dict(path="404.html", kind="info", data=False, arabic=False, noindex=True, title="Halaman Tidak Dijumpai – Al-Quran Online",
         ogtitle="Al-Quran Online", desc="Halaman tidak dijumpai. Baca Al-Quran online atau gunakan alat khatam, hafazan, tasbih dan carian ayat.",
         crumbs=[("404", None)], body=NOTFOUND, faq=[], about=[]),
]
# ---- /peta-laman/: HTML sitemap generated from PAGES, so it lists exactly what sitemap.xml lists ----
PETA_GROUPS = [
    ("quran", "Al-Quran, Surah & Tajwid", lambda s: s.startswith(("surah-", "juz-")) or s in {"ayat-kursi", "amanar-rasul", "senarai-juzuk-al-quran", "cari-ayat-al-quran", "jadual-khatam-al-quran", "jadual-hafazan-al-quran", "belajar", "belajar-tajwid", "belajar-iqra", "belajar-mengaji"}),
    ("doa", "Doa, Zikir & Tasbih", lambda s: s.startswith("doa-") or s in {"zikir-pagi-petang", "tahiyat-akhir", "tahlil-ringkas", "tasbih-digital", "asmaul-husna"}),
    ("solat", "Panduan Solat", lambda s: s in {"belajar-solat", "solat-jamak-qasar", "solat-sunat"}),
    ("waktu", "Waktu Solat, Berbuka & Kalendar Hijrah", lambda s: s in {"waktu-solat", "waktu-berbuka-puasa", "kalendar-hijrah"}),
    ("masjid", "Cari Masjid & Surau", lambda s: s == "cari-masjid"),
    ("zakat", "Zakat & Faraid", lambda s: s.startswith("zakat-") or s == "faraid"),
    ("haji", "Haji & Umrah", lambda s: s == "haji-umrah"),
    ("nabi", "Kisah 25 Nabi", lambda s: s == "kisah-nabi"),
    ("nama", "Nama Bayi Islam", lambda s: s == "nama-bayi-islam"),
    ("laman", "Alat & Maklumat Laman", lambda s: True),
]


def peta_laman(pages):
    listed = [p for p in pages if not p.get("noindex") and not p.get("canonical") and "/maksud-nama-" not in p["path"]]
    maksud = sum(1 for p in pages if "/maksud-nama-" in p["path"] and not p.get("noindex"))
    groups = {k: [] for k, _, _ in PETA_GROUPS}
    for p in listed + [dict(path="peta-laman/", ogtitle="Peta Laman")]:
        seg = p["path"].split("/")[0].replace(".html", "")
        groups[next(k for k, _, f in PETA_GROUPS if f(seg))].append(p)
    toc = "".join(f'<li><a href="#{k}">{e(n)}</a> ({len(groups[k])})</li>' for k, n, _ in PETA_GROUPS if groups[k])
    secs = ""
    for k, n, _ in PETA_GROUPS:
        if not groups[k]:
            continue
        lis = "".join(f'<li><a href="/{clean(p["path"])}">{e(p["ogtitle"])}</a></li>' for p in groups[k])
        note = (f'<p>Serta {maksud} halaman maksud nama, dipautkan dari setiap halaman huruf di atas.</p>' if k == "nama" and maksud else "")
        secs += f'<section aria-labelledby="{k}"><h2 id="{k}">{e(n)}</h2><ul class="pl">{lis}</ul>{note}</section>'
    total = sum(len(v) for v in groups.values()) + 1
    body = hero("Peta Laman", "Semua halaman Al-Quran Online di quran.ilmualam.com, disusun mengikut topik.", [("Peta Laman", None)])
    body += f'''<div class="wrap mn pg1"><div class="ct prose">
{meta_line(TODAY, TODAYMS)}
<style>.pl{{columns:2 240px;column-gap:24px;padding-left:1.2em!important}}.pl li{{break-inside:avoid;margin:0 0 6px!important}}.pltoc{{columns:2 220px}}</style>
<div class="box"><p><strong>Ringkasan:</strong> laman ini mempunyai {total + maksud} halaman awam: pembaca <a href="/">Al-Quran 114 surah</a>, alat ibadah, panduan dan rujukan. Untuk enjin carian, lihat <a href="/sitemap.xml">sitemap.xml</a>. Artikel penuh diterbitkan di <a href="{MAIN}">www.ilmualam.com</a> (<a href="{MAIN}p/sitemap.html">peta laman artikel</a>).</p></div>
<nav aria-label="Kandungan peta laman"><ul class="pltoc">{toc}</ul></nav>
{secs}
</div></div>'''
    return dict(path="peta-laman/", kind="info", schema="CollectionPage", data=False, arabic=False,
                title="Peta Laman – Al-Quran Online (The Ilmu Alam)", ogtitle="Peta Laman Al-Quran Online",
                desc="Senarai semua halaman Al-Quran Online: 114 surah, doa, waktu solat, zakat, haji & umrah, kisah nabi, nama bayi Islam dan alat ibadah.",
                crumbs=[("Peta Laman", None)], body=body, faq=[], about=["Peta laman"],
                llms="Peta laman: senarai semua halaman quran.ilmualam.com mengikut topik.")


PAGES += build_pages23({"TODAY": TODAY, "TODAYMS": TODAYMS, "share": share_bar, "ad": ad})
PAGES.append(peta_laman(PAGES))

# hub card badges are counted from the pages really built, so a card can never promise more than the site has
COUNTS = {k: sum(1 for p in PAGES if f(p["path"])) for k, f in {
    "juz": lambda p: re.match(r"juz-\d+/", p), "doa": lambda p: p != "doa-harian/" and p.startswith(sitemaps.DOA), "nabi": lambda p: re.match(r"kisah-nabi/.", p),
    "haji": lambda p: re.match(r"haji-umrah/.", p), "sunat": lambda p: re.match(r"solat-sunat/.", p), "fitrah": lambda p: re.match(r"zakat-fitrah/.", p)}.items()}
COUNTS["solat"] = len(masjid.ZONEINFO)
COUNTS["masjid"] = sum(1 for z in masjid.ZONEINFO if masjid.ready(z))


def fill_badges(page):
    return re.sub(r"<!--n:(\w+)-->", lambda m: str(COUNTS[m[1]]), page)


LASTMOD = sitemaps.LastMod(REPO, os.environ.get("SOLAT_DATE"))


def stamp(page, path, date=None):
    """One date per page: sitemap lastmod, JSON-LD dateModified, article:modified_time and the visible "Dikemas kini" line."""
    d = date or LASTMOD.date(path, page)
    page = page.replace(DATE_TOK, d)
    page = re.sub(r'(Dikemas kini: <time datetime=")[^"]*(">)[^<]*(</time>)', lambda m: f"{m[1]}{d}{m[2]}{int(d[8:])} {BULAN[int(d[5:7]) - 1]} {d[:4]}{m[3]}", page)
    return page, d


PAGE, HOME_MOD = stamp(fill_badges(PAGE), "")
PAGE = sulvo(PAGE)
open(f"{REPO}/index.html", "w", encoding="utf8", newline="\n").write(PAGE)
OUTPUTS = {"": PAGE}
for pg in PAGES:
    url = SITE + clean(pg["path"])
    slug = pg.get("og") or pg["path"].strip("/").replace(".html", "")
    ogp = og.card(slug, *pg.get("ogcard", (pg["ogtitle"], pg["desc"]))) if not pg.get("noindex") else None
    ogimg = SITE + ogp if ogp else OGIMG
    data = (f'<script type="application/json" id="qd">{plans.jsdata()}</script>\n' if pg.get("data") else "") + (pg.get("extra_data", "") + "\n" if pg.get("extra_data") else "")
    html_out = render(LAYOUT, {
        "{{HEADER}}": header_for(pg["path"]), "{{FOOTER}}": FOOTER, "{{BODY}}": pg["body"], "{{DATA}}": data,
        "{{SCRIPTS}}": ('<script src="/assets/js/alat.js" defer></script>\n' if pg["kind"] == "tool" else "") + "".join(f'<script src="{u}" defer></script>\n' for u in pg.get("scripts", [])),
        "{{PRELOAD}}": FONT_PRELOAD if pg.get("arabic") else "", "{{ICONS}}": ICON_LINKS, "{{ADMETA}}": ADMETA, "{{CSP}}": csp,
        "{{ROBOTS}}": "noindex,follow" if pg.get("noindex") else "index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1",
        "{{OGTYPE}}": "website", "{{TITLE}}": e(pg["title"]), "{{OGTITLE}}": e(pg["ogtitle"]), "{{DESC}}": e(pg["desc"]), "{{URL}}": url, "{{CANON}}": pg.get("canonical") or url, "{{OGIMG}}": ogimg,
        "{{CSS}}": css_page, "{{THEMEJS}}": THEME_JS, "{{GTMJS}}": GTM_JS, "{{JSONLD}}": page_graph(pg, url, ogimg, DATE_TOK), "{{TODAY}}": DATE_TOK, "{{MAIN}}": MAIN})
    assert len(pg["title"]) <= 70 and len(pg["desc"]) <= 160, (pg["path"], len(pg["title"]), len(pg["desc"]))
    out = f"{REPO}/{pg['path']}" + ("index.html" if pg["path"].endswith("/") else "")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    # pages outside the sitemap keep their declared date; indexed pages get the tracked one
    listed = not pg.get("noindex") and not pg.get("canonical")
    html_out, pg["lastmod"] = stamp(fill_badges(html_out), clean(pg["path"]), None if listed else pg.get("modified", TODAY))
    html_out = sulvo(html_out)
    open(out, "w", encoding="utf8", newline="\n").write(html_out)
    OUTPUTS[pg["path"]] = html_out

# RSS feeds for Pinterest boards (feed/<board>.xml) and readers (feed.xml), with 2:3 pin images in assets/pin/
import feeds
FEEDS = feeds.build(PAGES, SITE, REPO, TODAY, PUBLISHED)

# Malay translation index for /cari-ayat-al-quran/ (fetched only when the visitor starts searching)
os.makedirs(f"{REPO}/assets/data", exist_ok=True)
open(f"{REPO}/assets/data/terjemahan-ms.json", "w", encoding="utf8", newline="\n").write(json.dumps(
    [[v["translation"] for v in json.load(open(f"{REPO}/data-surah/surah-{i}.json", encoding="utf8"))] for i in range(1, 115)],
    ensure_ascii=False, separators=(",", ":")))

# index of official JAKIM timetables present (assets/data/solat/<ZONE>-<YEAR>.json), so /waktu-solat/ never requests a missing file
SOLAT_DIR = f"{REPO}/assets/data/solat"
os.makedirs(SOLAT_DIR, exist_ok=True)
open(f"{SOLAT_DIR}/index.json", "w", newline="\n").write(json.dumps(sorted(f[:-5] for f in os.listdir(SOLAT_DIR) if re.fullmatch(r"[A-Z]{3}\d{2}-\d{4}\.json", f))))

# site search index for the header search (fetched on first open): every indexed page + 114 surah
SEARCH = [[p["ogtitle"], "/" + clean(p["path"]), p["desc"][:120], normk(" ".join([p["title"], p["desc"], " ".join(p.get("about", []))]))]
          for p in PAGES if not p.get("noindex") and p["path"] != "dasar-privasi.html" and not p["path"].startswith("surah-")]
SEARCH = [["Baca Al-Quran Online (114 surah)", "/#surah", "Teks Arab, Rumi, terjemahan Melayu dan audio 5 qari.", normk("al-quran quran baca mushaf surah audio qari terjemahan")]] + SEARCH
SEARCH += [[f"Surah {S[n][1]} ({n})", LK.surah(n), f"{S[n][2]} · {AYAT[n]} ayat · Juz {S[n][3]}", normk(f"surah {n} {S[n][1]} {S[n][1].replace('-', '')} {S[n][2]} {S[n][0]} {ALIAS.get(n, '')}")] for n in range(1, 115)]
open(f"{REPO}/assets/data/cari.json", "w", encoding="utf8", newline="\n").write(json.dumps(SEARCH, ensure_ascii=False, separators=(",", ":")))

# ---- supporting files ----
# pages whose canonical points elsewhere (the state berbuka pages -> www.ilmualam.com posts) stay out of the sitemap
INDEXED = [("", HOME_MOD)] + [(clean(p["path"]), p["lastmod"]) for p in PAGES if not p.get("noindex") and not p.get("canonical")]
BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended"]
robots = f"# robots.txt for {SITE}\n# Everything is public. Search engines and AI answer engines are welcome.\n\nUser-agent: *\nAllow: /\n\n"
robots += "".join(f"User-agent: {b}\nAllow: /\n\n" for b in BOTS) + f"Sitemap: {SITE}sitemap.xml\n"
open(f"{REPO}/robots.txt", "w", newline="\n").write(robots)
SITEMAPS = sitemaps.write(REPO, SITE, INDEXED)
LASTMOD.save()

lines = [f"- [{S[n][1]} ({n}) – {S[n][2]}, {AYAT[n]} ayat]({URLS.get(n, SITE + SURAH_PAGE[n])})" for n in range(1, 115)]
tool_lines = [f"- [{p['title']}]({SITE}{clean(p['path'])}): {p['llms']}" for p in PAGES if p["kind"] in ("tool", "ref", "hub") and not p.get("noindex")]
info_lines = [f"- [{p['title']}]({SITE}{clean(p['path'])}): {p['llms']}" for p in PAGES if p["kind"] == "info" and not p.get("noindex")]
open(f"{REPO}/llms.txt", "w", encoding="utf8", newline="\n").write(f"""# Al-Quran Online – Ilmu Alam

> Pembaca Al-Quran online percuma dalam Bahasa Melayu: 114 surah (30 juzuk) dengan teks Arab, bacaan Rumi, terjemahan Bahasa Melayu dan audio murottal daripada 5 qari, serta alat jadual khatam, jadual hafazan, tasbih digital, carian ayat dan senarai 30 juzuk. Dikendalikan oleh The Ilmu Alam ({MAIN}).

Laman utama menerangkan hukum membaca Al-Quran secara digital mengikut mazhab Syafi'i (wuduk, haid/nifas, pahala), konteks Malaysia, glosari dan soalan lazim. Ia bukan fatwa; rujuk mufti atau pejabat agama negeri untuk keputusan peribadi. Muka surat merujuk Mushaf Madinah 604 muka surat; jumlah ayat 6,236 (riwayat Hafs, kiraan Kufah).

## Halaman utama
- [{TITLE}]({SITE}): senarai 114 surah, pembaca dalam halaman, FAQ.

## Alat
""" + "\n".join(tool_lines) + f"""

## Maklumat laman
""" + "\n".join(info_lines) + """

## Data
- Teks Arab, Rumi dan terjemahan Melayu setiap surah tersedia dalam /data-surah/surah-N.json (N = 1–114).
- Terjemahan Melayu semua ayat dalam satu fail: /assets/data/terjemahan-ms.json (tatasusunan 114 surah, setiap satu tatasusunan ayat).
- Audio ayat demi ayat: EveryAyah.com (Alafasy, As-Sudais, Al-Husary, Abdul Basit, Al-Ghamadi).

## Senarai surah (artikel penuh di ilmualam.com jika ada)
""" + "\n".join(lines) + "\n")

ICONS = [
 {"src": "assets/icons/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
 {"src": "assets/icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
 {"src": "assets/icons/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]
SC = [("Waktu Berbuka Puasa", "Berbuka", "./waktu-berbuka-puasa/"), ("Surah Yasin", "Yasin", "./#surah-36"), ("Surah Al-Kahfi", "Al-Kahfi", "./#surah-18"),
      ("Tasbih Digital", "Tasbih", "./tasbih-digital/"), ("Jadual Khatam Al-Quran", "Khatam", "./jadual-khatam-al-quran/")]
open(f"{REPO}/manifest.webmanifest", "w", encoding="utf8", newline="\n").write(json.dumps({
 "id": "/", "name": "Al-Quran Online – Ilmu Alam", "short_name": "Al-Quran", "description": DESC, "lang": "ms-MY", "dir": "ltr",
 "start_url": "./?utm_source=pwa", "scope": "./", "display": "standalone", "display_override": ["standalone", "minimal-ui"],
 "orientation": "any", "background_color": "#ffffff", "theme_color": "#0c3808", "categories": ["education", "books", "lifestyle"],
 "icons": ICONS,
 "shortcuts": [{"name": n, "short_name": sn, "url": u, "icons": [ICONS[0]]} for n, sn, u in SC]},
 ensure_ascii=False, indent=2) + "\n")

# ---- Blogger CTA: one script on www.ilmualam.com adds a "read & listen" box to each surah article ----
cta_map = {urlparse(URLS[n]).path: [n, S[n][1], S[n][0], AYAT[n], LK.SLUG[n]] for n in URLS}
cta = open(f"{SCR}/surah-cta.js", encoding="utf8").read().replace("{{MAP}}", json.dumps(cta_map, ensure_ascii=False, separators=(",", ":"))).replace("{{SITE}}", SITE)
# pure ASCII (\uXXXX escapes) so the script renders right whatever charset the Blogger theme or CDN declares
cta = "".join(c if ord(c) < 128 else "".join(f"\\u{int.from_bytes(b[i:i + 2], 'big'):04x}" for b in [c.encode("utf-16-be")] for i in range(0, len(b), 2)) for c in cta)
open(f"{REPO}/assets/js/surah-cta.js", "w", encoding="ascii", newline="\n").write(cta)

# service worker: version = hash of everything it precaches, so any deploy busts the old cache.
# The 60 masjid zone pages are left out of the precache (they are cached when visited) so installing stays light.
PAGE_PATHS = [p["path"] for p in PAGES if not p.get("nocache")]
ASSETS = ["assets/js/quran-home.js", "assets/js/alat.js", "assets/data/cari.json", "assets/fonts/amiri-arabic-400-normal.woff2", "manifest.webmanifest",
          "favicon.ico", "assets/icons/logo-64.webp", "assets/icons/favicon-96.png", "assets/icons/icon-192.png", "assets/icons/icon-512.png"]
PRE = ["./"] + PAGE_PATHS + ASSETS
h = hashlib.sha256()
for k in sorted(OUTPUTS):
    h.update(OUTPUTS[k].encode())
for f in ASSETS:
    h.update(open(f"{REPO}/{f}", "rb").read())
sw = open(f"{SCR}/sw.js", encoding="utf8").read().replace("{{VER}}", h.hexdigest()[:10]).replace("{{PRE}}", json.dumps(PRE))
open(f"{REPO}/sw.js", "w", encoding="utf8", newline="\n").write(sw)
print("feeds", FEEDS)
print("sitemaps", SITEMAPS, "| lastmod changed on", len(LASTMOD.bumped), "page(s)", *LASTMOD.bumped[:12])
print("OK", len(PAGE), "bytes; pages", len(PAGES) + 1, "; total ayat", sum(AYAT.values()), "| ads", "ON" if ADS_ON else "off", "| surah without article link:", MISSING or "none")
