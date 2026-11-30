"""Story IG @enjidigital (1080x1920), gaya sama dengan feed (biru + oranye).

Pemakaian:
  FONTSOURCE=.../node_modules/@fontsource/ python3 render_story.py repost <feed.png> <out.png> "<label atas>"
      -> story pengumuman postingan feed hari ini (gambar feed di tengah).
  FONTSOURCE=... python3 render_story.py design <out.png>
      -> story desain sendiri; salin file ini, ubah isi DESIGN di bawah.
Zona aman: jangan taruh teks penting di 250 px teratas & 300 px terbawah (tertutup UI Instagram).
"""
import base64, os, sys
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
FS = os.environ.get('FONTSOURCE', 'node_modules/@fontsource/')
def b64(p): return base64.b64encode(open(p, 'rb').read()).decode()
FONTS = f"""
@font-face{{font-family:Anton;src:url(data:font/woff2;base64,{b64(FS+'anton/files/anton-latin-400-normal.woff2')})}}
@font-face{{font-family:Oswald;font-weight:700;src:url(data:font/woff2;base64,{b64(FS+'oswald/files/oswald-latin-700-normal.woff2')})}}
@font-face{{font-family:PoppinsX;font-weight:800;src:url(data:font/woff2;base64,{b64(FS+'poppins/files/poppins-latin-800-normal.woff2')})}}
"""
LOGO = f'<img class="logo" src="data:image/png;base64,{b64(os.path.join(HERE, "logo_white.png"))}">'
CSS = FONTS + """
*{margin:0;padding:0;box-sizing:border-box}
:root{--y:#FF8A1F;--r:#1176BD;--ink:#0A1F38}
html,body{width:1080px;height:1920px}
body{font-family:sans-serif;color:#fff;overflow:hidden;position:relative;
 background:radial-gradient(ellipse 85% 45% at 50% 20%,#1E6BB0 0%,transparent 70%),linear-gradient(180deg,#123A66 0%,#0C2747 55%,#071628 100%)}
.logo{position:absolute;top:250px;left:50%;transform:translateX(-50%);height:100px}
h1{font-family:Anton;font-weight:400;text-transform:uppercase;line-height:1;letter-spacing:1px}
.y{color:var(--y)}
.circ{position:absolute;border-radius:50%;background:linear-gradient(135deg,#2B9BEB,#1176BD)}
.cta{position:absolute;left:90px;right:90px;bottom:330px;background:#fff;color:var(--ink);border-radius:24px;padding:26px 30px;text-align:center}
.cta b{display:block;font-family:Oswald;font-weight:700;font-size:40px;text-transform:uppercase}
.cta span{font-size:30px;font-weight:600}
.tag{font-family:PoppinsX;font-weight:800;font-size:44px}
"""
CTA = '<div class="cta"><b>Chat WhatsApp <span style="color:#FF8A1F;font-family:Oswald;font-size:40px">0831-9941-4744</span></b><span>www.enjidigital.com · @enjidigital</span></div>'

def repost(feed, label):
    return f"""
<div class="circ" style="width:420px;height:420px;right:-170px;top:120px"></div>
<div class="circ" style="width:260px;height:260px;left:-110px;bottom:520px"></div>
<div style="position:absolute;top:370px;left:0;right:0;text-align:center">
  <div style="display:inline-block;background:var(--y);color:var(--ink);font-family:Oswald;font-weight:700;font-size:38px;letter-spacing:3px;padding:10px 28px;border-radius:12px">{label}</div>
</div>
<img src="data:image/png;base64,{b64(feed)}" style="position:absolute;left:120px;top:490px;width:840px;height:1050px;border-radius:28px;box-shadow:0 40px 80px rgba(0,0,0,.5)">
<div style="position:absolute;left:0;right:0;bottom:300px;text-align:center;font-family:Oswald;font-weight:700;font-size:44px;text-transform:uppercase">Cek postingan terbaru di <span class="y">feed</span> 👆</div>
"""

# Contoh story desain sendiri — ganti isinya setiap run.
DESIGN = f"""
<div class="circ" style="width:420px;height:420px;right:-170px;top:140px"></div>
<div class="circ" style="width:240px;height:240px;left:-100px;top:1150px"></div>
{LOGO}
<div style="position:absolute;top:440px;left:90px;right:90px">
  <div style="font-family:Oswald;font-weight:700;font-size:36px;letter-spacing:4px;color:var(--y)">TAHUKAH ANDA?</div>
  <h1 style="font-size:120px;margin-top:14px">Judul story<br><span class="y">kata kunci</span></h1>
  <p style="font-size:38px;line-height:1.45;color:#E6E9F2;margin-top:34px">Teks pendukung singkat, 1–3 kalimat.</p>
</div>
{CTA}
"""

def render(body, out):
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.set_content(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>")
        pg.wait_for_timeout(500)
        pg.screenshot(path=out)
        b.close()
    print("ok", out)

if __name__ == "__main__":
    if sys.argv[1] == "repost":
        render(repost(sys.argv[2], sys.argv[4] if len(sys.argv) > 4 else "POSTINGAN BARU"), sys.argv[3])
    else:
        render(DESIGN, sys.argv[2])
