import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / 'templates'))
from playwright.sync_api import sync_playwright
from render import FONT_LOGO_URI, render
OUT = pathlib.Path(__file__).resolve().parent
NAVY, YEL, BLUE = '#0B2545', '#FFC94D', '#1768CE'
BASE = f"""@font-face{{font-family:'Barlow Condensed';font-weight:700;src:url('{FONT_LOGO_URI}')}}
*{{box-sizing:border-box}} body{{margin:0}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif}}
.logo{{position:absolute;left:80px;top:64px;font-family:'Barlow Condensed';font-size:64px;font-weight:700;line-height:1;z-index:5}}
.lab{{font-size:30px;font-weight:800;letter-spacing:.14em;text-transform:uppercase}}
.t{{margin:0;font-size:84px;line-height:1.04;font-weight:800;letter-spacing:-.03em;text-wrap:balance}}
.p{{margin:0;font-size:46px;line-height:1.25;font-weight:600;text-wrap:balance}}
.big{{position:absolute;font-weight:900;letter-spacing:-.07em;line-height:.8;white-space:nowrap}}
"""
def page(css, inner):
    return f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{BASE}{css}</style></head><body><div class="s">{inner}</div></body></html>'

# A — жёлтый плакат: огромное «30%» уходит за край
A = page(f'.s{{background:{YEL};color:{NAVY}}}',
  '<span class="logo"><span style="color:#0B2545">Home</span><span style="color:#0F5FC2">Check.kz</span></span>'
  f'<div style="position:absolute;left:80px;top:210px;width:920px"><div class="lab">Партнёрская программа</div>'
  '<h1 class="t" style="margin-top:26px">Рекомендуйте HomeCheck и&nbsp;получайте</h1></div>'
  f'<div class="big" style="left:52px;top:560px;font-size:600px;color:{NAVY}">30%</div>'
  f'<p class="p" style="position:absolute;left:80px;bottom:90px;width:640px;color:{NAVY}">с&nbsp;первой покупки каждого нового клиента</p>')

# B — два цветовых поля: тёмно-синий верх с жёлтым «30%», жёлтый низ с текстом
B = page(f'.s{{background:{NAVY}}}',
  '<span class="logo"><span style="color:#fff">Home</span><span style="color:#049BE1">Check.kz</span></span>'
  f'<div class="lab" style="position:absolute;left:80px;top:200px;color:#9EC3F0">Партнёрская программа</div>'
  f'<div class="big" style="left:56px;top:300px;font-size:560px;color:{YEL}">30%</div>'
  f'<div style="position:absolute;left:0;top:860px;width:1080px;height:490px;background:{YEL};padding:70px 80px;color:{NAVY}">'
  '<h1 class="t">Рекомендуйте HomeCheck</h1><p class="p" style="margin-top:22px">и&nbsp;получайте 30% с&nbsp;первой покупки каждого нового клиента</p></div>')

# C — тёмно-синий, «30%» как фон-слой, текст поверх
C = page(f'.s{{background:radial-gradient(70% 50% at 85% 80%,rgba(45,140,255,.42) 0%,rgba(45,140,255,0) 70%),linear-gradient(170deg,#0F2E57 0%,#0B2545 60%,#081B33 100%);color:#fff}}',
  '<span class="logo"><span style="color:#fff">Home</span><span style="color:#049BE1">Check.kz</span></span>'
  f'<div class="big" style="left:44px;bottom:-120px;font-size:600px;color:{YEL}">30%</div>'
  f'<div style="position:absolute;left:80px;top:210px;width:900px;z-index:3"><div class="lab" style="color:{YEL}">Партнёрская программа</div>'
  '<h1 class="t" style="margin-top:26px;font-size:96px">Рекомендуйте HomeCheck и&nbsp;получайте 30%</h1>'
  '<p class="p" style="margin-top:30px;color:#CFE0F5">с&nbsp;первой покупки каждого нового клиента</p></div>')

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    for k, h in zip('ABC', [A, B, C]):
        render(h, OUT / f'cover_{k}.jpg', pg)
    b.close()
from PIL import Image
ims=[Image.open(OUT/f'cover_{k}.jpg') for k in 'ABC']
c=Image.new('RGB',(3240+80,1350),'white')
for i,im in enumerate(ims): c.paste(im,(i*1120,0))
c.resize((1660,675)).save(OUT/'covers.jpg')
print('ok')
