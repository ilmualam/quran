"""Page: /belajar/, the parent hub of /belajar-mengaji/, /belajar-iqra/, /belajar-tajwid/ and /belajar-solat/, plus the
"Langkah N daripada 4" bar (step_nav) that those pages show.

Progress is read by assets/js/belajar.js from what the tools already save (ilmq:mengaji, ilmq:iqra) and, for tajwid and
solat, from a "Tanda selesai" button on the hub (ilmq:belajar). The HTML ships at 0% and complete, so nothing shifts."""
import ibadah2 as I2
from pages import e, faq_html, hero, side, meta_line, table, tool_cards, SITE

PUB = "2026-12-30"
PATH = "belajar/"
# key, path, icon, name, short description, badge, units counted by the progress bar
STEPS = [
    ("mengaji", "belajar-mengaji/", "🔤", "Belajar Mengaji", "Kenal 29 huruf hijaiyah, makhraj dan baris.", "29 Huruf", len(I2.MILESTONES)),
    ("iqra", "belajar-iqra/", "📗", "Belajar Iqra' 1–6", "Baca huruf bersambung hingga ayat Al-Quran.", "6 Tahap", 6),
    ("tajwid", "belajar-tajwid/", "📘", "Belajar Tajwid", "Nun mati, mim mati, qalqalah dan mad.", "Kuiz", 1),
    ("solat", "belajar-solat/", "🧎", "Belajar Solat", "Langkah, bacaan dan rukun solat fardu.", "5 Waktu", 1),
]


def step_nav(path):
    """Previous / next step for one of the four pages, plus the way back to the hub."""
    i = next(k for k, s in enumerate(STEPS) if s[1] == path)
    prev = STEPS[i - 1] if i else None
    nxt = STEPS[i + 1] if i + 1 < len(STEPS) else None
    a = f'<a href="/{prev[1]}"><small>‹ Langkah {i}</small>{prev[2]} {e(prev[3])}</a>' if prev else f'<a href="/{PATH}"><small>‹ Mula</small>🎓 Pusat Belajar</a>'
    b = (f'<a class="nx" href="/{nxt[1]}"><small>Langkah {i + 2} ›</small>{nxt[2]} {e(nxt[3])}</a>' if nxt else
         '<a class="nx" href="/jadual-khatam-al-quran/"><small>Seterusnya ›</small>📅 Jadual Khatam</a>')
    return (f'<nav class="stp" aria-label="Laluan belajar"><p>Langkah {i + 1} daripada {len(STEPS)} dalam <a href="/{PATH}">Pusat Belajar</a></p>'
            f'<div>{a}{b}</div></nav>')


