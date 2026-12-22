"""Batch 8: Ramadan/Syawal 1448H demand gaps, five NEW www.ilmualam.com posts and two REFRESHES of existing posts.
Keyword research (Ubersuggest, Malaysia/Malay, 22 Dec 2026, searches a month / difficulty):
  tarikh-puasa:   puasa 2027 22,200 / 10; ramadan 2027 12,100 / 12; puasa 2027 malaysia 3,600 / 10; hari ni puasa ke berapa 5,400 / 18.
  tarikh-raya:    raya 2027 27,100 / 10; hari raya 2027 14,800 / 9; raya puasa 2027 5,400 / 9; cuti raya 2027 1,000 / 17.
  nisfu-syaaban:  nisfu syaaban 4,400 / 19; malam nisfu syaaban 2,900 / 15; niat puasa nisfu syaaban 1,300 / 16 ("2026" variant 14,800).
  takbir-raya:    takbir raya 33,100 / 19; takbir raya rumi 6,600 / 21; lafaz takbir raya 1,000 / 14.
  solat-sunat-aidilfitri: 8,100 / 15; cara solat sunat aidilfitri 1,900 / 13; niat 590 / 18.
  REFRESH doa-berbuka: doa berbuka puasa 33,100 / 24; doa berbuka puasa rumi 5,400 / 13. The live post still opens with "Ramadan 2025" and calls the doa wajib.
  REFRESH qada:   niat ganti puasa ramadhan 6,600 / 18; doa ganti puasa 5,400 / 13; niat puasa ganti dan sunat isnin 4,400 / 19.
Permalinks have no year on purpose, so the same URL is updated every season. Dates come from the Hijri column of JAKIM's WLY01 timetable
(1 Syaaban 1448H = 10 Jan 2027, 1 Ramadan = 8 Feb, 1 Syawal = 10 Mac) and stay subject to the official announcement.
Publish the new posts: PYTHONPATH=tools python3 tools/blog/apply_new.py batch8 [--dry]   (or paste out/<slug>.html into Blogger's HTML view).
The same command backs up and updates the two refreshed posts in place. URLs assume publication in December 2026."""
import datetime as dt
from gen import write, Q
from cards import card as img
from batch3 import ul, ref, dc, grade, base, SAHIH, HASAN, DHAIF, NOSRC, table
import ibadah2 as I2
import ramadan as R
import solat as SL

W = "https://www.ilmualam.com/"
MOD, MODMS = "2026-12-22", "22 Disember 2026"
NEW = {"tarikh-puasa": ("Tarikh Puasa", W + "2026/12/tarikh-puasa.html"),
       "tarikh-raya": ("Tarikh Raya", W + "2026/12/tarikh-raya.html"),
       "nisfu-syaaban": ("Nisfu Syaaban", W + "2026/12/nisfu-syaaban.html"),
       "takbir-raya": ("Takbir Raya", W + "2026/12/takbir-raya.html"),
       "solat-sunat-aidilfitri": ("Solat Sunat Aidilfitri", W + "2026/12/solat-sunat-aidilfitri.html")}
WHEN = {}
TPUASA, TRAYA, NISFU, TAKBIR, SOLATRAYA = (NEW[k][1] for k in ("tarikh-puasa", "tarikh-raya", "nisfu-syaaban", "takbir-raya", "solat-sunat-aidilfitri"))
DOA_BUKA = W + "2025/12/doa-berbuka-niat-puasa.html"
QADA = W + "2025/11/cara-ganti-puasa-qada.html"
HUTANG = W + "2018/01/bagaimana-cara-membayar-hutang-puasa.html"
NIAT_RAMADAN = W + "2025/12/niat-puasa-ramadan.html"
BATAL = W + "2020/04/perkara-yang-membatalkan-puasa-ramadhan.html"
AL_QADR = W + "2025/12/surah-al-qadr-rumi.html"
KADAR_ZF = W + "2026/09/kadar-zakat-fitrah.html"
FIDYAH_KALK = W + "p/kalkulator-fidyah.html"
BERBUKA, IMSAK, NUZUL = Q + "waktu-berbuka-puasa/", Q + "waktu-imsak/", Q + "nuzul-al-quran/"
TARAWIH, KALENDAR, KHATAM = Q + "solat-sunat/solat-tarawih/", Q + "kalendar-hijrah/", Q + "jadual-khatam-al-quran/"
YASIN, ZF = Q + "surah-yasin/", Q + "zakat-fitrah/"
RD = {k[0]: k for k in I2.RAMADAN_DOA}

HARI = ["Isnin", "Selasa", "Rabu", "Khamis", "Jumaat", "Sabtu", "Ahad"]
BULAN = ["Januari", "Februari", "Mac", "April", "Mei", "Jun", "Julai", "Ogos", "September", "Oktober", "November", "Disember"]
SEASON = R.season(dt.date(2026, 12, 22))
START, N = SEASON["start"], SEASON["n"]
RAYA = START + dt.timedelta(N)
assert (START, RAYA) == (dt.date(2027, 2, 8), dt.date(2027, 3, 10)), "the prose below states these dates"
KL = R.timetable("WLY01", SEASON)[0]
RAYA_T = R.day_times("WLY01", RAYA)[0]


def ms(d, day=True):
    return (f"{HARI[d.weekday()]}, " if day else "") + f"{d.day} {BULAN[d.month - 1]} {d.year}"


def b8(**k):
    k.setdefault("modified", MOD); k.setdefault("modms", MODMS); k.setdefault("published", MOD); k.setdefault("pubms", MODMS)
    k.setdefault("crumb", ("Ramadan", W + "search/label/Ramadan"))
    return base(**k)


def countdown(P, target, label, after):
    """Countdown box: static text is right on the publishing day; the script keeps it right afterwards (Malaysian date)."""
    left = (target - dt.date.fromisoformat(MOD)).days
    html = f'<div class="{P}-box amber"><strong id="{P}-cd">⏳ {left} hari lagi ke {label}</strong><br>Dikira dari {MODMS} hingga {ms(target)} (waktu Malaysia).</div>'
    js = (f"var c=document.getElementById('{P}-cd');if(c){{var n=Math.floor((Date.now()+288e5)/864e5),t=Date.UTC({target.year},{target.month - 1},{target.day})/864e5,k=t-n;"
          f"c.textContent=k>0?'⏳ '+k+' hari lagi ke {label}':(k===0?'🌙 Hari ini {label}':'{after}');var b=c.parentNode.lastChild;if(b&&b.nodeType===3)b.textContent='Sasaran: {ms(target)} (waktu Malaysia).'}}")
    return html, js


POSTS = []

# 1 ---------------------------------------------------------------- Tarikh puasa 2027
P = "ilmx-tp"
CD, CDJS = countdown(P, START, "1 Ramadan 1448H", "🌙 Ramadan 1448H sudah bermula")
NOTE = {1: "1 Ramadan", 17: "Nuzul Al-Quran", 20: "Malam ini malam 21", 22: "Malam ini malam 23", 24: "Malam ini malam 25", 26: "Malam ini malam 27", 28: "Malam ini malam 29",
        29: "Petang ini rukyah Syawal", 30: "Puasa terakhir (jika 30 hari)"}
JADUAL = table(["Puasa ke-", "Tarikh", "Imsak (KL)", "Berbuka (KL)", "Catatan"],
               [[f'<span data-puasa="{(d - dt.date(1970, 1, 1)).days}">{i}</span>', ms(d), SL.hm(t[0]), SL.hm(t[5]), NOTE.get(i, "")] for i, d, t in KL])
HARIJS = (f"var n2=Math.floor((Date.now()+288e5)/864e5),h=w.querySelector('[data-puasa=\"'+n2+'\"]'),o=document.getElementById('{P}-ke');"
          f"if(h&&o){{o.textContent='Hari ini puasa ke-'+h.textContent;var r=h.closest('tr');if(r)r.style.background='#fff4c2'}}")
