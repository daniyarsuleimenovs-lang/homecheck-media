"""Reels «Вы покупаете и дом» (реклама, тест рядом с VIN). 1080x1920, 30 fps.
Озвучка ElevenLabs Victoria (src/voice.mp3), ускорена на 5% (atempo 1.05), громкость −14 LUFS.
Иллюстрации — ChatGPT по промпту 02.12 (src/*.jpg). Карточки — в стиле поста «История квартиры» (14.11).
Структура: хук → три пары «проблема → решение» (дом → квартира → цены) → финал. Цифры — пример.
Текст — в безопасной зоне Reels (270…1248 px по вертикали)."""
import sys, pathlib, subprocess, shutil
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'templates'))
from playwright.sync_api import sync_playwright
from render import FONT_LOGO_URI, data_uri
from PIL import Image, ImageFilter, ImageEnhance

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / 'src'
FPS, SPEED = 30, 1.05
NAVY, BLUE, YEL = '#0B2545', '#1768CE', '#FFC94D'


def img(name, blur=0, light=0.0):
    im = Image.open(SRC / f'{name}.jpg').convert('RGB')
    if blur:
        im = im.filter(ImageFilter.GaussianBlur(blur))
    if light:
        im = Image.blend(im, Image.new('RGB', im.size, (234, 242, 252)), light)
    return data_uri(im)


# Время фраз в исходной записи (см. timing.md), пересчёт под ускорение
T = lambda s: round(s / SPEED, 3)
SC = {  # сцена: (начало, конец)
    'hook': (0.0, T(3.0)),
    'p1': (T(3.0), T(6.2)),
    's1': (T(6.2), T(11.7)),
    'p2': (T(11.7), T(15.55)),
    's2': (T(15.55), T(19.4)),
    'p3': (T(19.4), T(22.95)),
    's3': (T(22.95), T(27.2)),
    'fin': (T(27.2), T(30.85) + 0.5),
}
DUR = SC['fin'][1]
P2_Q = T(13.1)       # «А за сколько эту квартиру покупали раньше?»
S1_2 = T(9.4)        # «Продают часто — узнайте почему»
FIN_BRAND = T(29.9)  # «Хоумчек»

CSS = f"""
@font-face{{font-family:'Barlow Condensed';font-weight:700;src:url('{FONT_LOGO_URI}')}}
*{{box-sizing:border-box}} body{{margin:0;background:#EAF2FC}}
#v{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Inter,sans-serif;color:{NAVY};background:#EAF2FC}}
.layer{{position:absolute;inset:0;opacity:0}}
.bg{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}}
.h{{position:absolute;left:80px;width:920px;font-size:86px;line-height:1.06;font-weight:800;letter-spacing:-.03em;text-wrap:balance}}
.lab{{display:block;font-size:34px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:{BLUE};margin-bottom:22px}}
.pill{{display:inline-block;background:{YEL};color:{NAVY};border-radius:22px;padding:4px 22px 10px}}
.card{{position:absolute;left:80px;width:920px;background:#fff;border-radius:44px;padding:46px 50px;
      box-shadow:0 34px 80px rgba(11,37,69,.22),0 4px 14px rgba(11,37,69,.08)}}
.ct{{font-size:36px;font-weight:700;color:#2F4566;display:flex;justify-content:space-between;align-items:center}}
.ex{{font-size:26px;font-weight:700;color:#5B6B80;background:#EEF3FA;border-radius:999px;padding:6px 18px}}
.big{{font-size:200px;font-weight:900;letter-spacing:-.05em;line-height:.9;color:{NAVY}}}
.chip{{display:inline-block;background:{YEL};color:{NAVY};border-radius:20px;padding:14px 26px;font-size:38px;font-weight:800;white-space:nowrap}}
.row{{display:flex;align-items:center;gap:26px;padding:26px 0;border-top:2px solid #E3ECF8;font-size:46px}}
.row:first-of-type{{border-top:none}}
.dot{{width:26px;height:26px;border-radius:50%;background:{BLUE};box-shadow:0 0 0 8px rgba(23,104,206,.15);flex:none}}
.row .y{{margin-left:auto;font-weight:800}}
.fin{{background:radial-gradient(70% 50% at 85% 70%,rgba(45,140,255,.45) 0%,rgba(45,140,255,0) 70%),linear-gradient(170deg,#0F2E57 0%,#0B2545 60%,#081B33 100%);color:#fff}}
.logo{{font-family:'Barlow Condensed';font-weight:700;line-height:1}}
"""


