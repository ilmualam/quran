"""Page: /nuzul-al-quran/ (Nuzul Al-Quran: date of 17 Ramadan this season, the event, the first revelation, why 17 Ramadan,
gradual revelation, what to do, greetings). Keywords (Malaysia, Dec 2026): nuzul al quran 3,600/mo SD 18; nuzul al quran 2026 2,400;
salam nuzul al quran 880; maksud / peristiwa / tarikh nuzul al quran. Not on www.ilmualam.com.

Dates follow the Ramadan season in tools/ramadan.py (JAKIM's Hijri column once synced, else the expected start), so the page
moves to next year's Ramadan by itself once this one ends. No Arabic is typed here: Quranic text comes from data-surah/."""
import datetime as dt
import ramadan as R
from pages import e, faq_html, hero, side, meta_line, table, tool_cards, SITE
from pages2 import card, quran_block, qref

PUB = "2026-12-15"
PATH = "nuzul-al-quran/"
HARI = ["Isnin", "Selasa", "Rabu", "Khamis", "Jumaat", "Sabtu", "Ahad"]
BULAN = ["Januari", "Februari", "Mac", "April", "Mei", "Jun", "Julai", "Ogos", "September", "Oktober", "November", "Disember"]
WWW = "https://www.ilmualam.com/"
LQ = WWW + "2025/12/surah-al-qadr-rumi.html"  # switch to the doa-lailatul-qadar post once it is published (404 on 22 Dec 2026)


def ms(d):
    return f"{HARI[d.weekday()]}, {d.day} {BULAN[d.month - 1]} {d.year}"


def qcard(id_, title, refs, note=""):
    ar, ru, mn = quran_block(refs)
    s, a = refs[0]
    src = qref(s, a) + (f"–{refs[-1][1]}" if len(refs) > 1 else "")
    return card(id_, title, ar, ru, mn, src, extra=note)


