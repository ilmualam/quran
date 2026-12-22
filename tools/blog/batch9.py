"""Batch 9: the rest of the Ramadan 1448H calendar for www.ilmualam.com. Five NEW posts and three REFRESHES of existing posts.
Keyword research (Ubersuggest, Malaysia/Malay, Dec 2026, searches a month / difficulty):
  rukun-puasa: syarat sah puasa 2,900 / 17; rukun puasa 2,400 / 20.   doa-selepas-tarawih: 2,400 / 20; niat tarawih 2,400 / 14 (owned by the quran site).
  doa-makan-sahur: doa sahur 3,600 / 19; waktu sahur 2,400 / 11.      salam-ramadan: 3,600 / 17.   puasa-enam: 2,400 / 20.
  REFRESH batal-puasa: korek telinga batal puasa 1,900 / 27; muntah batal puasa 1,300 / 25 (one page, no new URLs).
  REFRESH niat-puasa-ramadan and ramadan-kelebihan-amalan: old years, broken links, wrong advice on fitness-style "ROI".
DATE holds each planned publishing day: the permalink month and datePublished follow it, and a post links only to posts out by then (checked below).
Publish: paste out/<slug>.html into Blogger and schedule it for its day, or PYTHONPATH=tools python3 tools/blog/apply_new.py batch9 [--dry]."""
import copy
import datetime as dt
import re
from gen import write, Q
from cards import card as img
from batch3 import ul, ref, dc, grade, SAHIH, HASAN, DHAIF, NOSRC, table
import batch1
import batch7
import batch8 as B
from batch8 import W, RD, START, RAYA, ms, KL
import solat as SL

NOW = "2026-12-22"
DATE = {"rukun-puasa": "2027-01-04", "doa-selepas-tarawih": "2027-01-11", "doa-makan-sahur": "2027-01-13", "salam-ramadan": "2027-01-25", "puasa-enam": "2027-02-08"}
SHORT = {"rukun-puasa": "Rukun Puasa", "doa-selepas-tarawih": "Doa Selepas Tarawih", "doa-makan-sahur": "Doa Makan Sahur", "salam-ramadan": "Salam Ramadan", "puasa-enam": "Puasa Enam"}


def permalink(slug, date):
    return f"{W}{date[:4]}/{date[5:7]}/{slug}.html"


NEW = {s: (SHORT[s], permalink(s, d)) for s, d in DATE.items()}
WHEN = {s: f"{d}T08:00:00+08:00" for s, d in DATE.items()}
RUKUN, TERAWIH, SAHUR, SALAM, ENAM = (NEW[k][1] for k in DATE)
KELEBIHAN = W + "2025/12/ramadan-kelebihan-amalan.html"
TARAWIH, IMSAK, BERBUKA, KHATAM = B.TARAWIH, B.IMSAK, B.BERBUKA, B.KHATAM
WITIR = Q + "solat-sunat/solat-witir/"
POSTS = []


def day(s):
    return ms(dt.date.fromisoformat(s), False)


def new(slug, **k):
    d = DATE[slug]
    k.setdefault("crumb", ("Ramadan", W + "search/label/Ramadan"))
    k.setdefault("badges", ["Dalil Al-Quran & Hadis", "Status Hadis Dinyatakan", "Mazhab Syafi'i"])
    POSTS.append((slug, B.b8(url=NEW[slug][1], published=d, pubms=day(d), modified=d, modms=day(d), **k)))


# 1 ---------------------------------------------------------------- REFRESH: niat puasa Ramadan
P = "ilmx-np"
POSTS.append(("niat-puasa-ramadan", B.b8(
    ns=P, url=B.NIAT_RAMADAN, published="2025-12-03", pubms="3 Disember 2025",
    title="Niat Puasa Ramadan: Lafaz Harian & Sebulan (Rumi, Arab)",
    desc="Niat puasa Ramadan harian dan niat puasa sebulan dalam rumi, Arab dan maksud, waktu berniat, dan apa perlu dibuat jika terlupa niat pada waktu malam.",
    h1="Niat Puasa Ramadan: Harian & Sebulan",
    img=img("niat-puasa-ramadan", "Ramadan 1448H", "Niat Puasa Ramadan", "Lafaz harian & sebulan, rumi dan maksud", "نَوَيْتُ صَوْمَ غَدٍ"),
    alt="Niat puasa Ramadan harian dan sebulan dalam rumi, Arab dan maksud", refshort="Sahih Al-Bukhari & Muslim, Sunan Abu Daud, Al-Fiqh Al-Manhaji",
    lead="Lafaz niat harian dan sebulan yang boleh disalin, waktu niat yang sah, dan tindakan yang betul jika anda terlupa.",
    about=["Niat puasa Ramadan", "Niat puasa sebulan", "Tabyit niat"],
    answer="Niat puasa Ramadan: <strong>“Nawaitu sauma ghadin 'an ada'i fardhi syahri Ramadhana hazihis-sanati lillahi ta'ala”</strong> (Sahaja aku berpuasa esok hari bagi menunaikan fardu bulan Ramadan tahun ini kerana Allah Taala). "
           "Dalam mazhab Syafi'i, niat <strong>wajib pada setiap malam</strong>, antara Maghrib dan sebelum terbit fajar.",
    sections=[
        ("harian", "Lafaz Niat Puasa Ramadan Harian", dc(P, RD["niat-harian"][1], *RD["niat-harian"][2:6], RD["niat-harian"][6])
         + "<p>Yang wajib ialah niat di dalam hati. Terlintas “esok aku puasa Ramadan” sebelum tidur sudah memadai. Melafazkannya sunat kerana membantu hati.</p>"),
        ("sebulan", "Lafaz Niat Puasa Sebulan", dc(P, RD["niat-sebulan"][1], *RD["niat-sebulan"][2:6], RD["niat-sebulan"][6])
         + "<p>Niat ini diamalkan sebagai <strong>langkah berjaga-jaga</strong> sahaja. Mazhab Maliki mengharuskan satu niat untuk puasa yang berturut-turut. Jika puasa terputus kerana haid, sakit atau musafir, "
           "perbaharui niat apabila mula berpuasa semula.</p>"),
        ("waktu", "Bila Waktu Niat Puasa Ramadan?",
         table(["Puasa", "Waktu niat"], [["Ramadan, qada, nazar, kaffarah", "Maghrib hingga sebelum terbit fajar (masuk Subuh)"], ["Puasa sunat", "Malam, atau siang sebelum gelincir matahari jika belum makan dan minum"]])
         + "<p>“Sesiapa yang tidak berniat puasa pada malam hari sebelum fajar, tiada puasa baginya.”" + ref("HR Abu Daud, no. 2454; At-Tirmizi, no. 730") + " Bagi puasa sunat, Nabi SAW pernah berniat pada waktu siang" + ref("HR Muslim, no. 1154") + ".</p>"
         + f'<p>Makan sahur dengan tujuan untuk berpuasa esok hari juga sudah mengandungi niat. Semak <a href="{IMSAK}">waktu imsak dan Subuh negeri anda</a>.</p>'),
        ("lupa", "Terlupa Niat Puasa, Apa Perlu Dibuat?",
         ul("<strong>Tidak berniat sebulan dan terlupa niat malam itu:</strong> menurut mazhab Syafi'i puasa hari itu tidak dikira. Anda tetap wajib menahan diri hingga Maghrib dan mengqada satu hari.",
            "<strong>Sudah berniat sebulan pada malam pertama:</strong> puasa hari itu sah dengan bertaqlid kepada mazhab Maliki.",
            "<strong>Ragu sama ada sudah berniat:</strong> jika teringat semula pada siang hari bahawa anda memang telah berniat, puasa sah.",
            "<strong>Makan selepas berniat:</strong> niat tidak batal. Anda boleh makan hingga masuk Subuh.")
         + f'<p>Cara mengganti hari yang tertinggal: <a href="{B.QADA}">niat ganti puasa Ramadan</a>.</p>'),
        ("salah", "Kesilapan Lazim tentang Niat",
         ul("Menyangka niat mesti dalam bahasa Arab. Bahasa apa pun sah kerana tempatnya di hati.", "Menunda niat hingga selepas azan Subuh.",
            "Risau tentang sebutan “Ramadhana” atau “Ramadhani”. Perbezaan baris tidak menjejaskan niat di hati.", "Berniat “puasa” tanpa menentukan Ramadan. Puasa fardu perlu ditentukan jenisnya.")),
    ],
    faq=[("Apakah niat puasa Ramadan dalam rumi?", "Nawaitu sauma ghadin 'an ada'i fardhi syahri Ramadhana hazihis-sanati lillahi ta'ala."),
         ("Boleh niat puasa Ramadan selepas Subuh?", "Tidak dalam mazhab Syafi'i. Niat puasa fardu mesti dibuat pada waktu malam (HR Abu Daud, no. 2454)."),
         ("Boleh niat puasa sebulan sekali sahaja?", "Boleh sebagai langkah berjaga-jaga dengan bertaqlid kepada mazhab Maliki. Niat setiap malam tetap dituntut dalam mazhab Syafi'i."),
         ("Adakah sahur dikira sebagai niat?", "Ya, jika anda bersahur dengan tujuan untuk berpuasa esok hari."),
         ("Wanita yang baru suci haid pada waktu malam, bila perlu niat?", "Sebelum terbit fajar. Puasa sah walaupun mandi wajib dibuat selepas Subuh.")],
    refs=["Sunan Abu Daud, no. 2454; Sunan At-Tirmizi, no. 730.", "Sahih Muslim, no. 1154.", "Sahih Al-Bukhari, no. 1 (amalan bergantung pada niat).", "Mustafa Al-Khin et al., Al-Fiqh Al-Manhaji, Kitab As-Siyam."],
    related=[(B.DOA_BUKA, "Doa Berbuka Puasa", "Rumi, Arab dan status hadis"), (B.TPUASA, "Tarikh Puasa 2027", "Kiraan hari dan kalendar 30 hari"), (B.BATAL, "Perkara Membatalkan Puasa", "Senarai dan yang tidak batal")])))

