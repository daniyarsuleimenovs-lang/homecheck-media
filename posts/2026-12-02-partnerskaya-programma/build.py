"""Пост «Партнёрская программа» (ср 02.12.2026). Третий стиль «продукт и данные», как пост 14.11:
крайние слайды тёмно-синие с телефоном (кабинет партнёра / страница «Партнёрам», выдуманные ссылка и код),
средние — светлый фон в клетку с белой карточкой из трёх шагов. Условия — со страницы homecheck.kz/partners/;
выплаты и суммы не упоминаем (решение 02.12). Первая версия (синий градиент + силуэты домов) отклонена командой."""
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
.dark{{background:radial-gradient(70% 50% at 85% 75%,rgba(45,140,255,.45) 0%,rgba(45,140,255,0) 70%),linear-gradient(170deg,#0F2E57 0%,#0B2545 60%,#081B33 100%);color:#fff}}
.dark .logo .h{{color:#fff}}
.paper{{background-color:#EAF2FC;background-image:linear-gradient(#D9E6F6 2px,transparent 2px),linear-gradient(90deg,#D9E6F6 2px,transparent 2px);background-size:90px 90px;background-position:-20px -20px}}
.box{{position:absolute;left:80px;top:200px;width:920px;display:flex;flex-direction:column;gap:26px}}
.t{{margin:0;font-size:84px;line-height:1.06;font-weight:800;letter-spacing:-.025em;text-wrap:balance}}
.p{{margin:0;font-size:46px;line-height:1.28;color:#1F3A5F;text-wrap:balance}}
.dark .p{{color:#fff;font-weight:700}}
.y{{color:{YEL}}}
.card{{position:absolute;left:80px;width:920px;background:#fff;border-radius:40px;padding:16px 48px;box-shadow:0 30px 70px rgba(11,37,69,.18),0 4px 12px rgba(11,37,69,.06)}}
.row{{display:flex;align-items:center;gap:36px;padding:58px 0;border-top:2px solid #E3ECF8}}
.row:first-child{{border-top:none}}
.ic{{flex:none;width:112px;height:112px;border-radius:30px;background:#E6F0FC;display:flex;align-items:center;justify-content:center;position:relative}}
.ic b{{position:absolute;left:-12px;top:-12px;width:46px;height:46px;border-radius:50%;background:{YEL};color:{NAVY};font-size:26px;font-weight:800;display:flex;align-items:center;justify-content:center}}
.row .p{{color:{NAVY};font-weight:600}}
.step{{position:absolute;left:80px;bottom:70px;display:flex;gap:12px}}
.step i{{display:block;width:56px;height:10px;border-radius:5px;background:#D3E2F4}}
.step i.on{{background:{BLUE}}}
.phone-in{{color:{NAVY}}}
"""

ICON = {
    'link': '<path d="M10 13a5 5 0 0 0 7.07 0l2.83-2.83a5 5 0 0 0-7.07-7.07L11.5 4.5"/><path d="M14 11a5 5 0 0 0-7.07 0L4.1 13.83a5 5 0 0 0 7.07 7.07L12.5 19.5"/>',
    'send': '<path d="M21 3 3 10.5l7 2.5 2.5 7L21 3Z"/><path d="m10 13 4.5-4.5"/>',
    'pct': '<path d="M19 5 5 19"/><circle cx="6.5" cy="6.5" r="2.5"/><circle cx="17.5" cy="17.5" r="2.5"/>',
    'web': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3a14 14 0 0 1 0 18a14 14 0 0 1 0-18"/>',
    'form': '<rect x="4.5" y="3" width="15" height="18" rx="2.5"/><path d="M8.5 8h7M8.5 12h7M8.5 16h4"/>',
    'ok': '<circle cx="12" cy="12" r="9"/><path d="m8 12.2 2.8 2.8L16 9.5"/>',
}


def icon(name, n):
    return (f'<span class="ic"><b>{n}</b><svg width="60" height="60" viewBox="0 0 24 24" fill="none" stroke="{BLUE}" '
            f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICON[name]}</svg></span>')


def logo():
    return '<span class="logo"><span class="h">Home</span><span class="c">Check.kz</span></span>'


def page(cls, inner):
    return (f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            f'<div class="s {cls}">{logo()}{inner}</div></body></html>')


def phone(inner, left, top, rot=-5, w=470):
    return (f'<div style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:960px;transform:rotate({rot}deg);transform-origin:center;'
            f'background:linear-gradient(160deg,#1F4E8C,#0B2545);border-radius:70px;padding:20px;box-shadow:0 50px 90px rgba(0,0,0,.35)">'
            f'<div class="phone-in" style="background:#F6FAFF;border-radius:52px;height:100%;padding:70px 34px 30px;position:relative;overflow:hidden">'
            f'<div style="position:absolute;left:50%;top:18px;width:130px;height:30px;margin-left:-65px;background:#0B2545;border-radius:15px"></div>{inner}</div></div>')


PHONE_LOGO = ('<div style="font-family:Barlow Condensed;font-size:42px;font-weight:700;margin-bottom:30px">'
              '<span style="color:#12253E">Home</span><span style="color:#049BE1">Check.kz</span></div>')
COPY = (f'<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="{BLUE}" stroke-width="2.2" stroke-linejoin="round">'
        '<rect x="8" y="8" width="12" height="12" rx="2.5"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/></svg>')


def field(label, value):
    return (f'<div style="font-size:24px;font-weight:700;color:#5B6B80;margin:26px 0 10px">{label}</div>'
            f'<div style="display:flex;align-items:center;justify-content:space-between;background:#fff;border:3px solid #D6E4F5;border-radius:22px;padding:18px 20px">'
            f'<span style="font-size:25px;font-weight:700;white-space:nowrap;margin-right:12px">{value}</span>{COPY}</div>')


def phone_cabinet():
    return (PHONE_LOGO +
            '<div style="font-size:24px;font-weight:800;letter-spacing:.08em;color:#2F4566">ПАРТНЁРАМ</div>'
            '<div style="font-size:40px;font-weight:800;line-height:1.15;margin-top:10px">Ваша ссылка и&nbsp;код</div>'
            + field('Ссылка', 'homecheck.kz/r/48K2') + field('Код', 'HC4821') +
            f'<div style="margin-top:34px;background:{BLUE};color:#fff;border-radius:22px;padding:24px;text-align:center;font-size:28px;font-weight:800;white-space:nowrap">Скопировать ссылку</div>')


def phone_partners():
    return (PHONE_LOGO +
            '<div style="font-size:24px;font-weight:800;letter-spacing:.08em;color:#2F4566">ПАРТНЁРСКАЯ ПРОГРАММА</div>'
            '<div style="font-size:42px;font-weight:800;line-height:1.15;margin:14px 0 20px">Рекомендуйте HomeCheck и&nbsp;получайте 30%</div>'
            '<div style="font-size:28px;line-height:1.35;color:#2F4566">Делитесь своей ссылкой или кодом</div>'
            f'<div style="margin-top:36px;background:{BLUE};color:#fff;border-radius:22px;padding:24px;text-align:center;font-size:32px;font-weight:800">Стать партнёром</div>')


def steps_slide(title, items, n):
    rows = ''.join(f'<div class="row">{icon(ic, i)}<p class="p">{t}</p></div>' for i, (ic, t) in enumerate(items, 1))
    bars = '<div class="step">' + ''.join(f'<i class="{"on" if k <= n else ""}"></i>' for k in (1, 2)) + '</div>'
    return page('paper', f'<div class="box"><h2 class="t">{title}</h2></div><div class="card" style="top:410px">{rows}</div>{bars}')


CODE_CARD = (f'<div style="position:absolute;left:80px;top:900px;width:330px;background:{YEL};border-radius:32px;padding:28px 32px;'
             f'box-shadow:0 24px 50px rgba(0,0,0,.3);color:{NAVY};z-index:2">'
             f'<div style="font-size:32px;font-weight:600">Ваш код</div>'
             f'<div style="font-size:76px;font-weight:800;line-height:1.05;letter-spacing:-.02em">HC4821</div></div>')

S1 = page('dark', '<div class="box"><h1 class="t">Рекомендуйте HomeCheck и&nbsp;получайте <span class="y">30%</span></h1>'
                  '<p class="p">с&nbsp;первой покупки каждого нового клиента</p></div>'
          + phone(phone_cabinet(), 520, 610, rot=-7, w=480) + CODE_CARD)
S2 = steps_slide('Как это работает', [('link', 'Вы получаете личную ссылку и&nbsp;код'),
                                      ('send', 'Делитесь ими с&nbsp;теми, кто выбирает квартиру'),
                                      ('pct', 'Новый клиент оплачивает первую покупку — вам&nbsp;30%')], 1)
S3 = steps_slide('Как подключиться', [('web', 'Зайдите на&nbsp;homecheck.kz в&nbsp;раздел «Партнёрам»'),
                                      ('form', 'Войдите по&nbsp;e-mail и&nbsp;заполните анкету'),
                                      ('ok', 'Ссылка и&nbsp;код появятся в&nbsp;кабинете')], 2)
S4 = page('dark', '<div class="box"><h2 class="t">Остались вопросы?</h2>'
                  '<p class="p">Напишите нам в&nbsp;<span class="y">Директ</span>&nbsp;— расскажем подробнее</p></div>'
          + phone(phone_partners(), 305, 560, rot=0))

SLIDES = [S1, S2, S3, S4]

if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for k, html in enumerate(SLIDES, 1):
            render(html, OUT / f'{k:02d}.jpg', pg)
        b.close()
    print('ok')
