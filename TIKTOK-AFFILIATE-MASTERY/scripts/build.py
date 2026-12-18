#!/usr/bin/env python3
"""Build TIKTOK AFFILIATE MASTERY ebook: Markdown -> HTML -> PDF (2-pass for TOC page numbers).

Usage:  python3 scripts/build.py            # build HTML + PDF
        python3 scripts/build.py --html     # build HTML only
"""
import html
import json
import pathlib
import re
import subprocess
import sys

import markdown

from diagrams import DIAGRAMS

ROOT = pathlib.Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
SRC = ROOT / "src"
OUT = ROOT / "output"
PDF_NAME = "TIKTOK_AFFILIATE_MASTERY_2027.pdf"
SOURCES_MD = ROOT / "research" / "research_sources.md"

MD_EXT = ["tables", "attr_list", "md_in_html", "fenced_code", "sane_lists"]

BOX_TYPES = {
    "tip": "Tip Praktikal",
    "note": "Nota",
    "warn": "Amaran",
    "policy": "Dasar Rasmi",
    "example": "Contoh",
    "key": "Intipati",
    "myth": "Mitos vs Realiti",
    "unverified": "Belum Dapat Disahkan",
    "ai": "Prompt AI",
}


# --------------------------------------------------------------------------- utils
def parse_front_matter(text):
    meta = {}
    if text.startswith("---"):
        _, fm, body = text.split("---", 2)
        for line in fm.strip().splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
        return meta, body
    return meta, text


def slug(s):
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def parse_sources():
    """Read research_sources.md tables -> list of dicts (single source of truth for references)."""
    rows = []
    section = None
    for line in SOURCES_MD.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
        m = re.match(r"^\|\s*(S\d+)\s*\|(.+)$", line)
        if m:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            rows.append({
                "id": cells[0], "title": cells[1], "date": cells[2],
                "url": cells[3], "use": cells[4] if len(cells) > 4 else "",
                "section": section,
            })
    return rows


# --------------------------------------------------------------------------- preprocessing
def lines_html(n):
    return '<div class="ws-lines">' + '<div class="ws-line"></div>' * int(n) + "</div>"


def preprocess(md):
    """Custom block syntax -> HTML that md_in_html understands."""
    out = []
    lines = md.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        m = re.match(r"^:::(\w+)\s*(.*)$", line)
        if m and m.group(1) != "":
            kind, title = m.group(1), m.group(2).strip()
            # collect until closing ::: (no nesting)
            body = []
            i += 1
            while i < len(lines) and lines[i].strip() != ":::":
                body.append(lines[i])
                i += 1
            inner = "\n".join(body)
            out.append(render_block(kind, title, inner))
            i += 1
            continue
        m = re.match(r"^\{\{diagram:([\w-]+)\}\}\s*$", line)
        if m:
            name = m.group(1)
            if name not in DIAGRAMS:
                raise SystemExit(f"Unknown diagram: {name}")
            out.append("\n" + DIAGRAMS[name].strip() + "\n")
            i += 1
            continue
        m = re.match(r"^\{\{lines:(\d+)\}\}\s*$", line)
        if m:
            out.append("\n" + lines_html(m.group(1)) + "\n")
            i += 1
            continue
        if line.strip() == "{{pagebreak}}":
            out.append('\n<div class="pagebreak"></div>\n')
            i += 1
            continue
        out.append(line)
        i += 1
    return "\n".join(out)