# 2 ---------------------------------------------------------------- REFRESH: kelebihan Ramadan & 30 amalan
P = "ilmx-kr"
CD, CDJS = B.countdown(P, START, "1 Ramadan 1448H", "🌙 Ramadan 1448H sudah bermula")
AMALAN = ["Niat sebulan dan tarawih pertama", "Bersahur walaupun sedikit", "Baca 1 juzuk Al-Quran", "Solat fardu awal waktu", "Sedekah RM1 atau lebih", "Beri makan orang berbuka", "Solat dhuha",
          "Hubungi ibu bapa atau saudara", "Istighfar 100 kali", "Jaga lidah daripada mengumpat", "Solat rawatib penuh", "Maafkan seseorang", "Bantu kerja rumah sebelum berbuka", "Hafal satu doa baharu", "Doa sebelum berbuka",
          "Tadabbur Surah Al-Qadr", "Sambut Nuzul Al-Quran dengan membaca terjemahan", "Ziarah orang sakit atau jiran", "Selesaikan hutang atau janji", "Rancang iktikaf 10 malam terakhir", "Mula iktikaf atau qiamullail", "Perbanyakkan doa Lailatul Qadar",
          "Solat tahajjud", "Sedekah malam hari", "Taubat dan muhasabah", "Doa untuk umat Islam", "Khatam atau sambung bacaan", "Tunaikan zakat fitrah", "Kemas pakaian raya dan rumah dengan sederhana", "Takbir selepas pengisytiharan Syawal"]
assert len(AMALAN) == 30 == B.N
POSTS.append(("ramadan-kelebihan-amalan", B.b8(
    ns=P, url=KELEBIHAN, published="2025-12-04", pubms="4 Disember 2025", js=CDJS,
    title="Kelebihan Bulan Ramadan & 30 Amalan Harian (Dalil Sahih)",
    desc="Kelebihan bulan Ramadan dengan dalil sahih, jadual 30 amalan harian Ramadan 1448H, hadis popular yang lemah, dan cara menyusun ibadah sepanjang bulan.",
    h1="Kelebihan Bulan Ramadan & 30 Amalan Harian",
    img=img("kelebihan-ramadan", "Ramadan 1448H", "Kelebihan Bulan Ramadan", "Dalil sahih dan 30 amalan harian", "شَهْرُ رَمَضَانَ"),
    alt="Kelebihan bulan Ramadan dan jadual 30 amalan harian", refshort="Al-Quran, Sahih Al-Bukhari & Muslim",
    lead="Kelebihan Ramadan yang ada dalil sahih, satu amalan mudah untuk setiap hari, dan hadis popular yang sebenarnya lemah.",
    about=["Bulan Ramadan", "Kelebihan Ramadan", "Amalan Ramadan"],
    answer="Kelebihan utama Ramadan: <strong>Al-Quran diturunkan</strong> padanya, <strong>dosa lalu diampunkan</strong> bagi yang berpuasa dan berqiyam dengan iman, <strong>pintu syurga dibuka</strong> dan syaitan dibelenggu, "
           "serta ada <strong>Lailatul Qadar</strong> yang lebih baik daripada seribu bulan. Ramadan 1448H dijangka bermula <strong>Isnin, 8 Februari 2027</strong>.",
    sections=[
        ("kira", "Berapa Hari Lagi Ramadan?", CD + f'<p>Kalendar penuh dan tarikh penting: <a href="{B.TPUASA}">tarikh puasa 2027</a>.</p>'),
        ("kelebihan", "Kelebihan Bulan Ramadan Berserta Dalil",
         table(["Kelebihan", "Dalil"], [
             ["Bulan Al-Quran diturunkan sebagai petunjuk", "Al-Baqarah 2:185"], ["Puasa dengan iman dan mengharap pahala menghapuskan dosa lalu", "HR Al-Bukhari, no. 38; Muslim, no. 760"],
             ["Qiyam Ramadan menghapuskan dosa lalu", "HR Al-Bukhari, no. 37; Muslim, no. 759"], ["Pintu syurga dibuka, pintu neraka ditutup, syaitan dibelenggu", "HR Al-Bukhari, no. 1899; Muslim, no. 1079"],
             ["Lailatul Qadar lebih baik daripada seribu bulan", "Al-Qadr 97:3"], ["Allah sendiri membalas pahala puasa", "HR Al-Bukhari, no. 1904; Muslim, no. 1151"],
             ["Pintu Ar-Rayyan di syurga khas untuk orang berpuasa", "HR Al-Bukhari, no. 1896; Muslim, no. 1152"], ["Umrah pada bulan Ramadan menyamai pahala haji", "HR Al-Bukhari, no. 1782; Muslim, no. 1256"],
             ["Ramadan ke Ramadan menghapuskan dosa kecil antara keduanya", "HR Muslim, no. 233"]])
         + "<p>Pahala umrah menyamai haji, tetapi tidak menggugurkan kewajipan haji.</p>"),
        ("amalan", "30 Amalan Harian Ramadan 1448H",
         "<p>Satu tumpuan sehari supaya istiqamah. Amalan wajib seperti solat lima waktu kekal setiap hari.</p>"
         + table(["Hari", "Tarikh", "Tumpuan"], [[str(i + 1), ms(START + dt.timedelta(i)), a] for i, a in enumerate(AMALAN)])),
        ("rutin", "Rutin Harian yang Mudah Dikekalkan",
         ul("<strong>Sebelum Subuh:</strong> sahur, istighfar, dua rakaat tahajjud.", f'<strong>Selepas setiap solat:</strong> 4 muka surat Al-Quran, cukup untuk <a href="{KHATAM}">khatam dalam 30 hari</a>.',
            "<strong>Petang:</strong> sedekah atau membantu menyediakan juadah.", f'<strong>Maghrib:</strong> segera berbuka dan baca <a href="{B.DOA_BUKA}">doa berbuka puasa</a>.', f'<strong>Isyak:</strong> <a href="{TARAWIH}">solat tarawih</a> 8 atau 20 rakaat, kemudian witir.')),
        ("lemah", "Hadis Popular Ramadan yang Lemah",
         grade([("Awal Ramadan rahmat, pertengahan keampunan, akhir bebas dari neraka", "Ibnu Khuzaimah, no. 1887", DHAIF), ("Tidur orang berpuasa adalah ibadah", "Al-Baihaqi, Syu'ab Al-Iman", DHAIF), ("Berpuasalah, nescaya kamu sihat", "At-Tabarani, Al-Mu'jam Al-Awsat", DHAIF)])
         + "<p>Maknanya mungkin baik, tetapi jangan disebarkan sebagai sabda Nabi SAW yang sahih. Sepanjang Ramadan ialah bulan rahmat dan keampunan.</p>"),
        ("wanita", "Amalan Wanita Haid pada Bulan Ramadan",
         ul("Zikir, istighfar, selawat dan doa, termasuk doa Lailatul Qadar.", "Mendengar bacaan Al-Quran dan membaca tafsir.", "Sedekah dan menyediakan juadah berbuka.", f'Mencatat bilangan hari untuk <a href="{B.QADA}">diqada</a>.')),
    ],
    faq=[("Apakah kelebihan bulan Ramadan?", "Al-Quran diturunkan, dosa lalu diampunkan bagi yang berpuasa dan berqiyam dengan iman, pintu syurga dibuka, dan terdapat Lailatul Qadar yang lebih baik daripada seribu bulan."),
         ("Apakah amalan terbaik pada bulan Ramadan?", "Puasa yang dijaga, solat fardu, membaca Al-Quran, qiyam atau tarawih, sedekah, doa dan iktikaf pada 10 malam terakhir."),
         ("Benarkah Ramadan dibahagi kepada rahmat, keampunan dan bebas dari neraka?", "Hadis yang membahagikannya kepada tiga fasa dinilai lemah. Rahmat dan keampunan terbuka sepanjang bulan."),
         ("Berapa muka surat perlu dibaca untuk khatam Al-Quran dalam Ramadan?", "Kira-kira 20 muka surat atau 1 juzuk sehari, iaitu 4 muka surat selepas setiap solat fardu."),
         ("Bila Ramadan 2027 bermula?", "Dijangka Isnin, 8 Februari 2027, tertakluk kepada pengisytiharan rasmi.")],
    refs=["Al-Quran: Al-Baqarah 2:185; Al-Qadr 97:3.", "Sahih Al-Bukhari, no. 37, 38, 1782, 1896, 1899, 1904.", "Sahih Muslim, no. 233, 759, 760, 1079, 1151, 1152, 1256.", "Takwim JAKIM 1448H."],
    related=[(B.TPUASA, "Tarikh Puasa 2027", "Kiraan hari dan kalendar"), (batch7.LQ, "Doa Lailatul Qadar", "Rumi, maksud dan tarikh malam ganjil"), (batch7.IKTIKAF, "Panduan Iktikaf", "Niat dan syarat sah")])))

