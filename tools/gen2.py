import math, pathlib, re, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gen import *          # CSS, LOGO, page, footer, this_day, stat, bar, slide, tag, pic, recolor, trophy, striker, st, fans

B = pathlib.Path('build2'); B.mkdir(exist_ok=True)
INK = '#1C1A16'; CREAM = '#F3ECDD'; GOLD = '#E5A93B'; GREEN = '#0F3B2E'; DARK = '#141414'

def pl(pts, w, ink, op=None):
    o = f' stroke-opacity="{op}"' if op else ''
    return f'<polyline points="{pts}" fill="none" stroke="{ink}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{o}/>'

def ground(ink, x1=90, x2=510):
    return f'<line x1="{x1}" y1="560" x2="{x2}" y2="560" stroke="{ink}" stroke-width="6" stroke-linecap="round" stroke-opacity="0.35"/>'

def celebrate(ink):
    return (ground(ink) + pl('300,385 265,470 248,552', 30, ink) + pl('300,385 335,470 352,552', 30, ink)
            + pl('300,245 300,385', 46, ink) + pl('300,254.8 222,222 192,150', 28, ink) + pl('300,254.8 378,222 408,150', 28, ink)
            + f'<circle cx="300" cy="187" r="34" fill="{ink}"/>')

def header_fig(ink, ball=GOLD):
    net = ''.join(f'<line x1="{x}" y1="340" x2="{x}" y2="560" stroke="{ink}" stroke-width="3" stroke-opacity=".18"/>' for x in (492, 514, 536, 558))
    net += ''.join(f'<line x1="470" y1="{y}" x2="580" y2="{y}" stroke="{ink}" stroke-width="3" stroke-opacity=".18"/>' for y in range(362, 540, 22))
    return (ground(ink, 60, 600) + net + f'<path d="M470 560 V340 H600" fill="none" stroke="{ink}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
            + '<path d="M446 286 Q 490 330 522 455" fill="none" stroke="#A8A092" stroke-width="6" stroke-dasharray="4 16" stroke-linecap="round"/>'
            + pl('268,392 236,462 262,528', 30, ink) + pl('268,392 316,452 352,508', 30, ink) + pl('282,255 268,392', 46, ink)
            + pl('281,264.6 214,262 176,222', 28, ink) + pl('281,264.6 326,300 362,332', 28, ink)
            + f'<circle cx="330" cy="220" r="34" fill="{ink}"/>'
            + pl('372,222 396,234', 7, ink, .35) + pl('370,246 394,254', 7, ink, .35)
            + f'<circle cx="432" cy="262" r="28" fill="{ball}" stroke="{ink}" stroke-width="6"/>'
            + f'<polygon points="432,251.4 442.1,258.7 438.3,270.6 425.7,270.6 421.9,258.7" fill="{DARK}"/>')

def svg_news(inner):
    return f'<svg aria-hidden="true" width="888" height="290" viewBox="0 0 888 290" style="position:absolute;left:0;top:0">{inner}</svg>'

def fig_news(inner, left, top=-12, size=300):
    return f'<svg role="img" aria-label="Pictogram" width="{size}" height="{size}" viewBox="0 0 600 600" style="position:absolute;left:{left}px;top:{top}px">{inner}</svg>'

HORIZON = f'<line x1="0" y1="262" x2="888" y2="262" stroke="{INK}" stroke-width="2" stroke-opacity=".3"/>'


def cta(dark=True):
    return (f'<div style="margin-top:34px;margin-bottom:30px;background:{GOLD};color:{GREEN};border-radius:12px;padding:20px 28px 24px;display:flex;align-items:center;justify-content:center;gap:18px;'
            f'font-family:Anton,sans-serif;font-size:38px;letter-spacing:2px;text-align:center;line-height:1.1">FOLLOW FOR A FOOTBALL HISTORY SLICE EVERY DAY</div>')

# ---------- THIS DAY scenes ----------
def board(x, y, w, h, l1, v1, l2, v2, size=40):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{INK}"/>'
            f'<text x="{x+26}" y="{y+h*0.40}" fill="{CREAM}" font-family="Anton" font-size="{size}" letter-spacing="2">{l1}</text>'
            f'<text x="{x+w-26}" y="{y+h*0.40}" fill="{GOLD}" font-family="Anton" font-size="{size+14}" text-anchor="end">{v1}</text>'
            f'<line x1="{x+20}" y1="{y+h/2}" x2="{x+w-20}" y2="{y+h/2}" stroke="{CREAM}" stroke-opacity=".3" stroke-width="2"/>'
            f'<text x="{x+26}" y="{y+h*0.88}" fill="{CREAM}" font-family="Anton" font-size="{size}" letter-spacing="2">{l2}</text>'
            f'<text x="{x+w-26}" y="{y+h*0.88}" fill="{GOLD}" font-family="Anton" font-size="{size+14}" text-anchor="end">{v2}</text>')

