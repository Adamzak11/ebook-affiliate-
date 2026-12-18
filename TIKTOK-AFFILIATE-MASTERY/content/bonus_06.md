---
num: 6
title: AI Prompt Collection
kicker: Koleksi prompt tambahan yang boleh disalin terus ke ChatGPT atau Claude. Ia melengkapkan 12 prompt dalam Bab 9 dan disusun mengikut aliran kerja affiliate.
---

:::warn Peraturan emas sebelum menggunakan prompt
- AI boleh **salah**. Semak setiap fakta, harga dan ciri produk dengan senarai produk dan produk sebenar.
- Jangan masukkan maklumat peribadi (MyKad, nombor akaun bank, alamat) ke dalam AI.
- AI tidak boleh digunakan untuk memalsukan pengalaman peribadi, kepuasan pengguna atau prestasi produk [S32].
- Kandungan AI yang realistik mesti dilabel [S23, S26]. AIGC yang tidak didedahkan boleh dipotong sehingga 20 mata CHR, dan penyamaran kandungan janaan AI sehingga 40 mata [S9].
- Hasil AI ialah **draf**. Anda bertanggungjawab sepenuhnya ke atas apa yang disiarkan.
:::

## Prompt Persediaan Akaun

:::prompt P1 · Pemilihan niche
```text
Bertindak sebagai strategis kandungan TikTok affiliate di Malaysia.

Maklumat saya:
- Minat: [SENARAI MINAT]
- Barang yang saya sudah ada / guna setiap hari: [SENARAI]
- Masa seminggu untuk kandungan: [JAM]
- Saya selesa / tidak selesa tunjuk muka: [PILIH]

Tugas: Cadangkan 5 calon niche. Untuk setiap niche, beri:
1. Persona penonton (satu ayat).
2. 3 masalah utama persona itu.
3. Contoh jenis produk umum (tiada jenama).
4. Risiko dasar: rendah/sederhana/tinggi, dengan sebab (contoh: kategori kesihatan = tinggi).

Kekangan: Jangan beri anggaran pendapatan atau angka jualan.
Format: Jadual.
```
:::

:::prompt P2 · Bio & positioning
```text
Bertindak sebagai penulis salinan untuk profil TikTok.

Niche: [NICHE]
Persona: [PERSONA]
Apa yang membezakan saya: [PEMBEZA]

Tugas: Tulis 5 versi bio TikTok dalam Bahasa Melayu santai, maksimum 80 aksara setiap satu.
Setiap bio mesti menyatakan: untuk siapa, apa yang mereka dapat, dan jenis kandungan.

Kekangan: Jangan janji hasil ("pasti kaya", "dijamin"). Jangan letak pautan atau nombor telefon.
```
:::

## Prompt Research Produk

:::prompt P3 · Senarai soalan penonton
```text
Bertindak sebagai penyelidik pengguna.

Produk umum: [JENIS PRODUK]
Persona: [PERSONA]

Tugas: Senaraikan 20 soalan yang persona ini mungkin tanya sebelum membeli produk ini.
Kumpulkan mengikut: saiz/muat, kualiti/ketahanan, cara guna, harga/nilai, penjagaan.
Untuk setiap soalan, cadangkan cara menjawabnya secara visual dalam video.

Format: Jadual dengan kolum Kategori | Soalan | Cara jawab secara visual.
```
:::

:::prompt P4 · Bantahan pelanggan
```text
Bertindak sebagai pakar jualan yang beretika.

Produk: [NAMA PRODUK UMUM]
Fakta produk yang disahkan: [SALIN DARIPADA SENARAI PRODUK]
Harga semasa: RM[ ]

Tugas:
1. Senaraikan 8 bantahan yang mungkin ada pada pembeli.
2. Untuk setiap bantahan, cadangkan jawapan JUJUR berdasarkan fakta di atas sahaja.
3. Jika sesuatu bantahan memang benar (produk ada kelemahan itu), katakan begitu dan cadangkan untuk siapa produk ini TIDAK sesuai.

Kekangan: Jangan cipta ciri atau manfaat yang tiada dalam fakta produk.
```
:::

