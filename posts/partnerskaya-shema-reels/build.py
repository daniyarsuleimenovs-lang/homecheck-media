"""ОСНОВА ДЛЯ REELS + ТАРГЕТА (решение команды 02.12.2026: идея нравится, по ней делаем видео). Пост «Партнёрская программа», вариант по логике «Истории одной квартиры» (14.11):
один визуальный объект проходит через все слайды — путь рекомендации «Ссылка → Знакомый → Покупка → 30%».
Обложка и финал — спокойный синий (#255891 → #173F6F: светлее тёмно-синего 14.11 по просьбе команды), средние — светлая клетка с белой карточкой: схема пути, на каждом
слайде подсвечен свой шаг, под схемой — конкретный пример шага. Внизу полоски шага.
Ссылка на раздел — в подписи. Условия — со страницы homecheck.kz/partners/. Выплаты и суммы не упоминаем."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'templates'))
from playwright.sync_api import sync_playwright
from render import FONT_LOGO_URI, render

OUT = pathlib.Path(__file__).resolve().parent
NAVY, BLUE, BRIGHT, YEL = '#0B2545', '#1768CE', '#2D8CFF', '#FFC94D'

CSS = f"""
@font-face{{font-family:'Barlow Condensed';font-weight:700;src:url('{FONT_LOGO_URI}')}}
*{{box-sizing:border-box}} body{{margin:0}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;color:{NAVY}}}
.logo{{position:absolute;left:80px;top:64px;font-family:'Barlow Condensed';font-size:64px;font-weight:700;line-height:1}}
.logo .h{{color:#12253E}} .logo .c{{color:#049BE1}}
.dark{{background:radial-gradient(75% 55% at 80% 70%,rgba(120,180,255,.35) 0%,rgba(120,180,255,0) 70%),linear-gradient(180deg,#255891 0%,#173F6F 100%);color:#fff}}
.dark .logo .h,.dark .logo .c{{color:#fff}}
.paper{{background-color:#EAF2FC;background-image:linear-gradient(#D9E6F6 2px,transparent 2px),linear-gradient(90deg,#D9E6F6 2px,transparent 2px);background-size:90px 90px;background-position:-20px -20px}}
.box{{position:absolute;left:80px;top:200px;width:920px;display:flex;flex-direction:column;gap:26px}}
.t{{margin:0;font-size:84px;line-height:1.06;font-weight:800;letter-spacing:-.025em;text-wrap:balance}}
.p{{margin:0;font-size:46px;line-height:1.28;color:#1F3A5F;text-wrap:balance}}
.dark .p{{color:#fff;font-weight:700}}
.card{{position:absolute;left:80px;top:640px;width:920px;height:540px;background:#fff;border-radius:40px;
      box-shadow:0 30px 70px rgba(11,37,69,.18),0 4px 12px rgba(11,37,69,.06)}}
.step{{position:absolute;left:80px;bottom:70px;display:flex;gap:12px}}
.step i{{display:block;width:56px;height:10px;border-radius:5px;background:#D3E2F4}}
.step i.on{{background:{BLUE}}}
"""

ICON = {
    'link': '<path d="M10 13a5 5 0 0 0 7.07 0l2.83-2.83a5 5 0 0 0-7.07-7.07L11.5 4.5"/><path d="M14 11a5 5 0 0 0-7.07 0L4.1 13.83a5 5 0 0 0 7.07 7.07L12.5 19.5"/>',
    'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-7 8-7s8 3 8 7"/>',
    'doc': '<rect x="5" y="3" width="14" height="18" rx="2.5"/><path d="M9 8h6M9 12h6M9 16h3"/>',
}
LABELS = ['Ссылка', 'Знакомый', 'Покупка', 'Вам']
KEYS = ['link', 'user', 'doc', None]


def flow(active, dark=False, scale=1.0):
    """Схема пути, 840 x 250. active: 1..4 — подсвеченный шаг; 5 — все шаги пройдены."""
    W, cy, r = 840, 95, 62
    xs = [r + 8 + i * (W - 2 * r - 16) / 3 for i in range(4)]
    s = [f'<svg width="{W*scale:.0f}" height="{250*scale:.0f}" viewBox="0 0 {W} 250" style="overflow:visible">']
    for i in range(3):
        done = active > i + 1
        col = (YEL if dark else BLUE) if done else ('rgba(255,255,255,.25)' if dark else '#D6E4F5')
        s.append(f'<line x1="{xs[i]+r+14:.0f}" y1="{cy}" x2="{xs[i+1]-r-14:.0f}" y2="{cy}" stroke="{col}" stroke-width="6" stroke-linecap="round" stroke-dasharray="{"0" if done else "2 16"}"/>')
    for i, x in enumerate(xs):
        k = i + 1
        is_on, past = k == active or (active == 5), k < active
        last = k == 4
        if last:
            fill = YEL if (is_on or past) else ('rgba(255,255,255,.08)' if dark else '#F1F6FC')
            stroke = YEL if (is_on or past) else ('rgba(255,255,255,.3)' if dark else '#D6E4F5')
            s.append(f'<circle cx="{x:.0f}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="5"/>')
            tc = NAVY if (is_on or past) else ('rgba(255,255,255,.5)' if dark else '#9DB3CC')
            s.append(f'<text x="{x:.0f}" y="{cy+15}" text-anchor="middle" font-family="Inter" font-weight="900" font-size="44" letter-spacing="-1.5" fill="{tc}">30%</text>')
        else:
            if is_on and dark:
                fill, stroke, ic = '#fff', '#fff', BLUE
            elif is_on:
                fill, stroke, ic = BLUE, BLUE, '#fff'
            elif past:
                fill, stroke, ic = ('rgba(255,255,255,.1)' if dark else '#E6F0FC'), (YEL if dark else BLUE), (YEL if dark else BLUE)
            else:
                fill, stroke, ic = ('rgba(255,255,255,.08)' if dark else '#F1F6FC'), ('rgba(255,255,255,.3)' if dark else '#D6E4F5'), ('rgba(255,255,255,.5)' if dark else '#9DB3CC')
            s.append(f'<circle cx="{x:.0f}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="5"/>')
            s.append(f'<g transform="translate({x-30:.0f},{cy-30}) scale(2.5)" fill="none" stroke="{ic}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICON[KEYS[i]]}</g>')
        lc = ('#fff' if dark else NAVY) if (is_on or past) else ('rgba(255,255,255,.55)' if dark else '#8FA6C0')
        s.append(f'<text x="{x:.0f}" y="{cy+r+58}" text-anchor="middle" font-family="Inter" font-weight="{800 if is_on else 600}" font-size="32" fill="{lc}">{LABELS[i]}</text>')
    s.append('</svg>')
    return ''.join(s)


COPY = (f'<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="{BLUE}" stroke-width="2.2" stroke-linejoin="round">'
        '<rect x="8" y="8" width="12" height="12" rx="2.5"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/></svg>')
CHIP = {
    1: (f'<div style="display:inline-flex;align-items:center;gap:26px;border:4px solid {BRIGHT};border-radius:24px;padding:22px 30px;background:#fff">'
        f'<span style="font-size:38px;font-weight:700">homecheck.kz/r/48K2</span>{COPY}</div>'),
    2: (f'<div style="display:inline-block;background:{BLUE};color:#fff;border-radius:30px 30px 30px 8px;padding:24px 32px;font-size:36px;font-weight:600;line-height:1.3">'
        'Вот где можно проверить квартиру перед покупкой 👉 homecheck.kz/r/48K2</div>'),
    3: (f'<div style="display:inline-flex;align-items:center;gap:20px;background:#E6F0FC;color:#0B2545;border-radius:24px;padding:22px 30px;font-size:38px;font-weight:700">'
        '<svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#1768CE" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="m8 12.2 2.8 2.8L16 9.5"/></svg>'
        'Отчёт оплачен</div>'),
    4: (f'<div style="display:inline-flex;align-items:center;gap:18px;background:{YEL};color:{NAVY};border-radius:24px;padding:22px 34px;font-size:44px;font-weight:800">'
        '+30%</div>'),
}


def page(cls, inner):
    return (f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="s {cls}"><span class="logo"><span class="h">Home</span><span class="c">Check.kz</span></span>{inner}</div></body></html>')


def steps(n):
    return '<div class="step">' + ''.join(f'<i class="{"on" if k <= n else ""}"></i>' for k in range(1, 5)) + '</div>'


def mid(n, title, line):
    card = (f'<div class="card"><div style="position:absolute;left:40px;top:60px">{flow(n)}</div>'
            f'<div style="position:absolute;left:40px;right:40px;top:370px;display:flex;justify-content:center">{CHIP[n]}</div></div>')
    return page('paper', f'<div class="box"><h2 class="t">{title}</h2><p class="p">{line}</p></div>{card}{steps(n)}')


S1 = page('dark', '<div class="box"><h1 class="t">Советуете, где проверить квартиру?</h1>'
                  '<p class="p">Теперь за&nbsp;это можно получать <span style="color:#FFC94D">30%</span> →</p></div>'
          f'<div style="position:absolute;left:78px;top:780px">{flow(5, dark=True, scale=1.1)}</div>')
S2 = mid(1, 'Получите свою ссылку', 'Она появится в&nbsp;кабинете партнёра на&nbsp;homecheck.kz')
S3 = mid(2, 'Отправьте её знакомому', 'Клиенту, другу или коллеге, который выбирает квартиру')
S4 = mid(3, 'Он оплачивает проверку', 'По&nbsp;вашей ссылке или с&nbsp;вашим кодом')
S5 = mid(4, 'Вы получаете 30%', 'С&nbsp;первой покупки каждого нового клиента')
S6 = page('dark', '<div class="box"><h2 class="t">Станьте партнёром HomeCheck</h2>'
                  '<p class="p">Ссылка на&nbsp;раздел — в&nbsp;описании.<br>Вопросы — пишите в&nbsp;Директ</p></div>'
          f'<div style="position:absolute;left:78px;top:780px">{flow(5, dark=True, scale=1.1)}</div>')

SLIDES = [S1, S2, S3, S4, S5, S6]

if __name__ == '__main__':
    for f in OUT.glob('0*.jpg'):
        f.unlink()
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for k, html in enumerate(SLIDES, 1):
            render(html, OUT / f'{k:02d}.jpg', pg)
        b.close()
    print('ok')
