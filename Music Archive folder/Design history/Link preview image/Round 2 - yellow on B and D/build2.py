import asyncio, base64
from playwright.async_api import async_playwright
Y="#f1c232"; INK="#111"; PAPER="#f4f1ea"
WM="data:image/png;base64,"+base64.b64encode(open("wm.png","rb").read()).decode()
BASE="""<html><head><style>*{margin:0;padding:0;box-sizing:border-box}
body{width:1200px;height:630px;overflow:hidden;font-family:'Inter',sans-serif}</style></head><body>%s</body></html>"""
def wm(h=52,border=False): 
    b='outline:2px solid #f4f1ea;' if border else ''
    return f'<img src="{WM}" style="height:{h}px;display:block;{b}">'

def vinyl(bg, label_bg, label_fg, title_html, sub_col="#111", url_col="#555"):
    return f"""<div style="width:1200px;height:630px;background:{bg};position:relative;overflow:hidden">
<div style="position:absolute;right:-170px;top:-35px;width:700px;height:700px;border-radius:50%;
background:repeating-radial-gradient(circle,#111 0 3px,#1d1d1d 3px 6px)">
 <div style="position:absolute;left:225px;top:225px;width:250px;height:250px;border-radius:50%;background:{label_bg};display:flex;flex-direction:column;align-items:center;justify-content:center;color:{label_fg}">
  <div style="font-size:58px;font-weight:900;letter-spacing:-2px">GG DJ</div>
  <div style="width:16px;height:16px;border-radius:50%;background:#111;margin:10px 0"></div>
  <div style="font-size:15px;font-weight:700;letter-spacing:3px">SIDE A</div></div></div>
<div style="position:absolute;left:70px;top:66px">{wm(54)}</div>
<div style="position:absolute;left:70px;top:170px;font-size:118px;font-weight:900;letter-spacing:-5px;line-height:.92;color:#111">{title_html}</div>
<div style="position:absolute;left:74px;bottom:54px"><div style="font-size:25px;font-weight:600;margin-bottom:8px;color:{sub_col}">Deep house, funk, disco, chillout and more</div><div style="font-size:23px;font-weight:600;color:{url_col}">robingood.com/music</div></div></div>"""

B1=vinyl(PAPER,Y,INK,"GG-DJ<br>Music<br>Archive")
B2=vinyl(PAPER,"#fff",INK,f'<span style="background:{Y};padding:0 14px 0 8px;margin-left:-8px">GG-DJ</span><br>Music<br>Archive')
B3=vinyl(Y,PAPER,INK,"GG-DJ<br>Music<br>Archive",url_col="#3a3010")

def poster(gg,dj,ma,rule,top):
    return f"""<div style="width:1200px;height:630px;background:#111;color:{PAPER};position:relative;padding:56px 70px">
<div style="display:flex;justify-content:space-between;font-size:21px;font-weight:700;letter-spacing:4px;color:{top}"><span>ROBIN GOOD PRESENTS</span><span>ROBINGOOD.COM/MUSIC</span></div>
<div style="height:3px;background:{rule};margin:22px 0 10px"></div>
<div style="font-size:230px;font-weight:900;letter-spacing:-12px;line-height:.86"><span style="color:{gg}">GG</span> <span style="color:{dj}">DJ</span></div>
<div style="font-size:64px;font-weight:300;letter-spacing:18px;margin-top:6px;color:{ma}">MUSIC ARCHIVE</div>
<div style="height:3px;background:{rule};margin:26px 0 18px"></div>
<div style="display:flex;justify-content:space-between;align-items:center">
 <div style="font-size:24px;font-weight:600;letter-spacing:1px">DEEP HOUSE · FUNK · DISCO · CHILLOUT · AND MORE</div>
 {wm(44,True)}</div></div>"""
D1=poster(Y,PAPER,PAPER,PAPER,"#bbb")
D2=poster(PAPER,Y,PAPER,PAPER,"#bbb")
D3=poster(PAPER,PAPER,Y,Y,Y)

designs={"B1-yellow-label":B1,"B2-yellow-GGDJ-box":B2,"B3-yellow-page":B3,"D1-yellow-GG":D1,"D2-yellow-DJ":D2,"D3-yellow-lines":D3}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={"width":1200,"height":630})
        for k,v in designs.items():
            await pg.set_content(BASE%v); await pg.wait_for_timeout(200); await pg.screenshot(path=f"og-{k}.png")
        await b.close()
asyncio.run(main())

from PIL import Image, ImageDraw, ImageFont
names=list(designs); W,H=600,315
sheet=Image.new("RGB",(W*2+30,(H+40)*3+10),"white"); d=ImageDraw.Draw(sheet)
f=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf",20)
for i,n in enumerate(names):
    im=Image.open(f"og-{n}.png").resize((W,H)); x=10+(i%2)*(W+10); y=10+(i//2)*(H+40)
    d.text((x,y),n.replace("-"," "),fill="black",font=f); sheet.paste(im,(x,y+28))
sheet.save("og-yellow-options-sheet.png")
