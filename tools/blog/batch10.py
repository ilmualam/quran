"""Batch 10: Jumaat, Subuh, Aidiladha, Arafah, Awal Muharram 1449H and Maulidur Rasul 2027 for www.ilmualam.com. All NEW.
Keyword research (Ubersuggest, Malaysia/Malay, Dec 2026, searches a month / difficulty):
  solat-jumaat: solat jumaat 8,100 / 20; niat 14,800 / 18; pukul berapa 5,400 / 12; syarat sah 1,900 / 21.   cara-solat-subuh: 8,100 / 26.
  takbir-raya-haji: 9,900 / 18; berapa hari 880.   solat-sunat-aidiladha: 8,100 / 20.   puasa-arafah: niat 2,400 / 15; with ganti 1,300 / 17.
  awal-muharram-2027: the 2026 term had 40,500 / 10.   maulidur-rasul-2027: the 2026 term had 49,500 / 16.
Same rules as batch9 (DATE is the planned publishing day). Dates are JAKIM's; check the Aidiladha, Muharram and Maulid posts against the
official announcement before their day.
Publish: schedule out/<slug>.html in Blogger, or PYTHONPATH=tools python3 tools/blog/apply_new.py batch10 [--dry]."""
import datetime as dt
from gen import write, Q
from cards import card as img
from batch3 import ul, ref, dc, table
import batch8 as B
import batch9 as N
from batch9 import day, permalink, check
from batch8 import W, ms, KL
import ibadah2 as I2
import ramadan as R
import solat as SL

DATE = {"solat-jumaat": "2027-03-15", "cara-solat-subuh": "2027-03-22", "takbir-raya-haji": "2027-04-05", "solat-sunat-aidiladha": "2027-04-07",
        "puasa-arafah": "2027-04-12", "awal-muharram-2027": "2027-04-26", "maulidur-rasul-2027": "2027-06-21"}
SHORT = {"solat-jumaat": "Solat Jumaat", "cara-solat-subuh": "Cara Solat Subuh", "takbir-raya-haji": "Takbir Raya Haji", "solat-sunat-aidiladha": "Solat Aidiladha",
         "puasa-arafah": "Puasa Arafah", "awal-muharram-2027": "Awal Muharram", "maulidur-rasul-2027": "Maulidur Rasul"}
NEW = {s: (SHORT[s], permalink(s, d)) for s, d in DATE.items()}
WHEN = {s: f"{d}T08:00:00+08:00" for s, d in DATE.items()}
JUMAAT, SUBUH, TAKBIRHAJI, AIDILADHA, ARAFAH, MUHARRAM, MAULID = (NEW[k][1] for k in DATE)
WAKTU, BELAJAR, HAJI, KALENDAR = Q + "waktu-solat/", Q + "belajar-solat/", Q + "haji-umrah/", Q + "kalendar-hijrah/"
ARF, HAJ, TSY, MUH, MLD = dt.date(2027, 5, 16), dt.date(2027, 5, 17), dt.date(2027, 5, 20), dt.date(2027, 6, 6), dt.date(2027, 8, 15)
YR = R.official("WLY01", 2027)
for d_, h_ in [(ARF, "1448-12-09"), (HAJ, "1448-12-10"), (TSY, "1448-12-13"), (MUH, "1449-01-01"), (MLD, "1449-03-12")]:
    assert YR["h"][(d_ - dt.date(2027, 1, 1)).days] == h_, d_


def t(z, d, i):
    return SL.hm(R.official(z, 2027)["t"][(d - dt.date(2027, 1, 1)).days][i])


POSTS = []
SYAFII = "Lafaz niat mazhab Syafi'i; niat di dalam hati sudah memadai"
RUMI = "Rumi ialah alat bantu sebutan; rujuk guru untuk sebutan Arab yang tepat."
KALNOTE = "Tarikh mengikut takwim JAKIM dan tertakluk kepada pengisytiharan rasmi. Semak cuti umum dengan pekeliling negeri atau majikan anda."


def new(slug, **k):
    d = DATE[slug]
    k.setdefault("crumb", ("Ibadah", W + "search/label/Ibadah"))
    k.setdefault("badges", ["Dalil Al-Quran & Hadis", "Mazhab Syafi'i", "Rujukan Dinyatakan"])
    POSTS.append((slug, B.b8(url=NEW[slug][1], published=d, pubms=day(d), modified=d, modms=day(d), **k)))


