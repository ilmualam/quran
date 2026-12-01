"""Batch 6: Rejab 1448H cluster, three NEW www.ilmualam.com posts published before 1 Rejab (11 Dec 2026, JAKIM takwim).
Keyword research (Ubersuggest, Malaysia, Dec 2026): doa rejab 2,900/mo SD 26 (+ "doa rejab syaaban ramadhan" 720, "doa rejab 2026" 260);
amalan bulan rejab 1,900 SD 21; puasa rejab 1,600 SD 15 (+ "puasa rejab 2026" 590, "puasa rejab berapa hari" 320,
"niat puasa rejab dan puasa ganti" 210, "niat puasa rejab dan sunat isnin/khamis" 250). No existing post on either site.
Hijri dates come from the Hijri column of JAKIM's WLY01 timetable (assets/data/solat/WLY01-2026.json / -2027.json).
Publish: PYTHONPATH=tools python3 tools/blog/apply_new.py batch6 [--dry]"""
from gen import write, Q
from cards import card as img
from batch3 import ul, ref, dc, grade, base, SAHIH, HASAN, DHAIF, NOSRC, table

W = "https://www.ilmualam.com/"
MOD, MODMS = "2026-12-02", "2 Disember 2026"
NEW = {"doa-bulan-rejab": ("Doa Bulan Rejab", W + "2026/12/doa-bulan-rejab.html"),
       "puasa-rejab": ("Puasa Rejab", W + "2026/12/puasa-rejab.html"),
       "amalan-bulan-rejab": ("Amalan Bulan Rejab", W + "2026/12/amalan-bulan-rejab.html")}
# 12:30 MYT: the 20:30 slot already carries the scheduled drafts queue
WHEN = {"doa-bulan-rejab": "2026-12-02T12:30:00+08:00", "puasa-rejab": "2026-12-04T12:30:00+08:00",
        "amalan-bulan-rejab": "2026-12-07T12:30:00+08:00"}
DOA, PUASA, AMALAN = (NEW[k][1] for k in ("doa-bulan-rejab", "puasa-rejab", "amalan-bulan-rejab"))
KALENDAR = Q + "kalendar-hijrah/"
QADA_PUASA = W + "2025/11/cara-ganti-puasa-qada.html"
DOA_BUKA = W + "2025/12/doa-berbuka-niat-puasa.html"
ZIKIR = W + "2025/12/zikir-harian-sahih.html"
SOLAT_QADA = W + "2026/04/cara-solat-qada.html"
ADAB_DOA = W + "2025/10/adab-adab-berdoa.html"

# 1448H dates (JAKIM): 1 Rejab = Jumaat 11 Dis 2026; 27 Rejab = Rabu 6 Jan 2027; 1 Syaaban = Ahad 10 Jan 2027; 1 Ramadan = 8 Feb 2027
TARIKH = table(["Peristiwa", "Hijrah", "Masihi (jangkaan JAKIM)"], [
    ["Awal Rejab", "1 Rejab 1448H", "Jumaat, 11 Disember 2026"],
    ["Hari putih (ayyamul bidh)", "13–15 Rejab 1448H", "Rabu–Jumaat, 23–25 Disember 2026"],
    ["Israk dan Mikraj", "27 Rejab 1448H", "Rabu, 6 Januari 2027 (malamnya Selasa malam)"],
    ["Akhir Rejab", "30 Rejab 1448H", "Sabtu, 9 Januari 2027"],
    ["Awal Syaaban", "1 Syaaban 1448H", "Ahad, 10 Januari 2027"],
    ["Awal Ramadan", "1 Ramadan 1448H", "Isnin, 8 Februari 2027 (tertakluk pengisytiharan)"]])
TARIKH_NOTE = (f'<p>Tarikh daripada takwim JAKIM. Semak kalendar penuh di <a href="{KALENDAR}">Kalendar Hijrah 1448H</a>. '
               "Tarikh Ramadan rasmi diumumkan oleh Penyimpan Mohor Besar Raja-Raja selepas rukyah hilal.</p>")


def b6(**k):
    k.setdefault("modified", MOD); k.setdefault("modms", MODMS); k.setdefault("published", MOD); k.setdefault("pubms", MODMS)
    k.setdefault("crumb", ("Amalan Bulan Islam", W + "search/label/Amalan"))
    return base(**k)


POSTS = []

