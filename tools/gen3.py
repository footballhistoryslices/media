# Batch 3: 11-21 December 2026. Output: build3/
import math, pathlib, re, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gen import *          # CSS, LOGO, page, footer, this_day, stat, bar, slide, tag, pic, recolor, striker, st, fans

B = pathlib.Path('build3'); B.mkdir(exist_ok=True)
INK = '#1C1A16'; CREAM = '#F3ECDD'; GOLD = '#E5A93B'; GREEN = '#0F3B2E'; DARK = '#141414'; RED = '#C8452B'

def pl(pts, w, ink, op=None):
    o = f' stroke-opacity="{op}"' if op else ''
    return f'<polyline points="{pts}" fill="none" stroke="{ink}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{o}/>'
def svg_news(inner):
    return f'<svg aria-hidden="true" width="888" height="290" viewBox="0 0 888 290" style="position:absolute;left:0;top:0">{inner}</svg>'
def fig_news(inner, left, top=-12, size=300):
    return f'<svg role="img" aria-label="Pictogram" width="{size}" height="{size}" viewBox="0 0 600 600" style="position:absolute;left:{left}px;top:{top}px">{inner}</svg>'
HORIZON = f'<line x1="0" y1="262" x2="888" y2="262" stroke="{INK}" stroke-width="2" stroke-opacity=".3"/>'
def ink(name): return recolor(pic(name), INK)
def cream(name): return recolor(pic(name), CREAM).replace('stroke="#141414" stroke-width="6" stroke-linecap="round" stroke-opacity="0.35"', f'stroke="{CREAM}" stroke-width="6" stroke-linecap="round" stroke-opacity="0.35"')
def cta():
    return (f'<div style="margin-top:34px;margin-bottom:30px;background:{GOLD};color:{GREEN};border-radius:12px;padding:20px 28px 24px;display:flex;align-items:center;justify-content:center;'
            f'font-family:Anton,sans-serif;font-size:38px;letter-spacing:2px;text-align:center;line-height:1.1">FOLLOW FOR A FOOTBALL HISTORY SLICE EVERY DAY</div>')
def board(x, y, w, h, l1, v1, l2, v2, size=40):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{INK}"/>'
            f'<text x="{x+26}" y="{y+h*0.5-24}" fill="{CREAM}" font-family="Anton" font-size="{size}" letter-spacing="2">{l1}</text>'
            f'<text x="{x+w-26}" y="{y+h*0.5-20}" fill="{GOLD}" font-family="Anton" font-size="{size+14}" text-anchor="end">{v1}</text>'
            f'<line x1="{x+20}" y1="{y+h/2}" x2="{x+w-20}" y2="{y+h/2}" stroke="{CREAM}" stroke-opacity=".3" stroke-width="2"/>'
            f'<text x="{x+26}" y="{y+h-24}" fill="{CREAM}" font-family="Anton" font-size="{size}" letter-spacing="2">{l2}</text>'
            f'<text x="{x+w-26}" y="{y+h-20}" fill="{GOLD}" font-family="Anton" font-size="{size+14}" text-anchor="end">{v2}</text>')
def label(x, y, t, size=22):
    return f'<text x="{x}" y="{y}" text-anchor="middle" fill="{INK}" font-family="Inter" font-weight="700" font-size="{size}" letter-spacing="5">{t}</text>'
