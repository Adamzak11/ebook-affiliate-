#!/usr/bin/env python3
"""Build marketing preview images ("isi dalam ebook") from REAL pages of the PDF.

Usage:  python3 scripts/make_previews.py
Output: marketing/*.png

Every page shown is rendered from output/TIKTOK_AFFILIATE_MASTERY_2027.pdf, so the
previews never show content that is not actually in the ebook. Page numbers are looked
up by searching the PDF text, so they stay correct after the ebook is rebuilt.
"""
import json
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "output" / "TIKTOK_AFFILIATE_MASTERY_2027.pdf"
OUT = ROOT / "marketing"
FONTS = ROOT / "assets" / "fonts"

# Page chosen by a text marker that only appears on that page (first match wins).
PAGES = {
    "cover": None,                       # page 1
    "toc": "Isi Kandungan",
    "ecosystem": "Rajah 1.1",
    "chr": "Rajah 2.2",
    "script": "Skrip contoh: Demo",
    "hpsdc": "Rajah 7.1",
    "prompt": "Analisis ulasan pembeli",
    "funnel": "Rajah 11.1",
    "workflow": "Rajah 12.1",
    "plan30": "Rajah 14.1",
    "b1": "100 Idea Content TikTok Affiliate\n",
    "b2": "Hook Berasaskan Masalah (1",
    "b3": "Problem-Solution (Templat 1",
    "b4": "Bahagian A: Dasar",
    "b5": "Lembaran Matlamat Bulanan",
    "b6": "Prompt Persediaan Akaun",
    "b7": "Tracker Video",
}


def find_pages():
    txt = subprocess.run(["pdftotext", "-layout", str(PDF), "-"], capture_output=True, text=True, check=True).stdout
    pages = txt.split("\f")
    found = {}
    for key, marker in PAGES.items():
        if marker is None:
            found[key] = 1
            continue
        hits = [i + 1 for i, p in enumerate(pages) if marker in p]
        # skip the table of contents (pages 4-5) for bonus titles
        hits = [h for h in hits if h > 5] or hits
        if not hits:
            raise SystemExit(f"marker not found: {key!r} -> {marker!r}")
        found[key] = hits[0]
    return found


def render_pages(found, tmp):
    paths = {}
    for key, n in found.items():
        base = Path(tmp) / f"{key}"
        subprocess.run(["pdftoppm", "-r", "170", "-png", "-singlefile", "-f", str(n), "-l", str(n), str(PDF), str(base)], check=True)
        paths[key] = (base.with_suffix(".png")).as_uri()
    return paths


CSS = """
@font-face { font-family: Inter; src: url('{F}/inter-latin-400-normal.woff2'); font-weight: 400; }
@font-face { font-family: Inter; src: url('{F}/inter-latin-600-normal.woff2'); font-weight: 600; }
@font-face { font-family: Inter; src: url('{F}/inter-latin-700-normal.woff2'); font-weight: 700; }
@font-face { font-family: SG; src: url('{F}/space-grotesk-latin-500-normal.woff2'); font-weight: 500; }
@font-face { font-family: SG; src: url('{F}/space-grotesk-latin-700-normal.woff2'); font-weight: 700; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { width: {W}px; height: {H}px; overflow: hidden; }
body { background: #101010; color: #fff; font-family: Inter, sans-serif; position: relative;
  background-image: linear-gradient(rgba(255,255,255,.045) 1px, transparent 1px),
                    linear-gradient(90deg, rgba(255,255,255,.045) 1px, transparent 1px);
  background-size: 54px 54px; }
.glow { position: absolute; border-radius: 50%; background: radial-gradient(circle, rgba(223,255,0,.22), rgba(223,255,0,0) 65%); pointer-events: none; }
.brand { position: absolute; top: 46px; left: 60px; font-family: SG; font-weight: 700; letter-spacing: .28em; font-size: 22px; }
.ed { position: absolute; top: 40px; right: 60px; border: 2px solid #DFFF00; color: #DFFF00; font-family: SG; font-weight: 700; letter-spacing: .2em; font-size: 18px; padding: 6px 14px; }
.kick { font-family: SG; font-weight: 700; color: #DFFF00; letter-spacing: .24em; font-size: 20px; text-transform: uppercase; }
h1 { font-family: SG; font-weight: 700; line-height: 1.16; letter-spacing: -.01em; }
.hl { background: #DFFF00; color: #101010; padding: 0 .12em; -webkit-box-decoration-break: clone; box-decoration-break: clone; }
.page { position: absolute; background: #fff; box-shadow: 0 30px 70px rgba(0,0,0,.65), 0 0 0 1px rgba(255,255,255,.08); overflow: hidden; }
.page img { width: 100%; height: 100%; object-fit: cover; object-position: top; display: block; }
.page.fade::after { content: ""; position: absolute; left: 0; right: 0; bottom: 0; height: 140px; background: linear-gradient(rgba(16,16,16,0), #101010); }
.lbl { position: absolute; font-family: SG; font-weight: 700; font-size: 19px; color: #fff; }
.lbl b { color: #101010; background: #DFFF00; padding: 2px 8px; margin-right: 8px; font-size: 16px; }
.chips { display: flex; gap: 14px; }
.chip { border: 2px solid rgba(255,255,255,.55); border-radius: 40px; padding: 10px 22px; font-family: SG; font-weight: 700; font-size: 22px; }
.chip.y { background: #DFFF00; border-color: #DFFF00; color: #101010; }
.foot { position: absolute; bottom: 40px; left: 60px; right: 60px; font-size: 17px; color: #9a9a9a; display: flex; justify-content: space-between; }
"""