POSTS.append(("tarikh-puasa", b8(
    ns=P, url=TPUASA, js=CDJS + HARIJS,
    title="Puasa 2027: Tarikh 1 Ramadan 1448H & Berapa Hari Lagi",
    desc="Puasa 2027 di Malaysia dijangka bermula Isnin, 8 Februari 2027 (1 Ramadan 1448H). Kira berapa hari lagi, kalendar puasa 30 hari dan tarikh penting.",
    h1="Puasa 2027: Bila Mula & Berapa Hari Lagi?",
    img=img("tarikh-puasa", "Ramadan 1448H", "Tarikh Puasa 2027", "Isnin, 8 Februari 2027 · kalendar 30 hari", "شَهْرُ رَمَضَانَ", foot="Takwim JAKIM"),
    alt="Tarikh puasa 2027 Malaysia: 1 Ramadan 1448H pada Isnin 8 Februari 2027", refshort="Takwim JAKIM e-Solat, Al-Quran, Sahih Al-Bukhari & Muslim",
    badges=["Takwim JAKIM", "Kalendar 30 Hari", "Kiraan Hari Automatik"],
    lead="Tarikh mula puasa, kiraan hari, kalendar puasa 1 hingga 30 Ramadan 1448H, dan senarai semak sebelum Ramadan tiba.",
    about=["Puasa 2027", "Ramadan 1448H", "Awal Ramadan", "Kalendar puasa"],
    answer=f"Puasa 2027 di Malaysia dijangka bermula pada <strong>{ms(START)}</strong>, bersamaan <strong>1 Ramadan 1448H</strong>. Solat tarawih pertama selepas Isyak pada 7 Februari 2027 (Ahad malam Isnin). "
           f"Hari Raya Aidilfitri dijangka pada <strong>{ms(RAYA)}</strong>. Tarikh muktamad diumumkan oleh Penyimpan Mohor Besar Raja-Raja selepas cerapan anak bulan pada petang 7 Februari 2027.",
    sections=[
        ("berapa-hari", "Berapa Hari Lagi Puasa 2027?",
         CD + "<p>Kiraan ini berubah sendiri setiap hari. Jika anak bulan menyebabkan Syaaban digenapkan 30 hari, puasa bermula sehari lewat, iaitu Selasa, 9 Februari 2027.</p>"),
        ("tarikh-penting", "Tarikh Penting Ramadan 1448H",
         table(["Peristiwa", "Hijrah", "Tarikh 2027"], [
             [f'<a href="{NISFU}">Nisfu Syaaban</a>', "15 Syaaban", "Ahad, 24 Januari (malamnya Sabtu, 23 Januari)"],
             ["Hari terakhir qada puasa tahun lepas", "29 Syaaban", "Ahad, 7 Februari"],
             ["Cerapan anak bulan Ramadan", "29 Syaaban", "Ahad, 7 Februari, waktu Maghrib"],
             ["<strong>Hari pertama puasa</strong>", "<strong>1 Ramadan</strong>", "<strong>Isnin, 8 Februari</strong>"],
             [f'<a href="{NUZUL}">Nuzul Al-Quran</a>', "17 Ramadan", ms(START + dt.timedelta(16)).replace(" 2027", "")],
             ["10 malam terakhir bermula", "Malam 21 Ramadan", ms(START + dt.timedelta(19)).replace(" 2027", "") + ", selepas Maghrib"],
             [f'<a href="{TRAYA}">Hari Raya Aidilfitri</a>', "1 Syawal", ms(RAYA).replace(" 2027", "")]])),
        ("kalendar", "Kalendar Puasa 2027: Hari Ini Puasa ke Berapa?",
         f'<p><strong id="{P}-ke">Semasa Ramadan, baris hari ini ditandakan kuning.</strong> Waktu di bawah ialah waktu rasmi JAKIM bagi Kuala Lumpur dan Putrajaya (zon WLY01). '
         f'Negeri lain: <a href="{BERBUKA}">waktu berbuka puasa semua negeri</a> dan <a href="{IMSAK}">waktu imsak semua negeri</a>.</p>' + JADUAL),
        ("penentuan", "Bagaimana Tarikh Puasa Ditentukan di Malaysia",
         "<p>Rasulullah SAW bersabda: <strong>“Berpuasalah kerana melihat anak bulan dan berbukalah kerana melihatnya. Jika ia terlindung daripada kamu, genapkanlah bilangan Syaaban tiga puluh hari.”</strong>"
         + ref("HR Al-Bukhari, no. 1909; Muslim, no. 1081") + "</p>"
         + "<p>Malaysia menggabungkan cerapan (rukyah) dengan kiraan astronomi melalui kriteria <strong>imkanur rukyah</strong> yang dipersetujui negara MABIMS: anak bulan dikira boleh kelihatan "
           "apabila ketinggiannya sekurang-kurangnya 3° dan jarak lengkung (elongasi) sekurang-kurangnya 6.4° ketika matahari terbenam.</p>"
         + ul("Takwim menunjukkan tarikh <em>jangkaan</em> beberapa tahun lebih awal.", "Cerapan dibuat pada petang 29 Syaaban.",
              "Pengisytiharan dibuat pada malam itu melalui radio dan televisyen. Inilah tarikh yang muktamad.")),
        ("persediaan", "Senarai Semak Sebelum 8 Februari",
         ul(f'<strong>Habiskan puasa ganti</strong> selewat-lewatnya 7 Februari. Lihat <a href="{QADA}">niat dan cara ganti puasa</a>. Lewat tanpa uzur melepasi Ramadan dikenakan fidyah.',
            "<strong>Perbanyakkan puasa sunat Syaaban.</strong> Aisyah RA berkata beliau tidak pernah melihat Nabi SAW berpuasa sunat lebih banyak daripada bulan Syaaban" + ref("HR Al-Bukhari, no. 1969; Muslim, no. 1156") + ".",
            f'<strong>Semak niat</strong>: <a href="{NIAT_RAMADAN}">niat puasa harian dan sebulan</a>.',
            f'<strong>Rancang khatam</strong>: 20 muka surat sehari cukup untuk 30 juzuk. Guna <a href="{KHATAM}">jadual khatam Al-Quran</a>.',
            "<strong>Berbincang dengan doktor</strong> jika menghidap diabetes, buah pinggang atau mengambil ubat berjadual, beberapa minggu sebelum Ramadan.")),
        ("tahun-lain", "Tarikh Puasa 2026, 2027 dan 2028",
         table(["Tahun", "1 Ramadan", "1 Syawal", "Status"], [
             ["2026 (1447H)", "Khamis, 19 Februari 2026", "Sabtu, 21 Mac 2026", "Takwim JAKIM"],
             ["<strong>2027 (1448H)</strong>", "<strong>Isnin, 8 Februari 2027</strong>", "<strong>Rabu, 10 Mac 2027</strong>", "Takwim JAKIM"],
             ["2028 (1449H)", "sekitar 28 Januari 2028", "sekitar 27 Februari 2028", "Anggaran"]])
         + "<p>Tahun Hijrah lebih pendek kira-kira 11 hari daripada tahun Masihi, sebab itu puasa datang lebih awal setiap tahun.</p>"),
    ],
    faq=[("Puasa 2027 bermula bila?", "Dijangka Isnin, 8 Februari 2027 bersamaan 1 Ramadan 1448H, tertakluk kepada pengisytiharan Penyimpan Mohor Besar Raja-Raja."),
         ("Puasa 2027 jatuh pada bulan berapa?", "Bulan Februari hingga Mac 2027: dari 8 Februari hingga 9 Mac 2027 jika Ramadan genap 30 hari."),
         ("Bila tarawih pertama 2027?", "Selepas Isyak pada 7 Februari 2027 (Ahad malam Isnin), jika 1 Ramadan diisytiharkan pada 8 Februari."),
         ("Adakah awal Ramadan cuti umum?", "Awal Ramadan ialah cuti umum negeri, bukan cuti persekutuan. Bagi 2027, Johor dan Kedah menyenaraikannya sebagai cuti negeri; semak warta negeri anda."),
         ("Berapa hari puasa pada tahun 2027?", "Takwim JAKIM menunjukkan 30 hari. Bilangan sebenar 29 atau 30 hari bergantung pada cerapan anak bulan Syawal pada 8 Mac 2027.")],
    refs=["Jadual waktu solat dan takwim Hijri JAKIM 2027, zon WLY01 (e-solat.gov.my).", "Al-Quran: Al-Baqarah 2:185.", "Sahih Al-Bukhari, no. 1909, 1969.", "Sahih Muslim, no. 1081, 1156."],
    disclaimer="Tarikh mengikut takwim JAKIM dan tertakluk kepada pengisytiharan rasmi Penyimpan Mohor Besar Raja-Raja.",
    related=[(BERBUKA, "Waktu Berbuka Puasa 2027", "Jadual 30 hari semua zon JAKIM dengan kiraan detik"), (DOA_BUKA, "Doa Berbuka Puasa", "Arab, rumi, maksud dan status hadis"),
             (TRAYA, "Tarikh Raya 2027", "Aidilfitri, cuti umum dan cuti sekolah")])))