def render_block(kind, title, inner):
    inner_pre = preprocess(inner)  # allow diagrams/lines inside blocks
    if kind == "cols":
        return f'\n<div class="cols-2" markdown="1">\n\n{inner_pre}\n\n</div>\n'
    if kind == "cols3":
        return f'\n<div class="cols-3" markdown="1">\n\n{inner_pre}\n\n</div>\n'
    if kind == "keep":
        return f'\n<div class="keep" markdown="1">\n\n{inner_pre}\n\n</div>\n'
    if kind == "day":
        num, _, ttl = title.partition("|")
        return (
            f'\n<div class="day-card" markdown="1">\n'
            f'<div class="day-head"><span class="day-num">HARI {html.escape(num.strip())}</span>'
            f'<span class="day-title">{html.escape(ttl.strip())}</span></div>\n\n'
            f"{inner_pre}\n\n</div>\n"
        )
    if kind == "script":
        return (
            f'\n<div class="script-card" markdown="1">\n'
            f'<div class="script-head">{html.escape(title)}</div>\n\n{inner_pre}\n\n</div>\n'
        )
    if kind == "prompt":
        return (
            f'\n<div class="prompt-card" markdown="1">\n'
            f'<div class="prompt-head"><span class="prompt-tag">PROMPT</span>{html.escape(title)}</div>\n\n'
            f"{inner_pre}\n\n</div>\n"
        )
    label = BOX_TYPES.get(kind)
    if label is None:
        raise SystemExit(f"Unknown block type: {kind}")
    ttl = f'<span class="box-sub">{html.escape(title)}</span>' if title else ""
    return (
        f'\n<div class="box box-{kind}" markdown="1">\n'
        f'<div class="box-title"><span class="box-label">{label}</span>{ttl}</div>\n\n'
        f"{inner_pre}\n\n</div>\n"
    )


# --------------------------------------------------------------------------- postprocessing
CITE_RE = re.compile(r"\[(S\d+(?:\s*,\s*S\d+)*)\]")


def postprocess(h, chnum=None):
    # citations [S4] / [S4, S5]
    def cite(m):
        ids = [x.strip() for x in m.group(1).split(",")]
        links = ", ".join(f'<a class="cite" href="#ref-{i}">{i}</a>' for i in ids)
        return f'<span class="cites">[{links}]</span>'

    h = CITE_RE.sub(cite, h)
    # checklist items
    h = re.sub(r"<li>\s*(?:<p>)?\[ \]\s*", '<li class="check"><span class="cb"></span>', h)
    h = re.sub(r"<li>\s*(?:<p>)?\[x\]\s*", '<li class="check done"><span class="cb on"></span>', h)
    h = re.sub(r"<ul>(\s*<li class=\"check)", r'<ul class="checklist">\1', h)
    # wrap tables
    def wrap_table(m):
        t = m.group(0)
        cells = re.findall(r"<td[^>]*>(.*?)</td>", t, re.S)
        empty = sum(1 for c in cells if not c.strip())
        cls = "tbl"
        if cells and empty * 2 >= len(cells):  # fill-in worksheet table
            cls += " ws"
            first = re.search(r"<th[^>]*>(.*?)</th>", t, re.S)
            if first and first.group(1).strip() in ("#", "Hari"):
                cls += " ws-num"
        return f'<div class="{cls}">{t}</div>'

    h = re.sub(r"<table>.*?</table>", wrap_table, h, flags=re.S)
    # number h2 within chapter, give ids
    if chnum is not None:
        counter = {"n": 0}

        def h2(m):
            counter["n"] += 1
            txt = m.group(1)
            hid = f"b{chnum}-{counter['n']}"
            return (f'<h2 id="{hid}"><span class="h2-num">{chnum}.{counter["n"]}</span>'
                    f'<span class="h2-txt">{txt}</span></h2>')

        h = re.sub(r"<h2>(.*?)</h2>", h2, h)
    return h


def h2_titles(md_body):
    titles = []
    in_code = False
    for line in md_body.splitlines():
        if line.startswith("```"):
            in_code = not in_code
        if not in_code and line.startswith("## "):
            titles.append(line[3:].strip())
    return titles


def md_to_html(text):
    return markdown.markdown(text, extensions=MD_EXT, output_format="html5")


def inline_md(text):
    h = md_to_html(text)
    return re.sub(r"^<p>|</p>$", "", h.strip())


# --------------------------------------------------------------------------- pages
BOLT = ('<svg class="bolt" viewBox="0 0 24 32" aria-hidden="true">'
        '<path d="M14 0 L2 18 H11 L9 32 L22 12 H13 Z"/></svg>')