def build_pages21(ctx):
    share, ad = ctx["share"], ctx["ad"]
    day = dt.date.fromisoformat(ctx.get("SOLAT_DAY") or ctx["TODAY"])
    s = R.season(day)
    hy, start, n = s["y"], s["start"], s["n"]
    d17 = start + dt.timedelta(16)
    eve = d17 - dt.timedelta(1)
    raya = start + dt.timedelta(n)
    y = d17.year
    src = "takwim rasmi JAKIM" if s["official"] else "jangkaan takwim (imkanur rukyah)"
    url = SITE + PATH

    dates = table(["Peristiwa", "Hijrah", "Masihi"], [
        ["Awal Ramadan", f"1 Ramadan {hy}H", ms(start)],
        ["Malam Nuzul Al-Quran", f"Malam 17 Ramadan {hy}H", f"{ms(eve)}, selepas Maghrib"],
        ["<strong>Nuzul Al-Quran</strong>", f"<strong>17 Ramadan {hy}H</strong>", f"<strong>{ms(d17)}</strong>"],
        ["10 malam terakhir (Lailatul Qadar)", f"Malam 21–29 Ramadan {hy}H", f"Bermula {ms(start + dt.timedelta(19))}, selepas Maghrib"],
        ["Aidilfitri", f"1 Syawal {hy}H", ms(raya)]], f"Tarikh Nuzul Al-Quran {y}")

    views = table(["Pendapat", "Dalil", "Huraian"], [
        ["17 Ramadan", f'{qref(8, 41)}: “hari Al-Furqan, hari bertemunya dua pasukan”',
         "Hari Al-Furqan difahami sebagai hari Perang Badar (17 Ramadan tahun 2H). Sebahagian ulama sirah berpendapat wahyu pertama turun pada tarikh yang sama; pendapat ini menjadi asas sambutan di Malaysia."],
        ["24 Ramadan", "Hadis Wathilah bin Al-Asqa': Al-Quran diturunkan pada malam 24 Ramadan (HR Ahmad, no. 16984; dinilai hasan)",
         "Hadis ini menyebut tarikh turunnya kitab-kitab suci, termasuk Al-Quran."],
        ["Malam Lailatul Qadar", f'{qref(97, 1)} dan {qref(44, 3)}',
         "Al-Quran diturunkan pada Malam Al-Qadar, yang dicari pada malam ganjil 10 terakhir Ramadan."]], "Pendapat tentang tarikh Nuzul Al-Quran")

    sections = [
        ("tarikh", f"Tarikh Nuzul Al-Quran {y} ({hy}H)",
         f"<p>Di Malaysia, Nuzul Al-Quran disambut pada <strong>17 Ramadan</strong>. Bagi Ramadan {hy}H, 17 Ramadan jatuh pada <strong>{ms(d17)}</strong>, "
         f"dan malamnya bermula pada <strong>{ms(eve)}</strong> selepas Maghrib (malam Hijrah bermula waktu Maghrib).</p>{dates}"
         f'<p class="note">Sumber tarikh: {src}. Tarikh rasmi Ramadan diumumkan oleh Penyimpan Mohor Besar Raja-Raja selepas rukyah hilal. '
         f'Lihat juga <a href="/kalendar-hijrah/">Kalendar Hijrah</a> dan <a href="/waktu-berbuka-puasa/">waktu berbuka & imsak Ramadan</a>. '
         "Nuzul Al-Quran ialah cuti umum di beberapa negeri sahaja; semak senarai cuti umum rasmi negeri anda.</p>"),
        ("maksud", "Maksud Nuzul Al-Quran",
         "<p><strong>Nuzul</strong> bermaksud turun. Nuzul Al-Quran ialah peristiwa Al-Quran diturunkan oleh Allah kepada Nabi Muhammad SAW melalui malaikat Jibril. "
         "Al-Quran sendiri menyebut ia diturunkan pada bulan Ramadan, pada malam yang diberkati:</p>"
         + qcard("q-2-185", "Ramadan, bulan diturunkan Al-Quran", [(2, 185)])
         + qcard("q-97-1", "Diturunkan pada Malam Al-Qadar", [(97, 1)])
         + "<p>Ibnu Abbas RA menjelaskan bahawa Al-Quran diturunkan <strong>dalam dua peringkat</strong>: sekali gus dari Lauh Mahfuz ke Baitul 'Izzah di langit dunia pada "
           "Malam Al-Qadar, kemudian diturunkan secara beransur-ansur kepada Nabi SAW <em>(HR Al-Hakim dalam Al-Mustadrak dan An-Nasa'i dalam As-Sunan Al-Kubra; "
           "disahihkan oleh Al-Hakim)</em>. Ini menghimpunkan ayat-ayat tentang Ramadan, Malam Al-Qadar dan penurunan secara berperingkat.</p>"),
        ("wahyu-pertama", "Peristiwa Wahyu Pertama di Gua Hira'",
         "<p>Nabi Muhammad SAW, ketika berusia 40 tahun, sering beribadah bersendirian di Gua Hira' berhampiran Makkah. Malaikat Jibril datang dan berkata “Bacalah!”. "
         "Baginda menjawab “Aku tidak tahu membaca”, sehingga tiga kali, lalu Jibril membacakan lima ayat pertama Surah Al-'Alaq. Baginda pulang dalam keadaan gementar kepada "
         "Khadijah RA, yang menenangkan baginda <em>(HR Al-Bukhari, no. 3; Muslim, no. 160)</em>.</p>"
         + qcard("q-96-1", "Wahyu pertama: Surah Al-'Alaq ayat 1–5", [(96, a) for a in range(1, 6)],
                 note='Baca surah penuh: <a href="/surah-al-alaq/">Surah Al-\'Alaq</a>.')),
        ("kenapa-17", "Kenapa 17 Ramadan? Pendapat Ulama",
         "<p>Al-Quran menyatakan ia turun pada bulan Ramadan dan pada Malam Al-Qadar, tetapi tidak menyebut tarikh. Ulama berbeza pendapat tentang tarikh wahyu pertama:</p>"
         + views
         + "<p>Ketiga-tiga pendapat boleh dihimpunkan: penurunan sekali gus ke langit dunia berlaku pada Malam Al-Qadar, manakala tarikh wahyu pertama kepada Nabi SAW "
           "diperselisihkan. Sambutan 17 Ramadan di Malaysia ialah peringatan tahunan terhadap peristiwa ini, bukan penetapan bahawa Lailatul Qadar jatuh pada malam itu.</p>"),
        ("beransur", "Al-Quran Diturunkan Beransur-ansur Selama 23 Tahun",
         "<p>Selepas wahyu pertama, Al-Quran diturunkan sedikit demi sedikit selama kira-kira <strong>23 tahun</strong>: 13 tahun di Makkah dan 10 tahun di Madinah, "
         "mengikut peristiwa dan keperluan umat. Hikmahnya dijelaskan oleh Allah sendiri:</p>"
         + qcard("q-17-106", "Supaya dibacakan dengan perlahan-lahan", [(17, 106)])
         + qcard("q-25-32", "Untuk meneguhkan hati Nabi SAW", [(25, 32)])
         + '<p>Hasilnya ialah 114 surah dan 6,236 ayat yang kita baca hari ini. <a href="/#surah">Baca Al-Quran 114 surah</a> dengan teks Arab, rumi, terjemahan dan audio.</p>'),
        ("amalan", "Amalan Sempena Nuzul Al-Quran",
         "<ul>"
         f'<li><strong>Membaca Al-Quran.</strong> Sasarkan khatam dalam Ramadan dengan <a href="/jadual-khatam-al-quran/#hari=30">jadual khatam 30 hari</a>; '
         "kira-kira 4 muka surat selepas setiap solat fardu.</li>"
         '<li><strong>Tadabbur.</strong> Fahami maksud ayat yang dibaca; cari tema tertentu dengan <a href="/cari-ayat-al-quran/">Cari Ayat Al-Quran</a>.</li>'
         '<li><strong>Memperbaiki bacaan.</strong> Ulang kaji hukum tajwid di <a href="/belajar-tajwid/">Belajar Tajwid</a>.</li>'
         "<li><strong>Tadarus dan majlis ilmu.</strong> Jibril bertadarus Al-Quran bersama Nabi SAW setiap malam Ramadan <em>(HR Al-Bukhari, no. 6; Muslim, no. 2308)</em>.</li>"
         f'<li><strong>Bersiap untuk 10 malam terakhir.</strong> Baca dan fahami <a href="{LQ}">Surah Al-Qadr</a>, surah tentang malam Lailatul Qadar.</li>'
         "</ul>"
         "<p>Tiada solat, doa atau amalan khusus yang bersanad sahih untuk malam 17 Ramadan. Majlis sambutan, tazkirah dan tilawah ialah peringatan yang baik, "
         "dan pahalanya kembali kepada amalan umum Ramadan.</p>"),
        ("ucapan", f"Ucapan Salam Nuzul Al-Quran {y}",
         "<p>Contoh ucapan untuk dikongsi kepada keluarga dan rakan:</p><ul>"
         f"<li>Salam Nuzul Al-Quran {hy}H. Semoga Al-Quran menjadi cahaya dalam hidup kita, dibaca, difahami dan diamalkan.</li>"
         "<li>Selamat menyambut Nuzul Al-Quran. Jadikan Ramadan ini permulaan untuk lebih dekat dengan kalam Allah.</li>"
         "<li>Salam Nuzul Al-Quran. Satu ayat sehari yang difahami lebih bermakna daripada banyak muka surat yang dibaca tanpa faham.</li>"
         "<li>Sempena Nuzul Al-Quran, mari bertadarus dan sasarkan khatam sebelum Aidilfitri.</li>"
         "</ul>"),
    ]
    faq = [
        (f"Bilakah Nuzul Al-Quran {y}?", f"17 Ramadan {hy}H, iaitu {ms(d17)}. Malamnya bermula {ms(eve)} selepas Maghrib ({src})."),
        ("Apakah maksud Nuzul Al-Quran?", "Nuzul bermaksud turun. Nuzul Al-Quran ialah peristiwa Al-Quran diturunkan kepada Nabi Muhammad SAW melalui malaikat Jibril, bermula di Gua Hira' pada bulan Ramadan."),
        ("Apakah wahyu pertama?", "Surah Al-'Alaq ayat 1 hingga 5, bermula dengan “Iqra'” (Bacalah), diturunkan di Gua Hira' (HR Al-Bukhari, no. 3; Muslim, no. 160)."),
        ("Kenapa Nuzul Al-Quran disambut pada 17 Ramadan?", "Berdasarkan pendapat sebahagian ulama sirah yang mengaitkan Al-Anfal 8:41 (hari Al-Furqan, hari Perang Badar 17 Ramadan) dengan tarikh wahyu pertama. Pendapat lain menyebut 24 Ramadan dan Malam Al-Qadar."),
        ("Berapa lama Al-Quran diturunkan?", "Kira-kira 23 tahun: 13 tahun di Makkah dan 10 tahun di Madinah, secara beransur-ansur mengikut peristiwa."),
        ("Adakah amalan khusus malam Nuzul Al-Quran?", "Tiada amalan khusus yang bersanad sahih. Amalan yang dianjurkan ialah amalan umum Ramadan: membaca dan mentadabbur Al-Quran, tadarus, solat malam dan doa."),
    ]
    toc = [(sid, h) for sid, h, _ in sections] + [("faq", "Soalan lazim")]
    crumbs = [("Kalendar Hijrah", "kalendar-hijrah/"), ("Nuzul Al-Quran", None)]
    secs = []
    for i, (sid, h, html) in enumerate(sections):
        secs.append(f'<section class="dsec" id="{sid}" aria-labelledby="h-{sid}"><h2 id="h-{sid}">{e(h)}</h2>{html}</section>')
        if i == 0:
            secs.append(ad(0))
    box = (f"Nuzul Al-Quran {y} jatuh pada <strong>17 Ramadan {hy}H, {ms(d17)}</strong>; malamnya bermula {ms(eve)} selepas Maghrib. "
           "Ia memperingati peristiwa Al-Quran mula diturunkan kepada Nabi Muhammad SAW di Gua Hira', dengan wahyu pertama Surah Al-'Alaq ayat 1–5.")
    body = hero(f"Nuzul Al-Quran {y} ({hy}H)", "Tarikh 17 Ramadan, peristiwa wahyu pertama di Gua Hira', kenapa 17 Ramadan, dan amalan yang dianjurkan.", crumbs)
    body += f'''<div class="wrap mn"><div class="ct">
<section aria-labelledby="h-jwp">
<div class="prose">
<h2 id="h-jwp" class="sr">Ringkasan</h2>
<div class="box"><p><strong>Jawapan ringkas:</strong> {box}</p></div>
{meta_line(ctx["TODAY"], ctx["TODAYMS"])}
{share(url, f"Nuzul Al-Quran {y}:")}
</div>
</section>
{"".join(secs)}
<section id="faq" aria-labelledby="h-faq">
<h2 id="h-faq">Soalan Lazim</h2>
{faq_html(faq)}
</section>
{ad(1)}
<section aria-labelledby="h-rel"><h2 id="h-rel">Alat Lain</h2>{tool_cards(None)}</section>
</div>
{side(toc, None)}
</div>'''
    title = f"Nuzul Al-Quran {y} ({hy}H): Tarikh 17 Ramadan, Peristiwa & Amalan"
    desc = (f"Nuzul Al-Quran {y} jatuh pada 17 Ramadan {hy}H ({d17.day} {BULAN[d17.month - 1]} {y}). Peristiwa wahyu pertama, "
            "kenapa 17 Ramadan, dalil dan amalan yang dianjurkan.")
    return [dict(path=PATH, kind="tool", data=False, arabic=True, published=PUB, modified=ctx.get("SOLAT_DAY") or ctx["TODAY"], nocache=True,
                 title=title, ogtitle=f"Nuzul Al-Quran {y}", desc=desc, crumbs=crumbs, body=body, faq=faq,
                 about=["Nuzul Al-Quran", "Wahyu pertama", f"Ramadan {hy}H"], ogcard=(f"Nuzul Al-Quran {y}", f"17 Ramadan {hy}H · {ms(d17)}"),
                 llms=f"Nuzul Al-Quran {y}: 17 Ramadan {hy}H = {ms(d17)} ({src}); maksud, wahyu pertama (Al-'Alaq 1-5, HR Al-Bukhari 3), "
                      "pendapat 17/24 Ramadan/Lailatul Qadar, penurunan beransur-ansur 23 tahun, amalan dan ucapan.")]