# 2 ---------------------------------------------------------------- Tarikh raya 2027
P = "ilmx-tr"
CD, CDJS = countdown(P, RAYA, "Hari Raya Aidilfitri", "🌙 Selamat Hari Raya Aidilfitri, maaf zahir dan batin")
POSTS.append(("tarikh-raya", b8(
    ns=P, url=TRAYA, js=CDJS,
    title="Raya 2027: Tarikh Hari Raya Aidilfitri 1448H & Cuti Raya",
    desc="Hari Raya Aidilfitri 2027 dijangka Rabu, 10 Mac 2027 (1 Syawal 1448H). Semak cuti umum, cuti sekolah, cara dapat cuti 9 hari dan tarikh raya haji.",
    h1="Raya 2027: Tarikh Aidilfitri & Cuti Raya",
    img=img("tarikh-raya", "Syawal 1448H", "Tarikh Raya 2027", "Rabu, 10 Mac 2027 · cuti umum & sekolah", "عِيدُ الْفِطْرِ", foot="Takwim JAKIM"),
    alt="Tarikh Hari Raya Aidilfitri 2027 Malaysia: Rabu 10 Mac 2027", refshort="Takwim JAKIM e-Solat, Sahih Al-Bukhari & Muslim",
    badges=["Takwim JAKIM", "Cuti Umum & Sekolah", "Kiraan Hari Automatik"],
    lead="Tarikh Hari Raya Aidilfitri dan Aidiladha 2027, cuti umum, cuti sekolah, dan susunan cuti tahunan untuk balik kampung.",
    about=["Hari Raya Aidilfitri 2027", "1 Syawal 1448H", "Cuti raya 2027", "Hari Raya Aidiladha 2027"],
    answer="Hari Raya Aidilfitri 2027 di Malaysia dijangka pada <strong>Rabu, 10 Mac 2027</strong> (1 Syawal 1448H), dan hari raya kedua pada <strong>Khamis, 11 Mac 2027</strong>. "
           "Kedua-duanya cuti umum. Jika anak bulan Syawal kelihatan pada petang Isnin, 8 Mac, raya disambut sehari lebih awal, iaitu Selasa, 9 Mac 2027.",
    sections=[
        ("berapa-hari", "Berapa Hari Lagi Raya 2027?", CD),
        ("tarikh", "Tarikh Hari Raya 2027",
         table(["Perayaan", "Hijrah", "Tarikh"], [
             ["Awal Ramadan", "1 Ramadan 1448H", f'<a href="{TPUASA}">Isnin, 8 Februari 2027</a>'],
             ["Cerapan anak bulan Syawal", "29 Ramadan 1448H", "Isnin, 8 Mac 2027"],
             ["<strong>Hari Raya Aidilfitri</strong>", "<strong>1 Syawal 1448H</strong>", "<strong>Rabu, 10 Mac 2027</strong>"],
             ["Aidilfitri hari kedua", "2 Syawal 1448H", "Khamis, 11 Mac 2027"],
             ["Hari Arafah", "9 Zulhijjah 1448H", "Ahad, 16 Mei 2027"],
             ["Hari Raya Aidiladha (raya haji)", "10 Zulhijjah 1448H", "Isnin, 17 Mei 2027"]])
         + "<p>Takwim menunjukkan Ramadan 30 hari, jadi 10 Mac ialah tarikh paling mungkin. Pengisytiharan rasmi dibuat pada malam selepas cerapan.</p>"),
        ("cuti", "Cuti Raya 2027: Dapat 9 Hari dengan 3 Hari Cuti",
         "<p>Bagi negeri yang bercuti hujung minggu Sabtu dan Ahad:</p>"
         + table(["Pilihan", "Cuti tahunan", "Jumlah rehat"], [
             ["Ambil Jumaat 12 Mac", "1 hari", "<strong>5 hari</strong>: Rabu 10 hingga Ahad 14 Mac"],
             ["Ambil Isnin 8, Selasa 9 dan Jumaat 12 Mac", "3 hari", "<strong>9 hari</strong>: Sabtu 6 hingga Ahad 14 Mac"]])
         + "<p><strong>Cuti sekolah:</strong> cuti penggal 1 dilaporkan jatuh pada minggu yang sama, iaitu 6 hingga 14 Mac 2027 bagi Kumpulan B dan 5 hingga 13 Mac bagi Kumpulan A (Kedah, Kelantan, Terengganu). "
           "Sahkan dengan takwim rasmi KPM atau pihak sekolah sebelum menempah tiket.</p>"),
        ("sebelum", "Perkara Wajib Selesai Sebelum Solat Raya",
         ul(f'<strong>Zakat fitrah</strong>: afdal dibayar sebelum solat sunat Aidilfitri. Rasulullah SAW memerintahkan ia ditunaikan sebelum orang keluar untuk solat' + ref("HR Al-Bukhari, no. 1503; Muslim, no. 986")
            + f'. Semak <a href="{KADAR_ZF}">kadar zakat fitrah semua negeri</a>.',
            f'<strong>Bertakbir</strong> dari Maghrib malam raya: <a href="{TAKBIR}">lafaz takbir raya penuh</a>.',
            f'<strong>Solat sunat Aidilfitri</strong>: <a href="{SOLATRAYA}">niat, 7 dan 5 takbir, serta bacaan</a>.')),
        ("syawal", "Puasa Enam Syawal 2027",
         "<p>Haram berpuasa pada 1 Syawal" + ref("HR Al-Bukhari, no. 1990; Muslim, no. 1137") + ". Puasa enam boleh dimulakan pada <strong>Khamis, 11 Mac 2027</strong> hingga penghujung Syawal, "
         "<strong>Khamis, 8 April 2027</strong> mengikut takwim. Ia boleh dibuat berturut-turut atau berselang.</p>"
         + "<p>“Sesiapa berpuasa Ramadan kemudian mengikutinya dengan enam hari daripada Syawal, ia seperti berpuasa setahun.”" + ref("HR Muslim, no. 1164") + "</p>"),
    ],
    faq=[("Raya 2027 jatuh pada hari apa?", "Dijangka hari Rabu, 10 Mac 2027 (1 Syawal 1448H), tertakluk kepada pengisytiharan rasmi."),
         ("Bila raya haji 2027?", "Hari Raya Aidiladha dijangka pada Isnin, 17 Mei 2027 bersamaan 10 Zulhijjah 1448H."),
         ("Berapa hari cuti umum raya 2027?", "Dua hari di semua negeri: 10 dan 11 Mac 2027. Sesetengah negeri atau majikan memberi cuti tambahan."),
         ("Boleh raya jatuh pada 9 Mac 2027?", "Boleh, jika anak bulan Syawal disahkan pada petang 8 Mac 2027. Namun takwim menunjukkan Ramadan genap 30 hari, maka 10 Mac lebih mungkin."),
         ("Bila boleh mula puasa enam 2027?", "Mulai 2 Syawal, iaitu Khamis, 11 Mac 2027, kerana 1 Syawal haram berpuasa.")],
    refs=["Jadual waktu solat dan takwim Hijri JAKIM 2027, zon WLY01 (e-solat.gov.my).", "Sahih Al-Bukhari, no. 1503, 1990.", "Sahih Muslim, no. 986, 1137, 1164."],
    disclaimer="Tarikh mengikut takwim JAKIM dan tertakluk kepada pengisytiharan rasmi. Cuti umum dan cuti sekolah tertakluk kepada pindaan kerajaan persekutuan, negeri dan KPM.",
    related=[(TAKBIR, "Takbir Raya", "Lafaz pendek dan panjang, rumi dan maksud"), (SOLATRAYA, "Solat Sunat Aidilfitri", "Niat dan cara langkah demi langkah"),
             (KALENDAR, "Kalendar Hijrah", "Tarikh Islam hari ini dan peristiwa akan datang")])))