scene_liv = svg_news(HORIZON + board(430, 36, 420, 200, 'LIVERPOOL', '6', 'HAMBURG', '0', 44)) + fig_news(celebrate(INK), 70, -6)

tally = ''
for g in range(11):
    x0 = 34 + g * 78
    for k in range(4):
        tally += f'<line x1="{x0+k*14}" y1="46" x2="{x0+k*14}" y2="196" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
    tally += f'<line x1="{x0-9}" y1="168" x2="{x0+51}" y2="74" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
scene_ars = svg_news(tally + f'<text x="444" y="258" text-anchor="middle" fill="{INK}" font-family="Inter" font-weight="700" font-size="22" letter-spacing="6">55 LEAGUE GAMES IN A ROW WITH A GOAL</text>')

lines = ''.join(f'<line x1="124" y1="{92+i*24}" x2="{300 if i%3 else 268}" y2="{92+i*24}" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-opacity=".75"/>' for i in range(6))
scene_laws = svg_news(HORIZON.replace('262', '270') +
    f'<g transform="rotate(-3 220 150)"><rect x="84" y="26" width="270" height="228" rx="6" fill="#FBF7EE" stroke="{INK}" stroke-width="5"/>'
    f'<text x="219" y="68" text-anchor="middle" fill="{INK}" font-family="Anton" font-size="28" letter-spacing="3">LAWS OF THE GAME</text>{lines}'
    f'<text x="219" y="246" text-anchor="middle" fill="{INK}" font-family="DM Serif Display" font-style="italic" font-size="22">1863</text></g>'
    f'<text x="560" y="184" fill="{INK}" font-family="Anton" font-size="190" text-anchor="middle">13</text>'
    f'<text x="560" y="236" fill="{INK}" font-family="Anton" font-size="46" letter-spacing="8" text-anchor="middle">LAWS</text>'
    f'<circle cx="770" cy="170" r="58" fill="#FBF7EE" stroke="{INK}" stroke-width="6"/><polygon points="770,142 797,162 787,194 753,194 743,162" fill="{INK}"/>'
    f'<g stroke="{INK}" stroke-width="5"><line x1="770" y1="142" x2="770" y2="114"/><line x1="797" y1="162" x2="822" y2="150"/><line x1="787" y1="194" x2="806" y2="214"/><line x1="753" y1="194" x2="734" y2="214"/><line x1="743" y1="162" x2="718" y2="150"/></g>')

watch = (f'<circle cx="250" cy="156" r="104" fill="#FBF7EE" stroke="{INK}" stroke-width="8"/><rect x="232" y="26" width="36" height="22" rx="4" fill="{INK}"/>'
         f'<line x1="250" y1="46" x2="250" y2="62" stroke="{INK}" stroke-width="8"/><line x1="326" y1="70" x2="344" y2="52" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
         + ''.join(f'<line x1="{250+math.sin(math.radians(a))*90:.1f}" y1="{156-math.cos(math.radians(a))*90:.1f}" x2="{250+math.sin(math.radians(a))*80:.1f}" y2="{156-math.cos(math.radians(a))*80:.1f}" stroke="{INK}" stroke-width="4"/>' for a in range(0, 360, 30))
         + f'<text x="250" y="178" text-anchor="middle" fill="{INK}" font-family="Anton" font-size="76">9.82</text>'
         + f'<text x="250" y="212" text-anchor="middle" fill="{INK}" font-family="Inter" font-weight="700" font-size="20" letter-spacing="5">SECONDS</text>')
scene_king = svg_news(HORIZON + watch) + fig_news(st, 470, -12)

scene_newc = svg_news(
    f'<rect x="40" y="30" width="808" height="206" rx="8" fill="{INK}"/>'
    f'<text x="80" y="92" fill="{CREAM}" font-family="Anton" font-size="46" letter-spacing="3">NEWCASTLE</text>'
    f'<text x="808" y="92" fill="{CREAM}" font-family="Anton" font-size="46" letter-spacing="3" text-anchor="end">WEST HAM</text>'
    f'<text x="444" y="208" fill="{GOLD}" font-family="Anton" font-size="150" text-anchor="middle">5 – 5</text>'
    f'<g fill="{GOLD}">' + ''.join(f'<circle cx="{66+i*18}" cy="{128 if i<5 else 128}" r="5"/>' for i in range(5)) + ''.join(f'<circle cx="{822-i*18}" cy="128" r="5"/>' for i in range(5)) + '</g>')

out = {}
out['09_thisday_liverpool'] = this_day('003', 'TUESDAY, 6 DECEMBER 1977', 'LIVERPOOL THRASH', 'KEEGAN’S HAMBURG',
    'Terry McDermott scored a hat-trick in a 6–0 Super Cup win at Anfield',
    ('<b>ANFIELD, LIVERPOOL.</b> Liverpool hosted Hamburg on a Tuesday night in the second leg of the 1977 European Super Cup. Hamburg’s star was Kevin Keegan, who had left Liverpool earlier that year.',
     'Phil Thompson opened the scoring on 21 minutes. Terry McDermott then scored three, the first hat-trick in a UEFA Super Cup final. David Fairclough and Kenny Dalglish got the rest.',
     'It finished <b>6–0</b> and <b>7–1</b> on aggregate. It was Liverpool’s first European Super Cup.'),
    scene_liv, 'SOURCES: UEFA.COM · DFB DATENCENTER · LFCHISTORY.NET', hatch_h=0)