# 1 ---------------------------------------------------------------- Doa bulan Rejab
P = "ilmx-dr"
DOA_RS = ("اللّٰهُمَّ بَارِكْ لَنَا فِي رَجَبَ وَشَعْبَانَ وَبَلِّغْنَا رَمَضَانَ",
          "Allahumma barik lana fi Rajaba wa Sya'bana wa ballighna Ramadhan.",
          "Ya Allah, berkatilah kami pada bulan Rejab dan Syaaban, dan sampaikanlah kami ke bulan Ramadan.")
DOA_HILAL = ("اللّٰهُمَّ أَهِلَّهُ عَلَيْنَا بِالْيُمْنِ وَالْإِيمَانِ وَالسَّلَامَةِ وَالْإِسْلَامِ، رَبِّي وَرَبُّكَ اللّٰهُ",
             "Allahumma ahillahu 'alaina bil-yumni wal-imani was-salamati wal-islam, rabbi wa rabbukallah.",
             "Ya Allah, terbitkanlah anak bulan ini kepada kami dengan keberkatan, keimanan, keselamatan dan Islam. Tuhanku dan Tuhanmu ialah Allah.")
DOA_AFIAT = ("اللّٰهُمَّ إِنِّي أَسْأَلُكَ الْعَفْوَ وَالْعَافِيَةَ فِي الدُّنْيَا وَالْآخِرَةِ",
             "Allahumma inni as-alukal-'afwa wal-'afiyata fid-dunya wal-akhirah.",
             "Ya Allah, aku memohon kepada-Mu keampunan dan kesejahteraan di dunia dan akhirat.")