# 3 ---------------------------------------------------------------- REFRESH: perkara membatalkan puasa (adds the two questions people search for)
b = copy.deepcopy(dict(batch1.POSTS)["batal-puasa"])
P = b["ns"]
b.update(modified=NOW, modms="22 Disember 2026", title="Perkara Membatalkan Puasa: Korek Telinga, Muntah & Lain",
         desc="Senarai perkara yang membatalkan puasa mazhab Syafi'i: adakah korek telinga, muntah, ubat titis mata, kahak dan derma darah batal? Berserta kaffarah.",
         about=["Perkara membatalkan puasa", "Korek telinga ketika puasa", "Muntah ketika puasa"])
KOREK = ("korek", "Korek Telinga, Muntah, Kahak: Batal atau Tidak?",
         table(["Situasi", "Hukum (mazhab Syafi'i)"], [
             ["Korek telinga di bahagian luar yang boleh dilihat dan dicapai jari", "<strong>Tidak batal</strong>"], ["Memasukkan putik kapas atau air hingga ke bahagian dalam telinga dengan sengaja", "<strong>Batal</strong> menurut pendapat muktamad"],
             ["Korek hidung di bahagian lembut (luar)", "<strong>Tidak batal</strong>"], ["Muntah yang tidak dapat ditahan", "<strong>Tidak batal</strong>, asalkan tidak ditelan semula"], ["Sengaja memuntahkan, contohnya menjolok tekak", "<strong>Batal</strong>; wajib qada"],
             ["Menelan kahak yang sudah sampai ke mulut dan boleh diludah", "<strong>Batal</strong>"], ["Menelan air liur sendiri yang bersih", "<strong>Tidak batal</strong>"], ["Ubat titis mata atau celak", "<strong>Tidak batal</strong>; mata bukan rongga terbuka"],
             ["Menderma darah atau ujian darah", "<strong>Tidak batal</strong>; makruh jika melemahkan badan"], ["Air termasuk ketika berkumur secara berlebihan", "<strong>Batal</strong>; tidak batal jika berkumur biasa dan tidak sengaja"]])
         + "<p>Dalil muntah: “Sesiapa yang terpaksa muntah sedang dia berpuasa, tidak wajib qada ke atasnya. Sesiapa yang sengaja muntah, hendaklah dia mengqada.”" + ref("HR Abu Daud, no. 2380; At-Tirmizi, no. 720") + "</p>"
         + "<p><strong>Tentang korek telinga:</strong> ada ulama yang berpendapat telinga tidak bersambung dengan rongga perut, maka tidak membatalkan. Pendapat muktamad mazhab Syafi'i tetap mengira bahagian dalam telinga sebagai rongga. "
           "Langkah selamat: tangguhkan membersihkan telinga hingga selepas berbuka.</p>")
b["sections"].insert(1, KOREK)
b["faq"] = [("Adakah korek telinga membatalkan puasa?", "Bahagian luar telinga tidak batal. Memasukkan putik kapas atau air ke bahagian dalam dengan sengaja membatalkan puasa menurut pendapat muktamad mazhab Syafi'i."),
            ("Adakah muntah membatalkan puasa?", "Muntah yang tidak disengajakan tidak batal. Sengaja muntah membatalkan puasa dan wajib qada (HR Abu Daud, no. 2380).")] + [f for f in b["faq"] if "muntah" not in f[0].lower()]
b["related"] = [(B.NIAT_RAMADAN, "Niat Puasa Ramadan", "Harian, sebulan dan jika terlupa")] + list(b["related"])[:2]
POSTS.append(("batal-puasa", b))