out['10_thisday_arsenal55'] = this_day('004', 'SATURDAY, 7 DECEMBER 2002', 'ARSENAL’S SCORING', 'STREAK ENDS AT 55',
    'A 2–0 defeat at Old Trafford stopped a Premier League record',
    ('<b>OLD TRAFFORD, MANCHESTER.</b> Arsenal travelled to Manchester United on a Saturday evening in December 2002. They had scored in 55 Premier League games in a row, going back to May 2001.',
     'No team in Premier League history has scored in more consecutive games. The run began in May 2001 and lasted through the whole of the 2001–02 title-winning season.',
     'United won <b>2–0</b>. It was the first time in 55 league games that Arsenal failed to score, and their lead at the top was cut to two points.'),
    scene_ars, 'SOURCES: UEFA.COM · 11V11 · THE ANALYST · FOOTBALLSITE', hatch_h=0)
out['11_thisday_laws1863'] = this_day('005', 'TUESDAY, 8 DECEMBER 1863', 'FOOTBALL GETS', 'ITS FIRST RULES',
    'The new Football Association approved its laws of the game',
    ('<b>LONDON.</b> The Football Association had been formed six weeks earlier, on 26 October 1863, at the Freemasons’ Tavern in Great Queen Street.',
     'On 8 December, at the sixth meeting, the laws drafted by Ebenezer Cobb Morley were approved. They banned hacking. Blackheath, which wanted to keep it, left the FA.',
     'Thirteen laws were agreed. The first game under them was Barnes <b>0–0</b> Richmond, on 19 December 1863.'),
    scene_laws, 'SOURCES: THE FA · FIFA · FIFA MUSEUM', hatch_h=0)
scene_messi = svg_news(HORIZON + board(430, 36, 420, 200, 'BY 9 DEC', '86', '2012 TOTAL', '91', 44)) + fig_news(st, 70, -12)
out['12_thisday_messi'] = this_day('006', 'SUNDAY, 9 DECEMBER 2012', 'MESSI BREAKS', 'MÜLLER’S RECORD',
    'A double at Real Betis passed 85 goals in a calendar year',
    ('<b>BENITO VILLAMARÍN, SEVILLE.</b> Barcelona visited Real Betis in La Liga on a Sunday in December 2012. Lionel Messi, 25, arrived on 84 goals for the calendar year.',
     'He scored on 16 minutes to equal Gerd Müller’s total of 85, set in 1972. Minutes later he scored again, his <b>86th</b> goal of the year, to pass it.',
     'Barcelona won <b>2–1</b>. Messi finished 2012 on <b>91</b> goals, 79 for Barcelona and 12 for Argentina. It is still the most in a calendar year.'),
    scene_messi, 'SOURCES: RTÉ · AL JAZEERA · FC BARCELONA · GUINNESS', hatch_h=0)
out['13_thisday_newcastle'] = this_day('007', 'SATURDAY, 10 DECEMBER 1960', 'TEN GOALS AT', 'ST JAMES’ PARK',
    'Newcastle 5–5 West Ham, the Hammers’ highest-scoring draw',
    ('<b>NEWCASTLE.</b> Newcastle United hosted West Ham United in the First Division on a Saturday in December 1960. Around 20,000 watched.',
     'Len White (two), Jackie Bell, John McGuigan and Bobby Mitchell scored for Newcastle. West Ham scored five of their own and led 5–2 with eleven minutes left.',
     'It is still West Ham’s highest-scoring draw. They then conceded three in those last eleven minutes, and John Lyall made a late goal-line clearance.'),
    scene_newc, 'SOURCES: WEST HAM UNITED · 11V11 · FAR POST HEADER', hatch_h=0)

# ---------- STAT posts ----------
def S(*a,**k): return stat(*a,**k).replace('margin-top:150px','margin-top:96px')
def pic_style(l, t, s=330): return f'left:{l}px;top:{t}px;width:{s}px;height:{s}px'
coin = (f'<circle cx="300" cy="300" r="190" fill="{GOLD}" stroke="{CREAM}" stroke-width="10"/><circle cx="300" cy="300" r="150" fill="none" stroke="{GREEN}" stroke-width="8" stroke-dasharray="3 14" stroke-linecap="round"/>'
        f'<text x="300" y="368" text-anchor="middle" font-family="Anton" font-size="230" fill="{GREEN}">£</text>')
