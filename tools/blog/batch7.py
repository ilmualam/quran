"""Batch 7: Ramadan 1448H cluster, three NEW www.ilmualam.com posts (no existing post on either site for these intents).
Keyword research (Ubersuggest, Malaysia, Dec 2026):
  Lailatul Qadar: doa lailatul qadar 4,400/mo SD 15; doa malam lailatul qadar 3,600; malam lailatul qadar 2026 2,900;
                  malam lailatul qadar 2,400; tanda malam lailatul qadar 720; amalan malam lailatul qadar 480.
  Fidyah:         fidyah puasa 3,600 SD 28 (highest CPC of the cluster); bayaran fidyah puasa 1,900; cara kiraan / cara bayar 1,000 each;
                  fidyah puasa selangor 880. Intent split: /2018/01/bagaimana-cara-membayar-hutang-puasa.html already owns
                  "hutang puasa bertahun-tahun" (late qada), so this post covers who pays fidyah, the rate and how to pay, and links there.
  Iktikaf:        iktikaf maksud 1,000; niat iktikaf masjid 880; syarat sah iktikaf 880; iktikaf 720; niat iktikaf di surau 90.
Hijri dates come from the Hijri column of JAKIM's WLY01 timetable (assets/data/solat/WLY01-2027.json): 1 Ramadan 1448H = Isnin 8 Feb 2027,
30 days, 1 Syawal = Rabu 10 Mac 2027.
Publish: PYTHONPATH=tools python3 tools/blog/apply_new.py batch7 [--dry]   (or paste out/<slug>.html into Blogger's HTML view)"""
from gen import write, Q
from cards import card as img
from batch3 import ul, ref, dc, grade, base, SAHIH, HASAN, DHAIF, NOSRC, table
import ibadah2 as I2

W = "https://www.ilmualam.com/"
MOD, MODMS = "2026-12-15", "15 Disember 2026"
NEW = {"doa-lailatul-qadar": ("Doa Lailatul Qadar", W + "2026/12/doa-lailatul-qadar.html"),
       "fidyah-puasa": ("Fidyah Puasa", W + "2026/12/fidyah-puasa.html"),
       "iktikaf": ("Iktikaf", W + "2026/12/iktikaf.html")}
WHEN = {}  # publish immediately; Ramadan content needs the 7 weeks before 1 Ramadan to get indexed and ranked
LQ, FIDYAH, IKTIKAF = (NEW[k][1] for k in ("doa-lailatul-qadar", "fidyah-puasa", "iktikaf"))

NIAT_RAMADAN = W + "2025/12/niat-puasa-ramadan.html"
AMALAN_RAMADAN = W + "2025/12/ramadan-kelebihan-amalan.html"
HUTANG = W + "2018/01/bagaimana-cara-membayar-hutang-puasa.html"
QADA = W + "2025/11/cara-ganti-puasa-qada.html"
BATAL = W + "2020/04/perkara-yang-membatalkan-puasa-ramadhan.html"
WITIR = W + "2026/05/cara-solat-witir.html"
AL_QADR = W + "2025/12/surah-al-qadr-rumi.html"
ZAKAT_FITRAH = W + "2026/09/kadar-zakat-fitrah.html"
DOA_BUKA = W + "2025/12/doa-berbuka-niat-puasa.html"
ADAB_DOA = W + "2025/10/adab-adab-berdoa.html"
ZIKIR = W + "2025/12/zikir-harian-sahih.html"
AFIYAH = W + "2020/07/doa-al-afiyah-ringkas-tapi-power.html"
TARAWIH = Q + "solat-sunat/solat-tarawih/"
TAHAJJUD = Q + "solat-sunat/solat-tahajjud/"
BERBUKA = Q + "waktu-berbuka-puasa/"
KHATAM = Q + "jadual-khatam-al-quran/"
MASJID = Q + "cari-masjid/"
NUZUL = Q + "nuzul-al-quran/"
KALENDAR = Q + "kalendar-hijrah/"
DOA_MASJID = Q + "doa-masuk-masjid/"
ZF = Q + "zakat-fitrah/"


def b7(**k):
    k.setdefault("modified", MOD); k.setdefault("modms", MODMS); k.setdefault("published", MOD); k.setdefault("pubms", MODMS)
    k.setdefault("crumb", ("Ramadan", W + "search/label/Ramadan"))
    return base(**k)


# 10 malam terakhir Ramadan 1448H (JAKIM): malam ke-N bermula selepas Maghrib pada hari (N-1) Ramadan
MALAM = table(["Malam", "Bermula selepas Maghrib", "Catatan"], [
    ["Malam 21 Ramadan", "Sabtu, 27 Februari 2027", "Malam ganjil pertama 10 terakhir"],
    ["Malam 23 Ramadan", "Isnin, 1 Mac 2027", "Malam ganjil"],
    ["Malam 25 Ramadan", "Rabu, 3 Mac 2027", "Malam ganjil"],
    ["Malam 27 Ramadan", "Jumaat, 5 Mac 2027 (malam Sabtu)", "Malam yang paling banyak disebut ulama (HR Muslim, no. 762)"],
    ["Malam 29 Ramadan", "Ahad, 7 Mac 2027", "Malam ganjil terakhir"],
    ["Akhir Ramadan", "Selasa, 9 Mac 2027 (30 Ramadan)", "Aidilfitri: Rabu, 10 Mac 2027"]])
