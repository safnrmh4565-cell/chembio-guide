# Sumber: Penuntun Praktik Bioorganik (Politeknik AKA Bogor, 2022) dan Laporan Praktikum Kimia Bioorganik.

BAB = {
    "I. Lipid": range(1, 9),
    "II. Polisakarida": range(9, 14),
    "III. Asam Amino dan Protein": range(14, 22),
    "IV. Enzim": range(22, 25),
    "V. Hormon": range(25, 29),
    "Vitamin": range(29, 31),
}

TEORI_BAB = {
    "I. Lipid": """Lipid merupakan biomolekul penting dalam kebutuhan pangan. Salah satu bentuk lipid adalah trigliserol dan lipoprotein. Trigliserol adalah sumber cadangan kalori berenergi tinggi (menghasilkan sekitar **9 kkal/g**, dibandingkan metabolisme karbohidrat dan protein sekitar **4–5 kkal/g**).

Fungsi biologi lipid bergantung pada struktur kimianya: minyak dan lemak sebagai cadangan makanan; fosfolipid dan sterol sebagai struktur primer pembentuk membran; serta beberapa lipid berperan sebagai kofaktor, *electron carriers*, pigmen pengabsorpsi cahaya, ujung hidrofobik protein, agen pengemulsi, hormon, dan *messenger* intraseluler. Asam lemak merupakan derivat hidrokarbon bertingkat oksidasi rendah. Lipid relatif tidak larut dalam air dan larut dalam pelarut nonpolar seperti eter dan kloroform.

**Klasifikasi Lipid (Diktat hal. 1–2):**
1. **Lipid Sederhana** — ester asam lemak dengan gugus alkohol:
   - *Lemak*: ester asam lemak dengan gliserol (*minyak* merupakan bentuk cair dari lemak).
   - *Lilin*: ester asam lemak berberat molekul besar dengan alkohol monohidrat.
2. **Lipid Kompleks** — ester asam lemak yang mengandung gugus lain teradisi pada gugus alkohol atau asam lemak:
   - *Fosfolipid*: mengandung residu asam fosfat, basa nitrogen, dan substituen lain (misalnya gliserofosfolipid dengan alkohol gliserol dan sfingofosfolipid dengan alkohol sfingosin).
   - *Glikolipid (glikosfingolipid)*: mengandung asam lemak, sfingosin, dan karbohidrat.
   - *Lipid kompleks lainnya*: misalnya sulfolipid, aminolipid, dan lipoprotein.
3. **Lipid Prekursor dan Derivat** — asam lemak, gliserol, steroid, aldehid lemak, badan keton (*keton bodies*), lipid terlarut pada vitamin, dan hormon.""",

    "II. Polisakarida": """Polisakarida merupakan jenis karbohidrat kompleks yang terdiri atas unit monosakarida yang terikat melalui ikatan glikosidik. Secara nomenklatur dibagi menjadi dua, yaitu **homopolisakarida** dan **heteropolisakarida**. Polisakarida cadangan makanan yaitu pati dan glikogen, sedangkan pembentuk struktur molekul yaitu kitin dan selulosa.

**Jenis Polisakarida Utama (Diktat hal. 17–19):**
1. **Pati** — senyawa cadangan pada tumbuhan yang terdiri atas unit glukosa, tersusun atas dua homopolisakarida:
   - *Amilosa (10–30%)*: struktur rantai lurus dengan ikatan glikosidik α-1,4 antara molekul α-D-glukosa; membentuk struktur heliks (rata-rata 8 molekul glukosa per putaran heliks); sukar larut dalam air tetapi dapat membentuk suspensi miselar.
   - *Amilopektin (70–90%)*: polimer glukosa dengan rantai lurus ikatan glikosidik 1–4 dan cabang yang terbentuk melalui ikatan glikosidik 1–6.
2. **Glikogen** — polisakarida cadangan makanan pada hewan (10% dalam liver dan 1–2% dalam otot). Strukturnya mirip amilopektin, tetapi memiliki 8–12 cincin residu pada cabang yang terikat pada ikatan 1–6.
3. **Selulosa** — homopolisakarida yang terdiri atas 100–1000 unit β-D-glukosa yang terpolimerisasi melalui kondensasi dengan ikatan glikosidik 1–4. Pada dinding sel tanaman, fibril selulosa membentuk rantai paralel yang saling bersilangan antar-layer dengan ikatan hidrogen antar-rantai pembentuk mikrofibril, serta membentuk matriks bersama hemiselulosa, pektin, dan ekstensin.""",

    "III. Asam Amino dan Protein": """Protein adalah polimer struktural dan fungsional utama dalam sistem kehidupan yang berperan pada katalisis reaksi metabolisme, transportasi vitamin/mineral/oksigen/bahan bakar, perkembangan sel, pertahanan imunologi, transmisi saraf, kontraksi otot, pembekuan darah, hormon, dan molekul pengatur.

**Struktur Asam Amino, Zwitterion, dan Titik Isoelektrik (Diktat hal. 31–33):**
- Asam amino tersusun dari gugus amina (`-NH2`), gugus karboksil (`-COOH`), dan rantai samping (`R`). Di alam terdapat sekitar 300 asam amino, tetapi hanya 20 asam amino standar yang dikodekan DNA dalam protein.
- Dalam air, asam amino membentuk ion dipolar (**zwitterion**) yang bersifat **amfoter/amfolit**: ion amonium (`-NH3⁺`) berfungsi sebagai asam (donor proton) dan ion karboksilat (`-COO⁻`) sebagai basa (akseptor proton).
- **Titik isoelektrik (pI)** adalah pH saat asam amino bermuatan bersih 0 (zwitterion): `pI = ½ (pKa_x + pKa_y)`.
- Dua atau lebih asam amino bergabung melalui **ikatan peptida** antara gugus amina dan gugus karboksil membentuk polipeptida (struktur primer protein).

**Metode Analisis, Pemisahan, dan Sifat Protein (Diktat hal. 34–38):**
- **Uji Biuret**: Reagen biuret (`NaOH` + `CuSO4` encer) bereaksi dengan ikatan peptida membentuk kompleks berwarna ungu/biru keunguan. Secara kuantitatif diukur dengan spektrofotometer UV-Vis pada 550 nm menggunakan kurva standar (BSA).
- **Uji Ninhidrin**: Interaksi ninhidrin dengan gugus `-NH2` asam amino bebas membentuk warna biru/biru keunguan.
- **Metode Kjeldahl**: Menetapkan kadar protein kasar berdasarkan nitrogen total (asumsi rata-rata N dalam protein ±16%, faktor konversi umum `100/16 = 6,25`; susu `6,38`). Terdiri dari 3 tahap: **destruksi** (*digestion*), **destilasi**, dan **titrasi** (1 mol HCl = 1 mol N = 14 g N).
- **Elektroforesis**: Pemisahan protein/peptida dalam medan listrik, antara lain elektroforesis gel agarosa/poliakrilamida (SDS-PAGE), 2DE, elektroforesis kapiler, dan *isoelectric focusing*.
- **Denaturasi, Flokulasi, dan Koagulasi**: Denaturasi adalah perubahan bentuk tri-matra (lipatan) protein tanpa memutus ikatan peptida struktur primer. Protein terdenaturasi berkurang kelarutannya dan mengendap (**flokulasi**) pada titik isoelektriknya (masih dapat larut kembali pada asam/basa encer suhu kamar). Pemanasan endapan menghasilkan gumpalan besar ireversibel (**koagulasi**).""",

    "IV. Enzim": """Enzim adalah biokatalis yang umumnya berupa protein (kecuali beberapa RNA/ribozim) dengan bobot molekul 12.000 hingga >1 juta Dalton. Aktivitas katalitiknya bergantung pada keutuhan konformasi protein nativenya (struktur primer, sekunder, tersier, dan kuartener); jika terdenaturasi, aktivitas katalitiknya hilang.

**Komponen & Klasifikasi Ion Logam (Diktat hal. 61–63):**
- **Holoenzim** (enzim aktif) terdiri atas **apoenzim** (bagian protein) yang terikat dengan **kofaktor** (ion anorganik seperti Fe²⁺, Mg²⁺, Mn²⁺, Zn²⁺) dan/atau **koenzim** (molekul organik kompleks/metaloorganik pembawa gugus fungsi atau elektron). Kofaktor/koenzim yang terikat kuat atau kovalen disebut **gugus prostetik**.
- Berdasarkan kekuatan ikatan ion logam: (1) **Metalloenzim** (ion logam transisi berikatan kuat: Fe²⁺, Fe³⁺, Cu²⁺, Zn²⁺, Mn²⁺, Co³⁺); (2) **Metal-activated enzymes** (ion logam alkali/alkali tanah berikatan lemah: Na⁺, K⁺, Mg²⁺, Ca²⁺).

**6 Kelas Utama Enzim menurut IUBMB (Diktat hal. 63–66):**
| Kelas | Nama Kelas | Tipe Reaksi yang Dikatalisis | Contoh |
| :---: | :--- | :--- | :--- |
| 1 | *Oxidoreductase* | Transfer elektron (ion hidrida atau atom H) | *Lactate dehydrogenase* |
| 2 | *Transferase* | Reaksi transfer gugus | *Alanine transferase* |
| 3 | *Hydrolase* | Reaksi hidrolisis (transfer gugus fungsi ke air) | *Pyrophosphatase*, laktase, α-amilase |
| 4 | *Lyase* | Penambahan/pemindahan gugus membentuk ikatan ganda (nonhidrolitik) | *Pyruvate decarboxylase* |
| 5 | *Isomerase* | Transfer gugus dalam molekul menghasilkan isomer | *Alanine racemase* |
| 6 | *Ligase* | Pembentukan ikatan C–C, C–S, C–O, C–N melalui kondensasi (butuh ATP) | *Glutamine synthetase* |

**Mekanisme, Kinetika, dan Faktor Aktivitas (Diktat hal. 66–70):**
- Enzim mempercepat reaksi dengan menurunkan energi aktivasi melalui 4 tahap reversibel: `E + S ⇌ ES ⇌ ES* ⇌ EP ⇌ E + P`.
- Aktivitas enzim sangat dipengaruhi **pH** (perubahan pH mengubah ionisasi gugus R asam amino dan memicu denaturasi) dan **suhu** (di atas suhu optimum, kenaikan energi vibrasi merusak ikatan lemah sehingga struktur 3D rusak/terdenaturasi).
- **Model Kinetika Enzim**:
  1. Michaelis-Menten: `V0 = (Vmaks [S]) / (Km + [S])`
  2. Lineweaver-Burk: `1/V = (Km / Vmaks)(1/[S]) + 1/Vmaks`
  3. Hanes-Woolf: `[S]/V = (1/Vmaks)[S] + Km/Vmaks`
  4. Eadie-Hofstee: `V = -(Km V / [S]) + Vmaks`
- **Aplikasi Pangan**: Hidrolisis laktosa oleh laktase (`Laktosa ⇌ Glukosa + Galaktosa`), pemecahan pati jagung dengan glukoamilase/α-amilase dan glukosa isomerase (`Glukosa ⇌ Fruktosa`) pada sirup tinggi fruktosa, serta biosensor glukosa (glukosa oksidase).""",

    "V. Hormon": """Sistem endokrin adalah sistem kontrol kelenjar tanpa saluran (*ductless*/kelenjar buntu) yang mensekresikan hormon langsung ke aliran darah sebagai "pembawa pesan" kimia menuju sel target untuk mengatur perkembangan, metabolisme, reproduksi, homeostasis, dan respons darurat.

**Klasifikasi dan Mekanisme Kerja Hormon (Diktat hal. 78–80):**
- **Berdasarkan kelarutan**:
  - *Larut air*: polipeptida (insulin, glukagon, ACTH, gastrin) dan katekolamin (dopamin, norepinefrin, epinefrin).
  - *Larut lemak*: steroid (estrogen, progesteron, testosteron, glukokortikoid, aldosteron) dan tironin (tiroksin).
- **Berdasarkan struktur kimia**: (a) *Polipeptida* (hormon pertumbuhan, oksitosin, vasopresin, kalsitonin, insulin, glukagon, gastrin, sekretin); (b) *Amina* (adrenalin, noradrenalin, FSH, LH, prolaktin, TSH, ACTH); (c) *Steroid* (testosteron, estrogen, progesteron, kortikosteroid).
- **Hormon Peptida (Nonsteroid)**: berasal dari pre-hormon, waktu paruh pendek (menit), beredar bebas (*unbound*), reseptor pada membran sel → aktivasi enzim membentuk *second messenger* **cAMP** → respons seluler (seperti pemecahan glikogen).
- **Hormon Steroid**: berasal dari kolesterol, waktu paruh panjang (jam), beredar terikat protein, reseptor di dalam sel → difusi melewati membran → kompleks hormon-reseptor masuk inti sel berikatan dengan *DNA regulatory site* → transkripsi mRNA → translasi protein baru.

**Deteksi Hormon (ELISA) & Fitoestrogen (Diktat hal. 80–82):**
- **ELISA (*Enzyme-Linked Immunosorbent Assay*)**: metode immunoassay berspesifisitas dan sensitivitas tinggi berdasarkan perubahan warna substrat akibat hidrolisis enzimatik konjugat antibodi–enzim pada *microwell plate*, diakhiri *stop solution* (*blocking buffer*).
- **Fitoestrogen**: senyawa bersifat estrogenik asal tumbuhan (alternatif terapi sulih hormon). Tiga jenis utama: **isoflavon**, **lignan**, dan **coumestans**. Isoflavon banyak terdapat pada legum (seperti kedelai) dalam bentuk konjugat glukosida yang terhidrolisis menjadi isoflavon bebas: **genistein**, **daidzein**, dan **glisitein** (utama: genistein & daidzein). Afinitas genistein terhadap ERα 4% dan ERβ 87%; daidzein terhadap ERα 0,1% dan ERβ 0,5%.""",

    "Vitamin": """Vitamin merupakan zat organik yang umumnya tidak dapat dibentuk dalam tubuh. Vitamin berperan sebagai katalisator organik yang mengatur proses metabolisme dan fungsi normal tubuh, serta berperan sebagai zat pengatur dan pembangun bersama zat gizi lain melalui pembentukan enzim, antibodi, dan hormon. Setiap vitamin memiliki peranan khusus yang tidak tergantikan; meski dibutuhkan dalam jumlah kecil (miligram atau mikrogram), keberadaannya sangat penting (Moehji, 2001).

**Klasifikasi Vitamin Berdasarkan Sifat Kelarutan (Diktat hal. 90):**
1. **Vitamin larut dalam lemak atau minyak**: Vitamin A (*retinol*), Vitamin D (*kalsiferol*), Vitamin E (*tokoferol*), dan Vitamin K (*menadion*).
2. **Vitamin larut dalam air**: Vitamin C (*asam askorbat*), Vitamin B1 (*tiamin*), Vitamin B2 (*riboflavin*), Vitamin B6 (*piridoksin*), Vitamin B12 (*sianokobalamin*), niasin, asam folat, asam pantotenat, dan vitamin H (*biotin*).""",
}


def P(judul, tujuan="", prinsip="", reaksi="", alat="", bahan="", langkah="", catatan="", pengamatan=None, tabel_ref=None):
    return dict(
        judul=judul,
        tujuan=tujuan,
        prinsip=prinsip,
        reaksi=reaksi,
        alat=[x for x in alat.split(", ") if x] if isinstance(alat, str) else list(alat),
        bahan=[x for x in bahan.split(", ") if x] if isinstance(bahan, str) else list(bahan),
        langkah=[x for x in langkah.split("; ") if x] if isinstance(langkah, str) else list(langkah),
        catatan=catatan,
        pengamatan=pengamatan or [],
        tabel_ref=tabel_ref or [],
    )