:::prompt P5 · Bandingkan dua produk
```text
Bertindak sebagai penganalisis produk yang neutral.

Produk A: [FAKTA PRODUK A]
Produk B: [FAKTA PRODUK B]
Persona: [PERSONA]

Tugas: Bandingkan kedua-dua produk dalam jadual mengikut: harga, saiz, bahan, ciri utama, aduan biasa dalam ulasan (jika saya berikan), dan kesesuaian untuk persona.
Kemudian cadangkan sudut video perbandingan yang adil.

Kekangan: Guna hanya maklumat yang saya beri. Tulis "tiada maklumat" jika tidak diberi.
```
:::

## Prompt Hook & Skrip

:::prompt P6 · 20 hook daripada satu masalah
```text
Bertindak sebagai penulis hook TikTok dalam Bahasa Melayu Malaysia santai.

Masalah penonton: [MASALAH]
Produk: [PRODUK]
Persona: [PERSONA]

Tugas: Tulis 20 hook (maksimum 12 perkataan setiap satu), 4 bagi setiap jenis:
masalah, rasa ingin tahu, soalan, kesilapan/amaran, POV.
Untuk setiap hook, cadangkan visual untuk saat pertama.

Kekangan: Tiada dakwaan perubatan, tiada "paling murah", tiada urgensi palsu, tiada janji hasil.
Format: Jadual Jenis | Hook | Visual saat pertama.
```
:::

:::prompt P7 · Skrip review jujur
```text
Bertindak sebagai penulis skrip review TikTok yang jujur.

Produk: [PRODUK]
Tempoh saya guna: [TEMPOH]
Apa yang saya suka (pengalaman sebenar): [SENARAI]
Apa yang saya tak suka (pengalaman sebenar): [SENARAI]
Dapat sebagai sampel? [YA/TIDAK]

Tugas: Tulis skrip 40–50 saat dengan struktur: pendedahan → konteks → kelebihan → kelemahan → untuk siapa → CTA.
Bahasa Melayu santai. Gunakan HANYA pengalaman yang saya senaraikan.

Format: Jadual Bahagian | Visual | Skrip.
```
:::

:::prompt P8 · Pendekkan skrip
```text
Skrip di bawah terlalu panjang. Pendekkan kepada maksimum [SAAT] saat apabila dibaca (anggaran 2.5 perkataan sesaat).

Kekalkan: hook, satu demo utama, pendedahan, CTA.
Buang: pengulangan, ayat pembuka yang lambat, ciri yang kurang penting.
Jangan tambah dakwaan baharu.

SKRIP:
[TAMPAL SKRIP]
```
:::

:::prompt P9 · Skrip LIVE 30 minit
```text
Bertindak sebagai perancang sesi LIVE TikTok Shop.

Produk (maks. 4): [SENARAI + FAKTA YANG DISAHKAN]
Persona: [PERSONA]

Tugas: Buat rangka LIVE 30 minit dalam blok 5 minit. Setiap blok: produk, demo, soalan untuk penonton, dan peringatan pendedahan lisan.
Masukkan pendedahan lisan pada awal LIVE dan setiap 10 minit.

Kekangan: Jangan guna urgensi palsu ("tinggal 3 unit", pemasa palsu). Jangan buat dakwaan yang tiada dalam fakta produk.
```
:::

## Prompt Kapsyen & Komen

:::prompt P10 · Balas komen dengan sopan
```text
Bertindak sebagai pengurus komuniti untuk akaun TikTok saya.

Fakta produk: [FAKTA]
Komen-komen:
[TAMPAL 5–10 KOMEN]

Tugas: Cadangkan balasan ringkas dan mesra dalam Bahasa Melayu santai untuk setiap komen.
Jika komen bertanya sesuatu yang tiada dalam fakta produk, balas bahawa saya akan semak dahulu.
Jika komen negatif, balas dengan tenang dan tidak defensif.

Kekangan: Jangan janji perkara yang tiada dalam fakta. Jangan minta penonton hubungi saya di luar TikTok.
```
:::

:::prompt P11 · Idea video balas komen
```text
Di bawah ialah komen penonton daripada video saya.
Kenal pasti 5 komen yang paling sesuai dijadikan video balasan.
Untuk setiap satu, cadangkan: hook, apa yang perlu ditunjukkan, dan format (Bab 6: demo/review/edukasi/perbandingan).

KOMEN:
[TAMPAL KOMEN]
```
:::

## Prompt Analitik & Pengoptimuman