# 3 ---------------------------------------------------------------- Nisfu Syaaban
P = "ilmx-ns"
NIAT_SYAABAN = ("نَوَيْتُ صَوْمَ شَعْبَانَ لِلّٰهِ تَعَالَى", "Nawaitu sauma Sya'bana lillahi ta'ala.", "Sahaja aku berpuasa Syaaban kerana Allah Taala.")
POSTS.append(("nisfu-syaaban", b8(
    ns=P, url=NISFU,
    title="Nisfu Syaaban 2027: Tarikh, Amalan, Doa & Status Hadis",
    desc="Malam Nisfu Syaaban 2027 ialah Sabtu, 23 Januari 2027 selepas Maghrib. Amalan yang bersumber, niat puasa, hukum baca Yasin 3 kali dan status hadis.",
    h1="Nisfu Syaaban 2027: Tarikh & Amalan",
    img=img("nisfu-syaaban", "Syaaban 1448H", "Malam Nisfu Syaaban", "Sabtu, 23 Januari 2027 · amalan & status hadis", "لَيْلَةُ النِّصْفِ مِنْ شَعْبَانَ"),
    alt="Tarikh malam Nisfu Syaaban 2027 dan amalan yang bersumber", refshort="Sunan Ibnu Majah, Sahih Al-Bukhari & Muslim, Al-Umm, Al-Majmu'",
    lead="Tarikh malam Nisfu Syaaban 1448H, amalan yang ada sumber, niat puasa, dan penjelasan jujur tentang bacaan Yasin tiga kali serta solat khas yang tersebar.",
    crumb=("Amalan", W + "search/label/Amalan"), about=["Nisfu Syaaban", "Malam Nisfu Syaaban", "Puasa Syaaban"],
    answer="Malam Nisfu Syaaban 2027 bermula <strong>selepas Maghrib Sabtu, 23 Januari 2027</strong>, dan siangnya ialah <strong>Ahad, 24 Januari 2027</strong> (15 Syaaban 1448H). "
           "Amalan yang dianjurkan ialah memperbanyakkan doa, istighfar, zikir dan solat sunat yang umum, serta berpuasa pada siangnya sebagai puasa Ayyamul Bidh. "
           "Tiada solat khas Nisfu Syaaban yang sahih.",
    sections=[
        ("tarikh", "Tarikh Nisfu Syaaban 1448H",
         table(["Perkara", "Tarikh"], [["1 Syaaban 1448H", "Ahad, 10 Januari 2027"], ["Puasa Ayyamul Bidh Syaaban (13, 14, 15)", "Jumaat 22, Sabtu 23 dan Ahad 24 Januari 2027"],
                                        ["<strong>Malam Nisfu Syaaban</strong>", "<strong>Sabtu, 23 Januari 2027, selepas Maghrib</strong>"], ["Siang 15 Syaaban", "Ahad, 24 Januari 2027"],
                                        ["1 Ramadan 1448H", f'<a href="{TPUASA}">Isnin, 8 Februari 2027</a>']])
         + "<p>“Nisfu” bermaksud separuh. Malam ini menandakan pertengahan Syaaban, kira-kira dua minggu sebelum Ramadan.</p>"),
        ("kelebihan", "Kelebihan Malam Nisfu Syaaban dan Status Hadisnya",
         "<p>Hadis yang paling banyak dijadikan sandaran: <strong>“Sesungguhnya Allah melihat (kepada makhluk-Nya) pada malam Nisfu Syaaban, lalu mengampunkan semua makhluk-Nya kecuali orang musyrik dan orang yang bermusuhan.”</strong>"
         + ref("HR Ibnu Majah, no. 1390") + " Sanadnya diperselisihkan; sebahagian ahli hadis menilainya <strong>hasan</strong> kerana disokong jalan-jalan lain.</p>"
         + "<p>Imam Asy-Syafi'i menyebut dalam <em>Al-Umm</em> bahawa telah sampai kepadanya: doa dimustajabkan pada lima malam, salah satunya malam Nisfu Syaaban.</p>"
         + grade([("Allah mengampunkan makhluk-Nya kecuali musyrik dan yang bermusuhan", "Ibnu Majah, no. 1390 (dengan sokongan jalan lain)", HASAN),
                  ("Nabi SAW banyak berpuasa pada bulan Syaaban", "Al-Bukhari, no. 1969; Muslim, no. 1156", SAHIH),
                  ("“Hidupkan malamnya dan berpuasalah siangnya”", "Ibnu Majah, no. 1388; sanadnya sangat lemah", DHAIF),
                  ("Solat 100 rakaat khas Nisfu Syaaban", "Ditolak oleh An-Nawawi dalam Al-Majmu'", NOSRC)], head="Riwayat")),
        ("amalan", "Amalan Malam Nisfu Syaaban",
         ul("<strong>Berdamai dan memaafkan.</strong> Hadis di atas mengecualikan orang yang bermusuhan daripada keampunan, jadi mulakan di sini.",
            "<strong>Istighfar dan taubat</strong>, tanpa bilangan yang diwajibkan.",
            "<strong>Berdoa</strong> untuk diri, ibu bapa dan umat Islam dalam apa-apa bahasa.",
            "<strong>Solat sunat yang umum</strong>: rawatib, tahajjud, taubat, hajat dan witir.",
            "<strong>Membaca Al-Quran</strong> menurut kemampuan.", ordered=True)),
        ("yasin", "Hukum Baca Yasin 3 Kali pada Malam Nisfu Syaaban",
         f'<p>Bacaan <a href="{YASIN}">Surah Yasin</a> tiga kali selepas Maghrib, dengan niat panjang umur, dimurahkan rezeki dan ditetapkan iman, ialah <strong>susunan ulama, bukan hadis Nabi SAW</strong>. '
         "Membaca Al-Quran dan berdoa selepasnya ialah amalan yang baik pada asalnya. Yang perlu dielakkan ialah menisbahkan cara khusus itu kepada Rasulullah SAW atau menganggapnya wajib.</p>"
         "<p>Ulama berbeza pandangan tentang menghidupkan malam ini secara berjemaah. Di Malaysia, ikut panduan jabatan mufti dan masjid negeri anda, dan hormati mereka yang memilih untuk beribadah sendirian.</p>"),
        ("doa", "Doa Malam Nisfu Syaaban",
         "<p>Tiada lafaz doa khusus yang sahih untuk malam ini. Doa ma'thur yang sesuai dengan maksud keampunan ialah doa yang diajar Nabi SAW kepada Aisyah RA untuk Lailatul Qadar; lafaznya umum dan boleh dibaca pada bila-bila masa:</p>"
         + dc(P, "Doa memohon keampunan", *RD["doa-lailatul-qadar"][2:5], "HR At-Tirmizi, no. 3513", "Boleh dibaca pada bila-bila masa, termasuk malam ini.")),
        ("puasa", "Puasa Nisfu Syaaban: Niat dan Hukum",
         dc(P, "Niat puasa sunat Syaaban", *NIAT_SYAABAN, "Lafaz niat; niat di dalam hati sudah memadai", "Bagi puasa sunat, niat boleh dibuat sebelum gelincir matahari (Zohor) selagi belum makan atau minum sejak Subuh.")
         + ul("Berpuasa pada <strong>13, 14 dan 15 Syaaban</strong> ialah puasa Ayyamul Bidh yang sunat setiap bulan" + ref("HR At-Tirmizi, no. 761, hasan") + ".",
              f'Masih ada hutang puasa? Dahulukan <a href="{QADA}">puasa ganti</a>; baki masanya hanya sehingga 7 Februari 2027.',
              "<strong>Selepas 15 Syaaban</strong>, dalam mazhab Syafi'i tidak boleh memulakan puasa sunat mutlak, kecuali bersambung dengan hari sebelumnya, sudah menjadi kebiasaan (seperti Isnin dan Khamis), "
              "atau puasa qada, nazar dan kaffarah" + ref("berdasarkan HR Abu Daud, no. 2337; At-Tirmizi, no. 738") + ".")),
    ],
    faq=[("Bila malam Nisfu Syaaban 2027?", "Selepas Maghrib Sabtu, 23 Januari 2027. Siang 15 Syaaban 1448H ialah Ahad, 24 Januari 2027."),
         ("Apakah amalan malam Nisfu Syaaban?", "Istighfar, doa, membaca Al-Quran, solat sunat umum dan memaafkan orang lain. Tiada solat atau bilangan zikir khusus yang sahih."),
         ("Adakah baca Yasin 3 kali pada malam Nisfu Syaaban daripada Nabi?", "Tidak. Ia susunan ulama, bukan hadis. Membaca Al-Quran tetap berpahala, tetapi jangan dinisbahkan cara khusus itu kepada Rasulullah SAW."),
         ("Boleh puasa pada Nisfu Syaaban?", "Boleh. 15 Syaaban termasuk Ayyamul Bidh (13, 14, 15), iaitu puasa sunat setiap bulan."),
         ("Boleh puasa selepas Nisfu Syaaban?", "Puasa qada, nazar dan puasa sunat yang sudah menjadi kebiasaan boleh. Memulakan puasa sunat mutlak selepas 15 Syaaban dilarang dalam mazhab Syafi'i.")],
    refs=["Sunan Ibnu Majah, no. 1388, 1390.", "Sahih Al-Bukhari, no. 1969; Sahih Muslim, no. 1156.", "Sunan Abu Daud, no. 2337; Sunan At-Tirmizi, no. 738, 761, 3513.",
          "Imam Asy-Syafi'i, Al-Umm, Kitab Solat Al-'Idain.", "Imam An-Nawawi, Al-Majmu' Syarh Al-Muhadzdzab.", "Takwim Hijri JAKIM 1448H (e-solat.gov.my)."],
    related=[(TPUASA, "Tarikh Puasa 2027", "Kiraan hari dan kalendar 30 hari"), (QADA, "Niat Ganti Puasa", "Selesaikan sebelum Ramadan"), (YASIN, "Surah Yasin", "Bacaan penuh 83 ayat dengan rumi")])))

# 4 ---------------------------------------------------------------- Takbir raya
P = "ilmx-tk"
TK1 = ("اللّٰهُ أَكْبَرُ، اللّٰهُ أَكْبَرُ، اللّٰهُ أَكْبَرُ، لَا إِلٰهَ إِلَّا اللّٰهُ وَاللّٰهُ أَكْبَرُ، اللّٰهُ أَكْبَرُ وَلِلّٰهِ الْحَمْدُ",
       "Allahu akbar, Allahu akbar, Allahu akbar. La ilaha illallahu wallahu akbar. Allahu akbar wa lillahil-hamd.",
       "Allah Maha Besar, Allah Maha Besar, Allah Maha Besar. Tiada Tuhan melainkan Allah, dan Allah Maha Besar. Allah Maha Besar dan bagi Allah segala pujian.")