# 4 ---------------------------------------------------------------- Rukun, syarat sah, syarat wajib puasa
P = "ilmx-rp"
new("rukun-puasa", ns=P,
    title="Rukun Puasa, Syarat Sah & Syarat Wajib (Mazhab Syafi'i)",
    desc="2 rukun puasa, 4 syarat sah puasa dan 4 syarat wajib puasa menurut mazhab Syafi'i, bezanya, contoh situasi harian dan golongan yang boleh berbuka.",
    h1="Rukun, Syarat Sah & Syarat Wajib Puasa",
    img=img("rukun-puasa", "Fiqh Puasa", "Rukun & Syarat Puasa", "2 rukun, 4 syarat sah, 4 syarat wajib", "أَرْكَانُ الصِّيَامِ"),
    alt="Rukun puasa, syarat sah puasa dan syarat wajib puasa", refshort="Al-Quran, Sahih Al-Bukhari & Muslim, Al-Fiqh Al-Manhaji",
    lead="Ringkasan yang mudah dihafal, beza antara rukun dan syarat, serta jawapan untuk situasi yang sering mengelirukan.",
    crumb=("Puasa", W + "search/label/Puasa"), about=["Rukun puasa", "Syarat sah puasa", "Syarat wajib puasa"],
    answer="<strong>Rukun puasa ada 2:</strong> niat pada waktu malam, dan menahan diri daripada perkara yang membatalkan puasa dari terbit fajar hingga terbenam matahari. "
           "<strong>Syarat sah ada 4:</strong> Islam, berakal, suci daripada haid dan nifas, dan pada hari yang diharuskan berpuasa. <strong>Syarat wajib ada 4:</strong> Islam, baligh, berakal dan berkemampuan.",
    sections=[
        ("rukun", "2 Rukun Puasa",
         ul("<strong>Niat.</strong> Bagi puasa Ramadan, wajib pada malam hari sebelum fajar" + ref("HR Abu Daud, no. 2454") + f'. Lafaz: <a href="{B.NIAT_RAMADAN}">niat puasa Ramadan</a>.',
            "<strong>Menahan diri</strong> daripada makan, minum, bersetubuh dan perkara lain yang membatalkan, dari terbit fajar hingga terbenam matahari" + ref("Al-Baqarah 2:187") + ".", ordered=True)
         + "<p>Sesetengah kitab menyebut tiga rukun dengan memasukkan “orang yang berpuasa”. Perbezaan ini hanya cara menghitung; hukumnya sama.</p>"),
        ("sah", "4 Syarat Sah Puasa",
         table(["Syarat sah", "Maksud"], [["Islam", "Sepanjang siang. Murtad walaupun seketika membatalkan puasa"], ["Berakal (mumayyiz)", "Kanak-kanak yang mumayyiz sah puasanya; gila walaupun seketika membatalkan"],
                                        ["Suci daripada haid dan nifas", "Sepanjang siang. Darah keluar sesaat sebelum Maghrib pun membatalkan"], ["Pada hari yang harus berpuasa", "Tidak sah pada 1 Syawal, 10 Zulhijjah dan hari Tasyrik (11 hingga 13 Zulhijjah)"]])
         + "<p>Hadas besar kerana junub <strong>bukan</strong> penghalang. Nabi SAW pernah masuk Subuh dalam keadaan junub, kemudian mandi dan berpuasa" + ref("HR Al-Bukhari, no. 1926; Muslim, no. 1109") + ".</p>"),
        ("wajib", "4 Syarat Wajib Puasa",
         table(["Syarat wajib", "Jika tidak dipenuhi"], [["Islam", "Tidak dituntut di dunia"], ["Baligh", "Kanak-kanak tidak wajib, tetapi dilatih"], ["Berakal", "Orang gila tidak wajib"], ["Berkemampuan", "Uzur tua atau sakit tiada harapan sembuh: fidyah. Sakit sementara dan musafir: qada"]])
         + "<p>Para sahabat melatih anak-anak kecil berpuasa dan memberi mereka mainan apabila menangis kerana lapar" + ref("HR Al-Bukhari, no. 1960; Muslim, no. 1136") + ".</p>"),
        ("beza", "Beza Rukun, Syarat Sah dan Syarat Wajib",
         table(["", "Soalan yang dijawab", "Contoh"], [["Syarat wajib", "Siapa yang diwajibkan?", "Baligh"], ["Syarat sah", "Apa yang mesti ada supaya puasa diterima sebagai sah?", "Suci daripada haid"], ["Rukun", "Apa yang membentuk puasa itu?", "Niat"]])),
        ("situasi", "Situasi yang Sering Ditanya",
         ul("<strong>Belum mandi wajib ketika masuk Subuh:</strong> puasa sah. Segera mandi untuk solat Subuh.", "<strong>Haid datang pada pukul 6 petang:</strong> puasa hari itu batal dan wajib qada.",
            "<strong>Suci haid sebelum Subuh:</strong> wajib berniat dan berpuasa walaupun belum mandi.", "<strong>Tidur sepanjang hari:</strong> puasa sah jika sudah berniat, tetapi solat yang ditinggalkan berdosa.",
            "<strong>Pengsan:</strong> sah jika sedar walaupun seketika pada siang hari.", f'<strong>Termakan kerana lupa:</strong> puasa sah. Lihat <a href="{B.BATAL}">perkara membatalkan puasa</a>.')),
    ],
    faq=[("Berapa rukun puasa?", "Dua: niat pada waktu malam, dan menahan diri daripada perkara yang membatalkan puasa dari terbit fajar hingga terbenam matahari."),
         ("Apakah syarat sah puasa?", "Islam, berakal, suci daripada haid dan nifas sepanjang siang, dan berpuasa pada hari yang diharuskan."),
         ("Apakah syarat wajib puasa?", "Islam, baligh, berakal dan berkemampuan."),
         ("Sah ke puasa kalau tidak solat?", "Puasa sah jika cukup rukun dan syaratnya, tetapi meninggalkan solat ialah dosa besar dan solat itu wajib diqada."),
         ("Umur berapa kanak-kanak wajib puasa?", "Apabila baligh: keluar mani atau haid, atau genap 15 tahun Hijrah.")],
    refs=["Al-Quran: Al-Baqarah 2:183 hingga 2:187.", "Sahih Al-Bukhari, no. 1926, 1960; Sahih Muslim, no. 1109, 1136.", "Sunan Abu Daud, no. 2454.", "Mustafa Al-Khin et al., Al-Fiqh Al-Manhaji, Kitab As-Siyam."],
    related=[(B.BATAL, "Perkara Membatalkan Puasa", "Korek telinga, muntah dan lain"), (B.NIAT_RAMADAN, "Niat Puasa Ramadan", "Harian dan sebulan"), (B.TPUASA, "Tarikh Puasa 2027", "Kalendar 30 hari")])

# 5 ---------------------------------------------------------------- Doa selepas tarawih
P = "ilmx-dt"
KAMILIN = [
    ("Bahagian 1", "اللّٰهُمَّ اجْعَلْنَا بِالْإِيمَانِ كَامِلِينَ، وَلِلْفَرَائِضِ مُؤَدِّينَ، وَلِلصَّلَاةِ حَافِظِينَ، وَلِلزَّكَاةِ فَاعِلِينَ، وَلِمَا عِنْدَكَ طَالِبِينَ، وَلِعَفْوِكَ رَاجِينَ، وَبِالْهُدٰى مُتَمَسِّكِينَ، وَعَنِ اللَّغْوِ مُعْرِضِينَ",
     "Allahummaj'alna bil-imani kamilin, wa lil-fara'idhi mu'addin, wa lis-solati hafizin, wa liz-zakati fa'ilin, wa lima 'indaka talibin, wa li'afwika rajin, wa bil-huda mutamassikin, wa 'anil-laghwi mu'ridhin.",
     "Ya Allah, jadikanlah kami orang yang sempurna iman, yang menunaikan segala kefarduan, yang memelihara solat, yang mengeluarkan zakat, yang menuntut apa yang ada di sisi-Mu, yang mengharapkan keampunan-Mu, yang berpegang pada petunjuk, dan yang berpaling daripada perkara sia-sia."),
    ("Bahagian 2", "وَفِي الدُّنْيَا زَاهِدِينَ، وَفِي الْآخِرَةِ رَاغِبِينَ، وَبِالْقَضَاءِ رَاضِينَ، وَلِلنَّعْمَاءِ شَاكِرِينَ، وَعَلَى الْبَلَاءِ صَابِرِينَ، وَتَحْتَ لِوَاءِ سَيِّدِنَا مُحَمَّدٍ صَلَّى اللّٰهُ عَلَيْهِ وَسَلَّمَ يَوْمَ الْقِيَامَةِ سَائِرِينَ، وَإِلَى الْحَوْضِ وَارِدِينَ، وَإِلَى الْجَنَّةِ دَاخِلِينَ، وَمِنَ النَّارِ نَاجِينَ",
     "Wa fid-dunya zahidin, wa fil-akhirati raghibin, wa bil-qadha'i radhin, wa lin-na'ma'i syakirin, wa 'alal-bala'i sabirin, wa tahta liwa'i sayyidina Muhammadin sallallahu 'alaihi wa sallama yaumal-qiyamati sa'irin, wa ilal-haudhi waridin, wa ilal-jannati dakhilin, wa minan-nari najin.",
     "Yang zuhud di dunia, yang mencintai akhirat, yang reda dengan ketentuan, yang mensyukuri nikmat, yang sabar atas ujian, yang berjalan di bawah panji penghulu kami Muhammad SAW pada hari kiamat, yang sampai ke telaga, yang masuk ke syurga, dan yang selamat daripada neraka."),
    ("Bahagian 3", "اللّٰهُمَّ اجْعَلْنَا فِي هٰذِهِ اللَّيْلَةِ الشَّرِيفَةِ الْمُبَارَكَةِ مِنَ السُّعَدَاءِ الْمَقْبُولِينَ، وَلَا تَجْعَلْنَا مِنَ الْأَشْقِيَاءِ الْمَرْدُودِينَ",
     "Allahummaj'alna fi hazihil-lailatisy-syarifatil-mubarakati minas-su'ada'il-maqbulin, wa la taj'alna minal-asyqiya'il-mardudin.",
     "Ya Allah, jadikanlah kami pada malam yang mulia lagi diberkati ini daripada kalangan orang yang berbahagia dan diterima, dan janganlah Engkau jadikan kami daripada kalangan orang yang celaka dan ditolak.")]