# 1 ---------------------------------------------------------------- Solat Jumaat
P = "ilmx-sj"
FRI = [dt.date(2027, m, x) for m, x in [(2, 12), (5, 14), (8, 13), (11, 5)]]
assert all(f.weekday() == 4 for f in FRI)
ZON = [("Kuala Lumpur", "WLY01"), ("Johor Bahru", "JHR02"), ("Pulau Pinang", "PNG01"), ("Kota Bharu", "KTN01"), ("Kuching", "SWK08"), ("Kota Kinabalu", "SBH07")]
JN = "أُصَلِّي فَرْضَ الْجُمُعَةِ رَكْعَتَيْنِ مُسْتَقْبِلَ الْقِبْلَةِ أَدَاءً {}لِلّٰهِ تَعَالَى"
new("solat-jumaat", ns=P,
    title="Solat Jumaat: Niat, Pukul Berapa, Rakaat & Syarat Sah",
    desc="Niat solat Jumaat makmum dan imam (rumi), pukul berapa solat Jumaat, bilangan rakaat, syarat sah dan wajib, rukun khutbah, serta hukum jika terlambat.",
    h1="Solat Jumaat: Niat, Waktu, Rakaat & Syarat",
    img=img("solat-jumaat", "Panduan Solat", "Solat Jumaat", "Niat, waktu, rakaat dan syarat sah", "صَلَاةُ الْجُمُعَةِ"),
    alt="Panduan solat Jumaat: niat, waktu, rakaat dan syarat sah", refshort="Al-Quran, Sahih Al-Bukhari & Muslim, Al-Fiqh Al-Manhaji",
    lead="Lafaz niat, waktu masuk mengikut bandar, dan jawapan ringkas untuk situasi seperti terlambat, musafir atau bekerja syif.",
    about=["Solat Jumaat", "Niat solat Jumaat", "Khutbah Jumaat"],
    answer="Solat Jumaat ialah <strong>2 rakaat</strong> berjemaah selepas dua khutbah, pada <strong>waktu Zohor hari Jumaat</strong>, kira-kira 1.05 hingga 1.30 tengah hari di Semenanjung dan lebih awal di Sabah dan Sarawak. "
           "Niat makmum: <strong>“Usolli fardhal-Jumu'ati rak'ataini mustaqbilal-qiblati ada'an makmuman lillahi ta'ala”</strong>. Ia fardu ain bagi lelaki Muslim yang baligh, berakal, sihat dan bermukim.",
    sections=[
        ("niat", "Niat Solat Jumaat",
         dc(P, "Niat sebagai makmum", JN.format("مَأْمُومًا "), "Usolli fardhal-Jumu'ati rak'ataini mustaqbilal-qiblati ada'an makmuman lillahi ta'ala.", "Sahaja aku solat fardu Jumaat dua rakaat menghadap kiblat, tunai sebagai makmum kerana Allah Taala.", SYAFII)
         + dc(P, "Niat sebagai imam", JN.format("إِمَامًا "), "Usolli fardhal-Jumu'ati rak'ataini mustaqbilal-qiblati ada'an imaman lillahi ta'ala.", "Sahaja aku solat fardu Jumaat dua rakaat menghadap kiblat, tunai sebagai imam kerana Allah Taala.", SYAFII)
         + "<p>Dalam solat Jumaat, makmum <strong>wajib</strong> berniat mengikut imam dan imam wajib berniat menjadi imam.</p>"),
        ("waktu", "Solat Jumaat Pukul Berapa?",
         "<p>Waktu Jumaat sama dengan waktu Zohor. Khutbah biasanya bermula beberapa minit selepas azan dan solat didirikan kira-kira 20 hingga 30 minit kemudian.</p>"
         + table(["Bandar"] + [" ".join(ms(f, False).split()[:2]) for f in FRI], [[n] + [t(z, f, 3) for f in FRI] for n, z in ZON])
         + f'<p>Sumber: jadual JAKIM 2027. Waktu hari ini untuk zon anda: <a href="{WAKTU}">waktu solat</a>.</p>'),
        ("syarat", "Syarat Wajib dan Syarat Sah Solat Jumaat",
         table(["Syarat wajib", "Syarat sah"], [["Islam, baligh, berakal", "Dalam waktu Zohor"], ["Lelaki", "Didahului dua khutbah"], ["Sihat dan tiada uzur", "Berjemaah, sekurang-kurangnya 40 orang yang memenuhi syarat (pendapat muktamad Syafi'i)"], ["Bermukim atau bermastautin", "Didirikan di kawasan penempatan"]])
         + "<p>“Jumaat ialah hak yang wajib ke atas setiap Muslim secara berjemaah kecuali empat golongan: hamba, wanita, kanak-kanak atau orang sakit.”" + ref("HR Abu Daud, no. 1067") + " Wanita dan musafir yang menunaikan Jumaat tidak perlu solat Zohor lagi.</p>"),
        ("khutbah", "Rukun Khutbah dan Adab Mendengarnya",
         ul("Memuji Allah dalam kedua-dua khutbah.", "Berselawat ke atas Nabi SAW dalam kedua-dua khutbah.", "Berwasiat dengan takwa dalam kedua-dua khutbah.", "Membaca ayat Al-Quran dalam salah satu khutbah.", "Mendoakan orang beriman dalam khutbah kedua.", ordered=True)
         + "<p>“Jika engkau berkata kepada rakanmu ‘diam’ ketika imam berkhutbah, engkau telah lagha.”" + ref("HR Al-Bukhari, no. 934; Muslim, no. 851") + " Simpan telefon. Jika masuk ketika khutbah, tetap solat tahiyatul masjid dua rakaat yang ringkas" + ref("HR Muslim, no. 875") + ".</p>"),
        ("lambat", "Terlambat Solat Jumaat, Apa Perlu Dibuat?",
         table(["Situasi", "Tindakan"], [["Sempat rukuk rakaat kedua bersama imam", "Dapat Jumaat. Tambah <strong>1 rakaat</strong> selepas salam imam"], ["Masuk selepas rukuk rakaat kedua", "Niat Jumaat mengikut imam, tetapi sempurnakan sebagai <strong>Zohor 4 rakaat</strong>"], ["Terlepas terus", "Solat <strong>Zohor 4 rakaat</strong>"]])
         + "<p>Asasnya hadis tentang orang yang mendapat satu rakaat Jumaat" + ref("HR Ibnu Majah, no. 1121") + ". Meninggalkan tiga Jumaat kerana meremehkannya diberi amaran keras" + ref("HR Abu Daud, no. 1052") + ".</p>"),
        ("sunnah", "Sunnah Hari Jumaat",
         ul("Mandi sunat, memakai pakaian bersih dan wangian" + ref("HR Al-Bukhari, no. 877, 883") + ".", f'Membaca <a href="{Q}surah-al-kahfi/">Surah Al-Kahfi</a>.', "Banyakkan selawat dan datang awal ke masjid.", "Berdoa pada waktu mustajab hari Jumaat" + ref("HR Al-Bukhari, no. 935; Muslim, no. 852") + ".",
            "Imam sunat membaca Al-Jumu'ah dan Al-Munafiqun, atau Al-A'la dan Al-Ghasyiyah" + ref("HR Muslim, no. 877, 878") + ".", "Solat sunat selepas Jumaat" + ref("HR Muslim, no. 881") + ".")),
    ],
    faq=[("Solat Jumaat berapa rakaat?", "Dua rakaat, dikerjakan berjemaah selepas dua khutbah."),
         ("Solat Jumaat pukul berapa?", "Apabila masuk waktu Zohor, kira-kira 1.05 hingga 1.30 tengah hari di Semenanjung, bergantung pada zon dan tarikh."),
         ("Berapa minimum jemaah solat Jumaat?", "40 orang menurut pendapat muktamad mazhab Syafi'i. Mazhab lain mempunyai bilangan yang berbeza."),
         ("Wajibkah wanita solat Jumaat?", "Tidak wajib. Jika hadir, solatnya sah dan tidak perlu solat Zohor."),
         ("Perlukah solat Zohor selepas solat Jumaat?", "Tidak, jika Jumaat itu sah. Solat Zohor hanya bagi yang terlepas atau tidak cukup satu rakaat.")],
    refs=["Al-Quran: Al-Jumu'ah 62:9.", "Sahih Al-Bukhari, no. 877, 883, 934, 935.", "Sahih Muslim, no. 851, 852, 875, 877, 878, 881.", "Sunan Abu Daud, no. 1052, 1067; Sunan Ibnu Majah, no. 1121.", "Mustafa Al-Khin et al., Al-Fiqh Al-Manhaji, solat Jumaat.", "Jadual waktu solat JAKIM 2027."],
    disclaimer=RUMI,
    related=[(W + "2026/09/salam-jumaat-ucapan-maksud-hukum.html", "Ucapan Salam Jumaat", "Maksud dan hukum"), (WAKTU, "Waktu Solat Hari Ini", "Semua zon JAKIM"), (Q + "surah-al-kahfi/", "Surah Al-Kahfi", "Rumi, Arab dan terjemahan")])

# 2 ---------------------------------------------------------------- Cara solat Subuh
P = "ilmx-ss"
SB = I2.SOLAT5[0]
assert SB[0] == "subuh"


def steps(rk):
    out = ""
    for sid, r in I2.solat_steps(2, True):
        if r != rk:
            continue
        title, how, ar, ru, mn, src = I2.BACAAN[sid]
        if sid == "niat":
            ar, ru, mn = SB[3], SB[4], SB[5]
        out += f"<h3>{title}</h3><p>{how}</p>" + (dc(P, title, ar, ru, mn, src) if isinstance(ar, str) and ar else f'<p><a href="{Q}surah-{ {1: "al-fatihah", 103: "al-asr", 112: "al-ikhlas"}[ar[1]] }/">Buka bacaan penuh dengan audio</a>.</p>' if ar else "")
    return out