TK2 = ("اللّٰهُ أَكْبَرُ كَبِيرًا، وَالْحَمْدُ لِلّٰهِ كَثِيرًا، وَسُبْحَانَ اللّٰهِ بُكْرَةً وَأَصِيلًا",
       "Allahu akbaru kabira, walhamdu lillahi kathira, wa subhanallahi bukratan wa asila.",
       "Allah Maha Besar dengan segala kebesaran, segala puji bagi Allah sebanyak-banyaknya, dan Maha Suci Allah pada waktu pagi dan petang.")
TK3 = ("لَا إِلٰهَ إِلَّا اللّٰهُ وَلَا نَعْبُدُ إِلَّا إِيَّاهُ، مُخْلِصِينَ لَهُ الدِّينَ وَلَوْ كَرِهَ الْكَافِرُونَ",
       "La ilaha illallahu wa la na'budu illa iyyah, mukhlisina lahud-dina wa lau karihal-kafirun.",
       "Tiada Tuhan melainkan Allah dan kami tidak menyembah selain Dia, dengan mengikhlaskan agama kepada-Nya walaupun dibenci oleh orang kafir.")
TK4 = ("لَا إِلٰهَ إِلَّا اللّٰهُ وَحْدَهُ، صَدَقَ وَعْدَهُ، وَنَصَرَ عَبْدَهُ، وَأَعَزَّ جُنْدَهُ، وَهَزَمَ الْأَحْزَابَ وَحْدَهُ",
       "La ilaha illallahu wahdah, sadaqa wa'dah, wa nasara 'abdah, wa a'azza jundahu wa hazamal-ahzaba wahdah.",
       "Tiada Tuhan melainkan Allah semata-mata. Dia menepati janji-Nya, menolong hamba-Nya, memuliakan tentera-Nya dan mengalahkan tentera Ahzab dengan sendiri-Nya.")
TK5 = ("لَا إِلٰهَ إِلَّا اللّٰهُ وَاللّٰهُ أَكْبَرُ، اللّٰهُ أَكْبَرُ وَلِلّٰهِ الْحَمْدُ", "La ilaha illallahu wallahu akbar. Allahu akbar wa lillahil-hamd.",
       "Tiada Tuhan melainkan Allah, dan Allah Maha Besar. Allah Maha Besar dan bagi Allah segala pujian.")
POSTS.append(("takbir-raya", b8(
    ns=P, url=TAKBIR,
    title="Takbir Raya: Lafaz Penuh Arab, Rumi & Maksud (Aidilfitri)",
    desc="Lafaz takbir raya pendek dan panjang dalam Arab, rumi dan maksud, waktu mula dan tamat takbir Aidilfitri dan Aidiladha, serta hukumnya mazhab Syafi'i.",
    h1="Takbir Raya: Lafaz Penuh, Rumi & Maksud",
    img=img("takbir-raya", "Hari Raya", "Takbir Raya", "Lafaz pendek & panjang, rumi dan maksud", "اللّٰهُ أَكْبَرُ وَلِلّٰهِ الْحَمْدُ"),
    alt="Lafaz takbir raya penuh dalam tulisan Arab, rumi dan maksud", refshort="Al-Quran, Sahih Muslim, Al-Majmu', Al-Fiqh Al-Manhaji",
    badges=["Arab, Rumi & Maksud", "Butang Salin", "Mazhab Syafi'i"],
    lead="Lafaz takbir raya bahagian demi bahagian supaya mudah dihafal, waktu bermula dan berakhir, dan beza takbir Aidilfitri dengan Aidiladha.",
    crumb=("Amalan", W + "search/label/Amalan"), about=["Takbir raya", "Takbir Aidilfitri", "Takbir Aidiladha"],
    answer="Lafaz takbir raya: <strong>Allahu akbar, Allahu akbar, Allahu akbar. La ilaha illallahu wallahu akbar. Allahu akbar wa lillahil-hamd.</strong> "
           "Bagi Aidilfitri, takbir sunat dilaungkan dari <strong>terbenam matahari malam 1 Syawal</strong> hingga <strong>imam memulakan solat sunat Aidilfitri</strong>. "
           "Pada 2027, ia dijangka bermula Maghrib Selasa, 9 Mac 2027.",
    sections=[
        ("pendek", "Lafaz Takbir Raya Pendek", dc(P, "Takbir raya (dibaca 3 kali)", *TK1, "Lafaz yang masyhur dalam mazhab Syafi'i", "Lafaz ini sahaja sudah memadai.")),
        ("panjang", "Lafaz Takbir Raya Panjang (Penuh)",
         "<p>Selepas lafaz pendek diulang tiga kali, sambung dengan bahagian berikut mengikut turutan:</p>"
         + dc(P, "Bahagian 1", *TK2, "Lafaz yang dianjurkan Imam Asy-Syafi'i") + dc(P, "Bahagian 2", *TK3, "Lafaz yang dianjurkan Imam Asy-Syafi'i")
         + dc(P, "Bahagian 3", *TK4, "Sebahagian lafaznya terdapat dalam hadis Nabi SAW di Safa: HR Muslim, no. 1218") + dc(P, "Penutup", *TK5, "Lafaz yang masyhur dalam mazhab Syafi'i")),
        ("waktu", "Waktu Takbir Aidilfitri dan Aidiladha",
         table(["", "Aidilfitri", "Aidiladha"], [
             ["Takbir mursal (bila-bila masa)", "Maghrib malam 1 Syawal hingga imam memulakan solat raya", "Maghrib malam 10 Zulhijjah hingga imam memulakan solat raya"],
             ["Takbir muqayyad (selepas solat)", "Tiada", "Subuh 9 Zulhijjah hingga Asar 13 Zulhijjah bagi yang tidak mengerjakan haji"],
             ["Tarikh 2027 (jangkaan)", "Selasa 9 Mac, Maghrib, hingga pagi Rabu 10 Mac", "Subuh Ahad 16 Mei hingga Asar Khamis 20 Mei"]])
         + "<p>Itulah sebabnya takbir raya haji kedengaran lebih lama, iaitu beberapa hari, berbanding takbir raya puasa.</p>"),
        ("dalil", "Dalil dan Hukum Takbir Raya",
         "<p>Allah berfirman: <strong>“…dan supaya kamu cukupkan bilangan (puasa) dan supaya kamu membesarkan Allah dengan takbir kerana mendapat petunjuk-Nya, dan supaya kamu bersyukur.”</strong>" + ref("Al-Baqarah 2:185") + "</p>"
         + "<p>Hukumnya <strong>sunat</strong> bagi lelaki dan perempuan, di rumah, masjid, pasar dan jalan. Lelaki sunat menguatkan suara; perempuan merendahkan suara jika ada lelaki bukan mahram. "
           "Ummu Atiyyah RA meriwayatkan bahawa wanita, termasuk yang haid, keluar pada hari raya dan bertakbir bersama orang ramai" + ref("HR Al-Bukhari, no. 971") + ".</p>"),
        ("adab", "Adab Takbir Raya",
         ul("Laungkan dengan tenang dan faham maknanya; ia zikir, bukan sekadar lagu.", "Elakkan pembesar suara hingga larut malam yang mengganggu bayi, pesakit dan jiran.",
            "Takbir dari rumah ke rumah harus selagi menjaga adab, aurat dan tidak membebankan tuan rumah.", "Jangan bermain mercun ketika takbir; ia berbahaya dan mengganggu.")),
    ],
    faq=[("Bila mula takbir raya Aidilfitri?", "Apabila terbenam matahari pada malam 1 Syawal. Pada 2027 dijangka Maghrib Selasa, 9 Mac 2027, selepas pengisytiharan rasmi."),
         ("Bila tamat takbir raya Aidilfitri?", "Apabila imam memulakan solat sunat Aidilfitri pada pagi 1 Syawal."),
         ("Berapa hari takbir raya haji?", "Bagi yang tidak mengerjakan haji, takbir selepas solat bermula Subuh 9 Zulhijjah hingga Asar 13 Zulhijjah."),
         ("Boleh wanita haid bertakbir raya?", "Boleh. Takbir ialah zikir dan tidak disyaratkan suci (HR Al-Bukhari, no. 971)."),
         ("Apa hukum takbir raya?", "Sunat bagi lelaki dan perempuan dalam mazhab Syafi'i.")],
    refs=["Al-Quran: Al-Baqarah 2:185, 2:203.", "Sahih Al-Bukhari, no. 971.", "Sahih Muslim, no. 1218.", "Imam An-Nawawi, Al-Majmu' Syarh Al-Muhadzdzab, bab takbir.", "Mustafa Al-Khin et al., Al-Fiqh Al-Manhaji, solat dua hari raya."],
    disclaimer="Rumi ialah alat bantu sebutan; rujuk guru untuk sebutan Arab yang tepat.",
    related=[(SOLATRAYA, "Solat Sunat Aidilfitri", "Niat dan cara 7 dan 5 takbir"), (TRAYA, "Tarikh Raya 2027", "Tarikh, cuti umum dan cuti sekolah"), (KADAR_ZF, "Kadar Zakat Fitrah 2027", "Semua negeri")])))