EXP = {1: {'judul': 'Uji Kelarutan Lipid',
     'tujuan': 'Untuk mengetahui perbedaan kelarutan lipid dalam berbagai jenis pelarut.',
     'prinsip': 'Tingkat kepolaran suatu pelarut dapat memicu perbedaan kelarutan suatu sampel. Kelarutan zat lipid '
                'ditentukan berdasarkan kecenderungan sifat pelarutnya, di mana sifat kelarutannya dapat terlihat '
                'jelas pada pelarut bersifat nonpolar. (Catatan diktat: suatu zat dapat larut bila mempunyai berat '
                'jenis yang hampir sama, berat molekul relatif kecil, dan sifat kepolaran/ke-nonpolaran yang sama, '
                'selain itu menunjukkan adanya ikatan hidrogen antar zat dengan pelarut.)',
     'reaksi': '(C17H33COO)3C3H5 + H2O → (C17H33COO)3C3H5 + H2O (tidak larut)\n'
               '(C17H33COO)3C3H5 + 3 NaOH → 3 C17H33COONa + C3H8O3 (penyabunan)\n'
               '(C17H33COO)3C3H5 + C2H5OH → (C17H33COO)3C3H5 + C2H5OH\n'
               '(C17H33COO)3C3H5 + CHCl3 → larut\n'
               '(C17H33COO)3C3H5 + C4H10O (eter) → larut\n'
               '(C17H33COO)3C3H5 + H2SO4 → larut',
     'alat': ['Tabung reaksi', 'Pipet tetes'],
     'bahan': ['Minyak kelapa',
               'Mentega',
               'Margarin',
               'Lemak hewan',
               'Minyak tengik',
               'Gliserol',
               'Air panas',
               'Kloroform',
               'Eter',
               'Larutan NaOH encer',
               'Larutan H2SO4 encer',
               'Etanol dingin',
               'Etanol panas'],
     'langkah': ['Sebanyak kurang lebih 2 mL air panas dimasukkan ke dalam tabung reaksi 1, kloroform ke tabung reaksi '
                 '2, eter ke tabung reaksi 3, larutan NaOH encer ke tabung reaksi 4, larutan H2SO4 encer ke tabung '
                 'reaksi 5, etanol dingin ke tabung reaksi 6, dan etanol panas ke tabung reaksi 7.',
                 'Sebanyak 2–3 tetes minyak kelapa ditambahkan ke masing-masing tabung reaksi tersebut, kemudian '
                 'campuran dikocok hingga homogen.',
                 'Kelarutan sampel pada setiap tabung reaksi diamati dan dicatat.',
                 'Pengujian yang sama dilakukan terhadap sampel minyak tengik dan gliserol, sedangkan untuk sampel '
                 'padatan (mentega, margarin, dan lemak hewan) digunakan sampel sebanyak 2–3 mg.'],
     'catatan': 'Eter dan kloroform mudah menguap/terbakar dan toksik: kerjakan di lemari asam dan jauhkan dari api.',
     'pengamatan': [{'Sampel': 'Minyak kelapa',
                     'Air Panas': '',
                     'Kloroform': '',
                     'Eter': '',
                     'NaOH Encer': '',
                     'H2SO4 Encer': '',
                     'Etanol Panas': '',
                     'Etanol Dingin': ''},
                    {'Sampel': 'Mentega',
                     'Air Panas': '',
                     'Kloroform': '',
                     'Eter': '',
                     'NaOH Encer': '',
                     'H2SO4 Encer': '',
                     'Etanol Panas': '',
                     'Etanol Dingin': ''},
                    {'Sampel': 'Margarin',
                     'Air Panas': '',
                     'Kloroform': '',
                     'Eter': '',
                     'NaOH Encer': '',
                     'H2SO4 Encer': '',
                     'Etanol Panas': '',
                     'Etanol Dingin': ''},
                    {'Sampel': 'Lemak hewan',
                     'Air Panas': '',
                     'Kloroform': '',
                     'Eter': '',
                     'NaOH Encer': '',
                     'H2SO4 Encer': '',
                     'Etanol Panas': '',
                     'Etanol Dingin': ''},
                    {'Sampel': 'Minyak tengik',
                     'Air Panas': '',
                     'Kloroform': '',
                     'Eter': '',
                     'NaOH Encer': '',
                     'H2SO4 Encer': '',
                     'Etanol Panas': '',
                     'Etanol Dingin': ''},
                    {'Sampel': 'Gliserol',
                     'Air Panas': '',
                     'Kloroform': '',
                     'Eter': '',
                     'NaOH Encer': '',
                     'H2SO4 Encer': '',
                     'Etanol Panas': '',
                     'Etanol Dingin': ''}]},
 2: {'judul': 'Uji Kobalt Asetat',
     'tujuan': 'Untuk membedakan asam lemak penyusun pada sampel-sampel lipid.',
     'prinsip': 'Sampel lipid dilarutkan ke dalam dietil eter yang dicampur dengan kobalt asetat 1%. Campuran tersebut '
                'memicu reaksi invers sehingga terbentuk dua lapisan. Jika lipid mengandung asam lemak jenuh, lapisan '
                'atas akan jernih dan terbentuk endapan pada lapisan bawah; sedangkan asam lemak tak jenuh membentuk '
                'lapisan atas berwarna biru kehijauan dan lapisan bawah tidak berwarna/jernih.',
     'reaksi': 'Minyak / Trigliserida: (C17H33COO)3C3H5 + Co(CH3COO)2 + OH⁻ → (C17H33COO)3C3H5 + Co(OH)2 + 2 CH3COO⁻\n'
               'Gliserol: C3H5(OH)3 + Co(CH3COO)2 + OH⁻ → C3H5(OH)3 + Co(OH)2 + 2 CH3COO⁻\n'
               '(Asam lemak jenuh: lapisan atas jernih + endapan bawah; Asam lemak tak jenuh: lapisan atas biru '
               'kehijauan + lapisan bawah tidak berwarna)',
     'alat': ['Tabung reaksi', 'Pipet tetes'],
     'bahan': ['Minyak kelapa',
               'Mentega',
               'Margarin',
               'Lemak hewan',
               'Minyak tengik',
               'Gliserol',
               'Dietil eter',
               'Kobalt asetat 1%'],
     'langkah': ['Sebanyak 3 mL dietil eter dimasukkan ke dalam masing-masing 7 buah tabung reaksi (6 tabung digunakan '
                 'untuk sampel uji).',
                 'Sebanyak 2–3 tetes minyak kelapa ditambahkan ke tabung reaksi 1, minyak tengik ke tabung reaksi 2, '
                 'gliserol ke tabung reaksi 3, serta 2–3 mg mentega ke tabung reaksi 4, margarin ke tabung reaksi 5, '
                 'dan lemak hewan ke tabung reaksi 6.',
                 'Sebanyak 3 mL larutan kobalt asetat 1% ditambahkan ke masing-masing tabung reaksi tersebut, kemudian '
                 'campuran dibiarkan membentuk inversi tanpa dikocok hingga terbentuk dua lapisan.',
                 'Perubahan lapisan dan warna yang terbentuk diamati serta dicatat.'],
     'catatan': 'Dietil eter sangat mudah terbakar: jangan gunakan api terbuka dan kerjakan di area berventilasi '
                'baik/lemari asam.',
     'pengamatan': [{'Sampel': 'Minyak kelapa', 'Pengamatan': ''},
                    {'Sampel': 'Mentega', 'Pengamatan': ''},
                    {'Sampel': 'Margarin', 'Pengamatan': ''},
                    {'Sampel': 'Lemak hewan', 'Pengamatan': ''},
                    {'Sampel': 'Minyak tengik', 'Pengamatan': ''},
                    {'Sampel': 'Gliserol', 'Pengamatan': ''}]},
 3: {'judul': 'Uji Akrolein',
     'tujuan': 'Untuk mengetahui ada tidaknya reaksi dehidrasi pada lipid.',
     'prinsip': 'Reaksi dehidrasi menjadi dasar uji akrolein, di mana terjadi pemisahan molekul air dari gliserol '
                'menggunakan pereaksi kalium hidrogen sulfat (KHSO4) disertai pemanasan. Reaksi gliserol dan KHSO4 '
                'memicu pembentukan akrolein yang dapat diidentifikasi melalui timbulnya aroma menyengat.',
     'reaksi': 'CH2OH–CHOH–CH2OH (gliserol) —(KHSO4, Δ)→ CH2=CH–CHO (akrolein) + 2 H2O\n'
               'Trigliserida + KHSO4 —(Δ)→ Gliserol + Asam lemak (R–COOH) → CH2=CH–CHO (akrolein) + 2 H2O',
     'alat': ['Tabung reaksi', 'Pipet tetes', 'Pemanas bunsen'],
     'bahan': ['Minyak kelapa', 'Mentega', 'Margarin', 'Lemak hewan', 'Minyak tengik', 'Gliserol', 'KHSO4'],
     'langkah': ['Sebanyak 2–3 tetes minyak kelapa dimasukkan ke tabung reaksi 1, minyak tengik ke tabung reaksi 2, '
                 'gliserol ke tabung reaksi 3, serta 2–3 mg mentega ke tabung reaksi 4, margarin ke tabung reaksi 5, '
                 'dan lemak hewan ke tabung reaksi 6.',
                 'Sebanyak 1 sendok teh KHSO4 ditambahkan ke masing-masing tabung reaksi tersebut, kemudian campuran '
                 'dipanaskan dengan pemanas bunsen.',
                 'Bau dan perubahan yang timbul selama pemanasan diamati serta dicatat.'],
     'catatan': 'Uap akrolein beracun dan mengiritasi mata/saluran napas. Wajib dikerjakan di lemari asam.',
     'pengamatan': [{'Sampel': 'Minyak kelapa', 'Pengamatan': ''},
                    {'Sampel': 'Mentega', 'Pengamatan': ''},
                    {'Sampel': 'Margarin', 'Pengamatan': ''},
                    {'Sampel': 'Lemak hewan', 'Pengamatan': ''},
                    {'Sampel': 'Minyak tengik', 'Pengamatan': ''},
                    {'Sampel': 'Gliserol', 'Pengamatan': ''}]},
 4: {'judul': 'Ekstraksi Kolesterol dari Merah Telur',
     'tujuan': 'Untuk menarik komponen kimia dari simplisia, dalam hal ini komponen kimia yang dimaksud adalah '
               'kolesterol dari merah telur.',
     'prinsip': 'Isolasi kolesterol dari kuning telur memanfaatkan perbedaan kepolaran antara komponen senyawa. Sampel '
                'kuning telur dilarutkan ke dalam pelarut metanol–kloroform (2:1) yang mampu melarutkan target senyawa '
                '(kolesterol) secara selektif ke dalam fase nonpolar (kloroform) dan memisahkannya dari unsur lain.',
     'reaksi': '',
     'alat': ['Gelas piala 100 mL',
              'Neraca analitik',
              'Gelas ukur',
              'Batang pengaduk',
              'Kertas saring Whatman no. 40',
              'Corong pemisah',
              'Vial 25 mL'],
     'bahan': ['Telur ayam (kuning telur)', 'Metanol–kloroform (2:1)', 'KCl 1%', 'Alkohol (pembasah kertas saring)'],
     'langkah': ['Telur dipecahkan dan dikeluarkan isinya, kemudian bagian kuning telur dipisahkan dari putihnya, '
                 'dimasukkan ke dalam gelas piala 100 mL, dan ditimbang bobotnya.',
                 'Sebanyak 25 mL metanol dan 12,5 mL kloroform dituangkan secara berturut-turut ke dalam gelas piala '
                 'berisi kuning telur, lalu diaduk dan didiamkan selama 10 menit.',
                 'Campuran disaring menggunakan kertas saring Whatman 40 yang sebelumnya telah dibasahkan dengan '
                 'alkohol, kemudian filtrat ditampung dalam gelas piala kering.',
                 'Endapan yang terbentuk dibilas dengan 20 mL campuran metanol–kloroform 2:1 (v/v), lalu hasil bilasan '
                 'disatukan dengan filtrat.',
                 'Larutan KCl 1% ditambahkan ke dalam campuran filtrat dan hasil bilasan dengan perbandingan volume '
                 '1:1.',
                 'Seluruh campuran larutan dimasukkan ke dalam corong pisah, kemudian dikocok hingga terbentuk dua '
                 'lapisan larutan dengan lapisan kloroform berada di bagian bawah corong pemisah.',
                 'Larutan kloroform yang melarutkan kolesterol hasil ekstraksi diambil sebanyak 10 mL, ditampung dalam '
                 'vial 25 mL, dan disimpan di dalam lemari pendingin untuk analisis kolesterol.',
                 'Hasil ekstraksi dan kenampakan larutan diamati serta dicatat.'],
     'catatan': 'Gunakan lemari asam saat menangani metanol dan kloroform; lepaskan tekanan gas secara berkala saat '
                'mengocok corong pisah.',
     'pengamatan': [{'Parameter': 'Bobot kuning telur (g)', 'Hasil Pengamatan': ''},
                    {'Parameter': 'Volume ekstrak kloroform (mL)', 'Hasil Pengamatan': ''},
                    {'Parameter': 'Pengamatan', 'Hasil Pengamatan': ''}]},
 5: {'judul': 'Uji Salkowski untuk Kolesterol',
     'tujuan': 'Untuk mengidentifikasi keberadaan kolesterol pada makanan dengan uji kualitatif, yaitu uji Salkowski, '
               'faktor yang menyebabkan kolesterol tinggi, dan peranan kolesterol pada tubuh.',
     'prinsip': 'Penentuan keberadaan kolesterol dilakukan melalui penambahan kloroform dan asam sulfat pekat dengan '
                'volume yang sama. Asam sulfat bertindak sebagai pemicu reaksi dehidrasi/pemutusan ikatan ester lipid. '
                'Jika terdapat kolesterol, lapisan atas (kloroform) menjadi merah, sedangkan lapisan asam sulfat '
                'berubah menjadi kuning dengan fluoresensi hijau atau keemasan yang menandakan adanya '
                'sterol/triterpenoid.',
     'reaksi': 'Kolesterol (C27H45OH) —(H2SO4 pekat, -H2O)→ Kolestadiena (produk dehidrasi berwarna merah pada lapisan '
               'kloroform dan kuning berfluoresensi hijau pada lapisan asam)',
     'alat': ['Tabung reaksi', 'Pipet tetes'],
     'bahan': ['Larutan standar kolesterol 0,05% dalam kloroform',
               'Ekstrak kloroform merah telur ayam',
               'Larutan H2SO4 pekat'],
     'langkah': ['Sebanyak 1 mL larutan standar kolesterol 0,05% dalam kloroform dimasukkan ke dalam tabung reaksi 1 '
                 'dan 1 mL ekstrak kloroform merah telur ayam dimasukkan ke dalam tabung reaksi 2.',
                 'Sebanyak 1 mL larutan H2SO4 pekat ditambahkan secara hati-hati ke dalam tabung reaksi 1 dan tabung '
                 'reaksi 2.',
                 'Setelah kedua lapisan cairan berpisah kembali, perubahan warna yang terjadi diamati dan dicatat.'],
     'catatan': 'H2SO4 pekat sangat korosif: tambahkan perlahan melalui dinding tabung di lemari asam dengan APD '
                'lengkap.',
     'pengamatan': [{'Sampel': 'Larutan standar kolesterol 0,05% dalam kloroform', 'Pengamatan': ''},
                    {'Sampel': 'Ekstrak kloroform merah telur ayam', 'Pengamatan': ''}]},
 6: {'judul': 'Uji Liebermann-Burchard untuk Kolesterol',
     'tujuan': 'Untuk mengidentifikasi keberadaan kolesterol pada makanan dengan uji kualitatif, yaitu uji '
               'Liebermann-Burchard, faktor yang menyebabkan kolesterol tinggi, dan peranan kolesterol pada tubuh.',
     'prinsip': 'Pereaksi Liebermann-Burchard (asam asetat anhidrat + asam sulfat pekat 10:2) ditambahkan ke dalam '
                'campuran. Kolesterol akan terdehidrasi dan teroksidasi membentuk 3,5-kolestadiena yang selanjutnya '
                'mengalami polimerisasi dan berwarna hijau/hijau kebiruan sebagai indikator positif adanya kolesterol.',
     'reaksi': 'Kolesterol —(CH3COOH anhidrat / H2SO4 pekat, -H2O)→ 3,5-kolestadiena\n'
               '3,5-kolestadiena —(+H⁺, +SO3 / -SO3)→ Kompleks terkonjugasi berwarna hijau / hijau kebiruan',
     'alat': ['Tabung reaksi', 'Pipet tetes'],
     'bahan': ['Larutan standar kolesterol 0,05% dalam kloroform',
               'Ekstrak kloroform merah telur ayam',
               'Pereaksi Liebermann-Burchard (asam asetat anhidrat dan asam sulfat pekat 10:2)'],
     'langkah': ['Sebanyak 1 mL larutan standar kolesterol 0,05% dalam kloroform dimasukkan ke dalam tabung reaksi 1 '
                 'dan 1 mL ekstrak kloroform merah telur ayam dimasukkan ke dalam tabung reaksi 2.',
                 'Sebanyak 1 mL pereaksi Liebermann-Burchard ditambahkan ke dalam tabung reaksi 1 dan tabung reaksi 2.',
                 'Campuran dikocok secara hati-hati, kemudian perubahan warna yang terjadi diamati dan dicatat.'],
     'catatan': 'Asam asetat anhidrat dan H2SO4 pekat bersifat korosif dan bereaksi eksotermis dengan air: pastikan '
                'tabung kering dan kerjakan di lemari asam.',
     'pengamatan': [{'Sampel': 'Larutan standar kolesterol 0,05% dalam kloroform', 'Pengamatan': ''},
                    {'Sampel': 'Ekstrak kloroform merah telur ayam', 'Pengamatan': ''}]},
 7: {'judul': 'Penetapan Bilangan Asam',
     'tujuan': 'Untuk mengukur jumlah asam lemak bebas yang terdapat dalam minyak atau lemak.',
     'prinsip': 'Jumlah miligram KOH 0,1 N yang dibutuhkan untuk menetralkan asam lemak bebas dalam satu gram minyak '
                'disebut bilangan asam. Penentuan nilai ini mengukur kadar asam lemak bebas yang terbentuk akibat '
                'proses hidrolisis minyak. Pengujian dilakukan dengan melarutkan minyak dalam etanol 96% panas lalu '
                'dititrasi dengan larutan alkali KOH 0,1 N menggunakan indikator PP 1% hingga terbentuk warna merah '
                'muda.',
     'reaksi': 'R–COOH + KOH → R–COOK + H2O',
     'alat': ['Erlenmeyer 250 mL',
              'Buret 50 mL',
              'Neraca analitik',
              'Pipet tetes',
              'Hotplate',
              'Kaca arloji',
              'Batang pengaduk',
              'Corong gelas',
              'Labu takar'],
     'bahan': ['Minyak goreng curah',
               'Etanol 96%',
               'Indikator fenolftalein (PP) 1% dalam alkohol',
               'Larutan KOH 0,1 N',
               'Asam oksalat (standardisasi KOH)'],
     'langkah': ['Sampel minyak goreng curah ditimbang sebanyak 3 gram, kemudian ditambahkan 50 mL etanol 96% dan '
                 'dipanaskan menggunakan hotplate selama 10 menit hingga suhu 50°C sambil diaduk agar homogen.',
                 'Indikator fenolftalein (PP) 1% dalam alkohol ditambahkan ke dalam sampel, kemudian larutan dititrasi '
                 'menggunakan KOH 0,1 N yang telah distandardisasi hingga titik akhir titrasi ditandai oleh '
                 'terbentuknya warna merah muda.',
                 'Perlakuan yang sama dilakukan sebanyak 3 kali pengulangan (triplo).',
                 'Nilai bilangan asam dan kadar asam lemak bebas dihitung menggunakan rumus: Bilangan Asam = (A × N × '
                 '56,1) / massa sampel (g), serta % FFA = (V KOH × N KOH × BM Minyak) / (Massa Sampel × 1000) × 100%.'],
     'catatan': "Pada diktat hal. 13 tertulis 'Etanal 96%' di daftar bahan (seharusnya etanol 96% seperti di cara "
                "kerja) dan 'BM Minyak (25,6)' (konfirmasi ke dosen: umumnya BM palmitat 256 atau oleat 282).",
     'pengamatan': [{'Parameter': 'Bobot sampel (g)', 'Ulangan 1': '', 'Ulangan 2': '', 'Ulangan 3': ''},
                    {'Parameter': 'Volume KOH (mL)', 'Ulangan 1': '', 'Ulangan 2': '', 'Ulangan 3': ''},
                    {'Parameter': 'N KOH (N)', 'Ulangan 1': '', 'Ulangan 2': '', 'Ulangan 3': ''},
                    {'Parameter': 'Bilangan Asam (mg KOH/g)', 'Ulangan 1': '', 'Ulangan 2': '', 'Ulangan 3': ''},
                    {'Parameter': '% Asam lemak bebas / FFA (%)', 'Ulangan 1': '', 'Ulangan 2': '', 'Ulangan 3': ''}]},
 8: {'judul': 'Penetapan Bilangan Peroksida',
     'tujuan': 'Untuk menentukan degradasi minyak atau untuk menentukan derajat kerusakan minyak.',
     'prinsip': 'Oksidasi minyak atau lemak dapat dilihat dari bilangan peroksida. Asam lemak tak jenuh dalam minyak '
                'dapat teroksidasi oleh oksigen menghasilkan senyawa peroksida. Pengujian dilakukan dengan metode '
                'titrasi iodometri di mana peroksida mengoksidasi KI melepaskan iodin (I2) yang kemudian dititrasi '
                'dengan natrium tiosulfat (Na2S2O3) 0,1 N menggunakan indikator amilum 1% hingga warna biru '
                'menghilang. Semakin tinggi bilangan peroksida, semakin tinggi tingkat ketengikan minyak.',
     'reaksi': 'ROOH + 2 KI + H2O → R–OH + I2 + 2 KOH\nI2 + 2 Na2S2O3 → 2 NaI + Na2S4O6',
     'alat': ['Erlenmeyer 250 mL bertutup asah',
              'Buret 50 mL',
              'Neraca analitik',
              'Pipet tetes',
              'Hotplate',
              'Kaca arloji',
              'Batang pengaduk',
              'Corong gelas',
              'Labu takar'],
     'bahan': ['Minyak goreng curah',
               'Kloroform',
               'Asam asetat glasial',
               'Larutan jenuh kalium iodida (KI)',
               'Akuades',
               'Amilum 1%',
               'Na2S2O3 0,1 N'],
     'langkah': ['Sampel ditimbang sebanyak 5 gram ke dalam labu erlenmeyer 250 mL bertutup asah.',
                 'Sebanyak 12 mL kloroform dan 18 mL asam asetat glasial ditambahkan ke dalam labu, kemudian larutan '
                 'digoyang-goyangkan hingga seluruh bahan terlarut sempurna.',
                 'Setelah semua bahan tercampur, sebanyak 0,5 mL larutan jenuh kalium iodida (KI) ditambahkan, lalu '
                 'campuran didiamkan di dalam ruang gelap selama 30 menit dan selanjutnya ditambahkan 30 mL akuades.',
                 'Sebanyak 0,5 mL amilum 1% ditambahkan ke dalam campuran larutan dan segera dititrasi menggunakan '
                 'Na2S2O3 0,1 N hingga warna biru pada larutan menghilang; penetapan dilakukan sebanyak 3 kali '
                 'pengulangan (triplo).',
                 'Titrasi blanko (tanpa sampel) dilakukan dengan prosedur yang sama.',
                 'Bilangan peroksida dihitung menggunakan rumus: Bilangan Peroksida = ((V0 − V1) × N Na2S2O3 × 1000) / '
                 'massa sampel (gram), dengan V0 adalah volume titrasi sampel dan V1 adalah volume titrasi blanko.'],
     'catatan': 'Diktat hal. 15 menyebut satuan per 100 g sampel, sedangkan rumus hal. 16 memakai faktor ×1000 (meq '
                'O2/kg). Daftar bahan di diktat hal. 15 juga salah salin dari Percobaan 7; bahan aktual mengikuti Cara '
                'Kerja hal. 15.',
     'pengamatan': [{'Parameter': 'Bobot sampel (g)', 'Ulangan 1': '', 'Ulangan 2': '', 'Ulangan 3': ''},
                    {'Parameter': 'Volume Na2S2O3 untuk sampel, V0 (mL)',
                     'Ulangan 1': '',
                     'Ulangan 2': '',
                     'Ulangan 3': ''},
                    {'Parameter': 'Volume Na2S2O3 untuk blanko, V1 (mL)',
                     'Ulangan 1': '',
                     'Ulangan 2': '',
                     'Ulangan 3': ''},
                    {'Parameter': 'N Na2S2O3 (N)', 'Ulangan 1': '', 'Ulangan 2': '', 'Ulangan 3': ''},
                    {'Parameter': 'Bilangan Peroksida (meq O2/kg)',
                     'Ulangan 1': '',
                     'Ulangan 2': '',
                     'Ulangan 3': ''}]},
 9: {'judul': 'Isolasi Pati dalam Kacang Hijau',
     'tujuan': 'Mengisolasi pati kacang hijau dan menentukan kadar/rendemen pati. (Catatan: tujuan/prinsip laprak '
               'tidak tercantum pada laprak contoh; mengacu pada diktat dan data existing.)',
     'prinsip': 'Pati diekstraksi dari biji kacang hijau dengan akuades, kemudian protein pengotor dihilangkan '
                '(deproteinasi) menggunakan NaOH 0,1 M hingga pH 9,0 dan dinetralkan dengan HCl 0,1 N.',
     'reaksi': '',
     'alat': ['Neraca',
              'Baskom',
              'Blender',
              'Kasa penyaring kain',
              'Gelas piala',
              'Kertas indikator pH',
              'Oven',
              'Desikator',
              'Pipet tetes'],
     'bahan': ['Biji kacang hijau', 'Akuades', 'NaOH 0,1 M', 'HCl 0,1 M (0,1 N)'],
     'langkah': ['Sebanyak 1 kg biji kacang hijau disosoh selama 1 menit, direndam dalam akuades dengan perbandingan '
                 '1:3 (b/b) selama 3 jam, kemudian kulit luar dipisahkan.',
                 'Keping biji yang telah bersih dari kulit digiling hingga halus, diekstraksi dengan akuades, dan '
                 'disaring.',
                 'Pati dicuci menggunakan larutan NaOH 0,1 M hingga pH 9,0 untuk proses deproteinasi, kemudian pati '
                 'dibiarkan mengendap dan dipisahkan (deproteinasi dilakukan beberapa kali dan pada tahap akhir '
                 'dilakukan penetralan menggunakan HCl 0,1 N).',
                 'Pati yang telah bebas protein dikeringkan di dalam oven pada suhu 40°C selama 24 jam, didinginkan di '
                 'dalam desikator, lalu ditimbang bobotnya.',
                 'Pengerjaan dilakukan sebanyak 2 kali ulangan; pada ulangan kedua, pati hasil deproteinasi tidak '
                 'dikeringkan karena digunakan untuk proses isolasi amilosa dan amilopektin pada Percobaan 10.',
                 'Kadar pati dihitung berdasarkan persamaan: Kadar Pati (%) = (Bobot pati (g) / Bobot sampel (g)) × '
                 '100%.'],
     'catatan': 'Ulangan kedua tidak dikeringkan karena suspensi patinya dipakai untuk Percobaan 10.',
     'pengamatan': [{'Parameter': 'Bobot biji kacang hijau (g)', 'Ulangan 1': '', 'Ulangan 2': ''},
                    {'Parameter': 'Bobot pati (g)', 'Ulangan 1': '', 'Ulangan 2': ''},
                    {'Parameter': 'Rendemen (%)', 'Ulangan 1': '', 'Ulangan 2': ''}]},
 10: {'judul': 'Isolasi Amilosa dan Amilopektin dari Pati Biji Kacang Hijau',
      'tujuan': 'Memisahkan dan mengisolasi fraksi amilosa dan amilopektin dari pati biji kacang hijau. (Catatan: '
                'tujuan/prinsip laprak tidak tercantum pada laprak contoh; mengacu pada diktat dan data existing.)',
      'prinsip': 'Butanol berperan sebagai agen pengompleks yang membentuk kompleks dengan amilosa sehingga mengendap '
                 'setelah pendinginan, sedangkan amilopektin tetap berada pada supernatan.',
      'reaksi': '',
      'alat': ['Neraca',
               'Gelas piala 1 L dan 2 L',
               'Oven',
               'Erlenmeyer 250 mL',
               'Kertas saring',
               'Kertas indikator pH',
               'Desikator',
               'Corong',
               'Batang pengaduk',
               'Pipet tetes'],
      'bahan': ['Larutan suspensi pati biji kacang hijau', 'Akuades', 'Butanol', 'HCl 0,1 M'],
      'langkah': ['Sebanyak 400 mL larutan suspensi pati biji kacang hijau dimasukkan ke dalam gelas piala 2 L, '
                  'kemudian ditambahkan 600 mL butanol sebagai agen pengompleks.',
                  'Nilai pH larutan diatur hingga 6,5 menggunakan HCl 0,1 M, kemudian campuran dipanaskan pada suhu '
                  '90°C selama 30 menit.',
                  'Larutan didinginkan pada suhu ruang selama 24 jam, lalu endapan amilosa-kompleks dipisahkan dari '
                  'supernatannya.',
                  'Endapan amilosa-kompleks dicuci dan dikeringkan di dalam oven pada suhu 70°C untuk memperoleh pati '
                  'kaya amilosa, sedangkan supernatan dicuci, dipisahkan, dan dikeringkan di dalam oven pada suhu 70°C '
                  'untuk memperoleh pati kaya amilopektin.',
                  'Rendemen amilosa dan amilopektin dihitung berdasarkan persamaan: Rendemen Amilosa (%) = (Bobot '
                  'amilosa (g) / Bobot sampel (g)) × 100% dan Rendemen Amilopektin (%) = (Bobot amilopektin (g) / '
                  'Bobot sampel (g)) × 100%.'],
      'catatan': 'Butanol mudah terbakar: jangan gunakan api terbuka. Pada diktat hal. 23, rumus Rendemen Amilopektin '
                 "salah cetak menulis 'Bobot amilosa' di pembilang (seharusnya Bobot amilopektin).",
      'pengamatan': [{'Parameter': 'Bobot pati biji kacang hijau (g)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Bobot amilosa (g)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Rendemen amilosa (%)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Bobot amilopektin (g)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Rendemen amilopektin (%)', 'Hasil Pengamatan': ''}]},
 11: {'judul': 'Penetapan Kadar Serat Kasar dalam Ampas Kelapa',
      'tujuan': 'Untuk menetapkan kadar serat kasar dalam ampas kelapa.',
      'prinsip': 'Penetapan kadar serat kasar didasarkan pada sifat serat yang relatif tahan terhadap hidrolisis. Oleh '
                 'karena itu, komponen non-serat dihilangkan melalui perlakuan menggunakan larutan asam sulfat (H2SO4) '
                 'dan natrium hidroksida (NaOH), sehingga serat yang tersisa dapat ditentukan kadarnya secara '
                 'gravimetri.',
      'reaksi': 'Hidrolisis pati oleh asam: (C6H10O5)n + n H2O —(H2SO4, Δ)→ n C6H12O6\n'
                'Denaturasi/pelarutan protein dalam basa: R–CH(NH2)–COOH + NaOH → R–CH(NH2)–COONa + H2O\n'
                "Hidrolisis lemak sisa: R–COO–R' + NaOH → R–COONa + R'–OH",
      'alat': ['Neraca',
               'Gelas piala 250 mL',
               'Gelas ukur',
               'Oven',
               'Hotplate',
               'Termometer',
               'Corong Buchner',
               'Kertas saring',
               'Cawan petri',
               'Desikator',
               'Batang pengaduk',
               'Pipet tetes'],
      'bahan': ['Serbuk ampas kelapa kering', 'Akuades (panas)', 'H2SO4 0,3 N', 'NaOH 1,5 N', 'Aseton'],
      'langkah': ['Sampel ditimbang sebanyak 1 gram, dimasukkan ke dalam gelas piala 250 mL, ditambahkan 50 mL H2SO4 '
                  '0,3 N, lalu dipanaskan pada suhu 70°C selama 1 jam.',
                  'Sebanyak 25 mL NaOH 1,5 N ditambahkan ke dalam campuran dan dipanaskan kembali selama 30 menit pada '
                  'suhu 70°C.',
                  'Larutan disaring menggunakan corong Buchner, dan selama penyaringan endapan dicuci berturut-turut '
                  'dengan akuades panas secukupnya, 50 mL H2SO4 0,3 N, dan 25 mL aseton.',
                  'Kertas saring berisi residu dimasukkan ke dalam cawan petri yang telah diketahui bobotnya, kemudian '
                  'dikeringkan di dalam oven selama 1 jam pada suhu 105°C.',
                  'Cawan berisi residu didinginkan di dalam desikator, lalu ditimbang hingga diperoleh bobot tetap.',
                  'Kadar serat kasar dihitung menggunakan rumus: Kadar serat kasar (%) = ((b − a) / x) × 100%, dengan '
                  'b adalah bobot cawan + kertas saring + sampel setelah dioven, a adalah bobot cawan + kertas saring '
                  'sebelum dioven, dan x adalah bobot sampel.'],
      'catatan': 'Diktat hal. 24–25 menetapkan pemanasan H2SO4 1 jam dan NaOH 30 menit (laporan contoh menulis 45 '
                 "menit dan 15 menit). Daftar alat diktat salah cetak 'gelas piala 250 L' (seharusnya 250 mL).",
      'pengamatan': [{'Parameter': 'Bobot sampel, x (g)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Bobot cawan kosong (g)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Bobot kertas saring (g)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Bobot cawan + kertas saring sebelum dioven, a (g)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Bobot cawan + kertas saring + sampel setelah dioven, b (g)',
                      'Hasil Pengamatan': ''},
                     {'Parameter': 'Bobot serat, b − a (g)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Kadar serat kasar (%)', 'Hasil Pengamatan': ''}]},
 12: {'judul': 'Isolasi Selulosa Batang Pisang',
      'tujuan': 'Mengisolasi selulosa dari batang pisang dan menghitung rendemennya. (Catatan: tujuan/prinsip laprak '
                'tidak tercantum pada laprak contoh; mengacu pada diktat dan data existing.)',
      'prinsip': 'NaOH (4% dan 17,5%) melarutkan komponen nonselulosa, sedangkan natrium hipoklorit (NaOCl 3,5%) '
                 'memutihkan residu selulosa.',
      'reaksi': '',
      'alat': ['Neraca',
               'Gelas piala 2 L',
               'Oven',
               'Erlenmeyer 250 mL',
               'Kertas saring',
               'Kertas indikator pH',
               'Desikator',
               'Corong',
               'Batang pengaduk',
               'Termometer',
               'Pipet tetes'],
      'bahan': ['Batang pisang', 'Akuades', 'NaOH 4%', 'NaOCl 3,5%', 'NaOH 17,5%'],
      'langkah': ['Sebanyak 50 g sampel dimasukkan ke dalam gelas piala 2 L, ditambahkan 1 liter NaOH 4%, dan '
                  'dipanaskan selama 6 jam pada suhu 100°C sambil sesekali diaduk, lalu disaring dan residu dicuci '
                  'dengan akuades hingga pH netral.',
                  'Residu diputihkan dengan 650 mL natrium hipoklorit 3,5% melalui perendaman selama 24 jam pada suhu '
                  'kamar, kemudian disaring dan residu dicuci dengan akuades hingga pH netral.',
                  'Pemurnian selulosa batang pisang dilakukan menggunakan larutan NaOH 17,5% pada suhu 80°C selama 1 '
                  'jam.',
                  'Campuran disaring dan residu dicuci dengan akuades hingga pH netral, selanjutnya dilakukan '
                  'pemutihan kembali dengan natrium hipoklorit 3,5% selama 5 menit pada suhu 100°C.',
                  'Campuran disaring kembali, residu dicuci dengan akuades hingga pH netral, dan dikeringkan di dalam '
                  'oven pada suhu 60°C hingga kering.',
                  'Rendemen selulosa dihitung menggunakan persamaan: Rendemen Selulosa (%) = (Bobot selulosa (g) / '
                  'Bobot sampel (g)) × 100%.'],
      'catatan': 'NaOCl jangan dicampur dengan asam karena menghasilkan gas klorin beracun.',
      'pengamatan': [{'Parameter': 'Bobot sampel (g)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Bobot selulosa (g)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Rendemen selulosa (%)', 'Hasil Pengamatan': ''}]},
 13: {'judul': 'Sintesis Karboksimetil Selulosa Batang Pisang dan Karboksimetil Kitosan',
      'tujuan': 'Menyintesis karboksimetil selulosa (CMC) dari selulosa batang pisang dan karboksimetil kitosan. '
                '(Catatan: tujuan/prinsip laprak tidak tercantum pada laprak contoh; mengacu pada diktat dan data '
                'existing.)',
      'prinsip': 'Alkalisasi selulosa/kitosan dengan NaOH dalam medium isopropanol diikuti reaksi karboksimetilasi '
                 'menggunakan natrium monokloroasetat.',
      'reaksi': 'Sel–OH + NaOH → Sel–ONa + H2O\nSel–ONa + ClCH2COONa → Sel–O–CH2COONa + NaCl',
      'alat': ['Neraca',
               'Gelas piala 1 L',
               'Erlenmeyer 250 mL dan 500 mL',
               'Hotplate stirrer',
               'Oven',
               'Kertas saring',
               'Kertas indikator pH',
               'Desikator',
               'Corong',
               'Batang pengaduk',
               'Termometer',
               'Pipet tetes'],
      'bahan': ['Selulosa batang pisang',
                'Kitosan',
                'Akuades',
                'Isopropanol',
                'NaOH (2% / 20%)',
                'Natrium monokloroasetat',
                'Metanol',
                'Asam asetat glasial',
                'Etanol'],
      'langkah': ['Sebanyak 3 g berat kering selulosa batang pisang ditimbang, dimasukkan ke dalam erlenmeyer 500 mL, '
                  'ditambahkan 30 mL isopropanol dan 10 mL NaOH 20%, kemudian diletakkan pada hotplate stirrer dan '
                  'diaduk pada suhu 30°C selama 60 menit.',
                  'Sebanyak 3 gram natrium monokloroasetat ditambahkan ke dalam campuran dan diaduk selama 3 jam pada '
                  'suhu 50°C; setelah proses karboksimetilasi selesai, hotplate stirrer dimatikan, campuran disaring, '
                  'dan residu disuspensikan dalam metanol.',
                  'Asam asetat glasial ditambahkan hingga pH netral lalu campuran disaring, kemudian residu yang '
                  'diperoleh dicuci dengan etanol sebanyak empat kali dan disaring kembali.',
                  'Endapan karboksimetil selulosa dikeringkan di dalam oven pada suhu 60°C selama 6 jam dan dihaluskan '
                  'secara mekanik (prosedur yang sama diterapkan untuk sampel kitosan).',
                  'Rendemen dihitung berdasarkan persamaan: Rendemen Karboksimetil Selulosa (%) = (Bobot karboksimetil '
                  'selulosa (g) / Bobot selulosa (g)) × 100% dan Rendemen Karboksimetil Kitosan (%) = (Bobot '
                  'karboksimetil kitosan (g) / Bobot kitosan (g)) × 100%.'],
      'catatan': 'Diktat hal. 28 menulis NaOH 2% di daftar bahan tetapi 20% di cara kerja hal. 29. Konfirmasi '
                 'konsentrasi ke dosen. Natrium monokloroasetat toksik: gunakan sarung tangan.',
      'pengamatan': [{'Parameter': 'Bobot selulosa (g)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Bobot karboksimetil selulosa (g)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Rendemen karboksimetil selulosa (%)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Bobot kitosan (g)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Bobot karboksimetil kitosan (g)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Rendemen karboksimetil kitosan (%)', 'Hasil Pengamatan': ''}]},
 14: {'judul': 'Ekstraksi Kasein dari Susu',
      'tujuan': 'Untuk mengidentifikasi keberadaan kasein dari ekstraksi susu serta memahami cara mengekstraksi kasein '
                'dari susu.',
      'prinsip': 'Kasein dalam susu diisolasi melalui penambahan asam asetat untuk mengubah kondisi larutan sehingga '
                 'kasein mengalami denaturasi dan pengendapan. Pengaturan pH hingga mendekati titik isoelektriknya (pH '
                 '4,6) mengakibatkan muatan bersih kasein mendekati nol sehingga gaya tolak-menolak antarmolekul '
                 'berkurang dan terbentuk gumpalan kasein (agregasi) yang dipisahkan melalui penyaringan.',
      'reaksi': 'Kasein–COO⁻ (larut) + H⁺ (dari CH3COOH) → Kasein–COOH (pH ≈ 4,6, mengendap)',
      'alat': ['Piala gelas 250 mL dan 500 mL',
               'Gelas ukur 25 mL',
               'Tabung reaksi',
               'Pipet tetes',
               'Hotplate / pemanas',
               'Oven',
               'Kertas saring',
               'Kaca arloji besar'],
      'bahan': ['Susu sapi cair',
                'Susu kambing cair',
                'Asam asetat glasial',
                'Etanol 95%',
                'Campuran etanol–petroleum eter (1:1)',
                'Eter'],
      'langkah': ['Susu sebanyak 100 mL dimasukkan ke dalam gelas beker dan dipanaskan hingga mencapai suhu 40°C.',
                  'Susu hangat ditambahkan 1 mL asam asetat glasial tetes demi tetes hingga pH 4,6 sambil diaduk, '
                  'kemudian campuran dibiarkan mendingin pada suhu kamar.',
                  'Endapan yang terbentuk disaring menggunakan kertas saring, lalu dicuci dengan 20 mL etanol 95% dan '
                  'didekantasi.',
                  'Endapan dicuci kembali dengan 50 mL campuran etanol–petroleum eter (1:1) dan didekantasi, kemudian '
                  'endapan hasil dekantasi ditambahkan 50 mL eter dan didekantasi kembali.',
                  'Endapan dipindahkan ke atas kaca arloji dan dikeringkan di dalam oven hingga diperoleh endapan '
                  'kering berupa kasein.'],
      'catatan': 'Etanol, petroleum eter, dan eter sangat mudah terbakar: kerjakan jauh dari api terbuka dan gunakan '
                 'lemari asam.',
      'pengamatan': [{'Sampel': 'Susu sapi',
                      'Pemanasan': '',
                      'Asam Asetat Glasial': '',
                      'Etanol 95%': '',
                      'Campuran Etanol–PE (1:1)': '',
                      'Eter': '',
                      'Pengeringan': ''},
                     {'Sampel': 'Susu kambing',
                      'Pemanasan': '',
                      'Asam Asetat Glasial': '',
                      'Etanol 95%': '',
                      'Campuran Etanol–PE (1:1)': '',
                      'Eter': '',
                      'Pengeringan': ''}]},
 15: {'judul': 'Uji Kualitatif Protein',
      'tujuan': 'Memahami cara uji kualitatif protein melalui uji Biuret dan uji Ninhidrin.',
      'prinsip': 'Uji kualitatif protein dilakukan berdasarkan reaksi kimia antara protein dengan pereaksi tertentu '
                 'yang menghasilkan perubahan warna untuk mendeteksi adanya asam amino dan ikatan peptida dalam '
                 'sampel. Pada uji Biuret, ion Cu²⁺ dalam suasana basa (NaOH) bereaksi dengan ikatan peptida pada '
                 'protein sehingga membentuk kompleks berwarna ungu. Pada uji Ninhidrin, pereaksi ninhidrin bereaksi '
                 'dengan gugus amino bebas menghasilkan senyawa berwarna biru keunguan.',
      'reaksi': 'Uji Biuret: Ikatan peptida (–CO–NH–) + Cu²⁺ —(OH⁻)→ Kompleks koordinasi Cu²⁺–peptida (ungu)\n'
                "Uji Ninhidrin: R–CH(NH2)–COOH + 2 Ninhidrin —(Δ)→ Ruhemann's purple (biru keunguan) + R–CHO + CO2 + 3 "
                'H2O',
      'alat': ['Tabung reaksi', 'Pipet tetes', 'Vortex mixer', 'Pemanas Bunsen', 'Piala gelas 250 mL'],
      'bahan': ['Kasein susu sapi', 'Kasein susu kambing', 'Etanol', 'NaOH 40%', 'CuSO4 0,5%', 'Ninhidrin 0,1%'],
      'langkah': ['[Uji Biuret] Sebanyak 1 gram kasein dimasukkan ke dalam tabung reaksi, ditambahkan 5 mL etanol, '
                  'lalu diaduk menggunakan vortex mixer.',
                  '[Uji Biuret] Sebanyak 1 mL larutan NaOH 40% ditambahkan ke dalam campuran dan diaduk kembali.',
                  '[Uji Biuret] Sebanyak 2 tetes CuSO4 0,5% ditambahkan ke dalam campuran, dikocok, dan perubahan '
                  'warna yang terjadi diamati.',
                  '[Uji Ninhidrin] Sebanyak 1 gram kasein dimasukkan ke dalam tabung reaksi, ditambahkan 5 mL etanol, '
                  'lalu diaduk menggunakan vortex mixer.',
                  '[Uji Ninhidrin] Sebanyak 5 tetes larutan ninhidrin 0,1% ditambahkan ke dalam campuran, kemudian '
                  'dipanaskan hingga mendidih dan perubahan warna yang terjadi diamati.'],
      'catatan': 'NaOH 40% sangat korosif: gunakan sarung tangan dan kacamata pelindung. Hati-hati saat memanaskan '
                 'campuran etanol dengan Bunsen.',
      'pengamatan': [{'Sampel': 'Kasein susu sapi', 'Uji Biuret': '', 'Uji Ninhidrin': ''},
                     {'Sampel': 'Kasein susu kambing', 'Uji Biuret': '', 'Uji Ninhidrin': ''}]},
 16: {'judul': 'Uji Kuantitatif Protein dengan Metode Biuret',
      'tujuan': 'Menentukan kadar protein dalam larutan sampel dengan metode Biuret.',
      'prinsip': 'Penetapan kadar protein dengan metode Biuret didasarkan pada reaksi ion Cu²⁺ dengan gugus –CONH– '
                 'pada ikatan peptida dalam suasana basa yang menghasilkan kompleks berwarna ungu. Intensitas warna '
                 'yang terbentuk sebanding dengan konsentrasi protein, sehingga kadar protein ditentukan dari hubungan '
                 'absorbansi dan konsentrasi larutan standar BSA pada panjang gelombang 550 nm menggunakan kurva '
                 'kalibrasi.',
      'reaksi': 'Cu²⁺ + ikatan peptida (–CO–NH–) —(OH⁻)→ Kompleks Cu²⁺–peptida berwarna ungu (λ = 550 nm)',
      'alat': ['Tabung reaksi',
               'Pipet tetes',
               'Pipet volum 2 mL',
               'Mikroburet',
               'Vortex mixer',
               'Spektrofotometer UV-Vis'],
      'bahan': ['Susu cair sapi', 'Susu cair kambing', 'Protein standar BSA', 'Akuades', 'Reagen Biuret'],
      'langkah': ['[Pembuatan Kurva Standar] Larutan protein standar BSA dimasukkan ke dalam tabung reaksi yang '
                  'berbeda dengan variasi volume 0 (blanko); 0,1; 0,2; 0,4; 0,6; 0,8; dan 1 mL.',
                  'Akuades ditambahkan ke masing-masing tabung reaksi hingga volume total mencapai 4 mL.',
                  'Sebanyak 6 mL reagen Biuret ditambahkan ke setiap tabung, dihomogenkan, dan didiamkan selama 30 '
                  'menit hingga terbentuk warna ungu sempurna.',
                  'Absorbansi larutan diukur dan dicatat pada panjang gelombang 550 nm, kemudian kurva standar dibuat '
                  'antara konsentrasi protein dan absorbansi.',
                  '[Penetapan Kadar Protein Susu] Sebanyak 1 mL susu dimasukkan ke dalam tabung reaksi, ditambahkan '
                  'akuades hingga volume total 4 mL, lalu diaduk menggunakan vortex mixer.',
                  'Sebanyak 6 mL reagen Biuret ditambahkan ke dalam sampel, dihomogenkan, dan didiamkan selama 30 '
                  'menit hingga terbentuk warna ungu sempurna.',
                  'Absorbansi sampel diukur dan dicatat pada panjang gelombang 550 nm, kemudian konsentrasi protein '
                  'ditentukan menggunakan kurva standar.'],
      'catatan': 'Gunakan menu Calculate → Kadar protein (kurva Biuret) untuk regresi linear dan perhitungan kadar.',
      'pengamatan': [{'Sampel': 'Protein standar BSA 0 (blanko)', 'Absorbansi (550 nm)': '', 'Konsentrasi': ''},
                     {'Sampel': 'Protein standar BSA 0,1', 'Absorbansi (550 nm)': '', 'Konsentrasi': ''},
                     {'Sampel': 'Protein standar BSA 0,2', 'Absorbansi (550 nm)': '', 'Konsentrasi': ''},
                     {'Sampel': 'Protein standar BSA 0,4', 'Absorbansi (550 nm)': '', 'Konsentrasi': ''},
                     {'Sampel': 'Protein standar BSA 0,6', 'Absorbansi (550 nm)': '', 'Konsentrasi': ''},
                     {'Sampel': 'Protein standar BSA 0,8', 'Absorbansi (550 nm)': '', 'Konsentrasi': ''},
                     {'Sampel': 'Protein standar BSA 1', 'Absorbansi (550 nm)': '', 'Konsentrasi': ''},
                     {'Sampel': 'Susu cair sapi', 'Absorbansi (550 nm)': '', 'Konsentrasi': ''},
                     {'Sampel': 'Susu cair kambing', 'Absorbansi (550 nm)': '', 'Konsentrasi': ''}]},
 17: {'judul': 'Penetapan Kadar Protein Metode Mikro Kjeldahl',
      'tujuan': 'Menetapkan kadar protein kasar dari kadar nitrogen total dengan metode Mikro Kjeldahl. (Catatan: '
                'tujuan laprak tidak tercantum pada laprak contoh; mengacu pada diktat dan data existing.)',
      'prinsip': 'Metode Kjeldahl menetapkan kandungan protein berdasarkan pengukuran kadar nitrogen total melalui '
                 'tiga tahap: destruksi (digestion) dengan H2SO4 pekat, K2SO4, dan katalis HgO menjadi (NH4)2SO4; '
                 'destilasi dengan NaOH–Na2S2O3 yang membebaskan gas NH3 untuk ditangkap larutan H3BO3; serta titrasi '
                 'dengan HCl 0,02 N standar (1 mol HCl = 1 mol N = 14 g N), kemudian dikalikan faktor konversi '
                 'protein.',
      'reaksi': 'Destruksi: Bahan organik (sampel) + (K2SO4, HgO, H2SO4) → (NH4)2SO4\n'
                'Destilasi: (NH4)2SO4 + 2 NaOH → Na2SO4 + 2 H2O + 2 NH3\n'
                '           2 NH3 + 2 H3BO3 → 2 NH4H2BO3\n'
                'Titrasi:   2 NH4H2BO3 + 2 HCl → 2 NH4Cl + 2 H3BO3',
      'alat': ['Pemanas Kjeldahl lengkap dengan penghisap uap/aspirator di ruang asam',
               'Labu Kjeldahl 30 mL',
               'Alat destilasi lengkap',
               'Buret 50 mL',
               'Labu takar 100 mL dan 1000 mL',
               'Pipet volum 2 mL, 5 mL, 10 mL',
               'Erlenmeyer 100 mL dan 250 mL',
               'Gelas piala 250 mL',
               'Neraca analitik',
               'Pengaduk magnetik',
               'Pipet tetes'],
      'bahan': ['Susu bubuk',
                'Asam sulfat pekat (BJ 1,84)',
                'Air raksa oksida (HgO)',
                'Kalium sulfat (K2SO4)',
                'Larutan 60% NaOH – 5% Na2S2O3 (60 g NaOH + 5 g Na2S2O3·5H2O ad 100 mL)',
                'Larutan jenuh asam borat (H3BO3)',
                'Larutan HCl 0,02 N',
                'NaOH 0,02 N terstandar',
                'Batu didih',
                'Air destilata',
                'Indikator MM-MB (2 bagian 0,2% metil merah : 1 bagian 0,2% metilen biru dalam etanol)',
                'Indikator fenolftalein 1%'],
      'langkah': ['[Destruksi] Sampel sebanyak 100–250 mg ditimbang ke dalam labu Kjeldahl.',
                  '[Destruksi] Sebanyak 1,0 ± 0,1 g K2SO4, 40 ± 10 mg HgO, 2 ± 0,1 mL H2SO4 pekat, dan 2–3 butir batu '
                  'didih ditambahkan ke dalam labu, kemudian dididihkan selama 1–1,5 jam dengan kenaikan suhu bertahap '
                  'hingga cairan menjadi jernih lalu didinginkan.',
                  '[Destilasi] Sejumlah kecil akuades ditambahkan secara perlahan melalui dinding labu dan digoyang '
                  'perlahan agar kristal yang terbentuk larut kembali.',
                  '[Destilasi] Isi labu dipindahkan ke dalam alat destilasi, labu dibilas 5–6 kali dengan 1–2 mL '
                  'akuades, lalu air cucian dipindahkan ke labu destilasi dan ditambahkan 8–10 mL larutan 60% NaOH–5% '
                  'Na2S2O3.',
                  '[Destilasi] Erlenmeyer 250 mL berisi 5 mL larutan H3BO3 dan 2–4 tetes indikator MM-MB diletakkan di '
                  'bawah kondensor dengan ujung kondensor terendam di bawah larutan H3BO3, kemudian destilasi '
                  'dilakukan hingga diperoleh sekitar 15 mL destilat.',
                  '[Standardisasi HCl 0,02 N] Sebanyak 25 mL larutan HCl 0,02 N dipipet ke dalam erlenmeyer 250 mL, '
                  'ditambahkan 2–3 tetes indikator fenolftalein 1%, dan dititrasi menggunakan NaOH 0,02 N terstandar '
                  'hingga berubah warna menjadi merah muda; normalitas HCl dihitung dengan rumus N HCl = (mL NaOH × N '
                  'NaOH) / mL HCl.',
                  '[Titrasi & Blanko] Destilat diencerkan hingga sekitar 50 mL lalu dititrasi menggunakan HCl 0,02 N '
                  'terstandar hingga terjadi perubahan warna menjadi abu-abu; penetapan blanko (tanpa sampel) '
                  'dilakukan dengan prosedur yang sama.',
                  '[Perhitungan] Kadar nitrogen dan protein dihitung dengan rumus % N = ((mL HCl sampel − mL HCl '
                  'blanko) × N HCl × 14,007 / mg sampel) × 100 dan % Protein = % N × faktor konversi sesuai Tabel '
                  'Faktor Konversi.'],
      'catatan': 'HgO dan H2SO4 pekat sangat berbahaya/toksik. Destruksi wajib di ruang asam dengan leher labu '
                 'menghadap dinding, dan pisahkan limbah merkuri.',
      'pengamatan': [{'Parameter': 'Bobot sampel (mg)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Volume HCl 0,02 N sampel (mL)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Volume HCl 0,02 N blanko (mL)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Normalitas HCl terstandar (N)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Faktor konversi protein (F)', 'Hasil Pengamatan': ''},
                     {'Parameter': '% Nitrogen (%)', 'Hasil Pengamatan': ''},
                     {'Parameter': '% Protein (%)', 'Hasil Pengamatan': ''}],
      'tabel_ref': [{'Tipe Pangan': 'Campuran', '% N dalam Protein (X)': '16,00', 'Faktor Konversi (100/X)': '6,25'},
                    {'Tipe Pangan': 'Daging', '% N dalam Protein (X)': '16,00', 'Faktor Konversi (100/X)': '6,25'},
                    {'Tipe Pangan': 'Maizena', '% N dalam Protein (X)': '16,00', 'Faktor Konversi (100/X)': '6,25'},
                    {'Tipe Pangan': 'Roti, gandum, makaroni, bakmi',
                     '% N dalam Protein (X)': '16,00',
                     'Faktor Konversi (100/X)': '6,25'},
                    {'Tipe Pangan': 'Susu dan produk susu',
                     '% N dalam Protein (X)': '15,66',
                     'Faktor Konversi (100/X)': '6,38'},
                    {'Tipe Pangan': 'Tepung', '% N dalam Protein (X)': '17,54', 'Faktor Konversi (100/X)': '5,70'},
                    {'Tipe Pangan': 'Telur', '% N dalam Protein (X)': '14,97', 'Faktor Konversi (100/X)': '6,68'},
                    {'Tipe Pangan': 'Gelatin', '% N dalam Protein (X)': '18,02', 'Faktor Konversi (100/X)': '5,55'},
                    {'Tipe Pangan': 'Kedelai', '% N dalam Protein (X)': '17,51', 'Faktor Konversi (100/X)': '5,71'},
                    {'Tipe Pangan': 'Beras', '% N dalam Protein (X)': '16,81', 'Faktor Konversi (100/X)': '5,95'},
                    {'Tipe Pangan': 'Kacang tanah',
                     '% N dalam Protein (X)': '18,32',
                     'Faktor Konversi (100/X)': '5,46'}]},
 18: {'judul': 'Menghitung Titik Isoelektrik Asam Amino',
      'tujuan': 'Memahami cara menghitung titik isoelektrik asam amino.',
      'prinsip': 'Titik isoelektrik (pI) merupakan kondisi pH ketika jumlah muatan positif dan negatif asam amino '
                 'seimbang (zwitterion) sehingga muatan bersihnya nol. Nilai pI ditentukan dari rata-rata dua nilai '
                 'pKa yang mengapit bentuk zwitterion: pI = ½(pKa_x + pKa_y). Pada asam amino netral digunakan pKa '
                 '(-COOH) dan pKb (-NH3⁺), sedangkan pada asam amino bergugus R asam/basa melibatkan nilai pKR.',
      'reaksi': 'R–CH(NH3⁺)–COOH (+1) ⇌ R–CH(NH3⁺)–COO⁻ (0, zwitterion) + H⁺ ⇌ R–CH(NH2)–COO⁻ (-1) + H⁺\n'
                'pI netral = ½(pKa1 + pKa2) | pI asam = ½(pKa1 + pKR) | pI basa = ½(pKa2 + pKR)',
      'alat': ['Alat tulis', 'Kertas'],
      'bahan': ['Tabel Data Asam Amino (Tabel 2 Diktat)'],
      'langkah': ['Data nilai pKa (–COOH), pKb (–NH3⁺), dan pKR (Gugus R) pada Tabel 2 Data Asam Amino diamati dan '
                  'dicatat.',
                  'Jenis gugus samping (netral, asam, atau basa) dari masing-masing asam amino diidentifikasi '
                  'berdasarkan tabel data.',
                  'Titik isoelektrik (pI) setiap asam amino dihitung menggunakan rumus pI = ½ (pKa_x + pKa_y).'],
      'catatan': 'Di laporan contoh, pI Asp, Glu, His, Sis, Lis, dan Arg memakai pasangan pKa yang keliru. Gunakan '
                 'kalkulator Titik isoelektrik di menu Calculate untuk verifikasi.',
      'pengamatan': [{'No': 1,
                      'Asam Amino': 'Glisin',
                      'pKa (-COOH)': '2,34',
                      'pKb (-NH3+)': '9,6',
                      'pKR (Gugus R)': '-',
                      'Titik Isoelektrik (pI)': ''},
                     {'No': 2,
                      'Asam Amino': 'Alanin',
                      'pKa (-COOH)': '2,34',
                      'pKb (-NH3+)': '9,69',
                      'pKR (Gugus R)': '-',
                      'Titik Isoelektrik (pI)': ''},
                     {'No': 3,
                      'Asam Amino': 'Leusin',
                      'pKa (-COOH)': '2,36',
                      'pKb (-NH3+)': '9,60',
                      'pKR (Gugus R)': '-',
                      'Titik Isoelektrik (pI)': ''},
                     {'No': 4,
                      'Asam Amino': 'Serin',
                      'pKa (-COOH)': '2,21',
                      'pKb (-NH3+)': '9,15',
                      'pKR (Gugus R)': '-',
                      'Titik Isoelektrik (pI)': ''},
                     {'No': 5,
                      'Asam Amino': 'Treonin',
                      'pKa (-COOH)': '2,63',
                      'pKb (-NH3+)': '10,43',
                      'pKR (Gugus R)': '-',
                      'Titik Isoelektrik (pI)': ''},
                     {'No': 6,
                      'Asam Amino': 'Glutamin',
                      'pKa (-COOH)': '2,17',
                      'pKb (-NH3+)': '9,13',
                      'pKR (Gugus R)': '-',
                      'Titik Isoelektrik (pI)': ''},
                     {'No': 7,
                      'Asam Amino': 'Asam Aspartat',
                      'pKa (-COOH)': '2,09',
                      'pKb (-NH3+)': '9,82',
                      'pKR (Gugus R)': '3,86',
                      'Titik Isoelektrik (pI)': ''},
                     {'No': 8,
                      'Asam Amino': 'Asam Glutamat',
                      'pKa (-COOH)': '2,19',
                      'pKb (-NH3+)': '9,67',
                      'pKR (Gugus R)': '4,25',
                      'Titik Isoelektrik (pI)': ''},
                     {'No': 9,
                      'Asam Amino': 'Histidin',
                      'pKa (-COOH)': '1,82',
                      'pKb (-NH3+)': '9,17',
                      'pKR (Gugus R)': '6,0',
                      'Titik Isoelektrik (pI)': ''},
                     {'No': 10,
                      'Asam Amino': 'Sistein',
                      'pKa (-COOH)': '1,71',
                      'pKb (-NH3+)': '10,78',
                      'pKR (Gugus R)': '8,33',
                      'Titik Isoelektrik (pI)': ''},
                     {'No': 11,
                      'Asam Amino': 'Tirosin',
                      'pKa (-COOH)': '2,20',
                      'pKb (-NH3+)': '9,11',
                      'pKR (Gugus R)': '10,07',
                      'Titik Isoelektrik (pI)': ''},
                     {'No': 12,
                      'Asam Amino': 'Lisin',
                      'pKa (-COOH)': '2,18',
                      'pKb (-NH3+)': '8,95',
                      'pKR (Gugus R)': '10,53',
                      'Titik Isoelektrik (pI)': ''},
                     {'No': 13,
                      'Asam Amino': 'Arginin',
                      'pKa (-COOH)': '2,17',
                      'pKb (-NH3+)': '9,04',
                      'pKR (Gugus R)': '12,48',
                      'Titik Isoelektrik (pI)': ''}]},
 19: {'judul': 'Penentuan Titik Isoelektrik Protein',
      'tujuan': 'Untuk menentukan dan mengetahui titik isoelektrik dari suatu protein secara kualitatif, mengetahui '
                'adanya senyawa yang mengandung peptida dalam sampel, serta mengidentifikasi adanya protein dengan tes '
                'pengendapan.',
      'prinsip': 'Interaksi antara kasein dengan penyangga (buffer) asetat pada berbagai kondisi pH dapat menyebabkan '
                 'terbentuknya kekeruhan atau endapan. Ketika pH mendekati titik isoelektriknya, gaya tolak-menolak '
                 'protein berkurang dan kestabilan protein turun sehingga mudah menggumpal dan mengendap paling cepat '
                 'atau paling banyak.',
      'reaksi': 'Kasein + CH3COOH / CH3COO⁻ (buffer asetat) → Perubahan pH → Pengendapan pada titik isoelektrik (pI)',
      'alat': ['Tabung reaksi', 'Pipet tetes', 'Pemanas bunsen', 'Penangas air'],
      'bahan': ['Larutan kasein netral (kasein susu sapi dan kasein susu kambing)',
                'Buffer asetat (pH 3,8; 4,7; 5,0; 5,3; 5,9; dan pH 7)'],
      'langkah': ['Sebanyak 5 tabung reaksi yang bersih dan kering disiapkan, lalu masing-masing diisi dengan 1 mL '
                  'larutan kasein netral.',
                  'Sebanyak 1 mL buffer asetat dengan variasi pH 3,8; 4,7; 5,0; 5,3; dan 5,9 (serta pH 7 sesuai tabel '
                  'pengamatan apabila diuji) ditambahkan ke masing-masing tabung.',
                  'Campuran dikocok hingga homogen, kemudian derajat kekeruhannya dicatat setelah 0, 10, dan 30 menit.',
                  'Tabung yang menghasilkan pembentukan endapan maksimal diamati dan dicatat.',
                  'Seluruh tabung selanjutnya dipanaskan di dalam penangas air.',
                  'Hasil pemanasan diamati; pembentukan endapan atau kekeruhan paling cepat atau paling banyak '
                  'menunjukkan titik isoelektrik protein tersebut.'],
      'catatan': '',
      'pengamatan': [{'Sampel': 'Kasein susu sapi',
                      'pH 3,8': '',
                      'pH 4,7': '',
                      'pH 5,0': '',
                      'pH 5,3': '',
                      'pH 5,9': '',
                      'pH 7': '',
                      'Pemanasan': ''},
                     {'Sampel': 'Kasein susu kambing',
                      'pH 3,8': '',
                      'pH 4,7': '',
                      'pH 5,0': '',
                      'pH 5,3': '',
                      'pH 5,9': '',
                      'pH 7': '',
                      'Pemanasan': ''}]},
 20: {'judul': 'Denaturasi, Flokulasi, dan Koagulasi Protein',
      'tujuan': 'Memahami proses terjadinya denaturasi, flokulasi, dan koagulasi protein.',
      'prinsip': 'Denaturasi merupakan perubahan struktur tiga dimensi protein akibat pengaruh pH dan pemanasan tanpa '
                 'pemutusan utama ikatan peptida. Protein yang mengalami perubahan struktur kehilangan kelarutannya '
                 'dan mengalami agregasi atau pengendapan yang menunjukkan terjadinya flokulasi dan koagulasi.',
      'reaksi': '',
      'alat': ['Tabung reaksi', 'Gelas kimia (beaker 600 mL)', 'Hotplate / pemanas', 'Kertas saring', 'Corong gelas'],
      'bahan': ['Susu sapi',
                'Susu kambing',
                'Larutan 2% kasein susu sapi',
                'Larutan 2% kasein susu kambing',
                'Larutan HCl 0,1%',
                'Larutan buffer pH 4,7',
                'Larutan NaOH 0,1 N',
                'Akuades'],
      'langkah': ['Tiga buah tabung reaksi A, B, dan C masing-masing diisi dengan 3 mL larutan kasein susu sapi 2% '
                  'yang telah disaring, kemudian ditambahkan 1 mL HCl 0,1% pada tabung A, 1 mL larutan buffer pH 4,7 '
                  'pada tabung B, dan 1 mL NaOH 0,1 N pada tabung C.',
                  'Ketiga tabung reaksi diletakkan di dalam gelas beker 600 mL berisi air, kemudian suhu dinaikkan '
                  'secara perlahan hingga air mendidih selama 5 menit; perubahan pada masing-masing tabung serta '
                  'suhunya dicatat.',
                  'Ketiga tabung diangkat dan didinginkan, lalu pada tabung A dan tabung C ditambahkan 10 mL larutan '
                  'buffer pH 4,7 dan perubahan yang terjadi dicatat.',
                  'Cairan pada masing-masing tabung disaring dan endapan pada kertas saring dibilas dengan akuades; '
                  'presipitasi pada tabung A dan C menunjukkan protein terdenaturasi, sedangkan presipitasi pada '
                  'tabung B menunjukkan protein terkoagulasi.',
                  'Perlakuan yang sama dilakukan terhadap ketiga sampel lainnya.'],
      'catatan': '',
      'pengamatan': [{'Sampel': 'Kasein susu sapi',
                      'Pemanasan — A (HCl 0,1%)': '',
                      'Pemanasan — B (Buffer pH 4,7)': '',
                      'Pemanasan — C (NaOH 0,1 N)': '',
                      'Buffer pH 4,7 — A': '',
                      'Buffer pH 4,7 — C': ''},
                     {'Sampel': 'Kasein susu kambing',
                      'Pemanasan — A (HCl 0,1%)': '',
                      'Pemanasan — B (Buffer pH 4,7)': '',
                      'Pemanasan — C (NaOH 0,1 N)': '',
                      'Buffer pH 4,7 — A': '',
                      'Buffer pH 4,7 — C': ''},
                     {'Sampel': 'Susu sapi',
                      'Pemanasan — A (HCl 0,1%)': '',
                      'Pemanasan — B (Buffer pH 4,7)': '',
                      'Pemanasan — C (NaOH 0,1 N)': '',
                      'Buffer pH 4,7 — A': '',
                      'Buffer pH 4,7 — C': ''},
                     {'Sampel': 'Susu kambing',
                      'Pemanasan — A (HCl 0,1%)': '',
                      'Pemanasan — B (Buffer pH 4,7)': '',
                      'Pemanasan — C (NaOH 0,1 N)': '',
                      'Buffer pH 4,7 — A': '',
                      'Buffer pH 4,7 — C': ''}]},
 21: {'judul': 'Elektroforesis Protein',
      'tujuan': 'Memisahkan dan menganalisis profil protein susu menggunakan elektroforesis SDS-PAGE. (Catatan: tujuan '
                'laprak tidak tercantum pada laprak contoh; mengacu pada diktat dan data existing.)',
      'prinsip': 'Pemisahan biomolekul protein dalam medan listrik menggunakan gel poliakrilamida (SDS-PAGE). Deterjen '
                 'SDS mendenaturasi protein dan memberikan muatan negatif seragam sehingga protein bermigrasi dan '
                 'terpisah dalam gel akrilamida 12% berdasarkan ukuran/bobot molekulnya.',
      'reaksi': '',
      'alat': ['Erlenmeyer',
               'Gelas piala',
               'Tabung reaksi',
               'Mikrotube 1,5 mL',
               'Pipet tetes',
               'Mikropipet',
               'Sentrifus / table-top centrifuge',
               'Seperangkat alat elektroforesis',
               'Protein mini gel cassettes (Bio-Rad)',
               'Heating block module',
               'Power supply',
               'Gloves',
               'Filter paper'],
      'bahan': ['Susu sapi',
                'Susu kambing',
                'Aqua bidestilata (ddH2O)',
                'NaOH',
                'Asam sulfat',
                'HCl',
                'Coomassie Brilliant Blue R250',
                'Asam asetat',
                'Metanol',
                'Isopropanol',
                'Sodium dodesil sulfat (SDS)',
                'Akrilamida–bisakrilamida 30% (29:1 / 37,5:1)',
                'Amonium persulfat (APS)',
                'TEMED',
                'Tris-HCl (pH 6,8)',
                'Tris base',
                'Glisin',
                'EDTA',
                'Bromofenol blue',
                'Gliserol',
                'β-Merkaptoetanol',
                'Urea 8 M',
                'Bovine serum albumin (BSA)',
                'Pre-stain protein MW marker',
                '10x running buffer',
                '2x SDS protein sample buffer'],
      'langkah': ['Seperangkat alat elektroforesis protein disiapkan, plate kaca dibersihkan dengan metanol, lalu klem '
                  'dipasang pada stand.',
                  'Sampel dilarutkan dalam larutan urea 8 M hingga diperoleh konsentrasi protein sekitar 40 mg/mL '
                  'berdasarkan metode Bradford.',
                  'Larutan sampel dicampurkan dengan buffer sampel 2X (10% SDS, 2% β-merkaptoetanol, 10% gliserol, '
                  '0,05% bromofenol blue, pH 6,8) dengan perbandingan 1:1, kemudian dipanaskan selama 10 menit pada '
                  'suhu 95°C.',
                  'Sampel didinginkan dan diambil sebanyak 15 µL untuk dipisahkan pada gel akrilamida 12% yang telah '
                  'diisi running buffer (Tris, glisin, dan SDS).',
                  'Gel elektroforesis diisi dengan (1) BSA 10 mg/mL dan 50 mg/mL, (2) sampel susu, dan (3) protein '
                  'marker, kemudian elektroforesis dijalankan pada tegangan 75 V selama 180 menit pada suhu 15°C.',
                  'Proses dilanjutkan dengan pewarnaan (0,1% Coomassie Brilliant Blue R250, 10% asam asetat, 40% '
                  'metanol) yang meliputi pencucian dengan akuades, perendaman dalam larutan pewarna selama 1 jam, '
                  'pencucian dengan akuades, dan fiksasi dengan larutan fiksasi (30% metanol, 10% asam asetat).',
                  'Pita protein yang terbentuk pada gel dianalisis.'],
      'catatan': 'Akrilamida bersifat neurotoksik dan β-merkaptoetanol toksik/berbau menyengat: wajib gunakan sarung '
                 'tangan dan lemari asam.',
      'pengamatan': [{'Lajur / Sampel': 'Protein Marker',
                      'Jarak Migrasi Pita (cm)': '',
                      'Estimasi Bobot Molekul (kDa)': '',
                      'Keterangan Pita': ''},
                     {'Lajur / Sampel': 'BSA 10 mg/mL',
                      'Jarak Migrasi Pita (cm)': '',
                      'Estimasi Bobot Molekul (kDa)': '',
                      'Keterangan Pita': ''},
                     {'Lajur / Sampel': 'BSA 50 mg/mL',
                      'Jarak Migrasi Pita (cm)': '',
                      'Estimasi Bobot Molekul (kDa)': '',
                      'Keterangan Pita': ''},
                     {'Lajur / Sampel': 'Susu sapi',
                      'Jarak Migrasi Pita (cm)': '',
                      'Estimasi Bobot Molekul (kDa)': '',
                      'Keterangan Pita': ''},
                     {'Lajur / Sampel': 'Susu kambing',
                      'Jarak Migrasi Pita (cm)': '',
                      'Estimasi Bobot Molekul (kDa)': '',
                      'Keterangan Pita': ''}]},
 22: {'judul': 'Hidrolisis Laktosa oleh Enzim Laktase',
      'tujuan': 'Untuk mengubah laktosa menjadi gula penyusunnya, yaitu glukosa dan galaktosa.',
      'prinsip': 'Reaksi pemecahan ikatan β-1,4-glikosidik pada laktosa menjadi dua unit monosakarida penyusunnya '
                 '(glukosa dan galaktosa) dikatalisis secara spesifik oleh enzim laktase. Keberhasilan proses '
                 'hidrolisis diuji melalui uji Fehling, di mana gula pereduksi mereduksi ion Cu²⁺ dalam suasana basa '
                 'dan pemanasan menjadi ion Cu⁺ yang ditandai pembentukan endapan merah bata (Cu2O).',
      'reaksi': 'Laktosa + H2O ⇌(Enzim Laktase) D-galaktosa + D-glukosa\n'
                'Uji Fehling: Gula pereduksi + 2 Cu²⁺ + 5 OH⁻ —(Δ)→ Asam karboksilat + Cu2O↓ (merah bata) + 3 H2O',
      'alat': ['Tabung reaksi', 'Pipet tetes'],
      'bahan': ['Susu sapi cair', 'Susu kambing cair', 'Larutan laktosa 1 M', 'Enzim laktase', 'Pereaksi Fehling'],
      'langkah': ['Dua buah tabung reaksi disiapkan; tabung reaksi pertama diisi dengan 1 mL sampel, sedangkan tabung '
                  'reaksi kedua diisi dengan 1 mL sampel dan 1 mL enzim laktase.',
                  'Beberapa tetes pereaksi Fehling ditambahkan ke dalam masing-masing tabung reaksi.',
                  'Perubahan yang terjadi diamati dan dicatat untuk sampel susu sapi, susu kambing, dan larutan '
                  'laktosa 1 M.'],
      'catatan': 'Laktosa sendiri merupakan gula pereduksi, sehingga uji Fehling positif pada kontrol belum '
                 'membuktikan terjadinya hidrolisis enzimatik tanpa pembandingan intensitas endapan/peningkatan gula '
                 'pereduksi.',
      'pengamatan': [{'Sampel': 'Susu sapi',
                      'Pereaksi Fehling': '',
                      'Enzim Laktase': '',
                      'Enzim Laktase + Pereaksi Fehling': ''},
                     {'Sampel': 'Susu kambing',
                      'Pereaksi Fehling': '',
                      'Enzim Laktase': '',
                      'Enzim Laktase + Pereaksi Fehling': ''},
                     {'Sampel': 'Larutan laktosa',
                      'Pereaksi Fehling': '',
                      'Enzim Laktase': '',
                      'Enzim Laktase + Pereaksi Fehling': ''}]},
 23: {'judul': 'Hidrolisis Pati secara Enzimatis',
      'tujuan': 'Untuk memecah pati menjadi maltosa (dan dekstrin/oligosakarida).',
      'prinsip': 'Enzim α-amilase memutus ikatan α-1,4-glikosidik di dalam molekul pati secara acak untuk menghasilkan '
                 'molekul rantai pendek seperti dekstrin, maltosa, dan glukosa pada kondisi pH dan suhu optimum. '
                 'Penambahan Ca(OH)2 menyediakan ion Ca²⁺ yang berperan sebagai kofaktor stabilisator termal untuk '
                 'menjaga integritas struktur tersier enzim pada pemanasan suhu tinggi (95°C).',
      'reaksi': 'Pati (ikatan α-1,4-glikosidik) + H2O —(α-amilase, Ca²⁺, pH 6–6,5, 95°C)→ Dekstrin + Maltosa / '
                'Oligosakarida',
      'alat': ['Tabung reaksi', 'Pipet tetes', 'Pemanas Bunsen / hotplate', 'Piala gelas 250 mL'],
      'bahan': ['Pati (larutan pati)', 'α-Amilase', 'Kalsium hidroksida Ca(OH)2', 'Asam klorida (HCl) encer'],
      'langkah': ['[Tanpa Ca(OH)2] Sebanyak 1 mL larutan pati dimasukkan ke dalam tabung reaksi.',
                  '[Tanpa Ca(OH)2] Larutan HCl encer ditambahkan hingga pH mencapai 6–6,5.',
                  '[Tanpa Ca(OH)2] Sebanyak 1 mL enzim α-amilase ditambahkan, kemudian campuran dipanaskan hingga suhu '
                  '95°C dan perubahan yang terjadi diamati.',
                  '[Dengan Ca(OH)2] Sebanyak 1 mL larutan pati dimasukkan ke dalam tabung reaksi dan ditambahkan 1 mL '
                  'larutan kalsium hidroksida Ca(OH)2.',
                  '[Dengan Ca(OH)2] Larutan HCl encer ditambahkan hingga pH mencapai 6–6,5.',
                  '[Dengan Ca(OH)2] Sebanyak 1 mL enzim α-amilase ditambahkan, kemudian campuran dipanaskan hingga '
                  'suhu 95°C dan perubahan yang terjadi diamati.'],
      'catatan': '',
      'pengamatan': [{'Sampel': 'Larutan pati', 'Tanpa Ca(OH)2': '', 'Dengan Ca(OH)2': ''}]},
 24: {'judul': 'Denaturasi, Flokulasi, dan Koagulasi Enzim',
      'tujuan': 'Untuk mengendapkan enzim dengan penambahan asam atau basa serta pemanasan.',
      'prinsip': 'Paparan suhu tinggi dan kondisi pH ekstrem merusak ikatan non-kovalen yang menopang konformasi '
                 'tersier/kuartener protein enzim sehingga situs aktif rusak dan kehilangan aktivitas katalitik. '
                 'Terbukanya lipatan protein memicu terbentuknya agregat halus (flokulasi) pada titik isoelektrik, dan '
                 'pemanasan lebih lanjut memperkuat ikatan antarmolekul membentuk gumpalan tak larut padat '
                 '(koagulasi).',
      'reaksi': 'Enzim (konformasi normal/native) —(Δ, pH ekstrem)→ Enzim terdenaturasi → Flokulasi / Koagulasi',
      'alat': ['Tabung reaksi', 'Gelas kimia (beaker 600 mL)', 'Hotplate / pemanas', 'Kertas saring', 'Corong gelas'],
      'bahan': ['Enzim laktase',
                'Enzim α-amilase',
                'Larutan HCl 0,1%',
                'Larutan buffer pH 4,7',
                'Larutan NaOH 0,1 N',
                'Akuades'],
      'langkah': ['Tiga buah tabung reaksi A, B, dan C masing-masing diisi dengan 3 mL enzim laktase, kemudian '
                  'ditambahkan 1 mL HCl 0,1% pada tabung A, 1 mL larutan buffer pH 4,7 pada tabung B, dan 1 mL NaOH '
                  '0,1 N pada tabung C.',
                  'Ketiga tabung reaksi diletakkan di dalam gelas beker 600 mL berisi air, kemudian suhu dinaikkan '
                  'secara perlahan hingga air mendidih selama 5 menit; perubahan pada masing-masing tabung serta '
                  'suhunya dicatat.',
                  'Ketiga tabung diangkat dan didinginkan, lalu pada tabung A dan tabung C ditambahkan 10 mL larutan '
                  'buffer pH 4,7 dan perubahan yang terjadi dicatat.',
                  'Cairan pada masing-masing tabung disaring dan endapan pada kertas saring dibilas dengan akuades; '
                  'presipitasi pada tabung A dan C menunjukkan enzim terdenaturasi, sedangkan presipitasi pada tabung '
                  'B menunjukkan enzim terkoagulasi.',
                  'Perlakuan yang sama dilakukan terhadap enzim α-amilase.'],
      'catatan': '',
      'pengamatan': [{'Sampel': 'Laktase',
                      'Pemanasan — A (HCl 0,1%)': '',
                      'Pemanasan — B (Buffer pH 4,7)': '',
                      'Pemanasan — C (NaOH 0,1 N)': '',
                      'Buffer pH 4,7 — A': '',
                      'Buffer pH 4,7 — C': ''},
                     {'Sampel': 'α-Amilase',
                      'Pemanasan — A (HCl 0,1%)': '',
                      'Pemanasan — B (Buffer pH 4,7)': '',
                      'Pemanasan — C (NaOH 0,1 N)': '',
                      'Buffer pH 4,7 — A': '',
                      'Buffer pH 4,7 — C': ''}]},
 25: {'judul': 'Uji Warna Liebermann-Burchard (Senyawa Steroid)',
      'tujuan': 'Mendeteksi keberadaan senyawa steroid pada sari kedelai dan susu sapi. (Catatan: tujuan/prinsip '
                'laprak tidak tercantum pada laprak contoh; mengacu pada diktat dan data existing.)',
      'prinsip': 'Ekstrak etanol sampel diekstraksi dengan n-heksana untuk menarik senyawa nonpolar (steroid); '
                 'penambahan pereaksi Liebermann-Burchard pada lapisan n-heksana menghasilkan warna biru kehijauan '
                 'apabila positif steroid.',
      'reaksi': '',
      'alat': ['Tabung reaksi', 'Pipet tetes'],
      'bahan': ['Sari kedelai (soymilk)',
                'Susu sapi',
                'Etanol',
                'n-Heksana',
                'Pereaksi Liebermann-Burchard (anhidrida asetat – H2SO4 pekat)'],
      'langkah': ['Sebanyak 2 mL ekstrak etanol sampel ditambahkan 2 mL n-heksana, lalu campuran dikocok.',
                  'Pereaksi Liebermann-Burchard ditambahkan ke dalam lapisan n-heksana; perubahan warna menjadi biru '
                  'kehijauan diamati sebagai indikasi adanya steroid.'],
      'catatan': 'n-Heksana mudah terbakar dan pereaksi Liebermann-Burchard korosif: kerjakan di lemari asam jauh dari '
                 'api.',
      'pengamatan': [{'Sampel': 'Susu sapi', 'Etanol': '', 'n-Heksana': '', 'LB': ''},
                     {'Sampel': 'Sari kedelai', 'Etanol': '', 'n-Heksana': '', 'LB': ''}]},
 26: {'judul': 'Uji Fitoestrogen (Senyawa Flavonoid)',
      'tujuan': 'Mendeteksi keberadaan senyawa flavonoid (fitoestrogen) pada sari kedelai dan susu sapi. (Catatan: '
                'tujuan/prinsip laprak tidak tercantum pada laprak contoh; mengacu pada diktat dan data existing.)',
      'prinsip': 'Reaksi reduksi senyawa flavonoid dalam ekstrak etanol oleh serbuk magnesium (Mg) dan HCl 2 N '
                 'memberikan perubahan warna larutan menjadi jingga sebagai hasil positif.',
      'reaksi': '',
      'alat': ['Tabung reaksi', 'Pipet tetes'],
      'bahan': ['Sari kedelai (soymilk)', 'Susu sapi', 'Etanol', 'HCl 2 N', 'Serbuk Mg'],
      'langkah': ['Sebanyak 2 mL ekstrak etanol sampel ditambahkan sedikit serbuk magnesium (Mg) dan 2 mL larutan HCl '
                  '2 N.',
                  'Campuran dikocok dan perubahan warna diamati; hasil positif ditunjukkan oleh perubahan warna '
                  'larutan menjadi jingga.'],
      'catatan': 'Reaksi Mg dengan HCl menghasilkan gas H2 yang mudah terbakar: jauhkan dari api terbuka.',
      'pengamatan': [{'Sampel': 'Susu sapi', 'Etanol': '', 'HCl + Serbuk Mg': ''},
                     {'Sampel': 'Sari kedelai', 'Etanol': '', 'HCl + Serbuk Mg': ''}]},
 27: {'judul': 'Uji Identifikasi Fitoestrogen (Senyawa Isoflavon) dengan KCKT',
      'tujuan': 'Mengidentifikasi senyawa isoflavon (daidzein, genistein, glisitein, dan faktor-2) dengan KCKT. '
                '(Catatan: tujuan/prinsip laprak tidak tercantum pada laprak contoh; mengacu pada diktat dan data '
                'existing.)',
      'prinsip': 'Pemisahan dan identifikasi senyawa isoflavon hasil maserasi etanol 70% menggunakan KCKT fase '
                 'terbalik (kolom nonpolar Lichrosper 100 RP-18) dengan fase gerak metanol : asam asetat 0,02 (57,5% : '
                 '42,5%) dan deteksi UV 265 nm.',
      'reaksi': '',
      'alat': ['Tabung reaksi', 'Pipet tetes', 'KCKT (HPLC)', 'Rotary evaporator', 'Oven', 'Sentrifus', 'Alat injeksi'],
      'bahan': ['Sari kedelai (soymilk) / sampel bubuk',
                'Susu sapi',
                'Etanol (70%)',
                'Metanol',
                'Asam asetat',
                'Standar isoflavon daidzein, genistein, glisitein, dan faktor-2'],
      'langkah': ['[Kondisi KCKT] Instrumen KCKT dikondisikan menggunakan kolom Lichrosper (R) 100 RP-18 (nonpolar) '
                  'sepanjang 10 cm, fase gerak metanol : asam asetat 0,02 (57,5% : 42,5%), volume injeksi 20 µL, '
                  'detektor sinar UV pada panjang gelombang 265 nm, dan suhu oven pada suhu kamar.',
                  '[Ekstraksi] Sebanyak 100 g sampel bubuk dimaserasi dalam 250 mL etanol 70% selama 24 jam, kemudian '
                  'disaring dan filtratnya ditampung.',
                  'Residu pertama ditambahkan 100 mL etanol 70%, dimaserasi kembali selama 24 jam, disaring, dan '
                  'filtratnya ditampung; residu kedua ditambahkan 100 mL etanol 70% dengan perlakuan yang sama.',
                  'Filtrat hasil maserasi dipekatkan menggunakan rotary evaporator hingga diperoleh ekstrak kental, '
                  'kemudian dikeringkan di dalam oven selama 30 menit pada suhu 50°C hingga diperoleh isolat.',
                  '[Identifikasi KCKT] Sebanyak 1 mg isolat isoflavon dilarutkan dalam 10 mL etanol, disentrifugasi, '
                  'diambil sebanyak 20 µL menggunakan alat injeksi, lalu diinjeksikan ke dalam KCKT setelah '
                  'pengkondisian selesai.'],
      'catatan': '',
      'pengamatan': [{'Sampel': 'Susu sapi', 'Ekstraksi': '', 'KCKT (Kromatogram)': ''},
                     {'Sampel': 'Sari kedelai', 'Ekstraksi': '', 'KCKT (Kromatogram)': ''}]},
 28: {'judul': 'Uji Deteksi Hormon dengan ELISA Kit',
      'tujuan': 'Mendeteksi hormon insulin dan kortisol pada sampel serum menggunakan ELISA Kit. (Catatan: tujuan '
                'laprak tidak tercantum pada laprak contoh; mengacu pada diktat dan data existing.)',
      'prinsip': 'Prinsip Enzyme-Linked Immunosorbent Assay (ELISA) didasarkan pada perubahan warna substrat pereaksi '
                 'akibat hidrolisis enzimatik antara konjugat antibodi–enzim yang berikatan spesifik dengan '
                 'antigen/hormon target pada microwell plate, lalu reaksi dihentikan dengan Stop Solution dan '
                 'absorbansinya diamati pada 450 nm.',
      'reaksi': '',
      'alat': ['Tabung reaksi',
               'Pipet tetes',
               'Human INS (Insulin) ELISA Kit',
               'Cortisol ELISA Kit',
               'Pipet channel / autowasher',
               'Microplate reader (450 nm)'],
      'bahan': ['Serum',
                'Reference Standard',
                'Wash Solution / Wash Buffer',
                'Detection Antibody',
                'Larutan Streptavidin',
                'One-Step Substrate Reagent',
                'Stop Solution'],
      'langkah': ['Seluruh sampel dan standar disiapkan pada suhu ruang (18–25°C).',
                  'Masing-masing 100 µL sampel dan standar ditambahkan ke dalam lubang/sumur, kemudian plate ditutup '
                  'dan diinkubasi selama 2,5 jam pada suhu ruang atau semalaman pada suhu 4°C sambil digoyang '
                  'perlahan.',
                  'Larutan dibuang dan sumur dicuci menggunakan Wash Solution sebanyak 4 kali dengan mengisi 300 µL '
                  'Wash Buffer pada setiap sumur memakai pipet channel atau autowasher; sisa Wash Buffer pada '
                  'pencucian terakhir didekantasi, lalu plate dibalik dan dikeringkan di atas kertas bersih.',
                  'Sebanyak 100 µL Detection Antibody ditambahkan ke dalam setiap sumur, ditutup, dan diinkubasi '
                  'selama 1 jam pada suhu ruang sambil digoyang perlahan, kemudian larutan dibuang dan prosedur '
                  'pencucian diulangi.',
                  'Sebanyak 100 µL larutan Streptavidin ditambahkan ke masing-masing sumur, ditutup, dan diinkubasi '
                  'selama 45 menit pada suhu ruang sambil digoyang perlahan, kemudian larutan dibuang dan tahap '
                  'pencucian diulangi.',
                  'Sebanyak 100 µL One-Step Substrate Reagent ditambahkan ke masing-masing sumur, ditutup, dan '
                  'diinkubasi selama 30 menit pada suhu ruang dalam kondisi gelap sambil digoyang perlahan.',
                  'Sebanyak 50 µL Stop Solution ditambahkan ke masing-masing sumur, kemudian absorbansi diamati pada '
                  'panjang gelombang 450 nm.'],
      'catatan': 'Sampel serum berpotensi infeksius (terapkan biosafety/sarung tangan). Ikuti juga petunjuk kit yang '
                 'digunakan.',
      'pengamatan': [{'Sampel / Standar': 'Standar 1', 'Absorbansi (450 nm)': '', 'Konsentrasi': '', 'Keterangan': ''},
                     {'Sampel / Standar': 'Standar 2', 'Absorbansi (450 nm)': '', 'Konsentrasi': '', 'Keterangan': ''},
                     {'Sampel / Standar': 'Standar 3', 'Absorbansi (450 nm)': '', 'Konsentrasi': '', 'Keterangan': ''},
                     {'Sampel / Standar': 'Serum (Human INS / Insulin)',
                      'Absorbansi (450 nm)': '',
                      'Konsentrasi': '',
                      'Keterangan': ''},
                     {'Sampel / Standar': 'Serum (Cortisol)',
                      'Absorbansi (450 nm)': '',
                      'Konsentrasi': '',
                      'Keterangan': ''}]},
 29: {'judul': 'Uji Kualitatif Vitamin A, B1, B2, B6, C, D, dan E',
      'tujuan': 'Untuk mengetahui ada tidaknya vitamin A, B1, B2, B6, C, D, dan E.',
      'prinsip': 'Setiap jenis vitamin menunjukkan reaksi khas yang dapat diamati secara kualitatif melalui perubahan '
                 'warna atau endapan: Vitamin A membentuk kompleks biru tua → merah coklat dengan pereaksi Carr-Price '
                 '(SbCl3); Vitamin B1 (tiamin) membentuk endapan kuning dengan Pb(II) asetat dalam basa (NaOH); '
                 'Vitamin B2 (riboflavin) memberi warna kuning dalam etanol 95% dan warna/endapan merah dengan AgNO3; '
                 'Vitamin B6 (piridoksin) membentuk kompleks jingga dengan FeCl3; Vitamin C (asam askorbat) mereduksi '
                 'Cu²⁺ Benedict menjadi hijau/kuning saat dipanaskan dan membentuk kompleks ungu dengan FeCl3 pada pH '
                 '8 (NaHCO3); Vitamin D setelah oksidasi H2O2 bereaksi dengan kloroform dan SbCl3 membentuk kuning '
                 'jingga; Vitamin E (tokoferol) teroksidasi oleh HNO3 pekat saat pemanasan (75°C) membentuk '
                 'tokoferilkuinon berwarna merah muda.',
      'reaksi': 'Vitamin A: Retinol + SbCl3 —(CHCl3, (CH3CO)2O)→ Kompleks biru tua → merah coklat\n'
                'Vitamin B1: Tiamin + Pb(II) asetat —(NaOH 6 N)→ Endapan kuning\n'
                'Vitamin B2: Riboflavin + Etanol 95% → Kuning | Riboflavin + AgNO3 → Kompleks merah\n'
                'Vitamin B6: Piridoksin + FeCl3 → Kompleks Fe³⁺–piridoksin (jingga/orange) + HCl\n'
                'Vitamin C: Asam askorbat + Benedict (Cu²⁺) —(Δ)→ Hijau/kuning | Asam askorbat + NaHCO3 (pH 8) + FeCl3 '
                '→ Kompleks ungu\n'
                'Vitamin D: Kalsiferol + H2O2 —(CHCl3, SbCl3)→ Kompleks kuning jingga\n'
                'Vitamin E: Tokoferol + HNO3 pekat —(etanol, 75°C)→ Tokoferilkuinon (merah muda)',
      'alat': ['Blender',
               'Neraca',
               'Kain penyaring',
               'Tabung reaksi',
               'Pipet tetes',
               'Sundip',
               'Lumpang porselin',
               'Penangas air'],
      'bahan': ['Daging ikan',
                'Minyak ikan',
                'Vitamin E',
                'Vitamin B1 (Tiamin)',
                'Vitamin B2 (Riboflavin)',
                'Vitamin B6 (Piridoksin)',
                'Vitamin C',
                'Kloroform',
                'Akuades',
                'Asam asetat glasial / anhidrat',
                'H2O2',
                'Kristal SbCl3',
                'Etanol 95%',
                'Asam nitrat (HNO3) pekat',
                'Pb(II) asetat 10%',
                'NaOH 6 N',
                'Larutan AgNO3',
                'Larutan FeCl3',
                'Pereaksi Benedict',
                'Larutan NaHCO3'],
      'langkah': ['[29a. Vitamin A] Daging ikan yang telah diblender halus disaring, kemudian 2 mL filtrat dimasukkan '
                  'ke dalam tabung reaksi, ditambahkan 10 tetes kloroform hingga tercampur baik, lalu ditambahkan 2 '
                  'tetes asam asetat anhidrat dan sepucuk sendok kristal SbCl3; perubahan warna biru tua yang berubah '
                  'menjadi merah coklat diamati sebagai hasil positif.',
                  '[29b. Vitamin B1] Sebanyak 1 tablet vitamin B1 dihaluskan dan dilarutkan dalam 5 mL akuades, lalu '
                  'ditambahkan 1 mL larutan Pb(II) asetat 10% serta 2 mL NaOH 6 N dan dikocok; terbentuknya endapan '
                  'warna kuning diamati sebagai hasil positif.',
                  '[29c. Vitamin B2] Sebanyak 1 tablet vitamin B2 dihaluskan dan dilarutkan dalam 5 mL akuades, lalu '
                  'masing-masing 2 mL dimasukkan ke tabung reaksi 1 dan 2; tabung 1 ditambahkan 2 mL etanol 95% (hasil '
                  'positif berupa warna kuning) dan tabung 2 ditambahkan 3–5 tetes AgNO3 (hasil positif berupa warna '
                  'merah).',
                  '[29d. Vitamin B6] Sebanyak 1 tablet vitamin B6 dihaluskan dan dilarutkan dalam 5 mL akuades, lalu 2 '
                  'mL sampel dimasukkan ke dalam tabung reaksi dan ditambahkan 3–5 tetes larutan FeCl3; terbentuknya '
                  'warna orange/jingga diamati sebagai hasil positif.',
                  '[29e. Vitamin C] Sebanyak 1 tablet vitamin C dihaluskan dan dilarutkan dalam 5 mL akuades, lalu '
                  'masing-masing 2 mL dimasukkan ke tabung reaksi 1 dan 2; tabung 1 ditambahkan 15 tetes pereaksi '
                  'Benedict kemudian dipanaskan (hasil positif berupa warna hijau/kuning), sedangkan tabung 2 '
                  'ditambahkan larutan NaHCO3 hingga pH 8 lalu 3–5 tetes FeCl3 (hasil positif berupa warna ungu).',
                  '[29f. Vitamin D] Sebanyak 2 mL minyak ikan dimasukkan ke dalam tabung reaksi, ditambahkan 3–5 tetes '
                  'H2O2 lalu dipanaskan, kemudian ditambahkan 10 tetes kloroform hingga tercampur baik dan kristal '
                  'SbCl3; terbentuknya warna kuning jingga diamati sebagai hasil positif.',
                  '[29g. Vitamin E] Sebanyak 1 tablet vitamin E dihaluskan dan dilarutkan dalam 10 mL akuades, lalu 1 '
                  'mL sampel dimasukkan ke dalam tabung reaksi, ditambahkan 1 mL etanol dan 5 tetes asam nitrat pekat, '
                  'kemudian dipanaskan selama 15 menit pada penangas air suhu 75°C; terbentuknya warna merah muda '
                  'diamati sebagai hasil positif.'],
      'catatan': 'Daftar isi dan judul Percobaan 29 di diktat menulis B5, tetapi prosedur kerja (29d) dan tabel '
                 'pengamatan menguji Vitamin B6. Tangani SbCl3, Pb(II) asetat, HNO3 pekat, dan kloroform di lemari '
                 'asam serta pisahkan limbah logam berat/halogen.',
      'pengamatan': [{'Uji': 'Vitamin A', 'Pengamatan': ''},
                     {'Uji': 'Vitamin B1', 'Pengamatan': ''},
                     {'Uji': 'Vitamin B2', 'Pengamatan': ''},
                     {'Uji': 'Vitamin B6', 'Pengamatan': ''},
                     {'Uji': 'Vitamin C', 'Pengamatan': ''},
                     {'Uji': 'Vitamin D', 'Pengamatan': ''},
                     {'Uji': 'Vitamin E', 'Pengamatan': ''}]},
 30: {'judul': 'Uji Kuantitatif Vitamin C Metode Dye (2,6-diklorofenolindofenol)',
      'tujuan': 'Untuk menentukan kadar vitamin C pada sampel secara kuantitatif.',
      'prinsip': 'Titrasi oksidasi-reduksi didasarkan pada peran asam askorbat sebagai reduktor kuat dalam suasana '
                 'asam (asam metafosfat) yang mereduksi larutan indikator 2,6-diklorofenolindofenol (DCPIP, biru dalam '
                 'suasana netral/basa dan merah jambu dalam suasana asam) menjadi bentuk tidak berwarna, sedangkan '
                 'asam askorbat teroksidasi menjadi asam dehidroaskorbat. Titik akhir titrasi dicapai saat seluruh '
                 'asam askorbat habis bereaksi sehingga kelebihan satu tetes dye memberi warna merah jambu yang tetap '
                 'selama 10 detik.',
      'reaksi': 'Asam askorbat (C6H8O6) + DCPIP (teroksidasi) ⇌ Asam dehidroaskorbat (C6H6O6) + DCPIP-H2 (tereduksi, '
                'tidak berwarna)',
      'alat': ['Mortar dan alu',
               'Labu takar 100 mL',
               'Gelas ukur 10 mL',
               'Pipet volum 10 mL (dan 5 mL)',
               'Buret mikro amber',
               'Timbangan analitik'],
      'bahan': ['Tablet vitamin C (Vit C / Vitacimin / Ester C)',
                'Asam metafosfat 20% (b/v) / LP',
                'Air suling',
                'Larutan dye (2,6-diklorofenolindofenol P)',
                'Asam askorbat P (standar)'],
      'langkah': ['[Pembuatan Larutan Dye] Sebanyak 50 mg 2,6-diklorofenolindofenol P dilarutkan dalam 100 mL air, '
                  'kemudian disaring; larutan dye digunakan dalam waktu maksimal 3 hari setelah pembuatan dan '
                  'dibakukan sebelum digunakan.',
                  '[Standardisasi Larutan Dye] Sebanyak 20 mg asam askorbat P dilarutkan dalam 10 mL asam metafosfat '
                  'LP dan diencerkan dengan air hingga 100 mL, kemudian 5 mL larutan dipipet dan segera dititrasi '
                  'menggunakan larutan dye hingga terbentuk warna merah jambu yang tetap selama 10 detik (< 2 menit), '
                  'serta dilakukan penetapan blanko.',
                  '[Preparasi Sampel] Sebanyak 10 tablet contoh (Vit C) / 1 tablet Vitacimin / 1 tablet Ester C '
                  'ditimbang dengan teliti lalu diserbukkan.',
                  'Sebanyak 50 mg contoh ditimbang dengan teliti, dimasukkan ke dalam labu takar 100 mL, dilarutkan '
                  'dengan 10 mL larutan asam metafosfat 20% (b/v), dan diencerkan hingga 100 mL menggunakan air '
                  'suling.',
                  '[Titrasi Sampel] Sebanyak 10 mL larutan sampel dipipet dan segera dititrasi dengan larutan dye '
                  'hingga berwarna merah jambu yang tetap selama 10 detik (waktu pengerjaan titrasi tidak melebihi 2 '
                  'menit), disertai penetapan blanko.',
                  '[Perhitungan] Kadar asam askorbat dihitung dengan persamaan fp = vol labu takar / vol dipipet; a = '
                  'mg askorbat standar / (fp standar × (Vs − Vb)); A = ((Vc − Vb) × a × fp × Wr) / Wc; serta % kadar '
                  'terhadap etiket = (A / B) × 100%.'],
      'catatan': 'Pengerjaan titrasi tidak boleh lebih dari 2 menit untuk meminimalkan oksidasi vitamin C oleh udara. '
                 'Gunakan menu Calculate → Vitamin C untuk perhitungan otomatis.',
      'pengamatan': [{'Parameter': 'Bobot 2,6-diklorofenolindofenol (g)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Bobot asam askorbat standar (mg)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Volume blanko titrasi standardisasi dye (mL)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Volume titrasi standardisasi dye, Vs (mL)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Bobot rata-rata tablet, Wr (mg)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Bobot contoh vitamin C ditimbang, Wc (mg)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Volume blanko sampel, Vb (mL)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Volume titrasi dye sampel, Vc (mL)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Berat setara dye terhadap asam askorbat, a (mg/mL)', 'Hasil Pengamatan': ''},
                     {'Parameter': 'Kadar asam askorbat per tablet, A (mg)', 'Hasil Pengamatan': ''},
                     {'Parameter': '% Kadar terhadap etiket (%)', 'Hasil Pengamatan': ''}]}}