new("cara-solat-subuh", ns=P,
    title="Cara Solat Subuh 2 Rakaat: Niat, Bacaan & Doa Qunut",
    desc="Cara solat Subuh langkah demi langkah dalam rumi: niat, bacaan setiap pergerakan, doa qunut, waktu Subuh, sunat sebelum Subuh dan jika terlewat bangun.",
    h1="Cara Solat Subuh: Panduan 2 Rakaat",
    img=img("cara-solat-subuh", "Panduan Solat", "Cara Solat Subuh", "Niat, bacaan rumi dan doa qunut", "صَلَاةُ الصُّبْحِ"),
    alt="Cara solat Subuh dua rakaat dengan niat, bacaan dan doa qunut", refshort="Sahih Al-Bukhari & Muslim, Sunan Abu Daud, Al-Fiqh Al-Manhaji",
    lead="Setiap pergerakan mengikut turutan, dengan bacaan rumi dan maksud. Sesuai untuk yang baru belajar atau mahu membetulkan bacaan.",
    about=["Solat Subuh", "Niat solat Subuh", "Doa qunut"],
    answer="Solat Subuh ada <strong>2 rakaat</strong>: niat dan takbiratul ihram, Al-Fatihah dan surah, rukuk, iktidal, dua sujud, kemudian ulang pada rakaat kedua dengan <strong>doa qunut selepas iktidal</strong>, tahiyat akhir dan salam. "
           f"Niat: <strong>“{SB[4].rstrip('.')}”</strong>. Waktunya dari terbit fajar hingga terbit matahari.",
    sections=[
        ("satu", "Rakaat Pertama Solat Subuh", steps(1)),
        ("dua", "Rakaat Kedua Solat Subuh (dengan Qunut)", steps(2)),
        ("qunut", "Jika Terlupa Doa Qunut",
         "<p>Qunut Subuh ialah <strong>sunat ab'adh</strong> dalam mazhab Syafi'i. Jika terlupa dan dahi sudah menyentuh tempat sujud, jangan kembali. Sunat <strong>sujud sahwi dua kali sebelum salam</strong>. Solat tetap sah. "
         f'Belum hafal? Lihat <a href="{W}2020/06/bacaan-doa-qunut-subuh-rumi-nazilah.html">doa qunut rumi</a>. Jika imam tidak berqunut kerana mazhabnya, ikut imam.</p>'),
        ("waktu", "Waktu Solat Subuh dan Jika Terlewat Bangun",
         table(["Situasi", "Tindakan"], [["Bangun sebelum terbit matahari", "Solat segera. Sempat satu rakaat sebelum terbit matahari dikira dalam waktu (HR Al-Bukhari, no. 579; Muslim, no. 608)"], ["Bangun selepas terbit matahari kerana tertidur", "Qada sebaik sedar; tidak berdosa jika bukan cuai (HR Al-Bukhari, no. 597; Muslim, no. 684)"], ["Sengaja melewatkan hingga habis waktu", "Berdosa; wajib taubat dan qada segera"]])
         + f'<p>Semak <a href="{WAKTU}">waktu Subuh dan syuruk hari ini</a>. Azan Subuh di Kuala Lumpur pada 22 Mac 2027: {t("WLY01", dt.date(2027, 3, 22), 1)}.</p>'),
        ("sunat", "Solat Sunat Sebelum Subuh",
         "<p>“Dua rakaat fajar lebih baik daripada dunia dan seisinya.”" + ref("HR Muslim, no. 725") + " Baca Al-Kafirun dan Al-Ikhlas" + ref("HR Muslim, no. 726") + ".</p>"
         + dc(P, "Niat sunat Subuh (qabliyyah)", "أُصَلِّي سُنَّةَ الصُّبْحِ رَكْعَتَيْنِ قَبْلِيَّةً لِلّٰهِ تَعَالَى", "Usolli sunnatas-subhi rak'ataini qabliyyatan lillahi ta'ala.", "Sahaja aku solat sunat sebelum Subuh dua rakaat kerana Allah Taala.", SYAFII)),
        ("kelebihan", "Kelebihan Solat Subuh Berjemaah",
         ul("Seperti berqiyam sepanjang malam, jika Isyak juga berjemaah" + ref("HR Muslim, no. 656") + ".", "Berada dalam jaminan Allah" + ref("HR Muslim, no. 657") + ".", "Disaksikan malaikat malam dan siang" + ref("Al-Isra' 17:78; HR Al-Bukhari, no. 648") + ".")),
    ],
    faq=[("Solat Subuh berapa rakaat?", "Dua rakaat fardu, dan sunat didahului dua rakaat qabliyyah."),
         ("Apakah niat solat Subuh?", SB[4]),
         ("Wajibkah membaca doa qunut Subuh?", "Tidak wajib. Ia sunat ab'adh dalam mazhab Syafi'i; jika tertinggal, sunat sujud sahwi."),
         ("Boleh solat Subuh pukul 7 pagi?", "Boleh jika belum terbit matahari di zon anda. Selepas syuruk, ia menjadi qada."),
         ("Bacaan solat Subuh dikuatkan atau perlahan?", "Imam dan yang solat sendirian sunat menguatkan bacaan Al-Fatihah dan surah pada kedua-dua rakaat.")],
    refs=["Al-Quran: Al-Isra' 17:78.", "Sahih Al-Bukhari, no. 579, 597, 648, 756.", "Sahih Muslim, no. 608, 656, 657, 684, 725, 726.", "Sunan Abu Daud, no. 1425; Sunan At-Tirmizi, no. 464 (lafaz qunut).", "Mustafa Al-Khin et al., Al-Fiqh Al-Manhaji, Kitab As-Solat."],
    disclaimer=RUMI,
    related=[(BELAJAR, "Belajar Solat 5 Waktu", "Panduan interaktif"), (W + "2026/04/doa-selepas-subuh-untuk-rezeki.html", "Doa Selepas Subuh", "Amalan rezeki"), (W + "2026/04/cara-solat-qada.html", "Cara Solat Qada", "Niat dan turutan")])

# 3 ---------------------------------------------------------------- Takbir raya haji
P = "ilmx-th"
new("takbir-raya-haji", ns=P,
    title="Takbir Raya Haji 2027: Lafaz Rumi & Berapa Hari",
    desc="Takbir raya haji lengkap dalam rumi, Arab dan maksud, bila mula dan tamat pada 2027, berapa hari, serta beza takbir Aidiladha dengan Aidilfitri.",
    h1="Takbir Raya Haji (Aidiladha) 2027",
    img=img("takbir-raya-haji", "Aidiladha 1448H", "Takbir Raya Haji", "Lafaz penuh, bila mula dan berapa hari", "اللّٰهُ أَكْبَرُ"),
    alt="Lafaz takbir raya haji rumi dan tempoh bertakbir", refshort="Al-Quran, Sahih Al-Bukhari & Muslim, Al-Majmu'",
    lead="Lafaz yang boleh dibaca terus, jadual hari bertakbir pada 2027, dan sebab takbir raya haji lebih panjang tempohnya.",
    about=["Takbir raya haji", "Takbir Aidiladha", "Hari Tasyrik"],
    answer=f"Takbir raya haji selepas solat berlangsung <strong>5 hari</strong>: dari <strong>Subuh 9 Zulhijjah ({ms(ARF)})</strong> hingga <strong>Asar 13 Zulhijjah ({ms(TSY)})</strong>, iaitu selepas 23 solat fardu. "
           "Takbir bebas pada bila-bila masa bermula Maghrib malam raya hingga imam memulakan solat sunat Aidiladha.",
    sections=[
        ("lafaz", "Lafaz Takbir Raya Haji: Arab, Rumi dan Maksud",
         "".join(dc(P, f"Bahagian {i}", x[0], x[1], x[2], "Lafaz takbir yang diamalkan dalam mazhab Syafi'i") for i, x in enumerate([B.TK1, B.TK2, B.TK3, B.TK4, B.TK5], 1))
         + f'<p>Lafaznya sama dengan <a href="{B.TAKBIR}">takbir raya Aidilfitri</a>. Yang berbeza ialah tempohnya.</p>'),
        ("hari", "Takbir Raya Haji Berapa Hari? Jadual 2027",
         table(["Tarikh", "Hijrah", "Takbir selepas solat"], [[ms(ARF + dt.timedelta(i)), f"{9 + i} Zulhijjah", ["Mula selepas Subuh (Hari Arafah)", "Semua solat fardu (Hari Raya Aidiladha)", "Semua solat fardu", "Semua solat fardu", "Tamat selepas Asar"][i]] for i in range(5)])
         + "<p>Tempoh ini bagi yang <strong>tidak mengerjakan haji</strong>. Bagi jemaah haji, takbir selepas solat bermula Zohor 10 Zulhijjah kerana sebelumnya mereka bertalbiah.</p>"),
        ("jenis", "Dua Jenis Takbir pada Aidiladha",
         table(["Jenis", "Waktu", "Cara"], [["Mursal (bebas)", f"Maghrib {ms(ARF)} hingga imam mula solat raya {ms(HAJ)}", "Di rumah, jalan, masjid"], ["Muqayyad (terikat)", "Selepas setiap solat fardu, 9 hingga 13 Zulhijjah", "Sebaik selepas salam, sebelum zikir"]])
         + "<p>Dalil: “Dan sebutlah nama Allah dalam beberapa hari yang tertentu”" + ref("Al-Baqarah 2:203") + ". Hari Tasyrik ialah hari makan, minum dan mengingati Allah" + ref("HR Muslim, no. 1141") + ".</p>"),
        ("beza", "Beza Takbir Raya Haji dan Takbir Raya Puasa",
         table(["", "Aidilfitri", "Aidiladha"], [["Takbir selepas solat", "Tiada takbir khusus", "Ada, 9 hingga 13 Zulhijjah"], ["Tamat", "Imam mula solat raya", "Asar 13 Zulhijjah"], ["Lafaz", "Sama", "Sama"]])),
        ("hukum", "Hukum dan Situasi Lazim",
         ul("Hukumnya <strong>sunat</strong> bagi lelaki dan perempuan.", "Terlupa takbir selepas salam: baca apabila teringat selagi belum lama.", "Solat sendirian, solat qada dan solat sunat dalam tempoh ini juga sunat diikuti takbir.", "Makmum masbuk bertakbir selepas menyempurnakan solatnya.", "Wanita haid boleh bertakbir kerana ia zikir.")),
    ],
    faq=[("Takbir raya haji berapa hari?", "Lima hari bagi takbir selepas solat: 9 hingga 13 Zulhijjah."),
         ("Bila mula takbir raya haji 2027?", f"Selepas solat Subuh {ms(ARF)} bagi takbir selepas solat, dan selepas Maghrib hari yang sama bagi takbir bebas."),
         ("Bila tamat takbir raya haji 2027?", f"Selepas solat Asar {ms(TSY)}, iaitu 13 Zulhijjah 1448H."),
         ("Adakah lafaz takbir Aidiladha berbeza dengan Aidilfitri?", "Tidak. Lafaznya sama; tempoh dan waktunya yang berbeza."),
         ("Takbir dahulu atau zikir selepas solat dahulu?", "Takbir dahulu, kemudian zikir dan doa seperti biasa.")],
    refs=["Al-Quran: Al-Baqarah 2:203; Al-Hajj 22:28.", "Sahih Muslim, no. 1141, 1218.", "Imam An-Nawawi, Al-Majmu' Syarh Al-Muhadzdzab, bab takbir.", "Mustafa Al-Khin et al., Al-Fiqh Al-Manhaji, solat dua hari raya.", "Takwim JAKIM 1448H."],
    disclaimer=RUMI + " " + KALNOTE,
    related=[(B.TAKBIR, "Takbir Raya Aidilfitri", "Lafaz dan adab"), (B.SOLATRAYA, "Solat Sunat Aidilfitri", "7 dan 5 takbir"), (HAJI, "Panduan Haji & Umrah", "Rukun, wajib dan doa")])

