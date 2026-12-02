"""Пост «Партнёрская программа» (ср 02.12.2026). Стилистика поста «История одной квартиры» (14.11):
оформление скопировано 1:1 с 14.11 (решение команды 02.12); крайние слайды тёмно-синие с простой геометрической
иллюстрацией «партнёрство»: два пересекающихся круга — синий со ссылкой и жёлтый с «30%»;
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
.dark{{background:radial-gradient(70% 50% at 85% 75%,rgba(45,140,255,.45) 0%,rgba(45,140,255,0) 70%),linear-gradient(170deg,#0F2E57 0%,#0B2545 60%,#081B33 100%);color:#fff}}
.dark .logo .h{{color:#fff}}
.paper{{background-color:#EAF2FC;background-image:linear-gradient(#D9E6F6 2px,transparent 2px),linear-gradient(90deg,#D9E6F6 2px,transparent 2px);background-size:90px 90px;background-position:-20px -20px}}
.box{{position:absolute;left:80px;top:200px;width:920px;z-index:3;display:flex;flex-direction:column;gap:26px}}
.t{{margin:0;font-size:84px;line-height:1.06;font-weight:800;letter-spacing:-.025em;text-wrap:balance}}
.p{{margin:0;font-size:46px;line-height:1.28;color:#1F3A5F;text-wrap:balance}}
.dark .p{{color:#fff;font-weight:700}}
.y{{color:{YEL}}}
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

TOWERS = [(-40, 230, 520), (210, 170, 390), (400, 260, 640), (690, 190, 450), (900, 240, 580)]


def city(seed, shift=0):
    """Контуры многоэтажек у нижнего края, сетка окон, редкие жёлтые окна."""
    rnd = random.Random(seed)
    out = []
    for x, w, h in TOWERS:
        x += shift
        y = 1350 - h
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h + 4}" fill="rgba(11,37,69,.55)" stroke="rgba(255,255,255,.16)" stroke-width="2"/>')
        out.append(f'<line x1="{x}" y1="{y + 26}" x2="{x + w}" y2="{y + 26}" stroke="rgba(255,255,255,.10)" stroke-width="2"/>')
        for wy in range(y + 52, 1350 - 30, 44):
            for wx in range(x + 22, x + w - 26, 36):
                lit = rnd.random() < .06
                out.append(f'<rect x="{wx}" y="{wy}" width="16" height="24" rx="2" fill="{YEL if lit else "rgba(255,255,255,.07)"}" opacity="{.9 if lit else 1}"/>')
    return f'<svg style="position:absolute;left:0;top:0;z-index:1" width="1080" height="1350">{"".join(out)}</svg>'


LINK_ICON = ('<path d="M10 13a5 5 0 0 0 7.07 0l2.83-2.83a5 5 0 0 0-7.07-7.07L11.5 4.5"/>'
             '<path d="M14 11a5 5 0 0 0-7.07 0L4.1 13.83a5 5 0 0 0 7.07 7.07L12.5 19.5"/>')


CHAT_ICON = '<path d="M4 5h16v11H9l-5 4V5Z"/><path d="M8 9.5h8M8 12.5h5"/>'


def venn(left, top, r=210, icon=None):
    """Партнёрство: синий круг со ссылкой и жёлтый круг с «30%» пересекаются; тонкая орбита и точки — геометрия."""
    d = int(r * 1.32)
    W, H = d + 2 * r + 120, 2 * r + 120
    cx1, cx2, cy = 60 + r, 60 + r + d, 60 + r
    return (f'<svg style="position:absolute;left:{left}px;top:{top}px;overflow:visible;z-index:2" width="{W}" height="{H}"><defs>'
            f'<linearGradient id="gb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#4BA3FF"/><stop offset="1" stop-color="{BLUE}"/></linearGradient>'
            f'<clipPath id="cl"><circle cx="{cx1}" cy="{cy}" r="{r}"/></clipPath>'
            f'<filter id="sh" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="24" stdDeviation="26" flood-color="#000" flood-opacity=".35"/></filter></defs>'
            f'<ellipse cx="{(cx1+cx2)/2}" cy="{cy}" rx="{d/2 + r + 40}" ry="{r*0.55}" fill="none" stroke="rgba(255,255,255,.14)" stroke-width="3" transform="rotate(-14 {(cx1+cx2)/2} {cy})"/>'
            f'<circle cx="{cx1}" cy="{cy}" r="{r}" fill="url(#gb)" filter="url(#sh)"/>'
            f'<circle cx="{cx2}" cy="{cy}" r="{r}" fill="{YEL}" filter="url(#sh)"/>'
            f'<circle cx="{cx2}" cy="{cy}" r="{r}" fill="#FFE29A" clip-path="url(#cl)"/>'
            f'<g transform="translate({cx1 - r*0.62:.0f},{cy - 66}) scale(5.5)" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{icon or LINK_ICON}</g>'
            f'<text x="{cx2 + r*0.16:.0f}" y="{cy + 44}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="{int(r*0.62)}" letter-spacing="-6" fill="{NAVY}">30%</text>'
            f'<circle cx="{cx1 - r - 10}" cy="{cy - r + 30}" r="14" fill="{YEL}"/>'
            f'<circle cx="{cx2 + r + 6}" cy="{cy + r - 40}" r="10" fill="#4BA3FF"/>'
            f'<circle cx="{(cx1+cx2)/2 + 40:.0f}" cy="{cy - r - 36}" r="8" fill="rgba(255,255,255,.6)"/>'
            '</svg>')


def page(cls, inner):
    return (f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="s {cls}"><span class="logo"><span class="h">Home</span><span class="c">Check.kz</span></span>{inner}</div></body></html>')


def card_slide(title, items, n, numbered=True):
    rows = ''.join(f'<div class="row"><span class="dot">{i if numbered else "✓"}</span><p class="p">{t}</p></div>'
                   for i, t in enumerate(items, 1))
    bars = '<div class="step">' + ''.join(f'<i class="{"on" if k <= n else ""}"></i>' for k in (1, 2, 3)) + '</div>'
    return page('paper', f'<div class="box"><h2 class="t">{title}</h2></div><div class="card">{rows}</div>{bars}')


S1 = page('dark', '<div class="box"><h1 class="t">Рекомендуйте HomeCheck и&nbsp;получайте 30%</h1>'
                  '<p class="p">Партнёрская программа →</p></div>' + venn(130, 660))
S2 = card_slide('Кому подходит', ['Вы риелтор и&nbsp;сопровождаете сделки',
                                  'У&nbsp;вас спрашивают совета о&nbsp;покупке жилья',
                                  'Ваши знакомые выбирают квартиру'], 1, numbered=False)
S3 = card_slide('Как это работает', ['Получите свою ссылку',
                                     'Отправьте её тому, кто покупает квартиру',
                                     'Он оплачивает первую покупку — вам&nbsp;30%'], 2)
S4 = card_slide('Как подключиться', ['Зайдите на&nbsp;homecheck.kz в&nbsp;раздел «Партнёрам»',
                                     'Войдите по&nbsp;e-mail и&nbsp;заполните анкету',
                                     'Ссылка появится в&nbsp;вашем кабинете'], 3)
S5 = page('dark', '<div class="box"><h2 class="t">Остались вопросы?</h2>'
                  '<p class="p">Напишите нам в&nbsp;Директ&nbsp;— расскажем подробнее</p></div>' + venn(130, 660, icon=CHAT_ICON))

SLIDES = [S1, S2, S3, S4, S5]

if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for k, html in enumerate(SLIDES, 1):
            render(html, OUT / f'{k:02d}.jpg', pg)
        b.close()
    print('ok')