note = lambda t: f'<div style="width:850px;box-sizing:border-box;border:3px solid rgba(243,236,221,.55);border-radius:16px;padding:24px 32px;font-size:30px;line-height:1.4">{t}</div>'
nh = lambda s: f'<b style="font-family:Anton,sans-serif;letter-spacing:2px;color:{GOLD};font-weight:400;font-size:32px">{s}</b><br>'

out['14_stat_bayern'] = S('003', '11', 400, 'TITLES IN A ROW', '<b style="color:#F3ECDD">Bayern Munich</b> · Bundesliga · 2013 to 2023',
    bar('<b>Bayern</b> · Bundesliga, 2013–2023', '11', 100, True) + bar('<b>Juventus</b> · Serie A, 2012–2020', '9', 82, False),
    note(nh('THE RUN ENDED') + 'Bayer Leverkusen won the 2023–24 title and the counter went back to zero.'),
    trophy('#F3ECDD'), pic_style(660, 120), 'Sources: Bundesliga.com, Guinness', lm=26)
out['15_stat_pele'] = S('004', '17', 400, 'YEARS OLD, WORLD CUP WINNER', '<b style="color:#F3ECDD">Pelé</b> · Brazil · Sweden 1958 · 17 years, 249 days',
    '', note(nh('STILL THE YOUNGEST') + 'The next youngest is Ronaldo, 17 years 298 days, in Brazil’s 1994 squad. Pelé also scored twice in the 1958 final.'),
    recolor(pic('dribble'), '#F3ECDD'), pic_style(690, 120), 'Sources: Guinness, ESPN', lm=30)
out['16_stat_common'] = S('005', '£1,000', 215, 'THE FIRST £1,000 TRANSFER', '<b style="color:#F3ECDD">Alf Common</b> · Sunderland to Middlesbrough · 1905',
    bar('<b>Middlesbrough</b> paid, Feb 1905', '£1,000', 100, True) + bar('<b>Sunderland</b> paid, 1904 · the previous record', '£520', 52, False),
    note(nh('THE DEBUT') + 'Common scored the only goal on his debut, and Middlesbrough stayed in the First Division.'),
    coin, pic_style(700, 110, 320), 'Sources: Arsenal.com, Spartacus, Sportskeeda', lm=26)
out['17_stat_dean'] = S('006', '60', 360, 'ENGLISH LEAGUE GOALS IN A SEASON', '<b style="color:#F3ECDD">Dixie Dean</b> · Everton · 1927–28 · 39 games',
    bar('<b>Dean, 1927–28</b> · Everton, First Division', '60', 100, True) + bar('<b>Camsell, 1926–27</b> · Middlesbrough, Second Division', '59', 98, False),
    note(nh('STILL STANDING') + 'Still the English league record. Everton won the First Division that season.'),
    header_fig('#F3ECDD'), pic_style(600, 120, 420), 'Sources: Everton FC, Guinness', lm=26)
out['18_stat_salenko'] = S('007', '5', 360, 'GOALS IN ONE WORLD CUP GAME', '<b style="color:#F3ECDD">Oleg Salenko</b> · Russia 6–1 Cameroon · 28 June 1994',
    bar('<b>Salenko, 1994</b> · Russia v Cameroon', '5', 100, True) + bar('<b>The old record</b> · four goals, shared by six players', '4', 80, False),
    note(nh('NO HAPPY ENDING') + 'Russia still went out in the group stage. All six of his international goals came at that tournament.'),
    celebrate('#F3ECDD'), pic_style(690, 120), 'Sources: Guinness, FIFA', lm=26)

# ---------- STRANGE BUT TRUE: Arbroath ----------
umb = (f'<g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="M180 200 Q300 40 420 200 Q360 170 300 200 Q240 170 180 200 Z" fill="{GOLD}" stroke="{INK}" stroke-width="10"/>'
       f'<line x1="300" y1="200" x2="300" y2="372" stroke="{INK}" stroke-width="10"/><path d="M300 372 q0 26 -24 26" stroke="{INK}" stroke-width="10"/></g>'
       + pl('300,420 282,490 276,552', 30, INK) + pl('300,420 318,490 324,552', 30, INK) + pl('300,325 300,425', 46, INK)
       + pl('300,332 262,386 262,432', 26, INK) + f'<circle cx="300" cy="300" r="32" fill="{INK}"/>'
       + ground(INK, 90, 510)
       + ''.join(f'<line x1="{x}" y1="{y}" x2="{x-14}" y2="{y+46}" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-opacity=".35"/>' for x, y in [(110, 120), (180, 80), (440, 70), (500, 130), (140, 230), (470, 250), (90, 330), (520, 340)]))
