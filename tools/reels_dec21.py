"""Batch 21-27 Dec 2026: 20 slideshow reels (the 21st post is the quiz reel, reel/quiz_dec23.html).
usage: python3 reel/slideshow.py reels_dec21.py [slug ...] [--stills]"""
import os
from slideshow import fig as _fig, ground, goal, ball, cup, board, bar, CREAM, GOLD, GREEN, INK, RED

def fig(name, x, y, size, ink=INK, k=None):
    """Pictogram scaled up around its feet (players big and close), kept on the 1080 canvas."""
    k = k or (1.2 if size >= 440 else 1.0)
    n = round(size * k); feet = y + size * 560 / 600; cx = x + size / 2
    return _fig(name, round(max(-40, min(1120 - n, cx - n / 2))), round(feet - n * 560 / 600), n, ink)

def far(ink, x=650, y=1360, w=330):
    """A goal small and far away, on a faint horizon, so the player reads as big and close."""
    return ground(y, ink, 40, 1040, .18) + goal(x, y, w, ink, round(w * .36))

def snow(ink):
    import random
    r = random.Random(7)
    return ''.join(f'<circle cx="{r.randint(40, 1040)}" cy="{r.randint(1000, 1640)}" r="{r.choice((6, 8, 11))}" fill="{ink}" opacity=".2"/>' for _ in range(46))

def man(cx, y, h, ink, ghost=False):
    """Small standing player (feet on y). ghost = dashed outline for the missing man."""
    u = h / 100
    st = f'stroke="{ink}" stroke-linecap="round" fill="none"' + (f' stroke-opacity=".35" stroke-dasharray="{4*u:.0f} {9*u:.0f}"' if ghost else '')
    lines = (f'<path d="M{cx} {y-72*u:.0f} V{y-42*u:.0f}" stroke-width="{13*u:.0f}" {st}/>'
             f'<path d="M{cx} {y-42*u:.0f} L{cx-11*u:.0f} {y} M{cx} {y-42*u:.0f} L{cx+11*u:.0f} {y} M{cx} {y-70*u:.0f} L{cx-20*u:.0f} {y-42*u:.0f} M{cx} {y-70*u:.0f} L{cx+20*u:.0f} {y-42*u:.0f}" stroke-width="{7*u:.0f}" {st}/>')
    head = (f'<circle cx="{cx}" cy="{y-88*u:.0f}" r="{10*u:.0f}" fill="none" stroke="{ink}" stroke-width="{3*u:.0f}" stroke-opacity=".35"/>' if ghost
            else f'<circle cx="{cx}" cy="{y-88*u:.0f}" r="{10*u:.0f}" fill="{ink}"/>')
    return lines + head

def ten_men(ink):
    out = ''
    for i in range(11):
        row, col = (0, i) if i < 6 else (1, i - 6)
        cx = (115 if row == 0 else 190) + col * 160
        out += man(cx, 1300 + row * 280, 220, ink, ghost=(i == 10))
    return out


SCRATCH = os.environ.get('SCRATCH', '/tmp')
OUT_DIR, AUDIO_DIR, STILLS_DIR = SCRATCH + '/out', SCRATCH + '/audio', SCRATCH + '/stills'
NI = '#1C1A16'          # newspaper ink
REELS = []

def P(dur, text, art='', top=None):
    d = dict(dur=dur, text=text, art=art)
    if top: d['top'] = top
    return d

def h(t, cls='h'): return f'<div class="{cls}">{t}</div>'
def s(t, d=None): return f'<div class="s{" r" if d is not None else ""}"' + (f' data-d="{d}"' if d is not None else '') + f'>{t}</div>'
def m(t, d=None): return f'<div class="m{" r" if d is not None else ""}"' + (f' data-d="{d}"' if d is not None else '') + f'>{t}</div>'

def news(slug, file, date, panels):
    REELS.append(dict(slug=slug, file=file, theme='news', date=date, panels=panels))
def stat(slug, file, panels):
    REELS.append(dict(slug=slug, file=file, theme='green', tag='STAT OF THE DAY', panels=panels))
def pool(slug, file, tag, theme, panels):
    REELS.append(dict(slug=slug, file=file, theme=theme, tag=tag, panels=panels))