POSTS.append(("doa-bulan-rejab", b6(
    ns=P, url=DOA,
    title="Doa Bulan Rejab 1448H: Doa Rejab, Syaaban & Ramadan (Rumi & Maksud)",
    desc="Doa bulan Rejab “Allahumma barik lana fi Rajab wa Sya'ban” dalam Arab, rumi dan maksud, status hadisnya, doa melihat anak bulan dan tarikh Rejab 1448H.",
    h1="Doa Bulan Rejab: Arab, Rumi & Maksud",
    img=img("doa-bulan-rejab", "Doa Bulan Islam", "Doa Bulan Rejab", "Rejab, Syaaban & sampaikan kami ke Ramadan", "اللّٰهُمَّ بَارِكْ لَنَا فِي رَجَبَ"),
    alt="Doa bulan Rejab dalam tulisan Arab, rumi dan maksud", refshort="Musnad Ahmad, Sunan At-Tirmizi, Al-Adzkar An-Nawawi",
    lead="Lafaz doa Rejab yang popular, doa melihat anak bulan Rejab, dan doa umum yang sahih untuk diamalkan sepanjang Rejab 1448H, dengan status setiap riwayat dinyatakan.",
    about=["Doa bulan Rejab", "Bulan Rejab", "Doa melihat anak bulan"],
    answer="Doa bulan Rejab yang masyhur ialah <strong>“Allahumma barik lana fi Rajaba wa Sya'bana wa ballighna Ramadhan”</strong> "
           "(Ya Allah, berkatilah kami pada bulan Rejab dan Syaaban, dan sampaikanlah kami ke bulan Ramadan). Ia diriwayatkan oleh Imam Ahmad dan lain-lain dengan <strong>sanad yang dhaif</strong>, "
           "namun maknanya baik dan ulama membenarkan ia dibaca sebagai doa umum. 1 Rejab 1448H jatuh pada <strong>Jumaat, 11 Disember 2026</strong>.",
    sections=[
        ("doa-rejab", "Doa Rejab, Syaaban dan Ramadan",
         dc(P, "Doa bulan Rejab", *DOA_RS, "HR Ahmad dalam Al-Musnad; Ibnu As-Sunni; Al-Baihaqi dalam Syu'ab Al-Iman · sanad dhaif",
            "Sebahagian riwayat menyebut “wa barik lana fi Ramadhan” (berkatilah kami pada Ramadan) di hujungnya.")
         + "<p>Doa ini boleh dibaca bila-bila masa sepanjang Rejab dan Syaaban, contohnya selepas solat fardu atau ketika berdoa pada waktu mustajab. "
           "Tiada bilangan atau waktu khusus yang ditetapkan.</p>"),
        ("status", "Status Hadis Doa Rejab",
         grade([("Doa “Allahumma barik lana fi Rajab wa Sya'ban wa ballighna Ramadhan”", "HR Ahmad; Al-Baihaqi; sanad mengandungi Zaidah bin Abi Ar-Ruqad (munkar al-hadith menurut Al-Bukhari) dan Ziyad An-Numairi (dhaif)", DHAIF),
                ("Doa melihat anak bulan", "HR At-Tirmizi, no. 3451; dinilai hasan oleh At-Tirmizi", HASAN),
                ("Doa memohon keampunan dan afiat", "HR Abu Daud, no. 5074; Ibnu Majah, no. 3871", SAHIH)], head="Doa")
         + "<p>Imam An-Nawawi menjelaskan dalam mukadimah <em>Al-Adzkar</em> bahawa ulama membenarkan beramal dengan hadis dhaif dalam bab fadhilat dan doa, selagi tidak terlalu lemah atau palsu, "
           "dan tidak diyakini sebagai sunnah yang thabit. Doa Rejab memenuhi syarat ini: maknanya memohon keberkatan dan dipanjangkan umur hingga Ramadan, iaitu doa yang baik.</p>"),
        ("anak-bulan", "Doa Melihat Anak Bulan Rejab",
         dc(P, "Doa melihat anak bulan (hilal)", *DOA_HILAL, "HR At-Tirmizi, no. 3451 · hasan",
            "Sunat dibaca ketika melihat anak bulan setiap awal bulan Hijrah, bukan khusus Rejab.")
         + "<p>Anak bulan Rejab 1448H dijangka kelihatan pada petang Khamis, 10 Disember 2026. Rejab ialah salah satu daripada <strong>empat bulan haram</strong> "
           "(Zulkaedah, Zulhijjah, Muharam dan Rejab)" + ref("At-Taubah 9:36; HR Al-Bukhari, no. 3197; Muslim, no. 1679") + ", bulan yang dimuliakan dan dosa di dalamnya lebih berat.</p>"),
        ("doa-umum", "Doa Sahih untuk Diamalkan Sepanjang Rejab",
         dc(P, "Doa memohon keampunan dan afiat", *DOA_AFIAT, "HR Abu Daud, no. 5074 · sahih",
            "Nabi SAW tidak pernah meninggalkan doa ini pada waktu pagi dan petang.")
         + ul("Istighfar dan <a href=\"" + ZIKIR + "\">zikir harian yang sahih</a>, kerana dosa pada bulan haram lebih berat.",
              "Doa antara azan dan iqamah, ketika sujud dan pada sepertiga malam terakhir, waktu mustajab yang sahih sepanjang tahun.",
              "Doa memohon dipanjangkan umur dalam ketaatan hingga Ramadan, dengan bahasa sendiri.")
         + f'<p>Adab supaya doa lebih diterima: <a href="{ADAB_DOA}">Adab-Adab Berdoa</a>.</p>'),
        ("tarikh", "Tarikh Rejab 1448H", TARIKH + TARIKH_NOTE),
        ("tiada-sumber", "Doa Rejab yang Tiada Sumber Sahih",
         grade([("Doa atau istighfar Rejab yang panjang dengan pahala tertentu bagi setiap bacaan", "Tiada dalam kitab hadis muktabar", NOSRC),
                ("Membaca “Rabbighfirli warhamni wa tub 'alayya” 70 kali pagi dan petang dengan ganjaran tubuh tidak disentuh api neraka", "Riwayat palsu tentang kelebihan Rejab", NOSRC)], head="Amalan yang tersebar")
         + "<p>Lafaz istighfar dan doa tersebut tetap baik dibaca sebagai zikir umum, tetapi <strong>jangan menyandarkan janji pahala khusus kepada Nabi SAW</strong> tanpa sumber yang sahih" + ref("HR Al-Bukhari, no. 110") + ".</p>"
         + f'<p>Senarai penuh amalan Rejab yang ada dalil: <a href="{AMALAN}">Amalan Bulan Rejab</a>. Panduan puasa: <a href="{PUASA}">Puasa Rejab 1448H</a>.</p>'),
    ],
    faq=[("Apakah doa bulan Rejab?", "“Allahumma barik lana fi Rajaba wa Sya'bana wa ballighna Ramadhan”: Ya Allah, berkatilah kami pada bulan Rejab dan Syaaban, dan sampaikanlah kami ke bulan Ramadan."),
         ("Adakah doa Rejab hadis sahih?", "Tidak. Ia diriwayatkan oleh Imam Ahmad dan lain-lain dengan sanad yang dhaif, tetapi ulama membenarkan ia dibaca sebagai doa umum kerana maknanya baik."),
         ("Bilakah 1 Rejab 1448H?", "Jumaat, 11 Disember 2026 menurut takwim JAKIM. 27 Rejab (Israk dan Mikraj) jatuh pada Rabu, 6 Januari 2027."),
         ("Bilakah waktu membaca doa Rejab?", "Tiada waktu atau bilangan khusus. Ia boleh dibaca sepanjang Rejab dan Syaaban, contohnya selepas solat fardu."),
         ("Apakah doa melihat anak bulan?", "“Allahumma ahillahu 'alaina bil-yumni wal-imani was-salamati wal-islam, rabbi wa rabbukallah” (HR At-Tirmizi 3451, hasan).")],
    refs=["Al-Quran: At-Taubah 9:36.", "Sahih Al-Bukhari, no. 110, 3197; Sahih Muslim, no. 1679.", "Musnad Ahmad (Musnad Anas bin Malik); Al-Baihaqi, Syu'ab Al-Iman.",
          "Sunan At-Tirmizi, no. 3451; Sunan Abu Daud, no. 5074; Sunan Ibnu Majah, no. 3871.", "An-Nawawi, Al-Adzkar, mukadimah (beramal dengan hadis dhaif dalam fadhilat).",
          "Ibnu Hajar Al-Asqalani, Tabyin Al-'Ajab bima Warada fi Fadhli Rajab.", "Takwim Hijri JAKIM 1448H (e-solat.gov.my)."],
    related=[(PUASA, "Puasa Rejab 1448H", "Tarikh, niat dan hukum mengikut mazhab Syafi'i"), (AMALAN, "Amalan Bulan Rejab", "Yang ada dalil dan yang tiada sumber"),
             (KALENDAR, "Kalendar Hijrah 1448H", "Tarikh Islam penting tahun ini")])))

