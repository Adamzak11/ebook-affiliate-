# TIKTOK AFFILIATE MASTERY — Edisi 2027

**From Zero to Content That Converts**
Panduan Lengkap Membina Strategi TikTok Affiliate di Malaysia · Brand: **MR REMY**

Output akhir: [`output/TIKTOK_AFFILIATE_MASTERY_2027.pdf`](output/TIKTOK_AFFILIATE_MASTERY_2027.pdf) (A4 potret, 175 halaman).

---

## Kandungan

| Bahagian | Isi |
|---|---|
| Halaman hadapan | Kulit, hak cipta & notis tanda dagangan, penafian & cara membaca, isi kandungan |
| Bab 1–14 | Pengenalan → TikTok Shop Malaysia → Akaun → Product research → Analisis produk → 9 formula kandungan → Hook & copywriting → Penghasilan video → AI tools → Strategi kandungan → Analytics → Optimisation & scaling → Polisi & compliance → Pelan 30 hari |
| Bonus 1–7 | 100 idea kandungan · 100 hook BM · 30 templat skrip · Product research checklist · Content planner 30 hari · 16 prompt AI · Performance tracker |
| Rujukan | 35 sumber (S1–S35) dengan URL boleh klik, tarikh kemas kini dan tarikh akses |
| Penutup | Halaman penutup MR REMY |

## Struktur projek

```
TIKTOK-AFFILIATE-MASTERY/
├── research/
│   ├── research_sources.md   # Sumber tunggal rujukan (S1–S35); bahagian Rujukan PDF dijana daripada fail ini
│   └── fact_check.md         # 94 dakwaan (F01–F94) dengan sumber & status pengesahan
├── content/
│   ├── chapter_01.md … chapter_14.md
│   └── bonus_01.md … bonus_07.md
├── assets/
│   ├── fonts/                # Inter, Space Grotesk, JetBrains Mono (woff2, lesen OFL disertakan)
│   ├── icons/                # (kosong) ikon dilukis terus sebagai SVG/CSS
│   └── images/               # (kosong) semua rajah ialah SVG dalam scripts/diagrams.py
├── design/styles.css         # Gaya cetak: @page, header/footer, nombor halaman, komponen
├── scripts/
│   ├── build.py              # Markdown → HTML → PDF (2 laluan untuk nombor halaman TOC)
│   ├── diagrams.py           # Rajah SVG (ekosistem, funnel, CHR, PPS, workflow, dll.)
│   └── render.js             # Playwright/Chromium page.pdf()
├── src/ebook.html            # HTML yang dijana (jangan sunting terus)
└── output/
    ├── TIKTOK_AFFILIATE_MASTERY_2027.pdf
    └── page_map.json         # Halaman permulaan setiap bab (untuk semakan)
```

## Cara membina semula PDF

Keperluan: Python 3.10+, Node.js 18+, Playwright dengan Chromium.

```bash
pip install markdown pypdf          # diuji dengan markdown 3.11, pypdf 6.17
npm install playwright              # diuji dengan playwright 1.63 (atau guna pemasangan global)
cd TIKTOK-AFFILIATE-MASTERY
python3 scripts/build.py            # HTML + PDF
python3 scripts/build.py --html     # HTML sahaja
```

Proses binaan:
1. Baca `content/*.md` (front matter: `num`, `title`, `kicker`) dan `research/research_sources.md`.
2. Tukar blok khas (`:::tip`, `:::warn`, `:::policy`, `:::day`, `:::script`, `:::prompt`, `{{diagram:…}}`, `{{lines:N}}`) kepada HTML.
3. Tukar sitasi `[S4]` kepada pautan ke senarai Rujukan. **Binaan gagal jika ada ID sumber yang tidak wujud.**
4. Render laluan pertama, baca nombor halaman daripada named destinations PDF, masukkan ke Isi Kandungan, render semula, dan sahkan nombor stabil.
5. Tetapkan metadata PDF, bookmark (outline) dan mod paparan.

### Konvensyen penulisan

| Sintaks | Hasil |
|---|---|
| `[S7]`, `[S4, S5]` | Sitasi boleh klik ke Rujukan |
| `:::policy Tajuk … :::` | Kotak dasar rasmi (mesti bersumber) |
| `:::tip`, `:::note`, `:::example` | Strategi/pendapat penulis |
| `:::unverified` | Maklumat yang belum dapat disahkan |
| `:::day 5 \| Tajuk` | Kad harian (Bab 14) |
| `- [ ] item` | Kotak semak |

