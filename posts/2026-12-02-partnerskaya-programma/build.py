"""Пост «Партнёрская программа» (ср 02.12.2026). Вариант «В» (выбран командой 02.12): тёмно-синий фон,
типографика вместо карточек и значков. Обложка — заголовок и огромное жёлтое «30%», обрезанное нижним краем;
шаги — крупные жёлтые цифры прямо на фоне; финал — адрес раздела крупно жёлтым.
Условия — со страницы homecheck.kz/partners/; выплаты и суммы не упоминаем (решение 02.12).
Отклонено командой: синий градиент с силуэтами домов; телефоны с интерфейсом; белые карточки на тёмном фоне;
большой значок-самолётик; подзаголовок «с первой покупки каждого нового клиента» на обложке."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'templates'))
from playwright.sync_api import sync_playwright
from render import FONT_LOGO_URI, render

OUT = pathlib.Path(__file__).resolve().parent
YEL = '#FFC94D'

CSS = f"""
@font-face{{font-family:'Barlow Condensed';font-weight:700;src:url('{FONT_LOGO_URI}')}}
*{{box-sizing:border-box}} body{{margin:0}}
.s{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;color:#fff;
   background:radial-gradient(70% 50% at 85% 80%,rgba(45,140,255,.42) 0%,rgba(45,140,255,0) 70%),linear-gradient(170deg,#0F2E57 0%,#0B2545 60%,#081B33 100%)}}
.logo{{position:absolute;left:80px;top:64px;font-family:'Barlow Condensed';font-size:64px;font-weight:700;line-height:1;z-index:5}}
.logo .h{{color:#fff}} .logo .c{{color:#049BE1}}
.box{{position:absolute;left:80px;top:210px;width:920px;z-index:3}}
.lab{{font-size:30px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:{YEL}}}
.t{{margin:0;font-size:96px;line-height:1.04;font-weight:800;letter-spacing:-.03em;text-wrap:balance}}
.p{{margin:0;font-size:50px;line-height:1.24;font-weight:600;color:#fff;text-wrap:balance}}
.q{{margin:0;font-size:50px;line-height:1.24;font-weight:600;color:#CFE0F5;text-wrap:balance}}
.big{{position:absolute;font-weight:900;letter-spacing:-.07em;line-height:.8;white-space:nowrap;color:{YEL}}}
.rows{{position:absolute;left:80px;top:470px;width:920px}}
.row{{display:flex;align-items:center;gap:44px;padding:52px 0;border-top:2px solid rgba(255,255,255,.16)}}
.row:first-child{{border-top:none;padding-top:20px}}
.num{{flex:none;width:110px;font-size:160px;font-weight:900;line-height:.8;letter-spacing:-.06em;color:{YEL}}}
"""


def page(inner):
    return (f'<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="s">'
            f'<span class="logo"><span class="h">Home</span><span class="c">Check.kz</span></span>{inner}</div></body></html>')


def steps(title, items):
    rows = ''.join(f'<div class="row"><span class="num">{i}</span><p class="p">{t}</p></div>' for i, t in enumerate(items, 1))
    return page(f'<div class="box"><div class="lab">Партнёрская программа</div><h2 class="t" style="margin-top:26px">{title}</h2></div>'
                f'<div class="rows">{rows}</div>')


S1 = page('<div class="box"><div class="lab">Партнёрская программа</div>'
          '<h1 class="t" style="margin-top:26px">Рекомендуйте HomeCheck и&nbsp;получайте 30%</h1></div>'
          '<div class="big" style="left:44px;bottom:-70px;font-size:600px">30%</div>')
S2 = steps('Как это работает', ['Получите свою ссылку',
                                'Отправьте её тому, кто покупает квартиру',
                                'Он оплачивает первую покупку — вам&nbsp;30%'])
S3 = steps('Как подключиться', ['Перейдите на&nbsp;homecheck.kz/partners',
                                'Войдите по&nbsp;e-mail и&nbsp;заполните анкету',
                                'Ссылка появится в&nbsp;вашем кабинете'])
S4 = page('<div class="box"><div class="lab">Партнёрская программа</div>'
          '<h2 class="t" style="margin-top:26px">Остались вопросы?</h2>'
          '<p class="q" style="margin-top:30px">Напишите нам в&nbsp;Директ&nbsp;— расскажем подробнее</p></div>'
          '<div style="position:absolute;left:80px;bottom:110px;width:940px;z-index:3">'
          '<div class="q" style="font-size:40px">Раздел для партнёров</div>'
          f'<div style="font-size:100px;font-weight:900;letter-spacing:-.04em;line-height:1.05;color:{YEL};margin-top:14px">homecheck.kz/<br>partners</div></div>')

SLIDES = [S1, S2, S3, S4]

if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        for k, html in enumerate(SLIDES, 1):
            render(html, OUT / f'{k:02d}.jpg', pg)
        b.close()
    print('ok')