new("doa-selepas-tarawih", ns=P,
    title="Doa Selepas Solat Tarawih: Doa Kamilin Rumi & Maksud",
    desc="Doa selepas solat tarawih (Doa Kamilin) dalam rumi, Arab dan maksud, zikir selepas witir yang sahih, versi ringkas dan turutan selepas tarawih.",
    h1="Doa Selepas Solat Tarawih (Doa Kamilin)",
    img=img("doa-selepas-tarawih", "Ramadan 1448H", "Doa Selepas Tarawih", "Doa Kamilin, zikir witir, rumi & maksud", "اللّٰهُمَّ اجْعَلْنَا بِالْإِيمَانِ كَامِلِينَ"),
    alt="Doa selepas solat tarawih dalam rumi, Arab dan maksud", refshort="Sunan Abu Daud, An-Nasa'i, At-Tirmizi",
    lead="Doa yang biasa dibaca imam selepas tarawih dipecahkan kepada bahagian pendek, bersama zikir selepas witir yang ada dalam hadis.",
    crumb=("Doa", W + "search/label/Doa"), about=["Doa selepas tarawih", "Doa Kamilin", "Zikir selepas witir"],
    answer="Doa selepas tarawih yang lazim di Malaysia ialah <strong>Doa Kamilin</strong>, bermula <strong>“Allahummaj'alna bil-imani kamilin, wa lil-fara'idhi mu'addin…”</strong> (Ya Allah, jadikanlah kami orang yang sempurna iman, yang menunaikan segala kefarduan). "
           "Ia doa <strong>susunan ulama, bukan hadis</strong>, dan harus dibaca. Yang sahih selepas witir ialah <strong>“Subhanal-Malikil-Quddus” 3 kali</strong>.",
    sections=[
        ("kamilin", "Doa Kamilin: Arab, Rumi dan Maksud", "".join(dc(P, t, a, r, m, "Doa susunan ulama; bukan lafaz hadis") for t, a, r, m in KAMILIN)
         + "<p>Selepas Bahagian 2, sebahagian masjid menambah permohonan nikmat syurga sebelum menyambung Bahagian 3, kemudian menutup dengan selawat dan hamdalah. Panjang doa berbeza antara masjid dan semuanya harus.</p>"),
        ("ringkas", "Doa Selepas Tarawih Versi Ringkas",
         "<p>Jika solat di rumah dan belum hafal, tiga bacaan ini memadai:</p>"
         + ul("Istighfar 3 kali: “Astaghfirullah”.", f'Doa <a href="{batch7.LQ}">Lailatul Qadar</a>: “Allahumma innaka \'afuwwun tuhibbul-\'afwa fa\'fu \'anni”.', "“Rabbana atina fid-dunya hasanah, wa fil-akhirati hasanah, wa qina 'azaban-nar”" + ref("Al-Baqarah 2:201") + ".", ordered=True)),
        ("witir", "Zikir dan Doa Selepas Witir",
         dc(P, "Zikir selepas salam witir (3 kali)", "سُبْحَانَ الْمَلِكِ الْقُدُّوسِ", "Subhanal-Malikil-Quddus.", "Maha Suci Allah, Raja Yang Maha Suci.", "HR Abu Daud, no. 1430; An-Nasa'i, no. 1699", "Kuatkan suara dan panjangkan bacaan pada kali ketiga.")
         + dc(P, "Doa pada akhir witir", "اللّٰهُمَّ إِنِّي أَعُوذُ بِرِضَاكَ مِنْ سَخَطِكَ، وَبِمُعَافَاتِكَ مِنْ عُقُوبَتِكَ، وَأَعُوذُ بِكَ مِنْكَ، لَا أُحْصِي ثَنَاءً عَلَيْكَ، أَنْتَ كَمَا أَثْنَيْتَ عَلٰى نَفْسِكَ",
              "Allahumma inni a'uzu biridhaka min sakhatik, wa bimu'afatika min 'uqubatik, wa a'uzu bika minka, la uhsi thana'an 'alaik, anta kama athnaita 'ala nafsik.",
              "Ya Allah, aku berlindung dengan keredaan-Mu daripada kemurkaan-Mu, dengan kemaafan-Mu daripada hukuman-Mu, dan aku berlindung dengan-Mu daripada-Mu. Tidak terhitung pujian ke atas-Mu; Engkau seperti yang Engkau puji diri-Mu sendiri.", "HR Abu Daud, no. 1427; At-Tirmizi, no. 3566")),
        ("turutan", "Turutan Selepas Isyak pada Malam Ramadan",
         ul("Solat Isyak dan sunat ba'diyyah.", f'<a href="{TARAWIH}">Solat tarawih</a> 8 atau 20 rakaat, salam setiap dua rakaat.', "Doa selepas tarawih.", f'<a href="{WITIR}">Solat witir</a>, biasanya 3 rakaat.', "Zikir dan doa selepas witir.", f'Niat puasa esok hari: <a href="{B.NIAT_RAMADAN}">lafaz niat</a>.', ordered=True)),
        ("antara", "Bacaan Antara Rakaat Tarawih",
         "<p>Selawat dan zikir yang dilaungkan bilal antara salam ialah <strong>amalan setempat</strong> untuk memberi rehat dan menandakan bilangan rakaat. Tiada lafaz khusus yang ditetapkan oleh Nabi SAW. "
         "Boleh diisi dengan zikir, selawat, bacaan Al-Quran atau diam berehat.</p>"),
    ],
    faq=[("Apakah doa selepas solat tarawih?", "Yang lazim ialah Doa Kamilin: Allahummaj'alna bil-imani kamilin, wa lil-fara'idhi mu'addin… Ia susunan ulama, bukan hadis."),
         ("Wajibkah membaca doa selepas tarawih?", "Tidak. Tarawih sah tanpanya; berdoa selepas solat ialah sunat."),
         ("Boleh baca doa sendiri selepas tarawih?", "Boleh, dalam bahasa apa pun. Doa di luar solat tidak terikat kepada bahasa Arab."),
         ("Apa bacaan selepas witir?", "Subhanal-Malikil-Quddus sebanyak 3 kali, dikuatkan pada kali ketiga (HR Abu Daud, no. 1430; An-Nasa'i, no. 1699)."),
         ("Doa tarawih dibaca sebelum atau selepas witir?", "Kebiasaan di Malaysia, Doa Kamilin selepas tarawih dan sebelum witir, kemudian doa witir selepas witir. Kedua-dua susunan harus.")],
    refs=["Sunan Abu Daud, no. 1427, 1430.", "Sunan An-Nasa'i, no. 1699; Sunan At-Tirmizi, no. 3566.", "Al-Quran: Al-Baqarah 2:201.", "Imam An-Nawawi, Al-Azkar."],
    disclaimer="Rumi ialah alat bantu sebutan; rujuk guru untuk sebutan Arab yang tepat. Lafaz Doa Kamilin mungkin berbeza sedikit antara kitab.",
    related=[(TARAWIH, "Solat Tarawih", "Niat, cara dan pengira rakaat"), (WITIR, "Solat Witir", "Niat dan cara 1 atau 3 rakaat"), (batch7.LQ, "Doa Lailatul Qadar", "10 malam terakhir")])

