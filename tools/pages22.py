"""Pages: /waktu-imsak/ (all zones) and /waktu-imsak/<state>/ (15). Imsak/sahur intent, separate from berbuka.
Keywords (Malaysia, Ubersuggest Dec 2026): imsak 9,900/mo SD 13; imsak selangor 6,600; imsak kl 5,400; waktu imsak selangor 4,400;
imsak hari ini 3,600; waktu imsak johor 3,600; imsak penang 2,900; maksud imsak 880; imsak boleh makan atau tidak 210;
waktu habis sahur imsak atau subuh 140. The state berbuka pages point their canonical to the www.ilmualam.com posts, so these
are the Quran site's indexed state pages for the Ramadan timetable. Times come from tools/ramadan.py (JAKIM when synced)."""
import datetime as dt
import ramadan as R
import solat as SL
import plans as P
from pages import e, faq_html, hero, side, meta_line, table, tool_cards, SITE
from pages2 import card, quran_block, qref
from pages3 import areas
from pages4 import ramadan_tool

PUB = "2026-12-21"
HUB = "waktu-imsak/"


def sahur_secs(s):
    """Shared imsak/sahur explainer: meaning, eating after imsak, the end of sahur, sunnah of sahur."""
    ar, ru, mn = quran_block([(2, 187)])
    ayat = card("ayat-sahur", "Batas makan sahur", ar, ru, mn, qref(2, 187),
                extra="Ayat ini menetapkan bahawa makan dan minum dibenarkan sehingga terbit fajar sadiq, iaitu masuk waktu Subuh.")
    return [
        ("maksud", "Maksud Imsak", f'''<p><strong>Imsak</strong> (Arab: <em>imsāk</em>, “menahan diri”) dalam jadual JAKIM ialah waktu <strong>10 minit sebelum Subuh</strong>.
Ia tanda berjaga-jaga supaya kita sempat berhenti makan, berkumur dan bersedia sebelum fajar. Imsak <strong>bukan</strong> waktu mula puasa: puasa bermula
apabila masuk waktu Subuh (terbit fajar sadiq).</p>{ayat}'''),
        ("boleh-makan", "Bolehkah Makan Selepas Imsak?", '''<p><strong>Boleh.</strong> Makan atau minum selepas imsak tetapi sebelum masuk Subuh <strong>tidak membatalkan puasa</strong>,
kerana batasnya ialah terbit fajar (Al-Baqarah 2:187). Rasulullah ﷺ bersabda tentang azan Bilal sebelum fajar: “Makan dan minumlah sehingga Ibnu Ummi Maktum
melaungkan azan” (HR Al-Bukhari no. 1918, Muslim no. 1092), kerana azan kedua itulah tanda masuk Subuh.</p>
<p>Namun, lebih baik berhenti pada waktu imsak kerana jam, jadual dan azan boleh berbeza beberapa minit. Jika ragu-ragu sama ada fajar sudah terbit, berhenti makan.
Sesiapa yang makan <em>selepas</em> masuk Subuh, puasanya batal dan perlu diganti (qada).</p>'''),
        ("tempoh", "Jarak Sahur dan Subuh: 50 Ayat", '''<p>Zaid bin Thabit r.a. berkata: “Kami bersahur bersama Rasulullah ﷺ, kemudian baginda bangun untuk solat.” Ditanya berapa jaraknya,
beliau menjawab: “Kira-kira (bacaan) 50 ayat” (HR Al-Bukhari no. 1921, Muslim no. 1097). Bacaan 50 ayat sederhana mengambil kira-kira 10–15 minit,
selari dengan jarak imsak ke Subuh dalam jadual JAKIM.</p>'''),
        ("sunnah", "Sunnah Bersahur", '''<ul>
<li><strong>Bersahur walaupun sedikit</strong>: “Bersahurlah kamu, kerana pada sahur itu ada keberkatan” (HR Al-Bukhari no. 1923, Muslim no. 1095). Seteguk air pun memadai.</li>
<li><strong>Melewatkan sahur</strong> hampir ke waktu imsak, berdasarkan hadis Zaid bin Thabit di atas.</li>
<li><strong>Berniat</strong> puasa pada malam hari (sebelum Subuh) bagi puasa wajib Ramadan.</li>
<li><strong>Beristighfar dan berdoa</strong> pada waktu sahur, waktu Allah memuji “orang yang memohon ampun pada waktu sahur” (Ali ʿImran 3:17).</li>
</ul>'''),
    ]


