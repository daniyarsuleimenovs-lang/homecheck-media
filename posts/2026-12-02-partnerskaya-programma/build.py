"""Пост «Партнёрская программа» (ср 02.12.2026). Стилистика поста «История одной квартиры» (14.11):
крайние слайды — спокойный синий (#255891 → #173F6F, не тёмно-синий), белый текст, надпись «Партнёрская программа» сверху, текст ближе к центру; белые контуры многоэтажек, растворяются кверху, редкие жёлтые окна;
средние — светлый фон в клетку с белой карточкой; пункты с жёлтыми кружками-номерами (как выводы в Highvill),
внизу полоски шага. Ссылка — только в подписи. Условия — со страницы homecheck.kz/partners/.
Отклонено командой 02.12: синий градиент с заливными силуэтами; телефоны с интерфейсом; белые карточки на тёмном;
значок-самолётик; адрес на слайде; иллюстрации; гигантское «30%» на обложке; огромные цифры 1–3; «Для кого» перечнем ролей."""
import sys, pathlib, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'templates'))
from playwright.sync_api import sync_playwright
from render import FONT_LOGO_URI, render

OUT = pathlib.Path(__file__).resolve().parent
NAVY, BLUE, YEL = '#0B2545', '#1768CE', '#FFC94D'

CSS = f"""
@font-face{{font-family:'Barlow Condensed';font-weight:700;src:url('{FONT_LOGO_URI}')}}
*{{box-sizing:border-box}} body{{margin:0}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;color:{NAVY}}}
.logo{{position:absolute;left:80px;top:64px;font-family:'Barlow Condensed';font-size:64px;font-weight:700;line-height:1;z-index:5}}
.logo .h{{color:#12253E}} .logo .c{{color:#049BE1}}
.dark{{background:radial-gradient(75% 55% at 80% 15%,rgba(120,180,255,.35) 0%,rgba(120,180,255,0) 70%),linear-gradient(180deg,#255891 0%,#173F6F 100%);color:#fff}}
.dark .logo .h{{color:#fff}} .dark .logo .c{{color:#fff}}
.paper{{background-color:#EAF2FC;background-image:linear-gradient(#D9E6F6 2px,transparent 2px),linear-gradient(90deg,#D9E6F6 2px,transparent 2px);background-size:90px 90px;background-position:-20px -20px}}
.box{{position:absolute;left:80px;top:200px;width:920px;z-index:3}}
.t{{margin:0;font-size:84px;line-height:1.06;font-weight:800;letter-spacing:-.025em;text-wrap:balance}}
.p{{margin:0;font-size:46px;line-height:1.28;color:#1F3A5F;text-wrap:balance}}
.dark .p{{color:#DCEAFA;font-weight:600}}
.lab{{font-size:30px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:#BFD9F7;margin-bottom:24px}}
.y{{background:{YEL};border-radius:18px;padding:0 14px;margin-left:-4px}}
.b{{font-weight:800;color:#fff}}
.card{{position:absolute;left:80px;top:430px;width:920px;background:#fff;border-radius:40px;padding:20px 50px;
      box-shadow:0 30px 70px rgba(11,37,69,.18),0 4px 12px rgba(11,37,69,.06)}}
.row{{display:flex;align-items:center;gap:34px;padding:46px 0;border-top:2px solid #E3ECF8}}
.row:first-child{{border-top:none}}
.row .p{{color:{NAVY};font-weight:600}}
.dot{{flex:none;width:72px;height:72px;border-radius:50%;background:{YEL};color:{NAVY};display:flex;align-items:center;justify-content:center;font-size:38px;font-weight:800}}
.step{{position:absolute;left:80px;bottom:70px;display:flex;gap:12px}}
.step i{{display:block;width:56px;height:10px;border-radius:5px;background:#D3E2F4}}
.step i.on{{background:{BLUE}}}
"""

TOWERS = [(-40, 230, 470), (210, 170, 350), (400, 260, 560), (690, 190, 400), (900, 240, 510)]


def city(seed, shift=0):
    """Контуры многоэтажек у нижнего края, сетка окон, редкие жёлтые окна."""
    rnd = random.Random(seed)
    out, lits = [], []
    for x, w, h in TOWERS:
        x += shift
        y = 1350 - h
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h + 4}" fill="rgba(255,255,255,.05)" stroke="rgba(255,255,255,.22)" stroke-width="2"/>')
        out.append(f'<line x1="{x}" y1="{y + 26}" x2="{x + w}" y2="{y + 26}" stroke="rgba(255,255,255,.14)" stroke-width="2"/>')
        for wy in range(y + 52, 1350 - 30, 44):
            for wx in range(x + 22, x + w - 26, 36):
                lit = rnd.random() < .05
                (lits if lit else out).append(f'<rect x="{wx}" y="{wy}" width="16" height="24" rx="2" fill="{YEL if lit else "rgba(255,255,255,.10)"}" opacity="{.85 if lit else 1}"/>')
    return ('<svg style="position:absolute;left:0;top:0;z-index:1" width="1080" height="1350"><defs>'
            '<linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset=".5" stop-color="#fff" stop-opacity=".25"/>'
            '<stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>'
            '<mask id="mk"><rect width="1080" height="1350" fill="url(#fd)"/></mask></defs>'
            f'<g mask="url(#mk)">{"".join(out)}</g>{"".join(lits)}</svg>')


def page(cls, inner):
    return (f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="s {cls}"><span class="logo"><span class="h">Home</span><span class="c">Check.kz</span></span>{inner}</div></body></html>')


def card_slide(title, items, n, numbered=True):
    rows = ''.join(f'<div class="row"><span class="dot">{i if numbered else "✓"}</span><p class="p">{t}</p></div>'
                   for i, t in enumerate(items, 1))
    bars = '<div class="step">' + ''.join(f'<i class="{"on" if k <= n else ""}"></i>' for k in (1, 2, 3)) + '</div>'
    return page('paper', f'<div class="box"><h2 class="t">{title}</h2></div><div class="card">{rows}</div>{bars}')


S1 = page('dark', city(3, 60) +
          '<div class="box" style="top:330px"><div class="lab">Партнёрская программа</div>'
          '<h1 class="t">Рекомендуйте HomeCheck и&nbsp;получайте 30%</h1></div>')
S2 = card_slide('Кому подходит', ['Вы риелтор и&nbsp;сопровождаете сделки',
                                  'У&nbsp;вас спрашивают совета о&nbsp;покупке жилья',
                                  'Ваши знакомые выбирают квартиру'], 1, numbered=False)
S3 = card_slide('Как это работает', ['Получите свою ссылку',
                                     'Отправьте её тому, кто покупает квартиру',
                                     'Он оплачивает первую покупку — вам&nbsp;30%'], 2)
S4 = card_slide('Как подключиться', ['Зайдите на&nbsp;homecheck.kz в&nbsp;раздел «Партнёрам»',
                                     'Войдите по&nbsp;e-mail и&nbsp;заполните анкету',
                                     'Ссылка появится в&nbsp;вашем кабинете'], 3)
S5 = page('dark', city(11, 0) +
          '<div class="box" style="top:360px"><div class="lab">Партнёрская программа</div><h2 class="t">Остались вопросы?</h2>'
          '<p class="p" style="margin-top:30px">Напишите нам в&nbsp;<span class="b">Директ</span>&nbsp;— расскажем подробнее</p></div>')

SLIDES = [S1, S2, S3, S4, S5]

if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for k, html in enumerate(SLIDES, 1):
            render(html, OUT / f'{k:02d}.jpg', pg)
        b.close()
    print('ok')