# 6 ---------------------------------------------------------------- Doa makan sahur & waktu sahur
P = "ilmx-ds"
new("doa-makan-sahur", ns=P,
    title="Doa Makan Sahur, Niat & Waktu Sahur Sebelum Imsak",
    desc="Adakah doa khusus makan sahur? Bacaan sahur yang ada dalil, niat puasa, waktu sahur bermula dan tamat, beza imsak dengan Subuh, dan kelebihan sahur.",
    h1="Doa Makan Sahur, Niat & Waktu Sahur",
    img=img("doa-makan-sahur", "Ramadan 1448H", "Doa Makan Sahur", "Bacaan, niat dan waktu sahur", "فَإِنَّ فِي السُّحُورِ بَرَكَةً"),
    alt="Doa makan sahur, niat puasa dan waktu sahur", refshort="Al-Quran, Sahih Al-Bukhari & Muslim, Sunan Abu Daud",
    lead="Apa yang elok dibaca ketika sahur, bila waktunya tamat, dan jawapan jelas tentang makan selepas imsak.",
    crumb=("Doa", W + "search/label/Doa"), about=["Doa makan sahur", "Waktu sahur", "Imsak"],
    answer="<strong>Tiada doa khusus yang sahih untuk makan sahur.</strong> Baca <strong>Bismillah</strong>, niat puasa, dan perbanyakkan istighfar. Waktu sahur bermula <strong>pertengahan malam</strong> dan tamat apabila <strong>masuk waktu Subuh</strong>. "
           "Imsak, 10 minit sebelum Subuh, ialah masa berjaga-jaga; makan selepas imsak tetapi sebelum Subuh masih sah.",
    sections=[
        ("bacaan", "Bacaan Ketika Sahur yang Ada Dalil",
         dc(P, "Sebelum makan", "بِسْمِ اللّٰهِ", "Bismillah.", "Dengan nama Allah.", "HR Al-Bukhari, no. 5376; Muslim, no. 2022", "Jika terlupa, baca “Bismillahi awwalahu wa akhirahu” (HR Abu Daud, no. 3767).")
         + dc(P, "Istighfar pada waktu sahur", "أَسْتَغْفِرُ اللّٰهَ وَأَتُوبُ إِلَيْهِ", "Astaghfirullaha wa atubu ilaih.", "Aku memohon ampun kepada Allah dan bertaubat kepada-Nya.", "Galakan istighfar waktu sahur: Ali 'Imran 3:17; Az-Zariyat 51:18")
         + "<p>Lafaz seperti “niat makan sahur” yang tersebar di media sosial tidak mempunyai sumber hadis. Berdoa dengan bahasa sendiri pada waktu ini amat digalakkan kerana sepertiga malam terakhir ialah waktu mustajab" + ref("HR Al-Bukhari, no. 1145; Muslim, no. 758") + ".</p>"),
        ("niat", "Niat Puasa Selepas Sahur", dc(P, RD["niat-harian"][1], *RD["niat-harian"][2:6], "Boleh dibuat selepas sahur, asalkan sebelum terbit fajar.")),
        ("waktu", "Waktu Sahur: Bila Mula dan Bila Tamat?",
         table(["Titik masa", "Maksud"], [["Pertengahan malam", "Permulaan waktu sahur"], ["Akhir malam", "Paling afdal; sunat dilewatkan"], ["Imsak (10 minit sebelum Subuh)", "Peringatan untuk bersiap berhenti; belum haram makan"], ["Azan Subuh / terbit fajar", "Wajib berhenti serta-merta"]])
         + f"<p>Pada 1 Ramadan 1448H ({ms(START)}), imsak di Kuala Lumpur <strong>{SL.hm(KL[0][2][0])}</strong> dan Subuh <strong>{SL.hm(KL[0][2][1])}</strong> (JAKIM, WLY01). Zon lain: <a href=\"{IMSAK}\">jadual imsak semua negeri</a>.</p>"
         "<p>Jarak antara sahur Nabi SAW dan solat Subuh ialah kadar bacaan 50 ayat" + ref("HR Al-Bukhari, no. 1921; Muslim, no. 1097") + ".</p>"),
        ("azan", "Masih Makan Ketika Azan Subuh?",
         "<p>Dalam mazhab Syafi'i, sebaik diketahui fajar telah terbit, <strong>keluarkan makanan dari mulut dan berhenti</strong>. Jika sengaja menelan selepas itu, puasa batal dan wajib qada. "
         "Jika makan kerana menyangka masih malam, kemudian ternyata sudah Subuh, puasa hari itu juga perlu diqada.</p>"),
        ("kelebihan", "Kelebihan Bersahur",
         ul("“Bersahurlah kamu, kerana pada sahur itu ada keberkatan”" + ref("HR Al-Bukhari, no. 1923; Muslim, no. 1095") + ".", "Ia membezakan puasa kita dengan puasa Ahli Kitab" + ref("HR Muslim, no. 1096") + ".", "Sebaik-baik sahur orang mukmin ialah tamar" + ref("HR Abu Daud, no. 2345") + ".",
            "Seteguk air pun sudah mendapat sunnah sahur.")),
        ("menu", "Sahur yang Bertahan Lama",
         ul("Karbohidrat kompleks: oat, nasi perang, roti gandum penuh.", "Protein: telur, ikan, kacang, tempe.", "Buah berair dan kurma; minum air secara berperingkat antara berbuka dan sahur.", "Kurangkan makanan masin dan minuman berkafein.")
         + "<p>Pesakit diabetes, buah pinggang atau yang mengambil ubat berjadual perlu berbincang dengan doktor sebelum Ramadan.</p>"),
    ],
    faq=[("Apakah doa makan sahur?", "Tiada doa khusus yang sahih. Baca Bismillah, kemudian niat puasa dan istighfar."),
         ("Boleh makan selepas imsak?", "Boleh, selagi belum masuk Subuh. Imsak ialah masa berjaga-jaga 10 minit sebelum Subuh."),
         ("Pukul berapa waktu sahur bermula?", "Dari pertengahan malam. Paling afdal pada akhir malam, hampir Subuh."),
         ("Sah ke puasa jika tidak bersahur?", "Sah. Sahur ialah sunat, asalkan niat dibuat pada waktu malam."),
         ("Tertidur dan tidak sempat sahur, macam mana?", "Teruskan puasa jika sudah berniat pada waktu malam, atau sudah membuat niat puasa sebulan.")],
    refs=["Al-Quran: Ali 'Imran 3:17; Az-Zariyat 51:18.", "Sahih Al-Bukhari, no. 1145, 1921, 1923, 5376.", "Sahih Muslim, no. 758, 1095, 1096, 1097, 2022.", "Sunan Abu Daud, no. 2345, 3767.", "Jadual waktu solat JAKIM 2027, zon WLY01."],
    related=[(IMSAK, "Waktu Imsak 2027", "Semua zon JAKIM"), (B.DOA_BUKA, "Doa Berbuka Puasa", "Rumi, Arab dan status hadis"), (RUKUN, "Rukun & Syarat Puasa", "2 rukun dan 4 syarat sah")])