# 4 ---------------------------------------------------------------- Solat sunat Aidiladha
P = "ilmx-sa"
new("solat-sunat-aidiladha", ns=P,
    title="Solat Sunat Aidiladha: Niat, Cara 7 & 5 Takbir (2027)",
    desc="Niat solat sunat Aidiladha makmum, imam dan sendirian dalam rumi, cara 7 dan 5 takbir, waktu solat raya haji 2027, sunnah sebelum solat dan masa korban.",
    h1="Solat Sunat Aidiladha: Niat & Cara",
    img=img("solat-sunat-aidiladha", "Aidiladha 1448H", "Solat Sunat Aidiladha", "Niat, 7 & 5 takbir, waktu dan korban", "صَلَاةُ عِيدِ الْأَضْحٰى"),
    alt="Panduan solat sunat Aidiladha: niat, tujuh dan lima takbir", refshort="Sahih Al-Bukhari & Muslim, Sunan Abu Daud & At-Tirmizi",
    lead="Niat, turutan takbir, dan perkara yang berbeza daripada solat raya puasa: sarapan selepas solat dan korban selepas khutbah.",
    about=["Solat sunat Aidiladha", "Niat solat raya haji", "Waktu korban"],
    answer=f"Solat sunat Aidiladha ialah <strong>2 rakaat</strong>: <strong>7 takbir tambahan</strong> pada rakaat pertama dan <strong>5</strong> pada rakaat kedua. Niat makmum: <strong>“Usalli sunnata 'idil-adha rak'ataini ma'muman lillahi ta'ala”</strong>. "
           f"Pada 2027, Aidiladha dijangka <strong>{ms(HAJ)}</strong>.",
    sections=[
        ("niat", "Niat Solat Sunat Aidiladha",
         "".join(dc(P, tt, a.replace("الْفِطْرِ", "الْأَضْحٰى"), r.replace("fitri", "adha"), m.replace("Aidilfitri", "Aidiladha"), SYAFII) for tt, a, r, m in B.NIAT_SR)),
        ("cara", "Cara Solat Sunat Aidiladha",
         ul("Takbiratul ihram bersama niat, kemudian doa iftitah.", "<strong>7 takbir</strong> dengan mengangkat tangan; baca tasbih antara setiap takbir.", "Al-Fatihah dan surah (sunat Qaf atau Al-A'la), rukuk hingga dua sujud.",
            "Bangkit ke rakaat kedua, kemudian <strong>5 takbir</strong> dengan tasbih di antaranya.", "Al-Fatihah dan surah (sunat Al-Qamar atau Al-Ghasyiyah), sempurnakan hingga salam.", "Dengar khutbah.", ordered=True)
         + dc(P, "Bacaan antara takbir", *B.TASBIH, "Dianjurkan ulama mazhab Syafi'i")
         + "<p>Dalil takbir" + ref("HR Abu Daud, no. 1149, 1151; At-Tirmizi, no. 536") + "; bacaan surah" + ref("HR Muslim, no. 878, 891") + ". Terlupa takbir tambahan tidak membatalkan solat dan tidak perlu sujud sahwi.</p>"),
        ("waktu", "Waktu Solat Raya Haji 2027",
         f"<p>Dari terbit matahari hingga masuk Zohor 10 Zulhijjah. Di Kuala Lumpur pada {ms(HAJ)}: syuruk <strong>{t('WLY01', HAJ, 2)}</strong>, Zohor <strong>{t('WLY01', HAJ, 3)}</strong>. "
         "Sunat dilewatkan hingga matahari naik setinggi tombak (kira-kira 15 hingga 28 minit selepas syuruk). Solat Aidiladha sunat diawalkan supaya ada masa untuk korban. Semak masa rasmi masjid anda.</p>"),
        ("sunnah", "Sunnah Sebelum dan Selepas Solat",
         ul("<strong>Jangan makan sebelum solat</strong>; makan selepas pulang" + ref("HR At-Tirmizi, no. 542") + ". Ini berlawanan dengan Aidilfitri.", "Mandi sunat, pakaian terbaik dan wangian.", "Pergi dan balik melalui jalan berbeza" + ref("HR Al-Bukhari, no. 986") + ".",
            f'Bertakbir. Lihat <a href="{TAKBIRHAJI}">lafaz takbir raya haji</a>.', "Wanita, termasuk yang haid, digalakkan hadir mendengar khutbah" + ref("HR Al-Bukhari, no. 974; Muslim, no. 890") + ".")),
        ("korban", "Bila Boleh Mula Menyembelih Korban?",
         "<p>Selepas berlalu kadar solat raya dan dua khutbah yang ringkas, hingga terbenam matahari 13 Zulhijjah. “Sesiapa yang menyembelih sebelum solat, ia hanyalah daging untuk keluarganya dan bukan ibadah korban”" + ref("HR Al-Bukhari, no. 5545; Muslim, no. 1961") + ".</p>"),
        ("beza", "Beza dengan Solat Aidilfitri",
         table(["", "Aidilfitri", "Aidiladha"], [["Lafaz niat", "'idil-fitri", "'idil-adha"], ["Makan", "Sebelum solat", "Selepas solat"], ["Masa solat", "Dilewatkan sedikit", "Diawalkan"], ["Selepas solat", "Ziarah", "Korban"]])
         + f'<p>Panduan raya puasa: <a href="{B.SOLATRAYA}">solat sunat Aidilfitri</a>.</p>'),
    ],
    faq=[("Apakah niat solat sunat Aidiladha?", "Usalli sunnata 'idil-adha rak'ataini ma'muman lillahi ta'ala bagi makmum."),
         ("Berapa takbir solat Aidiladha?", "Tujuh takbir tambahan pada rakaat pertama dan lima pada rakaat kedua."),
         ("Bila Hari Raya Haji 2027?", f"Dijangka {ms(HAJ)}, tertakluk kepada pengisytiharan rasmi."),
         ("Boleh solat Aidiladha di rumah?", "Boleh, sendirian atau berjemaah. Khutbah tidak perlu jika solat sendirian."),
         ("Boleh makan sebelum solat raya haji?", "Boleh, tetapi sunnahnya menunggu hingga selepas solat.")],
    refs=["Sahih Al-Bukhari, no. 974, 986, 5545.", "Sahih Muslim, no. 878, 890, 891, 1961.", "Sunan Abu Daud, no. 1149, 1151; Sunan At-Tirmizi, no. 536, 542.", "Mustafa Al-Khin et al., Al-Fiqh Al-Manhaji, solat dua hari raya dan korban.", "Jadual waktu solat JAKIM 2027."],
    disclaimer=RUMI + " " + KALNOTE,
    related=[(TAKBIRHAJI, "Takbir Raya Haji", "Lafaz dan 5 hari bertakbir"), (B.SOLATRAYA, "Solat Sunat Aidilfitri", "Niat dan cara"), (KALENDAR, "Kalendar Hijrah", "Tarikh Islam 2027")])