def chart():
    """Цены в доме: факт 2021–2025 + прогноз пунктиром на 3 года с коридором."""
    W, H, L, R, Tp, B = 820, 470, 40, 40, 110, 70
    years = [2021, 2022, 2023, 2024, 2025, 2026, 2027, 2028]
    fact = [470, 500, 545, 590, 645]
    fc = [645, 690, 735, 780]
    lo, hi = 440, 820
    xs = [L + i * (W - L - R) / 7 for i in range(8)]
    y = lambda v: Tp + (hi - v) / (hi - lo) * (H - Tp - B)
    fp = ' '.join(f'{xs[i]:.0f},{y(v):.0f}' for i, v in enumerate(fact))
    fcp = ' '.join(f'{xs[i + 4]:.0f},{y(v):.0f}' for i, v in enumerate(fc))
    band = (f'M{xs[4]:.0f},{y(645):.0f} ' + ' '.join(f'L{xs[i + 4]:.0f},{y(v + 25 * i):.0f}' for i, v in enumerate(fc)) +
            ' ' + ' '.join(f'L{xs[i + 4]:.0f},{y(v - 25 * i):.0f}' for i, v in reversed(list(enumerate(fc)))) + ' Z')
    s = [f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="overflow:visible">',
         f'<line x1="{L}" y1="{H - B}" x2="{W - R}" y2="{H - B}" stroke="#DCE8F7" stroke-width="3"/>',
         f'<path id="band" d="{band}" fill="rgba(255,201,77,.28)" style="opacity:0"/>',
         f'<polyline id="fl" points="{fp}" fill="none" stroke="{BLUE}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>',
         f'<polyline id="fc" points="{fcp}" fill="none" stroke="{NAVY}" stroke-width="7" stroke-linecap="round" stroke-dasharray="4 18" style="opacity:0"/>']
    for i, v in enumerate(fact):
        s.append(f'<circle class="cd" cx="{xs[i]:.0f}" cy="{y(v):.0f}" r="13" fill="#fff" stroke="{BLUE}" stroke-width="7" style="opacity:0"/>')
    for i, yr in enumerate(years):
        s.append(f'<text x="{xs[i]:.0f}" y="{H - B + 52}" text-anchor="middle" font-family="Inter" font-size="28" fill="#2F4566" opacity="{1 if i < 5 else .55}">{yr}</text>')
    s.append(f'<g id="tag" style="opacity:0"><rect x="{xs[0] - 20:.0f}" y="{Tp - 100:.0f}" width="250" height="80" rx="22" fill="{YEL}"/>'
             f'<text x="{xs[0] + 105:.0f}" y="{Tp - 46:.0f}" text-anchor="middle" font-family="Inter" font-weight="800" font-size="42" fill="{NAVY}">+9% за год</text></g>')
    s.append(f'<text id="fct" x="{xs[6]:.0f}" y="{y(735) - 80:.0f}" text-anchor="middle" font-family="Inter" font-weight="700" font-size="32" fill="{NAVY}" style="opacity:0">прогноз</text>')
    s.append('</svg>')
    return ''.join(s)


def layer(id_, inner, cls=''):
    return f'<div class="layer {cls}" id="{id_}">{inner}</div>'