def page(src, x, y, w, rot=0, crop=None, z=1, fade=False):
    """A4 page card. crop=(top_fraction, height_fraction) shows only part of the page."""
    h = w * 1.4142
    style = f"left:{x}px;top:{y}px;width:{w}px;height:{h if not crop else w*1.4142*crop[1]:.0f}px;transform:rotate({rot}deg);z-index:{z}"
    # object-position % is relative to the overflow (image height - box height)
    pos = ""
    if crop and crop[0] > 0:
        pos = f"object-position: 0 {crop[0] / (1 - crop[1]) * 100:.2f}%;"
    cls = "page fade" if fade else "page"
    return f'<div class="{cls}" style="{style}"><img src="{src}" style="{pos}"></div>'


def wrap(body, w, h):
    css = CSS.replace("{F}", FONTS.as_uri()).replace("{W}", str(w)).replace("{H}", str(h))
    return f"<!DOCTYPE html><html lang='ms'><head><meta charset='utf-8'><style>{css}</style></head><body>{body}</body></html>"


def designs(P):
    D = {}

    # 1. Grid 1:1 — six inside pages
    items = [("ecosystem", "Bab 1", "Ekosistem"), ("hpsdc", "Bab 7", "Formula Hook"), ("funnel", "Bab 11", "Diagnosis Funnel"),
             ("script", "Bab 6", "Skrip Contoh"), ("plan30", "Bab 14", "Pelan 30 Hari"), ("b2", "Bonus 2", "100 Hook BM")]
    body = '<div class="glow" style="left:600px;top:-300px;width:900px;height:900px"></div>'
    body += '<div class="brand">MR REMY</div><div class="ed">EDISI 2027</div>'
    body += '<div style="position:absolute;left:60px;top:112px"><div class="kick">Lihat isi dalam</div><h1 style="font-size:58px;margin-top:10px">TikTok Affiliate <span class="hl">Mastery</span></h1></div>'
    W, gx, gy, x0, y0 = 300, 30, 70, 60, 270
    for i, (k, tag, name) in enumerate(items):
        x = x0 + (i % 3) * (W + gx)
        y = y0 + (i // 3) * (W * 1.4142 * 0.80 + gy)
        body += page(P[k], x, y, W, crop=(0, 0.80))
        body += f'<div class="lbl" style="left:{x}px;top:{y + W*1.4142*0.80 + 14:.0f}px"><b>{tag}</b>{name}</div>'
    D["isi-ebook-grid_1080x1080"] = (wrap(body, 1080, 1080), 1080, 1080)

    # 2. Bonus 1:1 — seven bonus first pages fanned
    body = '<div class="glow" style="left:-200px;top:500px;width:900px;height:900px"></div>'
    body += '<div class="brand">MR REMY</div><div class="ed">EDISI 2027</div>'
    body += '<div style="position:absolute;left:60px;top:112px"><div class="kick">Termasuk</div><h1 style="font-size:64px;margin-top:10px"><span class="hl">7 Bonus</span> sedia guna</h1></div>'
    keys = ["b1", "b2", "b3", "b4", "b5", "b6", "b7"]
    for i, k in enumerate(keys):
        x = 50 + i * 112
        rot = -9 + i * 3
        body += page(P[k], x, 320 + abs(i - 3) * 14, 290, rot=rot, crop=(0, 0.92), z=i)
    names = ["100 Idea Content", "100 Hook BM", "30 Skrip Templat", "Research Checklist", "Planner 30 Hari", "AI Prompt", "Performance Tracker"]
    body += '<div style="position:absolute;left:60px;right:60px;bottom:52px;display:flex;flex-wrap:wrap;gap:10px 12px">'
    body += "".join(f'<div class="chip" style="font-size:19px;padding:8px 16px">{n}</div>' for n in names) + "</div>"
    D["bonus-ebook_1080x1080"] = (wrap(body, 1080, 1080), 1080, 1080)

    # 3. Open spread 4:5 — two inside pages side by side
    body = '<div class="glow" style="left:140px;top:300px;width:900px;height:900px"></div>'
    body += '<div class="brand">MR REMY</div><div class="ed">EDISI 2027</div>'
    body += '<div style="position:absolute;left:60px;top:112px"><div class="kick">Contoh halaman</div><h1 style="font-size:56px;margin-top:10px">Bukan teori kosong.<br><span class="hl">Contoh, skrip &amp; rajah.</span></h1></div>'
    body += page(P["hpsdc"], 62, 360, 474) + page(P["script"], 544, 360, 474)
    body += '<div style="position:absolute;left:539px;top:360px;width:10px;height:670px;background:linear-gradient(90deg,rgba(0,0,0,.25),rgba(0,0,0,0),rgba(0,0,0,.25));z-index:5"></div>'
    body += '<div style="position:absolute;left:60px;bottom:120px" class="chips"><div class="chip y">14 Bab</div><div class="chip">7 Bonus</div><div class="chip">Pelan 30 Hari</div></div>'
    body += '<div class="foot"><span>Halaman sebenar daripada ebook</span><span>Bahasa Melayu · PDF A4</span></div>'
    D["isi-ebook-spread_1080x1350"] = (wrap(body, 1080, 1350), 1080, 1350)

    # 4. Story 9:16 — cover with cascading inside pages
    body = '<div class="glow" style="left:200px;top:700px;width:1100px;height:1100px"></div>'
    body += '<div class="brand" style="top:70px">MR REMY</div><div class="ed" style="top:64px">EDISI 2027</div>'
    body += '<div style="position:absolute;left:60px;top:170px"><div class="kick">Apa yang anda dapat</div><h1 style="font-size:76px;margin-top:14px">Isi lengkap<br>dalam <span class="hl">satu ebook</span></h1></div>'
    stack = [("b7", 600, 1060, 8), ("plan30", 540, 960, 5), ("funnel", 470, 860, 2), ("hpsdc", 400, 760, -1), ("ecosystem", 330, 660, -4)]
    for z, (k, x, y, r) in enumerate(stack):
        body += page(P[k], x, y, 420, rot=r, z=z)
    body += page(P["cover"], 60, 560, 470, rot=-6, z=10)
    body += '<div style="position:absolute;left:60px;bottom:150px;z-index:20" class="chips"><div class="chip y">14 Bab</div><div class="chip">7 Bonus</div><div class="chip">Pelan 30 Hari</div></div>'
    body += '<div class="foot" style="bottom:80px;z-index:20"><span>Bahasa Melayu · PDF A4</span><span>Berasaskan sumber rasmi</span></div>'
    D["isi-ebook-story_1080x1920"] = (wrap(body, 1080, 1920), 1080, 1920)

    # 5. Landing banner 16:9 — cover + fanned inside pages
    body = '<div class="glow" style="left:900px;top:-200px;width:1100px;height:1100px"></div>'
    body += '<div class="brand">MR REMY</div>'
    body += '<div style="position:absolute;left:60px;top:230px;width:640px"><div class="kick">Panduan premium · Bahasa Melayu</div><h1 style="font-size:70px;margin-top:16px">TikTok Affiliate<br><span class="hl">Mastery</span></h1><p style="font-size:26px;color:#cfcfcf;margin-top:26px;line-height:1.45">Dari research produk hingga skrip, analytics dan compliance. Disusun untuk beginner di Malaysia.</p><div class="chips" style="margin-top:40px"><div class="chip y">14 Bab</div><div class="chip">7 Bonus</div><div class="chip">Pelan 30 Hari</div></div></div>'
    for z, (k, x, y, r) in enumerate([("b3", 1460, 250, 10), ("plan30", 1360, 210, 6), ("hpsdc", 1250, 180, 2), ("ecosystem", 1140, 160, -2)]):
        body += page(P[k], x, y, 400, rot=r, z=z)
    body += page(P["cover"], 820, 150, 440, rot=-5, z=10)
    D["isi-ebook-banner_1920x1080"] = (wrap(body, 1920, 1080), 1920, 1080)

    # 6. Carousel 4:5 — one slide per highlight (top part of page, zoomed)
    slides = [
        ("toc", "Isi Kandungan", "14 bab, dari asas hingga pelan tindakan", (0, 0.62)),
        ("ecosystem", "Bab 1 · Ekosistem", "Faham cara komisen dijana sebelum mula", (0, 0.62)),
        ("chr", "Bab 2 · Kesihatan Akaun", "CHR & PPS dijelaskan dengan data rasmi", (0.40, 0.52)),
        ("hpsdc", "Bab 7 · Formula Hook", "Hook → Problem → Solution → Demo → CTA", (0.36, 0.62)),
        ("funnel", "Bab 11 · Analytics", "Kenal pasti di mana penonton berhenti", (0, 0.62)),
        ("plan30", "Bab 14 · Pelan 30 Hari", "Objektif, aktiviti, hasil & checklist setiap hari", (0, 0.62)),
        ("b6", "Bonus 6 · AI Prompt", "Prompt sedia salin untuk ChatGPT & Claude", (0, 0.62)),
        ("b7", "Bonus 7 · Tracker", "Jejak prestasi dengan formula spreadsheet", (0, 0.62)),
    ]
    for i, (k, title, sub, crop) in enumerate(slides, 1):
        body = '<div class="glow" style="left:500px;top:700px;width:900px;height:900px"></div>'
        body += f'<div class="brand">MR REMY</div><div class="ed">{i}/{len(slides)}</div>'
        body += f'<div style="position:absolute;left:60px;top:116px;right:60px"><div class="kick">{title}</div><h1 style="font-size:46px;margin-top:12px">{sub}</h1></div>'
        body += page(P[k], 90, 330, 900, crop=crop, fade=True)
        body += '<div class="foot" style="z-index:4"><span>Halaman sebenar · TikTok Affiliate Mastery</span><span>Edisi 2027</span></div>'
        D[f"carousel-{i:02d}_1080x1350"] = (wrap(body, 1080, 1350), 1080, 1350)
    return D


SHOT_JS = """
const { chromium } = require('playwright');
const jobs = JSON.parse(require('fs').readFileSync(process.argv[2], 'utf8'));
(async () => {
  const browser = await chromium.launch();
  for (const j of jobs) {
    const page = await browser.newPage({ viewport: { width: j.w, height: j.h }, deviceScaleFactor: 1 });
    await page.goto(j.html, { waitUntil: 'load' });
    await page.evaluate(() => document.fonts.ready);
    await page.screenshot({ path: j.out });
    await page.close();
  }
  await browser.close();
})();
"""


def main():
    OUT.mkdir(exist_ok=True)
    found = find_pages()
    print("pages used:", json.dumps(found))
    with tempfile.TemporaryDirectory() as tmp:
        P = render_pages(found, tmp)
        jobs = []
        for name, (html, w, h) in designs(P).items():
            f = Path(tmp) / f"{name}.html"
            f.write_text(html, encoding="utf-8")
            jobs.append({"html": f.as_uri(), "w": w, "h": h, "out": str(OUT / f"{name}.png")})
        (Path(tmp) / "jobs.json").write_text(json.dumps(jobs))
        (Path(tmp) / "shot.js").write_text(SHOT_JS)
        subprocess.run(["node", str(Path(tmp) / "shot.js"), str(Path(tmp) / "jobs.json")], check=True, cwd=ROOT)
    for j in jobs:
        print("wrote", Path(j["out"]).relative_to(ROOT))


if __name__ == "__main__":
    main()