:::prompt P12 · Analisis data mingguan
```text
Bertindak sebagai penganalisis prestasi kandungan.

Di bawah ialah data video saya minggu ini (dari tracker saya):
[TAMPAL JADUAL: Video | Format | Hook | Tontonan | Masa tontonan purata | Klik produk | Pesanan]

Median akaun saya: Tontonan [ ], Masa tontonan purata [ ], CTR [ ]%, Pesanan [ ].

Tugas:
1. Tandakan setiap video sebagai atas / sekitar / bawah median bagi setiap metrik.
2. Kenal pasti peringkat funnel yang paling lemah (perhatian, minat, keputusan).
3. Cadangkan 3 ujian untuk minggu depan, satu perubahan setiap ujian.

Kekangan: Jangan guna benchmark industri. Bandingkan dengan median saya sahaja.
Nyatakan dengan jelas apa yang ialah hipotesis, bukan kesimpulan.
```
:::

:::prompt P13 · Baiki hook yang lemah
```text
Video saya mempunyai masa tontonan purata yang rendah berbanding median saya.

Hook asal: "[HOOK]"
Visual saat pertama: [PENERANGAN]
Produk: [PRODUK]

Tugas: Tulis 7 hook baharu, satu bagi setiap tuil: lebih spesifik, visual dahulu, masalah lebih tajam, kenal pasti penonton, mulakan dengan hasil, bunyi, teks pada skrin.
Terangkan secara ringkas kenapa setiap satu mungkin lebih menarik perhatian.
```
:::

:::prompt P14 · Ringkasan bulanan
```text
Bertindak sebagai jurulatih affiliate.

Data 30 hari saya: [TAMPAL TRACKER]
Nota semakan mingguan saya: [TAMPAL NOTA]

Tugas: Tulis ringkasan satu halaman:
1. 3 perkara yang berfungsi (dengan bukti daripada data).
2. 3 perkara yang tidak berfungsi.
3. Produk untuk dikekalkan / diuji lagi / dibuang.
4. Pelan ujian untuk bulan depan.

Kekangan: Jangan janji hasil. Jangan reka data yang tiada.
```
:::

## Prompt Compliance

:::prompt P15 · Semakan pendedahan
```text
Semak kapsyen dan skrip di bawah dari segi pendedahan hubungan komersial.

Semak sama ada:
1. Ada label utama yang jelas seperti "Iklan" atau "Ad" pada awal kapsyen.
2. Pendedahan tidak tersembunyi dalam deretan hashtag.
3. Ada pendedahan lisan jika promosi dibuat secara lisan.
4. Jika produk ialah sampel percuma, perkara itu dinyatakan.

Beri versi yang dibaiki.

KAPSYEN:
[TAMPAL]
SKRIP:
[TAMPAL]
```
:::

:::prompt P16 · Semakan kandungan TikTok Shop
```text
Bertindak sebagai penyemak pematuhan kandungan.

Semak skrip, teks pada skrin dan kapsyen di bawah untuk risiko berikut:
- Dakwaan mengelirukan atau dibesar-besarkan
- Dakwaan harga atau diskaun yang mungkin tidak tepat
- Misinformasi kesihatan atau perubatan
- Urgensi palsu
- Lencongan ke luar platform (pautan, nombor telefon, akaun lain, kod QR)
- Produk yang ditunjukkan mungkin tidak sama dengan produk dalam pautan

Untuk setiap risiko yang ditemui: petik ayat, terangkan risikonya, dan cadangkan versi yang lebih selamat.
Ingatkan saya untuk menyemak dasar rasmi terkini kerana anda mungkin tidak mempunyai versi terbaru.

KANDUNGAN:
[TAMPAL]
```
:::

## Petua Menulis Prompt Sendiri

Gunakan struktur **P-K-T-K-F** dari Bab 9:

| Huruf | Maksud | Contoh |
|---|---|---|
| **P** | Peranan | "Bertindak sebagai penulis hook TikTok..." |
| **K** | Konteks | Niche, persona, fakta produk yang disahkan |
| **T** | Tugas | Apa yang perlu dihasilkan, dengan bilangan |
| **K** | Kekangan | Tiada dakwaan perubatan, guna fakta yang diberi sahaja |
| **F** | Format | Jadual, senarai, panjang maksimum |