# 5 ---------------------------------------------------------------- Puasa Arafah
P = "ilmx-pa"
CD, CDJS = B.countdown(P, ARF, "Hari Arafah (9 Zulhijjah)", "🌙 Hari Arafah 1448H sudah tiba")
new("puasa-arafah", ns=P, js=CDJS,
    title="Niat Puasa Arafah 2027: Tarikh, Rumi & Gabung Ganti",
    desc="Niat puasa Arafah rumi dan Arab, tarikh 9 Zulhijjah 2027, cara gabung dengan puasa ganti Ramadan, kelebihan, doa hari Arafah dan puasa Tarwiyah.",
    h1="Puasa Hari Arafah 2027: Niat & Tarikh",
    img=img("puasa-arafah", "Zulhijjah 1448H", "Puasa Hari Arafah", "Niat, tarikh 2027 dan gabung ganti", "يَوْمُ عَرَفَةَ"),
    alt="Niat puasa Arafah, tarikh 2027 dan hukum gabung puasa ganti", refshort="Sahih Al-Bukhari & Muslim, Sunan At-Tirmizi",
    lead="Satu hari puasa yang menghapuskan dosa dua tahun. Lafaz niat, tarikh rasmi, dan cara niat jika masih ada puasa ganti.",
    crumb=("Puasa", W + "search/label/Puasa"), about=["Puasa Arafah", "Niat puasa Arafah", "Zulhijjah"],
    answer=f"Puasa Arafah pada 2027 dijangka jatuh pada <strong>{ms(ARF)}</strong> (9 Zulhijjah 1448H). Niat: <strong>“Nawaitu sauma ghadin 'an sunnati 'Arafah lillahi ta'ala”</strong>. "
           "Ia menghapuskan dosa setahun lalu dan setahun akan datang, dan sunat bagi yang <strong>tidak mengerjakan haji</strong>.",
    sections=[
        ("niat", "Niat Puasa Arafah",
         dc(P, "Niat puasa Arafah", "نَوَيْتُ صَوْمَ غَدٍ عَنْ سُنَّةِ عَرَفَةَ لِلّٰهِ تَعَالَى", "Nawaitu sauma ghadin 'an sunnati 'Arafah lillahi ta'ala.", "Sahaja aku berpuasa esok hari, sunat hari Arafah kerana Allah Taala.", SYAFII, "Boleh berniat pada waktu malam, atau siang sebelum gelincir matahari jika belum makan dan minum (HR Muslim, no. 1154).")
         + dc(P, "Niat puasa Tarwiyah (8 Zulhijjah)", "نَوَيْتُ صَوْمَ غَدٍ عَنْ سُنَّةِ التَّرْوِيَةِ لِلّٰهِ تَعَالَى", "Nawaitu sauma ghadin 'an sunnatit-tarwiyah lillahi ta'ala.", "Sahaja aku berpuasa esok hari, sunat hari Tarwiyah kerana Allah Taala.", SYAFII)),
        ("tarikh", "Tarikh Puasa Arafah 2027",
         CD + table(["Hari", "Hijrah", "Masihi"], [["Mula puasa sunat Zulhijjah", "1 Zulhijjah", ms(ARF - dt.timedelta(8))], ["Tarwiyah", "8 Zulhijjah", ms(ARF - dt.timedelta(1))], ["<strong>Arafah</strong>", "9 Zulhijjah", f"<strong>{ms(ARF)}</strong>"], ["Aidiladha (haram puasa)", "10 Zulhijjah", ms(HAJ)], ["Tasyrik (haram puasa)", "11 hingga 13 Zulhijjah", f"{ms(HAJ + dt.timedelta(1), False)} hingga {ms(TSY, False)}"]])
         + "<p>Ikut tarikh yang diisytiharkan di Malaysia, walaupun wukuf di Arab Saudi berbeza sehari.</p>"),
        ("gabung", "Niat Puasa Arafah dan Puasa Ganti",
         dc(P, "Niat qada pada hari Arafah", "نَوَيْتُ صَوْمَ غَدٍ عَنْ قَضَاءِ فَرْضِ شَهْرِ رَمَضَانَ لِلّٰهِ تَعَالَى", "Nawaitu sauma ghadin 'an qadha'i fardhi syahri Ramadhana lillahi ta'ala.", "Sahaja aku berpuasa esok hari bagi mengqada fardu bulan Ramadan kerana Allah Taala.", SYAFII, "Niat qada wajib pada waktu malam sebelum fajar.")
         + "<p>Niatkan <strong>qada</strong> pada hari Arafah. Puasa ganti sah, dan sebahagian ulama Syafi'i menyatakan ganjaran sunat hari itu turut diharapkan. Jika mahu ganjaran yang sempurna, selesaikan qada sebelum Zulhijjah dan puasa Arafah secara berasingan. "
           f'Panduan penuh: <a href="{B.QADA}">niat ganti puasa Ramadan</a>.</p>'),
        ("kelebihan", "Kelebihan Puasa dan Hari Arafah",
         ul("“Puasa hari Arafah, aku mengharapkan Allah menghapuskan dosa setahun sebelumnya dan setahun selepasnya”" + ref("HR Muslim, no. 1162") + ".", "Tiada hari yang lebih banyak Allah membebaskan hamba dari neraka selain hari Arafah" + ref("HR Muslim, no. 1348") + ".", "Amal soleh pada 10 hari pertama Zulhijjah amat dicintai Allah" + ref("HR Al-Bukhari, no. 969") + ".")
         + "<p>Penghapusan dosa ini difahami ulama sebagai dosa kecil. Dosa besar memerlukan taubat.</p>"),
        ("doa", "Doa Hari Arafah",
         dc(P, "Sebaik-baik zikir hari Arafah", "لَا إِلٰهَ إِلَّا اللّٰهُ وَحْدَهُ لَا شَرِيكَ لَهُ، لَهُ الْمُلْكُ وَلَهُ الْحَمْدُ، وَهُوَ عَلٰى كُلِّ شَيْءٍ قَدِيرٌ", "La ilaha illallahu wahdahu la syarika lah, lahul-mulku wa lahul-hamdu, wa huwa 'ala kulli syai'in qadir.",
            "Tiada Tuhan melainkan Allah Yang Maha Esa, tiada sekutu bagi-Nya. Milik-Nya kerajaan dan segala pujian, dan Dia Maha Berkuasa atas segala sesuatu.", "HR At-Tirmizi, no. 3585", "Perbanyakkan sepanjang hari, terutama menjelang Maghrib.")),
        ("haji", "Siapa yang Tidak Digalakkan Berpuasa Arafah?",
         "<p>Jemaah haji yang sedang wukuf. Nabi SAW minum susu di Arafah di hadapan orang ramai untuk menjelaskannya" + ref("HR Al-Bukhari, no. 1988; Muslim, no. 1123") + ". Hadis tentang ganjaran khusus puasa Tarwiyah pula lemah; ia tetap baik kerana termasuk dalam puasa awal Zulhijjah.</p>"),
    ],
    faq=[("Bila puasa Arafah 2027?", f"Dijangka {ms(ARF)}, iaitu 9 Zulhijjah 1448H mengikut takwim JAKIM."),
         ("Apakah niat puasa Arafah?", "Nawaitu sauma ghadin 'an sunnati 'Arafah lillahi ta'ala."),
         ("Boleh gabung puasa Arafah dengan puasa ganti?", "Boleh dengan meniatkan qada. Qada sah dan ganjaran hari Arafah turut diharapkan menurut sebahagian ulama Syafi'i."),
         ("Berapa hari puasa sunat sebelum raya haji?", "Sunat dari 1 hingga 9 Zulhijjah. Yang paling utama ialah hari ke-9, hari Arafah."),
         ("Hari Arafah 2027 hari Ahad, boleh puasa sehari sahaja?", "Boleh. Puasa itu ada sebabnya, jadi tidak termasuk kemakruhan mengkhususkan satu hari.")],
    refs=["Sahih Al-Bukhari, no. 969, 1988.", "Sahih Muslim, no. 1123, 1154, 1162, 1348.", "Sunan At-Tirmizi, no. 3585.", "Mustafa Al-Khin et al., Al-Fiqh Al-Manhaji, puasa sunat.", "Takwim JAKIM 1448H."],
    disclaimer=RUMI + " " + KALNOTE,
    related=[(B.QADA, "Niat Ganti Puasa", "Qada dan gabung niat"), (TAKBIRHAJI, "Takbir Raya Haji", "Mula Subuh hari Arafah"), (AIDILADHA, "Solat Sunat Aidiladha", "Niat dan cara")])