chip = lambda big, txt, bg, fg, bigc: f'<div style="background:{bg};color:{fg};border-radius:16px;padding:24px 30px;display:flex;align-items:center;gap:28px"><div style="font-family:Anton,sans-serif;font-size:92px;line-height:1;color:{bigc};min-width:210px">{big}</div><div style="font-size:31px;font-weight:700;line-height:1.3">{txt}</div></div>'
out['19_sbt_arbroath'] = page(f'''<div style="width:1080px;height:1350px;box-sizing:border-box;padding:72px;background:#F3ECDD;color:#16201B;font-family:Inter,sans-serif;display:flex;flex-direction:column;position:relative;overflow:hidden">
<svg role="img" aria-label="Pictogram of a goalkeeper sheltering under a gold umbrella in the rain" viewBox="0 0 600 600" style="position:absolute;left:640px;top:150px;width:380px;height:380px">{umb}</svg>
<div style="display:flex;justify-content:space-between;align-items:center;position:relative">{tag('STRANGE BUT TRUE', True)}<div style="font-family:Anton,sans-serif;font-size:28px;letter-spacing:3px;opacity:.55">12 SEPTEMBER 1885</div></div>
<div style="margin-top:96px;font-family:Anton,sans-serif;font-size:330px;line-height:.85;color:#0F3B2E;position:relative">36–0</div>
<div style="margin-top:28px;font-family:Anton,sans-serif;font-size:66px;line-height:1.05;position:relative">ARBROATH v BON ACCORD</div>
<div style="margin-top:8px;font-family:'DM Serif Display',serif;font-style:italic;font-size:40px;color:#0F3B2E;position:relative">Scottish Cup, first round</div>
<div style="margin-top:40px;display:flex;flex-direction:column;gap:18px;position:relative">
{chip('13', 'goals for 18-year-old John Petrie, still the most in a senior game in Britain', '#0F3B2E', '#F3ECDD', GOLD)}
{chip('35–0', 'Dundee Harp v Aberdeen Rovers, the same day', '#16201B', '#F3ECDD', GOLD)}
{chip('☂', 'Arbroath’s goalkeeper reportedly sheltered under an umbrella', '#FBF7EE;border:3px solid #16201B', '#16201B', '#0F3B2E')}
</div>
<div style="flex:1"></div>
{footer(False, 'Sources: Arbroath FC, The Courier, WSC')}</div>''')

# ---------- STREETS: Duckadam poster + card ----------
rays = ''.join(f'M540 600 L{540+1500*math.cos(math.radians(a)):.0f} {600+1500*math.sin(math.radians(a)):.0f} L{540+1500*math.cos(math.radians(a+9)):.0f} {600+1500*math.sin(math.radians(a+9)):.0f} Z ' for a in range(0, 360, 18))
out['20_streets_poster'] = page(f'''<div style="width:1080px;height:1350px;position:relative;overflow:hidden;background:#B5541E;color:#F3ECDD;font-family:Inter,sans-serif">
<svg role="img" aria-label="Illustration of a goalkeeper diving to save a penalty in front of a setting sun" width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;left:0;top:0">
<path d="{rays}" fill="#000" fill-opacity="0.12"/><circle cx="540" cy="600" r="300" fill="#F3ECDD"/>
<g stroke="#141414" stroke-opacity=".55" stroke-width="14" stroke-linecap="round" fill="none"><path d="M240 900 V380 H880 V900"/></g>
<g stroke="#141414" stroke-width="8" stroke-linecap="round" stroke-opacity=".45"><line x1="850" y1="610" x2="950" y2="610"/><line x1="860" y1="660" x2="990" y2="660"/><line x1="850" y1="710" x2="940" y2="710"/></g>
<g stroke="#141414" stroke-linecap="round" stroke-linejoin="round" fill="none"><line x1="660" y1="650" x2="500" y2="570" stroke-width="46"/><polyline points="665,650 750,640 830,600" stroke-width="30"/><polyline points="660,660 745,700 835,690" stroke-width="30"/><line x1="505" y1="560" x2="393" y2="453" stroke-width="28"/><line x1="505" y1="568" x2="372" y2="490" stroke-width="28"/></g>
<circle cx="458" cy="528" r="35" fill="#141414" stroke="#F3ECDD" stroke-width="9"/><circle cx="393" cy="453" r="24" fill="#E5A93B" stroke="#141414" stroke-width="5"/><circle cx="372" cy="490" r="24" fill="#E5A93B" stroke="#141414" stroke-width="5"/>
<g transform="translate(322 440)"><circle r="38" fill="#F3ECDD" stroke="#141414" stroke-width="7"/><polygon points="0,-14 13,-4 8,11 -8,11 -13,-4" fill="#141414"/></g></svg>
<div style="position:absolute;left:72px;right:72px;top:64px;display:flex;justify-content:space-between;align-items:center"><div style="border:3px solid #F3ECDD;font-family:Anton,sans-serif;font-size:32px;letter-spacing:2px;padding:6px 20px 8px;border-radius:6px">THE STREETS WON’T FORGET</div><div style="font-family:Anton,sans-serif;font-size:30px;letter-spacing:3px">SEVILLE · 7 MAY 1986</div></div>
<div style="position:absolute;left:0;right:0;bottom:0;height:380px;box-sizing:border-box;background:#141414;padding:48px 72px 40px;display:flex;flex-direction:column">
<div style="font-family:Anton,sans-serif;font-size:96px;line-height:1">4 PENALTIES. <span style="color:#E5A93B">4 SAVES.</span></div>
<div style="margin-top:16px;font-family:'DM Serif Display',serif;font-style:italic;font-size:48px">Helmuth Duckadam, the Hero of Seville</div>
<div style="flex:1"></div>
<div style="display:flex;justify-content:space-between;align-items:center;border-top:3px solid rgba(243,236,221,.8);padding-top:18px"><div style="display:flex;align-items:center;gap:16px">{LOGO}<div style="font-family:Anton,sans-serif;font-size:26px;letter-spacing:2px">FOOTBALL HISTORY SLICES</div></div><div style="font-size:24px;font-weight:500;opacity:.75">Steaua 0–0 Barcelona · 2–0 on pens</div></div></div></div>''')