def cover_page():
    return f"""
<section class="cover" id="cover">
  <div class="cover-grid"></div>
  {DIAGRAMS['cover-art']}
  <div class="cover-top">
    <div class="brand">{BOLT}<span>MAMATKILAT</span></div>
    <div class="edition">EDISI 2027</div>
  </div>
  <div class="cover-main">
    <div class="cover-eyebrow">PANDUAN PREMIUM · BAHASA MELAYU</div>
    <h1 class="cover-title"><span>TIKTOK</span><span>AFFILIATE</span><span class="hl">MASTERY</span></h1>
    <p class="cover-tag">From Zero to Content That Converts</p>
    <p class="cover-sub">Panduan Lengkap Membina Strategi TikTok Affiliate di Malaysia</p>
  </div>
  <div class="cover-bottom">
    <div class="cover-pills"><span>14 Bab</span><span>7 Bonus</span><span>Pelan 30 Hari</span><span>Berasaskan Sumber Rasmi</span></div>
    <div class="cover-note">Dirujuk kepada dokumentasi rasmi TikTok Shop Malaysia &amp; garis panduan Malaysia · Disemak 18 Disember 2026</div>
  </div>
</section>"""


def copyright_page():
    return f"""
<section class="front copyright" id="hak-cipta">
  <div class="front-inner">
    <div class="brand dark">{BOLT}<span>MAMATKILAT</span></div>
    <h2 class="front-h">TikTok Affiliate Mastery</h2>
    <p class="front-lead">From Zero to Content That Converts<br>Panduan Lengkap Membina Strategi TikTok Affiliate di Malaysia</p>
    <dl class="meta">
      <dt>Edisi</dt><dd>2027 (Edisi Pertama)</dd>
      <dt>Penerbit</dt><dd>MAMATKILAT</dd>
      <dt>Bahasa</dt><dd>Bahasa Melayu Malaysia</dd>
      <dt>Tarikh semakan fakta</dt><dd>18 Disember 2026</dd>
      <dt>Format</dt><dd>PDF digital, saiz A4</dd>
    </dl>
    <p>Hak cipta &copy; 2026 MAMATKILAT. Hak cipta terpelihara. Tiada bahagian daripada penerbitan ini boleh diterbitkan semula, disimpan dalam sistem dapatan semula, atau dipindahkan dalam apa-apa bentuk atau dengan apa-apa cara, sama ada elektronik, mekanikal, fotokopi, rakaman atau sebaliknya, tanpa kebenaran bertulis daripada penerbit, kecuali petikan ringkas untuk tujuan ulasan.</p>
    <p>Pembeli dibenarkan mencetak salinan untuk kegunaan peribadi. Pengedaran semula, penjualan semula atau perkongsian fail ini secara awam adalah dilarang.</p>
    <p><strong>Tanda dagangan.</strong> TikTok, TikTok Shop dan nama berkaitan ialah tanda dagangan pemilik masing-masing. Ebook ini ialah penerbitan bebas oleh MAMATKILAT. Ia <strong>tidak bergabung dengan, ditaja atau disahkan oleh TikTok, ByteDance atau mana-mana entiti berkaitan</strong>. Nama fungsi platform digunakan semata-mata untuk tujuan penerangan.</p>
    <p><strong>Tiada tangkapan skrin antara muka TikTok digunakan.</strong> Semua rajah dalam ebook ini ialah ilustrasi konsep yang dihasilkan oleh MAMATKILAT dan tidak mewakili paparan sebenar aplikasi.</p>
    <p><strong>Fon:</strong> Inter, Space Grotesk dan JetBrains Mono (SIL Open Font License 1.1).</p>
  </div>
</section>"""