# nama: (GHS, bahaya, penanganan)
BAHAN = {
    "HgO": ("GHS06, GHS08, GHS09", "Fatal bila tertelan, terhirup, atau kena kulit", "Lemari asam, limbah merkuri"),
    "Akrilamida": ("GHS06, GHS08", "Neurotoksik, dapat menyebabkan kanker", "Sarung tangan"),
    "β-Merkaptoetanol": ("GHS05, GHS06, GHS09", "Toksik, bau menyengat", "Lemari asam"),
    "Natrium monokloroasetat": ("GHS06, GHS09", "Toksik bila tertelan", "Sarung tangan"),
    "NaOCl": ("GHS05, GHS09", "Korosif", "Jangan campur asam"),
    "Butanol / Isopropanol": ("GHS02, GHS07", "Mudah terbakar, iritasi", "Tanpa api terbuka"),
    "Petroleum eter": ("GHS02, GHS08, GHS09", "Sangat mudah terbakar", "Lemari asam"),
    "HCl": ("GHS05, GHS07", "Korosif", "Lemari asam"),
    "H2SO4 pekat": ("GHS05", "Korosif, luka bakar berat", "Tuang asam ke air, lemari asam"),
    "NaOH / KOH": ("GHS05", "Korosif pada kulit dan mata", "Kacamata dan sarung tangan"),
    "HNO3 pekat": ("GHS03, GHS05", "Oksidator, korosif", "Jauhkan dari bahan organik"),
    "Kloroform": ("GHS06, GHS08", "Toksik, diduga karsinogen", "Lemari asam, limbah halogen"),
    "Dietil eter": ("GHS02, GHS07", "Sangat mudah terbakar, bisa membentuk peroksida", "Tanpa api terbuka"),
    "Metanol": ("GHS02, GHS06, GHS08", "Toksik, mudah terbakar", "Lemari asam"),
    "Etanol": ("GHS02, GHS07", "Mudah terbakar", "Jauhkan dari api"),
    "Aseton": ("GHS02, GHS07", "Mudah terbakar, iritasi mata", "Ventilasi baik"),
    "Asam asetat glasial": ("GHS02, GHS05", "Korosif, mudah terbakar", "Lemari asam"),
    "Asetat anhidrida": ("GHS02, GHS05, GHS06", "Korosif, toksik bila terhirup", "Lemari asam"),
    "SbCl3": ("GHS05, GHS09", "Korosif, berbahaya bagi perairan", "Hindari air, limbah logam"),
    "Timbal asetat": ("GHS08, GHS09", "Toksik reproduksi, merusak organ", "Limbah logam berat"),
    "AgNO3": ("GHS03, GHS05, GHS09", "Korosif, oksidator", "Botol gelap"),
}