# 6 ---------------------------------------------------------------- Awal Muharram
P = "ilmx-am"
CD, CDJS = B.countdown(P, MUH, "1 Muharram 1449H", "🌙 Selamat Tahun Baharu Hijrah 1449H")
TASU, ASY = MUH + dt.timedelta(8), MUH + dt.timedelta(9)
new("awal-muharram-2027", ns=P, js=CDJS,
    title="Awal Muharram 2027 (1449H): Tarikh, Cuti, Doa & Puasa",
    desc="Awal Muharram 2027 jatuh pada Ahad, 6 Jun 2027. Cuti umum, doa akhir tahun dan awal tahun dalam rumi, serta tarikh puasa Tasu'a dan Asyura 1449H.",
    h1="Awal Muharram 2027 / 1449H",
    img=img("awal-muharram-2027", "Maal Hijrah 1449H", "Awal Muharram 2027", "Tarikh, cuti, doa dan puasa Asyura", "١ مُحَرَّم ١٤٤٩"),
    alt="Tarikh Awal Muharram 2027, cuti umum dan doa awal tahun", refshort="Al-Quran, Sahih Al-Bukhari & Muslim, takwim JAKIM",
    lead="Tarikh dan cuti Maal Hijrah 1449H, doa akhir dan awal tahun yang boleh dibaca terus, dan puasa yang benar-benar ada dalilnya.",
    crumb=("Kalendar Islam", KALENDAR), about=["Awal Muharram 2027", "Maal Hijrah 1449H", "Doa awal tahun"],
    answer=f"Awal Muharram 2027 jatuh pada <strong>{ms(MUH)}</strong> (1 Muharram 1449H) mengikut takwim JAKIM. Tahun baharu Hijrah bermula <strong>Maghrib {ms(MUH - dt.timedelta(1))}</strong>. "
           f"Ia cuti umum seluruh Malaysia. Puasa Tasu'a dan Asyura: <strong>{ms(TASU)}</strong> dan <strong>{ms(ASY)}</strong>.",
    sections=[
        ("tarikh", "Tarikh Penting Muharram 1449H",
         CD + table(["Peristiwa", "Hijrah", "Masihi"], [["Baca doa akhir tahun", "Hari terakhir Zulhijjah 1448H", f"{ms(MUH - dt.timedelta(1))}, selepas Asar"], ["Baca doa awal tahun", "Malam 1 Muharram", f"{ms(MUH - dt.timedelta(1))}, selepas Maghrib"], ["Awal Muharram", "1 Muharram 1449H", ms(MUH)], ["Puasa Tasu'a", "9 Muharram", ms(TASU)], ["Puasa Asyura", "10 Muharram", ms(ASY)]])),
        ("cuti", "Cuti Umum Awal Muharram 2027",
         "<p>Awal Muharram ialah cuti umum di semua negeri. Oleh sebab 6 Jun ialah hari Ahad:</p>"
         + ul("<strong>Negeri dengan cuti hujung minggu Sabtu dan Ahad:</strong> cuti dibawa ke hari bekerja berikutnya. Isnin pertama bulan Jun lazimnya cuti sempena Hari Keputeraan Yang di-Pertuan Agong, jadi semak pekeliling rasmi untuk hari gantian sebenar.", "<strong>Kedah, Kelantan dan Terengganu:</strong> Ahad ialah hari bekerja biasa, maka cuti jatuh pada 6 Jun itu sendiri.")),
        ("akhir", "Doa Akhir Tahun",
         dc(P, "Doa akhir tahun (3 kali, selepas Asar)", "اللّٰهُمَّ مَا عَمِلْتُ فِي هٰذِهِ السَّنَةِ مِمَّا نَهَيْتَنِي عَنْهُ فَلَمْ أَتُبْ مِنْهُ، وَلَمْ تَرْضَهُ وَلَمْ تَنْسَهُ، وَحَلُمْتَ عَلَيَّ بَعْدَ قُدْرَتِكَ عَلٰى عُقُوبَتِي، وَدَعَوْتَنِي إِلَى التَّوْبَةِ مِنْهُ بَعْدَ جُرْأَتِي عَلٰى مَعْصِيَتِكَ، فَإِنِّي أَسْتَغْفِرُكَ فَاغْفِرْ لِي. وَمَا عَمِلْتُ فِيهَا مِمَّا تَرْضَاهُ وَوَعَدْتَنِي عَلَيْهِ الثَّوَابَ، فَأَسْأَلُكَ أَنْ تَتَقَبَّلَهُ مِنِّي، وَلَا تَقْطَعْ رَجَائِي مِنْكَ يَا كَرِيمُ",
            "Allahumma ma 'amiltu fi hazihis-sanati mimma nahaitani 'anhu falam atub minhu, wa lam tardhahu wa lam tansahu, wa halumta 'alayya ba'da qudratika 'ala 'uqubati, wa da'autani ilat-taubati minhu ba'da jur'ati 'ala ma'siyatik, fa inni astaghfiruka faghfirli. Wa ma 'amiltu fiha mimma tardhahu wa wa'adtani 'alaihis-sawab, fa as'aluka an tataqabbalahu minni, wa la taqta' raja'i minka ya Karim.",
            "Ya Allah, apa yang aku lakukan pada tahun ini daripada perkara yang Engkau larang dan aku belum bertaubat daripadanya, yang Engkau tidak reda dan tidak Engkau lupakan, dan Engkau berlembut denganku walaupun Engkau berkuasa menghukumku, serta Engkau menyeruku bertaubat selepas aku berani bermaksiat, maka aku memohon ampun kepada-Mu, ampunilah aku. Dan apa yang aku lakukan daripada perkara yang Engkau redai dan janjikan pahala, aku memohon Engkau menerimanya daripadaku, dan jangan Engkau putuskan harapanku kepada-Mu, wahai Yang Maha Pemurah.", "Doa susunan ulama; bukan lafaz hadis")),
        ("awal", "Doa Awal Tahun",
         dc(P, "Doa awal tahun (3 kali, selepas Maghrib)", "اللّٰهُمَّ أَنْتَ الْأَبَدِيُّ الْقَدِيمُ الْأَوَّلُ، وَعَلٰى فَضْلِكَ الْعَظِيمِ وَجُودِكَ الْمُعَوَّلُ، وَهٰذَا عَامٌ جَدِيدٌ قَدْ أَقْبَلَ، نَسْأَلُكَ الْعِصْمَةَ فِيهِ مِنَ الشَّيْطَانِ وَأَوْلِيَائِهِ وَجُنُودِهِ، وَالْعَوْنَ عَلٰى هٰذِهِ النَّفْسِ الْأَمَّارَةِ بِالسُّوءِ، وَالِاشْتِغَالَ بِمَا يُقَرِّبُنَا إِلَيْكَ زُلْفٰى، يَا ذَا الْجَلَالِ وَالْإِكْرَامِ",
            "Allahumma antal-abadiyyul-qadimul-awwal, wa 'ala fadhlikal-'azimi wa judikal-mu'awwal, wa haza 'amun jadidun qad aqbal, nas'alukal-'ismata fihi minasy-syaitani wa auliya'ihi wa junudih, wal-'auna 'ala hazihin-nafsil-ammarati bis-su', wal-isytighala bima yuqarribuna ilaika zulfa, ya Zal-Jalali wal-Ikram.",
            "Ya Allah, Engkaulah Yang Kekal, Yang Sedia Ada, Yang Awal. Kepada kelebihan-Mu yang agung dan kemurahan-Mu tempat bergantung. Tahun baharu telah tiba. Kami memohon perlindungan padanya daripada syaitan, para pembantu dan tenteranya, pertolongan menghadapi nafsu yang menyuruh kepada kejahatan, dan kesibukan dengan perkara yang mendekatkan kami kepada-Mu, wahai Tuhan Yang Memiliki Keagungan dan Kemuliaan.", "Doa susunan ulama; bukan lafaz hadis")
         + "<p>Kedua-dua doa ini <strong>harus dibaca</strong> kerana maknanya baik, tetapi <strong>bukan ajaran khusus Nabi SAW</strong>. Jangan percaya mesej yang menjanjikan syaitan berputus asa atau dosa setahun terhapus kerana membacanya; tiada sumber hadis yang sahih.</p>"),
        ("puasa", "Puasa Muharram, Tasu'a dan Asyura",
         ul("Sebaik-baik puasa selepas Ramadan ialah puasa bulan Muharram" + ref("HR Muslim, no. 1163") + ".", "Puasa Asyura diharapkan menghapuskan dosa setahun yang lalu" + ref("HR Muslim, no. 1162") + ".", "Nabi SAW berhasrat berpuasa pada 9 Muharram juga" + ref("HR Muslim, no. 1134") + ".")
         + dc(P, "Niat puasa Asyura", "نَوَيْتُ صَوْمَ غَدٍ عَنْ سُنَّةِ عَاشُورَاءَ لِلّٰهِ تَعَالَى", "Nawaitu sauma ghadin 'an sunnati 'Asyura'a lillahi ta'ala.", "Sahaja aku berpuasa esok hari, sunat Asyura kerana Allah Taala.", SYAFII)),
        ("hijrah", "Mengapa Tahun Hijrah Bermula pada Muharram?",
         "<p>Kalendar Hijrah disusun pada zaman Khalifah Umar RA dengan mengambil tahun hijrah Nabi SAW sebagai tahun pertama. Muharram dipilih sebagai bulan pembuka; peristiwa hijrah itu sendiri berlaku pada Rabiulawal. "
         "Muharram ialah salah satu daripada empat bulan haram" + ref("At-Taubah 9:36; HR Al-Bukhari, no. 3197") + ".</p>"),
    ],
    faq=[("Bila Awal Muharram 2027?", f"{ms(MUH)}, bersamaan 1 Muharram 1449H mengikut takwim JAKIM."),
         ("Bila baca doa akhir tahun dan awal tahun 1449H?", f"Pada {ms(MUH - dt.timedelta(1))}: doa akhir tahun selepas Asar sebelum Maghrib, dan doa awal tahun selepas Maghrib."),
         ("Bila puasa Asyura 2027?", f"{ms(ASY)}, dan Tasu'a pada {ms(TASU)}."),
         ("Adakah doa awal tahun daripada hadis?", "Tidak. Ia susunan ulama dan harus dibaca sebagai doa umum."),
         ("Boleh puasa pada 1 Muharram?", "Boleh sebagai puasa sunat Muharram. Tiada hadis sahih yang mengkhususkan kelebihan 1 Muharram.")],
    refs=["Al-Quran: At-Taubah 9:36.", "Sahih Al-Bukhari, no. 3197.", "Sahih Muslim, no. 1134, 1162, 1163.", "Takwim JAKIM 1448H dan 1449H."],
    disclaimer=RUMI + " " + KALNOTE,
    related=[(KALENDAR, "Kalendar Hijrah", "Tukar tarikh Hijrah dan Masihi"), (ARAFAH, "Puasa Arafah", "Niat dan tarikh 2027"), (B.QADA, "Niat Ganti Puasa", "Qada dan fidyah")])