def pen(x, name):
    return (f'<div style="background:#1F1F1F;border:2px solid #333;border-radius:10px;padding:18px 12px 16px;display:flex;flex-direction:column;align-items:center;gap:10px">'
            f'<svg aria-hidden="true" width="190" height="80" viewBox="0 0 150 62" fill="none" stroke="{CREAM}" stroke-width="3"><path d="M6 60 V6 H144 V60"/><path d="M6 6 L22 20 H128 L144 6 M22 20 V60 M128 20 V60" stroke-opacity=".35"/>'
            f'<circle cx="{x}" cy="34" r="9" fill="{CREAM}" stroke="none"/><path d="M{x-16} {34+14} Q{x} {34-24} {x+16} {34+14}" stroke="{GOLD}" stroke-width="7" stroke-linecap="round"/></svg>'
            f'<div style="font-family:Anton,sans-serif;font-size:30px;letter-spacing:2px;color:{GOLD}">SAVED</div><div style="font-size:23px;color:#B5AFA3;text-align:center;line-height:1.2">{name}</div></div>')
out['21_streets_card'] = page(f'''<div style="width:1080px;height:1350px;box-sizing:border-box;padding:72px;background:#141414;color:#F3ECDD;font-family:Inter,sans-serif;display:flex;flex-direction:column;position:relative;overflow:hidden">
<div style="display:flex;justify-content:space-between;align-items:center"><div style="border:3px solid {GOLD};color:{GOLD};font-family:Anton,sans-serif;font-size:34px;letter-spacing:2px;padding:6px 22px 8px;border-radius:6px">THE STREETS WON’T FORGET</div><div style="font-family:Anton,sans-serif;font-size:28px;letter-spacing:3px;opacity:.55">2 / 2</div></div>
<div style="margin-top:44px;font-family:Anton,sans-serif;font-size:140px;line-height:.95;letter-spacing:1px">HELMUTH<br>DUCKADAM</div>
<div style="margin-top:14px;font-family:'DM Serif Display',serif;font-style:italic;font-size:62px;color:{GOLD}">The Hero of Seville</div>
<div style="margin-top:40px;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px">{pen(40,'José Ramón Alexanko')}{pen(110,'Ángel Pedraza')}{pen(75,'Pichi Alonso')}{pen(105,'Marcos')}</div>
<div style="margin-top:36px;font-size:36px;line-height:1.35;color:#E4DDCF">Barcelona took four penalties in the European Cup final. <b style="color:#F3ECDD">He saved every one</b>, and Steaua București became Eastern Europe’s first champions of Europe.</div>
<div style="margin-top:26px;font-family:'DM Serif Display',serif;font-style:italic;font-size:46px;color:{GOLD}">It was his last game at the top level.</div>
{cta()}
<div style="flex:1"></div>
{footer(True, 'Sources: UEFA.com, FourFourTwo')}</div>''')

# ---------- GUESS WHO: Eusébio ----------
mystery = (pl('300,385 278,470 272,552', 30, CREAM) + pl('300,385 322,470 328,552', 30, CREAM) + pl('300,245 300,385', 46, CREAM)
           + pl('300,254.8 258,315 250,380', 28, CREAM) + pl('300,254.8 342,315 350,380', 28, CREAM)
           + f'<circle cx="300" cy="187" r="40" fill="{GOLD}"/><text x="300" y="206" text-anchor="middle" font-family="Anton" font-size="56" fill="{DARK}">?</text>')
def pill(n, state):
    st_ = {'on': f'background:{GOLD};color:{DARK};border:3px solid {GOLD}', 'done': f'background:transparent;color:{GOLD};border:3px solid {GOLD}', 'off': 'background:transparent;color:#6E6A62;border:3px solid #4A4740'}[state]
    return f'<div style="{st_};font-family:Anton,sans-serif;font-size:28px;letter-spacing:2px;padding:6px 18px;border-radius:30px">CLUE {n}</div>'