def build_pages22(ctx):
    share, ad = ctx["share"], ctx["ad"]
    T, TMS = ctx["TODAY"], ctx["TODAYMS"]
    day = dt.date.fromisoformat(ctx.get("SOLAT_DAY") or T)
    s = R.season(day)
    y, yr, n = s["y"], s["start"].year, s["n"]
    AREA = areas()
    datenote = ("Tarikh mengikut takwim JAKIM; tarikh rasmi tetap tertakluk kepada pengisytiharan Penyimpan Mohor Besar Raja-Raja."
                if s["official"] else
                "Tarikh jangkaan (imkanur rukyah MABIMS); tarikh rasmi diumumkan selepas rukyah hilal pada petang 29 Syaaban.")
    mula = "bermula" if s["official"] else "dijangka bermula"
    explain = sahur_secs(s)
    pages = []

    def secs_html(items):
        return "".join(f'<section class="prose" id="{i}" aria-labelledby="h-{i}"><h2 id="h-{i}">{h}</h2>{b}</section>' for i, h, b in items)

    def base_faq(where, im):
        return [
            ("Apakah maksud imsak?", "Imsak ialah waktu 10 minit sebelum Subuh dalam jadual JAKIM, sebagai tanda berjaga-jaga untuk berhenti makan sahur. Puasa sebenarnya bermula apabila masuk waktu Subuh."),
            ("Bolehkah makan selepas waktu imsak?", "Boleh. Makan atau minum selepas imsak tetapi sebelum masuk Subuh tidak membatalkan puasa (Al-Baqarah 2:187). Namun lebih selamat berhenti pada waktu imsak."),
            ("Sahur habis pada waktu imsak atau Subuh?", "Batas sebenar sahur ialah masuk waktu Subuh (terbit fajar sadiq). Imsak hanya peringatan 10 minit lebih awal."),
            (f"Pukul berapa imsak di {where} pada Ramadan {yr}?", f"Waktu imsak di {where} antara {SL.hm(min(im))} dan {SL.hm(max(im))} sepanjang Ramadan {y}H. Pada 1 Ramadan ({P.dlong(s['start'])}) imsak pukul {SL.hm(im[0])}."),
        ]

    # ======== hub ========
    caps = []
    for slug, name, cap, capz in SL.STATES:
        rows, _ = R.timetable(capz, s)
        caps.append((slug, name, cap, capz, rows))
    kl = next(c for c in caps if c[3] == "WLY01")[4]
    klim = [r[2][0] for r in kl]
    early = min(caps, key=lambda c: c[4][0][2][0])
    late = max(caps, key=lambda c: c[4][0][2][0])
    tool, data, _ = ramadan_tool(SL.ZONES, "WLY01", AREA, s, day, "puasa-zon", cd="imsak")
    st_rows = [[f'<a href="/{HUB}{slug}/">{e(name)}</a>', f"{e(cap)} ({capz})", f"<strong>{SL.hm(r[0][2][0])}</strong>", SL.hm(r[0][2][1]),
                f"<strong>{SL.hm(r[-1][2][0])}</strong>", SL.hm(r[-1][2][1])] for slug, name, cap, capz, r in caps]
    st_tab = table(["Negeri", "Bandar (zon)", "Imsak 1 Ramadan", "Subuh 1 Ramadan", f"Imsak {n} Ramadan", f"Subuh {n} Ramadan"], st_rows,
                   f"Waktu imsak setiap negeri Ramadan {yr}")
    answer = (f"Waktu imsak ialah <strong>10 minit sebelum Subuh</strong>. Pada 1 Ramadan {y}H ({P.dlong(s['start'])}), imsak di Kuala Lumpur pukul "
              f"<strong>{SL.hm(klim[0])}</strong>; paling awal di {e(early[2])} ({SL.hm(early[4][0][2][0])}) dan paling lewat di {e(late[2])} "
              f"({SL.hm(late[4][0][2][0])}). Makan selepas imsak tetapi sebelum Subuh tidak membatalkan puasa.")
    faq = base_faq("Kuala Lumpur", klim) + [
        ("Kenapa waktu imsak berbeza antara negeri?", f"Waktu Subuh bergantung pada kedudukan zon. Pada 1 Ramadan {y}H, imsak di {early[2]} {SL.hm(early[4][0][2][0])} manakala di {late[2]} {SL.hm(late[4][0][2][0])}, beza {late[4][0][2][0] - early[4][0][2][0]} minit."),
    ]
    toc = [("kira", "Jadual imsak ikut zon"), ("negeri", "Imsak setiap negeri")] + [(i, h) for i, h, _ in explain] + [("faq", "Soalan lazim")]
    body = hero(f"Waktu Imsak {yr} (Ramadan {y}H) Malaysia",
                f"Waktu imsak dan Subuh hari ini serta jadual sahur 30 hari bagi semua {len(SL.ZONES)} zon JAKIM, dengan kiraan detik ke imsak dan alarm sahur.",
                [("Waktu Berbuka Puasa", "waktu-berbuka-puasa/"), ("Waktu Imsak", None)])
    body += f'''<div class="wrap mn"><div class="ct">
{tool}
<section aria-labelledby="h-jwp"><div class="prose">
<h2 id="h-jwp" class="sr">Ringkasan</h2>
<div class="box"><p><strong>Jawapan ringkas:</strong> {answer}</p></div>
{meta_line(T, TMS)}
{share(SITE + HUB, f"Waktu imsak Ramadan {yr}:")}
<p class="note">{datenote}</p>
</div></section>
<section id="negeri" aria-labelledby="h-negeri">
<h2 id="h-negeri">Waktu Imsak Setiap Negeri, Ramadan {yr}</h2>
<p class="note">Zon ibu negeri. Klik nama negeri untuk semua zon dan jadual 30 hari.</p>
{st_tab}
</section>
{ad(0)}
{secs_html(explain)}
<section id="faq" aria-labelledby="h-faq"><h2 id="h-faq">Soalan Lazim: Waktu Imsak</h2>{faq_html(faq)}</section>
{ad(1)}
<p class="note">Waktu berbuka, niat puasa dan Lailatul Qadar: <a href="/waktu-berbuka-puasa/">Waktu Berbuka Puasa {yr}</a> · <a href="/nuzul-al-quran/">Nuzul Al-Quran</a> · <a href="/solat-sunat/solat-tarawih/">Solat Tarawih</a>.</p>
<section aria-labelledby="h-rel"><h2 id="h-rel">Alat Lain</h2>{tool_cards(None)}</section>
</div>
{side(toc, None)}
</div>'''
    pages.append(dict(path=HUB, kind="tool", data=False, arabic=True, published=PUB, modified=day.isoformat(), nocache=True,
                      extra_data=f'<script type="application/json" id="rd">{data}</script>',
                      title=f"Waktu Imsak {yr} Hari Ini: Jadual Imsak Ramadan Semua Zon",
                      ogtitle=f"Waktu Imsak Ramadan {yr}",
                      desc=f"Waktu imsak hari ini dan jadual imsak Ramadan {y}H/{yr} semua zon JAKIM: kiraan detik, alarm sahur, maksud imsak dan hukum makan selepas imsak.",
                      crumbs=[("Waktu Berbuka Puasa", "waktu-berbuka-puasa/"), ("Waktu Imsak", None)], body=body, faq=faq,
                      app=dict(name=f"Jadual Imsak Ramadan {y}H", features=[f"Semua {len(SL.ZONES)} zon JAKIM", "Imsak dan Subuh 30 hari", "Kiraan detik ke imsak", "Alarm sahur (.ics)"]),
                      about=["Imsak", "Sahur", f"Ramadan {yr}"], ogcard=(f"Waktu Imsak {yr}", f"Ramadan {y}H · semua zon JAKIM"),
                      llms=f"Waktu imsak Ramadan {y}H ({yr}) semua zon JAKIM. Imsak = Subuh − 10 minit. 1 Ramadan {P.dlong(s['start'])}: imsak KL {SL.hm(klim[0])}. "
                           "Makan selepas imsak sebelum Subuh tidak membatalkan puasa (Al-Baqarah 2:187; HR Al-Bukhari 1918, Muslim 1092)."))

    # ======== per state ========
    for slug, name, cap, capz, crow in caps:
        sz = [z for z in SL.ZONES if z[1] == slug]
        many = len(sz) > 1
        tool, data, rows = ramadan_tool(sz, capz, AREA, s, day, "puasa-" + slug, name, cd="imsak")
        im = [r[2][0] for r in rows]
        allz = {z[0]: R.timetable(z[0], s)[0] for z in sz}
        zt = table(["Zon & kawasan", "Imsak 1 Ramadan", "Subuh 1 Ramadan", f"Imsak {n} Ramadan", f"Subuh {n} Ramadan"],
                   [[f"<strong>{z[0]}</strong> {e(AREA[z[0]])}", f"<strong>{SL.hm(allz[z[0]][0][2][0])}</strong>", SL.hm(allz[z[0]][0][2][1]),
                     f"<strong>{SL.hm(allz[z[0]][-1][2][0])}</strong>", SL.hm(allz[z[0]][-1][2][1])] for z in sz],
                   f"Waktu imsak setiap zon {name}")
        url = f"{HUB}{slug}/"
        answer = (f"Di {e(cap)} (zon {capz}), imsak pada 1 Ramadan {y}H ({P.dlong(s['start'])}) pukul <strong>{SL.hm(im[0])}</strong> dan Subuh "
                  f"{SL.hm(rows[0][2][1])}. Sepanjang Ramadan, imsak antara {SL.hm(min(im))} dan {SL.hm(max(im))}."
                  + (f" {e(name)} mempunyai {len(sz)} zon; pilih zon anda di atas." if many else ""))
        faq = base_faq(cap, im)
        if many:
            f1 = sorted((allz[z[0]][0][2][0], z[0]) for z in sz)
            faq.append((f"Berapa zon waktu imsak di {name}?",
                        f"{name} mempunyai {len(sz)} zon JAKIM. Pada 1 Ramadan, imsak paling awal {SL.hm(f1[0][0])} (zon {f1[0][1]}) dan paling lewat {SL.hm(f1[-1][0])} (zon {f1[-1][1]})."))
        title = f"Waktu Imsak {name} {yr}: Jadual Imsak Ramadan & Sahur"
        if len(title) > 70:
            title = f"Waktu Imsak {name} {yr} (Ramadan {y}H)"
        desc = f"Waktu imsak {name} hari ini dan jadual imsak Ramadan {yr} bagi {len(sz)} zon JAKIM: kiraan detik ke imsak, alarm sahur dan hukum makan selepas imsak."
        if len(desc) > 160:
            desc = f"Waktu imsak {name} hari ini dan jadual imsak Ramadan {yr} ({len(sz)} zon JAKIM), dengan kiraan detik dan alarm sahur."
        toc = [("kira", "Jadual imsak"), ("zon", "Semua zon" if many else "Zon")] + [(i, h) for i, h, _ in explain[:2]] + [("faq", "Soalan lazim"), ("negeri", "Negeri lain")]
        body = hero(f"Waktu Imsak {e(name)} {yr}",
                    f"Waktu imsak dan Subuh Ramadan {y}H bagi {'semua ' + str(len(sz)) + ' zon' if many else 'zon ' + capz} di {e(name)}, dengan kiraan detik ke imsak dan alarm sahur.",
                    [("Waktu Berbuka Puasa", "waktu-berbuka-puasa/"), ("Waktu Imsak", HUB), (name, None)])
        body += f'''<div class="wrap mn"><div class="ct">
{tool}
<section aria-labelledby="h-jwp"><div class="prose">
<h2 id="h-jwp" class="sr">Ringkasan</h2>
<div class="box"><p><strong>Jawapan ringkas:</strong> {answer}</p></div>
{meta_line(T, TMS)}
{share(SITE + url, f"Waktu imsak {name} Ramadan {yr}:")}
<p class="note">{datenote}</p>
</div></section>
<section id="zon" aria-labelledby="h-zon">
<h2 id="h-zon">{"Waktu Imsak Semua Zon " + e(name) if many else "Zon " + capz + ": Imsak & Subuh"}</h2>
{zt}
</section>
{ad(0)}
{secs_html(explain[:2])}
<p class="note">Jarak sahur dan Subuh serta sunnah bersahur: <a href="/{HUB}#sunnah">panduan imsak penuh</a>. Waktu berbuka {e(name)}: <a href="/waktu-berbuka-puasa/{slug}/">Waktu Berbuka Puasa {e(name)}</a>.</p>
<section id="faq" aria-labelledby="h-faq"><h2 id="h-faq">Soalan Lazim: Imsak di {e(name)}</h2>{faq_html(faq)}</section>
<section id="negeri" aria-labelledby="h-negeri">
<h2 id="h-negeri">Waktu Imsak Negeri Lain</h2>
<ul class="rel sts">{"".join(f'<li><a href="/{HUB}{s2}/">Imsak {e(n2)}</a></li>' for s2, n2, _, _ in SL.STATES if s2 != slug)}</ul>
</section>
{ad(1)}
<section aria-labelledby="h-rel"><h2 id="h-rel">Alat Lain</h2>{tool_cards(None)}</section>
</div>
{side(toc, None)}
</div>'''
        pages.append(dict(path=url, kind="tool", data=False, arabic=True, published=PUB, modified=day.isoformat(), nocache=True,
                          extra_data=f'<script type="application/json" id="rd">{data}</script>',
                          title=title, ogtitle=f"Waktu Imsak {name} {yr}", desc=desc,
                          crumbs=[("Waktu Berbuka Puasa", "waktu-berbuka-puasa/"), ("Waktu Imsak", HUB), (name, None)], body=body, faq=faq,
                          about=["Imsak", f"Waktu imsak {name}", name], og=f"waktu-imsak-{slug}", ogcard=(f"Waktu Imsak {name}", f"Ramadan {y}H · {len(sz)} zon JAKIM"),
                          llms=f"Waktu imsak {name}, Ramadan {y}H ({yr}), {len(sz)} zon JAKIM. {cap} ({capz}): imsak {SL.hm(min(im))}–{SL.hm(max(im))}; 1 Ramadan {SL.hm(im[0])}."))
    return pages
