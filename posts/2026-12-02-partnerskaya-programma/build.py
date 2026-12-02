"""Пост «Партнёрская программа» (ср 02.12.2026). Строгий вариант «В» (тёмно-синий, типографика)
+ контурная геометрия многоэтажек на фоне с редкими жёлтыми окнами. Ссылка — только в подписи.
Слайды: обложка → кому подходит → как это работает → как подключиться → вопросы в Директ.
Отклонено командой 02.12: синий градиент с заливными силуэтами; телефоны с интерфейсом; белые карточки на тёмном;
значок-самолётик; адрес раздела на слайде; иллюстрации ChatGPT/повтор картинок прошлых постов; «Для кого» перечнем ролей."""
import sys, pathlib, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'templates'))
from playwright.sync_api import sync_playwright
from render import FONT_LOGO_URI, render

OUT = pathlib.Path(__file__).resolve().parent
YEL = '#FFC94D'

CSS = f"""
@font-face{{font-family:'Barlow Condensed';font-weight:700;src:url('{FONT_LOGO_URI}')}}
*{{box-sizing:border-box}} body{{margin:0}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;color:#fff;
   background:radial-gradient(70% 50% at 85% 80%,rgba(45,140,255,.38) 0%,rgba(45,140,255,0) 70%),linear-gradient(170deg,#0F2E57 0%,#0B2545 60%,#081B33 100%)}}
.logo{{position:absolute;left:80px;top:64px;font-family:'Barlow Condensed';font-size:64px;font-weight:700;line-height:1;z-index:5}}
.logo .h{{color:#fff}} .logo .c{{color:#049BE1}}
.box{{position:absolute;left:80px;top:210px;width:920px;z-index:3}}
.lab{{font-size:30px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:{YEL}}}
.t{{margin:0;font-size:96px;line-height:1.04;font-weight:800;letter-spacing:-.03em;text-wrap:balance}}
.p{{margin:0;font-size:50px;line-height:1.24;font-weight:600;color:#fff;text-wrap:balance}}
.q{{margin:0;font-size:50px;line-height:1.24;font-weight:600;color:#CFE0F5;text-wrap:balance}}
.big{{position:absolute;font-weight:900;letter-spacing:-.07em;line-height:.8;white-space:nowrap;color:{YEL};z-index:2}}
.rows{{position:absolute;left:80px;top:470px;width:920px;z-index:3}}
.row{{display:flex;align-items:center;gap:44px;padding:48px 0;border-top:2px solid rgba(255,255,255,.16)}}
.row:first-child{{border-top:none;padding-top:20px}}
.num{{flex:none;width:110px;font-size:160px;font-weight:900;line-height:.8;letter-spacing:-.06em;color:{YEL}}}
.mark{{flex:none;width:110px;display:flex;align-items:center}}
.mark i{{display:block;width:64px;height:12px;border-radius:6px;background:{YEL}}}
"""

# (x, ширина, высота) — многоэтажки у нижнего края; контуры + сетка окон
TOWERS = [(-40, 230, 560), (210, 170, 420), (400, 260, 700), (690, 190, 480), (900, 240, 620)]


def city(seed, shift=0, alpha=1.0):
    rnd = random.Random(seed)
    out = []
    for x, w, h in TOWERS:
        x += shift
        y = 1350 - h
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h + 4}" fill="rgba(11,37,69,.55)" stroke="rgba(255,255,255,{.16*alpha:.2f})" stroke-width="2"/>')
        out.append(f'<line x1="{x}" y1="{y + 26}" x2="{x + w}" y2="{y + 26}" stroke="rgba(255,255,255,{.10*alpha:.2f})" stroke-width="2"/>')
        for wy in range(y + 52, 1350 - 30, 44):
            for wx in range(x + 22, x + w - 26, 36):
                lit = rnd.random() < .06
                fill = YEL if lit else f'rgba(255,255,255,{.07*alpha:.2f})'
                out.append(f'<rect x="{wx}" y="{wy}" width="16" height="24" rx="2" fill="{fill}" opacity="{.9 if lit else 1}"/>')
    return f'<svg style="position:absolute;left:0;top:0;z-index:1" width="1080" height="1350">{"".join(out)}</svg>'


def page(inner, seed=1, shift=0, alpha=1.0):
    return (f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="s">'
            f'<span class="logo"><span class="h">Home</span><span class="c">Check.kz</span></span>'
            f'{city(seed, shift, alpha)}{inner}</div></body></html>')


def fade():
    """Затемнение под текстом, чтобы дома не спорили со строками."""
    return ('<div style="position:absolute;left:0;top:0;width:1080px;height:1350px;z-index:2;'
            'background:linear-gradient(180deg,rgba(11,37,69,.92) 0%,rgba(11,37,69,.85) 60%,rgba(11,37,69,.55) 85%,rgba(11,37,69,.25) 100%)"></div>')


def rows_slide(title, items, marker, seed, shift):
    rows = ''.join(f'<div class="row">{marker(i)}<p class="p">{t}</p></div>' for i, t in enumerate(items, 1))
    return page(fade() + f'<div class="box"><div class="lab">Партнёрская программа</div><h2 class="t" style="margin-top:26px">{title}</h2></div>'
                f'<div class="rows">{rows}</div>', seed, shift, alpha=1.0)


num = lambda i: f'<span class="num">{i}</span>'
mark = lambda i: '<span class="mark"><i></i></span>'

S1 = page('<div class="box"><div class="lab">Партнёрская программа</div>'
          '<h1 class="t" style="margin-top:26px">Рекомендуйте HomeCheck и&nbsp;получайте 30%</h1></div>'
          '<div class="big" style="left:44px;bottom:-70px;font-size:600px">30%</div>', seed=3, shift=60)
S2 = rows_slide('Кому подходит', ['Вы риелтор и&nbsp;сопровождаете сделки',
                                  'У&nbsp;вас спрашивают совета о&nbsp;покупке жилья',
                                  'Ваши знакомые выбирают квартиру'], mark, 5, -30)
S3 = rows_slide('Как это работает', ['Получите свою ссылку',
                                     'Отправьте её тому, кто покупает квартиру',
                                     'Он оплачивает первую покупку — вам&nbsp;30%'], num, 7, 20)
S4 = rows_slide('Как подключиться', ['Зайдите на&nbsp;homecheck.kz в&nbsp;раздел «Партнёрам»',
                                     'Войдите по&nbsp;e-mail и&nbsp;заполните анкету',
                                     'Ссылка появится в&nbsp;вашем кабинете'], num, 9, -60)
S5 = page('<div style="position:absolute;left:0;top:0;width:1080px;height:760px;z-index:2;background:linear-gradient(180deg,rgba(11,37,69,.95) 0%,rgba(11,37,69,.8) 70%,rgba(11,37,69,0) 100%)"></div>'
          '<div class="box"><div class="lab">Партнёрская программа</div>'
          '<h2 class="t" style="margin-top:26px">Остались вопросы?</h2>'
          '<p class="q" style="margin-top:30px">Напишите нам в&nbsp;Директ&nbsp;— расскажем подробнее</p></div>', seed=11, shift=0)

SLIDES = [S1, S2, S3, S4, S5]

if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for k, html in enumerate(SLIDES, 1):
            render(html, OUT / f'{k:02d}.jpg', pg)
        b.close()
    print('ok')