# 7 ---------------------------------------------------------------- Salam Ramadan
P = "ilmx-sm"


def lines(*x):
    return ul(*x)


new("salam-ramadan", ns=P,
    title="Ucapan Salam Ramadan 1448H: Ringkas, Keluarga & Rasmi",
    desc="30 ucapan salam Ramadan 1448H untuk keluarga, rakan, guru, pelanggan dan kad rasmi, hukum mengucapkan selamat Ramadan, serta ejaan yang betul.",
    h1="Ucapan Salam Ramadan 1448H",
    img=img("salam-ramadan", "Ramadan 1448H", "Ucapan Salam Ramadan", "Keluarga, rakan, rasmi & pelanggan", "رَمَضَانُ مُبَارَكٌ", foot="Salin & kongsi"),
    alt="Contoh ucapan salam Ramadan untuk keluarga, rakan dan majikan", refshort="Al-Quran, Sunan An-Nasa'i, Sunan At-Tirmizi",
    badges=["30 Ucapan", "Sedia Dikongsi", "Hukum & Ejaan"],
    lead="Ucapan yang sopan dan tidak berlebihan, disusun mengikut penerima supaya mudah disalin ke WhatsApp, kad atau emel.",
    about=["Salam Ramadan", "Ucapan Ramadan", "Ramadan Mubarak"],
    answer="Contoh ucapan ringkas: <strong>“Salam Ramadan 1448H. Selamat menjalani ibadah puasa. Semoga Allah menerima amalan kita dan mengampunkan dosa kita.”</strong> "
           f"Ramadan dijangka bermula <strong>{ms(START)}</strong>, jadi waktu terbaik menghantarnya ialah petang atau malam sebelumnya. Mengucapkan selamat Ramadan hukumnya <strong>harus</strong>.",
    sections=[
        ("ringkas", "Ucapan Ramadan Ringkas (WhatsApp & Status)", lines(
            "Salam Ramadan. Semoga kita bertemu Ramadan ini dengan hati yang bersih.", "Selamat berpuasa. Semoga dipermudahkan dari sahur hingga berbuka.", "Ramadan Mubarak. Moga setiap sujud kita diterima.",
            "Salam Ramadan 1448H. Maaf zahir dan batin.", "Marhaban ya Ramadan. Selamat datang bulan keampunan.", "Selamat menunaikan ibadah puasa dan tarawih.")),
        ("keluarga", "Ucapan untuk Ibu Bapa dan Keluarga", lines(
            "Salam Ramadan mak, abah. Terima kasih atas setiap juadah dan doa. Semoga Allah panjangkan umur dalam ketaatan.", "Buat keluarga tersayang, mari kita penuhkan rumah ini dengan Al-Quran dan maaf-memaafkan.",
            "Salam Ramadan abang dan kakak. Jauh di mata, dekat dalam doa ketika berbuka.", "Selamat berpuasa anak-anak. Sedikit demi sedikit, ayah dan ibu bangga dengan usaha kamu.",
            "Ramadan pertama kita sebagai suami isteri. Semoga menjadi permulaan yang diberkati.", "Al-Fatihah buat yang telah pergi. Ramadan ini kami rindu, dan kami hadiahkan doa.")),
        ("rakan", "Ucapan untuk Rakan, Jiran dan Guru", lines(
            "Salam Ramadan sahabat. Jika ada salah silap, saya mohon maaf sebelum kita sama-sama berpuasa.", "Selamat berpuasa jiran sebelah rumah. Pintu kami terbuka untuk berbuka bersama.",
            "Salam Ramadan cikgu. Semoga ilmu yang dicurahkan menjadi pahala yang berterusan.", "Jom jaga puasa, jaga lidah dan jaga tarawih. Selamat berpuasa.", "Semoga Ramadan kali ini lebih baik daripada yang lalu untuk kita berdua.",
            "Selamat berpuasa kepada semua ahli kumpulan. Moga ukhuwah kita diberkati.")),
        ("rasmi", "Ucapan Rasmi untuk Pejabat dan Pelanggan", lines(
            "Pihak pengurusan mengucapkan selamat menyambut Ramadan 1448H kepada seluruh warga kerja Muslim.", "Kepada pelanggan yang dihormati, selamat menjalani ibadah puasa. Terima kasih atas sokongan anda.",
            "Salam Ramadan daripada kami sekeluarga. Waktu operasi sepanjang Ramadan akan dimaklumkan.", "Semoga Ramadan membawa keberkatan kepada organisasi dan masyarakat kita.",
            "Selamat menyambut bulan Ramadan. Semoga usaha dan ibadah tuan/puan diberkati Allah.", "Dengan rendah hati, kami memohon maaf atas sebarang kekurangan perkhidmatan dan mengucapkan selamat berpuasa.")),
        ("inggeris", "Ucapan Ramadan dalam Bahasa Inggeris", lines(
            "Ramadan Mubarak. May your fasts and prayers be accepted.", "Wishing you a peaceful and blessed Ramadan.", "Ramadan Kareem to you and your family.", "May this Ramadan bring you closer to the Quran.",
            "Have a blessed month of fasting, prayer and generosity.", "Warm Ramadan wishes to our Muslim colleagues and customers.")),
        ("hukum", "Hukum Mengucapkan Selamat Ramadan",
         "<p>Harus, dan ramai ulama menganggapnya baik. Nabi SAW memberi khabar gembira kepada sahabat: “Telah datang kepada kamu Ramadan, bulan yang diberkati. Allah mewajibkan kamu berpuasa padanya…”" + ref("HR An-Nasa'i, no. 2106") + ".</p>"
         "<p>Elakkan menyebarkan mesej seperti “sesiapa yang memberitahu berita Ramadan, haram baginya api neraka”. <strong>Ia tidak mempunyai sumber yang sahih</strong>.</p>"
         + dc(P, "Doa ketika melihat anak bulan", "اللّٰهُمَّ أَهْلِلْهُ عَلَيْنَا بِالْيُمْنِ وَالْإِيمَانِ وَالسَّلَامَةِ وَالْإِسْلَامِ، رَبِّي وَرَبُّكَ اللّٰهُ", "Allahumma ahlilhu 'alaina bil-yumni wal-imani was-salamati wal-Islam, Rabbi wa Rabbukallah.",
              "Ya Allah, terbitkanlah ia ke atas kami dengan keberkatan, iman, keselamatan dan Islam. Tuhanku dan Tuhanmu ialah Allah.", "HR At-Tirmizi, no. 3451")),
        ("ejaan", "Ejaan: Ramadan, Ramadhan, Mubarak atau Kareem?",
         table(["Sebutan", "Nota"], [["Ramadan", "Ejaan baku bahasa Melayu"], ["Ramadhan", "Transliterasi lama yang masih difahami"], ["Ramadan Mubarak", "Ramadan yang diberkati"], ["Ramadan Kareem", "Ramadan yang pemurah; kedua-duanya digunakan umat Islam"]])),
    ],
    faq=[("Apakah ucapan salam Ramadan yang ringkas?", "Salam Ramadan 1448H. Selamat menjalani ibadah puasa. Semoga Allah menerima amalan kita."),
         ("Bila sesuai menghantar ucapan Ramadan?", "Petang atau malam sebelum 1 Ramadan, atau sepanjang minggu pertama Ramadan."),
         ("Apa beza Ramadan Mubarak dan Ramadan Kareem?", "Mubarak bermaksud diberkati dan Kareem bermaksud pemurah atau mulia. Kedua-duanya boleh digunakan."),
         ("Apa jawapan kepada ucapan Ramadan Mubarak?", "Balas dengan doa yang sama, contohnya “Ramadan Mubarak, semoga Allah menerima amalan kita”."),
         ("Ejaan yang betul, Ramadan atau Ramadhan?", "Ejaan baku bahasa Melayu ialah Ramadan.")],
    refs=["Sunan An-Nasa'i, no. 2106.", "Sunan At-Tirmizi, no. 3451.", "Kamus Dewan (ejaan Ramadan).", "Takwim JAKIM 1448H."],
    related=[(B.TPUASA, "Tarikh Puasa 2027", "Kiraan hari dan kalendar"), (SAHUR, "Doa Makan Sahur", "Bacaan dan waktu sahur"), (KELEBIHAN, "Kelebihan Ramadan", "30 amalan harian")])