MALAM_NOTE = (f'<p>Tarikh mengikut takwim JAKIM (1 Ramadan 1448H = Isnin, 8 Februari 2027). Tarikh rasmi diumumkan oleh Penyimpan Mohor Besar Raja-Raja '
              f'selepas rukyah hilal. Semak <a href="{KALENDAR}">Kalendar Hijrah 1448H</a> dan <a href="{BERBUKA}">waktu berbuka & imsak Ramadan</a> zon anda.</p>')

POSTS = []

# 1 ---------------------------------------------------------------- Doa & malam Lailatul Qadar
P = "ilmx-lq"
_, _, LQ_AR, LQ_RU, LQ_MN, _, _ = next(d for d in I2.RAMADAN_DOA if d[0] == "doa-lailatul-qadar")  # verified text, shared with the quran site
DOA_AFIAT = ("اللّٰهُمَّ إِنِّي أَسْأَلُكَ الْعَفْوَ وَالْعَافِيَةَ فِي الدُّنْيَا وَالْآخِرَةِ",
             "Allahumma inni as-alukal-'afwa wal-'afiyata fid-dunya wal-akhirah.",
             "Ya Allah, aku memohon kepada-Mu keampunan dan kesejahteraan di dunia dan akhirat.")
POSTS.append(("doa-lailatul-qadar", b7(
    ns=P, url=LQ,
    title="Doa Lailatul Qadar 1448H: Rumi, Maksud, Tarikh Malam & Tanda-Tanda",
    desc="Doa malam Lailatul Qadar (Allahumma innaka 'afuwwun) dalam Arab, rumi dan maksud, tarikh 10 malam terakhir Ramadan 2027, tanda-tanda dan amalan berdalil.",
    h1="Doa Lailatul Qadar: Arab, Rumi, Maksud & Tarikh 1448H",
    img=img("doa-lailatul-qadar", "Ramadan 1448H", "Doa Lailatul Qadar", "Tarikh 10 malam terakhir, tanda & amalan", "لَيْلَةُ الْقَدْرِ"),
    alt="Doa malam Lailatul Qadar dalam tulisan Arab, rumi dan maksud", refshort="Al-Quran, Sahih Al-Bukhari, Sahih Muslim, Sunan At-Tirmizi",
    lead="Lafaz doa yang diajar Nabi SAW kepada Aisyah RA untuk malam Lailatul Qadar, jadual malam-malam ganjil Ramadan 1448H, tanda-tanda yang sahih dan amalan yang berdalil.",
    about=["Lailatul Qadar", "Doa Lailatul Qadar", "Ramadan 1448H"],
    answer="Doa malam Lailatul Qadar ialah <strong>“Allahumma innaka 'afuwwun tuhibbul-'afwa fa'fu 'anni”</strong> (Ya Allah, sesungguhnya Engkau Maha Pemaaf dan suka memaafkan, "
           "maka maafkanlah aku), diajar Nabi SAW kepada Aisyah RA <em>(HR At-Tirmizi, no. 3513; sahih)</em>. Lailatul Qadar dicari pada <strong>malam-malam ganjil 10 terakhir Ramadan</strong>. "
           "Bagi Ramadan 1448H, malam ke-21 bermula <strong>Sabtu malam, 27 Februari 2027</strong> dan malam ke-27 bermula <strong>Jumaat malam, 5 Mac 2027</strong>.",
    sections=[
        ("doa", "Doa Malam Lailatul Qadar (Lafaz Sahih)",
         dc(P, "Doa Lailatul Qadar", LQ_AR, LQ_RU, LQ_MN, "HR At-Tirmizi, no. 3513; Ibnu Majah, no. 3850 · sahih",
            "Aisyah RA bertanya: “Wahai Rasulullah, jika aku tahu malam itu Lailatul Qadar, apa yang patut aku baca?” Baginda mengajarkan doa ini.")
         + "<p>Lafaz yang popular <strong>“Allahumma innaka 'afuwwun <u>karim</u>…”</strong> menambah perkataan “karim”. Tambahan ini tidak terdapat dalam riwayat yang sahih, "
           "jadi baca lafaz asal di atas apabila berniat mengikut sunnah. Doa boleh diulang sebanyak mungkin, tiada bilangan khusus.</p>"
         + dc(P, "Doa memohon kemaafan dan afiat (sesuai diulang)", *DOA_AFIAT, "HR Abu Daud, no. 5074; Ibnu Majah, no. 3871 · sahih",
              f'Huraian lengkap: <a href="{AFIYAH}">Doa Al-Afiyah</a>.')),
        ("apa", "Apa Itu Lailatul Qadar",
         "<p>Lailatul Qadar (Malam Al-Qadar) ialah malam Al-Quran mula diturunkan. Allah menyifatkannya <strong>lebih baik daripada seribu bulan</strong>, iaitu lebih kurang 83 tahun ibadah:</p>"
         + ul("“Sesungguhnya Kami menurunkannya (Al-Quran) pada Malam Al-Qadar.”" + ref("Al-Qadr 97:1"),
              "“Malam Al-Qadar itu lebih baik daripada seribu bulan. Pada malam itu turun malaikat dan Jibril dengan izin Tuhan mereka… Sejahteralah malam itu hingga terbit fajar.”" + ref("Al-Qadr 97:3–5"),
              "“Sesungguhnya Kami menurunkannya pada satu malam yang diberkati.”" + ref("Ad-Dukhan 44:3"))
         + "<p>Ganjarannya: <strong>“Sesiapa yang menghidupkan malam Al-Qadar dengan iman dan mengharap pahala, diampunkan dosanya yang telah lalu.”</strong>"
           + ref("HR Al-Bukhari, no. 1901; Muslim, no. 760") + "</p>"
         + f'<p>Bacaan penuh surah dengan rumi: <a href="{AL_QADR}">Surah Al-Qadr Rumi & Maksud</a>. Kisah turunnya Al-Quran: <a href="{NUZUL}">Nuzul Al-Quran 1448H</a>.</p>'),
        ("tarikh", "Bilakah Malam Lailatul Qadar 2027 (1448H)?",
         "<p>Tarikh tepat Lailatul Qadar dirahsiakan. Nabi SAW bersabda: <strong>“Carilah Lailatul Qadar pada malam ganjil daripada sepuluh malam terakhir Ramadan.”</strong>"
         + ref("HR Al-Bukhari, no. 2017; Muslim, no. 1169") + " Baginda pernah keluar untuk memberitahu tarikhnya, tetapi pengetahuan itu diangkat apabila dua orang bertengkar, "
           "dan baginda bersabda: “Mudah-mudahan ia lebih baik untuk kamu.”" + ref("HR Al-Bukhari, no. 2023") + "</p>"
         + MALAM + MALAM_NOTE
         + "<p>Ingat: malam dalam kalendar Hijrah bermula pada waktu Maghrib. “Malam 27” ialah malam selepas berbuka puasa hari ke-26, bukan malam selepas hari ke-27.</p>"),
        ("tanda", "Tanda-Tanda Malam Lailatul Qadar",
         grade([("Matahari pada pagi selepasnya terbit putih, tanpa sinar yang kuat", "HR Muslim, no. 762 (Ubay bin Ka'ab)", SAHIH),
                ("Malamnya tenang dan cerah, tidak panas dan tidak sejuk", "HR Ibnu Khuzaimah dan At-Tayalisi; sebahagian ulama menilainya hasan", HASAN),
                ("Anjing tidak menyalak, pokok sujud, air laut menjadi tawar", "Tiada dalam kitab hadis muktabar", NOSRC)], head="Tanda yang disebut")
         + "<p>Tanda-tanda ini kebanyakannya hanya diketahui <strong>selepas</strong> malam itu berlalu. Sebab itu ulama menasihatkan supaya setiap malam 10 terakhir dihidupkan, "
           "bukan menunggu tanda. Ubay bin Ka'ab RA bersumpah bahawa ia malam ke-27" + ref("HR Muslim, no. 762") + ", namun ramai sahabat dan ulama berpendapat ia berpindah-pindah setiap tahun.</p>"),
        ("amalan", "Amalan Malam Lailatul Qadar yang Berdalil",
         ul("<strong>Qiamullail</strong>: solat malam dengan iman dan ihtisab" + ref("HR Al-Bukhari, no. 1901") + f'. Contohnya <a href="{TARAWIH}">solat tarawih</a>, <a href="{TAHAJJUD}">tahajjud</a> dan <a href="{WITIR}">witir</a>.',
            "<strong>Bersungguh-sungguh pada 10 malam terakhir</strong>: Nabi SAW mengikat kainnya, menghidupkan malam dan mengejutkan keluarganya" + ref("HR Al-Bukhari, no. 2024; Muslim, no. 1174") + ".",
            "<strong>Doa memohon kemaafan</strong> seperti di atas, dan doa dengan bahasa sendiri." + f' Lihat <a href="{ADAB_DOA}">adab berdoa</a>.',
            f'<strong>Membaca Al-Quran</strong>: malam ini malam turunnya Al-Quran. Rancang khatam Ramadan dengan <a href="{KHATAM}">Jadual Khatam Al-Quran</a>.',
            f'<strong>Iktikaf</strong> di masjid pada 10 hari terakhir, sunnah yang Nabi SAW tidak tinggalkan hingga wafat' + ref("HR Al-Bukhari, no. 2026; Muslim, no. 1172") + f'. Panduan: <a href="{IKTIKAF}">Iktikaf: niat, syarat & cara</a>.',
            f'<strong>Zikir dan istighfar</strong>: <a href="{ZIKIR}">zikir harian yang sahih</a>.', ordered=True)
         + "<p>Wanita yang haid tetap boleh mendapat kelebihan malam ini dengan doa, zikir, istighfar dan mendengar bacaan Al-Quran; yang dilarang ialah solat, puasa dan menyentuh mushaf.</p>"),
        ("tiada-sumber", "Amalan Lailatul Qadar yang Tiada Sumber Sahih",
         grade([("Solat sunat khas Lailatul Qadar dengan bilangan rakaat dan surah tertentu", "Tiada dalam hadis sahih; qiamullail umum sudah memadai", NOSRC),
                ("Doa dengan tambahan “karim” sebagai lafaz hadis", "Tidak terdapat dalam riwayat At-Tirmizi yang sahih", NOSRC),
                ("Lailatul Qadar pasti jatuh pada malam 27 setiap tahun", "Pendapat sebahagian sahabat (HR Muslim, no. 762), bukan ketetapan; hadis menyuruh mencari pada semua malam ganjil", DHAIF)], head="Amalan yang tersebar")
         + "<p>Menghidupkan malam dengan solat, doa dan bacaan Al-Quran secara umum sudah menepati sunnah. Jangan menyandarkan rakaat, bacaan atau pahala khusus kepada Nabi SAW tanpa sumber.</p>"),
    ],
    faq=[("Apakah doa Lailatul Qadar?", "Allahumma innaka 'afuwwun tuhibbul-'afwa fa'fu 'anni: Ya Allah, sesungguhnya Engkau Maha Pemaaf dan suka memaafkan, maka maafkanlah aku (HR At-Tirmizi, no. 3513)."),
         ("Bilakah malam Lailatul Qadar 2027?", "Pada malam ganjil 10 terakhir Ramadan 1448H. Malam ke-21 bermula Sabtu malam 27 Februari 2027, dan malam ke-27 bermula Jumaat malam 5 Mac 2027 (takwim JAKIM)."),
         ("Adakah lafaz “Allahumma innaka 'afuwwun karim” sahih?", "Lafaz dalam riwayat sahih At-Tirmizi tidak mengandungi “karim”. Baca tanpa tambahan itu jika ingin mengikut lafaz hadis."),
         ("Apakah tanda malam Lailatul Qadar?", "Tanda yang sahih ialah matahari pada pagi esoknya terbit putih tanpa sinar yang kuat (HR Muslim, no. 762). Tanda seperti anjing tidak menyalak tiada sumber sahih."),
         ("Boleh wanita haid mendapat Lailatul Qadar?", "Boleh. Wanita haid boleh berdoa, berzikir, beristighfar dan mendengar Al-Quran; yang dilarang ialah solat, puasa dan menyentuh mushaf."),
         ("Adakah solat sunat Lailatul Qadar?", "Tiada solat khas bernama solat Lailatul Qadar dalam hadis sahih. Yang disunatkan ialah qiamullail umum seperti tarawih, tahajjud dan witir.")],
    refs=["Al-Quran: Al-Qadr 97:1–5; Ad-Dukhan 44:3.", "Sahih Al-Bukhari, no. 1901, 2017, 2023, 2024, 2026.", "Sahih Muslim, no. 760, 762, 1169, 1172, 1174.",
          "Sunan At-Tirmizi, no. 3513; Sunan Ibnu Majah, no. 3850, 3871; Sunan Abu Daud, no. 5074.", "Ibnu Hajar Al-Asqalani, Fath Al-Bari, Kitab Fadhl Lailat Al-Qadr.",
          "Takwim Hijri JAKIM 1448H (e-solat.gov.my)."],
    related=[(IKTIKAF, "Iktikaf: Niat, Syarat & Cara", "Sunnah 10 hari terakhir Ramadan"), (AL_QADR, "Surah Al-Qadr Rumi", "Bacaan dan maksud surah Malam Al-Qadar"),
             (BERBUKA, "Waktu Berbuka & Imsak 2027", "Jadual rasmi JAKIM semua zon")])))

