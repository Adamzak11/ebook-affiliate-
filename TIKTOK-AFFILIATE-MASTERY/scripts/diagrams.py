"""Vector infographics (SVG/HTML) used in the ebook. All are conceptual illustrations
produced by MAMATKILAT — none depict the real TikTok interface.
Data-bearing charts (CHR scale, sample rules, PPS, commission rules) use figures from
official sources cited in the caption."""

Y = "#DFFF00"
K = "#101010"
G = "#777777"


def fig(svg, caption, cls=""):
    return (f'<figure class="diagram {cls}">{svg}'
            f'<figcaption>{caption}</figcaption></figure>')


def arrow_defs(idn="ah"):
    return (f'<defs><marker id="{idn}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
            f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{K}"/></marker></defs>')


# ---------------------------------------------------------------- cover art
COVER_ART = f"""
<svg class="cover-art" viewBox="0 0 600 600" aria-hidden="true">
  <g fill="none" stroke="{Y}" stroke-width="1.2" opacity="0.55">
    <circle cx="300" cy="300" r="290"/><circle cx="300" cy="300" r="240"/>
    <circle cx="300" cy="300" r="190"/><circle cx="300" cy="300" r="140"/>
  </g>
  <path d="M300 10 A290 290 0 0 1 590 300" fill="none" stroke="{Y}" stroke-width="10"/>
  <path d="M300 160 A140 140 0 0 1 440 300" fill="none" stroke="{Y}" stroke-width="22"/>
  <g fill="{Y}">
    <rect x="292" y="292" width="16" height="16"/>
    <circle cx="590" cy="300" r="9"/>
  </g>
  <g stroke="#FFFFFF" stroke-width="1" opacity="0.25">
    <line x1="0" y1="300" x2="600" y2="300"/><line x1="300" y1="0" x2="300" y2="600"/>
  </g>
</svg>"""

# ---------------------------------------------------------------- ecosystem
ECOSYSTEM = fig(f"""
<svg viewBox="0 0 680 330" role="img" aria-label="Ekosistem TikTok Shop Affiliate">
  {arrow_defs('a1')}
  <g class="node">
    <rect x="250" y="125" width="180" height="80" rx="6" fill="{K}"/>
    <text x="340" y="160" text-anchor="middle" class="t-node-w">TIKTOK SHOP</text>
    <text x="340" y="182" text-anchor="middle" class="t-small-w">platform · pembayaran · dasar</text>
  </g>
  <g>
    <rect x="20" y="20" width="170" height="70" rx="6" fill="#fff" stroke="{K}" stroke-width="1.5"/>
    <text x="105" y="50" text-anchor="middle" class="t-node">PENJUAL</text>
    <text x="105" y="70" text-anchor="middle" class="t-small">senarai produk + set komisen</text>
    <rect x="490" y="20" width="170" height="70" rx="6" fill="{Y}" stroke="{K}" stroke-width="1.5"/>
    <text x="575" y="50" text-anchor="middle" class="t-node">PENCIPTA</text>
    <text x="575" y="70" text-anchor="middle" class="t-small">affiliate creator</text>
    <rect x="255" y="250" width="170" height="64" rx="6" fill="#fff" stroke="{K}" stroke-width="1.5"/>
    <text x="340" y="278" text-anchor="middle" class="t-node">PELANGGAN</text>
    <text x="340" y="298" text-anchor="middle" class="t-small">tonton · klik · beli</text>
  </g>
  <g stroke="{K}" stroke-width="1.5" fill="none" marker-end="url(#a1)">
    <path d="M190 45 L488 45"/>
    <path d="M640 92 L640 240 L428 278"/>
    <path d="M340 248 L340 208"/>
    <path d="M250 150 L105 92"/>
    <path d="M430 140 L520 93"/>
  </g>
  <text x="340" y="36" text-anchor="middle" class="t-lab">1 · Tawar produk melalui Open / Target Collaboration</text>
  <text x="628" y="170" text-anchor="end" class="t-lab">2 · Kandungan +</text>
  <text x="628" y="186" text-anchor="end" class="t-lab">pautan produk</text>
  <text x="350" y="232" class="t-lab">3 · Beli</text>
  <text x="80" y="135" class="t-lab">4 · Hasil jualan</text>
  <text x="80" y="151" class="t-lab">(tolak komisen)</text>
  <text x="466" y="104" text-anchor="end" class="t-lab">5 · Komisen</text>
</svg>""", "Rajah 1.1 — Ekosistem TikTok Shop Affiliate (ilustrasi konsep). Komisen ditolak daripada hasil jualan penjual dan dibayar kepada pencipta selepas pesanan diselesaikan [S4, S6].")

# ---------------------------------------------------------------- commission flow
def _step(x, n, title, sub, hl=False):
    fill = Y if hl else "#fff"
    return (f'<rect x="{x}" y="40" width="118" height="92" rx="6" fill="{fill}" stroke="{K}" stroke-width="1.5"/>'
            f'<text x="{x+12}" y="64" class="t-num">{n}</text>'
            f'<text x="{x+12}" y="88" class="t-node-s">{title}</text>'
            f'<text x="{x+12}" y="106" class="t-small">{sub[0]}</text>'
            f'<text x="{x+12}" y="121" class="t-small">{sub[1]}</text>')


COMMISSION_FLOW = fig(f"""
<svg viewBox="0 0 680 210" role="img" aria-label="Aliran komisen affiliate">
  {arrow_defs('a2')}
  {_step(4, '01', 'Klik', ('pelanggan klik', 'produk / pautan'))}
  {_step(140, '02', 'Beli', ('dalam tempoh', '7 hari selepas klik'))}
  {_step(276, '03', 'Dihantar', ('pesanan sampai', 'kepada pembeli'))}
  {_step(412, '04', 'Penyelesaian', ('ikut jenis', 'penyelesaian penjual'))}
  {_step(548, '05', 'Komisen', ('dikreditkan &amp;', 'boleh dikeluarkan'), True)}
  <g stroke="{K}" stroke-width="1.5" marker-end="url(#a2)">
    <line x1="122" y1="86" x2="138" y2="86"/><line x1="258" y1="86" x2="274" y2="86"/>
    <line x1="394" y1="86" x2="410" y2="86"/><line x1="530" y1="86" x2="546" y2="86"/>
  </g>
  <rect x="4" y="150" width="662" height="44" rx="6" fill="{K}"/>
  <text x="335" y="178" text-anchor="middle" class="t-formula">Komisen = (Harga sebenar dibayar − Bayaran balik) × Kadar komisen</text>
</svg>""", "Rajah 1.2 — Kitaran hayat satu komisen. Batal/pulangan = tiada komisen. Masa pembayaran bergantung pada jenis penyelesaian penjual [S4, S5].")

# ---------------------------------------------------------------- attribution
ATTRIBUTION = fig(f"""
<svg viewBox="0 0 680 190" role="img" aria-label="Contoh atribusi klik terakhir">
  {arrow_defs('a3')}
  <line x1="40" y1="90" x2="650" y2="90" stroke="{K}" stroke-width="2" marker-end="url(#a3)"/>
  <g class="t-small">
    <text x="60" y="118" text-anchor="middle">Hari 1</text><text x="200" y="118" text-anchor="middle">Hari 3</text>
    <text x="340" y="118" text-anchor="middle">Hari 5</text><text x="600" y="118" text-anchor="middle">Hari 9</text>
  </g>
  <circle cx="60" cy="90" r="9" fill="#fff" stroke="{K}" stroke-width="2"/>
  <circle cx="200" cy="90" r="9" fill="{Y}" stroke="{K}" stroke-width="2"/>
  <rect x="330" y="80" width="20" height="20" fill="{K}"/>
  <text x="60" y="62" text-anchor="middle" class="t-lab">Klik video Pencipta A</text>
  <text x="200" y="50" text-anchor="middle" class="t-lab">Klik pautan Pencipta B</text>
  <text x="200" y="66" text-anchor="middle" class="t-lab-b">(klik terakhir)</text>
  <text x="340" y="62" text-anchor="middle" class="t-lab">Pembeli bayar</text>
  <text x="600" y="62" text-anchor="middle" class="t-lab">Beli lagi tanpa klik</text>
  <rect x="200" y="140" width="0" height="0"/>
  <rect x="190" y="138" width="300" height="34" rx="5" fill="{Y}" stroke="{K}"/>
  <text x="340" y="160" text-anchor="middle" class="t-node-s">Komisen → Pencipta B</text>
  <rect x="510" y="138" width="160" height="34" rx="5" fill="#fff" stroke="{K}"/>
  <text x="590" y="160" text-anchor="middle" class="t-small">Tiada komisen</text>
</svg>""", "Rajah 1.3 — Atribusi klik terakhir (ilustrasi). Pesanan diberikan kepada pencipta yang produknya diklik terakhir, dalam tempoh 7 hari selepas klik [S4, S10].")

# ---------------------------------------------------------------- CHR scale (official data)
CHR_SCALE = fig(f"""
<svg viewBox="0 0 680 230" role="img" aria-label="Skala Creator Health Rating">
  <g>
    <rect x="20" y="70" width="40" height="46" fill="{K}"/>
    <rect x="60" y="70" width="190" height="46" fill="#5a5a5a"/>
    <rect x="250" y="70" width="110" height="46" fill="#bdbdbd"/>
    <rect x="360" y="70" width="300" height="46" fill="{Y}"/>
  </g>
  <text x="40" y="98" text-anchor="middle" class="t-chip-w">0</text>
  <text x="155" y="98" text-anchor="middle" class="t-chip-w">1–150 · Berisiko</text>
  <text x="305" y="98" text-anchor="middle" class="t-chip">151–199</text>
  <text x="510" y="98" text-anchor="middle" class="t-chip">200–1,000 · Sihat</text>
  <g stroke="{K}" stroke-width="1.2">
    <line x1="80" y1="116" x2="80" y2="140"/><line x1="160" y1="116" x2="160" y2="140"/>
    <line x1="240" y1="116" x2="240" y2="140"/><line x1="360" y1="60" x2="360" y2="116"/>
  </g>
  <text x="80" y="156" text-anchor="middle" class="t-lab-b">≤ 50</text>
  <text x="80" y="172" text-anchor="middle" class="t-small">sekatan 14 hari</text>
  <text x="160" y="156" text-anchor="middle" class="t-lab-b">≤ 100</text>
  <text x="160" y="172" text-anchor="middle" class="t-small">sekatan 7 hari</text>
  <text x="240" y="156" text-anchor="middle" class="t-lab-b">≤ 150</text>
  <text x="240" y="172" text-anchor="middle" class="t-small">sekatan 3 hari</text>
  <text x="360" y="50" text-anchor="middle" class="t-lab-b">200 · titik mula pencipta baharu</text>
  <text x="40" y="196" text-anchor="middle" class="t-small">e-dagang</text>
  <text x="40" y="210" text-anchor="middle" class="t-small">ditamatkan</text>
  <text x="20" y="30" class="t-node-s">Creator Health Rating (CHR) · skala 0–1,000</text>
</svg>""", "Rajah 2.2 — Tahap CHR dan ambang sekatan (video beli-belah, LIVE &amp; Pameran). Data: TikTok Shop Malaysia, dikemas kini 19/10/2026 [S9]. Lebar bar tidak mengikut skala.")

# ---------------------------------------------------------------- sample rules (official data)
SAMPLE_RULE = fig(f"""
<svg viewBox="0 0 680 170" role="img" aria-label="Syarat sampel percuma">
  {arrow_defs('a4')}
  <line x1="30" y1="70" x2="640" y2="70" stroke="{K}" stroke-width="2" marker-end="url(#a4)"/>
  <rect x="30" y="56" width="420" height="28" fill="{Y}" opacity="0.9"/>
  <text x="240" y="75" text-anchor="middle" class="t-node-s">Tempoh 14 hari selepas sampel dihantar</text>
  <circle cx="30" cy="70" r="8" fill="{K}"/>
  <circle cx="450" cy="70" r="8" fill="{K}"/>
  <text x="30" y="40" class="t-lab-b">Sampel dihantar</text>
  <text x="450" y="40" text-anchor="middle" class="t-lab-b">Hari ke-14</text>
  <rect x="30" y="104" width="300" height="50" rx="5" fill="#fff" stroke="{K}"/>
  <text x="44" y="124" class="t-node-s">VIDEO</text>
  <text x="44" y="142" class="t-small">tunjuk sampel · kekal aktif ≥ 3 hari</text>
  <rect x="350" y="104" width="300" height="50" rx="5" fill="#fff" stroke="{K}"/>
  <text x="364" y="124" class="t-node-s">ATAU LIVE</text>
  <text x="364" y="142" class="t-small">pin sampel dalam beg LIVE &gt; 10 minit</text>
</svg>""", "Rajah 2.1 — Syarat sampel dikira 'telah disiarkan'. Data: Program Sampel Percuma, dikemas kini 18/09/2026 [S14].")

# ---------------------------------------------------------------- PPS
PPS = fig(f"""
<svg viewBox="0 0 680 150" role="img" aria-label="Formula Skor Prestasi Promosi">
  <rect x="10" y="20" width="200" height="70" rx="6" fill="{K}"/>
  <text x="110" y="52" text-anchor="middle" class="t-node-w">PPS</text>
  <text x="110" y="72" text-anchor="middle" class="t-small-w">skala 0 – 5</text>
  <text x="228" y="62" class="t-op">=</text>
  <rect x="255" y="20" width="185" height="70" rx="6" fill="{Y}" stroke="{K}"/>
  <text x="347" y="50" text-anchor="middle" class="t-node-s">Pemilihan produk</text>
  <text x="347" y="70" text-anchor="middle" class="t-lab-b">50%</text>
  <text x="451" y="62" class="t-op">+</text>
  <rect x="480" y="20" width="185" height="70" rx="6" fill="{Y}" stroke="{K}"/>
  <text x="572" y="50" text-anchor="middle" class="t-node-s">Kandungan</text>
  <text x="572" y="70" text-anchor="middle" class="t-lab-b">50%</text>
  <text x="10" y="122" class="t-small">Sasaran rasmi: 4.5 atau lebih · Bawah 3.0: keterlihatan kandungan mungkin terjejas · Sesetengah kategori/baucar perlukan PPS ≥ 3.5</text>
</svg>""", "Rajah 2.3 — Skor Prestasi Promosi (PPS). Data: TikTok Shop Malaysia, dikemas kini 13/11/2026 [S12, S11].")

# ---------------------------------------------------------------- funnel
def _funnel_row(i, label, metric, issue, w):
    y = 18 + i * 54
    x = (420 - w) / 2 + 10
    fill = Y if i == 4 else (K if i == 0 else "#fff")
    tcls = "t-node-w" if i == 0 else "t-node-s"
    stroke = f'stroke="{K}" stroke-width="1.5"'
    return (f'<rect x="{x}" y="{y}" width="{w}" height="44" rx="4" fill="{fill}" {stroke}/>'
            f'<text x="220" y="{y+20}" text-anchor="middle" class="{tcls}">{label}</text>'
            f'<text x="220" y="{y+36}" text-anchor="middle" class="{"t-small-w" if i == 0 else "t-small"}">{metric}</text>'
            f'<line x1="{x+w+6}" y1="{y+22}" x2="452" y2="{y+22}" stroke="{G}" stroke-dasharray="3 3"/>'
            f'<text x="460" y="{y+26}" class="t-small">{issue}</text>')


FUNNEL = fig(f"""
<svg viewBox="0 0 680 290" role="img" aria-label="Funnel affiliate">
  {_funnel_row(0, 'DILIHAT', 'Video views', 'Rendah → masalah hook / topik', 420)}
  {_funnel_row(1, 'DITONTON', 'Average watch time · retention', 'Rendah → struktur / tempo video', 360)}
  {_funnel_row(2, 'DIKLIK', 'Product clicks · CTR', 'Rendah → CTA / padanan produk', 300)}
  {_funnel_row(3, 'DIBELI', 'Orders · conversion rate', 'Rendah → harga / tawaran / kepercayaan', 240)}
  {_funnel_row(4, 'KOMISEN', 'Estimated commission', 'Selepas batal & pulangan ditolak', 180)}
</svg>""", "Rajah 11.1 — Funnel affiliate: setiap peringkat ada metrik dan punca masalah yang berbeza (kerangka diagnostik penulis, bukan formula rasmi TikTok).")

# ---------------------------------------------------------------- HPSDC
def _hp(x, letter, name, sub, hl=False):
    return (f'<rect x="{x}" y="24" width="122" height="104" rx="6" fill="{Y if hl else "#fff"}" stroke="{K}" stroke-width="1.5"/>'
            f'<text x="{x+61}" y="64" text-anchor="middle" class="t-big">{letter}</text>'
            f'<text x="{x+61}" y="90" text-anchor="middle" class="t-node-s">{name}</text>'
            f'<text x="{x+61}" y="110" text-anchor="middle" class="t-small">{sub}</text>')


HPSDC = fig(f"""
<svg viewBox="0 0 680 150" role="img" aria-label="Formula Hook Problem Solution Demonstration CTA">
  {arrow_defs('a5')}
  {_hp(4, 'H', 'Hook', 'hentikan scroll', True)}
  {_hp(140, 'P', 'Problem', 'masalah sebenar')}
  {_hp(276, 'S', 'Solution', 'perkenal produk')}
  {_hp(412, 'D', 'Demonstration', 'bukti visual')}
  {_hp(548, 'C', 'CTA', 'langkah seterusnya', True)}
  <g stroke="{K}" stroke-width="1.5" marker-end="url(#a5)">
    <line x1="127" y1="76" x2="138" y2="76"/><line x1="263" y1="76" x2="274" y2="76"/>
    <line x1="399" y1="76" x2="410" y2="76"/><line x1="535" y1="76" x2="546" y2="76"/>
  </g>
</svg>""", "Rajah 7.1 — Formula H-P-S-D-C, kerangka struktur skrip yang digunakan dalam ebook ini (strategi penulis).")

# ---------------------------------------------------------------- pillars
PILLARS = """
<figure class="diagram pillars">
  <div class="pillar-grid">
    <div class="pillar"><div class="p-n">01</div><div class="p-t">Edukasi</div><div class="p-d">Tip, cara guna, kesilapan biasa dalam niche anda</div></div>
    <div class="pillar"><div class="p-n">02</div><div class="p-t">Demo &amp; Review</div><div class="p-d">Bukti visual produk berfungsi, ulasan jujur</div></div>
    <div class="pillar"><div class="p-n">03</div><div class="p-t">Cerita &amp; Gaya Hidup</div><div class="p-d">Rutin, pengalaman, "day in my life" yang relevan</div></div>
    <div class="pillar hl"><div class="p-n">04</div><div class="p-t">Jualan</div><div class="p-d">Tawaran, perbandingan, direct selling dengan CTA jelas</div></div>
  </div>
  <figcaption>Rajah 10.1 — Contoh empat tiang kandungan (content pillars) untuk akaun affiliate (strategi penulis).</figcaption>
</figure>"""

# ---------------------------------------------------------------- workflow loop
def _wf_node(cx, cy, n, label):
    return (f'<circle cx="{cx}" cy="{cy}" r="38" fill="#fff" stroke="{K}" stroke-width="1.5"/>'
            f'<text x="{cx}" y="{cy-4}" text-anchor="middle" class="t-num">{n}</text>'
            f'<text x="{cx}" y="{cy+14}" text-anchor="middle" class="t-small-b">{label}</text>')


WORKFLOW = fig(f"""
<svg viewBox="0 0 680 330" role="img" aria-label="Workflow mingguan affiliate">
  <circle cx="340" cy="165" r="125" fill="none" stroke="{K}" stroke-width="1.5" stroke-dasharray="4 5"/>
  <circle cx="340" cy="165" r="62" fill="{Y}" stroke="{K}" stroke-width="1.5"/>
  <text x="340" y="160" text-anchor="middle" class="t-node-s">KITARAN</text>
  <text x="340" y="178" text-anchor="middle" class="t-node-s">MINGGUAN</text>
  {_wf_node(340, 40, '1', 'Research')}
  {_wf_node(428, 77, '2', 'Pilih produk')}
  {_wf_node(465, 165, '3', 'Rancang')}
  {_wf_node(428, 253, '4', 'Rakam')}
  {_wf_node(340, 290, '5', 'Edit &amp; semak')}
  {_wf_node(252, 253, '6', 'Siar')}
  {_wf_node(215, 165, '7', 'Analisis')}
  {_wf_node(252, 77, '8', 'Ulang/ubah')}
  <text x="560" y="120" class="t-small">Isnin–Selasa:</text><text x="560" y="136" class="t-small">langkah 1–3</text>
  <text x="560" y="200" class="t-small">Rabu–Jumaat:</text><text x="560" y="216" class="t-small">langkah 4–6</text>
  <text x="40" y="160" class="t-small">Sabtu–Ahad:</text><text x="40" y="176" class="t-small">langkah 7–8</text>
</svg>""", "Rajah 12.1 — Contoh workflow mingguan affiliate (strategi penulis; sesuaikan dengan masa anda).")

# ---------------------------------------------------------------- 30-day plan
PLAN30 = """
<figure class="diagram plan30">
  <div class="wk-grid">
    <div class="wk"><div class="wk-n">MINGGU 1</div><div class="wk-d">Hari 1–7</div><div class="wk-t">Research &amp; persediaan</div><ul><li>Kelayakan &amp; pengesahan</li><li>Niche &amp; positioning</li><li>Profil &amp; bio</li></ul></div>
    <div class="wk"><div class="wk-n">MINGGU 2</div><div class="wk-d">Hari 8–14</div><div class="wk-t">Pemilihan produk &amp; perancangan</div><ul><li>Shortlist produk</li><li>Sampel &amp; analisis</li><li>Kalendar kandungan</li></ul></div>
    <div class="wk"><div class="wk-n">MINGGU 3</div><div class="wk-d">Hari 15–21</div><div class="wk-t">Produksi &amp; ujian</div><ul><li>Rakam batch</li><li>Uji hook &amp; format</li><li>Siar konsisten</li></ul></div>
    <div class="wk hl"><div class="wk-n">MINGGU 4</div><div class="wk-d">Hari 22–30</div><div class="wk-t">Analitik &amp; pengoptimuman</div><ul><li>Diagnosis funnel</li><li>Ulang pemenang</li><li>Pelan bulan 2</li></ul></div>
  </div>
  <figcaption>Rajah 14.1 — Struktur Pelan Tindakan 30 Hari.</figcaption>
</figure>"""

# ---------------------------------------------------------------- testing loop
TESTING = fig(f"""
<svg viewBox="0 0 680 140" role="img" aria-label="Kitaran ujian kreatif">
  {arrow_defs('a6')}
  <g>
    <rect x="4" y="30" width="150" height="70" rx="6" fill="{K}"/>
    <text x="79" y="60" text-anchor="middle" class="t-node-w">1 · HIPOTESIS</text>
    <text x="79" y="80" text-anchor="middle" class="t-small-w">"Hook soalan lebih baik"</text>
    <rect x="176" y="30" width="150" height="70" rx="6" fill="#fff" stroke="{K}" stroke-width="1.5"/>
    <text x="251" y="60" text-anchor="middle" class="t-node-s">2 · UBAH 1 PERKARA</text>
    <text x="251" y="80" text-anchor="middle" class="t-small">versi A vs versi B</text>
    <rect x="348" y="30" width="150" height="70" rx="6" fill="#fff" stroke="{K}" stroke-width="1.5"/>
    <text x="423" y="60" text-anchor="middle" class="t-node-s">3 · UKUR</text>
    <text x="423" y="80" text-anchor="middle" class="t-small">metrik yang sama</text>
    <rect x="520" y="30" width="150" height="70" rx="6" fill="{Y}" stroke="{K}" stroke-width="1.5"/>
    <text x="595" y="60" text-anchor="middle" class="t-node-s">4 · PUTUSKAN</text>
    <text x="595" y="80" text-anchor="middle" class="t-small">kekal · ubah · buang</text>
  </g>
  <g stroke="{K}" stroke-width="1.5" marker-end="url(#a6)">
    <line x1="156" y1="65" x2="174" y2="65"/><line x1="328" y1="65" x2="346" y2="65"/><line x1="500" y1="65" x2="518" y2="65"/>
  </g>
  <path d="M595 102 C595 132, 79 132, 79 104" fill="none" stroke="{G}" stroke-dasharray="4 4" marker-end="url(#a6)"/>
</svg>""", "Rajah 10.2 — Kitaran ujian kreatif: ubah satu pemboleh ubah pada satu masa (strategi penulis).")

# ---------------------------------------------------------------- product scoring
SCORE_BAR = """
<figure class="diagram scorebar">
  <div class="sb-row"><span class="sb-l">0–14</span><span class="sb-bar sb-1"></span><span class="sb-t">Tolak, atau simpan untuk masa depan</span></div>
  <div class="sb-row"><span class="sb-l">15–21</span><span class="sb-bar sb-2"></span><span class="sb-t">Uji kecil (1–2 video)</span></div>
  <div class="sb-row"><span class="sb-l">22–30</span><span class="sb-bar sb-3"></span><span class="sb-t">Calon utama: rancang siri kandungan</span></div>
  <figcaption>Rajah 4.1 — Tafsiran skor Kad Skor Produk (10 kriteria × 3 mata). Ambang ialah cadangan penulis, bukan piawaian rasmi.</figcaption>
</figure>"""

DIAGRAMS = {
    "cover-art": COVER_ART,
    "ecosystem": ECOSYSTEM,
    "commission-flow": COMMISSION_FLOW,
    "attribution": ATTRIBUTION,
    "chr-scale": CHR_SCALE,
    "sample-rule": SAMPLE_RULE,
    "pps": PPS,
    "funnel": FUNNEL,
    "hpsdc": HPSDC,
    "pillars": PILLARS,
    "workflow": WORKFLOW,
    "plan30": PLAN30,
    "testing": TESTING,
    "scorebar": SCORE_BAR,
}