# Tes Formatif statis per bab: (pertanyaan, pilihan, bab) — tanpa kunci & tanpa pembahasan
KUIS = [('Pelarut manakah yang paling baik melarutkan sebagian besar sampel lipid seperti minyak kelapa, mentega, dan '
  'margarin?',
  ['Air panas', 'Kloroform dan eter', 'Larutan NaOH encer', 'Larutan H2SO4 encer'],
  'I. Lipid'),
 ('Pada Uji Kobalt Asetat, ciri hasil positif untuk lipid yang mengandung asam lemak tak jenuh adalah...',
  ['Lapisan atas jernih dan terbentuk endapan pada lapisan bawah',
   'Lapisan atas berwarna biru kehijauan dan lapisan bawah tidak berwarna',
   'Timbul bau menyengat khas akrolein',
   'Terbentuk warna ungu pekat'],
  'I. Lipid'),
 ('Uji Akrolein dengan pereaksi KHSO4 dan pemanasan digunakan untuk mendeteksi keberadaan...',
  ['Gliserol', 'Kolesterol', 'Protein', 'Peroksida'],
  'I. Lipid'),
 ('Pada Uji Liebermann-Burchard untuk kolesterol, perubahan warna yang menunjukkan hasil positif adalah...',
  ['Merah bata', 'Kuning jingga', 'Hijau atau hijau kebiruan', 'Merah muda'],
  'I. Lipid'),
 ('Metode titrasi yang digunakan dalam penetapan bilangan peroksida minyak pada Percobaan 8 adalah...',
  ['Titrasi asam-basa dengan KOH 0,1 N',
   'Titrasi iodometri dengan Na2S2O3 0,1 N',
   'Titrasi kompleksometri dengan EDTA',
   'Titrasi argentometri dengan AgNO3'],
  'I. Lipid'),
 ('Komponen pati yang memiliki struktur rantai lurus dengan ikatan glikosidik α-1,4 dan membentuk struktur heliks '
  'adalah...',
  ['Amilosa', 'Amilopektin', 'Selulosa', 'Glikogen'],
  'II. Polisakarida'),
 ('Pada Percobaan 9 (Isolasi Pati dalam Kacang Hijau), fungsi pencucian pati dengan NaOH 0,1 M hingga pH 9,0 adalah...',
  ['Pemutihan pati', 'Deproteinasi (menghilangkan protein)', 'Membentuk kompleks butanol', 'Hidrolisis selulosa'],
  'II. Polisakarida'),
 ('Senyawa yang ditambahkan sebagai agen pengompleks untuk memisahkan amilosa dari amilopektin pada Percobaan 10 '
  'adalah...',
  ['Aseton', 'Butanol', 'Natrium hipoklorit', 'Isopropanol'],
  'II. Polisakarida'),
 ('Pelarut pencuci terakhir yang digunakan setelah akuades panas dan H2SO4 0,3 N pada penetapan kadar serat kasar '
  '(Percobaan 11) adalah...',
  ['Aseton', 'Benzena', 'Metanol', 'Kloroform'],
  'II. Polisakarida'),
 ('Pada sintesis karboksimetil selulosa (Percobaan 13), pereaksi yang berfungsi sebagai agen karboksimetilasi setelah '
  'alkalisasi dengan NaOH adalah...',
  ['Natrium hipoklorit (NaOCl)', 'Asam asetat glasial', 'Natrium monokloroasetat', 'Etanol 96%'],
  'II. Polisakarida'),
 ('Pada ekstraksi kasein dari susu (Percobaan 14), penambahan asam asetat glasial dilakukan hingga mencapai pH titik '
  'isoelektrik kasein, yaitu sekitar...',
  ['2,0', '4,6', '7,0', '9,0'],
  'III. Asam Amino dan Protein'),
 ('Hasil positif pada Uji Biuret yang menandakan adanya ikatan peptida pada protein ditunjukkan oleh perubahan warna '
  'menjadi...',
  ['Hijau', 'Ungu / biru keunguan', 'Merah bata', 'Kuning jingga'],
  'III. Asam Amino dan Protein'),
 ('Berbeda dengan Uji Biuret, Uji Ninhidrin mendeteksi secara spesifik keberadaan...',
  ['Ikatan disulfida', 'Gugus amino bebas (–NH2)', 'Ion fosfat', 'Gugus ester lemak'],
  'III. Asam Amino dan Protein'),
 ('Urutan tiga tahapan utama pada penetapan kadar protein metode Mikro Kjeldahl (Percobaan 17) adalah...',
  ['Ekstraksi, filtrasi, dan gravimetri',
   'Destruksi, destilasi, dan titrasi',
   'Hidrolisis, elektroforesis, dan pewarnaan',
   'Denaturasi, flokulasi, dan koagulasi'],
  'III. Asam Amino dan Protein'),
 ('Pernyataan yang benar mengenai perbedaan denaturasi dan koagulasi protein berdasarkan diktat adalah...',
  ['Denaturasi memutus ikatan peptida primer, sedangkan koagulasi tidak',
   'Denaturasi mengubah konformasi tri-matra tanpa memutus ikatan peptida, sedangkan koagulasi membentuk gumpalan '
   'besar akibat pemanasan endapan flokulasi',
   'Endapan koagulasi selalu larut kembali pada suhu kamar',
   'Denaturasi hanya terjadi pada pH netral'],
  'III. Asam Amino dan Protein'),
 ('Bagian protein dari suatu holoenzim disebut...',
  ['Kofaktor', 'Koenzim', 'Apoenzim', 'Gugus prostetik'],
  'IV. Enzim'),
 ('Berdasarkan klasifikasi internasional IUBMB, enzim laktase dan α-amilase yang memutus ikatan glikosidik dengan '
  'bantuan air termasuk kelas...',
  ['Oxidoreductase', 'Transferase', 'Hydrolase', 'Ligase'],
  'IV. Enzim'),
 ('Produk monosakarida yang dihasilkan dari hidrolisis laktosa oleh enzim laktase (Percobaan 22) adalah...',
  ['Glukosa dan galaktosa', 'Glukosa dan fruktosa', 'Maltosa dan sukrosa', 'Galaktosa dan fruktosa'],
  'IV. Enzim'),
 ('Fungsi penambahan Ca(OH)2 pada reaksi hidrolisis pati oleh enzim α-amilase pada suhu 95°C (Percobaan 23) adalah...',
  ['Sebagai substrat pengganti pati',
   'Menyediakan ion Ca²⁺ sebagai kofaktor stabilisator termal',
   'Sebagai indikator warna',
   'Menurunkan pH hingga sangat asam'],
  'IV. Enzim'),
 ('Pemanasan enzim di atas suhu optimum menyebabkan aktivitas katalitiknya hilang karena...',
  ['Substrat terurai secara spontan tanpa enzim',
   'Kenaikan energi vibrasi merusak ikatan lemah sehingga struktur tiga dimensi enzim terdenaturasi',
   'Bobot molekul enzim bertambah dua kali lipat',
   'Enzim berubah menjadi koenzim'],
  'IV. Enzim'),
 ('Perbedaan utama mekanisme kerja hormon peptida (nonsteroid) dan hormon steroid terletak pada lokasi reseptornya, '
  'yaitu...',
  ['Hormon peptida berikatan di membran sel dan memicu cAMP, sedangkan hormon steroid berikatan dengan reseptor di '
   'dalam sel',
   'Hormon steroid tidak dapat melewati membran plasma',
   'Hormon peptida selalu memiliki waktu paruh lebih panjang daripada steroid',
   'Keduanya bekerja langsung pada DNA tanpa reseptor'],
  'V. Hormon'),
 ('Pada Percobaan 25 (Uji Warna Liebermann-Burchard untuk senyawa steroid), hasil positif pada lapisan n-heksana '
  'ditunjukkan oleh warna...',
  ['Jingga', 'Biru kehijauan', 'Merah muda', 'Ungu'],
  'V. Hormon'),
 ('Pada Percobaan 26 (Uji Fitoestrogen / Flavonoid), penambahan serbuk Mg dan HCl 2 N pada ekstrak etanol memberikan '
  'hasil positif berupa warna...',
  ['Biru tua', 'Hijau', 'Jingga', 'Putih keruh'],
  'V. Hormon'),
 ('Dua senyawa isoflavon paling utama pada legum (seperti kedelai) yang diidentifikasi dengan KCKT pada Percobaan 27 '
  'adalah...',
  ['Insulin dan glukagon', 'Genistein dan daidzein', 'Adrenalin dan tiroksin', 'Kortisol dan aldosteron'],
  'V. Hormon'),
 ('Pada Percobaan 28 (Uji Deteksi Hormon dengan ELISA Kit), pembacaan absorbansi setelah penambahan Stop Solution '
  'dilakukan pada panjang gelombang...',
  ['265 nm', '450 nm', '550 nm', '620 nm'],
  'V. Hormon'),
 ('Kelompok vitamin yang tergolong vitamin larut dalam lemak menurut diktat adalah...',
  ['Vitamin B1, B2, B6, dan C',
   'Vitamin A, D, E, dan K',
   'Vitamin A, B12, C, dan H',
   'Vitamin C, niasin, asam folat, dan biotin'],
  'Vitamin'),
 ('Pada Uji Kualitatif Vitamin A (Percobaan 29a) dengan kloroform, asam asetat anhidrat, dan kristal SbCl3, hasil '
  'positif ditandai oleh warna...',
  ['Endapan kuning', 'Biru tua yang berubah menjadi merah coklat', 'Merah muda', 'Ungu'],
  'Vitamin'),
 ('Hasil positif pada Uji Kualitatif Vitamin B1 (Tiamin) dengan Pb(II) asetat 10% dan NaOH 6 N adalah...',
  ['Warna ungu', 'Endapan warna kuning', 'Warna biru kehijauan', 'Warna merah muda'],
  'Vitamin'),
 ('Titik akhir titrasi penetapan kadar Vitamin C dengan larutan dye 2,6-diklorofenolindofenol (Percobaan 30) ditandai '
  'oleh warna...',
  ['Biru tua yang menghilang', 'Merah jambu yang tetap selama 10 detik', 'Kuning jingga permanen', 'Ungu kecokelatan'],
  'Vitamin'),
 ('Mengapa pada Percobaan 30 digunakan larutan asam metafosfat dan titrasi dibatasi tidak lebih dari 2 menit?',
  ['Untuk membuat suasana basa kuat agar dye cepat terurai',
   'Untuk menjaga suasana asam dan mencegah oksidasi asam askorbat oleh oksigen udara',
   'Agar tablet vitamin C mengendap sempurna di dasar labu',
   'Untuk mempercepat penguapan larutan dye'],
  'Vitamin')]