def stadium(y, ink, gold=GOLD, ghost=False):
    """A plain stadium with two domed towers; y = ground line."""
    arches = ''.join(f'<path d="M{x} {y} V{y-70} a26 26 0 0 1 52 0 V{y}" fill="none" stroke="{ink}" stroke-width="7"/>' for x in range(180, 360, 74))
    arches += ''.join(f'<path d="M{x} {y} V{y-70} a26 26 0 0 1 52 0 V{y}" fill="none" stroke="{ink}" stroke-width="7"/>' for x in range(700, 880, 74))
    towers = ''
    for x in (410, 570):
        towers += (f'<rect x="{x}" y="{y-330}" width="100" height="330" fill="none" stroke="{ink}" stroke-width="9"/>'
                   f'<path d="M{x+6} {y-330} C{x+6} {y-400} {x+94} {y-400} {x+94} {y-330} Z" fill="{gold}" stroke="{ink}" stroke-width="8"/>'
                   f'<line x1="{x+50}" y1="{y-384}" x2="{x+50}" y2="{y-440}" stroke="{ink}" stroke-width="7"/>'
                   f'<path d="M{x+50} {y-440} h46 l-12 16 12 16 h-46 Z" fill="{gold}" stroke="{ink}" stroke-width="4"/>'
                   + ''.join(f'<rect x="{x+34}" y="{y-290+k*76}" width="32" height="46" rx="14" fill="{ink}"/>' for k in range(3)))
    body = f'<rect x="130" y="{y-130}" width="820" height="130" fill="none" stroke="{ink}" stroke-width="8"/>' + arches + towers
    if ghost:
        body = '<g stroke-dasharray="12 18" opacity=".4">' + body.replace(f'fill="{gold}"', 'fill="none"').replace(f'fill="{ink}"', 'fill="none"') + '</g>'
    return body + ground(y, ink)

def beach(cx, cy, r, ink=INK):
    cols = [RED, CREAM, GOLD, CREAM, GREEN, CREAM]
    out = ''
    import math
    for i, c in enumerate(cols):
        a, b = math.radians(i * 60), math.radians((i + 1) * 60)
        out += f'<path d="M{cx} {cy} L{cx+r*math.cos(a):.1f} {cy+r*math.sin(a):.1f} A{r} {r} 0 0 1 {cx+r*math.cos(b):.1f} {cy+r*math.sin(b):.1f} Z" fill="{c}"/>'
    return out + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{ink}" stroke-width="7"/><circle cx="{cx}" cy="{cy}" r="{r*.16:.0f}" fill="{CREAM}" stroke="{ink}" stroke-width="5"/>'

def pitch(y, ink): return ground(y, ink)

# ====================================================================== THIS DAY IN HISTORY
news('td-charlton', '2026-12-21_1500_thisday-charlton.mp4', 'SATURDAY · 21 DECEMBER 1957', [
    P(3.4, h('5–1 DOWN.<br>THEY WON 7–6.') + s('With 27 minutes left, Charlton looked beaten.'),
      board(90, 980, 840, [('CHARLTON', '1'), ('HUDDERSFIELD', '5')], NI, size=70, rowh=130) + fig('dribble', 305, 1370, 470, NI)),
    P(4.2, h('DOWN TO<br>10 MEN', 'h2') + s('Captain Derek Ufton dislocated his shoulder in about the 17th minute.', .3) + m('No substitutes were allowed in 1957.', 1.4),
      ten_men(NI)),
    P(4.2, h('JOHNNY<br>SUMMERS', 'h2') + s('He scored <b>5</b>. The comeback was on.', .3) + m('All with his right foot, says the Yorkshire Post.', 1.4),
      far(NI) + fig('striker_shot', 80, 995, 620, NI)),
    P(4.2, h('89TH MINUTE', 'h2') + s('John Ryan scored the winner. Charlton 7, Huddersfield 6.', .3) + m('12,535 people saw it.', 1.4),
      fig('knee_slide', 180, 900, 700, NI)),
    P(3.8, h('SCORE 6.<br>STILL LOSE.', 'h2') + s('Huddersfield are still cited as the only Football League side to do it.', .3),
      board(90, 980, 840, [('CHARLTON', '7'), ('HUDDERSFIELD', '6')], NI, size=70, rowh=130) + fig('celebrate', 305, 1370, 470, NI)),
])