# 2 ---------------------------------------------------------------- Fidyah puasa
P = "ilmx-fd"
TBB_FIDYAH = "https://tool.thebukitbesi.com/kalkulator-fidyah/"  # sister tool site owns "kalkulator/kadar fidyah"; this post owns the rulings
POSTS.append(("fidyah-puasa", b7(
    ns=P, url=FIDYAH,
    title="Fidyah Puasa: Siapa Wajib Bayar, Kadar 1 Cupak & Cara Bayar",
    desc="Fidyah puasa mengikut mazhab Syafi'i: siapa wajib bayar (warga emas, sakit, ibu mengandung, lewat qada, si mati), kadar 1 cupak sehari dan cara bayar.",
    h1="Fidyah Puasa: Siapa Wajib, Kadar & Cara Bayar",
    img=img("fidyah-puasa", "Fiqh Puasa", "Fidyah Puasa", "Siapa wajib, kadar 1 cupak & cara bayar", "فِدْيَةٌ طَعَامُ مِسْكِينٍ"),
    alt="Panduan fidyah puasa: siapa wajib bayar, kadar dan cara kira", refshort="Al-Quran, Sahih Al-Bukhari & Muslim, Al-Fiqh Al-Manhaji",
    badges=["Mazhab Syafi'i", "Dalil Al-Quran & Hadis", "Status Hadis Dinyatakan", "Dikemas kini 2026"],
    lead="Lima golongan yang berkaitan dengan fidyah, sama ada mereka wajib qada juga atau tidak, kadar 1 cupak sehari, kepada siapa ia diberi, dan hukum fidyah bagi si mati.",
    crumb=("Hukum", W + "search/label/Hukum"), about=["Fidyah puasa", "Qada puasa", "Puasa Ramadan"],
    answer="Fidyah puasa ialah <strong>1 cupak (mud) makanan asasi, iaitu beras, bagi setiap hari puasa</strong> yang ditinggalkan, diberikan kepada fakir atau miskin "
           "<em>(Al-Baqarah 2:184)</em>. Dalam mazhab Syafi'i ia wajib atas <strong>warga emas atau pesakit yang tidak mampu berpuasa</strong> (fidyah sahaja), "
           "<strong>ibu mengandung atau menyusu yang berbuka kerana bimbangkan anak</strong> (qada + fidyah), dan <strong>orang yang melewatkan qada melepasi Ramadan berikutnya tanpa uzur</strong> "
           "(qada + fidyah, berganda mengikut tahun). Nilai dalam ringgit ditetapkan oleh majlis agama negeri.",
    sections=[
        ("dalil", "Dalil Fidyah Puasa",
         "<p>Allah berfirman: <strong>“Dan wajib atas orang yang berat menjalankannya (jika tidak berpuasa) membayar fidyah, iaitu memberi makan seorang miskin.”</strong>" + ref("Al-Baqarah 2:184") + "</p>"
         + "<p>Ibnu Abbas RA menjelaskan bahawa ayat ini tidak dimansuhkan, dan ia ditujukan kepada <strong>lelaki dan wanita yang sangat tua yang tidak mampu berpuasa</strong>: "
           "mereka memberi makan seorang miskin bagi setiap hari" + ref("HR Al-Bukhari, no. 4505") + ".</p>"),
        ("siapa", "Siapa Wajib Bayar Fidyah",
         table(["Golongan", "Qada?", "Fidyah?", "Catatan"], [
             ["Warga emas yang tidak mampu berpuasa", "Tidak", "Ya, 1 cupak sehari", "Tiada harapan mampu berpuasa semula"],
             ["Sakit tiada harapan sembuh (disahkan doktor)", "Tidak", "Ya, 1 cupak sehari", "Jika kemudian sembuh, tidak perlu qada menurut pendapat yang muktamad"],
             ["Sakit biasa yang ada harapan sembuh", "Ya", "Tidak", "Qada sahaja selepas sembuh"],
             ["Ibu mengandung / menyusu, bimbang <em>anak</em>", "Ya", "Ya, 1 cupak sehari", "Fidyah kerana berbuka demi orang lain"],
             ["Ibu mengandung / menyusu, bimbang <em>diri sendiri</em> (atau diri dan anak)", "Ya", "Tidak", "Sama seperti orang sakit"],
             [f'Melewatkan qada melepasi Ramadan berikutnya tanpa uzur', "Ya", "Ya, berganda setiap tahun", f'<a href="{HUTANG}">Huraian hutang puasa bertahun-tahun</a>'],
             ["Meninggal dunia dengan hutang puasa yang sempat diqada", "—", "Ya, dari harta pusaka", "Atau waris berpuasa untuknya (lihat di bawah)"]])
         + "<p>Orang yang tertinggal puasa kerana haid, nifas, musafir atau sakit biasa <strong>tidak dikenakan fidyah</strong> selagi dia menqadanya sebelum Ramadan berikutnya. "
           f'Cara qada dan niatnya: <a href="{QADA}">Cara Ganti Puasa Qada</a>.</p>'),
        ("kadar", "Kadar Fidyah: 1 Cupak Sehari",
         ul("<strong>1 hari = 1 cupak (mud)</strong> makanan asasi penduduk setempat. Di Malaysia, makanan asasi ialah beras.",
            "1 cupak ialah sukatan isipadu; anggaran beratnya kira-kira <strong>0.6–0.7 kg beras</strong>.",
            "<strong>Kadar dalam ringgit</strong> ditetapkan oleh majlis agama Islam negeri setiap tahun berdasarkan harga beras, sama seperti zakat fitrah. "
            "Semak laman rasmi majlis agama atau pusat zakat negeri anda sebelum membayar.",
            "Fidyah kerana lewat qada <strong>berganda mengikut tahun</strong>: 10 hari yang dilewatkan 2 Ramadan = 20 cupak.")
         + f'<div class="{P}-box amber"><strong>🧮 Kira fidyah anda:</strong> guna <a href="{TBB_FIDYAH}">Kalkulator Fidyah (kadar ikut negeri)</a> untuk jumlah cupak dan ringgit mengikut kadar majlis agama negeri anda.</div>'
         + f'<p>Perlu kadar zakat fitrah negeri juga? Lihat <a href="{ZF}">kadar zakat fitrah semua negeri</a>.</p>'),
        ("bayar", "Cara Bayar Fidyah dan Niatnya",
         ul("<strong>Kepada siapa</strong>: fakir atau miskin sahaja, bukan kepada semua asnaf zakat. Beberapa cupak boleh diberi kepada seorang miskin, tetapi satu cupak tidak dibahagi dua.",
            "<strong>Melalui siapa</strong>: kebanyakan negeri menerima bayaran tunai di kaunter atau dalam talian melalui majlis agama atau pusat zakat negeri, yang menyalurkannya kepada fakir miskin.",
            "<strong>Bila</strong>: fidyah warga emas dan pesakit kekal boleh dibayar pada hari berkenaan atau selepasnya, tetapi tidak boleh didahulukan sebelum Ramadan bermula. "
            "Fidyah lewat qada boleh dibayar bila-bila masa, dan lebih baik disegerakan.",
            "<strong>Niat</strong> dalam hati ketika menyerahkan, contohnya: <em>“Ini fidyah puasa yang wajib atasku kerana Allah Taala.”</em> Jika membayar bagi pihak orang lain, niatkan bagi pihaknya."))
        ,
        ("si-mati", "Fidyah untuk Si Mati yang Ada Hutang Puasa",
         "<p>Jika seseorang meninggal dunia dengan hutang puasa yang <strong>sempat</strong> diqadanya tetapi tidak diqada, ada dua pendapat dalam mazhab Syafi'i:</p>"
         + ul("<strong>Fidyah dari harta pusaka</strong>, 1 cupak bagi setiap hari, dibayar sebelum harta dibahagi (pendapat yang masyhur).",
              "<strong>Waris (wali) berpuasa untuknya</strong>, berdasarkan hadis: “Sesiapa meninggal dunia dan dia mempunyai hutang puasa, walinya berpuasa untuknya.”"
              + ref("HR Al-Bukhari, no. 1952; Muslim, no. 1147") + " Imam An-Nawawi memilih pendapat ini.")
         + "<p>Jika dia meninggal ketika uzurnya berterusan dan tidak sempat qada (contohnya sakit hingga wafat), <strong>tiada qada dan tiada fidyah</strong> atasnya.</p>"),
    ],
    faq=[("Berapa kadar fidyah puasa sehari?", "1 cupak (mud) beras bagi setiap hari, kira-kira 0.6–0.7 kg. Nilai dalam ringgit ditetapkan oleh majlis agama Islam negeri setiap tahun."),
         ("Siapa wajib bayar fidyah puasa?", "Warga emas atau pesakit yang tidak mampu berpuasa, ibu mengandung atau menyusu yang berbuka kerana bimbangkan anak, orang yang melewatkan qada melepasi Ramadan berikutnya tanpa uzur, dan si mati yang ada hutang puasa (dari harta pusaka)."),
         ("Ibu mengandung perlu qada dan bayar fidyah?", "Jika berbuka kerana bimbangkan anak: qada dan fidyah. Jika bimbangkan diri sendiri, atau diri dan anak: qada sahaja (mazhab Syafi'i)."),
         ("Adakah fidyah berganda jika lewat qada bertahun-tahun?", "Ya, menurut pendapat muktamad mazhab Syafi'i fidyah berganda mengikut bilangan Ramadan yang berlalu tanpa qada tanpa uzur."),
         ("Boleh bayar fidyah dengan wang?", "Kebanyakan majlis agama negeri di Malaysia menerima fidyah dalam bentuk wang mengikut kadar yang ditetapkan, dan menyalurkannya kepada fakir miskin."),
         ("Siapa penerima fidyah?", "Fakir dan miskin sahaja. Beberapa cupak boleh diberi kepada seorang miskin, tetapi satu cupak tidak boleh dibahagikan kepada dua orang.")],
    refs=["Al-Quran: Al-Baqarah 2:184.", "Sahih Al-Bukhari, no. 1952, 4505; Sahih Muslim, no. 1147.", "Mustafa Al-Khin et al., Al-Fiqh Al-Manhaji 'ala Madzhab Al-Imam Asy-Syafi'i, Kitab As-Siyam.",
          "An-Nawawi, Al-Majmu' Syarh Al-Muhadzdzab, Kitab As-Siyam.", "Majlis agama Islam negeri: kadar fidyah tahunan."],
    related=[(HUTANG, "Cara Bayar Hutang Puasa Bertahun-tahun", "Qada dan fidyah berganda, dengan kalkulator"), (QADA, "Cara Ganti Puasa Qada", "Niat dan panduan qada"),
             (NIAT_RAMADAN, "Niat Puasa Ramadan", "Lafaz niat harian dan sebulan")])))