# 2 ---------------------------------------------------------------- Puasa Rejab
P = "ilmx-pr"
NIAT_RJ = ("نَوَيْتُ صَوْمَ غَدٍ عَنْ أَدَاءِ سُنَّةِ رَجَبَ لِلّٰهِ تَعَالَى",
           "Nawaitu sauma ghadin 'an ada'i sunnati Rajaba lillahi ta'ala.",
           "Sahaja aku berpuasa esok hari, menunaikan sunat bulan Rejab, kerana Allah Ta'ala.")
NIAT_QADA = ("نَوَيْتُ صَوْمَ غَدٍ عَنْ قَضَاءِ فَرْضِ رَمَضَانَ لِلّٰهِ تَعَالَى",
             "Nawaitu sauma ghadin 'an qadha'i fardhi Ramadhana lillahi ta'ala.",
             "Sahaja aku berpuasa esok hari, mengganti fardu Ramadan, kerana Allah Ta'ala.")
DOA_BERBUKA = ("ذَهَبَ الظَّمَأُ وَابْتَلَّتِ الْعُرُوقُ وَثَبَتَ الْأَجْرُ إِنْ شَاءَ اللّٰهُ",
               "Dzahabaz-zama'u wabtallatil-'uruqu wa thabatal-ajru insya-Allah.",
               "Telah hilang dahaga, telah basah urat-urat, dan telah tetap pahala, insya-Allah.")