def disclaimer_page():
    return """
<section class="front disclaimer" id="penafian">
  <div class="front-inner">
    <div class="front-kicker">SEBELUM ANDA MULA</div>
    <h2 class="front-h">Penafian &amp; Cara Membaca Ebook Ini</h2>
    <div class="disc-grid">
      <div class="disc-item"><h3>Tiada jaminan pendapatan</h3><p>Ebook ini tidak menjanjikan sebarang jumlah jualan, komisen atau pendapatan. Hasil setiap pencipta bergantung pada banyak faktor di luar kawalan penulis, termasuk produk, pasaran, kualiti kandungan, konsistensi dan perubahan platform. Tiada strategi dalam ebook ini dijamin meningkatkan jualan.</p></div>
      <div class="disc-item"><h3>Dasar platform berubah</h3><p>Semua dasar, syarat kelayakan, kadar dan nama fungsi TikTok Shop dirujuk kepada dokumentasi rasmi yang diakses pada <strong>18 Disember 2026</strong>. TikTok boleh mengubahnya pada bila-bila masa. Sentiasa semak semula dalam aplikasi dan di Seller University sebelum membuat keputusan.</p></div>
      <div class="disc-item"><h3>Bukan nasihat undang-undang atau cukai</h3><p>Bahagian berkaitan undang-undang, cukai dan e-invois hanyalah panduan umum. Dapatkan nasihat profesional (peguam, perunding cukai, LHDN) untuk situasi anda.</p></div>
      <div class="disc-item"><h3>Contoh adalah rekaan</h3><p>Semua contoh produk, skrip, nama dan angka dalam jadual latihan ialah <strong>rekaan untuk tujuan pembelajaran</strong>. Ia bukan data sebenar dan bukan penanda aras rasmi.</p></div>
    </div>
    <h3 class="front-h3">Cara membezakan fakta dan strategi</h3>
    <table class="legend">
      <tr><td><span class="lg lg-policy">DASAR RASMI</span></td><td>Kotak ini mengandungi maklumat daripada sumber rasmi. Kod seperti <span class="cites">[<a class="cite" href="#ref-S4">S4</a>]</span> merujuk kepada senarai Rujukan di hujung ebook. Klik kod untuk melompat ke sumber.</td></tr>
      <tr><td><span class="lg lg-tip">TIP PRAKTIKAL</span></td><td>Strategi dan pendapat penulis berdasarkan amalan pemasaran kandungan. Ia <strong>bukan</strong> dasar TikTok.</td></tr>
      <tr><td><span class="lg lg-unv">BELUM DISAHKAN</span></td><td>Maklumat yang tidak dapat disahkan dengan sumber rasmi semasa penyelidikan. Semak sendiri sebelum bergantung padanya.</td></tr>
      <tr><td><span class="lg lg-warn">AMARAN</span></td><td>Perkara yang boleh menyebabkan pelanggaran dasar atau tindakan terhadap akaun.</td></tr>
    </table>
  </div>
</section>"""


def toc_page(entries):
    items = []
    for e in entries:
        subs = ""
        if e.get("subs"):
            subs = '<div class="toc-subs">' + " · ".join(html.escape(s) for s in e["subs"]) + "</div>"
        items.append(
            f'<li class="toc-item toc-{e["kind"]}"><a href="#{e["id"]}">'
            f'<span class="toc-num">{e["label"]}</span>'
            f'<span class="toc-title">{html.escape(e["title"])}</span>'
            f'<span class="toc-dots"></span>'
            f'<span class="toc-page" data-target="{e["id"]}">{e.get("page", "00")}</span></a>{subs}</li>'
        )
    return f"""
<section class="toc" id="kandungan">
  <div class="front-kicker">KANDUNGAN</div>
  <h2 class="toc-h">Isi Kandungan</h2>
  <ol class="toc-list">{''.join(items)}</ol>
</section>"""


def divider(num_label, title, kicker, subs, anchor, kind="BAB"):
    lis = "".join(f"<li>{html.escape(s)}</li>" for s in subs)
    return f"""
<section class="divider" id="{anchor}">
  <div class="div-grid"></div>
  <div class="div-top"><span class="div-label">{kind}</span><span class="div-brand">{BOLT}MAMATKILAT</span></div>
  <div class="div-num">{num_label}</div>
  <h1 class="div-title">{html.escape(title)}</h1>
  <p class="div-kicker">{html.escape(kicker)}</p>
  <div class="div-in"><div class="div-in-label">Dalam bahagian ini</div><ol>{lis}</ol></div>
  <div class="div-foot">TikTok Affiliate Mastery · Edisi 2027</div>
</section>"""