# 3 ---------------------------------------------------------------- Iktikaf
P = "ilmx-ik"
NIAT_IK = ("نَوَيْتُ الِاعْتِكَافَ فِي هٰذَا الْمَسْجِدِ لِلّٰهِ تَعَالَى",
           "Nawaitul-i'tikafa fi hadzal-masjidi lillahi ta'ala.",
           "Sahaja aku beriktikaf di dalam masjid ini kerana Allah Taala.")
NIAT_IK_TEMPOH = ("نَوَيْتُ الِاعْتِكَافَ فِي هٰذَا الْمَسْجِدِ مَا دُمْتُ فِيهِ لِلّٰهِ تَعَالَى",
                  "Nawaitul-i'tikafa fi hadzal-masjidi ma dumtu fihi lillahi ta'ala.",
                  "Sahaja aku beriktikaf di dalam masjid ini selama aku berada di dalamnya kerana Allah Taala.")
POSTS.append(("iktikaf", b7(
    ns=P, url=IKTIKAF,
    title="Iktikaf: Niat, Maksud, Syarat Sah & Cara Iktikaf di Masjid",
    desc="Panduan iktikaf mazhab Syafi'i: maksud, niat iktikaf di masjid (Arab & rumi), syarat sah, perkara membatalkan, hukum di surau dan amalan 10 malam terakhir.",
    h1="Iktikaf: Niat, Syarat & Cara di Masjid",
    img=img("iktikaf", "Sunnah Ramadan", "Iktikaf di Masjid", "Niat, syarat sah & perkara membatalkan", "وَأَنْتُمْ عَاكِفُونَ فِي الْمَسَاجِدِ"),
    alt="Panduan iktikaf di masjid: niat, syarat sah dan cara", refshort="Al-Quran, Sahih Al-Bukhari, Sahih Muslim, Al-Fiqh Al-Manhaji",
    lead="Sunnah yang Nabi SAW lakukan setiap Ramadan hingga wafat: maksud iktikaf, lafaz niat, rukun dan syarat sah, perkara yang membatalkan, dan hukum iktikaf di surau mengikut mazhab Syafi'i.",
    about=["Iktikaf", "Niat iktikaf", "10 malam terakhir Ramadan"],
    answer="Iktikaf ialah <strong>berdiam diri di dalam masjid dengan niat beriktikaf</strong>. Niatnya: <strong>“Nawaitul-i'tikafa fi hadzal-masjidi lillahi ta'ala”</strong> "
           "(Sahaja aku beriktikaf di dalam masjid ini kerana Allah Taala). Dalam mazhab Syafi'i ia <strong>sah walaupun sekejap</strong>, asalkan melebihi kadar tamakninah, "
           "dilakukan oleh Muslim yang berakal dan <strong>suci daripada hadas besar</strong>, dan mesti di dalam <strong>masjid</strong>. Iktikaf paling dituntut pada 10 hari terakhir Ramadan.",
    sections=[
        ("maksud", "Maksud dan Dalil Iktikaf",
         "<p>Dari segi bahasa, iktikaf bermaksud menetap atau berdiam pada sesuatu. Dari segi syarak, ia ialah <strong>berdiam di dalam masjid oleh orang tertentu dengan niat</strong>.</p>"
         + ul("“…dan janganlah kamu campuri mereka (isteri) ketika kamu sedang beriktikaf di dalam masjid.”" + ref("Al-Baqarah 2:187"),
              "Nabi SAW beriktikaf pada 10 hari terakhir Ramadan sehingga baginda wafat, kemudian isteri-isteri baginda beriktikaf selepas baginda." + ref("HR Al-Bukhari, no. 2026; Muslim, no. 1172"),
              "Baginda beriktikaf 10 hari setiap Ramadan, dan pada tahun baginda wafat, baginda beriktikaf 20 hari." + ref("HR Al-Bukhari, no. 2044"))
         + "<p>Hukumnya <strong>sunat</strong> pada bila-bila masa, dan sunat muakkad pada 10 hari terakhir Ramadan kerana mencari <a href=\"" + LQ + "\">Lailatul Qadar</a>. "
           "Ia menjadi wajib jika dinazarkan.</p>"),
        ("niat", "Niat Iktikaf di Masjid",
         dc(P, "Niat iktikaf (umum)", *NIAT_IK, "Lafaz niat oleh ulama mazhab Syafi'i · niat di dalam hati sudah memadai",
            "Dibaca ketika berada di dalam masjid. Iktikaf berterusan selagi tidak keluar dari masjid.")
         + dc(P, "Niat iktikaf selama berada di masjid", *NIAT_IK_TEMPOH, "Lafaz niat oleh ulama mazhab Syafi'i",
              "Sesuai untuk iktikaf tanpa tempoh tertentu, contohnya sepanjang malam.")
         + "<p>Niat ialah lintasan di dalam hati; lafaz membantu menghadirkannya. Jika anda keluar dari masjid lalu masuk semula, <strong>berniat semula</strong> kerana iktikaf sunat yang tidak "
           f'ditentukan tempohnya tamat apabila keluar. Ketika masuk, baca <a href="{DOA_MASJID}">doa masuk masjid</a> dan solat tahiyatul masjid'
           + ref("HR Al-Bukhari, no. 444; Muslim, no. 714") + ".</p>"),
        ("syarat", "Rukun dan Syarat Sah Iktikaf",
         table(["Rukun / syarat", "Huraian"], [
             ["Niat", "Berniat iktikaf; bagi iktikaf nazar, niatkan fardu"],
             ["Orang yang beriktikaf", "Muslim, berakal, dan suci daripada hadas besar (junub, haid, nifas)"],
             ["Berdiam (labth)", "Melebihi kadar tamakninah dalam solat; tidak disyaratkan puasa atau tempoh minimum sehari dalam mazhab Syafi'i"],
             ["Tempat", "Di dalam masjid. Masjid jamek lebih afdal jika iktikaf melepasi hari Jumaat"]])
         + "<p>Orang yang <strong>berhadas kecil</strong> masih sah iktikafnya, tetapi lebih afdal dalam keadaan berwuduk.</p>"),
        ("surau", "Hukum Iktikaf di Surau",
         "<p>Dalam mazhab Syafi'i, iktikaf hanya sah di dalam <strong>masjid</strong>, iaitu bangunan yang diwakafkan sebagai masjid. "
           "<strong>Surau atau musolla yang tidak diwakafkan sebagai masjid tidak sah untuk iktikaf</strong>, walaupun solat berjemaah di sana tetap sah dan berpahala.</p>"
         + ul("Sebahagian surau di Malaysia telah diwakafkan sebagai masjid. Tanya pihak pengurusan surau atau majlis agama negeri jika ragu.",
              "Bahagian tambahan seperti serambi atau ruang solat tingkat atas sah jika ia termasuk kawasan yang diwakafkan sebagai masjid.",
              f'Cari masjid berdekatan untuk iktikaf dengan <a href="{MASJID}">peta masjid & surau Malaysia</a>.')
         + "<p>Wanita sah beriktikaf di masjid dengan izin suami (bagi yang berkahwin) dan jika aman daripada fitnah. Dalam mazhab Syafi'i, ruang solat di rumah tidak sah untuk iktikaf.</p>"),
        ("batal", "Perkara yang Membatalkan Iktikaf",
         ul("Jimak (hubungan suami isteri), walaupun di luar masjid" + ref("Al-Baqarah 2:187") + ".",
            "Keluar dari masjid tanpa keperluan. Nabi SAW tidak masuk ke rumah ketika beriktikaf kecuali untuk hajat manusia" + ref("HR Al-Bukhari, no. 2029; Muslim, no. 297")
            + ". Keluar untuk qadha hajat, mandi wajib atau makan jika tiada kemudahan di masjid tidak memutuskan iktikaf yang berturut-turut.",
            "Haid atau nifas, kerana diwajibkan keluar dari masjid.",
            "Gila, pengsan yang lama atau mabuk dengan sengaja.",
            "Murtad.")
         + f'<p>Iktikaf tidak membatalkan puasa, dan puasa tidak disyaratkan untuk iktikaf. Perkara yang membatalkan puasa pula: <a href="{BATAL}">senarai lengkap</a>.</p>'),
        ("amalan", "Amalan Ketika Iktikaf",
         ul("Solat fardu berjemaah dan qiamullail: tarawih, tahajjud dan witir.",
            "Membaca dan mentadabbur Al-Quran. Rancang khatam dengan <a href=\"" + KHATAM + "\">Jadual Khatam Al-Quran</a>.",
            "Doa Lailatul Qadar, zikir dan istighfar.",
            "Elakkan perbualan kosong, media sosial dan berjual beli di dalam masjid.")
         + grade([("Solat sunat khas iktikaf", "Tiada dalam hadis; yang sunat ialah tahiyatul masjid (HR Al-Bukhari, no. 444)", NOSRC),
                  ("Iktikaf 10 hari Ramadan menyamai dua haji dan dua umrah", "HR Al-Baihaqi dalam Syu'ab Al-Iman; dinilai palsu (maudhu') oleh ulama hadis", NOSRC),
                  ("Iktikaf sehari menjauhkan dari neraka sejauh tiga parit", "HR At-Tabarani; sanadnya dhaif", DHAIF)], head="Kelebihan yang tersebar")),
    ],
    faq=[("Apakah niat iktikaf di masjid?", "Nawaitul-i'tikafa fi hadzal-masjidi lillahi ta'ala: Sahaja aku beriktikaf di dalam masjid ini kerana Allah Taala. Niat dalam hati sudah memadai."),
         ("Berapa lama minimum iktikaf?", "Dalam mazhab Syafi'i, iktikaf sah dengan berdiam di masjid melebihi kadar tamakninah, iaitu sekejap, asalkan disertai niat."),
         ("Sah iktikaf di surau?", "Tidak sah dalam mazhab Syafi'i jika surau itu tidak diwakafkan sebagai masjid. Tanya pihak surau atau majlis agama jika ragu."),
         ("Apakah syarat sah iktikaf?", "Islam, berakal, suci daripada hadas besar, berniat, dan berdiam di dalam masjid melebihi kadar tamakninah."),
         ("Perlu berpuasa untuk iktikaf?", "Tidak. Dalam mazhab Syafi'i, puasa bukan syarat sah iktikaf; iktikaf sah pada siang atau malam, di dalam atau di luar Ramadan."),
         ("Wanita haid boleh beriktikaf?", "Tidak. Wanita haid dan nifas dilarang berdiam di dalam masjid, dan haid membatalkan iktikaf.")],
    refs=["Al-Quran: Al-Baqarah 2:125, 2:187.", "Sahih Al-Bukhari, no. 444, 2026, 2029, 2044.", "Sahih Muslim, no. 297, 714, 1172.",
          "Mustafa Al-Khin et al., Al-Fiqh Al-Manhaji, Kitab Al-I'tikaf.", "An-Nawawi, Al-Majmu' Syarh Al-Muhadzdzab, Kitab Al-I'tikaf.",
          "Al-Baihaqi, Syu'ab Al-Iman; At-Tabarani, Al-Mu'jam Al-Awsat (riwayat kelebihan iktikaf, dengan status)."],
    related=[(LQ, "Doa Lailatul Qadar 1448H", "Tarikh malam ganjil dan amalan berdalil"), (MASJID, "Cari Masjid Berdekatan", "Peta masjid & surau seluruh Malaysia"),
             (TARAWIH, "Solat Tarawih", "Niat, cara dan bilangan rakaat")])))

if __name__ == "__main__":
    write(POSTS)