## Imej pemasaran (preview isi ebook)

`marketing/` mengandungi imej preview yang dijana daripada **halaman sebenar** PDF (bukan imej AI), dalam warna brand:

| Fail | Saiz | Kegunaan |
|---|---|---|
| `isi-ebook-grid_1080x1080.png` | 1:1 | Post IG/FB: 6 halaman dalam |
| `bonus-ebook_1080x1080.png` | 1:1 | Post: 7 bonus |
| `isi-ebook-spread_1080x1350.png` | 4:5 | Post IG: dua halaman terbuka |
| `isi-ebook-story_1080x1920.png` | 9:16 | TikTok / Story / Reels |
| `isi-ebook-banner_1920x1080.png` | 16:9 | Landing page / header |
| `carousel-01` … `carousel-08_1080x1350.png` | 4:5 | Carousel 8 slaid |

Jana semula selepas ebook dikemas kini: `python3 scripts/make_previews.py` (perlu Playwright; nombor halaman dicari secara automatik).

## Salespage

`marketing/salespage/index.html` ialah halaman jualan satu fail (BM, warna brand) dengan imej dalam `marketing/salespage/img/`.

- **Sebelum lancar**, isi objek `CONFIG` di hujung `index.html`: `harga`, `hargaAsal` (hanya jika benar) dan `pautanCheckout`. Selagi kosong, halaman memaparkan "RM—" dan kotak "Mod draf".
- Tiada testimoni, kiraan detik, kekurangan stok atau jaminan pendapatan. Tambah testimoni hanya jika ia daripada pembeli sebenar dengan izin mereka.
- Semua angka (175 halaman, 14 bab, 7 bonus, 35 sumber, 100 idea, 100 hook, 30 skrip, 16 prompt) dipadankan dengan ebook.

## Prinsip ketepatan

- Setiap fakta penting dirujuk kepada sumber rasmi TikTok Shop Malaysia, TikTok global, Content Forum Malaysia atau LHDN. Lihat `research/fact_check.md`.
- Dasar rasmi dibezakan daripada strategi penulis menggunakan jenis kotak yang berbeza (legenda pada halaman Penafian).
- Percanggahan antara sumber rasmi (masa pembayaran komisen, mata kuiz CHR) dinyatakan sebagai percanggahan.
- Dakwaan yang tidak dapat disahkan (had pengeluaran, syarat pengikut sampel MY, had siaran harian, benchmark, pemberat algoritma) **tidak dimasukkan** sebagai fakta.
- Tiada statistik pendapatan, conversion rate, retention atau CTR rekaan. Semua angka contoh dilabel "contoh rekaan untuk latihan".
- Tiada tangkapan skrin antara muka TikTok (sebenar atau palsu). Semua rajah ialah ilustrasi konsep.

---

## Laporan Quality Control (18 Disember 2026)

PDF dirender kepada imej setiap halaman (`pdftoppm`) dan disemak melalui contact sheet serta zoom pada halaman berisiko.