def far_goal(x, y=196, w=180, h=60):  # wider than tall, small and far
    net = ''.join(f'<line x1="{x+i*30}" y1="{y-h}" x2="{x+i*30}" y2="{y}"/>' for i in range(1, w//30))
    net += ''.join(f'<line x1="{x}" y1="{y-h+j*15}" x2="{x+w}" y2="{y-h+j*15}"/>' for j in range(1, h//15))
    return (f'<line x1="0" y1="{y}" x2="888" y2="{y}" stroke="{INK}" stroke-width="2" stroke-opacity=".3"/>'
            f'<path d="M{x} {y} V{y-h} H{x+w} V{y}" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
            f'<g stroke="{INK}" stroke-width="1.5" stroke-opacity=".3">{net}</g>')
def ball(x, y, r, fill='#FBF7EE'):
    p = ' '.join(f'{x+math.sin(math.radians(a))*r*.4:.1f},{y-math.cos(math.radians(a))*r*.4:.1f}' for a in range(0, 360, 72))
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="{max(3, r/5):.0f}"/><polygon points="{p}" fill="{DARK}"/>'

out = {}
# ================= THIS DAY =================
def TD(name, no, date, h1, h2, sub, cols, scene, source):
    out[name] = this_day(no, date, h1, h2, sub, cols, scene, source, hatch_h=0)

TD('thisday-nycfc', '008', 'SATURDAY, 11 DECEMBER 2021', 'NEW YORK CITY WIN', 'THEIR FIRST MLS CUP',
   '1–1 in Portland, then 4–2 on penalties',
   ('<b>PROVIDENCE PARK, PORTLAND.</b> New York City FC visited Portland Timbers in the MLS Cup final on a Saturday in December 2021.',
    'Taty Castellanos put NYCFC ahead on 41 minutes. Felipe Mora equalised deep into stoppage time, and extra time brought no goals.',
    'Keeper Sean Johnson saved 2 penalties and Alexander Callens scored the decider. It was the club’s <b>first major trophy</b>.'),
   svg_news(HORIZON + board(430, 24, 420, 190, 'NYCFC', '4', 'PORTLAND', '2', 44) + label(640, 246, 'ON PENALTIES')) + fig_news(ink('trophy_lift'), 70, -6),
   'SOURCES: MLSSOCCER.COM · ESPN · OPB')
TD('thisday-enyimba', '009', 'FRIDAY, 12 DECEMBER 2003', 'ENYIMBA ARE', 'CHAMPIONS OF AFRICA',
   'The first Nigerian club to win the CAF Champions League',
   ('<b>ISMAILIA, EGYPT.</b> Enyimba of Aba arrived to face Ismaily on a Friday in December 2003, holding a 2–0 lead from the first leg.',
    'Ismaily were awarded a penalty after 27 minutes and, after a long protest, scored it. Enyimba held on for the rest of the match.',
    'They lost the night <b>1–0</b> but won 2–1 on aggregate. A year later they were champions of Africa <b>again</b>.'),
   svg_news(HORIZON + board(430, 24, 420, 190, 'ENYIMBA', '2', 'ISMAILY', '1', 44) + label(640, 246, 'ON AGGREGATE')) + fig_news(ink('celebrate'), 70, -6),
   'SOURCES: IRISH TIMES · CAF · GOAL')
TD('thisday-flamengo', '010', 'SUNDAY, 13 DECEMBER 1981', 'FLAMENGO RULE', 'THE WORLD',
   'Zico’s side beat Liverpool 3–0 in Tokyo',
   ('<b>TOKYO.</b> Flamengo, champions of South America, met Liverpool, champions of Europe, for the Intercontinental Cup before 62,000.',
    'Nunes scored on 12 minutes, Adílio on 34 and Nunes again on 41. All 3 goals came in the first half.',
    'It finished <b>3–0</b>: Flamengo’s first world title. Zico was named man of the match.'),
   svg_news(HORIZON + board(430, 36, 420, 200, 'FLAMENGO', '3', 'LIVERPOOL', '0', 44)) + fig_news(st, 70, -12),
   'SOURCES: LFCHISTORY.NET · RSSSF · GOAL')
TD('thisday-city-arsenal', '011', 'SATURDAY, 14 DECEMBER 2013', 'NINE GOALS AT', 'THE ETIHAD',
   'Manchester City 6–3 Arsenal, the league leaders',
   ('<b>MANCHESTER.</b> Arsenal arrived at the Etihad on top of the Premier League. Sergio Agüero opened the scoring for City early on.',
    'Theo Walcott scored twice for Arsenal. Álvaro Negredo, David Silva and Fernandinho, with 2, kept City in front.',
    'Per Mertesacker and a late Yaya Touré penalty completed the scoring: <b>6–3</b>.'),
   svg_news(HORIZON + board(430, 36, 420, 200, 'MAN CITY', '6', 'ARSENAL', '3', 44)) + fig_news(ink('knee_slide'), 70, -8),
   'SOURCES: 11V11 · UEFA.COM · MANCITY.COM')

doc = (f'<g transform="rotate(-4 170 140)"><rect x="60" y="22" width="220" height="232" rx="6" fill="#FBF7EE" stroke="{INK}" stroke-width="5"/>'
       f'<text x="170" y="64" text-anchor="middle" fill="{INK}" font-family="Anton" font-size="28" letter-spacing="3">CONTRACT</text>'
       + ''.join(f'<line x1="88" y1="{90+i*24}" x2="{252 if i % 3 else 222}" y2="{90+i*24}" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-opacity=".7"/>' for i in range(6))
       + f'<g transform="rotate(-12 172 200)"><rect x="82" y="174" width="180" height="56" rx="6" fill="none" stroke="{RED}" stroke-width="6"/><text x="172" y="216" text-anchor="middle" fill="{RED}" font-family="Anton" font-size="42" letter-spacing="3">EXPIRED</text></g></g>')
gate = (f'<g fill="{INK}"><rect x="650" y="70" width="22" height="192"/><rect x="824" y="70" width="22" height="192"/></g>'
        f'<g stroke="{INK}" stroke-width="6" stroke-linecap="round" fill="none"><path d="M672 100 L736 128 V250 L672 262"/><line x1="694" y1="110" x2="694" y2="258"/><line x1="716" y1="119" x2="716" y2="254"/><path d="M824 100 L778 124 V246 L824 262"/><line x1="801" y1="112" x2="801" y2="254"/></g>')
TD('thisday-bosman', '012', 'FRIDAY, 15 DECEMBER 1995', 'THE BOSMAN RULING', 'CHANGES TRANSFERS',
   'A European court ruled for a player from RFC Liège',
   ('<b>EUROPEAN COURT OF JUSTICE.</b> Jean-Marc Bosman’s move from RFC Liège to French club Dunkerque had fallen through in 1990.',
    'His contract had expired. On a Friday in December 1995 the court ruled in his favour, in case C-415/93.',
    'Out-of-contract EU players could now move to another EU country <b>without a fee</b>. Limits on EU nationals in club teams ended.'),
   svg_news(HORIZON + doc + gate) + fig_news(ink('dribble'), 345, -12),
   'SOURCES: EUR-LEX · FIFPRO')

head_only = ('<ellipse cx="290" cy="562" rx="70" ry="9" fill="#1C1A16" fill-opacity="0.15"/>' + pl('268,392 236,462 262,528', 30, INK) + pl('268,392 316,452 352,508', 30, INK)
             + pl('282,255 268,392', 46, INK) + pl('281,264.6 214,262 176,222', 28, INK) + pl('281,264.6 326,300 362,332', 28, INK)
             + f'<circle cx="330" cy="220" r="34" fill="{INK}"/>' + pl('372,222 396,234', 7, INK, .35) + pl('370,246 394,254', 7, INK, .35) + ball(432, 262, 28))
TD('thisday-america', '013', 'SUNDAY, 16 DECEMBER 2018', 'AMÉRICA WIN', 'TITLE NUMBER 13',
   'Edson Álvarez scores both goals against Cruz Azul',
   ('<b>ESTADIO AZTECA, MEXICO CITY.</b> Club América and Cruz Azul met in the second leg of the Apertura final on a Sunday in December 2018.',
    'The first leg had finished 0–0. In the second half of the final, Edson Álvarez made the difference.',
    'He scored <b>twice</b> in a 2–0 win. It was América’s <b>13th</b> Mexican league title.'),
   svg_news(far_goal(292, 196, 180, 60) + board(496, 36, 360, 200, 'AMÉRICA', '2', 'CRUZ AZUL', '0', 40)) + fig_news(head_only, 40, -10),
   'SOURCES: ESPN · NBC SPORTS · SPORTS ILLUSTRATED')

run69 = (f'<text x="196" y="188" text-anchor="middle" fill="{INK}" font-family="Anton" font-size="180">69</text>'
         f'<line x1="70" y1="180" x2="322" y2="60" stroke="{RED}" stroke-width="16" stroke-linecap="round"/>' + label(196, 238, 'UNBEATEN, ENDED'))
TD('thisday-hearts', '014', 'SUNDAY, 17 DECEMBER 2017', 'HEARTS END', 'CELTIC’S LONG RUN',
   '4–0 at Tynecastle, after 69 domestic games unbeaten',
   ('<b>TYNECASTLE, EDINBURGH.</b> Celtic arrived on a Sunday in December 2017 without a domestic defeat since May 2016.',
    '16-year-old Harry Cochrane opened the scoring. Kyle Lafferty added a second before half-time.',
    'Milinković scored twice, once from a penalty. <b>4–0</b>. The run is widely cited as a British record.'),
   svg_news(HORIZON + run69 + board(430, 36, 420, 200, 'HEARTS', '4', 'CELTIC', '0', 44)),
   'SOURCES: FOURFOURTWO · ESPN · NBC SPORTS')
TD('thisday-final2022', '015', 'SUNDAY, 18 DECEMBER 2022', 'ARGENTINA WIN', 'A FINAL FOR THE AGES',
   '3–3 against France in Lusail, then 4–2 on penalties',
   ('<b>LUSAIL, QATAR.</b> Argentina met France, the holders, in the World Cup final on a Sunday in December 2022.',
    'Kylian Mbappé scored a hat-trick, only the second in a men’s World Cup final after Geoff Hurst in 1966.',
    'It finished <b>3–3</b> after extra time. Argentina won the shootout <b>4–2</b> to become world champions.'),
   svg_news(HORIZON + board(430, 24, 420, 190, 'ARGENTINA', '3', 'FRANCE', '3', 44) + label(640, 246, '4–2 ON PENALTIES')) + fig_news(ink('keeper_dive'), 60, -10),
   'SOURCES: FOX SPORTS · GUINNESS · ESPN')

dive = (pl('380,388 462,378 540,336', 30, INK) + pl('380,388 456,430 538,424', 30, INK) + pl('250,362 380,388', 46, INK)
        + pl('262,372 244,438 196,468', 28, INK) + pl('262,358 322,300 404,282', 28, INK) + f'<circle cx="196" cy="340" r="34" fill="{INK}"/>'
        + ball(104, 326, 30) + pl('558,370 596,362', 7, INK, .35) + pl('560,396 600,396', 7, INK, .35)
        + '<ellipse cx="320" cy="562" rx="150" ry="10" fill="#1C1A16" fill-opacity="0.15"/>')
TD('thisday-palomita', '016', 'SUNDAY, 19 DECEMBER 1971', '“LA PALOMITA”', 'A DIVE INTO HISTORY',
   'Aldo Poy’s flying header wins a Rosario derby',
   ('<b>BUENOS AIRES.</b> Rosario Central met great rivals Newell’s Old Boys in a Nacional semi-final at River Plate’s Monumental.',
    'Early in the second half, Aldo Poy threw himself forward and headed in. The goal became known as <i>la palomita</i>, the little dove.',
    'Central won <b>1–0</b>, then took their first professional league title. Some fans still re-stage the header every December.'),
   svg_news(far_goal(40, 200, 180, 60) + board(590, 54, 270, 160, 'CENTRAL', '1', 'NEWELL’S', '0', 32) ) + fig_news(dive, 245, -20, 320),
   'SOURCES: PERFIL · 442 · LA CAPITAL')
TD('thisday-vasco', '017', 'WEDNESDAY, 20 DECEMBER 2000', 'FROM 3–0 DOWN', 'VASCO WIN 4–3',
   'A comeback away to Palmeiras decides the Copa Mercosur',
   ('<b>SÃO PAULO.</b> The final went to a third match at Palmeiras’ ground. By half-time the home side led Vasco da Gama 3–0.',
    'Romário scored 2 penalties and Juninho Paulista levelled. Vasco were down to 10 men after Júnior Baiano’s late red card.',
    'Romário completed his hat-trick in stoppage time: <b>4–3</b>, and the cup went to Vasco.'),
   svg_news(HORIZON + board(30, 24, 380, 180, 'PALMEIRAS', '3', 'VASCO', '0', 38) + label(220, 244, 'HALF-TIME')
            + board(478, 24, 380, 180, 'PALMEIRAS', '3', 'VASCO', '4', 38) + label(668, 244, 'FULL TIME')
            + f'<path d="M422 114 H462 M448 100 L464 114 L448 128" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'),
   'SOURCES: NETVASCO · LANCE · TRIVELA')

# ================= STATS =================
def S(*a, **k): return stat(*a, **k).replace('margin-top:150px', 'margin-top:96px')
def pic_style(l, t, s=330): return f'left:{l}px;top:{t}px;width:{s}px;height:{s}px'
note = lambda t, w=850: f'<div style="width:{w}px;box-sizing:border-box;border:3px solid rgba(243,236,221,.55);border-radius:16px;padding:24px 32px;font-size:30px;line-height:1.4">{t}</div>'
nh = lambda s: f'<b style="font-family:Anton,sans-serif;letter-spacing:2px;color:{GOLD};font-weight:400;font-size:32px">{s}</b><br>'
who = lambda n, rest: f'<b style="color:#F3ECDD">{n}</b> · {rest}'

out['stat-mbappe'] = S('008', '22', 400, 'MEN’S WORLD CUP GOALS', who('Kylian Mbappé', 'France · 2018 to 2026'),
    bar('<b>Mbappé</b> · France', '22', 100, True) + bar('<b>Messi</b> · Argentina', '21', 95, False),
    note(nh('TOURNAMENT BY TOURNAMENT') + '4 goals in 2018 · 8 in 2022 · 10 in 2026'),
    cream('striker_shot'), pic_style(690, 120), 'Sources: Guinness, Real Madrid', lm=30)
out['stat-ceni'] = S('009', '131', 370, 'GOALS FROM A GOALKEEPER', who('Rogério Ceni', 'São Paulo, Brazil'),
    bar('<b>Penalties</b>', '69', 100, True) + bar('<b>Free-kick situations</b>', '62', 90, False),
    note(nh('GUINNESS COUNT: 129') + 'Official matches only: a goalkeeper’s record.'),
    cream('keeper_ready'), pic_style(690, 130), 'Sources: São Paulo FC, Guinness', lm=26)
out['stat-milan'] = S('010', '58', 400, 'SERIE A GAMES UNBEATEN', who('AC Milan', 'May 1991 to March 1993 · 40 wins, 18 draws'),
    bar('<b>Milan</b> · 1991–1993', '58', 100, True) + bar('<b>Juventus</b> · next longest, ended 2012', '49', 84, False),
    note(nh('THE END') + 'Parma won 1–0 in Milan on 21 March 1993.'),
    cream('celebrate'), pic_style(690, 120), 'Sources: Guinness, RSSSF', lm=30)
out['stat-milla'] = S('011', '42', 400, 'YEARS OLD AND SCORING', who('Roger Milla', 'Cameroon v Russia · 28 June 1994'),
    bar('<b>Milla</b> · 1994', '42 yrs 39 days', 100, True) + bar('<b>Ronaldo</b> · next oldest, 2026', '41 yrs 147 days', 98.4, False),
    note(nh('STILL THE OLDEST') + 'No older player has scored at a men’s World Cup.'),
    cream('dribble'), pic_style(690, 120), 'Sources: Guinness, FIFA, beIN', lm=30)
out['stat-campnou'] = S('012', '91,648', 285, 'AT A WOMEN’S CLUB MATCH', who('Barcelona 5–1 Wolfsburg', 'Camp Nou · 22 April 2022'),
    '', note(nh('A RECORD CROWD') + 'The most for a women’s club match. Bigger crowds are credited to the unofficial 1971 World Cup in Mexico.', 540),
    fans, 'right:60px;top:760px;width:340px;height:340px', 'Sources: Guinness, FC Barcelona', lm=58)
line90 = (f'<div style="margin-bottom:14px"><div style="position:relative;height:60px">'
          f'<div style="position:absolute;left:0;right:0;top:24px;height:12px;border-radius:6px;background:rgba(243,236,221,.18)"></div>'
          f'<div style="position:absolute;left:0;top:6px;width:48px;height:48px;border-radius:24px;background:{GOLD};box-sizing:border-box;border:6px solid {CREAM}"></div></div>'
          f'<div style="display:flex;justify-content:space-between;font-size:26px;margin-top:10px"><span style="color:{GOLD};font-weight:700">Goal: 10.8 seconds</span><span style="opacity:.7">90 minutes</span></div></div>')
out['stat-sukur'] = S('013', '11', 400, 'SECONDS TO SCORE', who('Hakan Şükür', 'Turkey v South Korea · 29 June 2002'),
    line90, note(nh('STILL THE FASTEST') + 'The quickest goal at a men’s World Cup. Turkey won the third-place match 3–2.'),
    cream('striker_shot'), pic_style(690, 120), 'Sources: Guinness, beIN Sports', lm=30)
coin = (f'<circle cx="300" cy="300" r="190" fill="{GOLD}" stroke="{CREAM}" stroke-width="10"/><circle cx="300" cy="300" r="150" fill="none" stroke="{GREEN}" stroke-width="8" stroke-dasharray="3 14" stroke-linecap="round"/>'
        f'<text x="300" y="380" text-anchor="middle" font-family="Anton" font-size="230" fill="{GREEN}">€</text>')
out['stat-neymar'] = S('014', '€222M', 240, 'FOR ONE PLAYER', who('Neymar', 'Barcelona to Paris Saint-Germain · August 2017'),
    bar('<b>Neymar</b> · 2017', '€222m', 100, True) + bar('<b>Mbappé</b> · next highest fee', '€180m', 81, False),
    note(nh('AS OF DECEMBER 2026') + 'No single transfer fee has beaten it.'),
    coin, pic_style(720, 115, 290), 'Sources: Guinness, FootballTransfers', lm=36)
dots = lambda n, cols, d, gap: (f'<div style="display:grid;grid-template-columns:repeat({cols},{d}px);gap:{gap}px;margin-bottom:10px">' + ''.join(f'<div style="width:{d}px;height:{d}px;border-radius:{d}px;background:{GOLD}"></div>' for _ in range(n)) + '</div>')
out['stat-haaland'] = S('015', '36', 400, 'PREMIER LEAGUE GOALS', who('Erling Haaland', 'Manchester City · 2022–23'),
    dots(36, 18, 34, 15), note(nh('STILL STANDING') + 'The most by one player in a Premier League season. It was his first in England.'),
    cream('striker_shot'), pic_style(690, 120), 'Sources: Guinness, Premier League', lm=30)
out['stat-lewandowski'] = S('016', '5', 400, 'GOALS IN 8 MIN 59 SEC', who('Robert Lewandowski', 'Bayern · 22 September 2015'),
    dots(5, 5, 90, 36), note(nh('OFF THE BENCH') + 'He came on at half-time and Bayern beat Wolfsburg 5–1. Still the fastest 5 goals by one player in the Bundesliga.'),
    cream('celebrate'), pic_style(600, 130, 360), 'Sources: Guinness, UEFA.com', lm=30)
out['stat-mourinho'] = S('017', '150', 360, 'HOME GAMES UNBEATEN', who('José Mourinho', 'league, 2002–2011 · 125 wins, 25 draws'),
    bar('<b>Porto</b>', '38', 63, False) + bar('<b>Chelsea</b>', '60', 100, True) + bar('<b>Inter</b>', '38', 63, False) + bar('<b>Real Madrid</b>', '14', 23, False), '',
    cream('manager_point'), pic_style(660, 120, 360), 'Sources: Football Writers, B/R', lm=26)

# ================= THIRD SLOTS =================
chip = lambda big, txt, bg, fg, bigc, w=210, bs=92: f'<div style="background:{bg};color:{fg};border-radius:16px;padding:24px 30px;display:flex;align-items:center;gap:28px"><div style="font-family:Anton,sans-serif;font-size:{bs}px;line-height:1;color:{bigc};min-width:{w}px">{big}</div><div style="font-size:31px;font-weight:700;line-height:1.3">{txt}</div></div>'

# Gone But Not Forgotten: Cup Winners' Cup (generic dashed trophy, not the real design)
ghost = (f'<svg viewBox="0 0 200 230" width="290" height="334" role="img" aria-label="Dashed outline of a trophy" fill="none" stroke="{GOLD}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="10 12">'
         '<path d="M50 20 H150 V70 C150 112 128 134 100 134 C72 134 50 112 50 70 Z"/><path d="M50 36 H22 C22 78 40 90 62 92 M150 36 H178 C178 78 160 90 138 92"/><path d="M100 134 V174"/><path d="M62 214 H138 L124 174 H76 Z"/></svg>')
dk = 'rgba(243,236,221,.08);border:2px solid rgba(243,236,221,.25)'
out['gone-cupwinnerscup'] = page(f'''<div style="width:1080px;height:1350px;box-sizing:border-box;padding:72px;background:{DARK};color:{CREAM};font-family:Inter,sans-serif;display:flex;flex-direction:column">
<div style="display:flex"><div style="border:3px solid {GOLD};color:{GOLD};font-family:Anton,sans-serif;font-size:36px;letter-spacing:2px;padding:6px 22px 8px;border-radius:6px">GONE BUT NOT FORGOTTEN</div></div>
<div style="display:flex;align-items:center;justify-content:space-between;margin-top:40px"><div><div style="font-family:Anton,sans-serif;font-size:106px;line-height:1.02">THE CUP<br>WINNERS’<br>CUP</div><div style="margin-top:14px;font-family:'DM Serif Display',serif;font-style:italic;font-size:60px;color:{GOLD}">1961 – 1999</div></div>{ghost}</div>
<div style="margin-top:20px;font-size:34px;line-height:1.4;color:#E4DDCF">A European competition just for national cup winners.</div>
<div style="margin-top:24px;margin-bottom:28px;display:flex;flex-direction:column;gap:16px">
{chip('1961', 'Fiorentina win the first final, over 2 legs against Rangers', dk, CREAM, GOLD)}
{chip('4', 'wins for Barcelona, the most. No club won it 2 years running', dk, CREAM, GOLD)}
{chip('1999', 'Lazio beat Mallorca 2–1 at Villa Park in the last final', dk, CREAM, GOLD)}
</div><div style="flex:1"></div>
{footer(True, 'Sources: UEFA.com')}</div>''')

# Did You Know: cards
out['dyk-cards-1'] = slide(CREAM, '#16201B', tag('DID YOU KNOW?', False), f'''<div style="margin-top:36px;height:600px;display:flex;justify-content:center"><svg viewBox="0 0 600 600" width="600" height="600" role="img" aria-label="Pictogram of a referee holding up a gold card">{pic('referee_card')}</svg></div>
<div style="margin-top:34px;font-family:'DM Serif Display',serif;font-size:92px;line-height:1.04;letter-spacing:-1px">Football’s cards began <span style="font-style:italic;color:#0F3B2E">at a traffic light.</span></div>''', 'SWIPE →', 1, 3)
light = (f'<svg viewBox="0 0 220 520" width="196" height="462" role="img" aria-label="Traffic light"><rect x="30" y="10" width="160" height="400" rx="30" fill="{DARK}" stroke="{CREAM}" stroke-width="7"/>'
         f'<circle cx="110" cy="88" r="52" fill="{RED}"/><circle cx="110" cy="210" r="52" fill="{GOLD}"/><circle cx="110" cy="332" r="52" fill="#2E3A35"/><rect x="96" y="410" width="28" height="104" fill="{CREAM}"/></svg>')
cardrow = lambda c, w, t: f'<div style="display:flex;align-items:center;gap:26px"><div style="width:84px;height:118px;border-radius:10px;background:{c};transform:rotate(8deg)"></div><div><div style="font-family:Anton,sans-serif;font-size:76px;line-height:1">{w}</div><div style="font-size:30px;color:#DCD5C6">{t}</div></div></div>'
out['dyk-cards-2'] = slide(GREEN, CREAM, tag('LONDON, 1966', True, True), f'''<div style="margin-top:40px;display:flex;align-items:center;justify-content:space-between;gap:30px">{light}<div style="display:flex;flex-direction:column;gap:54px;width:600px">{cardrow(GOLD, 'CAUTION', 'Yellow card')}{cardrow(RED, 'OFF', 'Red card')}</div></div>
<div style="margin-top:40px;font-family:'DM Serif Display',serif;font-size:52px;line-height:1.16">England v Argentina ended in confusion over who had been booked. Driving home, referee chief Ken Aston stopped at the lights <span style="font-style:italic;color:{GOLD}">and had an idea.</span></div>''', 'SWIPE →', 2, 3)
c3 = lambda big, txt, bg, fg, bc, b='': f'<div style="background:{bg};{b}color:{fg};border-radius:16px;padding:50px 40px;display:flex;align-items:center;gap:32px"><div style="font-family:Anton,sans-serif;font-size:120px;line-height:1;color:{bc};min-width:230px">{big}</div><div style="font-size:35px;font-weight:700;line-height:1.3">{txt}</div></div>'
out['dyk-cards-3'] = slide(CREAM, '#16201B', tag('THE DEBUT', False), f'''<div style="margin-top:44px;font-family:'DM Serif Display',serif;font-size:76px;line-height:1.06">The idea reached the pitch <span style="font-style:italic;color:#0F3B2E">4 years later.</span></div>
<div style="margin-top:44px;display:flex;flex-direction:column;gap:24px">
{c3('1970', 'Cards are used at the World Cup in Mexico for the first time. No red card is shown', GREEN, CREAM, GOLD)}
{c3('1974', 'Chile’s Carlos Caszely gets the first World Cup red card, against West Germany', '#16201B', CREAM, GOLD)}
</div>{cta()}''', 'Sources: FIFA, History, Guinness', 3, 3)

# Streets: Leicester
rays = ''.join(f'M540 600 L{540+1500*math.cos(math.radians(a)):.0f} {600+1500*math.sin(math.radians(a)):.0f} L{540+1500*math.cos(math.radians(a+9)):.0f} {600+1500*math.sin(math.radians(a+9)):.0f} Z ' for a in range(0, 360, 18))
def poster(bg, art, aria, place, big, sub, right):
    return page(f'''<div style="width:1080px;height:1350px;position:relative;overflow:hidden;background:{bg};color:#F3ECDD;font-family:Inter,sans-serif">
<svg role="img" aria-label="{aria}" width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;left:0;top:0">{art}</svg>
<div style="position:absolute;left:72px;right:72px;top:64px;display:flex;justify-content:space-between;align-items:center"><div style="border:3px solid #F3ECDD;font-family:Anton,sans-serif;font-size:32px;letter-spacing:2px;padding:6px 20px 8px;border-radius:6px">THE STREETS WON’T FORGET</div><div style="font-family:Anton,sans-serif;font-size:30px;letter-spacing:3px">{place}</div></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:380px;box-sizing:border-box;background:#141414;padding:48px 72px 40px;display:flex;flex-direction:column">
<div style="font-family:Anton,sans-serif;font-size:96px;line-height:1;white-space:nowrap">{big}</div>
<div style="margin-top:16px;font-family:'DM Serif Display',serif;font-style:italic;font-size:48px">{sub}</div>
<div style="flex:1"></div>
<div style="display:flex;justify-content:space-between;align-items:center;border-top:3px solid rgba(243,236,221,.8);padding-top:18px"><div style="display:flex;align-items:center;gap:16px">{LOGO}<div style="font-family:Anton,sans-serif;font-size:26px;letter-spacing:2px">FOOTBALL HISTORY SLICES</div></div><div style="font-size:24px;font-weight:500;opacity:.75">{right}</div></div></div></div>''')
confetti = ''.join(f'<rect x="{x}" y="{y}" width="16" height="30" rx="3" fill="{c}" transform="rotate({r} {x} {y})"/>' for x, y, r, c in [(130,240,20,GOLD),(230,400,-35,CREAM),(120,560,60,CREAM),(190,760,-20,GOLD),(300,230,45,CREAM),(860,260,-30,GOLD),(950,430,25,CREAM),(870,610,-55,GOLD),(930,790,35,CREAM),(770,200,60,CREAM),(330,640,15,GOLD),(760,470,-15,CREAM)])
art = (f'<path d="{rays}" fill="#000" fill-opacity="0.14"/><circle cx="540" cy="580" r="300" fill="{CREAM}"/>{confetti}'
       f'<g transform="translate(150 134) scale(1.3)">{pic("trophy_lift")}</g>')
out['streets-leicester-poster'] = poster('#24548F', art, 'A figure lifting a gold trophy against a sunburst with confetti', 'ENGLAND · 2015–16', '5,000–1. <span style="color:#E5A93B">CHAMPIONS.</span>', 'Leicester City’s season of a lifetime', 'Premier League 2015–16')
tl = lambda when, what, gold=False: f'<div style="background:{"#E5A93B" if gold else "#1F1F1F"};color:{"#141414" if gold else "#F3ECDD"};border:2px solid {"#E5A93B" if gold else "#333"};border-radius:12px;padding:22px 14px 24px;text-align:center"><div style="font-size:23px;font-weight:700;letter-spacing:1px;opacity:.85">{when}</div><div style="margin-top:8px;font-family:Anton,sans-serif;font-size:48px;line-height:1.05">{what}</div></div>'
def streets_card(title, sub, mid, last, source):
    return page(f'''<div style="width:1080px;height:1350px;box-sizing:border-box;padding:72px;background:#141414;color:#F3ECDD;font-family:Inter,sans-serif;display:flex;flex-direction:column;position:relative;overflow:hidden">
<div style="display:flex;justify-content:space-between;align-items:center"><div style="border:3px solid {GOLD};color:{GOLD};font-family:Anton,sans-serif;font-size:34px;letter-spacing:2px;padding:6px 22px 8px;border-radius:6px">THE STREETS WON’T FORGET</div><div style="font-family:Anton,sans-serif;font-size:28px;letter-spacing:3px;opacity:.55">2 / 2</div></div>
<div style="margin-top:44px;font-family:Anton,sans-serif;font-size:116px;line-height:1;letter-spacing:1px">{title}</div>
<div style="margin-top:14px;font-family:'DM Serif Display',serif;font-style:italic;font-size:56px;color:{GOLD}">{sub}</div>
{mid}
<div style="margin-top:26px;font-family:'DM Serif Display',serif;font-style:italic;font-size:44px;line-height:1.2;color:{GOLD}">{last}</div>
{cta()}
<div style="flex:1"></div>
{footer(True, source)}</div>''')
tile = lambda big, txt: f'<div style="background:rgba(243,236,221,.08);border:2px solid rgba(243,236,221,.25);border-radius:14px;padding:22px"><div style="font-family:Anton,sans-serif;font-size:66px;line-height:1.1;color:{GOLD}">{big}</div><div style="margin-top:6px;font-size:25px;line-height:1.35">{txt}</div></div>'
out['streets-leicester-card'] = streets_card('LEICESTER CITY', 'Champions of England, 2016',
    f'''<div style="margin-top:44px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px">{tl('CHRISTMAS 2014', 'BOTTOM')}{tl('CHRISTMAS 2015', 'TOP')}{tl('2 MAY 2016', 'CHAMPIONS', True)}</div>
<div style="margin-top:22px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px">{tile('11', 'league games in a row with a Jamie Vardy goal')}{tile('81', 'points under manager Claudio Ranieri')}{tile('10', 'points clear at the end of the season')}</div>
<div style="margin-top:36px;font-size:34px;line-height:1.38;color:#E4DDCF">The title was sealed when Chelsea held Tottenham to 2–2.</div>''',
    'Nobody had to be a Leicester fan to smile.', 'Sources: Premier League, LCFC')

# Guess Who: Yashin
mystery = (pl('300,385 278,470 272,552', 30, CREAM) + pl('300,385 322,470 328,552', 30, CREAM) + pl('300,245 300,385', 46, CREAM)
           + pl('300,254.8 258,315 250,380', 28, CREAM) + pl('300,254.8 342,315 350,380', 28, CREAM)
           + f'<circle cx="300" cy="187" r="40" fill="{GOLD}"/><text x="300" y="206" text-anchor="middle" font-family="Anton" font-size="56" fill="{DARK}">?</text>')
def pill(n, state):
    s = {'on': f'background:{GOLD};color:{DARK};border:3px solid {GOLD}', 'done': f'background:transparent;color:{GOLD};border:3px solid {GOLD}', 'off': 'background:transparent;color:#6E6A62;border:3px solid #4A4740'}[state]
    return f'<div style="{s};font-family:Anton,sans-serif;font-size:28px;letter-spacing:2px;padding:6px 18px;border-radius:30px">CLUE {n}</div>'
def guess(n, quote, prev):
    states = ['done' if i < n - 1 else ('on' if i == n - 1 else 'off') for i in range(3)]
    plist = ''.join(f'<div style="font-size:30px;color:#8F8A80;line-height:1.4"><b style="color:#B5AFA3">{i+1}.</b> {t}</div>' for i, t in enumerate(prev))
    return page(f'''<div style="width:1080px;height:1350px;box-sizing:border-box;padding:72px;background:{DARK};color:#F3ECDD;font-family:Inter,sans-serif;display:flex;flex-direction:column;position:relative;overflow:hidden">
<svg role="img" aria-label="Mystery pictogram figure with a question mark for a head" width="300" height="300" viewBox="0 0 600 600" style="position:absolute;right:50px;top:150px">{mystery}</svg>
<div style="display:flex;justify-content:space-between;align-items:center;position:relative"><div style="background:{GOLD};color:{DARK};font-family:Anton,sans-serif;font-size:44px;letter-spacing:2px;padding:10px 26px 12px;border-radius:6px">GUESS WHO?</div><div style="font-family:Anton,sans-serif;font-size:30px;letter-spacing:3px;opacity:.6">{n} / 4</div></div>
<div style="margin-top:36px;font-size:32px;color:#B5AFA3;position:relative">Three clues. Guess after each one.</div>
<div style="margin-top:210px;position:relative"><div style="display:flex;gap:14px">{''.join(pill(i+1, s) for i, s in enumerate(states))}</div></div>
<div style="margin-top:40px;font-family:'DM Serif Display',serif;font-size:84px;line-height:1.1;position:relative">{quote}</div>
<div style="margin-top:26px;display:flex;flex-direction:column;gap:6px">{plist}</div>
<div style="flex:1"></div>
{footer(True, '<span style="font-family:Anton,sans-serif;font-size:30px;letter-spacing:2px;color:%s">COMMENT, THEN SWIPE →</span>' % GOLD)}</div>''')
out['guess-yashin-1'] = guess(1, 'I won a Soviet ice hockey cup in 1953, playing in goal.', [])
out['guess-yashin-2'] = guess(2, 'I was an Olympic champion in 1956 and a European champion in 1960.', ['Soviet ice hockey cup, 1953'])
out['guess-yashin-3'] = guess(3, 'I am still the only goalkeeper to win the men’s Ballon d’Or.', ['Soviet ice hockey cup, 1953', 'Olympic and European champion'])
gcard = lambda big, txt: f'<div style="background:rgba(243,236,221,.08);border:2px solid rgba(243,236,221,.25);border-radius:14px;padding:22px"><div style="font-family:Anton,sans-serif;font-size:60px;color:{GOLD}">{big}</div><div style="margin-top:6px;font-size:25px;line-height:1.35">{txt}</div></div>'
out['guess-yashin-4'] = page(f'''<div style="width:1080px;height:1350px;box-sizing:border-box;padding:72px;background:{GREEN};color:#F3ECDD;font-family:Inter,sans-serif;display:flex;flex-direction:column;position:relative;overflow:hidden">
<svg role="img" aria-label="Pictogram of a goalkeeper ready to save" width="390" height="390" viewBox="0 0 600 600" style="position:absolute;left:620px;top:105px">{cream('keeper_ready')}</svg>
<div style="display:flex;justify-content:space-between;align-items:center;position:relative"><div style="background:{GOLD};color:{GREEN};font-family:Anton,sans-serif;font-size:44px;letter-spacing:2px;padding:10px 26px 12px;border-radius:6px">THE ANSWER</div><div style="font-family:Anton,sans-serif;font-size:30px;letter-spacing:3px;opacity:.6">4 / 4</div></div>
<div style="margin-top:330px;font-family:Anton,sans-serif;font-size:180px;line-height:.95;position:relative">LEV YASHIN</div>
<div style="margin-top:14px;font-family:'DM Serif Display',serif;font-style:italic;font-size:60px;color:{GOLD};position:relative">“The Black Spider”</div>
<div style="margin-top:40px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;position:relative">{gcard('1963', 'Ballon d’Or winner')}{gcard('5', 'Soviet league titles with Dynamo Moscow')}{gcard('3', 'Soviet Cups with Dynamo Moscow')}</div>
{cta()}
<div style="flex:1"></div>
{footer(True, 'How many clues did you need?')}</div>''')

# Strange But True: Barbados
def mini_goal(x, y):
    net = ''.join(f'<line x1="{x+i*34}" y1="{y}" x2="{x+i*34}" y2="{y+90}" stroke-width="2" stroke-opacity=".3"/>' for i in range(1, 6)) + ''.join(f'<line x1="{x}" y1="{y+j*30}" x2="{x+204}" y2="{y+j*30}" stroke-width="2" stroke-opacity=".3"/>' for j in (1, 2))
    return f'<g stroke="{INK}" fill="none">{net}<path d="M{x} {y+90} V{y} H{x+204} V{y+90}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/></g>'
both = (mini_goal(78, 20) + mini_goal(78, 260) + ball(180, 185, 32, GOLD)
        + f'<g fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"><path d="M180 144 V122 M164 136 L180 120 L196 136"/><path d="M180 226 V248 M164 234 L180 250 L196 234"/></g>')
def step(label, text, box, fg, accent, extra=''):
    return (f'<div style="display:flex;align-items:center;gap:26px;background:{box};color:{fg};border-radius:16px;padding:18px 28px">'
            f'<div style="width:190px;flex:none;font-family:Anton,sans-serif;font-size:46px;line-height:1.08;color:{accent}">{label}</div>'
            f'<div style="flex:1;min-width:0;font-size:31px;font-weight:700;line-height:1.36">{text}</div>{extra}</div>')
goals = f'<svg role="img" aria-label="Two goals, one at each end" viewBox="60 5 240 360" style="width:104px;height:156px;flex:none">{both}</svg>'
out['sbt-barbados'] = page(f'''<div style="width:1080px;height:1350px;box-sizing:border-box;padding:72px;background:#F3ECDD;color:#16201B;font-family:Inter,sans-serif;display:flex;flex-direction:column;position:relative;overflow:hidden">
<div style="display:flex;justify-content:space-between;align-items:center">{tag('STRANGE BUT TRUE', True)}<div style="font-family:Anton,sans-serif;font-size:28px;letter-spacing:3px;opacity:.55">27 JANUARY 1994</div></div>
<div style="margin-top:22px;display:flex;align-items:center;gap:38px"><div style="font-family:Anton,sans-serif;font-size:184px;line-height:1;color:#0F3B2E;white-space:nowrap">4–2</div>
<div><div style="font-family:Anton,sans-serif;font-size:56px;line-height:1.1">BARBADOS<br>v GRENADA</div><div style="margin-top:8px;font-family:'DM Serif Display',serif;font-style:italic;font-size:36px;line-height:1.2;color:#0F3B2E">Barbados had to win by 2<br>to go through</div></div></div>
<div style="margin-top:20px;border:3px solid #16201B;border-radius:16px;background:#FBF7EE;padding:16px 28px 20px;font-size:31px;line-height:1.36"><b style="font-family:Anton,sans-serif;font-weight:400;letter-spacing:2px;color:#0F3B2E">THE ODD RULES</b><br>No draws allowed. A level match went to extra time, where the first goal won and <b>counted as 2</b>.</div>
<div style="margin-top:16px;margin-bottom:24px;display:flex;flex-direction:column;gap:12px">
{step('3 MINUTES<br>LEFT', 'Winning only 2–1, Barbados scored an own goal on purpose to force extra time.', GREEN, CREAM, GOLD)}
{step('LAST 3<br>MINUTES', 'A 3–2 for either team would now send Grenada through. They tried to score at either end, so <u>Barbados defended both goals</u>.', '#16201B', CREAM, GOLD, goals.replace(INK, CREAM))}
{step('EXTRA<br>TIME', 'Trevor Thorne scored. It counted double: 4–2. Barbados went through.', GREEN, CREAM, GOLD)}
</div>
<div style="flex:1"></div>
{footer(False, 'Sources: Planet Football, Snopes')}</div>''')

# Origin Story: Villarreal
SHIRT = 'M60 20 L16 54 L40 92 L62 76 V184 H138 V76 L160 92 L184 54 L140 20 Q100 48 60 20 Z'
def shirt(fill, w=400):
    return f'<svg role="img" aria-label="Football shirt" width="{w}" height="{w}" viewBox="0 0 200 200"><path d="{SHIRT}" fill="{fill}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/></svg>'
def record(w=360):
    rings = ''.join(f'<circle cx="100" cy="100" r="{r}" fill="none" stroke="#F3ECDD" stroke-opacity=".22" stroke-width="1.5"/>' for r in (80, 68, 56, 46))
    return f'<svg role="img" aria-label="Vinyl record" width="{w}" height="{w}" viewBox="0 0 200 200"><circle cx="100" cy="100" r="94" fill="{DARK}"/>{rings}<circle cx="100" cy="100" r="34" fill="{GOLD}"/><circle cx="100" cy="100" r="5" fill="{DARK}"/></svg>'
out['origin-villarreal-1'] = slide(CREAM, '#16201B', tag('ORIGIN STORY', True), f'''<div style="margin-top:60px;display:flex;justify-content:center;gap:60px;align-items:center">{shirt(GOLD, 450)}{record(360)}</div>
<div style="margin-top:50px;font-family:'DM Serif Display',serif;font-size:88px;line-height:1.05;letter-spacing:-1px">Villarreal became the Yellow Submarine <span style="font-style:italic;color:#0F3B2E">thanks to a record player.</span></div>''', 'SWIPE →', 1, 3)
out['origin-villarreal-2'] = slide(GREEN, CREAM, tag('THE COLOUR', True, True), f'''<div style="margin-top:40px;font-family:Anton,sans-serif;font-size:260px;line-height:.95;color:{GOLD}">1947</div>
<div style="margin-top:24px;display:flex;justify-content:center;gap:50px;align-items:center">{shirt('#FBF7EE', 340)}<div style="font-family:Anton,sans-serif;font-size:90px;opacity:.6">→</div>{shirt(GOLD, 340)}</div>
<div style="margin-top:36px;font-family:'DM Serif Display',serif;font-size:62px;line-height:1.14">The club wanted new white shirts. The shop in Valencia only had enough <span style="font-style:italic;color:{GOLD}">in yellow.</span></div>''', 'SWIPE →', 2, 3)
out['origin-villarreal-3'] = slide(CREAM, '#16201B', tag('THE NAME', False), f'''<div style="margin-top:36px;display:flex;align-items:center;gap:44px">{record(330)}<div style="font-family:Anton,sans-serif;font-size:230px;line-height:.9;color:#0F3B2E">1967</div></div>
<div style="margin-top:40px;font-family:'DM Serif Display',serif;font-size:60px;line-height:1.13">As the club rose into Spain’s third tier, fans behind a goal played <i>Yellow Submarine</i> on a record player and sang about their own yellow team.</div>
<div style="margin-top:26px;font-family:'DM Serif Display',serif;font-style:italic;font-size:60px;color:#0F3B2E">The name stuck.</div>{cta()}''', 'Sources: UEFA.com, LALIGA', 3, 3)

# Then vs Now: Women's World Cup
def row(lbl, a, b, pa, pb, ya='1991', yb='2023'):
    return f'''<div><div style="font-family:Anton,sans-serif;font-size:26px;line-height:1.2;letter-spacing:2px;color:{GOLD};margin-bottom:2px">{lbl}</div>
<div style="display:flex;align-items:center;gap:16px;margin-bottom:2px"><div style="width:90px;font-size:23px;font-weight:700;opacity:.8">{ya}</div><div style="flex:1;height:22px;border-radius:6px;background:rgba(243,236,221,.12)"><div style="height:22px;border-radius:6px;width:{pa}%;background:#F3ECDD"></div></div><div style="width:140px;text-align:right;font-family:Anton,sans-serif;font-size:30px;line-height:1.15">{a}</div></div>
<div style="display:flex;align-items:center;gap:16px"><div style="width:90px;font-size:23px;font-weight:700;color:{GOLD}">{yb}</div><div style="flex:1;height:22px;border-radius:6px;background:rgba(243,236,221,.12)"><div style="height:22px;border-radius:6px;width:{pb}%;background:{GOLD}"></div></div><div style="width:140px;text-align:right;font-family:Anton,sans-serif;font-size:30px;line-height:1.15;color:{GOLD}">{b}</div></div></div>'''
out['thenvsnow-womens'] = page(f'''<div style="width:1080px;height:1350px;box-sizing:border-box;padding:72px;background:{GREEN};color:#F3ECDD;font-family:Inter,sans-serif;display:flex;flex-direction:column">
<div style="display:flex;justify-content:space-between;align-items:center"><div style="background:{GOLD};color:{GREEN};font-family:Anton,sans-serif;font-size:40px;letter-spacing:2px;padding:10px 26px 12px;border-radius:6px">THEN vs NOW</div><div style="font-family:Anton,sans-serif;font-size:28px;letter-spacing:3px;opacity:.6">WOMEN’S WORLD CUP</div></div>
<div style="margin-top:28px;font-family:Anton,sans-serif;font-size:58px;line-height:1.08">CHINA 1991<br><span style="color:{GOLD}">v AUSTRALIA · NEW ZEALAND 2023</span></div>
<div style="margin-top:38px;display:flex;flex-direction:column;gap:24px">
{row('TEAMS', '12', '32', 38, 100)}{row('MATCHES', '26', '64', 41, 100)}{row('GOALS', '99', '164', 60, 100)}{row('ATTENDANCE', '510,000', '1.98M', 26, 100)}{row('GOALS PER GAME', '3.81', '2.56', 100, 67)}
</div>
<div style="margin-top:18px;font-family:'DM Serif Display',serif;font-style:italic;font-size:42px;line-height:1.2">1991 matches lasted 80 minutes,<br>and still had more goals per game.</div>
<div style="flex:1"></div>
{footer(True, 'Sources: FIFA, FIFA Museum')}</div>''')

# Did You Know: Denmark 1992
out['dyk-denmark92-1'] = slide(CREAM, '#16201B', tag('DID YOU KNOW?', False), f'''<div style="margin-top:36px;height:580px;display:flex;justify-content:center"><svg viewBox="0 0 600 600" width="580" height="580" role="img" aria-label="Pictogram of a figure lifting a gold trophy">{pic('trophy_lift')}</svg></div>
<div style="margin-top:34px;font-family:'DM Serif Display',serif;font-size:88px;line-height:1.05;letter-spacing:-1px">Denmark didn’t qualify for Euro 92. <span style="font-style:italic;color:#0F3B2E">They won it.</span></div>''', 'SWIPE →', 1, 3)
mrow = lambda opp, sc: f'<div style="display:flex;justify-content:space-between;align-items:center;background:rgba(243,236,221,.08);border:2px solid rgba(243,236,221,.25);border-radius:14px;padding:20px 32px"><div style="font-size:36px;font-weight:700">{opp}</div><div style="font-family:Anton,sans-serif;font-size:52px;color:{GOLD}">{sc}</div></div>'
out['dyk-denmark92-2'] = slide(GREEN, CREAM, tag('THE ROUTE', True, True), f'''<div style="margin-top:34px;font-family:Anton,sans-serif;font-size:96px;line-height:1.04">ABOUT 10 DAYS’<br><span style="color:{GOLD}">NOTICE</span></div>
<div style="margin-top:18px;font-size:34px;line-height:1.4;color:#DCD5C6">They took Yugoslavia’s place after UN sanctions.</div>
<div style="margin-top:34px;display:flex;flex-direction:column;gap:16px">{mrow('England', '0–0')}{mrow('Sweden', '0–1')}{mrow('France', '2–1')}{mrow('Netherlands, semi-final', '2–2')}</div>
<div style="margin-top:26px;font-family:'DM Serif Display',serif;font-style:italic;font-size:46px;line-height:1.2">Denmark won the shootout 5–4. Peter Schmeichel saved from Marco van Basten.</div>''', 'SWIPE →', 2, 3)
out['dyk-denmark92-3'] = slide(CREAM, '#16201B', tag('THE FINAL', False), f'''<div style="margin-top:50px;font-family:'DM Serif Display',serif;font-style:italic;font-size:46px;color:#0F3B2E">Gothenburg, 26 June 1992</div>
<div style="margin-top:26px;background:#16201B;color:{CREAM};border-radius:18px;padding:30px 50px;font-family:Anton,sans-serif">
<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid rgba(243,236,221,.3);padding-bottom:14px"><span style="font-size:90px">DENMARK</span><span style="font-size:150px;color:{GOLD};line-height:1.1">2</span></div>
<div style="display:flex;justify-content:space-between;align-items:center;padding-top:14px"><span style="font-size:90px">GERMANY</span><span style="font-size:150px;color:{GOLD};line-height:1.1">0</span></div></div>
<div style="margin-top:44px;font-family:'DM Serif Display',serif;font-size:62px;line-height:1.14">John Jensen and Kim Vilfort scored. <span style="font-style:italic;color:#0F3B2E">Champions of Europe.</span></div>{cta()}''', 'Sources: UEFA.com', 3, 3)

# Streets: Zambia (respectful: shoreline and flowers, no crash imagery)
def stander(x, y, s, c='#141414'):
    return (f'<g transform="translate({x} {y}) scale({s})">' + pl('300,385 280,470 274,552', 30, c) + pl('300,385 320,470 326,552', 30, c) + pl('300,245 300,385', 46, c)
            + pl('300,254.8 262,320 256,386', 28, c) + pl('300,254.8 338,320 344,386', 28, c) + f'<circle cx="300" cy="190" r="34" fill="{c}"/></g>')
def kneeler(x, y, s, c='#141414'):
    return (f'<g transform="translate({x} {y}) scale({s})">' + pl('300,445 238,470 232,552', 30, c) + pl('300,445 340,548 420,548', 30, c) + pl('262,325 300,445', 46, c)
            + pl('265,334 205,408 168,490', 28, c) + pl('265,334 220,420 188,502', 28, c) + f'<circle cx="236" cy="272" r="34" fill="{c}"/></g>')
def flower(x, y, c=CREAM):
    return f'<g transform="translate({x} {y})">' + ''.join(f'<circle cx="{12*math.cos(math.radians(a)):.1f}" cy="{12*math.sin(math.radians(a)):.1f}" r="9" fill="{c}"/>' for a in range(0, 360, 72)) + f'<circle r="8" fill="{GOLD}"/></g>'
waves = ''.join(f'<line x1="{x}" y1="{y}" x2="{x+w}" y2="{y}" stroke="{CREAM}" stroke-opacity=".35" stroke-width="7" stroke-linecap="round"/>' for x, y, w in [(90,640,120),(300,676,80),(760,652,150),(930,700,90),(60,716,90),(650,700,60),(430,636,70)])
art = (f'<rect width="1080" height="600" fill="#B5541E"/><circle cx="540" cy="600" r="250" fill="{CREAM}"/><rect y="600" width="1080" height="180" fill="{GREEN}"/>{waves}'
       f'<rect y="770" width="1080" height="200" fill="#D8C49A"/>'
       + stander(-144, 346, .98) + stander(28, 360, .94) + stander(495, 358, .95) + stander(646, 344, .98) + kneeler(236, 380, .98)
       + flower(262, 905) + flower(314, 932) + flower(212, 940) + flower(362, 902) + flower(408, 936))
out['streets-zambia-poster'] = poster('#B5541E', art, 'Figures standing at the water’s edge at sunset, one kneeling to lay flowers', 'LIBREVILLE · 2012', 'ZAMBIA. <span style="color:#E5A93B">CHAMPIONS.</span>', '19 years after losing a team', 'Africa Cup of Nations 2012')
out['streets-zambia-card'] = streets_card('ZAMBIA 2012', 'For those lost in 1993',
    f'''<div style="margin-top:44px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px">{tile('30', 'people, including 18 players, died in the 1993 air crash')}{tile('19', 'years later, Zambia played a final in the same city')}{tile('8–7', 'on penalties against Ivory Coast, after 0–0')}</div>
<div style="margin-top:44px;font-size:36px;line-height:1.4;color:#E4DDCF">Days before the final, the squad laid flowers on a beach near Libreville airport. <b style="color:#F3ECDD">Stoppila Sunzu</b> scored the winning penalty.</div>''',
    'They brought the cup home.', 'Sources: FIFA, Al Jazeera')

for k, v in out.items(): (B / f'{k}.html').write_text(re.sub(r'(\d)–(\d)', '\\1\u2060–\u2060\\2', v))
print(len(out), 'built')