def guess(n, quote, prev):
    states = ['off'] * 3
    for i in range(3): states[i] = 'done' if i < n - 1 else ('on' if i == n - 1 else 'off')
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
out['22_guess_1'] = guess(1, 'I grew up playing football barefoot, with a ball made of stuffed socks.', [])
out['23_guess_2'] = guess(2, 'I won the Ballon d’Or in 1965.', ['Barefoot, stuffed-sock ball'])
out['24_guess_3'] = guess(3, 'I scored four goals in a World Cup quarter-final against North Korea.', ['Barefoot, stuffed-sock ball', 'Ballon d’Or, 1965'])
card = lambda big, txt: f'<div style="background:rgba(243,236,221,.08);border:2px solid rgba(243,236,221,.25);border-radius:14px;padding:22px"><div style="font-family:Anton,sans-serif;font-size:60px;color:{GOLD}">{big}</div><div style="margin-top:6px;font-size:25px;line-height:1.35">{txt}</div></div>'
out['25_guess_4'] = page(f'''<div style="width:1080px;height:1350px;box-sizing:border-box;padding:72px;background:{GREEN};color:#F3ECDD;font-family:Inter,sans-serif;display:flex;flex-direction:column;position:relative;overflow:hidden">
<svg role="img" aria-label="Pictogram of a striker shooting" width="470" height="470" viewBox="0 0 600 600" style="position:absolute;left:530px;top:50px">{striker}</svg>
<div style="display:flex;justify-content:space-between;align-items:center;position:relative"><div style="background:{GOLD};color:{GREEN};font-family:Anton,sans-serif;font-size:44px;letter-spacing:2px;padding:10px 26px 12px;border-radius:6px">THE ANSWER</div><div style="font-family:Anton,sans-serif;font-size:30px;letter-spacing:3px;opacity:.6">4 / 4</div></div>
<div style="margin-top:370px;font-family:Anton,sans-serif;font-size:200px;line-height:.95;position:relative">EUSÉBIO</div>
<div style="margin-top:14px;font-family:'DM Serif Display',serif;font-style:italic;font-size:60px;color:{GOLD};position:relative">“The Black Panther”</div>
<div style="margin-top:40px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;position:relative">{card('9', 'goals, top scorer at the 1966 World Cup')}{card('1965', 'Ballon d’Or, with Benfica')}{card('11', 'league titles with Benfica')}</div>
{cta()}
<div style="flex:1"></div>
{footer(True, 'How many clues did you need?')}</div>''')

# ---------- ORIGIN STORY: Juventus ----------
SHIRT = 'M60 20 L16 54 L40 92 L62 76 V184 H138 V76 L160 92 L184 54 L140 20 Q100 48 60 20 Z'
def shirt(fill, stroke=INK, stripes=False, w=400):
    s = f'<svg role="img" aria-label="Football shirt" width="{w}" height="{w}" viewBox="0 0 200 200">'
    if stripes:
        s += f'<defs><clipPath id="sh"><path d="{SHIRT}"/></clipPath></defs><g clip-path="url(#sh)"><rect width="200" height="200" fill="#FBF7EE"/>' + ''.join(f'<rect x="{x}" y="0" width="14" height="200" fill="{DARK}"/>' for x in range(10, 200, 28)) + '</g>'
        s += f'<path d="{SHIRT}" fill="none" stroke="{stroke}" stroke-width="5" stroke-linejoin="round"/>'
    else:
        s += f'<path d="{SHIRT}" fill="{fill}" stroke="{stroke}" stroke-width="5" stroke-linejoin="round"/>'
    return s + '</svg>'