news('td-shilton', '2026-12-22_1500_thisday-shilton.mp4', 'SUNDAY · 22 DECEMBER 1996', [
    P(3.4, h('1,000 LEAGUE<br>GAMES') + s('At 47, a goalkeeper went where no British player had been.'),
      far(NI, 330, 1380, 420) + fig('keeper_ready', 230, 880, 700, NI)),
    P(4.4, h('PETER<br>SHILTON', 'h2') + s('For Leyton Orient against Brighton, he became the first British player to reach 1,000.', .3) + m('He was 47.', 1.8),
      far(NI, 610, 1380, 380) + fig('keeper_ready', 100, 960, 620, NI)),
    P(4.0, h('CLEAN<br>SHEET', 'h2') + s('Orient won 2–0. Nobody got past him.', .3),
      goal(140, 1520, 800, NI, 420) + fig('keeper_dive', 180, 880, 720, NI)),
    P(3.8, h('WHAT A<br>CAREER', 'h2') + s('About 8,000 came to watch, and it was shown live on television.', .3) + m('Who is the best keeper you have seen?', 1.5),
      fig('fans', 90, 880, 900, NI)),
])

news('td-athletico', '2026-12-23_1500_thisday-athletico.mp4', 'SUNDAY · 23 DECEMBER 2001', [
    P(3.4, h('8 GOALS IN<br>4 GAMES') + s('One striker carried his club to a first Brazilian title.'),
      far(NI) + fig('striker_shot', 60, 900, 690, NI)),
    P(4.0, h('ATHLETICO<br>PARANAENSE', 'h2') + s('The club from Curitiba had never been champions of Brazil.', .3),
      fig('dribble', 160, 900, 720, NI)),
    P(4.2, h('FIRST LEG:<br>4–2', 'h2') + s('Alex Mineiro scored a hat-trick against São Caetano.', .3),
      board(90, 980, 840, [('ATHLETICO', '4'), ('SÃO CAETANO', '2')], NI, size=70, rowh=130) + fig('striker_shot', 305, 1370, 470, NI)),
    P(4.4, h('SECOND LEG:<br>0–1', 'h2') + s('Mineiro scored again, away from home.', .3) + m('Athletico were champions, 5–2 on aggregate.', 1.5),
      fig('trophy_lift', 265, 1070, 550, NI)),
])

news('td-leeds', '2026-12-24_1500_thisday-leeds.mp4', 'SUNDAY · 24 DECEMBER 1995', [
    P(3.4, h('CHRISTMAS EVE<br>AT ELLAND ROAD', 'h2') + s('Leeds had just been humbled. Then Man United came to town.'),
      board(90, 980, 840, [('LEEDS', '3'), ('MAN UNITED', '1')], NI, size=70, rowh=130) + fig('fans', 305, 1370, 470, NI)),
    P(4.0, h('EARLY<br>PENALTY', 'h2') + s('Gary McAllister put Leeds ahead.', .3) + m('Andy Cole levelled after half an hour.', 1.5),
      far(NI) + fig('striker_shot', 60, 900, 660, NI)),
    P(4.0, h('YEBOAH,<br>THEN DEANE', 'h2') + s('Tony Yeboah made it 2–1 before the break.', .3) + m('Brian Deane added the third.', 1.5),
      fig('header', 40, 900, 700, NI)),
    P(3.8, h('3–1', 'h') + s('39,801 saw Leeds beat the champions-to-be.', .3),
      fig('fans', 90, 880, 900, NI)),
])

news('td-christmas', '2026-12-25_1500_thisday-christmasday.mp4', 'SATURDAY · 25 DECEMBER 1965', [
    P(3.4, h('FOOTBALL ON<br>CHRISTMAS DAY') + s('In 1965, England played league football on 25 December for the last time.'),
      fig('celebrate', 230, 940, 620, NI) + snow(NI)),
    P(4.2, h('BLACKPOOL 4<br>BLACKBURN 2', 'h2') + s('A First Division match, with 20,851 in the ground.', .3),
      fig('fans', 90, 860, 900, NI)),
    P(4.2, h('ALAN BALL<br>SCORED', 'h2') + s('7 months later he was a World Cup winner.', .3),
      far(NI) + fig('striker_shot', 60, 900, 680, NI)),
    P(4.0, h('AND THEN<br>NO MORE', 'h2') + s('England has not staged a Christmas Day league match since.', .3) + m('Would you go to one?', 1.5),
      fig('manager_point', 140, 975, 630, NI) + ball(820, 1480, 50, NI)),
])