# 7 ---------------------------------------------------------------- Maulidur Rasul
P = "ilmx-mr"
CD, CDJS = B.countdown(P, MLD, "Maulidur Rasul 1449H", "🌙 Salam Maulidur Rasul 1449H")
new("maulidur-rasul-2027", ns=P, js=CDJS,
    title="Maulidur Rasul 2027: Tarikh, Cuti Umum & Selawat",
    desc="Maulidur Rasul 2027 jatuh pada Ahad, 15 Ogos 2027 (12 Rabiulawal 1449H). Cuti umum, sirah ringkas kelahiran Nabi, selawat, amalan dan hukum menyambutnya.",
    h1="Maulidur Rasul 2027 / 1449H",
    img=img("maulidur-rasul-2027", "12 Rabiulawal 1449H", "Maulidur Rasul 2027", "Tarikh, cuti, sirah dan selawat", "مَوْلِدُ الرَّسُولِ ﷺ"),
    alt="Tarikh Maulidur Rasul 2027, cuti umum, selawat dan sirah ringkas", refshort="Al-Quran, Sahih Al-Bukhari & Muslim, takwim JAKIM",
    lead="Tarikh dan cuti, sirah ringkas untuk sekolah atau ceramah, serta selawat yang diajar sendiri oleh Rasulullah SAW.",
    crumb=("Kalendar Islam", KALENDAR), about=["Maulidur Rasul 2027", "Kelahiran Nabi Muhammad SAW", "Selawat"],
    answer=f"Maulidur Rasul 2027 jatuh pada <strong>{ms(MLD)}</strong>, bersamaan <strong>12 Rabiulawal 1449H</strong> mengikut takwim JAKIM. Ia cuti umum di seluruh Malaysia. "
           "Amalan utama ialah memperbanyakkan selawat, membaca sirah dan menghidupkan sunnah.",
    sections=[
        ("tarikh", "Bila Maulidur Rasul 2027?",
         CD + table(["", "Tarikh"], [["Malam Maulid", f"Maghrib {ms(MLD - dt.timedelta(1))}"], ["Hari Maulidur Rasul", f"{ms(MLD)} (12 Rabiulawal 1449H)"]])),
        ("cuti", "Cuti Umum Maulidur Rasul 2027",
         ul(f"<strong>Negeri dengan cuti hujung minggu Sabtu dan Ahad:</strong> kerana jatuh pada hari Ahad, cuti gantian lazimnya {ms(MLD + dt.timedelta(1))}.", "<strong>Kedah, Kelantan dan Terengganu:</strong> cuti pada 15 Ogos itu sendiri kerana Ahad ialah hari bekerja.")
         + "<p>Semak pekeliling rasmi negeri dan majikan anda untuk hari gantian.</p>"),
        ("sirah", "Sirah Ringkas Kelahiran Nabi Muhammad SAW",
         table(["Perkara", "Ringkasan"], [["Kelahiran", "Hari Isnin, Rabiulawal, Tahun Gajah (sekitar 570 atau 571 Masihi), di Makkah"], ["Ibu bapa", "Abdullah bin Abdul Muttalib dan Aminah binti Wahab"], ["Ibu susuan", "Halimah As-Sa'diyyah"], ["Dibesarkan oleh", "Abdul Muttalib, kemudian Abu Talib"],
                                         ["Wahyu pertama", "Umur 40 tahun, di Gua Hira'"], ["Hijrah", "Ke Madinah, 622 Masihi"], ["Wafat", "Rabiulawal 11 Hijrah, pada umur 63 tahun"]])
         + "<p>Hari Isnin disahkan oleh Baginda sendiri: “Itulah hari aku dilahirkan”" + ref("HR Muslim, no. 1162") + ". Tarikh 12 Rabiulawal ialah pendapat yang masyhur; ahli sirah juga menyebut tarikh lain seperti 8 dan 9 Rabiulawal.</p>"),
        ("selawat", "Selawat Nabi: Rumi, Arab dan Maksud",
         dc(P, "Selawat ringkas", "اللّٰهُمَّ صَلِّ وَسَلِّمْ عَلٰى سَيِّدِنَا مُحَمَّدٍ وَعَلٰى آلِهِ وَصَحْبِهِ أَجْمَعِينَ", "Allahumma solli wa sallim 'ala sayyidina Muhammadin wa 'ala alihi wa sahbihi ajma'in.", "Ya Allah, limpahkanlah selawat dan salam ke atas penghulu kami Muhammad, keluarga dan seluruh sahabatnya.", "Lafaz selawat umum")
         + dc(P, "Selawat Ibrahimiyyah", "اللّٰهُمَّ صَلِّ عَلٰى مُحَمَّدٍ وَعَلٰى آلِ مُحَمَّدٍ، كَمَا صَلَّيْتَ عَلٰى إِبْرَاهِيمَ وَعَلٰى آلِ إِبْرَاهِيمَ، إِنَّكَ حَمِيدٌ مَجِيدٌ. اللّٰهُمَّ بَارِكْ عَلٰى مُحَمَّدٍ وَعَلٰى آلِ مُحَمَّدٍ، كَمَا بَارَكْتَ عَلٰى إِبْرَاهِيمَ وَعَلٰى آلِ إِبْرَاهِيمَ، إِنَّكَ حَمِيدٌ مَجِيدٌ",
              "Allahumma solli 'ala Muhammad wa 'ala ali Muhammad, kama sollaita 'ala Ibrahim wa 'ala ali Ibrahim, innaka hamidun majid. Allahumma barik 'ala Muhammad wa 'ala ali Muhammad, kama barakta 'ala Ibrahim wa 'ala ali Ibrahim, innaka hamidun majid.",
              "Ya Allah, limpahkanlah selawat ke atas Muhammad dan keluarga Muhammad sebagaimana Engkau limpahkan ke atas Ibrahim dan keluarga Ibrahim. Sesungguhnya Engkau Maha Terpuji lagi Maha Mulia. Ya Allah, berkatilah Muhammad dan keluarga Muhammad sebagaimana Engkau berkati Ibrahim dan keluarga Ibrahim. Sesungguhnya Engkau Maha Terpuji lagi Maha Mulia.", "HR Al-Bukhari, no. 3370", "Lafaz yang diajar oleh Rasulullah SAW kepada para sahabat.")
         + "<p>“Sesiapa yang berselawat ke atasku sekali, Allah berselawat ke atasnya sepuluh kali”" + ref("HR Muslim, no. 408") + ". Perintah berselawat: Al-Ahzab 33:56.</p>"),
        ("hukum", "Hukum Menyambut Maulidur Rasul",
         "<p>Sambutan tahunan tidak dilakukan pada zaman Nabi SAW dan sahabat. Ramai ulama, antaranya <strong>Imam As-Suyuti</strong> dan <strong>Ibnu Hajar Al-Asqalani</strong>, mengharuskannya jika diisi dengan sirah, selawat dan sedekah tanpa perkara haram. "
         "Sebahagian ulama lain tidak menggalakkannya. Di Malaysia ia diamalkan secara rasmi. Hormati perbezaan ini dan utamakan mengikut sunnah Baginda setiap hari" + ref("Ali 'Imran 3:31") + ".</p>"),
        ("amalan", "Idea Mengisi Maulidur Rasul",
         ul("Baca satu bab sirah bersama anak-anak.", "Selawat 100 kali sehari sepanjang Rabiulawal.", "Puasa sunat hari Isnin.", "Hidupkan satu sunnah yang ditinggalkan, seperti makan dengan tangan kanan dan memberi salam.", "Sedekah atau menjamu jiran.")),
    ],
    faq=[("Bila Maulidur Rasul 2027?", f"{ms(MLD)}, bersamaan 12 Rabiulawal 1449H."),
         ("Adakah Maulidur Rasul 2027 cuti umum?", "Ya, di semua negeri. Negeri yang bercuti hujung minggu Sabtu dan Ahad lazimnya mendapat cuti gantian pada Isnin."),
         ("Nabi Muhammad SAW lahir pada hari apa?", "Hari Isnin (HR Muslim, no. 1162), menurut pendapat masyhur pada 12 Rabiulawal Tahun Gajah."),
         ("Apakah selawat paling afdal?", "Selawat Ibrahimiyyah, lafaz yang diajar oleh Nabi SAW dan dibaca dalam tahiyat akhir."),
         ("Apa tema Maulidur Rasul 2027?", "Tema rasmi diumumkan oleh JAKIM menjelang sambutan peringkat kebangsaan. Rujuk portal JAKIM.")],
    refs=["Al-Quran: Al-Ahzab 33:21, 33:56; Ali 'Imran 3:31.", "Sahih Al-Bukhari, no. 3370.", "Sahih Muslim, no. 408, 1162.", "Imam As-Suyuti, Husn Al-Maqsid fi 'Amal Al-Maulid.", "Takwim JAKIM 1449H."],
    disclaimer=RUMI + " " + KALNOTE,
    related=[(MUHARRAM, "Awal Muharram 1449H", "Doa dan puasa Asyura"), (KALENDAR, "Kalendar Hijrah", "Tarikh Islam 2027"), (Q + "kisah-nabi/", "Kisah 25 Nabi", "Daripada Al-Quran")])

check(POSTS, DATE, N.DATE.items())
if __name__ == "__main__":
    write(POSTS)