def references_section(sources):
    groups = {}
    for s in sources:
        groups.setdefault(s["section"], []).append(s)
    parts = []
    for sec, rows in groups.items():
        sec_title = re.sub(r"^[A-Z]\.\s*", "", sec)
        lis = []
        for s in rows:
            url = s["url"]
            lis.append(
                f'<li id="ref-{s["id"]}"><span class="ref-id">{s["id"]}</span>'
                f'<div class="ref-body"><div class="ref-title">{html.escape(s["title"])}</div>'
                f'<div class="ref-meta">{html.escape(s["date"])} · Diakses 18 Disember 2026</div>'
                f'<a class="ref-url" href="{html.escape(url)}">{html.escape(url)}</a></div></li>'
            )
        parts.append(f'<h3 class="ref-group">{html.escape(sec_title)}</h3><ol class="refs">{"".join(lis)}</ol>')
    return f"""
<section class="references chapter" id="rujukan">
  <div class="front-kicker">RUJUKAN</div>
  <h2 class="ref-h">Senarai Rujukan</h2>
  <p class="ref-intro">Semua sumber di bawah diakses pada <strong>18 Disember 2026</strong>. Tarikh "dikemas kini" ialah tarikh yang dipaparkan pada halaman sumber. Halaman TikTok Shop Malaysia dipaparkan dalam Bahasa Melayu. Klik URL untuk membuka sumber. Log penuh dakwaan dan status pengesahan disediakan dalam fail <em>fact_check.md</em> projek ini.</p>
  {''.join(parts)}
</section>"""


def closing_page():
    return f"""
<section class="closing" id="penutup">
  <div class="div-grid"></div>
  <div class="closing-inner">
    <div class="brand">{BOLT}<span>MAMATKILAT</span></div>
    <h2 class="closing-h">Mula kecil.<br>Uji dengan jujur.<br><span class="hl">Ulang yang berkesan.</span></h2>
    <p class="closing-p">Affiliate yang bertahan lama bukan yang paling bising. Mereka ialah pencipta yang paling dipercayai. Gunakan pelan 30 hari, rekod data anda, patuhi dasar, dan biarkan kandungan yang jujur bekerja untuk anda.</p>
    <div class="closing-steps">
      <div><span>01</span>Buka Bab 14 dan mulakan Hari 1</div>
      <div><span>02</span>Cetak Content Planner &amp; Tracker</div>
      <div><span>03</span>Semak dasar rasmi setiap bulan</div>
    </div>
    <div class="closing-foot">TikTok Affiliate Mastery · Edisi 2027 · &copy; 2026 MAMATKILAT</div>
  </div>
</section>"""


# --------------------------------------------------------------------------- assemble
def build_html(page_map=None):
    page_map = page_map or {}
    sources = parse_sources()
    source_ids = {s["id"] for s in sources}

    chapters = sorted(CONTENT.glob("chapter_*.md"))
    bonuses = sorted(CONTENT.glob("bonus_*.md"))

    body_parts = []
    toc_entries = []

    for f in chapters:
        meta, body = parse_front_matter(f.read_text(encoding="utf-8"))
        n = int(meta["num"])
        anchor = f"bab-{n}"
        subs = h2_titles(body)
        html_body = postprocess(md_to_html(preprocess(body)), chnum=n)
        body_parts.append(divider(f"{n:02d}", meta["title"], meta.get("kicker", ""), subs, anchor))
        body_parts.append(f'<section class="chapter" data-ch="{n}">{html_body}</section>')
        toc_entries.append({"kind": "ch", "label": f"{n:02d}", "title": meta["title"], "id": anchor,
                            "subs": subs, "page": page_map.get(anchor, "00")})

    # bonus part
    bonus_meta = []
    for f in bonuses:
        meta, body = parse_front_matter(f.read_text(encoding="utf-8"))
        bonus_meta.append((meta, body))
    body_parts.append(divider("B", "Bonus Eksklusif", "Tujuh alat siap guna untuk mempercepat kerja anda setiap hari.",
                              [f"Bonus {m['num']}: {m['title']}" for m, _ in bonus_meta], "bonus", kind="BONUS"))
    toc_entries.append({"kind": "part", "label": "B", "title": "Bonus Eksklusif", "id": "bonus",
                        "page": page_map.get("bonus", "00")})
    for meta, body in bonus_meta:
        n = int(meta["num"])
        anchor = f"bonus-{n}"
        html_body = postprocess(md_to_html(preprocess(body)))
        body_parts.append(
            f'<section class="chapter bonus" id="{anchor}">'
            f'<div class="bonus-head"><span class="bonus-tag">BONUS {n}</span>'
            f'<h1 class="bonus-title">{html.escape(meta["title"])}</h1>'
            f'<p class="bonus-kicker">{html.escape(meta.get("kicker", ""))}</p></div>'
            f"{html_body}</section>")
        toc_entries.append({"kind": "bonus", "label": f"B{n}", "title": meta["title"], "id": anchor,
                            "page": page_map.get(anchor, "00")})

    body_parts.append(references_section(sources))
    toc_entries.append({"kind": "part", "label": "R", "title": "Senarai Rujukan", "id": "rujukan",
                        "page": page_map.get("rujukan", "00")})
    body_parts.append(closing_page())

    doc = f"""<!DOCTYPE html>
<html lang="ms">
<head>
<meta charset="utf-8">
<title>TikTok Affiliate Mastery — Edisi 2027 | MAMATKILAT</title>
<meta name="author" content="MAMATKILAT">
<meta name="description" content="Panduan Lengkap Membina Strategi TikTok Affiliate di Malaysia">
<link rel="stylesheet" href="../design/styles.css">
</head>
<body>
{cover_page()}
{copyright_page()}
{disclaimer_page()}
{toc_page(toc_entries)}
{''.join(body_parts)}
</body>
</html>"""

    # validate citations
    used = set(re.findall(r'href="#ref-(S\d+)"', doc))
    missing = used - source_ids
    if missing:
        raise SystemExit(f"Citations without source: {sorted(missing)}")
    SRC.mkdir(exist_ok=True)
    (SRC / "ebook.html").write_text(doc, encoding="utf-8")
    return [e["id"] for e in toc_entries]