HTML = (f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div id="v">'
        # Хук: зимний дом, отъезд от окна
        + layer('hook', f'<img class="bg" id="hookImg" src="{img("house_winter")}" style="transform-origin:540px 1010px">'
                f'<div class="h" id="hookT" style="top:330px">Вы покупаете не&nbsp;только квартиру</div>'
                f'<div class="h" id="hookT2" style="top:520px"><span class="pill">но&nbsp;и&nbsp;дом</span></div>')
        # Проблема 1: коробки после переезда
        + layer('p1', f'<img class="bg" id="p1Img" src="{img("boxes")}">'
                f'<div class="h" id="p1T" style="top:360px">Каков дом на&nbsp;деле, узнают уже после переезда</div>')
        # Решение 1: продажи в доме
        + layer('s1', f'<img class="bg" src="{img("house_winter", 14, .35)}">'
                f'<div class="h" id="s1T" style="top:330px"><div class="lab">HomeCheck покажет</div>Как часто в&nbsp;доме продают квартиры</div>'
                f'<div class="card" id="s1C" style="top:700px"><div class="ct">Продажи в доме <span class="ex">Пример</span></div>'
                f'<div style="display:flex;align-items:baseline;gap:24px;margin-top:20px"><span class="big" id="s1N">0</span>'
                f'<span style="font-size:52px;font-weight:700">квартир за&nbsp;год</span></div>'
                f'<div style="margin-top:34px" id="s1Chip" ><span class="chip">Часто перепродают — узнайте почему</span></div></div>')
        # Проблема 2: ключи
        + layer('p2', f'<img class="bg" id="p2Img" src="{img("keys")}">'
                f'<div class="h" id="p2T" style="top:330px">Вам называют цену: <span class="pill">45&nbsp;млн&nbsp;₸</span></div>'
                f'<div class="h" id="p2Q" style="top:560px">А&nbsp;за&nbsp;сколько её покупали раньше?</div>')
        # Решение 2: история продаж
        + layer('s2', f'<img class="bg" src="{img("keys", 14, .35)}">'
                f'<div class="h" id="s2T" style="top:330px"><div class="lab">HomeCheck покажет</div>История продаж квартиры</div>'
                f'<div class="card" id="s2C" style="top:700px"><div class="ct">Эта квартира <span class="ex">Пример</span></div>'
                f'<div style="margin-top:14px">'
                f'<div class="row" id="r1"><span class="dot"></span>2019<span class="y">31&nbsp;млн&nbsp;₸</span></div>'
                f'<div class="row" id="r2"><span class="dot"></span>2023<span class="y">38&nbsp;млн&nbsp;₸</span></div>'
                f'<div class="row" id="r3" style="background:#FFF4D6;border-radius:24px;padding:26px 24px;margin:6px -24px 0;border-top:none">'
                f'<span class="dot" style="background:{YEL};box-shadow:0 0 0 8px rgba(255,201,77,.3)"></span>Сейчас просят<span class="y">45&nbsp;млн&nbsp;₸</span></div>'
                f'</div></div>')
        # Проблема 3: тот же дом летом — прошло время
        + layer('p3', f'<img class="bg" id="p3Img" src="{img("house_summer")}">'
                f'<div class="h" id="p3T" style="top:330px"><div class="lab">Через пару лет</div>Захотите продать — а&nbsp;квартира не&nbsp;подорожала?</div>')
        # Решение 3: цены в доме и прогноз
        + layer('s3', f'<img class="bg" src="{img("house_summer", 14, .35)}">'
                f'<div class="h" id="s3T" style="top:330px"><div class="lab">HomeCheck покажет</div>Цены в&nbsp;доме и&nbsp;прогноз</div>'
                f'<div class="card" id="s3C" style="top:640px;padding:40px 50px 26px"><div class="ct">Цена м² в доме <span class="ex">Пример</span></div>'
                f'<div style="margin-top:10px">{chart()}</div></div>')
        # Финал
        + layer('fin', '<div id="finW" style="position:absolute;left:80px;top:560px;width:920px">'
                '<div class="logo" style="font-size:110px"><span style="color:#fff">Home</span><span style="color:#049BE1">Check.kz</span></div>'
                '<div style="font-size:84px;line-height:1.08;font-weight:800;letter-spacing:-.03em;margin-top:60px;text-wrap:balance">'
                'Проверьте дом и&nbsp;квартиру до&nbsp;покупки</div>'
                f'<div style="font-size:56px;font-weight:800;color:{YEL};margin-top:44px">homecheck.kz</div></div>', cls='fin')
        + '</div><script>'
        + f'const SC={dict((k, list(v)) for k, v in SC.items())};const P2Q={P2_Q},S12={S1_2},FB={FIN_BRAND};'.replace("'", '"')
        + """
const cl=x=>Math.max(0,Math.min(1,x)), ease=x=>1-Math.pow(1-cl(x),3);
const $=id=>document.getElementById(id);
function vis(id,t){const [a,b]=SC[id];const f=0.25;return (t<a-f||t>b+f)?0:Math.min(cl((t-a+f)/f),cl((b+f-t)/f));}
function inUp(el,u,d=60){const e=ease(u);el.style.opacity=cl(u*1.6);el.style.transform=`translateY(${(1-e)*d}px)`;}
function setT(t){
  for(const k in SC){$(k).style.opacity=vis(k,t);}
  // hook
  let u=t-SC.hook[0];
  $('hookImg').style.transform=`scale(${1+0.7*(1-ease(u/1.9))})`;
  inUp($('hookT'),(u-0.1)/0.45); inUp($('hookT2'),(u-1.25)/0.4,40);
  // p1
  u=t-SC.p1[0]; $('p1Img').style.transform=`scale(${1.06-0.06*cl(u/3.5)})`; inUp($('p1T'),u/0.45);
  // s1
  u=t-SC.s1[0]; inUp($('s1T'),u/0.4); inUp($('s1C'),(u-0.3)/0.5,120);
  $('s1N').textContent=Math.round(8*ease((u-0.5)/1.2));
  inUp($('s1Chip'),(t-S12)/0.4,30);
  // p2
  u=t-SC.p2[0]; $('p2Img').style.transform=`scale(${1+0.06*cl(u/4)})`; inUp($('p2T'),u/0.4); inUp($('p2Q'),(t-P2Q)/0.45);
  // s2
  u=t-SC.s2[0]; inUp($('s2T'),u/0.4); inUp($('s2C'),(u-0.25)/0.5,120);
  inUp($('r1'),(u-0.7)/0.35,30); inUp($('r2'),(u-1.3)/0.35,30); inUp($('r3'),(u-1.9)/0.35,30);
  // p3
  u=t-SC.p3[0]; $('p3Img').style.transform=`scale(${1.06-0.06*cl(u/3.5)})`; inUp($('p3T'),u/0.45);
  // s3
  u=t-SC.s3[0]; inUp($('s3T'),u/0.4); inUp($('s3C'),(u-0.25)/0.5,120);
  $('fl').style.strokeDashoffset=1-ease((u-0.6)/1.2);
  document.querySelectorAll('.cd').forEach((c,i)=>c.style.opacity=cl((u-0.6-i*0.24)/0.2));
  $('tag').style.opacity=cl((u-1.6)/0.3);
  const f=cl((u-2.0)/0.6); $('fc').style.opacity=f; $('band').style.opacity=f; $('fct').style.opacity=f;
  // fin
  u=t-SC.fin[0]; inUp($('finW'),u/0.5,50);
}
setT(0);
</script></body></html>""")