# Bank Soal statis pilihan ganda per bab / percobaan — tanpa kunci & tanpa pembahasan
BANK_SOAL = [{'id': 'BS-01',
  'bab': 'I. Lipid',
  'percobaan': 1,
  'paket': 'Kuis I (Bab I–II)',
  'pertanyaan': 'Mengapa sampel lipid seperti minyak kelapa, mentega, dan margarin dapat larut dalam kloroform dan '
                'eter tetapi tidak larut dalam air panas?',
  'pilihan': ['Lipid dan air sama-sama bersifat polar sehingga saling tolak-menolak',
              'Lipid bersifat nonpolar sehingga larut dalam pelarut nonpolar (like dissolves like)',
              'Kloroform dan eter memiliki titik didih lebih tinggi daripada air panas',
              'Lipid hanya larut jika bereaksi dengan asam sulfat encer terlebih dahulu']},
 {'id': 'BS-02',
  'bab': 'I. Lipid',
  'percobaan': 1,
  'paket': 'Latihan Bab',
  'pertanyaan': 'Pada Uji Kelarutan Lipid, sampel gliserol menunjukkan perilaku berbeda dari trigliserida karena '
                'gliserol larut dalam air dan etanol. Penyebab utamanya adalah...',
  'pilihan': ['Gliserol memiliki tiga gugus hidroksil (–OH) polar yang membentuk ikatan hidrogen dengan pelarut polar',
              'Gliserol memiliki rantai hidrokarbon sangat panjang dan nonpolar',
              'Gliserol terhidrolisis menjadi asam lemak bebas saat dicampur etanol',
              'Berat jenis gliserol lebih rendah daripada dietil eter']},
 {'id': 'BS-03',
  'bab': 'I. Lipid',
  'percobaan': 2,
  'paket': 'Kuis I (Bab I–II)',
  'pertanyaan': 'Bagaimana cara membedakan asam lemak jenuh dan asam lemak tak jenuh menggunakan Uji Kobalt Asetat '
                '(Percobaan 2)?',
  'pilihan': ['Asam lemak jenuh membentuk lapisan atas biru kehijauan; tak jenuh membentuk lapisan atas jernih dan '
              'endapan di bawah',
              'Asam lemak jenuh membentuk lapisan atas jernih dan endapan pada lapisan bawah; asam lemak tak jenuh '
              'membentuk lapisan atas biru kehijauan dan lapisan bawah tidak berwarna',
              'Asam lemak jenuh menghasilkan bau menyengat saat dipanaskan; tak jenuh tidak berbau',
              'Asam lemak jenuh berubah menjadi ungu; tak jenuh berubah menjadi merah bata']},
 {'id': 'BS-04',
  'bab': 'I. Lipid',
  'percobaan': 2,
  'paket': 'Kuis I (Bab I–II)',
  'pertanyaan': 'Pada reaksi Uji Kobalt Asetat terhadap trigliserida minyak dalam suasana basa, produk anorganik yang '
                'terbentuk dari pereaksi Co(CH3COO)2 adalah...',
  'pilihan': ['Co(OH)2 dan 2 CH3COO⁻', 'CoSO4 dan H2O', 'CoCl2 dan CH3COOH', 'Co2O3 dan CO2']},
 {'id': 'BS-05',
  'bab': 'I. Lipid',
  'percobaan': 3,
  'paket': 'Kuis I (Bab I–II)',
  'pertanyaan': 'Pada Uji Akrolein, reaksi dehidrasi gliserol menggunakan pereaksi KHSO4 disertai pemanasan '
                'menghasilkan akrolein dengan persamaan reaksi yang benar yaitu...',
  'pilihan': ['CH2OH–CHOH–CH2OH —(KHSO4, Δ)→ CH2=CH–CHO + 2 H2O',
              'CH2OH–CHOH–CH2OH + 3 NaOH → 3 RCOONa + H2O',
              'R–COOH + KOH → R–COOK + H2O',
              'C6H12O6 —(KHSO4, Δ)→ 2 C2H5OH + 2 CO2']},
 {'id': 'BS-06',
  'bab': 'I. Lipid',
  'percobaan': 4,
  'paket': 'Kuis I (Bab I–II)',
  'pertanyaan': 'Pada Ekstraksi Kolesterol dari Merah Telur menggunakan pelarut metanol–kloroform (2:1) dan KCl 1%, '
                'mengapa kolesterol terekstraksi pada fase kloroform dan bukan metanol?',
  'pilihan': ['Metanol memiliki massa jenis lebih besar sehingga mengendapkan kolesterol',
              'Kolesterol bersifat nonpolar sehingga lebih mudah larut secara selektif dalam kloroform (pelarut '
              'nonpolar) pada lapisan bawah corong pisah',
              'Kloroform bereaksi membentuk garam polar dengan kolesterol',
              'Larutan KCl 1% mengoksidasi kolesterol di lapisan metanol']},
 {'id': 'BS-07',
  'bab': 'I. Lipid',
  'percobaan': 5,
  'paket': 'Kuis I (Bab I–II)',
  'pertanyaan': 'Hasil positif identifikasi kolesterol menggunakan Uji Salkowski (1 mL ekstrak kloroform + 1 mL H2SO4 '
                'pekat) ditunjukkan oleh...',
  'pilihan': ['Lapisan atas (kloroform) berwarna merah dan lapisan asam sulfat berwarna kuning dengan fluoresensi '
              'hijau/keemasan',
              'Kedua lapisan menjadi jernih tak berwarna tanpa batas fase',
              'Terbentuk endapan kuning terang pada dasar tabung',
              'Larutan berubah menjadi warna biru tua lalu ungu']},
 {'id': 'BS-08',
  'bab': 'I. Lipid',
  'percobaan': 6,
  'paket': 'Kuis I (Bab I–II)',
  'pertanyaan': 'Pada Uji Liebermann-Burchard untuk kolesterol, perbandingan pereaksi dan mekanisme pembentukan warna '
                'positif yang tepat adalah...',
  'pilihan': ['Etanol : HCl (2:1) membentuk endapan merah bata',
              'Asam asetat anhidrat : H2SO4 pekat (10:2) yang mengoksidasi/mendehidrasi kolesterol menjadi '
              '3,5-kolestadiena hingga berwarna hijau/hijau kebiruan',
              'NaOH : CuSO4 (10:2) yang membentuk kompleks ungu',
              'Kloroform : akuades (1:1) yang menghasilkan fluoresensi biru']},
 {'id': 'BS-09',
  'bab': 'I. Lipid',
  'percobaan': 7,
  'paket': 'Kuis I (Bab I–II)',
  'pertanyaan': 'Suatu sampel minyak sawit ditimbang 50 gram, lalu dititrasi menggunakan KOH-alkohol 0,1115 N dengan '
                'volume terpakai 5 mL. Diketahui BM asam lemak 282 g/mol dan BM KOH pada soal 50 g/mol. Berapakah '
                'Bilangan Asam sampel minyak tersebut?',
  'pilihan': ['0,5575 mg KOH/g', '3,1443 mg KOH/g', '5,5750 mg KOH/g', '0,1115 mg KOH/g']},
 {'id': 'BS-10',
  'bab': 'I. Lipid',
  'percobaan': 8,
  'paket': 'Kuis I (Bab I–II)',
  'pertanyaan': 'Pada penetapan Bilangan Peroksida (Percobaan 8), campuran minyak dalam kloroform–asam asetat glasial '
                'ditambahkan larutan KI jenuh dan didiamkan di ruang gelap selama 30 menit. Tujuan tahapan tersebut '
                'adalah...',
  'pilihan': ['Mencegah oksidasi KI oleh cahaya sementara peroksida mengoksidasi KI melepaskan I2 untuk dititrasi '
              'dengan Na2S2O3',
              'Menyabunkan trigliserida menjadi garam kalium',
              'Mengendapkan kolesterol agar tidak ikut tertitrasi',
              'Mempercepat penguapan kloroform sebelum titrasi']},
 {'id': 'BS-11',
  'bab': 'II. Polisakarida',
  'percobaan': 9,
  'paket': 'Kuis I (Bab I–II)',
  'pertanyaan': 'Pati pada tumbuhan tersusun atas dua homopolisakarida utama dengan proporsi dan struktur ikatan yang '
                'benar yaitu...',
  'pilihan': ['10–30% amilosa (rantai lurus ikatan α-1,4) dan 70–90% amilopektin (rantai lurus 1–4 dan cabang 1–6)',
              '70–90% amilosa (bercabang 1–6) dan 10–30% selulosa (β-1,4)',
              '50% glikogen dan 50% kitin',
              '10–30% selulosa dan 70–90% pektin']},
 {'id': 'BS-12',
  'bab': 'II. Polisakarida',
  'percobaan': 9,
  'paket': 'Latihan Bab',
  'pertanyaan': 'Pada Isolasi Pati dalam Kacang Hijau (Percobaan 9), mengapa pencucian dilakukan dengan NaOH 0,1 M '
                'hingga pH 9,0 lalu diakhiri dengan penetralan HCl 0,1 N?',
  'pilihan': ['Untuk menghidrolisis seluruh pati menjadi glukosa bebas',
              'Untuk melarutkan dan menghilangkan protein pengotor (deproteinasi), lalu mengembalikan pH pati menjadi '
              'netral',
              'Untuk memutihkan kulit biji kacang hijau sebelum digiling',
              'Untuk mengubah amilosa menjadi selulosa']},
 {'id': 'BS-13',
  'bab': 'II. Polisakarida',
  'percobaan': 10,
  'paket': 'Latihan Bab',
  'pertanyaan': 'Pada Percobaan 10 (Isolasi Amilosa dan Amilopektin), bagaimana peran butanol dalam memisahkan kedua '
                'fraksi pati?',
  'pilihan': ['Butanol melarutkan amilosa di supernatan dan mengendapkan amilopektin',
              'Butanol bertindak sebagai pengompleks yang membentuk endapan amilosa-kompleks setelah pendinginan, '
              'sedangkan amilopektin tetap di supernatan',
              'Butanol memutus cabang α-1,6 pada amilopektin',
              'Butanol menurunkan pH suspensi pati hingga 2,0']},
 {'id': 'BS-14',
  'bab': 'II. Polisakarida',
  'percobaan': 11,
  'paket': 'Kuis I (Bab I–II)',
  'pertanyaan': 'Apakah prinsip penentuan kadar serat kasar dalam sampel ampas kelapa pada Percobaan 11?',
  'pilihan': ['Serat mudah larut dalam asam dan basa encer sehingga dititrasi langsung',
              'Serat relatif tahan terhadap hidrolisis, sehingga komponen non-serat dihilangkan melalui perlakuan asam '
              '(H2SO4 0,3 N) dan basa (NaOH 1,5 N) lalu residu serat ditimbang secara gravimetri',
              'Serat diekstraksi dengan kloroform lalu diukur absorbansinya pada 550 nm',
              'Serat dihidrolisis sempurna menjadi glukosa lalu diuji dengan pereaksi Fehling']},
 {'id': 'BS-15',
  'bab': 'II. Polisakarida',
  'percobaan': 11,
  'paket': 'Kuis I (Bab I–II)',
  'pertanyaan': 'Persamaan yang benar untuk menghitung kadar serat kasar (%) apabila diketahui a = bobot wadah/kertas '
                'saring sebelum oven, b = bobot wadah + kertas saring + sampel setelah dioven, dan x = bobot sampel '
                'adalah...',
  'pilihan': ['Kadar serat kasar (%) = ((b − a) / x) × 100%',
              'Kadar serat kasar (%) = ((a − b) / x) × 100%',
              'Kadar serat kasar (%) = (x / (b − a)) × 100%',
              'Kadar serat kasar (%) = ((b + a) / x) × 100%']},
 {'id': 'BS-16',
  'bab': 'II. Polisakarida',
  'percobaan': 12,
  'paket': 'Latihan Bab',
  'pertanyaan': 'Pada Isolasi Selulosa Batang Pisang (Percobaan 12), peran larutan NaOH (4% dan 17,5%) serta NaOCl '
                '3,5% berturut-turut adalah...',
  'pilihan': ['Menetralkan pH dan mengeringkan serat',
              'Melarutkan komponen nonselulosa (delignifikasi/pemurnian) dan memutihkan (bleaching) residu selulosa',
              'Mengendapkan amilosa dan mengekstraksi minyak',
              'Menghidrolisis selulosa menjadi glukosa dan membentuk kompleks warna']},
 {'id': 'BS-17',
  'bab': 'II. Polisakarida',
  'percobaan': 13,
  'paket': 'Latihan Bab',
  'pertanyaan': 'Dua tahap reaksi utama pada sintesis karboksimetil selulosa (CMC) batang pisang menggunakan NaOH '
                'dalam isopropanol dan natrium monokloroasetat adalah...',
  'pilihan': ['Alkalisasi (Sel–OH + NaOH → Sel–ONa + H2O) diikuti karboksimetilasi (Sel–ONa + ClCH2COONa → '
              'Sel–O–CH2COONa + NaCl)',
              'Dehidrasi dengan KHSO4 diikuti penyabunan dengan KOH',
              'Oksidasi dengan H2O2 diikuti titrasi iodometri',
              'Destruksi dengan H2SO4 pekat diikuti destilasi uap']},
 {'id': 'BS-18',
  'bab': 'III. Asam Amino dan Protein',
  'percobaan': 14,
  'paket': 'Kuis II (Bab III–Vitamin)',
  'pertanyaan': 'Pada Ekstraksi Kasein dari Susu (Percobaan 14), penambahan asam asetat glasial tetes demi tetes '
                'hingga pH 4,6 bertujuan untuk...',
  'pilihan': ['Meningkatkan kelarutan kasein di dalam air',
              'Mencapai titik isoelektrik kasein (muatan bersih nol) sehingga gaya tolak-menolak berkurang dan kasein '
              'mengendap',
              'Menghidrolisis ikatan peptida kasein menjadi asam amino bebas',
              'Membentuk kompleks berwarna ungu dengan protein whey']},
 {'id': 'BS-19',
  'bab': 'III. Asam Amino dan Protein',
  'percobaan': 15,
  'paket': 'Kuis II (Bab III–Vitamin)',
  'pertanyaan': 'Perbedaan prinsip analisis protein menggunakan Metode Biuret dan Metode Ninhidrin yang tepat '
                'adalah...',
  'pilihan': ['Biuret mendeteksi gugus amino bebas (warna biru), sedangkan Ninhidrin mendeteksi ikatan peptida (warna '
              'ungu)',
              'Biuret didasarkan pada reaksi ion Cu²⁺ dalam suasana basa dengan ikatan peptida membentuk kompleks '
              'ungu; Ninhidrin didasarkan pada reaksi dengan gugus amino bebas (–NH2) membentuk warna biru keunguan',
              'Keduanya hanya bereaksi dengan lemak susu dan tidak bereaksi dengan asam amino',
              'Biuret membutuhkan pemanasan hingga mendidih, sedangkan Ninhidrin dilakukan pada suhu 0°C']},
 {'id': 'BS-20',
  'bab': 'III. Asam Amino dan Protein',
  'percobaan': 15,
  'paket': 'Latihan Bab',
  'pertanyaan': 'Pereaksi yang ditambahkan berturut-turut setelah suspensi kasein dalam etanol pada Uji Biuret '
                'kualitatif (Percobaan 15) adalah...',
  'pilihan': ['1 mL NaOH 40% dan 2 tetes CuSO4 0,5%',
              '1 mL HCl 2 N dan serbuk Mg',
              '1 mL H2SO4 pekat dan kloroform',
              '5 tetes ninhidrin 0,1% tanpa basa']},
 {'id': 'BS-21',
  'bab': 'III. Asam Amino dan Protein',
  'percobaan': 16,
  'paket': 'Kuis II (Bab III–Vitamin)',
  'pertanyaan': 'Pada penetapan kadar protein susu secara kuantitatif metode Biuret (Percobaan 16), pengukuran '
                'absorbansi kompleks warna ungu dilakukan pada panjang gelombang dan menggunakan standar...',
  'pilihan': ['265 nm dengan standar genistein',
              '450 nm dengan standar kortisol',
              '550 nm dengan larutan protein standar BSA (Bovine Serum Albumin)',
              '700 nm dengan standar glukosa']},
 {'id': 'BS-22',
  'bab': 'III. Asam Amino dan Protein',
  'percobaan': 17,
  'paket': 'Latihan Bab',
  'pertanyaan': 'Pada metode Mikro Kjeldahl (Percobaan 17), gas NH3 hasil destilasi ditangkap oleh larutan H3BO3 lalu '
                'dititrasi dengan HCl 0,02 N. Faktor konversi % N menjadi % protein khusus untuk susu dan produk susu '
                'menurut Tabel 1 Diktat adalah...',
  'pilihan': ['5,55', '5,70', '6,25', '6,38']},
 {'id': 'BS-23',
  'bab': 'III. Asam Amino dan Protein',
  'percobaan': 18,
  'paket': 'Latihan Bab',
  'pertanyaan': 'Berdasarkan Tabel 2 Data Asam Amino di diktat, Alanin (asam amino netral) memiliki pKa (–COOH) = 2,34 '
                'dan pKb (–NH3⁺) = 9,69. Berapakah titik isoelektrik (pI) Alanin?',
  'pilihan': ['3,675', '6,015', '7,350', '12,030']},
 {'id': 'BS-24',
  'bab': 'III. Asam Amino dan Protein',
  'percobaan': 18,
  'paket': 'Latihan Bab',
  'pertanyaan': 'Asam Aspartat memiliki pKa (–COOH) = 2,09, pKb (–NH3⁺) = 9,82, dan pKR (gugus R asam) = 3,86. '
                'Pasangan pKa yang mengapit bentuk zwitterion dan nilai pI Asam Aspartat yang benar adalah...',
  'pilihan': ['½(2,09 + 3,86) = 2,975',
              '½(2,09 + 9,82) = 5,955',
              '½(3,86 + 9,82) = 6,840',
              '½(2,09 + 3,86 + 9,82) = 7,885']},
 {'id': 'BS-25',
  'bab': 'III. Asam Amino dan Protein',
  'percobaan': 19,
  'paket': 'Latihan Bab',
  'pertanyaan': 'Pada Penentuan Titik Isoelektrik Protein menggunakan seri buffer asetat pH 3,8; 4,7; 5,0; 5,3; dan '
                '5,9 (Percobaan 19), tabung yang menunjukkan titik isoelektrik protein ditandai oleh...',
  'pilihan': ['Larutan paling jernih tanpa endapan sama sekali',
              'Pembentukan kekeruhan atau endapan paling cepat dan paling banyak',
              'Perubahan warna larutan menjadi hijau kebiruan',
              'Timbulnya gas H2 selama pengocokan']},
 {'id': 'BS-26',
  'bab': 'III. Asam Amino dan Protein',
  'percobaan': 20,
  'paket': 'Latihan Bab',
  'pertanyaan': 'Pada Percobaan 20 (Denaturasi, Flokulasi, dan Koagulasi Protein), setelah tabung A (HCl 0,1%), B '
                '(buffer pH 4,7), dan C (NaOH 0,1 N) dipanaskan 5 menit lalu A & C ditambah 10 mL buffer pH 4,7, '
                'presipitasi pada tabung B dan tabung A/C masing-masing menunjukkan...',
  'pilihan': ['Tabung B adalah protein terkoagulasi, sedangkan tabung A dan C adalah protein terdenaturasi',
              'Tabung B adalah protein native yang larut, sedangkan tabung A dan C terhidrolisis sempurna',
              'Ketiga tabung tidak mengalami perubahan struktur tiga dimensi',
              'Tabung A dan C mengalami penyabunan, sedangkan tabung B mengalami fermentasi']},
 {'id': 'BS-27',
  'bab': 'III. Asam Amino dan Protein',
  'percobaan': 21,
  'paket': 'Latihan Bab',
  'pertanyaan': 'Mengapa deterjen SDS (Sodium Dodesil Sulfat) digunakan dalam pemisahan protein metode elektroforesis '
                'gel poliakrilamida (Percobaan 21)?',
  'pilihan': ['Untuk mewarnai pita protein menjadi biru tua',
              'Untuk mendenaturasi protein dan memberikan muatan negatif seragam sehingga protein terpisah berdasarkan '
              'ukuran/bobot molekulnya',
              'Untuk menggumpalkan kasein di bagian atas gel',
              'Untuk menetralkan pH buffer menjadi 4,6']},
 {'id': 'BS-28',
  'bab': 'IV. Enzim',
  'percobaan': 22,
  'paket': 'Kuis II (Bab III–Vitamin)',
  'pertanyaan': 'Enzim aktif lengkap yang terdiri atas bagian protein (apoenzim) yang terikat dengan kofaktor dan/atau '
                'koenzim disebut...',
  'pilihan': ['Holoenzim', 'Substrat', 'Ribozim', 'Isomer']},
 {'id': 'BS-29',
  'bab': 'IV. Enzim',
  'percobaan': 22,
  'paket': 'Kuis II (Bab III–Vitamin)',
  'pertanyaan': 'Pada Hidrolisis Laktosa oleh Enzim Laktase (Percobaan 22), jenis ikatan yang diputus dan produk '
                'monosakarida yang dihasilkan adalah...',
  'pilihan': ['Ikatan α-1,6-glikosidik menghasilkan sukrosa dan maltosa',
              'Ikatan β-1,4-glikosidik menghasilkan D-glukosa dan D-galaktosa',
              'Ikatan peptida menghasilkan dua asam amino bebas',
              'Ikatan ester menghasilkan gliserol dan asam lemak']},
 {'id': 'BS-30',
  'bab': 'IV. Enzim',
  'percobaan': 23,
  'paket': 'Kuis II (Bab III–Vitamin)',
  'pertanyaan': 'Apakah prinsip hidrolisis pati secara enzimatik menggunakan enzim α-amilase pada Percobaan 23?',
  'pilihan': ['α-Amilase memutus ikatan α-1,4-glikosidik dalam molekul pati secara acak pada pH 6–6,5 dan suhu optimum '
              'menjadi molekul rantai pendek seperti dekstrin, maltosa, dan oligosakarida',
              'α-Amilase menggabungkan molekul glukosa menjadi pati dengan bantuan ATP',
              'α-Amilase mengoksidasi pati menjadi asam karboksilat dan CO2',
              'α-Amilase mengendapkan pati dalam suasana basa kuat']},
 {'id': 'BS-31',
  'bab': 'IV. Enzim',
  'percobaan': 23,
  'paket': 'Kuis II (Bab III–Vitamin)',
  'pertanyaan': 'Apakah fungsi penambahan larutan Ca(OH)2 pada reaksi hidrolisis pati oleh enzim α-amilase yang '
                'dipanaskan hingga 95°C?',
  'pilihan': ['Sebagai substrat tambahan pengganti larutan pati',
              'Menyediakan ion Ca²⁺ sebagai kofaktor stabilisator termal untuk menjaga integritas struktur tersier '
              'enzim agar tidak mudah terdenaturasi pada suhu tinggi',
              'Sebagai pereaksi warna untuk membentuk kompleks biru',
              'Untuk menghentikan reaksi hidrolisis secara permanen']},
 {'id': 'BS-32',
  'bab': 'IV. Enzim',
  'percobaan': 24,
  'paket': 'Latihan Bab',
  'pertanyaan': 'Mengapa paparan suhu di atas suhu optimum dan pH ekstrem menyebabkan aktivitas katalitik enzim '
                'hilang?',
  'pilihan': ['Mengubah ionisasi gugus rantai samping (R) dan meningkatkan energi vibrasi sehingga ikatan non-kovalen '
              'rusak dan konformasi 3D situs aktif terdenaturasi',
              'Mengubah enzim menjadi monosakarida sederhana',
              'Menurunkan energi aktivasi reaksi hingga nol',
              'Menghasilkan tambahan kofaktor logam transisi']},
 {'id': 'BS-33',
  'bab': 'IV. Enzim',
  'percobaan': 24,
  'paket': 'Latihan Bab',
  'pertanyaan': 'Model persamaan kinetika reaksi enzim Michaelis-Menten yang tercantum dalam Diktat Bab IV adalah...',
  'pilihan': ['V0 = (Vmaks [S]) / (Km + [S])',
              'V0 = (Km + [S]) / (Vmaks [S])',
              'V0 = Vmaks × Km × [S]',
              'V0 = [S] / (Km − Vmaks)']},
 {'id': 'BS-34',
  'bab': 'V. Hormon',
  'percobaan': 25,
  'paket': 'Kuis II (Bab III–Vitamin)',
  'pertanyaan': 'Manakah pernyataan yang tepat mengenai perbedaan karakteristik hormon peptida (nonsteroid) dan hormon '
                'steroid?',
  'pilihan': ['Hormon peptida berikatan dengan reseptor di membran sel menghasilkan second messenger cAMP dan berwaktu '
              'paruh pendek, sedangkan hormon steroid berdifusi masuk sel dan mengaktifkan transkripsi DNA dengan '
              'waktu paruh panjang',
              'Hormon steroid beredar bebas tanpa protein dan tidak dapat melewati membran plasma',
              'Hormon peptida berasal dari kolesterol dan bekerja langsung di dalam inti sel',
              'Keduanya bekerja melalui mekanisme yang sama di luar membran plasma']},
 {'id': 'BS-35',
  'bab': 'V. Hormon',
  'percobaan': 25,
  'paket': 'Kuis II (Bab III–Vitamin)',
  'pertanyaan': 'Bagaimana prinsip Uji Warna Liebermann-Burchard pada identifikasi senyawa steroid dalam sari kedelai '
                'dan susu sapi (Percobaan 25)?',
  'pilihan': ['Ekstrak etanol sampel diekstraksi dengan n-heksana, lalu lapisan n-heksana ditambahkan pereaksi '
              'Liebermann-Burchard (anhidrida asetat – H2SO4 pekat); perubahan warna menjadi biru kehijauan menandakan '
              'adanya steroid',
              'Sampel langsung dititrasi dengan KOH 0,1 N hingga merah muda',
              'Ekstrak etanol direaksikan dengan serbuk Mg dan HCl 2 N hingga berwarna jingga',
              'Sampel diinkubasi pada microwell plate dan dibaca pada 450 nm']},
 {'id': 'BS-36',
  'bab': 'V. Hormon',
  'percobaan': 26,
  'paket': 'Kuis II (Bab III–Vitamin)',
  'pertanyaan': 'Pada Uji Fitoestrogen / Senyawa Flavonoid (Percobaan 26), penambahan sedikit serbuk magnesium (Mg) '
                'dan 2 mL HCl 2 N pada 2 mL ekstrak etanol menghasilkan warna positif berupa...',
  'pilihan': ['Biru kehijauan', 'Jingga', 'Ungu', 'Merah muda']},
 {'id': 'BS-37',
  'bab': 'V. Hormon',
  'percobaan': 27,
  'paket': 'Latihan Bab',
  'pertanyaan': 'Pada identifikasi senyawa isoflavon (daidzein, genistein, glisitein, faktor-2) menggunakan KCKT '
                '(Percobaan 27), kolom dan panjang gelombang detektor UV yang digunakan sesuai diktat adalah...',
  'pilihan': ['Kolom Lichrosper (R) 100 RP-18 (nonpolar) dengan detektor UV 265 nm',
              'Kolom silika polar dengan detektor UV 550 nm',
              'Kolom penukar ion dengan detektor fluoresensi 450 nm',
              'Gel akrilamida 12% pada tegangan 75 V']},
 {'id': 'BS-38',
  'bab': 'V. Hormon',
  'percobaan': 28,
  'paket': 'Latihan Bab',
  'pertanyaan': 'Prinsip Uji Deteksi Hormon dengan ELISA Kit (Percobaan 28) dan panjang gelombang pembacaan '
                'absorbansinya adalah...',
  'pilihan': ['Perubahan warna substrat akibat hidrolisis enzimatik konjugat antibodi–enzim yang berikatan spesifik '
              'dengan hormon pada microwell plate, dibaca pada 450 nm setelah penambahan Stop Solution',
              'Pengendapan hormon dengan asam asetat glasial pada pH 4,6 lalu ditimbang gravimetri',
              'Titrasi redoks serum menggunakan DCPIP hingga warna merah jambu',
              'Pemanasan serum dengan KHSO4 hingga timbul bau menyengat']},
 {'id': 'BS-39',
  'bab': 'Vitamin',
  'percobaan': 29,
  'paket': 'Kuis II (Bab III–Vitamin)',
  'pertanyaan': 'Berdasarkan sifat kelarutannya pada Diktat Bab Vitamin, pasangan kelompok vitamin larut lemak dan '
                'vitamin larut air yang benar adalah...',
  'pilihan': ['Larut lemak: A, D, E, K; Larut air: C, B1, B2, B6, B12, niasin, asam folat, asam pantotenat, biotin',
              'Larut lemak: B1, B2, C, D; Larut air: A, E, K',
              'Larut lemak: A, B6, C, E; Larut air: D, K, B12',
              'Semua vitamin larut dalam air tetapi tidak larut dalam minyak']},
 {'id': 'BS-40',
  'bab': 'Vitamin',
  'percobaan': 29,
  'paket': 'Kuis II (Bab III–Vitamin)',
  'pertanyaan': 'Manakah pasangan pereaksi dan hasil positif uji kualitatif Vitamin B1, B2, dan B6 yang seluruhnya '
                'benar sesuai diktat dan laprak?',
  'pilihan': ['B1: Pb(II) asetat 10% + NaOH 6 N → endapan kuning; B2: etanol 95% → kuning & AgNO3 → merah; B6: FeCl3 → '
              'orange/jingga',
              'B1: FeCl3 → ungu; B2: KHSO4 → merah muda; B6: SbCl3 → biru tua',
              'B1: Benedict → hijau; B2: NaOH → endapan putih; B6: HNO3 pekat → kuning jingga',
              'B1: AgNO3 → merah; B2: Pb(II) asetat → kuning; B6: etanol → biru']},
 {'id': 'BS-41',
  'bab': 'Vitamin',
  'percobaan': 29,
  'paket': 'Kuis II (Bab III–Vitamin)',
  'pertanyaan': 'Pada uji kualitatif Vitamin C (Percobaan 29e), dua pengujian yang dilakukan beserta hasil positifnya '
                'adalah...',
  'pilihan': ['Pereaksi Benedict + pemanasan → hijau/kuning (reduksi Cu²⁺); NaHCO3 (hingga pH 8) + FeCl3 → ungu '
              '(kompleks gugus enediol dengan Fe³⁺)',
              'Kloroform + SbCl3 → biru tua; HNO3 pekat → merah muda',
              'Pb(II) asetat + NaOH → endapan kuning; AgNO3 → merah',
              'H2O2 + pemanasan → kuning jingga; etanol 95% → endapan putih']},
 {'id': 'BS-42',
  'bab': 'Vitamin',
  'percobaan': 29,
  'paket': 'Latihan Bab',
  'pertanyaan': 'Hasil positif uji kualitatif untuk vitamin larut lemak — Vitamin A (29a), Vitamin D (29f), dan '
                'Vitamin E (29g) — berturut-turut adalah...',
  'pilihan': ['A: biru tua berubah menjadi merah coklat; D: kuning jingga; E: merah muda (setelah dipanaskan 75°C 15 '
              'menit)',
              'A: endapan kuning; D: ungu; E: hijau',
              'A: merah muda; D: biru tua; E: orange',
              'A: kuning; D: merah; E: biru kehijauan']},
 {'id': 'BS-43',
  'bab': 'Vitamin',
  'percobaan': 30,
  'paket': 'Kuis II (Bab III–Vitamin)',
  'pertanyaan': 'Pada uji kuantitatif Vitamin C metode Dye 2,6-diklorofenolindofenol (Percobaan 30), reaksi yang '
                'berlangsung dan tanda titik akhir titrasi yang tepat adalah...',
  'pilihan': ['Asam askorbat mereduksi DCPIP menjadi tidak berwarna; titik akhir ditandai warna merah jambu yang tetap '
              'selama 10 detik',
              'Asam askorbat mengoksidasi KI menjadi I2; titik akhir ditandai hilangnya warna biru amilum',
              'Asam askorbat dinetralkan KOH; titik akhir ditandai terbentuknya endapan putih',
              'Asam askorbat membentuk kompleks ungu dengan CuSO4; diukur pada 550 nm']},
 {'id': 'BS-44',
  'bab': 'Vitamin',
  'percobaan': 30,
  'paket': 'Latihan Bab',
  'pertanyaan': 'Manakah ketentuan prosedur yang BENAR pada Percobaan 30 (Titrasi Vitamin C metode Dye DCPIP)?',
  'pilihan': ['Pengerjaan titrasi tidak boleh lebih dari 2 menit, larutan dye harus dipakai maksimal 3 hari setelah '
              'pembuatan dan dibakukan sebelum digunakan, serta menggunakan asam metafosfat',
              'Titrasi dilakukan minimal 30 menit agar oksigen udara mengoksidasi asam askorbat',
              'Larutan dye dapat disimpan tanpa dibakukan selama 1 bulan',
              'Sampel tablet dilarutkan dalam NaOH 6 N agar bersifat basa kuat']}]