def render(pdf_path):
    subprocess.run(["node", str(ROOT / "scripts" / "render.js"), str(SRC / "ebook.html"), str(pdf_path)], check=True)


def read_dest_pages(pdf_path, ids):
    from pypdf import PdfReader
    r = PdfReader(str(pdf_path))
    page_index = {p.indirect_reference.idnum: i + 1 for i, p in enumerate(r.pages)}
    out = {}
    for name, dest in r.named_destinations.items():
        key = name.lstrip("/")
        try:
            out[key] = page_index[dest.page.idnum]
        except Exception:
            pass
    missing = [i for i in ids if i not in out]
    if missing:
        raise SystemExit(f"No PDF destination for: {missing}")
    return {i: out[i] for i in ids}, len(r.pages)


def set_metadata(pdf_path):
    from pypdf import PdfReader, PdfWriter
    r = PdfReader(str(pdf_path))
    w = PdfWriter(clone_from=r)
    w.add_metadata({
        "/Title": "TikTok Affiliate Mastery — Edisi 2027",
        "/Author": "MAMATKILAT",
        "/Subject": "Panduan Lengkap Membina Strategi TikTok Affiliate di Malaysia",
        "/Keywords": "TikTok Affiliate, TikTok Shop Malaysia, content marketing, MAMATKILAT",
    })
    w.page_mode = "/UseOutlines"
    with open(pdf_path, "wb") as fh:
        w.write(fh)


def main():
    ids = build_html()
    if "--html" in sys.argv:
        print("HTML built:", SRC / "ebook.html")
        return
    OUT.mkdir(exist_ok=True)
    tmp = OUT / "_pass1.pdf"
    render(tmp)
    pages, total = read_dest_pages(tmp, ids)
    build_html(pages)
    final = OUT / PDF_NAME
    render(final)
    pages2, total2 = read_dest_pages(final, ids)
    if pages2 != pages:
        # one more pass if pagination shifted
        build_html(pages2)
        render(final)
        pages3, total2 = read_dest_pages(final, ids)
        if pages3 != pages2:
            raise SystemExit("TOC page numbers unstable between passes")
        pages2 = pages3
    tmp.unlink(missing_ok=True)
    set_metadata(final)
    (OUT / "page_map.json").write_text(json.dumps(pages2, indent=2), encoding="utf-8")
    print(f"PDF built: {final}  ({total2} pages)")
    print(json.dumps(pages2))


if __name__ == "__main__":
    main()
