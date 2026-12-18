---
num: 7
title: Affiliate Performance Tracker
kicker: Sistem penjejakan prestasi yang boleh dicetak atau dibina dalam spreadsheet. Ia mengandungi tracker video, tracker produk, formula, cara mengira median dan lembaran semakan mingguan.
---

:::note Prinsip tracker ini
- **Satu baris = satu video.** Isi 48–72 jam selepas siaran supaya data lebih stabil (cadangan penulis), dan kemas kini sekali lagi selepas 7 hari jika perlu.
- Bandingkan dengan **median anda sendiri**. Tiada benchmark rasmi TikTok yang digunakan dalam ebook ini.
- Nama metrik dan definisinya dalam papan pemuka boleh berbeza mengikut versi aplikasi. Semak ikon maklumat "i" dalam papan pemuka anda [S30].
- Komisen dalam Creator Center ialah **anggaran** sehingga pesanan selesai. Pesanan yang dibatalkan atau dipulangkan tidak menghasilkan komisen [S4].
:::

## Tracker Video

| # | Tarikh | Produk | Format | Hook (ringkas) | Tontonan | Masa tontonan purata (s) | Klik produk | CTR (%) | Pesanan | Anggaran komisen (RM) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | | | |
| 2 | | | | | | | | | | |
| 3 | | | | | | | | | | |
| 4 | | | | | | | | | | |
| 5 | | | | | | | | | | |
| 6 | | | | | | | | | | |
| 7 | | | | | | | | | | |
| 8 | | | | | | | | | | |
| 9 | | | | | | | | | | |
| 10 | | | | | | | | | | |
| 11 | | | | | | | | | | |
| 12 | | | | | | | | | | |

### Contoh baris yang telah diisi (contoh rekaan untuk latihan)

| # | Tarikh | Produk | Format | Hook | Tontonan | Masa tontonan purata (s) | Klik produk | CTR (%) | Pesanan | Anggaran komisen (RM) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 03/02 | Bekas kedap | Demo | "Saya terbalikkan..." | 4,200 | 9.1 | 126 | 3.0 | 7 | 42.00 |
| 2 | 04/02 | Penyusun laci | Edukasi | "3 kesilapan..." | 2,800 | 11.4 | 42 | 1.5 | 2 | 9.60 |
| 3 | 05/02 | Rak lipat | Review | "Review 30 hari..." | 1,900 | 14.2 | 76 | 4.0 | 5 | 37.50 |

## Formula

| Metrik | Formula | Catatan |
|---|---|---|
| **CTR (%)** | Klik produk ÷ Tontonan × 100 | Definisi berdasarkan panduan TikTok Shop AS [S30]. Semak definisi dalam papan pemuka anda |
| **Kadar penukaran (%)** | Pembeli unik ÷ Tontonan halaman produk unik × 100 | [S30]. Guna angka daripada papan pemuka jika tersedia |
| **Komisen anggaran (RM)** | Harga sebenar dibayar × Kadar komisen | [S4] |
| **Pesanan bersih** | Pesanan − Pembatalan − Pemulangan | Formula penulis untuk penjejakan dalaman |
| **Kadar pemulangan (%)** | Pemulangan ÷ Pesanan × 100 | Formula penulis |
| **Komisen setiap 1,000 tontonan (RM)** | Komisen selesai ÷ Tontonan × 1,000 | Formula penulis untuk membandingkan video yang berbeza saiznya |

### Formula spreadsheet (Google Sheets / Excel)

Andaikan Tontonan di kolum F, Klik produk di kolum H dan Pesanan di kolum J, bermula di baris 2:

```text
CTR (%)                      =IF(F2=0,"",H2/F2*100)
Median tontonan              =MEDIAN(F2:F31)
Median CTR                   =MEDIAN(I2:I31)
Status berbanding median     =IF(F2>MEDIAN($F$2:$F$31)*1.2,"ATAS",IF(F2<MEDIAN($F$2:$F$31)*0.8,"BAWAH","SEKITAR"))
Komisen / 1,000 tontonan     =IF(F2=0,"",K2/F2*1000)
```

:::tip Ambang ±20% ialah pilihan penulis
Formula "Status berbanding median" di atas menganggap nilai lebih 20% di atas median sebagai "ATAS" dan lebih 20% di bawah sebagai "BAWAH". Angka 20% ini ialah **pilihan penulis untuk memudahkan bacaan**, bukan standard TikTok. Anda boleh mengubahnya.
:::

## Cara Mengira Median

1. Susun nilai metrik semua video daripada kecil ke besar.
2. Jika bilangan video **ganjil**, median ialah nilai di tengah.
3. Jika bilangan video **genap**, median ialah purata dua nilai di tengah.

**Contoh (angka rekaan):** Tontonan 5 video: 900, 1,400, 2,100, 3,000, 12,000. Median = **2,100**. Purata pula 3,880, kerana dipengaruhi satu video yang luar biasa (12,000). Inilah sebab median lebih sesuai dijadikan garis dasar.

## Tracker Produk (Bulanan)

| Produk | Kadar komisen (%) | Bil. video | Jumlah tontonan | Jumlah klik | Pesanan | Batal / pulang | Pesanan bersih | Komisen selesai (RM) | Keputusan |
|---|---|---|---|---|---|---|---|---|---|
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |
| | | | | | | | | | |

Keputusan: **K** = kekal & kembang · **U** = uji lagi · **B** = buang (Bab 12).

## Tracker Ujian Kreatif

| # | Hipotesis | Pemboleh ubah yang diubah | Versi A | Versi B | Metrik utama | Hasil A | Hasil B | Keputusan |
|---|---|---|---|---|---|---|---|---|
| 1 | | | | | | | | |
| 2 | | | | | | | | |
| 3 | | | | | | | | |
| 4 | | | | | | | | |

:::warn Satu ujian bukan bukti
Keputusan satu ujian boleh dipengaruhi oleh masa siaran, trend atau nasib. Ulang ujian yang menjanjikan sebelum mengubah strategi anda sepenuhnya (Bab 10).
:::

## Lembaran Semakan Mingguan

**Minggu:** ____________  **Bilangan video disiarkan:** ______

| Soalan | Jawapan |
|---|---|
| Median tontonan minggu ini | |
| Median masa tontonan purata | |
| Median CTR | |
| Jumlah pesanan | |
| Jumlah pembatalan / pemulangan | |
| Video terbaik (dan kenapa saya fikir begitu) | |
| Video terlemah (dan kenapa saya fikir begitu) | |
| Peringkat funnel paling lemah | |
| Keputusan 1 untuk minggu depan | |
| Keputusan 2 untuk minggu depan | |
| Keputusan 3 untuk minggu depan | |

## Lembaran Kesihatan Akaun (Bulanan)

| Perkara | Bulan 1 | Bulan 2 | Bulan 3 |
|---|---|---|---|
| Skor CHR (jika dipaparkan) [S9] | | | |
| Skor PPS (jika dipaparkan) [S12] | | | |
| Bilangan pelanggaran baharu | | | |
| Rayuan dibuat (dalam 30 hari) [S13] | | | |
| Kadar Siaran Sampel [S14] | | | |
| Tindakan pembetulan | | | |

:::key Ingat
Tracker hanya berguna jika **diisi secara konsisten** dan **digunakan untuk membuat keputusan**. Ambil 45 minit setiap minggu untuk ritual semakan (Bab 12).
:::