| # | Semakan | Keputusan |
|---|---|---|
| 1 | Fakta | Semua dakwaan dalam bab ditanda dengan sitasi kepada sumber dalam `fact_check.md`. Satu sitasi S22 dalam Bab 12 diperbetulkan kepada dakwaan yang disokong (kadar Target mengatasi Open) dan bakinya dilabel strategi penulis |
| 2 | Sitasi | 34 daripada 35 sumber disitasi dalam teks (S27 hanya dalam Rujukan). Tiada ID sitasi yang tidak sah (disemak automatik semasa binaan) |
| 3 | Ejaan BM | Imbasan corak kesilapan biasa (`di`+kata kerja, `samada`, perkataan berulang, `komisyen`, `afiliasi`): tiada kesilapan ditemui |
| 4 | Konsistensi istilah | "Skor Kesesuaian Kandungan" diseragamkan (sebelum ini bercampur dengan "Content Fit Score"); "Pameran", "Pasaran Produk", "CHR", "PPS" konsisten |
| 5 | Layout | 175 halaman disemak. Diperbaiki: jadual lembaran kerja terlalu sempit untuk ditulis, tajuk "Contoh Minggu" terpisah daripada jadualnya, jadual mingguan planner terbelah antara halaman, jadual tracker melimpah ke halaman seterusnya, pengepala jadual terpotong di tengah perkataan. Satu jadual contoh 11 lajur (Bonus 7) terlebih lebar 46px dan menyebabkan Chromium mengecilkan seluruh dokumen ke ~93%, meninggalkan jalur putih pada kulit, pembahagi bab dan halaman penutup; kini jadual dikunci kepada lebar kandungan, halaman teks diskala 93.4% dengan CSS `zoom` (saiz teks sama seperti sebelum ini) dan halaman penuh tidak diskala. Semua halaman penuh disahkan memenuhi kertas |
| 6 | Nombor halaman | Nombor halaman Isi Kandungan diambil daripada PDF sebenar dan sepadan dengan `page_map.json` |
| 7 | Jadual & rajah | Semua rajah dalam sempadan; nombor rajah Bab 2 diselaraskan mengikut susunan (2.1 sampel, 2.2 CHR, 2.3 PPS) |
| 8 | Pautan | 485 pautan dalaman: semua sasaran wujud. 34 URL luaran unik: semua memulangkan HTTP 200 pada 18/12/2026 |
| 9 | Kandungan terpotong | Semakan kotak sempadan teks (`pdftotext -bbox`): tiada perkataan melepasi margin. Halaman paling jarang masih mempunyai 61 perkataan (halaman pembahagi bab), maka tiada halaman kosong tidak sengaja |
| 10 | Kelengkapan | 14 bab + 7 bonus + Rujukan + penutup. Setiap hari dalam pelan 30 hari mempunyai Objektif, Aktiviti, Hasil dan Checklist |

Ciri PDF: A4 potret, tagged PDF, 45 bookmark, metadata lengkap, fon terbenam, saiz ≈ 5.3 MB.

### Pembetulan selepas semakan luar (18 Disember 2026)

Tiga isu yang dibangkitkan dalam semakan luar telah disahkan semula dengan sumber asal sebelum dibaiki:

| Isu | Semakan semula | Pembetulan |
|---|---|---|
| Penalti AIGC dalam CHR | S9 (dikemas kini 19/10/2026) membezakan "Penyamaran Kandungan yang Dijana oleh AI" (sehingga 40 mata) daripada AIGC tidak didedahkan (sehingga 20 mata). **Ebook tersilap menulis 40 mata untuk AIGC tidak didedahkan.** | Dibetulkan dalam Bab 1, 2, 9, 13 dan Bonus 6. Semakan yang sama menemui satu lagi kesilapan: produk palsu (40) dan produk tiruan (20) ialah kategori berasingan. Jadual CHR dalam Bab 2 dikemas kini dengan kategori tambahan |
| TIN dan e-Invois | S1 mengaitkan TIN dengan e-invois mulai 1 Julai 2026, tetapi garis masa LHDN (S35, dikemas kini 30/08/2026) tiada fasa pada tarikh itu; fasa terakhir (≤ RM5 juta) mulai 1 Januari 2026 dan pendapatan/jualan tahunan < RM3 juta dikecualikan | Bab 2 dan 13 kini memisahkan syarat platform (TIN untuk TikTok) daripada kewajipan e-Invois individu (LHDN), dan menyatakan percanggahan tarikh. Sumber S35 ditambah |
| Atribusi komisen | S4 dan S10 dibaca semula | Bab 1 ditambah jadual "Atribusi mengikut saluran" (video, LIVE, Pameran, pautan luar aplikasi) dan enam contoh situasi. Ebook menyatakan secara jelas bahawa peraturan khusus berbeza bagi video, LIVE dan Pameran tidak dinyatakan dalam halaman rasmi |

Rekod dakwaan berkaitan: F04, F42, F70 (diperbetulkan) dan F90–F94 (baharu) dalam `research/fact_check.md`.

### Had yang diketahui

- Dasar TikTok berubah dari semasa ke semasa. Kandungan mencerminkan sumber yang dibaca pada **18 Disember 2026**. Semak semula sumber sebelum menerbitkan edisi baharu.
- Definisi CTR dan kadar penukaran diambil daripada panduan TikTok Shop AS (S30) kerana tiada halaman setara Malaysia dapat dibaca. Pembaca diminta menyemak definisi dalam papan pemuka mereka.
- Dua sumber (S27, S31) hanya dapat disahkan melalui indeks carian kerana halaman tidak dapat dipaparkan.
- Ebook ini bukan nasihat undang-undang atau cukai.