drops = f'<svg aria-hidden="true" width="180" height="260" viewBox="0 0 180 260" fill="none" stroke="{CREAM}" stroke-width="7" stroke-linecap="round"><path d="M30 20 q-16 28 0 44 q16 -16 0 -44 Z" fill="{CREAM}" fill-opacity=".15"/><path d="M110 70 q-16 28 0 44 q16 -16 0 -44 Z" fill="{CREAM}" fill-opacity=".15"/><path d="M60 150 q-16 28 0 44 q16 -16 0 -44 Z" fill="{CREAM}" fill-opacity=".15"/><path d="M140 190 q-16 28 0 44 q16 -16 0 -44 Z" fill="{CREAM}" fill-opacity=".15"/></svg>'
PINK = '#E7A0B4'
out['26_origin_1'] = slide('#F3ECDD', '#16201B', tag('ORIGIN STORY', True), f'''<div style="margin-top:50px;display:flex;justify-content:center;gap:40px;align-items:center">{shirt(PINK)}<div style="font-family:Anton,sans-serif;font-size:90px;color:#16201B;opacity:.5">→</div>{shirt('', INK, True)}</div>
<div style="margin-top:50px;font-family:'DM Serif Display',serif;font-size:96px;line-height:1.03;letter-spacing:-1px">Juventus started in pink. <span style="font-style:italic;color:#0F3B2E">The stripes came from England.</span></div>''', 'SWIPE →', 1, 3)
out['27_origin_2'] = slide(GREEN, '#F3ECDD', tag('THE PROBLEM', True, True), f'''<div style="margin-top:44px;display:flex;align-items:center;justify-content:space-between"><div style="font-family:Anton,sans-serif;font-size:300px;line-height:.9;color:{GOLD}">PINK</div>{drops}</div>
<div style="margin-top:50px;font-family:'DM Serif Display',serif;font-size:70px;line-height:1.12">Juventus were founded in 1897. Their early shirts were pink, and they <span style="font-style:italic;color:{GOLD}">faded in the wash.</span></div>
<div style="margin-top:34px;font-size:40px;line-height:1.45;color:#DCD5C6">English player John Savage had a friend in Nottingham who supported Notts County, a club in black and white stripes.</div>''', 'SWIPE →', 2, 3)
c3 = lambda big, txt, bg, fg, bc, b='': f'<div style="background:{bg};{b}color:{fg};border-radius:16px;padding:44px 40px;display:flex;align-items:center;gap:32px"><div style="font-family:Anton,sans-serif;font-size:120px;line-height:1;color:{bc};min-width:230px">{big}</div><div style="font-size:35px;font-weight:700;line-height:1.3">{txt}</div></div>'
out['28_origin_3'] = slide('#F3ECDD', '#16201B', tag('THE FIX', False), f'''<div style="margin-top:44px;font-family:'DM Serif Display',serif;font-size:72px;line-height:1.06">A box of Notts County stripes <span style="font-style:italic;color:#0F3B2E">arrived from Nottingham.</span></div>
<div style="margin-top:40px;display:flex;flex-direction:column;gap:22px">
{c3('1897', 'Juventus are founded in Turin', '#0F3B2E', '#F3ECDD', GOLD)}
{c3('B&amp;W', 'The stripes stuck. Fans call the team the Bianconeri, the black-and-whites', '#16201B', '#F3ECDD', GOLD)}
{c3('2011', 'Juventus invite Notts County to open their new stadium', '#FBF7EE', '#16201B', '#0F3B2E', 'border:3px solid #16201B;')}
</div>{cta()}''', 'Sources: Juventus.com, Goal, The National', 3, 3)

# ---------- THEN vs NOW: World Cup 1930 vs 2026 ----------
def row(label, a, b, pa, pb):
    return f'''<div><div style="font-family:Anton,sans-serif;font-size:30px;letter-spacing:2px;color:{GOLD};margin-bottom:4px">{label}</div>
<div style="display:flex;align-items:center;gap:16px;margin-bottom:5px"><div style="width:90px;font-size:26px;font-weight:700;opacity:.8">1930</div><div style="flex:1;height:22px;border-radius:6px;background:rgba(243,236,221,.12)"><div style="height:22px;border-radius:6px;width:{pa}%;background:#F3ECDD"></div></div><div style="width:110px;text-align:right;font-family:Anton,sans-serif;font-size:36px">{a}</div></div>
<div style="display:flex;align-items:center;gap:16px"><div style="width:90px;font-size:26px;font-weight:700;color:{GOLD}">2026</div><div style="flex:1;height:22px;border-radius:6px;background:rgba(243,236,221,.12)"><div style="height:22px;border-radius:6px;width:{pb}%;background:{GOLD}"></div></div><div style="width:110px;text-align:right;font-family:Anton,sans-serif;font-size:36px;color:{GOLD}">{b}</div></div></div>'''
out['29_thenvsnow'] = page(f'''<div style="width:1080px;height:1350px;box-sizing:border-box;padding:72px;background:{GREEN};color:#F3ECDD;font-family:Inter,sans-serif;display:flex;flex-direction:column">
<div style="display:flex;justify-content:space-between;align-items:center"><div style="background:{GOLD};color:{GREEN};font-family:Anton,sans-serif;font-size:40px;letter-spacing:2px;padding:10px 26px 12px;border-radius:6px">THEN vs NOW</div><div style="font-family:Anton,sans-serif;font-size:28px;letter-spacing:3px;opacity:.6">WORLD CUP</div></div>
<div style="margin-top:40px;font-family:Anton,sans-serif;font-size:68px;line-height:1">URUGUAY 1930<br><span style="color:{GOLD}">v USA · CANADA · MEXICO 2026</span></div>
<div style="margin-top:24px;display:flex;flex-direction:column;gap:12px">
{row('TEAMS', '13', '48', 27, 100)}{row('MATCHES', '18', '104', 17, 100)}{row('GOALS', '70', '308', 23, 100)}{row('GOALS PER GAME', '3.89', '2.96', 100, 76)}
</div>
<div style="margin-top:22px;font-family:'DM Serif Display',serif;font-style:italic;font-size:38px;line-height:1.2">More teams, more games, more goals. But the first World Cup scored more per match.</div>
<div style="flex:1"></div>
{footer(True, 'Sources: FIFA, Al Jazeera, ESPN, The Analyst')}</div>''')

for k, v in out.items(): (B / f'{k}.html').write_text(v)
print(len(out), 'built')
