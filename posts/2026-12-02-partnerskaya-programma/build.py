"""Пост «Партнёрская программа» (ср 02.12.2026). Строгий: синий фирменный градиент, белый текст,
жёлтое «30%», внизу ряд силуэтов многоэтажек (код). Без людей и иллюстраций ChatGPT.
Условия — со страницы homecheck.kz/partners/ (редакция 2026-11); выплаты и суммы не упоминаем (решение 02.12)."""
import sys, pathlib, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'templates'))
from playwright.sync_api import sync_playwright
from render import FONT_LOGO_URI, render

OUT = pathlib.Path(__file__).resolve().parent
NAVY, YEL = '#0B2545', '#FFC94D'

CSS = f"""
@font-face{{font-family:'Barlow Condensed';font-weight:700;src:url('{FONT_LOGO_URI}')}}
*{{box-sizing:border-box}} body{{margin:0}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;color:#fff;
   background:radial-gradient(70% 45% at 88% 6%,#5AB0FF 0%,rgba(90,176,255,0) 70%),linear-gradient(165deg,#2D8CFF 0%,#1768CE 58%,#1259B5 100%)}}
.logo{{position:absolute;left:80px;top:64px;font-family:'Barlow Condensed';font-size:64px;font-weight:700;line-height:1;color:#fff;z-index:3}}
.box{{position:absolute;left:80px;top:220px;width:920px;z-index:3}}
.t{{margin:0;font-size:92px;line-height:1.06;font-weight:800;letter-spacing:-.025em;text-wrap:balance}}
.p{{margin:0;font-size:52px;line-height:1.3;font-weight:500;color:#E6F0FC;text-wrap:balance}}
.n{{font-size:330px;line-height:.9;font-weight:800;letter-spacing:-.05em;color:{YEL}}}
.row{{display:flex;align-items:center;gap:36px;padding:34px 0;border-top:2px solid rgba(255,255,255,.22)}}
.row:first-child{{border-top:none}}
.dot{{flex:none;width:92px;height:92px;border-radius:50%;background:{YEL};color:{NAVY};display:flex;align-items:center;justify-content:center;font-size:48px;font-weight:800}}
.row .p{{color:#fff}}
"""


def skyline():
    """Ряд многоэтажек внизу слайда: два слоя силуэтов, редкие жёлтые окна."""
    rnd = random.Random(7)
    parts = []
    for layer, (alpha, hmin, hmax, wmin, wmax) in enumerate([(.10, 170, 330, 90, 150), (.17, 110, 250, 80, 140)]):
        x = -30 + layer * 40
        while x < 1080:
            w, h = rnd.randint(wmin, wmax), rnd.randint(hmin, hmax)
            y = 1350 - h
            parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="rgba(255,255,255,{alpha})"/>')
            if layer == 1:
                for wy in range(y + 24, 1350 - 20, 34):
                    for wx in range(x + 16, x + w - 22, 30):
                        lit = rnd.random() < .07
                        c = YEL if lit else 'rgba(255,255,255,.16)'
                        parts.append(f'<rect x="{wx}" y="{wy}" width="14" height="18" rx="2" fill="{c}"/>')
            x += w + rnd.randint(14, 34)
    return f'<svg style="position:absolute;left:0;top:0;z-index:1" width="1080" height="1350">{"".join(parts)}</svg>'


def page(inner):
    return (f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="s">'
            f'<span class="logo">HomeCheck.kz</span>{skyline()}{inner}</div></body></html>')


def steps(title, items):
    rows = ''.join(f'<div class="row"><span class="dot">{i}</span><p class="p">{t}</p></div>' for i, t in enumerate(items, 1))
    return page(f'<div class="box"><h2 class="t">{title}</h2><div style="margin-top:40px">{rows}</div></div>')


S1 = page('<div class="box"><h1 class="t">Рекомендуйте HomeCheck и&nbsp;получайте</h1>'
          '<div class="n" style="margin-top:36px">30%</div>'
          '<p class="p" style="margin-top:34px">с&nbsp;первой покупки каждого нового клиента</p></div>')
S2 = steps('Как это работает', ['Вы получаете личную ссылку и&nbsp;код',
                                'Делитесь ими с&nbsp;теми, кто выбирает квартиру',
                                'Новый клиент оплачивает первую покупку — вам&nbsp;30%'])
S3 = steps('Как подключиться', ['Откройте homecheck.kz&nbsp;→&nbsp;«Партнёрам»',
                                'Войдите по&nbsp;e-mail и&nbsp;заполните анкету',
                                'Ссылка и&nbsp;код появятся в&nbsp;кабинете'])
PLANE = ('<svg width="170" height="170" viewBox="0 0 24 24" fill="none" stroke="#0B2545" stroke-width="1.8" stroke-linejoin="round">'
         '<path d="M21 3 3 10.5l7 2.5 2.5 7L21 3Z"/><path d="m10 13 4.5-4.5"/></svg>')
S4 = page('<div class="box"><h2 class="t">Остались вопросы?</h2>'
          '<p class="p" style="margin-top:34px">Напишите нам в&nbsp;Директ&nbsp;— расскажем подробнее</p>'
          f'<div style="margin-top:80px;width:300px;height:300px;border-radius:50%;background:{YEL};display:flex;align-items:center;justify-content:center">{PLANE}</div></div>')

SLIDES = [S1, S2, S3, S4]

if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for k, html in enumerate(SLIDES, 1):
            render(html, OUT / f'{k:02d}.jpg', pg)
        b.close()
    print('ok')