POSTS.append(("puasa-rejab", b6(
    ns=P, url=PUASA,
    title="Puasa Rejab 2026 (1448H): Tarikh, Niat, Hukum & Gabung Puasa Ganti",
    desc="Puasa Rejab 2026: tarikh 1 Rejab 1448H, niat puasa Rejab, niat gabung puasa ganti, Isnin dan Khamis, berapa hari, hukum mazhab Syafi'i dan status hadis.",
    h1="Puasa Rejab 1448H: Tarikh, Niat & Hukum",
    img=img("puasa-rejab", "Puasa Sunat", "Puasa Rejab 1448H", "Tarikh, niat, hukum & gabung puasa ganti", "صَوْمُ رَجَبَ"),
    alt="Panduan puasa Rejab 1448H: tarikh, niat dan hukum", refshort="Sahih Muslim, Sunan Abu Daud, Al-Majmu' An-Nawawi",
    lead="Bilakah mula puasa Rejab 2026, lafaz niat puasa Rejab, cara menggabungkan niat dengan puasa ganti Ramadan atau puasa Isnin Khamis, dan apa kata mazhab Syafi'i tentang kelebihannya.",
    about=["Puasa Rejab", "Niat puasa Rejab", "Puasa sunat"],
    answer="Puasa Rejab 1448H boleh dimulakan pada <strong>Jumaat, 11 Disember 2026</strong> (1 Rejab) hingga <strong>Sabtu, 9 Januari 2027</strong>. "
           "Dalam mazhab Syafi'i ia <strong>sunat</strong> kerana Rejab ialah bulan haram, dan puasa pada bulan haram digalakkan <em>(HR Abu Daud, no. 2428; Al-Majmu')</em>. "
           "Tiada bilangan hari yang ditetapkan. Niatnya: <strong>“Nawaitu sauma ghadin 'an ada'i sunnati Rajaba lillahi ta'ala.”</strong> "
           "Hadis yang menjanjikan pahala khusus bagi setiap hari puasa Rejab adalah <strong>palsu</strong>.",
    sections=[
        ("tarikh", "Tarikh Puasa Rejab 2026 (1448H)", TARIKH
         + table(["Puasa sunat dalam Rejab 1448H", "Tarikh"], [
             ["Isnin", "14, 21, 28 Disember 2026 · 4 Januari 2027"],
             ["Khamis", "17, 24, 31 Disember 2026 · 7 Januari 2027"],
             ["Ayyamul bidh (13, 14, 15 Rejab)", "23, 24, 25 Disember 2026"]])
         + TARIKH_NOTE),
        ("hukum", "Hukum Puasa Rejab Menurut Mazhab Syafi'i",
         "<p>Puasa dalam bulan Rejab hukumnya <strong>sunat</strong>. Dalilnya bersifat umum, bukan khusus untuk Rejab:</p>"
         + grade([("Nabi SAW menyuruh berpuasa pada bulan-bulan haram (“Berpuasalah pada bulan haram dan tinggalkanlah”)", "HR Abu Daud, no. 2428; sanadnya dipertikaikan, dijadikan hujah oleh An-Nawawi", DHAIF),
                  ("Ibnu Abbas: Nabi SAW berpuasa hingga kami menyangka Baginda tidak berbuka, dan berbuka hingga kami menyangka Baginda tidak berpuasa (jawapan kepada soalan tentang puasa Rejab)", "HR Muslim, no. 1157", SAHIH),
                  ("Rejab salah satu daripada empat bulan haram", "At-Taubah 9:36; HR Al-Bukhari, no. 3197", SAHIH),
                  ("Puasa sehari dalam Rejab menyamai puasa sebulan / sungai Rejab di syurga", "Riwayat palsu atau sangat lemah (Ibnu Hajar, Tabyin Al-'Ajab)", NOSRC)], head="Dalil")
         + "<p>Imam An-Nawawi menyebut dalam <em>Syarah Sahih Muslim</em> bahawa tiada larangan dan tiada galakan khusus yang thabit tentang puasa Rejab, "
           "tetapi asal puasa adalah sunat, dan dalam Sunan Abu Daud Nabi SAW menggalakkan puasa pada bulan-bulan haram, dan Rejab termasuk di dalamnya. "
           "Kesimpulannya: <strong>berpuasalah dalam Rejab dengan niat sunat, tanpa meyakini fadhilat palsu</strong>.</p>"),
        ("niat", "Niat Puasa Rejab",
         dc(P, "Niat puasa sunat Rejab", *NIAT_RJ, "Lafaz niat mazhab Syafi'i; niat sebenar di dalam hati",
            "Bagi puasa sunat, niat sah sebelum gelincir matahari (Zohor) jika belum makan, minum atau melakukan perkara yang membatalkan puasa sejak Subuh.")
         + "<p>Untuk niat pada hari yang sama, tukar “ghadin” (esok) kepada “hadzal-yaumi” (hari ini).</p>"
         + dc(P, "Doa berbuka puasa", *DOA_BERBUKA, "HR Abu Daud, no. 2357 · hasan", "Dibaca selepas berbuka.")
         + f'<p>Lafaz niat puasa lain dan doa berbuka: <a href="{DOA_BUKA}">Doa Berbuka & Niat Puasa</a>.</p>'),
        ("gabung", "Gabung Niat Puasa Rejab dengan Puasa Ganti atau Isnin Khamis",
         table(["Gabungan", "Hukum (mazhab Syafi'i)", "Cara"], [
             ["Puasa ganti Ramadan + Rejab", "Sah sebagai qada. Menurut Syeikh Syamsuddin Ar-Ramli, diharapkan turut mendapat pahala sunat Rejab", "Niat qada (wajib), dan niat sunat dalam hati diikutkan"],
             ["Rejab + Isnin atau Khamis", "Sah, mendapat pahala kedua-duanya kerana kedua-duanya sunat", "Niat puasa sunat; boleh disebut kedua-duanya"],
             ["Rejab + ayyamul bidh", "Sah", "Puasa 13, 14, 15 Rejab"],
             ["Puasa nazar + Rejab", "Sah sebagai nazar", "Niat nazar (wajib) sahaja"]])
         + dc(P, "Niat puasa ganti Ramadan", *NIAT_QADA, "Lafaz niat mazhab Syafi'i",
              "Puasa qada wajib berniat pada malam hari, sebelum terbit fajar.")
         + "<p>Jika masih ada hutang puasa Ramadan, <strong>dahulukan qada</strong> kerana ia wajib, dan masanya semakin suntuk sebelum Ramadan 1448H (8 Februari 2027). "
           f'Cara dan kiraan fidyah jika terlewat: <a href="{QADA_PUASA}">Cara Ganti Puasa Qada</a>.</p>'),
        ("berapa-hari", "Puasa Rejab Berapa Hari?",
         "<p><strong>Tiada bilangan hari yang ditetapkan.</strong> Seseorang boleh berpuasa sehari, beberapa hari, atau mengikut puasa sunat yang biasa seperti Isnin, Khamis dan ayyamul bidh. "
           "Ulama menyatakan makruh berpuasa <strong>sebulan penuh Rejab sahaja</strong> sehingga disamakan dengan Ramadan, dan dianjurkan berbuka sekurang-kurangnya sehari supaya tidak dianggap wajib.</p>"
         + ul("Hari Jumaat (1 Rejab 1448H jatuh pada Jumaat): makruh berpuasa pada hari Jumaat sahaja, kecuali disertakan puasa sehari sebelum atau selepasnya" + ref("HR Al-Bukhari, no. 1985; Muslim, no. 1144") + ".",
              "Puasa pada 27 Rejab (Israk dan Mikraj) dengan niat khusus kelebihan malam Israk Mikraj tiada dalil sahih; berpuasa pada hari itu dengan niat puasa sunat Rejab atau puasa biasa adalah harus.")),
    ],
    faq=[("Bilakah tarikh puasa Rejab 2026?", "1 Rejab 1448H jatuh pada Jumaat, 11 Disember 2026, dan Rejab berakhir pada Sabtu, 9 Januari 2027 (takwim JAKIM)."),
         ("Apakah niat puasa Rejab?", "“Nawaitu sauma ghadin 'an ada'i sunnati Rajaba lillahi ta'ala”: Sahaja aku berpuasa esok hari, menunaikan sunat bulan Rejab, kerana Allah Ta'ala."),
         ("Puasa Rejab berapa hari?", "Tiada bilangan yang ditetapkan. Berpuasalah semampunya, tetapi jangan berpuasa sebulan penuh Rejab sahaja sehingga disamakan dengan Ramadan."),
         ("Boleh gabung puasa ganti dengan puasa Rejab?", "Boleh. Niat puasa qada Ramadan; puasanya sah sebagai qada dan menurut Ar-Ramli diharapkan turut mendapat pahala sunat Rejab."),
         ("Adakah puasa Rejab sunat?", "Ya menurut mazhab Syafi'i, kerana Rejab ialah bulan haram dan puasa pada bulan haram digalakkan, walaupun tiada hadis sahih tentang fadhilat khusus puasa Rejab."),
         ("Adakah hadis puasa sehari Rejab seperti sebulan sahih?", "Tidak. Ibnu Hajar menghimpunkan riwayat fadhilat Rejab dalam Tabyin Al-'Ajab dan menilainya palsu atau sangat lemah.")],
    refs=["Al-Quran: At-Taubah 9:36.", "Sahih Al-Bukhari, no. 1985, 3197; Sahih Muslim, no. 1144, 1157.", "Sunan Abu Daud, no. 2357, 2428.",
          "An-Nawawi, Al-Majmu' Syarh Al-Muhazzab, bab puasa sunat; Syarah Sahih Muslim, hadis no. 1157.", "Syamsuddin Ar-Ramli, Fatawa Ar-Ramli (menghimpunkan niat qada dan sunat).",
          "Ibnu Hajar Al-Asqalani, Tabyin Al-'Ajab bima Warada fi Fadhli Rajab.", "Takwim Hijri JAKIM 1448H (e-solat.gov.my)."],
    disclaimer="Panduan ringkas mengikut mazhab Syafi'i. Untuk keadaan khusus seperti hamil, menyusu atau sakit, rujuk pejabat agama Islam negeri anda.",
    related=[(DOA, "Doa Bulan Rejab", "Arab, rumi, maksud dan status hadis"), (QADA_PUASA, "Cara Ganti Puasa Qada", "Niat, tempoh dan fidyah"),
             (AMALAN, "Amalan Bulan Rejab", "Yang ada dalil dan yang tiada sumber")])))