# 5 ---------------------------------------------------------------- Solat sunat Aidilfitri
P = "ilmx-sr"
NIAT_SR = [("Niat sebagai makmum", "أُصَلِّي سُنَّةَ عِيدِ الْفِطْرِ رَكْعَتَيْنِ مَأْمُومًا لِلّٰهِ تَعَالَى", "Usalli sunnata 'idil-fitri rak'ataini ma'muman lillahi ta'ala.",
            "Sahaja aku solat sunat Aidilfitri dua rakaat sebagai makmum kerana Allah Taala."),
           ("Niat sebagai imam", "أُصَلِّي سُنَّةَ عِيدِ الْفِطْرِ رَكْعَتَيْنِ إِمَامًا لِلّٰهِ تَعَالَى", "Usalli sunnata 'idil-fitri rak'ataini imaman lillahi ta'ala.",
            "Sahaja aku solat sunat Aidilfitri dua rakaat sebagai imam kerana Allah Taala."),
           ("Niat solat sendirian", "أُصَلِّي سُنَّةَ عِيدِ الْفِطْرِ رَكْعَتَيْنِ لِلّٰهِ تَعَالَى", "Usalli sunnata 'idil-fitri rak'ataini lillahi ta'ala.",
            "Sahaja aku solat sunat Aidilfitri dua rakaat kerana Allah Taala.")]
TASBIH = ("سُبْحَانَ اللّٰهِ وَالْحَمْدُ لِلّٰهِ وَلَا إِلٰهَ إِلَّا اللّٰهُ وَاللّٰهُ أَكْبَرُ", "Subhanallahi walhamdu lillahi wa la ilaha illallahu wallahu akbar.",
          "Maha Suci Allah, segala puji bagi Allah, tiada Tuhan melainkan Allah, dan Allah Maha Besar.")
POSTS.append(("solat-sunat-aidilfitri", b8(
    ns=P, url=SOLATRAYA,
    title="Solat Sunat Aidilfitri: Niat, Cara 7 & 5 Takbir, Bacaan",
    desc="Cara solat sunat Aidilfitri 2 rakaat: niat makmum, imam dan sendirian (Arab & rumi), 7 dan 5 takbir, bacaan antara takbir, waktu dan sunnah hari raya.",
    h1="Solat Sunat Aidilfitri: Niat & Cara",
    img=img("solat-sunat-aidilfitri", "Hari Raya", "Solat Sunat Aidilfitri", "Niat, 7 & 5 takbir, waktu dan sunnah", "صَلَاةُ عِيدِ الْفِطْرِ"),
    alt="Panduan solat sunat Aidilfitri: niat, tujuh dan lima takbir", refshort="Sahih Al-Bukhari & Muslim, Sunan Abu Daud, Al-Fiqh Al-Manhaji",
    lead="Panduan ringkas untuk imam, makmum dan yang solat di rumah: lafaz niat, turutan takbir, bacaan antara takbir, dan apa perlu dibuat jika terlambat.",
    crumb=("Ibadah", W + "search/label/Ibadah"), about=["Solat sunat Aidilfitri", "Niat solat raya", "Takbir solat raya"],
    answer="Solat sunat Aidilfitri ialah <strong>2 rakaat</strong> dengan <strong>7 takbir tambahan pada rakaat pertama</strong> (selepas takbiratul ihram) dan <strong>5 takbir tambahan pada rakaat kedua</strong> "
           "(selepas takbir bangkit), sebelum Al-Fatihah. Hukumnya <strong>sunat muakkad</strong>. Waktunya dari terbit matahari hingga masuk Zohor 1 Syawal, dan khutbah dibaca selepas solat.",
    sections=[
        ("niat", "Niat Solat Sunat Aidilfitri", "".join(dc(P, t, a, r, m, "Lafaz niat mazhab Syafi'i; niat di dalam hati sudah memadai") for t, a, r, m in NIAT_SR)),
        ("cara", "Cara Solat Sunat Aidilfitri Langkah demi Langkah",
         "<p><strong>Rakaat pertama</strong></p>"
         + ul("Takbiratul ihram bersama niat, kemudian doa iftitah.", "<strong>7 kali takbir</strong> dengan mengangkat tangan. Antara setiap takbir, baca tasbih di bawah.",
              "Ta'awwudz, Al-Fatihah, kemudian surah. Sunat Surah Qaf atau Al-A'la.", "Rukuk, iktidal dan dua sujud seperti biasa.", ordered=True)
         + "<p><strong>Rakaat kedua</strong></p>"
         + ul("Bangkit dengan takbir intiqal, kemudian <strong>5 kali takbir</strong> dengan tasbih di antaranya.", "Al-Fatihah, kemudian surah. Sunat Surah Al-Qamar atau Al-Ghasyiyah.",
              "Rukuk hingga salam seperti biasa.", "Dengar khutbah; ia sunat dan dibaca selepas solat.", ordered=True)
         + dc(P, "Bacaan antara takbir", *TASBIH, "Dianjurkan ulama mazhab Syafi'i", "Dibaca secara perlahan antara dua takbir.")
         + "<p>Dalil bilangan takbir: Nabi SAW bertakbir pada hari raya tujuh kali pada rakaat pertama dan lima kali pada rakaat kedua" + ref("HR Abu Daud, no. 1149, 1151; At-Tirmizi, no. 536") + ". "
           "Bacaan surah: Qaf dan Al-Qamar" + ref("HR Muslim, no. 891") + ", atau Al-A'la dan Al-Ghasyiyah" + ref("HR Muslim, no. 878") + ".</p>"),
        ("terlupa", "Jika Terlupa Takbir atau Masbuk",
         ul("Takbir tambahan ialah <strong>sunat hai'ah</strong>. Jika terlupa dan sudah mula membaca Al-Fatihah, teruskan. Solat sah dan <strong>tidak perlu sujud sahwi</strong>.",
            "Jika masuk ketika imam sedang membaca Al-Fatihah atau surah, takbiratul ihram dan ikut imam; tidak perlu mengganti takbir yang terlepas.",
            "Jika tertinggal satu rakaat, sempurnakan rakaat kedua selepas imam salam dengan 5 takbir.")),
        ("waktu", "Waktu Solat Raya 2027 dan Solat di Rumah",
         f"<p>Pada {ms(RAYA)}, syuruk di Kuala Lumpur ialah <strong>{SL.hm(RAYA_T[2])}</strong> dan Zohor <strong>{SL.hm(RAYA_T[3])}</strong> (JAKIM, WLY01). Afdal menunggu matahari naik kadar segalah, kira-kira 15 hingga 28 minit selepas syuruk. "
         "Kebanyakan masjid memulakan solat antara 8.15 hingga 9.00 pagi; semak pengumuman masjid anda.</p>"
         "<p>Jika terlepas jemaah atau tidak dapat ke masjid, solat ini <strong>sah dibuat di rumah</strong>, bersendirian atau berjemaah bersama keluarga. Khutbah tidak disunatkan bagi yang solat sendirian. "
         "Jika terlepas waktunya, sunat diqada menurut mazhab Syafi'i.</p>"),
        ("sunnah", "Sunnah Pagi Aidilfitri",
         ul("Mandi sunat, memakai pakaian terbaik dan wangian bagi lelaki.",
            "<strong>Makan kurma dalam bilangan ganjil</strong> sebelum keluar" + ref("HR Al-Bukhari, no. 953") + ".",
            f'<strong>Tunaikan zakat fitrah</strong> sebelum solat. Kira di <a href="{ZF}">kalkulator zakat fitrah</a>.',
            f'<a href="{TAKBIR}">Bertakbir</a> sehingga imam memulakan solat.', "Pergi dan balik melalui jalan berbeza" + ref("HR Al-Bukhari, no. 986") + ".",
            "Tiada azan dan iqamah" + ref("HR Muslim, no. 887") + "; bilal menyeru “As-solatu jami'ah”.",
            "Wanita digalakkan hadir. Yang haid turut mendengar khutbah tetapi menjauhi tempat solat" + ref("HR Al-Bukhari, no. 974; Muslim, no. 890") + ".")),
    ],
    faq=[("Berapa takbir solat sunat Aidilfitri?", "7 takbir tambahan pada rakaat pertama selain takbiratul ihram, dan 5 takbir tambahan pada rakaat kedua selain takbir bangkit."),
         ("Apa niat solat raya sebagai makmum?", "Usalli sunnata 'idil-fitri rak'ataini ma'muman lillahi ta'ala: Sahaja aku solat sunat Aidilfitri dua rakaat sebagai makmum kerana Allah Taala."),
         ("Boleh solat raya di rumah?", "Boleh, bersendirian atau berjemaah, dalam waktu antara terbit matahari dan Zohor 1 Syawal."),
         ("Batal ke solat jika terlupa 7 takbir?", "Tidak. Takbir tambahan ialah sunat; solat sah dan tidak perlu sujud sahwi."),
         ("Khutbah raya sebelum atau selepas solat?", "Selepas solat, berbeza dengan solat Jumaat (HR Al-Bukhari, no. 963; Muslim, no. 888).")],
    refs=["Sahih Al-Bukhari, no. 953, 963, 974, 986.", "Sahih Muslim, no. 878, 887, 888, 890, 891.", "Sunan Abu Daud, no. 1149, 1151; Sunan At-Tirmizi, no. 536.",
          "Mustafa Al-Khin et al., Al-Fiqh Al-Manhaji, solat dua hari raya.", "Imam An-Nawawi, Al-Majmu', Kitab Solat Al-'Idain.", "Jadual waktu solat JAKIM 2027, zon WLY01."],
    related=[(TAKBIR, "Takbir Raya", "Lafaz pendek dan panjang"), (TRAYA, "Tarikh Raya 2027", "Tarikh dan cuti"), (KADAR_ZF, "Kadar Zakat Fitrah 2027", "Semua negeri")])))