# Lembar Kuis I & II Praktik Bioorganik sesuai gambar referensi — statis untuk dibaca
KUIS_ARSIP = [{'kode': 'KUIS-1',
  'institusi': 'POLITEKNIK AKA BOGOR',
  'judul': 'KUIS 1 PRAKTIK BIOORGANIK',
  'subjudul': 'PRODI D-IV NANOTEKNOLOGI PANGAN',
  'cakupan': 'Bab I Lipid & Bab II Polisakarida',
  'catatan_header': 'MOHON SOAL JANGAN DI CORET-CORET !',
  'format_nomor': 'blok',
  'daftar_soal': [{'nomor': 'Soal Nomor 1',
                   'pengantar': '',
                   'butir': [('a.',
                              'Jelaskan bagaimana cara mengidentifikasi/membedakan asam lemak jenuh dengan asam lemak '
                              'tidak jenuh !'),
                             ('b.', 'Tuliskan reaksi – reaksi kimia yang terjadi terkait soal 1a !')]},
                  {'nomor': 'Soal Nomor 2',
                   'pengantar': '',
                   'butir': [('a.', 'Jelaskan prinsip ekstraksi kolesterol dari merah telur !'),
                             ('b.', 'Mengapa kolesterol terekstraksi pada fase kloroform !'),
                             ('c.', 'Jelaskan prinsip identifikasi kolesterol yang diperoleh !')]},
                  {'nomor': 'Soal Nomor 3',
                   'pengantar': 'Suatu sampel produk minyak sawit akan ditetapkan Bilangan Asamnya. Apabila sampel '
                                'tersebut ditimbang sebanyak 50 gram, kemudian dititrasi dengan menggunakan '
                                'KOH-alkohol 0,1115 N. Maka akan dibutuhkan 5 mL volume KOH-alkohol tersebut. '
                                'Diketahui BM asam lemak 282 g/mol dan BM KOH 50 g/mol. Hitung Bilangan Asam dari '
                                'sampel minyak tersebut !',
                   'butir': []},
                  {'nomor': 'Soal Nomor 4',
                   'pengantar': '',
                   'butir': [('a.', 'Jelaskan prinsip penentuan kadar serat kasar dalam suatu sampel !'),
                             ('b.', 'Tuliskan persamaan untuk menghitung kadar serat kasar dalam suatu sampel !')]}]},
 {'kode': 'KUIS-2',
  'institusi': 'POLITEKNIK AKA BOGOR',
  'judul': 'KUIS II PRAKTIK BIOORGANIK',
  'subjudul': '',
  'cakupan': 'Bab III Protein, Bab IV Enzim, Bab V Hormon & Vitamin',
  'catatan_header': 'MOHON SOAL JANGAN DI CORET-CORET !',
  'format_nomor': 'angka',
  'daftar_soal': [{'nomor': '1.',
                   'pengantar': 'Jelaskan prinsip analisis protein menggunakan Metode Biuret dan Ninhidrin!',
                   'butir': []},
                  {'nomor': '2.',
                   'pengantar': 'Jelaskan :',
                   'butir': [('a.', 'Prinsip hidrolisis pati secara enzimatik !'),
                             ('b.', 'Fungsi penambahan Ca(OH)2 pada hidrolisis pati oleh enzim α-amilase !')]},
                  {'nomor': '3.',
                   'pengantar': 'Jelaskan prinsip uji warna Liebermann-Burchard pada identifikasi senyawa steroid !',
                   'butir': []},
                  {'nomor': '4.',
                   'pengantar': 'Tuliskan :',
                   'butir': [('a.', 'Prinsip uji kualitatif vitamin C dan vitamin B !'),
                             ('b.', 'Reaksi kimia yang terjadi pada soal 4a !')]}]}]