# 8 ---------------------------------------------------------------- Puasa enam Syawal
P = "ilmx-pe"
E1, E2 = RAYA + dt.timedelta(1), dt.date(2027, 4, 8)
new("puasa-enam", ns=P,
    title="Puasa Enam Syawal 2027: Niat, Tarikh & Hukum Gabung Qada",
    desc="Niat puasa enam Syawal rumi dan Arab, tarikh mula dan akhir 2027, boleh berselang atau berturut, hukum gabung dengan puasa ganti, serta kelebihannya.",
    h1="Puasa Enam Syawal: Niat, Tarikh & Hukum",
    img=img("puasa-enam", "Syawal 1448H", "Puasa Enam Syawal", "Niat, tarikh 2027 dan gabung qada", "سِتٌّ مِنْ شَوَّالٍ"),
    alt="Panduan puasa enam Syawal: niat, tarikh dan hukum gabung qada", refshort="Sahih Muslim, Sunan Ibnu Majah, Al-Fiqh Al-Manhaji",
    lead="Lafaz niat, tempoh yang tepat pada 2027, dan jawapan kepada soalan paling kerap: boleh gabung dengan puasa ganti?",
    crumb=("Puasa", W + "search/label/Puasa"), about=["Puasa enam", "Puasa sunat Syawal", "Niat puasa enam"],
    answer=f"Puasa enam ialah puasa sunat 6 hari pada bulan Syawal. Pada 2027 ia boleh dimulakan <strong>{ms(E1)}</strong> (2 Syawal) dan berakhir <strong>{ms(E2)}</strong> (30 Syawal), mengikut takwim JAKIM. "
           "Niat: <strong>“Nawaitu sauma ghadin 'an sittatin min Syawwalin sunnatan lillahi ta'ala”</strong>. Boleh berturut-turut atau berselang.",
    sections=[
        ("niat", "Niat Puasa Enam Syawal",
         dc(P, "Niat puasa enam", "نَوَيْتُ صَوْمَ غَدٍ عَنْ سِتَّةٍ مِنْ شَوَّالٍ سُنَّةً لِلّٰهِ تَعَالَى", "Nawaitu sauma ghadin 'an sittatin min Syawwalin sunnatan lillahi ta'ala.", "Sahaja aku berpuasa esok hari bagi enam hari bulan Syawal, sunat kerana Allah Taala.",
            "Lafaz niat mazhab Syafi'i; niat di dalam hati sudah memadai", "Sebaiknya pada waktu malam. Harus juga pada siang hari sebelum gelincir matahari jika belum makan dan minum (HR Muslim, no. 1154).")),
        ("tarikh", "Tarikh Puasa Enam 2027",
         table(["", "Hijrah", "Masihi"], [["Haram berpuasa (Aidilfitri)", "1 Syawal 1448H", ms(RAYA)], ["Hari pertama yang dibenarkan", "2 Syawal", ms(E1)], ["Hari terakhir", "30 Syawal", ms(E2)]])
         + f'<p>Tarikh bergantung pada pengisytiharan rasmi <a href="{B.TRAYA}">1 Syawal</a>. Jika mahu menggabungkan dengan Isnin dan Khamis, pilih mana-mana enam hari itu dalam tempoh ini.</p>'),
        ("kelebihan", "Kelebihan Puasa Enam",
         "<p>“Sesiapa yang berpuasa Ramadan kemudian mengiringinya dengan enam hari daripada Syawal, ia seperti berpuasa sepanjang tahun.”" + ref("HR Muslim, no. 1164") + "</p>"
         + table(["Puasa", "Hari", "Digandakan 10 kali"], [["Ramadan", "30", "300 hari"], ["Enam Syawal", "6", "60 hari"], ["Jumlah", "36", "360 hari, menyamai setahun Hijrah"]])
         + "<p>Asas gandaan: setiap kebaikan dibalas sepuluh kali" + ref("Al-An'am 6:160; HR Ibnu Majah, no. 1715") + ".</p>"),
        ("gabung", "Boleh Gabung Puasa Enam dengan Puasa Ganti?",
         table(["Cara", "Kedudukan"], [["Qada dahulu, kemudian enam hari", "<strong>Paling sempurna</strong> jika sempat"], ["Niat qada pada bulan Syawal", "Qada sah. Sebahagian ulama Syafi'i menyatakan asal pahala sunat Syawal turut diharapkan"], ["Niat puasa enam sahaja sedangkan ada qada", "Puasa sunat sah, tetapi qada masih belum selesai"]])
         + f'<p>Utamakan qada bagi yang meninggalkan puasa tanpa uzur kerana ia wajib disegerakan. Lafaz: <a href="{B.QADA}">niat ganti puasa Ramadan</a>.</p>'),
        ("cara", "Berturut-turut atau Berselang?",
         ul("<strong>Berturut-turut</strong> mulai 2 Syawal lebih afdal dalam mazhab Syafi'i.", "<strong>Berselang</strong> juga sah asalkan enam hari itu dalam Syawal.", "Jika ada jemputan rumah terbuka, puasa sunat boleh dibatalkan tanpa dosa, kemudian diganti pada hari lain."))
    ],
    faq=[("Bila boleh mula puasa enam 2027?", f"{ms(E1)}, iaitu 2 Syawal 1448H, jika 1 Syawal diisytiharkan pada {ms(RAYA)}."),
         ("Apakah niat puasa enam?", "Nawaitu sauma ghadin 'an sittatin min Syawwalin sunnatan lillahi ta'ala."),
         ("Boleh gabung puasa enam dan puasa ganti?", "Niatkan qada. Qada sah dan sebahagian ulama Syafi'i menyatakan asal pahala sunat Syawal turut diharapkan. Yang sempurna ialah mengasingkannya."),
         ("Adakah puasa enam mesti berturut-turut?", "Tidak. Berturut-turut lebih afdal, tetapi berselang juga sah dalam bulan Syawal."),
         ("Boleh puasa enam pada hari Jumaat?", "Boleh. Kemakruhan mengkhususkan Jumaat tidak terpakai apabila puasa itu ada sebab, seperti puasa enam.")],
    refs=["Sahih Muslim, no. 1154, 1164.", "Sunan Ibnu Majah, no. 1715.", "Al-Quran: Al-An'am 6:160.", "Mustafa Al-Khin et al., Al-Fiqh Al-Manhaji, puasa sunat.", "Takwim JAKIM 1448H."],
    related=[(B.QADA, "Niat Ganti Puasa", "Qada dan gabung niat"), (B.TRAYA, "Tarikh Raya 2027", "1 Syawal 1448H"), (B.TAKBIR, "Takbir Raya", "Lafaz penuh")])


def check(posts, date, others=()):
    """No post may link to a planned post that comes out after it."""
    due = {permalink(s, d): d for s, d in list(date.items()) + list(others)}
    for slug, p in posts:
        own = date.get(slug, NOW)
        for u in re.findall(r"https://www\.ilmualam\.com/[^\"'\s<)]+", repr(p)):
            assert due.get(u, "") <= own, f"{slug} links to {u}, published later"


check(POSTS, DATE)
if __name__ == "__main__":
    write(POSTS)