# 6 ---------------------------------------------------------------- REFRESH: doa berbuka puasa (existing URL)
P = "ilmx-db"
SAHUR = "Tiada doa khusus yang sahih untuk makan sahur"
POSTS.append(("doa-berbuka", b8(
    ns=P, url=DOA_BUKA, published="2025-12-17", pubms="17 Disember 2025",
    title="Doa Berbuka Puasa: Rumi, Arab, Maksud & Status Hadis",
    desc="Doa berbuka puasa dalam Arab, rumi dan maksud: Zahabaz-zama'u (hasan) dan Allahumma laka sumtu, bila dibaca, serta niat puasa Ramadan harian dan sebulan.",
    h1="Doa Berbuka Puasa: Rumi, Arab & Maksud",
    img=img("doa-berbuka-puasa", "Ramadan 1448H", "Doa Berbuka Puasa", "Arab, rumi, maksud & status hadis", "ذَهَبَ الظَّمَأُ وَابْتَلَّتِ الْعُرُوقُ"),
    alt="Doa berbuka puasa dalam tulisan Arab, rumi dan maksud", refshort="Sunan Abu Daud, At-Tirmizi, Ibnu Majah, Sahih Al-Bukhari & Muslim",
    lead="Dua doa berbuka yang ada dalam kitab hadis, status setiap satu, waktu yang betul untuk membacanya, dan niat puasa untuk malam berikutnya.",
    crumb=("Doa", W + "search/label/Doa"), about=["Doa berbuka puasa", "Doa buka puasa", "Niat puasa Ramadan"],
    answer="Doa berbuka puasa yang paling kuat sandarannya: <strong>“Zahabaz-zama'u wabtallatil-'uruqu wa thabatal-ajru insya-Allah”</strong> "
           "(Telah hilang dahaga, telah basah urat-urat, dan telah tetap pahala, insya-Allah), <strong>HR Abu Daud no. 2357, hasan</strong>. "
           "Dibaca <strong>selepas</strong> menjamah air atau kurma. Hukumnya sunat; puasa tetap sah jika tidak dibaca.",
    sections=[
        ("doa", "Doa Berbuka Puasa (Rumi, Arab dan Maksud)",
         "".join(dc(P, RD[k][1], *RD[k][2:6], RD[k][6]) for k in ("doa-berbuka", "doa-berbuka-2"))
         + "<p>Lafaz panjang yang biasa didengar di Malaysia, “Allahumma laka sumtu <em>wa bika amantu</em> wa 'ala rizqika aftartu…”, mempunyai tambahan yang tidak ditemui dalam riwayat hadis. "
           "Maknanya baik dan boleh dibaca sebagai doa umum, tetapi jangan dinisbahkan kepada Nabi SAW.</p>"),
        ("bila", "Doa Berbuka Dibaca Sebelum atau Selepas Makan?",
         ul("Sebaik masuk Maghrib, baca <strong>Bismillah</strong> dan berbuka dengan kurma atau air.", "Kemudian baca <strong>Zahabaz-zama'u…</strong>. Maknanya, “telah hilang dahaga”, sesuai selepas minum.",
            "Sambung dengan doa peribadi, kemudian solat Maghrib dan makan.", ordered=True)
         + "<p>Masa menunggu berbuka juga masa berdoa: “Tiga orang yang tidak ditolak doanya: … orang yang berpuasa sehingga dia berbuka…”" + ref("HR At-Tirmizi, no. 3598; Ibnu Majah, no. 1752; dinilai hasan oleh At-Tirmizi") + ".</p>"),
        ("status", "Status Hadis Doa Berbuka Puasa",
         grade([("Zahabaz-zama'u wabtallatil-'uruqu…", "Abu Daud, no. 2357", HASAN), ("Allahumma laka sumtu wa 'ala rizqika aftartu", "Abu Daud, no. 2358 (mursal)", DHAIF),
                ("Tambahan “wa bika amantu”", "Tidak ditemui dalam riwayat", NOSRC)], head="Lafaz")),
        ("niat", "Niat Puasa Ramadan Harian dan Sebulan",
         "".join(dc(P, RD[k][1], *RD[k][2:6], RD[k][6]) for k in ("niat-harian", "niat-sebulan"))
         + f'<p>Dalam mazhab Syafi\'i, niat puasa Ramadan <strong>wajib pada setiap malam</strong>, antara Maghrib dan terbit fajar. Huraian: <a href="{NIAT_RAMADAN}">niat puasa Ramadan</a>.</p>'),
        ("sahur", "Doa Makan Sahur",
         f'<p>{SAHUR}. Baca Bismillah, makan walaupun seteguk air, dan perbanyakkan istighfar kerana waktu sahur dipuji dalam Al-Quran' + ref("Ali 'Imran 3:17") + ". "
         "Rasulullah SAW bersabda: “Bersahurlah kamu, kerana pada sahur itu ada keberkatan”" + ref("HR Al-Bukhari, no. 1923; Muslim, no. 1095") + f'. Semak <a href="{IMSAK}">waktu imsak negeri anda</a>.</p>'),
        ("sunnah", "Sunnah Ketika Berbuka",
         ul("<strong>Segerakan berbuka</strong> apabila masuk Maghrib" + ref("HR Al-Bukhari, no. 1957; Muslim, no. 1098") + ".",
            "Berbuka dengan <strong>rutab, kurma atau air</strong>" + ref("HR Abu Daud, no. 2356; At-Tirmizi, no. 696") + ".",
            "<strong>Beri makan orang berbuka</strong>; pahalanya seperti orang yang berpuasa itu" + ref("HR At-Tirmizi, no. 807") + ".",
            f'Waktu berbuka tepat: <a href="{BERBUKA}">jadual 2027 semua zon JAKIM</a>.')),
        ("orang-jamu", "Doa untuk Tuan Rumah yang Menjamu Berbuka",
         dc(P, "Doa kepada tuan rumah", "أَفْطَرَ عِنْدَكُمُ الصَّائِمُونَ وَأَكَلَ طَعَامَكُمُ الْأَبْرَارُ وَصَلَّتْ عَلَيْكُمُ الْمَلَائِكَةُ",
            "Aftara 'indakumus-sa'imun, wa akala ta'amakumul-abrar, wa sallat 'alaikumul-mala'ikah.",
            "Orang yang berpuasa telah berbuka di sisi kamu, orang yang baik telah memakan makanan kamu, dan para malaikat mendoakan kamu.", "HR Abu Daud, no. 3854",
            "Dibaca selepas dijamu berbuka di rumah orang.")),
    ],
    faq=[("Apakah doa berbuka puasa yang sahih?", "Zahabaz-zama'u wabtallatil-'uruqu wa thabatal-ajru insya-Allah (HR Abu Daud, no. 2357). Statusnya hasan, dan ia yang paling kuat antara lafaz doa berbuka."),
         ("Doa berbuka dibaca sebelum atau selepas makan?", "Selepas menjamah air atau kurma, kerana maknanya “telah hilang dahaga”. Mulakan suapan pertama dengan Bismillah."),
         ("Adakah doa berbuka puasa wajib?", "Tidak. Hukumnya sunat dan puasa tetap sah tanpanya."),
         ("Boleh baca Allahumma laka sumtu?", "Boleh sebagai doa umum. Sanad hadisnya mursal dan lemah (HR Abu Daud, no. 2358)."),
         ("Doa berbuka puasa ganti sama dengan puasa Ramadan?", "Sama. Doa berbuka tidak berbeza antara puasa Ramadan, ganti dan sunat; yang berbeza ialah niatnya.")],
    refs=["Sunan Abu Daud, no. 2356, 2357, 2358, 2454, 3854.", "Sunan At-Tirmizi, no. 696, 807, 3598; Sunan Ibnu Majah, no. 1752.", "Sahih Al-Bukhari, no. 1923, 1957; Sahih Muslim, no. 1095, 1098.", "Al-Quran: Ali 'Imran 3:17."],
    related=[(TPUASA, "Tarikh Puasa 2027", "Kiraan hari dan kalendar 30 hari"), (BERBUKA, "Waktu Berbuka Puasa 2027", "Kiraan detik dan jadual semua zon"), (BATAL, "Perkara Membatalkan Puasa", "Senarai dan yang tidak batal")])))

