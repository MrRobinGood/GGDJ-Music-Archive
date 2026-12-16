import asyncio, base64
from playwright.async_api import async_playwright
Y="#f1c232"; INK="#111"; PAPER="#f4f1ea"
WM="data:image/png;base64,"+base64.b64encode(open("wm.png","rb").read()).decode()
BASE="""<html><head><style>*{margin:0;padding:0;box-sizing:border-box}
body{width:1200px;height:630px;overflow:hidden;font-family:'Inter',sans-serif}</style></head><body>%s</body></html>"""
def vinyl(bg, label_bg, title_html, url_col="#555"):
    L=300; R=720
    return f"""<div style="width:1200px;height:630px;background:{bg};position:relative;overflow:hidden">
<div style="position:absolute;right:-180px;top:-45px;width:{R}px;height:{R}px;border-radius:50%;
background:repeating-radial-gradient(circle,#111 0 3px,#1d1d1d 3px 6px)">
 <div style="position:absolute;left:{(R-L)//2}px;top:{(R-L)//2}px;width:{L}px;height:{L}px;border-radius:50%;background:{label_bg};color:{INK}">
  <div style="position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);display:flex;align-items:center;justify-content:center;gap:14px;font-size:80px;font-weight:900;letter-spacing:-3px;line-height:1">
   <span>GG</span><span style="width:18px;height:18px;border-radius:50%;background:#111;flex:none"></span><span>DJ</span></div>
  <div style="position:absolute;left:0;right:0;bottom:46px;text-align:center;font-size:15px;font-weight:700;letter-spacing:3px">SIDE A</div></div></div>
<div style="position:absolute;left:70px;top:66px"><img src="{WM}" style="height:54px;display:block"></div>
<div style="position:absolute;left:70px;top:160px">{title_html}</div>
<div style="position:absolute;left:74px;bottom:54px"><div style="font-size:25px;font-weight:600;margin-bottom:8px;color:#111">Deep house, funk, disco, chillout and more</div><div style="font-size:23px;font-weight:600;color:{url_col}">robingood.com/music</div></div></div>"""

def boxes(tbg,tfg,bbg,bfg,border="#111"):
    st="width:560px;height:150px;display:flex;align-items:center;padding-left:28px;font-size:118px;font-weight:900;letter-spacing:-5px;line-height:1;border:4px solid "+border+";"
    return f'<div style="{st}background:{tbg};color:{tfg};border-bottom:0">Music</div><div style="{st}background:{bbg};color:{bfg};border-top:0">Archive</div>'
designs={
 "B1-boxes-white-black":vinyl(PAPER,Y,boxes("#fff",INK,INK,"#fff")),
 "B2-boxes-yellow-black":vinyl(PAPER,"#fff",boxes(Y,INK,INK,Y)),
 "B3-boxes-on-yellow-page":vinyl(Y,PAPER,boxes("#fff",INK,INK,"#fff"),url_col="#3a3010"),
}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={"width":1200,"height":630})
        for k,v in designs.items():
            await pg.set_content(BASE%v); await pg.wait_for_timeout(200); await pg.screenshot(path=f"og-{k}.png")
        await b.close()
asyncio.run(main())
from PIL import Image, ImageDraw, ImageFont
names=list(designs); W,H=600,315
sheet=Image.new("RGB",(W*2+30,(H+40)*2+10),"white"); d=ImageDraw.Draw(sheet)
f=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf",20)
for i,n in enumerate(names):
    im=Image.open(f"og-{n}.png").resize((W,H)); x=10+(i%2)*(W+10); y=10+(i//2)*(H+40)
    d.text((x,y),n.replace("-"," "),fill="black",font=f); sheet.paste(im,(x,y+28))
sheet.save("og-round4-sheet.png")
