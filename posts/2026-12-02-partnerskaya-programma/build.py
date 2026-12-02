"""Пост «Партнёрская программа» (ср 02.12.2026). Все 4 слайда тёмно-синие (как крайние слайды третьего стиля),
без телефонов: обложка — жёлтое «30%» и карточка-ссылка; шаги — в белых карточках; финал — вопросы в Директ
и та же карточка-ссылка. Условия — со страницы homecheck.kz/partners/; выплаты и суммы не упоминаем (решение 02.12).
Отклонено командой: синий градиент с силуэтами домов; тёмные крайние + светлые средние слайды с телефонами."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'templates'))
from playwright.sync_api import sync_playwright
from render import FONT_LOGO_URI, render

OUT = pathlib.Path(__file__).resolve().parent
NAVY, BLUE, YEL = '#0B2545', '#1768CE', '#FFC94D'
LINK = 'homecheck.kz/partners'

CSS = f"""
@font-face{{font-family:'Barlow Condensed';font-weight:700;src:url('{FONT_LOGO_URI}')}}
*{{box-sizing:border-box}} body{{margin:0}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;color:#fff;
   background:radial-gradient(70% 50% at 85% 80%,rgba(45,140,255,.42) 0%,rgba(45,140,255,0) 70%),linear-gradient(170deg,#0F2E57 0%,#0B2545 60%,#081B33 100%)}}
.logo{{position:absolute;left:80px;top:64px;font-family:'Barlow Condensed';font-size:64px;font-weight:700;line-height:1}}
.logo .h{{color:#fff}} .logo .c{{color:#049BE1}}
.box{{position:absolute;left:80px;top:200px;width:920px}}
.t{{margin:0;font-size:84px;line-height:1.06;font-weight:800;letter-spacing:-.025em;text-wrap:balance}}
.p{{margin:0;font-size:46px;line-height:1.28;font-weight:600;color:#CFE0F5;text-wrap:balance}}
.n{{font-size:330px;line-height:.86;font-weight:800;letter-spacing:-.05em;color:{YEL}}}
.y{{color:{YEL}}}
.card{{position:absolute;left:80px;width:920px;background:#fff;color:{NAVY};border-radius:40px;box-shadow:0 30px 70px rgba(0,0,0,.35)}}
.steps{{padding:16px 48px}}
.row{{display:flex;align-items:center;gap:36px;padding:58px 0;border-top:2px solid #E3ECF8}}
.row:first-child{{border-top:none}}
.row .p{{color:{NAVY};font-weight:600}}
.ic{{flex:none;width:112px;height:112px;border-radius:30px;background:#E6F0FC;display:flex;align-items:center;justify-content:center;position:relative}}
.ic b{{position:absolute;left:-12px;top:-12px;width:46px;height:46px;border-radius:50%;background:{YEL};color:{NAVY};font-size:26px;font-weight:800;display:flex;align-items:center;justify-content:center}}
.link{{display:flex;align-items:center;gap:30px;padding:30px 40px}}
.step{{position:absolute;left:80px;bottom:70px;display:flex;gap:12px}}
.step i{{display:block;width:56px;height:10px;border-radius:5px;background:rgba(255,255,255,.22)}}
.step i.on{{background:{YEL}}}
"""

ICON = {
    'link': '<path d="M10 13a5 5 0 0 0 7.07 0l2.83-2.83a5 5 0 0 0-7.07-7.07L11.5 4.5"/><path d="M14 11a5 5 0 0 0-7.07 0L4.1 13.83a5 5 0 0 0 7.07 7.07L12.5 19.5"/>',
    'send': '<path d="M21 3 3 10.5l7 2.5 2.5 7L21 3Z"/><path d="m10 13 4.5-4.5"/>',
    'pct': '<path d="M19 5 5 19"/><circle cx="6.5" cy="6.5" r="2.5"/><circle cx="17.5" cy="17.5" r="2.5"/>',
    'web': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3a14 14 0 0 1 0 18a14 14 0 0 1 0-18"/>',
    'form': '<rect x="4.5" y="3" width="15" height="18" rx="2.5"/><path d="M8.5 8h7M8.5 12h7M8.5 16h4"/>',
    'ok': '<circle cx="12" cy="12" r="9"/><path d="m8 12.2 2.8 2.8L16 9.5"/>',
    'copy': '<rect x="8" y="8" width="12" height="12" rx="2.5"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/>',
}


def svg(name, size=60, color=BLUE, w=2):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICON[name]}</svg>')


def icon(name, n=None):
    return f'<span class="ic">{f"<b>{n}</b>" if n else ""}{svg(name)}</span>'


def page(inner):
    return (f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="s">'
            f'<span class="logo"><span class="h">Home</span><span class="c">Check.kz</span></span>{inner}</div></body></html>')


def link_card(top):
    return (f'<div class="card link" style="top:{top}px">{icon("link")}'
            f'<span style="flex:1;font-size:50px;font-weight:800;letter-spacing:-.01em">{LINK}</span>{svg("copy", 52, "#9DBFE9", 2.2)}</div>')


def steps_slide(title, items, n):
    rows = ''.join(f'<div class="row">{icon(ic, i)}<p class="p">{t}</p></div>' for i, (ic, t) in enumerate(items, 1))
    bars = '<div class="step">' + ''.join(f'<i class="{"on" if k <= n else ""}"></i>' for k in (1, 2)) + '</div>'
    return page(f'<div class="box"><h2 class="t">{title}</h2></div><div class="card steps" style="top:410px">{rows}</div>{bars}')


S1 = page('<div class="box"><h1 class="t">Рекомендуйте HomeCheck и&nbsp;получайте</h1>'
          '<div class="n" style="margin-top:44px">30%</div>'
          '<p class="p" style="margin-top:40px">с&nbsp;первой покупки каждого нового клиента</p></div>'
          + link_card(1080))
S2 = steps_slide('Как это работает', [('link', 'Получите свою ссылку'),
                                      ('send', 'Отправьте её тому, кто покупает квартиру'),
                                      ('pct', 'Он оплачивает первую покупку — вам&nbsp;30%')], 1)
S3 = steps_slide('Как подключиться', [('web', 'Перейдите на&nbsp;homecheck.kz/partners'),
                                      ('form', 'Войдите по&nbsp;e-mail и&nbsp;заполните анкету'),
                                      ('ok', 'Ссылка появится в&nbsp;вашем кабинете')], 2)
S4 = page('<div class="box"><h2 class="t">Остались вопросы?</h2>'
          '<p class="p" style="margin-top:30px">Напишите нам в&nbsp;<span class="y">Директ</span>&nbsp;— расскажем подробнее</p></div>'
          f'<div style="position:absolute;left:80px;top:610px;width:300px;height:300px;border-radius:50%;background:{YEL};'
          f'display:flex;align-items:center;justify-content:center">{svg("send", 160, NAVY, 1.8)}</div>'
          + link_card(1080))

SLIDES = [S1, S2, S3, S4]

if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for k, html in enumerate(SLIDES, 1):
            render(html, OUT / f'{k:02d}.jpg', pg)
        b.close()
    print('ok')