# 7 ---------------------------------------------------------------- REFRESH: niat ganti puasa / qada (existing URL)
P = "ilmx-qd"
NIAT_Q = ("نَوَيْتُ صَوْمَ غَدٍ عَنْ قَضَاءِ فَرْضِ رَمَضَانَ لِلّٰهِ تَعَالَى", "Nawaitu sauma ghadin 'an qada'i fardhi Ramadhana lillahi ta'ala.",
          "Sahaja aku berpuasa esok hari kerana qada fardu Ramadan kerana Allah Taala.")
CD, CDJS = countdown(P, START, "Ramadan 1448H", "🌙 Ramadan 1448H sudah bermula")
POSTS.append(("qada-puasa", b8(
    ns=P, url=QADA, published="2025-11-30", pubms="30 November 2025", js=CDJS,
    title="Niat Ganti Puasa Ramadan (Qada): Rumi, Arab & Cara",
    desc="Niat ganti puasa Ramadan dalam Arab, rumi dan maksud, waktu berniat, hukum gabung puasa ganti dengan Isnin Khamis, dan tarikh akhir qada sebelum 2027.",
    h1="Niat Ganti Puasa Ramadan (Qada)",
    img=img("niat-ganti-puasa", "Qada Puasa", "Niat Ganti Puasa", "Rumi, Arab, gabung niat & tarikh akhir", "قَضَاءُ رَمَضَانَ"),
    alt="Niat ganti puasa Ramadan dalam tulisan Arab, rumi dan maksud", refshort="Al-Quran, Sahih Al-Bukhari & Muslim, Al-Fiqh Al-Manhaji",
    lead="Lafaz niat, bila ia mesti dibuat, sama ada boleh digabung dengan puasa sunat, dan berapa hari lagi sebelum Ramadan menutup tempoh qada.",
    crumb=("Hukum", W + "search/label/Hukum"), about=["Niat ganti puasa", "Qada puasa Ramadan", "Puasa ganti dan sunat"],
    answer="Niat ganti puasa Ramadan: <strong>“Nawaitu sauma ghadin 'an qada'i fardhi Ramadhana lillahi ta'ala”</strong> (Sahaja aku berpuasa esok hari kerana qada fardu Ramadan kerana Allah Taala). "
           "Niat ini <strong>wajib dibuat pada waktu malam</strong>, antara Maghrib dan sebelum Subuh. Qada tahun ini perlu selesai sebelum <strong>8 Februari 2027</strong>.",
    sections=[
        ("niat", "Lafaz Niat Ganti Puasa (Rumi dan Arab)",
         dc(P, "Niat puasa ganti (qada) Ramadan", *NIAT_Q, "Lafaz niat mazhab Syafi'i; niat di dalam hati sudah memadai", "Ulang niat ini pada setiap malam sebelum hari qada.")
         + "<p>“Sesiapa yang tidak berniat puasa pada malam hari sebelum fajar, tiada puasa baginya.”" + ref("HR Abu Daud, no. 2454; At-Tirmizi, no. 730") + " Hadis ini terpakai bagi puasa fardu, termasuk qada. "
           "<strong>Terlupa niat pada waktu malam bermakna hari itu tidak dikira sebagai qada.</strong></p>"),
        ("tarikh-akhir", "Tarikh Akhir Ganti Puasa Sebelum Ramadan 2027", CD
         + f'<p>Hari terakhir untuk qada ialah <strong>29 Syaaban 1448H, Ahad, 7 Februari 2027</strong>, dengan andaian <a href="{TPUASA}">1 Ramadan pada 8 Februari 2027</a>. '
           "Aisyah RA mengqada puasanya pada bulan Syaaban" + ref("HR Al-Bukhari, no. 1950; Muslim, no. 1146") + ", jadi qada di hujung tempoh dibolehkan, tetapi lebih selamat disegerakan.</p>"),
        ("gabung", "Boleh Gabung Puasa Ganti dan Puasa Sunat Isnin Khamis?",
         "<p><strong>Niatkan qada, dan lakukan pada hari Isnin atau Khamis.</strong> Puasa qada anda sah. Ulama mazhab Syafi'i seperti Ar-Ramli berpendapat pahala puasa sunat hari itu turut diharapkan kerana puasa berlaku pada hari tersebut. "
         "Sebahagian ulama lain berpendapat hanya qada yang dikira.</p>"
         + table(["Situasi", "Niat", "Kedudukan"], [
             ["Ganti + Isnin/Khamis", "Niat qada", "Qada sah; diharapkan pahala sunat hari itu"],
             ["Ganti + puasa enam Syawal", "Niat qada", "Qada sah; asal pahala puasa enam diharapkan, tetapi yang sempurna ialah mengasingkannya"],
             ["Ganti + Arafah/Asyura", "Niat qada", "Qada sah; diharapkan pahala hari itu"],
             ["Hanya niat sunat", "Niat sunat", "<strong>Tidak melangsaikan qada</strong>"]])),
        ("fidyah", "Siapa Perlu Qada, Siapa Perlu Fidyah?",
         table(["Sebab tertinggal puasa", "Qada", "Fidyah"], [
             ["Haid, nifas, musafir, sakit yang boleh sembuh", "Ya", "Tidak"], ["Mengandung atau menyusu, bimbang diri sendiri", "Ya", "Tidak"],
             ["Mengandung atau menyusu, bimbang anak sahaja", "Ya", "Ya"], ["Melewatkan qada melepasi Ramadan tanpa uzur", "Ya", "Ya, mengikut bilangan tahun"],
             ["Terlalu tua atau sakit tiada harapan sembuh", "Tidak", "Ya"]])
         + "<p>Dalil: “…maka (wajiblah dia berpuasa) sebanyak hari yang ditinggalkan itu pada hari-hari yang lain.”" + ref("Al-Baqarah 2:184") + "</p>"
         + f'<p>Kira bayaran di <a href="{FIDYAH_KALK}">kalkulator fidyah</a>. Hutang bertahun-tahun: <a href="{HUTANG}">panduan hutang puasa lama</a>.</p>'),
        ("peraturan", "Peraturan Puasa Ganti",
         ul("Tidak wajib berturut-turut; boleh berselang.", "<strong>Tidak boleh dibatalkan sesuka hati</strong> setelah bermula, kerana ia puasa wajib. Berbeza dengan puasa sunat.",
            "Tidak sah pada hari yang diharamkan: 1 Syawal, 10 Zulhijjah dan hari Tasyrik (11, 12, 13 Zulhijjah).", "Harus dibuat selepas Nisfu Syaaban; larangan hanya untuk puasa sunat mutlak.",
            f'Doa berbuka sama seperti biasa: <a href="{DOA_BUKA}">doa berbuka puasa</a>.')),
    ],
    faq=[("Apakah niat ganti puasa Ramadan dalam rumi?", "Nawaitu sauma ghadin 'an qada'i fardhi Ramadhana lillahi ta'ala."),
         ("Boleh niat puasa ganti selepas Subuh?", "Tidak. Qada ialah puasa wajib, maka niat mesti dibuat pada waktu malam sebelum terbit fajar."),
         ("Boleh gabung puasa ganti dan puasa Isnin?", "Niatkan qada dan lakukan pada hari Isnin. Qada sah, dan menurut sebahagian ulama Syafi'i pahala sunat hari itu turut diharapkan."),
         ("Bila tarikh akhir ganti puasa sebelum Ramadan 2027?", "Ahad, 7 Februari 2027, jika 1 Ramadan diisytiharkan pada 8 Februari 2027."),
         ("Lupa bilangan hari puasa yang ditinggalkan, bagaimana?", "Ambil jumlah yang diyakini mencukupi. Jika ragu antara 6 dan 8 hari, qada 8 hari.")],
    refs=["Al-Quran: Al-Baqarah 2:184, 2:185.", "Sahih Al-Bukhari, no. 1950; Sahih Muslim, no. 1146.", "Sunan Abu Daud, no. 2454; Sunan At-Tirmizi, no. 730.", "Mustafa Al-Khin et al., Al-Fiqh Al-Manhaji, Kitab As-Siyam.", "Ar-Ramli, Nihayah Al-Muhtaj, bab puasa sunat."],
    related=[(HUTANG, "Hutang Puasa Bertahun-tahun", "Qada dan fidyah berganda"), (FIDYAH_KALK, "Kalkulator Fidyah", "Kira cupak dan ringgit"), (NISFU, "Nisfu Syaaban 2027", "Tarikh dan amalan")])))

if __name__ == "__main__":
    write(POSTS)
