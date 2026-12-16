import asyncio
from playwright.async_api import async_playwright

BASE = """<html><head><style>
*{margin:0;padding:0;box-sizing:border-box}
body{width:1200px;height:630px;overflow:hidden;font-family:'Inter',sans-serif;}
.wm{display:inline-flex;border:3px solid #111;font-weight:800;font-size:28px;letter-spacing:-.5px}
.wm span{padding:6px 14px}.wm .a{background:#111;color:#fff}.wm .b{background:#fff;color:#111}
.wm.inv{border-color:#fff}.wm.inv .a{background:#fff;color:#111}.wm.inv .b{background:#111;color:#fff}
.url{font-size:24px;font-weight:600;letter-spacing:.3px}
</style></head><body>%s</body></html>"""

A = """<div style="display:grid;grid-template-columns:repeat(4,300px);grid-template-rows:repeat(2,315px);">
<div style="background:#111;color:#fff;display:flex;align-items:flex-end;padding:30px;font-size:150px;font-weight:900;letter-spacing:-6px;line-height:.8">GG</div>
<div style="background:#f4f1ea;color:#111;display:flex;align-items:flex-end;padding:30px;font-size:150px;font-weight:900;letter-spacing:-6px;line-height:.8">DJ</div>
<div style="background:#111;color:#fff;display:flex;align-items:flex-end;padding:30px;font-size:44px;font-weight:800;line-height:1">Music</div>
<div style="background:#f4f1ea;color:#111;display:flex;align-items:flex-end;padding:30px;font-size:44px;font-weight:800;line-height:1">Archive</div>
<div style="background:#f4f1ea;color:#111;padding:30px;display:flex;flex-direction:column;justify-content:space-between"><div style="font-size:22px;font-weight:700;line-height:1.35">Spotify playlists<br>Recorded DJ sets<br>Influences</div></div>
<div style="background:#111;color:#fff;padding:30px;font-size:22px;font-weight:600;line-height:1.35;display:flex;align-items:flex-start">Deep house<br>funk, disco<br>chillout<br>and more</div>
<div style="background:#f4f1ea;padding:30px;display:flex;align-items:flex-end;grid-column:span 2;justify-content:space-between;background:#f4f1ea;border-left:0">
<div class="wm"><span class="a">Robin</span><span class="b">Good</span></div><div class="url" style="color:#111">robingood.com/music</div></div>
</div>"""

B = """<div style="width:1200px;height:630px;background:#f4f1ea;position:relative;overflow:hidden">
<div style="position:absolute;right:-170px;top:-35px;width:700px;height:700px;border-radius:50%;
background:repeating-radial-gradient(circle,#111 0 3px,#1d1d1d 3px 6px);box-shadow:0 0 0 2px #000">
 <div style="position:absolute;left:225px;top:225px;width:250px;height:250px;border-radius:50%;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#111">
  <div style="font-size:54px;font-weight:900;letter-spacing:-2px">GG DJ</div>
  <div style="width:16px;height:16px;border-radius:50%;background:#111;margin:10px 0"></div>
  <div style="font-size:15px;font-weight:700;letter-spacing:3px">SIDE A</div></div></div>
<div style="position:absolute;left:70px;top:70px;width:560px">
 <div class="wm"><span class="a">Robin</span><span class="b">Good</span></div>
 <div style="font-size:118px;font-weight:900;letter-spacing:-5px;line-height:.92;margin-top:60px;color:#111">GG-DJ<br>Music<br>Archive</div></div>
<div style="position:absolute;left:74px;bottom:58px;color:#111"><div style="font-size:24px;font-weight:600;margin-bottom:8px">Deep house, funk, disco, chillout and more</div><div class="url" style="color:#555;font-size:22px">robingood.com/music</div></div>
</div>"""

def sleeve(lbl, dark, w=190):
    bg,fg = ("#111","#fff") if dark else ("#f4f1ea","#111")
    return f'<div style="width:{w}px;height:{w}px;background:{bg};color:{fg};border:3px solid {"#f4f1ea" if dark else "#111"};box-shadow:6px -2px 0 rgba(0,0,0,.25);padding:16px;display:flex;align-items:flex-end;font-size:24px;font-weight:800;line-height:1.05">{lbl}</div>'
C = f"""<div style="width:1200px;height:630px;background:#1a1714;position:relative;color:#fff">
<div style="position:absolute;left:70px;top:58px;right:70px;display:flex;justify-content:space-between;align-items:center">
 <div style="font-size:72px;font-weight:900;letter-spacing:-3px">GG-DJ Music Archive</div></div>
<div style="position:absolute;left:72px;top:150px;font-size:26px;font-weight:500;color:#cfc6b8">The music I play, keep and love, open to you</div>
<div style="position:absolute;left:80px;bottom:150px;display:flex;gap:34px;align-items:flex-end">
 {sleeve('Spotify<br>playlists',True)}{sleeve('Recorded<br>DJ sets',False)}{sleeve('My music<br>influences',True)}{sleeve('Listener<br>tracks',False)}</div>
<div style="position:absolute;left:40px;right:40px;bottom:112px;height:38px;background:linear-gradient(#b07a45,#8a5a2e 60%,#5e3b1c);border-radius:3px;box-shadow:0 10px 18px rgba(0,0,0,.6)"></div>
<div style="position:absolute;left:72px;right:72px;bottom:38px;display:flex;justify-content:space-between;align-items:center">
 <div class="wm inv" style="font-size:24px"><span class="a">Robin</span><span class="b">Good</span></div><div class="url" style="color:#cfc6b8">robingood.com/music</div></div>
</div>"""

D = """<div style="width:1200px;height:630px;background:#111;color:#f4f1ea;position:relative;padding:56px 70px">
<div style="display:flex;justify-content:space-between;font-size:20px;font-weight:700;letter-spacing:4px;color:#bbb"><span>TONIGHT AND EVERY NIGHT</span><span>ROBINGOOD.COM/MUSIC</span></div>
<div style="height:3px;background:#f4f1ea;margin:22px 0 10px"></div>
<div style="font-size:230px;font-weight:900;letter-spacing:-12px;line-height:.86">GG DJ</div>
<div style="font-size:64px;font-weight:300;letter-spacing:18px;margin-top:6px">MUSIC ARCHIVE</div>
<div style="height:3px;background:#f4f1ea;margin:26px 0 18px"></div>
<div style="display:flex;justify-content:space-between;align-items:center">
 <div style="font-size:24px;font-weight:600;letter-spacing:1px">DEEP HOUSE · FUNK · DISCO · CHILLOUT · JAZZY HOUSE</div>
 <div class="wm inv" style="font-size:24px"><span class="a">Robin</span><span class="b">Good</span></div></div>
</div>"""

designs = {"A-chessboard":A,"B-vinyl":B,"C-shelf":C,"D-gig-poster":D}
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width":1200,"height":630})
        for k,v in designs.items():
            await pg.set_content(BASE % v); await pg.wait_for_timeout(150)
            await pg.screenshot(path=f"og-{k}.png")
        await b.close()
asyncio.run(main())