if __name__ == '__main__':
    fr = HERE / 'frames'
    if fr.exists():
        shutil.rmtree(fr)
    fr.mkdir()
    only = [float(a) for a in sys.argv[1:]]  # кадры для проверки: python build_reel.py 1.5 8 ...
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        pg.set_content(HTML); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
        if only:
            for t in only:
                pg.evaluate(f'setT({t})'); pg.screenshot(path=str(HERE / f'check_{t:05.2f}.jpg'), type='jpeg', quality=85)
            b.close(); sys.exit()
        n = int(DUR * FPS)
        for f in range(n):
            pg.evaluate(f'setT({f / FPS})')
            pg.screenshot(path=str(fr / f'{f:04d}.jpg'), type='jpeg', quality=92)
        pg.evaluate(f'setT({SC["s1"][0] + 2.5})'); pg.screenshot(path=str(HERE / 'cover.jpg'), type='jpeg', quality=92)
        b.close()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', str(fr / '%04d.jpg'),
                    '-i', str(SRC / 'voice.mp3'),
                    '-filter_complex', f'[1:a]atempo={SPEED},loudnorm=I=-14:TP=-1.5:LRA=11,volume=1.7dB,apad[a]',
                    '-map', '0:v', '-map', '[a]', '-shortest',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                    '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-movflags', '+faststart', str(HERE / 'reel.mp4')], check=True)
    shutil.rmtree(fr)
    print('ok', DUR)