def tally(rows, y):
    out = f'<rect x="64" y="{y}" width="880" height="{len(rows)*96+30}" rx="14" fill="{NI}"/>'
    for i, (a, sc, b) in enumerate(rows):
        ty = y + 80 + i * 96
        out += (f'<text x="410" y="{ty}" fill="{CREAM}" font-family="Anton" font-size="46" letter-spacing="1" text-anchor="end">{a}</text>'
                f'<text x="504" y="{ty}" fill="{GOLD}" font-family="Anton" font-size="56" text-anchor="middle">{sc}</text>'
                f'<text x="598" y="{ty}" fill="{CREAM}" font-family="Anton" font-size="46" letter-spacing="1">{b}</text>')
    return out

news('td-boxingday', '2026-12-26_1500_thisday-boxingday.mp4', 'THURSDAY · 26 DECEMBER 1963', [
    P(3.4, h('66 GOALS<br>IN ONE DAY') + s('10 First Division matches. One unbelievable Boxing Day.'),
      ''.join(ball(130 + (i % 11) * 82 + (i // 11) * 3, 1110 + (i // 11) * 82, 34, NI) for i in range(66))),
    P(4.6, h('10–1, 8–2,<br>6–1, 6–1', 'h2'),
      tally([('FULHAM', '10–1', 'IPSWICH'), ('WEST HAM', '2–8', 'BLACKBURN'), ('BURNLEY', '6–1', 'MAN UTD'), ('LIVERPOOL', '6–1', 'STOKE'), ('BLACKPOOL', '1–5', 'CHELSEA')], 800)
      + fig('striker_shot', 90, 1290, 340, NI) + fig('celebrate', 640, 1290, 340, NI), top=520),
    P(4.4, h('AND THE REST', 'h2'),
      tally([('WEST BROM', '4–4', 'SPURS'), ('FOREST', '3–3', 'SHEFF UTD'), ('WOLVES', '3–3', 'VILLA'), ('SHEFF WED', '3–0', 'BOLTON'), ('LEICESTER', '2–0', 'EVERTON')], 700)
      + fig('header', 90, 1260, 380, NI) + fig('knee_slide', 620, 1260, 380, NI), top=520),
    P(4.4, h('2 DAYS LATER', 'h2') + s('Ipswich beat Fulham 4–2.', .3) + m('And Man United beat Burnley 5–1.', 1.6),
      fig('celebrate', 220, 930, 640, NI)),
])

news('td-racing', '2026-12-27_1500_thisday-racing.mp4', 'THURSDAY · 27 DECEMBER 2001', [
    P(3.4, h('35 YEARS OF<br>WAITING. OVER.') + s('A whole generation had never seen them win the league.'),
      fig('fans', 90, 900, 900, NI)),
    P(4.0, h('RACING CLUB', 'h2') + s('Their last Argentine league title had come in 1966.', .3),
      fig('manager_point', 180, 900, 720, NI)),
    P(4.4, h('1–1 AT VÉLEZ', 'h2') + s('Gabriel Loeschbor headed Racing in front. A draw was enough.', .3),
      fig('header', 30, 880, 720, NI)),
    P(4.6, h('CHAMPIONS', 'h') + s('About 30,000 fans in the ground. About 40,000 more watched a screen at Racing’s own stadium.', .3),
      fig('trophy_lift', 230, 1000, 620, NI)),
])

# ====================================================================== STAT OF THE DAY (hook experiment)
def stat_hook(num, hook, art, nsz=430):
    return P(3.4, f'<div class="big" style="font-size:{nsz}px">{num}</div>' + h(hook, 'h2'), art, top=370)

stat('stat-zoff', '2026-12-21_2000_stat-zoff.mp4', [
    stat_hook('40', 'HE WON THE<br>WORLD CUP<br>AT THIS AGE.', fig('trophy_lift', 330, 1130, 470, CREAM)),
    P(3.6, h('DINO ZOFF') + s('Italy’s goalkeeper and captain.', .2) + s('<span class="g">40 years and 133 days</span> in the 1982 final.', 1.0),
      goal(250, 1480, 580, CREAM, 210) + fig('keeper_ready', 230, 880, 700, CREAM)),
    P(3.4, h('OLDEST IN<br>A FINAL', 'h2') + bar('Zoff, 1982', '40', 100, True, .2) + bar('Pelé, 1958', '17', 43, False, .6),
      fig('celebrate', 300, 1110, 480, CREAM)),
])

stat('stat-brazil', '2026-12-22_2000_stat-brazil-norway.mp4', [
    stat_hook('0', 'BRAZIL WINS IN<br>5 GAMES AGAINST<br>WHICH TEAM?', fig('dribble', 400, 1070, 540, CREAM)),
    P(3.6, h('NORWAY') + s('5 matches. Brazil have won <span class="g">none</span> of them.', .2) + bar('Norway wins', '3', 60, True, .7) + bar('Draws', '2', 40, False, 1.1) + bar('Brazil wins', '0', 0, False, 1.5),
      fig('celebrate', 290, 1080, 500, CREAM)),
    P(3.6, h('TWICE AT A<br>WORLD CUP', 'h2') + s('Norway won 2–1 in 1998.', .3) + s('And 2–1 in 2026, with 2 Haaland goals.', 1.4),
      fig('header', 40, 960, 680, CREAM)),
])

def balls53():
    return ''.join(ball(112 + (i % 9) * 100, 960 + (i // 9) * 100, 38, INK, GOLD) for i in range(53))

stat('stat-crouch', '2026-12-23_2000_stat-crouch.mp4', [
    stat_hook('53', 'PREMIER LEAGUE<br>HEADED GOALS.<br>NOBODY HAS MORE.', fig('header', 160, 1070, 520, CREAM)),
    P(3.6, h('PETER<br>CROUCH') + s('The Premier League record, scored between 2002 and 2019.', .2),
      fig('header', 30, 900, 750, CREAM)),
    P(3.4, h('ALL 53', 'h2') + s('One ball for every headed goal.', .2), balls53()),
])

stat('stat-matthews', '2026-12-24_2000_stat-matthews.mp4', [
    stat_hook('50', 'WHO WAS STILL<br>IN THE TOP FLIGHT<br>AT THIS AGE?', fig('dribble', 390, 1120, 500, CREAM)),
    P(3.8, h('SIR STANLEY<br>MATTHEWS', 'h2') + s('Stoke City v Fulham, 6 February 1965.', .2) + s('<span class="g">5 days</span> after his 50th birthday.', 1.2),
      fig('dribble', 200, 900, 740, CREAM)),
    P(3.4, h('STILL GOING', 'h2') + bar('Last top-flight match', '50', 100, True, .2) + bar('Last England match', '42', 84, False, .6) + m('He was knighted that year, too.', 1.4) if False else
      h('STILL GOING', 'h2') + bar('Last top-flight match', '50', 100, True, .2) + bar('Last England match', '42', 84, False, .6),
      fig('celebrate', 300, 1080, 500, CREAM)),
])

stat('stat-cech', '2026-12-25_2000_stat-cech.mp4', [
    stat_hook('202', 'PREMIER LEAGUE<br>CLEAN SHEETS.<br>NO ONE HAS MORE.', goal(150, 1570, 780, CREAM, 320) + fig('keeper_dive', 250, 1080, 560, CREAM)),
    P(3.6, h('PETR ČECH') + s('The Premier League record, with Chelsea and Arsenal.', .2),
      goal(250, 1500, 580, CREAM, 210) + fig('keeper_ready', 230, 900, 700, CREAM)),
    P(3.4, h('NEARLY 1<br>IN EVERY 2', 'h2') + bar('Premier League games', '443', 100, False, .2) + bar('Clean sheets', '202', 46, True, .6),
      goal(150, 1570, 780, CREAM, 300) + fig('keeper_dive', 260, 1120, 520, CREAM)),
])

def seven():
    out = ''
    for i, yr in enumerate(('2006', '2007', '2014', '2015', '2016', '2020', '2023')):
        cx, y = (170 + i * 235, 1210) if i < 4 else (288 + (i - 4) * 235, 1500)
        out += cup(cx, y, 190, CREAM) + f'<text x="{cx}" y="{y+62}" fill="{CREAM}" font-family="Anton" font-size="46" text-anchor="middle">{yr}</text>'
    return out

stat('stat-sevilla', '2026-12-26_2000_stat-sevilla.mp4', [
    stat_hook('7/7', 'UEFA CUP AND<br>EUROPA LEAGUE<br>FINALS. WHICH CLUB?', cup(520, 1560, 380, CREAM)),
    P(3.6, h('SEVILLA') + s('7 UEFA Cup and Europa League finals.', .2) + s('<span class="g">7 wins.</span>', 1.0),
      fig('trophy_lift', 190, 940, 700, CREAM)),
    P(3.8, h('EVERY ONE<br>OF THEM', 'h2'), seven()),
])

stat('stat-cafu', '2026-12-27_2000_stat-cafu.mp4', [
    stat_hook('2', 'ONLY 2 MEN<br>HAVE PLAYED IN<br>3 WORLD CUP<br>FINALS.', cup(800, 1580, 330, CREAM)),
    P(3.6, h('CAFU') + s('Brazil · 1994, 1998 and 2002.', .2) + m('He won 2 of the 3.', 1.2),
      fig('trophy_lift', 190, 950, 700, CREAM)),
    P(3.6, h('MESSI') + s('Argentina · 2014, 2022 and 2026.', .2) + m('He joined Cafu this summer, winning 1 of the 3.', 1.2) if False else
      h('MESSI') + s('Argentina · 2014, 2022 and 2026.', .2) + m('He joined Cafu in 2026. He won 1 of the 3.', 1.2),
      fig('dribble', 170, 900, 760, CREAM)),
])

# ====================================================================== GUESS WHO
HX, HY = 340.9, 169.2   # head centre in dribble.svg

def mystery(y=900, size=860):
    x = 110
    hx, hy = x + size * HX / 600, y + size * HY / 600
    return (_fig('dribble', x, y, size, INK) +
            f'<circle cx="{hx:.0f}" cy="{hy:.0f}" r="{size*0.085:.0f}" fill="{GOLD}" stroke="{INK}" stroke-width="7"/>'
            f'<text x="{hx:.0f}" y="{hy+size*0.045:.0f}" font-family="Anton" font-size="{size*0.125:.0f}" fill="{GREEN}" text-anchor="middle">?</text>')

def clue(n, text, extra=''):
    return h(f'CLUE {n}', 'h2') + f'<div class="s" style="font-size:66px">{text}</div>' + extra

pool('guess-cruyff', '2026-12-22_0000_guess-who.mp4', 'GUESS WHO?', 'cream', [
    P(3.6, h('WHO AM I?') + f'<div class="s" style="font-size:62px"><b class="gr">Clue 1:</b> I scored on my debut, and we still lost 3–1.</div>' + m('No googling.'), mystery()),
    P(3.4, clue(2, 'I won 3 European Cups in a row with my first club.'), mystery()),
    P(3.4, clue(3, 'I was the first man to win the Ballon d’Or 3 times.'), mystery()),
    P(1.8, h('GOT IT?') + s('Say the name before it appears.'), mystery()),
    P(4.4, h('JOHAN<br>CRUYFF') + s('The man who gave his name to a turn.', .3) + m('Ajax debut at 17 · 3 straight European Cups · Ballon d’Or 1971, 1973, 1974', 1.2),
      fig('dribble', 180, 900, 740, INK)),
])

# ====================================================================== GONE BUT NOT FORGOTTEN
pool('gone-wembley', '2026-12-23_0000_gone-wembley.mp4', 'GONE BUT NOT FORGOTTEN', 'cream', [
    P(3.4, h('THE TWIN<br>TOWERS<br>ARE GONE') + s('The old Wembley, 1923 to 2000.'), stadium(1580, INK)),
    P(4.4, h('1923', 'h') + s('Its first FA Cup final: Bolton 2, West Ham 0.', .3) + m('The crowd was so big that police on horseback, one on a white horse, had to clear the pitch.', 1.4),
      fig('fans', 90, 980, 900, INK)),
    P(4.0, h('1966') + s('England beat West Germany 4–2 and lifted the World Cup there.', .3),
      fig('trophy_lift', 200, 930, 680, INK)),
    P(4.2, h('7 OCTOBER<br>2000', 'h2') + s('England 0, Germany 1.', .3) + m('Dietmar Hamann scored the last goal at the old ground.', 1.2),
      far(INK) + fig('striker_shot', 60, 940, 660, INK)),
    P(4.0, h('2003', 'h') + s('The towers came down. The new Wembley opened in 2007.', .3) + m('What is your first Wembley memory?', 1.4), stadium(1580, INK, ghost=True)),
])

# ====================================================================== ORIGIN STORY
def spot(y=1520): return goal(240, y - 150, 600, INK, 300) + ground(y - 150, INK) + ball(540, y, 34, INK)
pool('origin-penalty', '2026-12-25_0000_origin-penalty.mp4', 'ORIGIN STORY', 'cream', [
    P(3.4, h('A GOALKEEPER<br>INVENTED THE<br>PENALTY'), goal(250, 1420, 580, INK, 210) + fig('keeper_ready', 230, 840, 700, INK) + ball(790, 1540, 40)),
    P(4.4, h('WILLIAM<br>McCRUM', 'h2') + s('Goalkeeper of Milford, in County Armagh, Ireland.', .3) + m('His idea reached the lawmakers in 1890.', 1.6),
      goal(130, 1540, 820, INK, 420) + fig('keeper_dive', 180, 980, 720, INK)),
    P(4.0, h('“THE DEATH<br>PENALTY”', 'h2') + s('That is what the press called it.', .3), fig('manager_point', 90, 900, 740, INK) + ball(870, 1540, 52)),
    P(4.4, h('2 JUNE 1891', 'h2') + s('The penalty kick became part of the laws.', .3) + m('135 years later, it still decides finals.', 1.6),
      far(INK) + fig('striker_shot', 50, 900, 690, INK)),
])

# ====================================================================== STRANGE BUT TRUE
pool('sbt-beachball', '2026-12-26_0000_sbt-beachball.mp4', 'STRANGE BUT TRUE', 'cream', [
    P(3.4, h('A GOAL OFF<br>A BEACH BALL') + s('It happened in the Premier League.'),
      far(INK) + fig('striker_shot', 40, 940, 640, INK) + beach(700, 1190, 92)),
    P(3.8, h('17 OCTOBER<br>2009', 'h2') + s('Sunderland v Liverpool. Darren Bent shoots.', .3),
      fig('striker_shot', 170, 900, 720, INK)),
    P(4.0, h('THE SHOT HITS<br>A BEACH BALL', 'h2') + s('It wrong-foots Pepe Reina and goes in.', .3),
      goal(110, 1560, 860, INK, 420) + fig('keeper_ready', 70, 1010, 590, INK)
      + beach(720, 1500, 100) + f'<path d="M420 1090 L700 1400 L890 1210" fill="none" stroke="{INK}" stroke-width="6" stroke-dasharray="6 22" stroke-linecap="round" stroke-opacity=".5"/>' + ball(895, 1200, 46)),
    P(4.0, h('WHO THREW<br>IT ON?', 'h2') + s('A Liverpool fan.', .5) + m('Sunderland won 1–0.', 1.7),
      fig('fans', 90, 860, 900, INK) + beach(540, 1010, 80)),
    P(4.2, h('IT SHOULD NOT<br>HAVE STOOD', 'h2') + s('The laws say the referee stops play for outside interference.', .3),
      fig('manager_point', 160, 900, 740, INK)),
])

# ====================================================================== THEN VS NOW
def dots(n, x, y, cols, r, gap, fill):
    return ''.join(ball(x + (i % cols) * gap, y + (i // cols) * gap, r, INK, fill) for i in range(n))
pool('tvn-europeancup', '2026-12-27_0000_thenvsnow-europeancup.mp4', 'THEN VS NOW', 'cream', [
    P(3.4, h('16 CLUBS THEN.<br>36 NOW.') + s('The first European Cup v the 2025–26 Champions League.'),
      dots(16, 120, 1180, 4, 34, 92, CREAM) + dots(36, 560, 1090, 6, 28, 74, GOLD) +
      f'<text x="258" y="1590" font-family="Anton" font-size="52" fill="{INK}" text-anchor="middle">1955–56</text><text x="745" y="1590" font-family="Anton" font-size="52" fill="{INK}" text-anchor="middle">2025–26</text>'),
    P(4.0, h('MATCHES') + bar('1955–56', '29', 15, False, .2, INK) + bar('2025–26', '189', 100, True, .7, INK),
      fig('dribble', 280, 1060, 560, INK)),
    P(4.0, h('GOALS') + bar('1955–56', 'ABOUT 130', 20, False, .2, INK) + bar('2025–26', '655', 100, True, .7, INK),
      far(INK) + fig('striker_shot', 90, 1060, 540, INK)),
    P(4.4, h('GOALS PER<br>GAME', 'h2') + bar('1955–56', 'OVER 4', 100, True, .2, INK) + bar('2025–26', '3.5', 79, False, .7, INK) + m('The first one was the wilder one.', 1.6),
      fig('celebrate', 320, 1130, 480, INK)),
    P(4.2, h('THE WINNERS', 'h2') + s('Then: Real Madrid.', .3) + s('Now: Paris Saint-Germain.', 1.1) + m('Which era would you rather watch?', 2.0),
      fig('trophy_lift', 240, 1030, 600, INK)),
])

# ====================================================================== THE STREETS WON'T FORGET
def years(txt):
    return f'<div style="font:400 150px Anton;line-height:1;color:{GOLD}">{txt}</div>'
def st(text, delay=.5): return f'<div class="s r" data-d="{delay}" style="font-size:64px">{text}</div>'
two_cups = cup(340, 1500, 420, CREAM) + cup(740, 1500, 420, CREAM) + ground(1500, CREAM)

REELS.append(dict(slug='streets-forest', file='2026-12-28_0000_streets-forest.mp4', theme='ink', tag='THE STREETS WON’T FORGET', panels=[
    P(4.6, h('CLOUGH’S<br>FOREST') + f'<div class="s" style="font-size:68px">A club in the Second Division. 5 years later, champions of Europe twice.</div>', two_cups),
    P(6.0, years('1975') + st('Brian Clough walks in. Nottingham Forest are 13th in the Second Division.', .3), fig('manager_point', 190, 890, 760, CREAM)),
    P(5.6, years('1977') + st('They go up. Only 3rd place, but it is enough.', .3), fig('dribble', 180, 890, 760, CREAM)),
    P(6.0, years('1978') + st('First season back, and they are champions of England.', .3), fig('trophy_lift', 180, 900, 720, CREAM).replace('stroke="#141414"', f'stroke="{CREAM}"')),
    P(7.0, years('1979') + st('Munich. John Robertson crosses. Trevor Francis dives in and heads it home.', .3) + m('Forest 1, Malmö 0. Champions of Europe.', 3.2),
      fig('header', 30, 980, 640, CREAM)),
    P(7.0, years('1980') + st('Madrid. Robertson scores this time, and Forest hold on.', .3) + m('Forest 1, Hamburg 0. Champions of Europe again.', 3.2),
      fig('knee_slide', 160, 920, 740, CREAM)),
    P(6.0, h('1 LEAGUE TITLE.<br>2 EUROPEAN CUPS.', 'h2') + st('No other club has won Europe’s top prize more often than its own league.', .8), two_cups),
    P(3.2, f'<div class="s" style="font-size:110px;margin-top:240px">The streets<br>won’t forget.</div>', fig('fans', 90, 920, 900, CREAM)),
]))

# Music: (track in AUDIO_DIR, start second). No track more than twice in a batch,
# and the two posts of a hook test pair share one.
MUSIC = {
    'td-charlton': ('champions', 27), 'stat-zoff': ('success', 9), 'guess-cruyff': ('feelsgood', 0),
    'td-shilton': ('campfire', 0), 'stat-brazil': ('success', 9), 'gone-wembley': ('reflections', 60),
    'td-athletico': ('wish', 18), 'stat-crouch': ('traka', 24),
    'td-leeds': ('beautiful', 30), 'stat-matthews': ('traka', 24), 'origin-penalty': ('onfire', 9),
    'td-christmas': ('campfire', 0), 'stat-cech': ('bringit', 48), 'sbt-beachball': ('overdrive', 39),
    'td-boxingday': ('champions', 27), 'stat-sevilla': ('bringit', 48), 'tvn-europeancup': ('feelsgood', 18),
    'td-racing': ('igotyou', 42), 'stat-cafu': ('wish', 18), 'streets-forest': ('nostalgia', 24),
}
for r in REELS:
    name, start = MUSIC[r['slug']]
    r.update(track=name + '.mp4', start=start)