# 3 ---------------------------------------------------------------- Amalan bulan Rejab
P = "ilmx-ar"
POSTS.append(("amalan-bulan-rejab", b6(
    ns=P, url=AMALAN,
    title="Amalan Bulan Rejab 1448H: 7 Amalan Berdalil & Yang Tiada Sumber",
    desc="Amalan bulan Rejab yang ada dalil (puasa, istighfar, menjauhi dosa, qada) dan yang tiada sumber seperti solat Raghaib, dengan status hadis dan tarikh 1448H.",
    h1="Amalan Bulan Rejab: Yang Berdalil & Yang Tiada Sumber",
    img=img("amalan-bulan-rejab", "Amalan Bulan Islam", "Amalan Bulan Rejab", "7 amalan berdalil & yang tiada sumber sahih", "شَهْرُ رَجَبَ"),
    alt="Senarai amalan bulan Rejab yang berdalil dan yang tiada sumber sahih", refshort="Al-Quran, Sahih Al-Bukhari, Sahih Muslim, An-Nawawi",
    lead="Rejab ialah bulan haram yang dimuliakan Allah. Inilah amalan yang ada dalil untuk diisi sepanjang Rejab 1448H, dan amalan popular yang tiada sumber sahih supaya ibadah kita tepat.",
    about=["Amalan bulan Rejab", "Bulan haram", "Solat Raghaib"],
    answer="Amalan bulan Rejab yang ada dalil ialah: <strong>menjauhi dosa</strong> kerana Rejab bulan haram (At-Taubah 9:36), <strong>berpuasa sunat</strong>, <strong>memperbanyak istighfar dan zikir</strong>, "
           "<strong>membaca doa Rejab</strong> sebagai doa umum, <strong>mengqada solat dan puasa</strong>, <strong>bersedekah</strong> dan <strong>bersiap untuk Ramadan</strong>. "
           "Solat Raghaib pada Jumaat pertama Rejab dan janji pahala khusus bagi setiap hari Rejab <strong>tiada sumber sahih</strong>; Imam An-Nawawi menyifatkan solat Raghaib sebagai bid'ah yang tercela.",
    sections=[
        ("kedudukan", "Kedudukan Bulan Rejab",
         "<p>Allah berfirman: “Sesungguhnya bilangan bulan di sisi Allah ialah dua belas bulan… di antaranya empat bulan haram. Maka janganlah kamu menzalimi diri kamu di dalamnya”"
         + ref("At-Taubah 9:36") + ". Nabi SAW menjelaskan empat bulan itu ialah Zulkaedah, Zulhijjah, Muharam dan <strong>Rejab Mudhar</strong>, yang terletak antara Jamadilakhir dan Syaaban"
         + ref("HR Al-Bukhari, no. 3197; Muslim, no. 1679") + ".</p><p>Para ulama menyatakan pahala amal soleh dan dosa maksiat dalam bulan haram lebih besar berbanding bulan lain.</p>"),
        ("amalan", "7 Amalan Bulan Rejab yang Ada Dalil",
         ul("<strong>Menjauhi maksiat dan kezaliman.</strong> Inilah pesanan langsung ayat bulan haram" + ref("At-Taubah 9:36") + ".",
            f'<strong>Berpuasa sunat</strong>, terutama Isnin, Khamis dan ayyamul bidh (23–25 Disember 2026). Panduan lengkap: <a href="{PUASA}">Puasa Rejab 1448H</a>.',
            f'<strong>Memperbanyak istighfar dan zikir</strong> pagi dan petang. Rujuk <a href="{ZIKIR}">zikir harian yang sahih</a>.',
            f'<strong>Membaca doa Rejab</strong> sebagai doa umum memohon keberkatan hingga Ramadan. Lafaz dan statusnya: <a href="{DOA}">Doa Bulan Rejab</a>.',
            f'<strong>Mengqada solat dan puasa</strong> yang tertinggal sebelum Ramadan. Lihat <a href="{SOLAT_QADA}">cara solat qada</a> dan <a href="{QADA_PUASA}">cara ganti puasa</a>.',
            "<strong>Bersedekah dan membantu orang lain</strong>, kerana amal soleh dalam bulan haram lebih besar ganjarannya.",
            "<strong>Qiyamullail dan membaca Al-Quran</strong> sebagai latihan sebelum Ramadan, seperti yang dilakukan oleh salaf yang bersiap enam bulan sebelum Ramadan.", ordered=True)
         + f'<p>Mulakan tadarus dengan <a href="{Q}">Al-Quran Online</a> berserta terjemahan Melayu.</p>'),
        ("tiada-sumber", "Amalan Rejab yang Tiada Sumber Sahih",
         grade([("Solat Raghaib: 12 rakaat pada malam Jumaat pertama Rejab", "An-Nawawi menyifatkannya bid'ah munkarah (Syarah Sahih Muslim; Al-Majmu')", NOSRC),
                ("Pahala khusus bagi setiap hari Rejab (contoh: hari pertama diampunkan dosa 3 tahun)", "Riwayat palsu (Ibnu Al-Jauzi, Al-Maudhu'at)", NOSRC),
                ("“Rejab bulan Allah, Syaaban bulanku dan Ramadan bulan umatku”", "Palsu menurut Ibnu Al-Jauzi dan Ibnu Hajar", NOSRC),
                ("Sungai Rejab di syurga bagi yang berpuasa Rejab", "Sangat lemah (Ibnu Hajar, Tabyin Al-'Ajab)", NOSRC),
                ("Solat sunat khusus malam 27 Rejab dengan bilangan rakaat tertentu", "Tiada dalil sahih", NOSRC)], head="Amalan yang tersebar")
         + "<p>Menolak riwayat palsu tidak bermaksud melarang ibadah. Solat sunat mutlak, puasa dan zikir tetap boleh dilakukan pada bila-bila malam dalam Rejab, "
           "asalkan <strong>tidak dikhususkan dengan cara dan janji pahala yang tiada asal</strong>. Nabi SAW bersabda: “Sesiapa berdusta atas namaku dengan sengaja, maka siapkanlah tempat duduknya di neraka”"
           + ref("HR Al-Bukhari, no. 110") + ".</p>"),
        ("umrah", "Umrah dalam Bulan Rejab",
         "<p>Umrah pada bulan Rejab sah dan berpahala seperti umrah pada bulan lain. Namun riwayat bahawa Nabi SAW berumrah dalam Rejab dinafikan oleh Aisyah RA"
         + ref("HR Al-Bukhari, no. 1776; Muslim, no. 1255") + ", maka tiada kelebihan khusus umrah Rejab. Umrah dalam Ramadan pula pahalanya menyamai haji" + ref("HR Al-Bukhari, no. 1782; Muslim, no. 1256") + ".</p>"
         + f'<p>Panduan langkah demi langkah: <a href="{Q}haji-umrah/cara-umrah/">Cara Mengerjakan Umrah</a>.</p>'),
        ("tarikh", "Tarikh Penting Rejab 1448H", TARIKH + TARIKH_NOTE),
    ],
    faq=[("Apakah amalan bulan Rejab?", "Menjauhi dosa kerana Rejab bulan haram, berpuasa sunat, memperbanyak istighfar dan zikir, membaca doa Rejab, mengqada solat dan puasa, bersedekah serta bersiap untuk Ramadan."),
         ("Adakah solat Raghaib sunat?", "Tidak. Imam An-Nawawi menyifatkan solat Raghaib pada malam Jumaat pertama Rejab sebagai bid'ah yang tercela kerana hadisnya palsu."),
         ("Apakah bulan-bulan haram?", "Zulkaedah, Zulhijjah, Muharam dan Rejab (HR Al-Bukhari 3197; Muslim 1679)."),
         ("Bilakah bulan Rejab 1448H?", "Dari Jumaat, 11 Disember 2026 hingga Sabtu, 9 Januari 2027 menurut takwim JAKIM."),
         ("Adakah umrah Rejab ada kelebihan khusus?", "Tidak. Aisyah RA menafikan Nabi SAW berumrah dalam Rejab (HR Al-Bukhari 1776; Muslim 1255). Kelebihan khusus ada pada umrah Ramadan.")],
    refs=["Al-Quran: At-Taubah 9:36.", "Sahih Al-Bukhari, no. 110, 1776, 1782, 3197.", "Sahih Muslim, no. 1255, 1256, 1679.",
          "An-Nawawi, Syarah Sahih Muslim dan Al-Majmu' (solat Raghaib).", "Ibnu Al-Jauzi, Al-Maudhu'at; Ibnu Hajar Al-Asqalani, Tabyin Al-'Ajab bima Warada fi Fadhli Rajab.",
          "Ibnu Rajab Al-Hanbali, Lata'if Al-Ma'arif, bab Rejab.", "Takwim Hijri JAKIM 1448H (e-solat.gov.my)."],
    related=[(DOA, "Doa Bulan Rejab", "Arab, rumi, maksud dan status hadis"), (PUASA, "Puasa Rejab 1448H", "Tarikh, niat dan gabung puasa ganti"),
             (KALENDAR, "Kalendar Hijrah 1448H", "Tarikh Islam penting tahun ini")])))


if __name__ == "__main__":
    write(POSTS)