def build_pages23(ctx):
    T, TMS = ctx["TODAY"], ctx["TODAYMS"]
    share, ad = ctx["share"], ctx["ad"]
    cards = ""
    for i, (k, p, ic, n, d, b, units) in enumerate(STEPS, 1):
        done = (f'<button class="btn2" type="button" data-done="{k}" aria-pressed="false">Tanda selesai</button>' if units == 1 else "")
        cards += (f'<li data-step="{k}" data-max="{units}"><a href="/{p}"><span class="ti" aria-hidden="true">{ic}</span>'
                  f'<span class="tn">{i}. {e(n)} <span class="tc">{e(b)}</span></span><span class="td">{e(d)}</span></a>'
                  f'<div class="blp"><progress max="{units}" value="0" aria-label="Kemajuan {e(n)}"></progress><span class="blt">Belum bermula</span>{done}</div></li>')
    faq = [
        ("Dari mana saya patut mula belajar mengaji?",
         "Jika belum mengenal huruf, mula dengan Belajar Mengaji (29 huruf hijaiyah). Jika sudah kenal huruf tetapi belum lancar menyambung bacaan, mula di Iqra'. Jika sudah boleh membaca Al-Quran, terus ke Tajwid."),
        ("Perlukah habis satu langkah sebelum langkah seterusnya?",
         "Untuk mengaji, Iqra' dan tajwid, ya: setiap langkah bergantung pada yang sebelumnya. Belajar solat boleh dibuat serentak bila-bila masa, kerana solat fardu wajib walaupun bacaan belum lancar."),
        ("Adakah kemajuan saya disimpan?",
         "Ya, dalam pelayar pada peranti ini sahaja, tanpa akaun. Kemajuan akan hilang jika anda mengosongkan data pelayar atau bertukar peranti."),
        ("Bolehkah belajar sepenuhnya secara online tanpa guru?",
         "Alat ini membantu mengenal huruf, hukum dan urutan, tetapi sebutan makhraj perlu didengar dan dibetulkan oleh guru. Bertalaqqilah dengan guru sekurang-kurangnya seminggu sekali."),
    ]
    where = [["Belum kenal huruf hijaiyah", '<a href="/belajar-mengaji/">Langkah 1: Belajar Mengaji</a>'],
             ["Kenal huruf, belum lancar menyambung", '<a href="/belajar-iqra/">Langkah 2: Iqra\' 1–6</a>'],
             ["Boleh membaca, belum tahu hukum", '<a href="/belajar-tajwid/">Langkah 3: Belajar Tajwid</a>'],
             ["Mahu memperbaiki solat", '<a href="/belajar-solat/">Langkah 4: Belajar Solat</a>'],
             ["Sudah lancar bertajwid", '<a href="/jadual-khatam-al-quran/">Jadual khatam</a> atau <a href="/jadual-hafazan-al-quran/">jadual hafazan</a>']]
    more = [("/surah-al-fatihah/", "Surah Al-Fatihah: Arab & Rumi"), ("/juz-30/", "Juz 30 (Juz 'Amma)"), ("/solat-sunat/", "Panduan solat sunat"),
            ("/solat-jamak-qasar/", "Solat jamak & qasar"), ("/tahlil-ringkas/", "Tahlil ringkas"), ("/doa-harian/", "Himpunan doa harian")]
    body = hero("Pusat Belajar: Mengaji, Iqra', Tajwid & Solat",
                "Laluan empat langkah daripada mengenal huruf hijaiyah hingga membaca dengan tajwid dan solat dengan betul. Percuma dan tanpa akaun.",
                [("Belajar", None)])
    body += f'''<div class="wrap mn"><div class="ct">
<section id="laluan" aria-labelledby="h-laluan">
<h2 id="h-laluan">Laluan Belajar 4 Langkah</h2>
<ol class="tcards big blg" id="blg">{cards}</ol>
<p class="note" id="bln">Kemajuan disimpan dalam pelayar ini sahaja.</p>
</section>

<section aria-labelledby="h-jwp">
<div class="prose">
<h2 id="h-jwp" class="sr">Ringkasan</h2>
<div class="box"><p><strong>Jawapan ringkas:</strong> Urutan belajar membaca Al-Quran ialah <strong>(1) huruf hijaiyah dan makhraj</strong>, <strong>(2) Iqra' 1 hingga 6</strong>, kemudian <strong>(3) tajwid</strong>. <strong>Belajar solat</strong> boleh dibuat serentak. Latih 15–30 minit setiap hari dan perdengarkan bacaan kepada guru.</p></div>
{meta_line(T, TMS)}
{share(SITE + PATH, "Belajar mengaji, Iqra', tajwid & solat langkah demi langkah:")}
</div>
</section>

<section id="mula" aria-labelledby="h-mula">
<h2 id="h-mula">Di Mana Saya Patut Mula?</h2>
{table(["Tahap anda sekarang", "Mula di sini"], where, "Panduan memilih langkah permulaan")}
</section>
{ad(0)}
<section id="lanjut" aria-labelledby="h-lanjut">
<h2 id="h-lanjut">Latihan dan Panduan Lanjut</h2>
<ul class="rel sts">{"".join(f'<li><a href="{u}">{e(t)}</a></li>' for u, t in more)}</ul>
</section>

<section id="faq" aria-labelledby="h-faq">
<h2 id="h-faq">Soalan Lazim</h2>
{faq_html(faq)}
</section>
{ad(1)}
<section aria-labelledby="h-rel"><h2 id="h-rel">Alat Lain</h2>{tool_cards(PATH)}</section>
</div>
{side([("laluan", "Laluan 4 langkah"), ("mula", "Di mana patut mula"), ("lanjut", "Latihan lanjut"), ("faq", "Soalan lazim")], PATH)}
</div>'''
    return [dict(path=PATH, kind="hub", schema="CollectionPage", data=False, arabic=False, published=PUB, og="belajar", scripts=["/assets/js/belajar.js"],
                 title="Belajar Mengaji, Iqra', Tajwid & Solat Online (Percuma)", ogtitle="Pusat Belajar: Mengaji, Iqra', Tajwid & Solat",
                 desc="Belajar mengaji dari asas dalam 4 langkah: huruf hijaiyah, Iqra' 1–6, tajwid dan cara solat, dengan latihan, kuiz dan penjejak kemajuan. Tanpa akaun.",
                 crumbs=[("Belajar", None)], body=body, faq=faq, about=["Belajar mengaji", "Iqra'", "Tajwid", "Solat"],
                 itemlist=dict(name="Laluan belajar 4 langkah", items=[{"@type": "ListItem", "position": i, "name": s[3], "url": SITE + s[1]} for i, s in enumerate(STEPS, 1)]),
                 llms="Pusat belajar: laluan 4 langkah (huruf hijaiyah dan makhraj, Iqra' 1–6, tajwid, solat), panduan memilih tahap permulaan dan penjejak kemajuan.")]
