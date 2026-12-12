"""Reel versions of the 21 queued image posts from Mon 14 to Mon 21 Dec 2026 (00:00).
Same facts as the approved images and captions.
usage: python3 reel/slideshow.py reels_swap2.py [slug ...] [--stills]"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import reels_dec21 as b
from reels_dec21 import (P, h, s, m, news, stat, pool, stat_hook, fig, far, man, mystery, clue, years, st,
                         ground, goal, ball, cup, board, bar, CREAM, GOLD, GREEN, INK, RED, NI,
                         SCRATCH, OUT_DIR, AUDIO_DIR, STILLS_DIR)
REELS = b.REELS
REELS.clear()

DARK = '#141414'

def big(num, size=430, cls=''):
    return f'<div class="big {cls}" style="font-size:{size}px">{num}</div>'

def txt(x, y, t, size=52, fill=INK, spacing=2):
    return f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Anton" font-size="{size}" letter-spacing="{spacing}" fill="{fill}">{t}</text>'

def shirt(x, y, w, fill, ink=INK):
    return (f'<svg x="{x}" y="{y}" width="{w}" height="{w}" viewBox="0 0 200 200"><path d="M68 28 L86 20 Q100 38 114 20 L132 28 L182 58 L160 96 L142 86 V182 H58 V86 L40 96 L18 58 Z" '
            f'fill="{fill}" stroke="{ink}" stroke-width="5" stroke-linejoin="round"/></svg>')

def record(cx, cy, r):
    rings = ''.join(f'<circle cx="{cx}" cy="{cy}" r="{r*k:.0f}" fill="none" stroke="#3a3a3a" stroke-width="3"/>' for k in (.86, .72, .58))
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{DARK}"/>{rings}<circle cx="{cx}" cy="{cy}" r="{r*.36:.0f}" fill="{GOLD}"/><circle cx="{cx}" cy="{cy}" r="{r*.05:.0f}" fill="{DARK}"/>'

def row(n, cx0, cy, step, r, fill=GOLD):
    return ''.join(f'<circle cx="{cx0 + i*step}" cy="{cy}" r="{r}" fill="{fill}"/>' for i in range(n))

# =============================================================== Mon 14 00:00 · Streets: Leicester
trophy = cup(540, 1530, 520, CREAM) + ground(1530, CREAM)
pool('swap-leicester', '2026-12-14_0000_streets-leicester.mp4', 'THE STREETS WON’T FORGET', 'ink', [
    P(4.4, h('5,000–1.<br>THEY DID IT<br>ANYWAY.'), trophy),
    P(5.6, years('2014') + st('At Christmas, Leicester City are bottom of the Premier League.', .3), fig('dribble', 190, 900, 740, CREAM)),
    P(6.0, years('2015') + st('Claudio Ranieri’s side start the new season at 5,000–1 to win it.', .3), fig('manager_point', 190, 890, 760, CREAM)),
    P(6.0, h('11 GAMES<br>IN A ROW', 'h2') + st('Jamie Vardy scores in every one. 13 goals, a Premier League record.', .3), fig('striker_shot', 70, 900, 740, CREAM)),
    P(5.4, h('TOP AT<br>CHRISTMAS', 'h2') + st('One year after sitting at the bottom.', .3), fig('knee_slide', 170, 900, 740, CREAM)),
    P(6.4, h('2 MAY 2016', 'h2') + st('Chelsea hold Tottenham to 2⁠–⁠2. The title is Leicester’s.', .3) + m('81 points, 10 clear at the end.', 2.6), fig('trophy_lift', 190, 900, 720, CREAM).replace('stroke="#141414"', f'stroke="{CREAM}"')),
    P(4.6, f'<div class="s" style="font-size:96px">The streets<br>won’t forget.</div>' + m('Where were you when Leicester became champions?', 1.0), fig('fans', 90, 940, 900, CREAM)),
])

# =============================================================== Mon 14 15:00 · City 6-3 Arsenal
news('swap-city', '2026-12-14_1500_thisday-city-arsenal.mp4', 'SATURDAY · 14 DECEMBER 2013', [
    P(3.4, h('9 GOALS.<br>AND CITY<br>GOT 6.'), board(90, 1010, 840, [('MAN CITY', '6'), ('ARSENAL', '3')], NI, size=70, rowh=130) + fig('knee_slide', 330, 1340, 400, NI)),
    P(4.2, h('THE LEADERS<br>COME TO TOWN', 'h2') + s('Arsenal arrived at the Etihad on top of the Premier League.', .3) + m('Sergio Agüero opened the scoring early on.', 1.6),
      far(NI) + fig('striker_shot', 90, 1100, 540, NI)),
    P(4.4, h('THEO<br>WALCOTT', 'h2') + s('He scored twice for Arsenal, and Per Mertesacker added a third.', .3), fig('header', 100, 940, 680, NI)),
    P(4.6, h('BUT CITY<br>KEPT COMING', 'h2') + s('Fernandinho scored 2. Negredo, David Silva and Yaya Touré added one each.', .3) + m('What’s the wildest game you’ve seen between title rivals?', 1.9),
      fig('celebrate', 290, 1160, 460, NI)),
])

# =============================================================== Mon 14 20:00 · Milla
stat('swap-milla', '2026-12-14_2000_stat-milla.mp4', [
    stat_hook('42', 'YEARS OLD.<br>AND SCORING AT<br>A WORLD CUP.', fig('dribble', 300, 1110, 480, CREAM)),
    P(3.8, h('ROGER<br>MILLA', 'h2') + s('For Cameroon against Russia, on 28 June 1994.', .2) + s('<span class="g">42 years and 39 days</span> old.', 1.2),
      far(CREAM) + fig('striker_shot', 90, 1100, 540, CREAM)),
    P(4.2, h('STILL THE<br>OLDEST', 'h2') + bar('Milla, 1994', '42', 100, True, .2) + bar('Ronaldo, 2026', '41', 98, False, .6) + m('Who’s the oldest player you’ve watched score?', 1.5),
      fig('celebrate', 300, 1120, 470, CREAM)),
])

# =============================================================== Tue 15 00:00 · Guess Who: Yashin
pool('swap-yashin', '2026-12-15_0000_guess-yashin.mp4', 'GUESS WHO?', 'cream', [
    P(3.8, h('WHO AM I?') + f'<div class="s" style="font-size:62px"><b class="gr">Clue 1:</b> I won a Soviet ice hockey cup in 1953, playing in goal.</div>' + m('No googling.'), mystery()),
    P(3.6, clue(2, 'I was an Olympic champion in 1956 and a European champion in 1960.'), mystery()),
    P(3.8, clue(3, 'I am still the only goalkeeper to win the men’s Ballon d’Or.'), mystery()),
    P(1.8, h('GOT IT?') + s('Say the name before it appears.'), mystery()),
    P(4.6, h('LEV<br>YASHIN') + s('“The Black Spider”', .3) + m('Ballon d’Or 1963 · 5 Soviet league titles and 3 Soviet Cups with Dynamo Moscow', 1.1),
      goal(140, 1560, 800, INK, 400) + fig('keeper_dive', 200, 1000, 700, INK)),
])

# =============================================================== Tue 15 15:00 · Bosman
contract = (f'<g transform="rotate(-5 540 1250)"><rect x="340" y="960" width="400" height="560" rx="14" fill="#FBF7EE" stroke="{NI}" stroke-width="8"/>'
            + txt(540, 1050, 'CONTRACT', 56, NI, 4)
            + ''.join(f'<rect x="390" y="{1100+i*56}" width="{300 if i % 3 else 240}" height="14" rx="7" fill="{NI}" opacity=".35"/>' for i in range(6))
            + f'<g transform="rotate(-16 540 1420)"><rect x="380" y="1375" width="320" height="96" rx="10" fill="none" stroke="{RED}" stroke-width="9"/>' + txt(540, 1445, 'EXPIRED', 68, RED, 4) + '</g></g>')
news('swap-bosman', '2026-12-15_1500_thisday-bosman.mp4', 'FRIDAY · 15 DECEMBER 1995', [
    P(3.4, h('ONE RULING.<br>TRANSFERS<br>CHANGED.'), contract),
    P(4.4, h('JEAN-MARC<br>BOSMAN', 'h2') + s('His move from RFC Liège to Dunkerque collapsed in 1990, after his contract ran out.', .3), fig('dribble', 210, 990, 660, NI)),
    P(4.2, h('HE TOOK IT<br>TO COURT', 'h2') + s('The European Court of Justice ruled in his favour.', .3), contract),
    P(4.8, h('NO MORE FEE', 'h2') + s('Out-of-contract EU players could now move to another EU country for free.', .3) + m('Limits on players from other EU countries went too.', 1.8),
      far(NI) + fig('striker_shot', 90, 1100, 540, NI)),
    P(3.8, h('BETTER<br>OR WORSE?', 'h2') + s('Did the Bosman ruling make football better?', .3), fig('manager_point', 190, 930, 720, NI)),
])

# =============================================================== Tue 15 20:00 · Camp Nou
stat('swap-campnou', '2026-12-15_2000_stat-campnou.mp4', [
    stat_hook('91,648', 'FANS AT A<br>WOMEN’S CLUB<br>MATCH.', fig('fans', 140, 1020, 800, CREAM), 290),
    P(4.2, h('CAMP NOU') + s('22 April 2022. Barcelona beat Wolfsburg 5–1.', .3) + m('First leg of the Women’s Champions League semi-final.', 1.4),
      far(CREAM) + fig('striker_shot', 90, 1100, 540, CREAM)),
    P(4.4, h('A RECORD<br>CROWD', 'h2') + s('Bigger ones are credited to the unofficial 1971 World Cup in Mexico.', .3) + m('What’s the biggest crowd you’ve been part of?', 1.6),
      fig('fans', 90, 940, 900, CREAM)),
])

# =============================================================== Wed 16 00:00 · Barbados
nets = goal(140, 1540, 360, INK, 220) + goal(580, 1540, 360, INK, 220) + ball(540, 1440, 44)
pool('swap-barbados', '2026-12-16_0000_sbt-barbados.mp4', 'STRANGE BUT TRUE', 'cream', [
    P(3.4, h('THEY SCORED<br>AN OWN GOAL<br>ON PURPOSE.'), goal(200, 1530, 680, INK, 360) + ball(350, 1300, 50) + fig('keeper_ready', 300, 1050, 520, INK)),
    P(5.2, h('THE ODD<br>RULES', 'h2') + s('1994 Caribbean Cup qualifier. Barbados had to beat Grenada by 2 goals.', .3) + m('No draws. A golden goal in extra time counted as 2.', 2.2),
      fig('referee_card', 270, 1120, 480, INK)),
    P(4.8, h('3 MINUTES<br>LEFT', 'h2') + s('Winning only 2–1, Barbados put the ball into their own net to force extra time.', .3),
      goal(170, 1560, 740, INK, 380) + ball(270, 1260, 40) + fig('keeper_ready', 340, 1120, 470, INK)),
    P(6.0, h('DEFEND<br>BOTH GOALS', 'h2') + s('Now a 3–2 for either team would send Grenada through.', .3) + m('Grenada tried to score at either end. Barbados defended both.', 2.2), nets),
    P(5.2, h('GOLDEN GOAL', 'h2') + s('Trevor Thorne scored in extra time. It counted double: 4–2.', .3) + m('What’s the strangest competition rule you know?', 1.8),
      fig('knee_slide', 180, 970, 700, INK)),
])

# =============================================================== Wed 16 15:00 · América
news('swap-america', '2026-12-16_1500_thisday-america.mp4', 'SUNDAY · 16 DECEMBER 2018', [
    P(3.4, h('2 GOALS.<br>TITLE NO. 13.'), fig('trophy_lift', 210, 900, 660, NI)),
    P(4.2, h('ESTADIO<br>AZTECA', 'h2') + s('Club América met Cruz Azul after a 0–0 first leg.', .3), far(NI) + fig('dribble', 90, 1080, 560, NI)),
    P(4.4, h('EDSON<br>ÁLVAREZ', 'h2') + s('He scored both goals in a 2–0 win.', .3),
      board(90, 960, 840, [('AMÉRICA', '2'), ('CRUZ AZUL', '0')], NI, size=70, rowh=130) + fig('header', 280, 1280, 440, NI)),
    P(4.2, h('13 TITLES', 'h2') + s('It gave América their 13th Mexican league title.', .3) + m('What’s the fiercest final your club has played?', 1.4),
      fig('celebrate', 270, 1060, 540, NI)),
])

# =============================================================== Wed 16 20:00 · Şükür
def clock(cx, cy, r):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{CREAM}" stroke-width="14"/><rect x="{cx-30}" y="{cy-r-58}" width="60" height="46" rx="8" fill="{CREAM}"/>'
            f'<path d="M{cx} {cy} V{cy-r+20} A{r-20} {r-20} 0 0 1 {cx+(r-20)*.86:.0f} {cy-(r-20)*.5:.0f} Z" fill="{GOLD}"/>' + txt(cx, cy + r*.55, '10.8', int(r*.5), CREAM))
stat('swap-sukur', '2026-12-16_2000_stat-sukur.mp4', [
    stat_hook('11', 'SECONDS TO SCORE<br>AT A WORLD CUP.', fig('striker_shot', 230, 1020, 540, CREAM)),
    P(3.8, h('HAKAN<br>ŞÜKÜR', 'h2') + s('Turkey v South Korea, 29 June 2002.', .2) + s('The ball was in after <span class="g">10.8 seconds</span>.', 1.2), clock(540, 1300, 250)),
    P(4.2, h('STILL THE<br>FASTEST', 'h2') + s('Turkey won the third-place match 3–2.', .3) + m('What’s the quickest goal you’ve seen live?', 1.4), fig('celebrate', 280, 1080, 520, CREAM)),
])

# =============================================================== Thu 17 15:00 · Hearts
struck = txt(540, 1380, '69', 380, NI) + f'<line x1="250" y1="1420" x2="830" y2="1100" stroke="{RED}" stroke-width="30" stroke-linecap="round"/>' + txt(540, 1520, 'UNBEATEN, ENDED', 54, NI, 6)
news('swap-hearts', '2026-12-17_1500_thisday-hearts.mp4', 'SUNDAY · 17 DECEMBER 2017', [
    P(3.4, h('69 UNBEATEN.<br>THEN CAME<br>TYNECASTLE.'), struck),
    P(4.2, h('16 YEARS OLD', 'h2') + s('Harry Cochrane scored first against Celtic.', .3), far(NI) + fig('striker_shot', 90, 1060, 560, NI)),
    P(4.4, h('HEARTS 4,<br>CELTIC 0', 'h2') + s('Kyle Lafferty added the second. Milinković scored 2.', .3),
      board(90, 960, 840, [('HEARTS', '4'), ('CELTIC', '0')], NI, size=70, rowh=130) + fig('celebrate', 330, 1320, 420, NI)),
    P(4.8, h('THE END OF<br>THE RUN', 'h2') + s('Celtic’s domestic unbeaten run went back to May 2016.', .3) + m('What’s the best streak-ending result you’ve seen?', 1.9),
      fig('fans', 90, 940, 900, NI)),
])

# =============================================================== Thu 17 20:00 · Neymar
coin = (f'<circle cx="540" cy="1320" r="240" fill="{GOLD}" stroke="{CREAM}" stroke-width="12"/><circle cx="540" cy="1320" r="190" fill="none" stroke="{GREEN}" stroke-width="10" stroke-dasharray="4 18" stroke-linecap="round"/>'
        + txt(540, 1420, '€', 290, GREEN))
stat('swap-neymar', '2026-12-17_2000_stat-neymar.mp4', [
    stat_hook('€222M', 'FOR ONE<br>PLAYER.', coin, 300),
    P(4.2, h('NEYMAR') + s('Barcelona to Paris Saint-Germain, August 2017.', .3), far(CREAM) + fig('dribble', 90, 1080, 560, CREAM)),
    P(4.6, h('STILL THE<br>RECORD', 'h2') + bar('Neymar, 2017', '€222m', 100, True, .2) + bar('Mbappé, next highest', '€180m', 81, False, .6) + m('Was any player ever worth that much?', 1.7),
      fig('celebrate', 330, 1180, 430, CREAM)),
])

# =============================================================== Fri 18 00:00 · Villarreal
pool('swap-villarreal', '2026-12-18_0000_origin-villarreal.mp4', 'ORIGIN STORY', 'cream', [
    P(3.4, h('WHY ARE THEY<br>THE YELLOW<br>SUBMARINE?'), shirt(60, 980, 560, GOLD) + record(790, 1280, 200)),
    P(5.0, big('1947', 300, 'gr') + s('Villarreal wanted new white shirts.', .3) + m('The shop in Valencia only had enough in yellow.', 1.7),
      shirt(40, 1120, 440, '#FBF7EE') + txt(540, 1380, '→', 130) + shirt(600, 1120, 440, GOLD)),
    P(5.6, big('1967', 300, 'gr') + s('As the club rose into Spain’s third tier, fans played the Beatles’ Yellow Submarine behind a goal.', .3), record(540, 1350, 260)),
    P(4.4, h('THE NAME<br>STUCK', 'h2') + s('The record player gave them their nickname.', .3) + m('Which club nickname has the best story?', 1.5),
      shirt(260, 1050, 560, GOLD) + ground(1580, INK)),
])

# =============================================================== Fri 18 15:00 · 2022 final
news('swap-final2022', '2026-12-18_1500_thisday-final2022.mp4', 'SUNDAY · 18 DECEMBER 2022', [
    P(3.4, h('3–3. THEN<br>PENALTIES.<br>WHAT A FINAL.'), board(90, 1040, 840, [('ARGENTINA', '3'), ('FRANCE', '3')], NI, size=70, rowh=130)),
    P(4.4, h('KYLIAN<br>MBAPPÉ', 'h2') + s('A hat-trick for France.', .3) + m('2 of his goals came 97 seconds apart.', 1.5), far(NI) + fig('striker_shot', 90, 1060, 560, NI)),
    P(4.2, h('ONLY THE<br>SECOND', 'h2') + s('The only other hat-trick in a men’s World Cup final: Geoff Hurst, 1966.', .3), fig('header', 100, 960, 660, NI)),
    P(4.0, h('4–2 ON<br>PENALTIES', 'h2') + s('In Lusail, the shootout went Argentina’s way.', .3), goal(140, 1560, 800, NI, 400) + fig('keeper_dive', 200, 1010, 680, NI)),
    P(4.2, h('WORLD<br>CHAMPIONS', 'h2') + s('Argentina lifted the trophy.', .3) + m('Is it the best World Cup final ever?', 1.3), fig('trophy_lift', 210, 1000, 640, NI)),
])

# =============================================================== Fri 18 20:00 · Haaland
balls36 = ''.join(ball(140 + (i % 9) * 100, 1160 + (i // 9) * 110, 40, INK, GOLD) for i in range(36))
stat('swap-haaland', '2026-12-18_2000_stat-haaland.mp4', [
    stat_hook('36', 'PREMIER LEAGUE<br>GOALS IN ONE<br>SEASON.', fig('striker_shot', 230, 1090, 500, CREAM)),
    P(3.8, h('ERLING<br>HAALAND', 'h2') + s('Manchester City, 2022–23.', .2) + s('His <span class="g">first season</span> in England.', 1.1), far(CREAM) + fig('striker_shot', 90, 1100, 540, CREAM)),
    P(4.4, h('STILL THE<br>MOST', 'h2') + s('Will anyone ever reach 40?', .3), balls36),
])

# =============================================================== Sat 19 00:00 · Then vs Now
def pair(label, then, now, pct_then, d=.2):
    return bar('1991', then, pct_then, False, d, INK) + bar('2023', now, 100, True, d + .5, INK)
pool('swap-womens', '2026-12-19_0000_thenvsnow-womens.mp4', 'THEN VS NOW', 'cream', [
    P(3.6, h('12 TEAMS THEN.<br>32 NOW.', 'h2') + s('The first Women’s World Cup v the 2023 one.'),
      row(12, 105, 1200, 79, 28, GREEN) + ''.join(row(8, 135, 1320 + k * 90, 116, 32, GOLD) for k in range(4))),
    P(4.0, h('MATCHES') + pair('', '26', '64', 41) + m('China 1991. Australia and New Zealand 2023.', 1.5), fig('dribble', 300, 1130, 480, INK)),
    P(4.0, h('GOALS') + pair('', '99', '164', 60), far(INK) + fig('striker_shot', 90, 1060, 540, INK)),
    P(4.0, h('FANS') + pair('', '510,000', '1.98M', 26), fig('fans', 90, 940, 900, INK)),
    P(5.2, h('GOALS PER<br>GAME', 'h2') + bar('1991', '3.81', 100, True, .2, INK) + bar('2023', '2.56', 67, False, .7, INK)
      + m('And 1991 matches lasted only 80 minutes.', 1.7) + m('Which Women’s World Cup moment stays with you?', 2.7),
      fig('celebrate', 330, 1200, 420, INK)),
])

# =============================================================== Sat 19 15:00 · La palomita
news('swap-palomita', '2026-12-19_1500_thisday-palomita.mp4', 'SUNDAY · 19 DECEMBER 1971', [
    P(3.4, h('ONE HEADER.<br>STILL<br>CELEBRATED.'), fig('header', 60, 950, 760, NI)),
    P(4.6, h('THE ROSARIO<br>DERBY', 'h2') + s('Rosario Central met great rivals Newell’s Old Boys in a semi-final.', .3) + m('It was played in Buenos Aires.', 1.8), fig('fans', 90, 960, 900, NI)),
    P(4.4, h('ALDO POY', 'h2') + s('Early in the second half, he threw himself forward and headed in. 1⁠–⁠0.', .3),
      goal(140, 1560, 800, NI, 380) + fig('header', 130, 1010, 660, NI)),
    P(4.4, h('LA PALOMITA', 'h2') + s('“The little dove”. Central went on to win their first professional league title.', .3), fig('trophy_lift', 210, 990, 660, NI)),
    P(4.4, h('EVERY<br>DECEMBER', 'h2') + s('Some fans still re-stage the goal.', .3) + m('Which goal does your club still celebrate?', 1.5), fig('celebrate', 270, 1070, 540, NI)),
])

# =============================================================== Sat 19 20:00 · Lewandowski
five = ''.join(ball(180 + i * 180, 1240, 66, INK, GOLD) for i in range(5))
stat('swap-lewandowski', '2026-12-19_2000_stat-lewandowski.mp4', [
    stat_hook('5', 'GOALS IN UNDER<br>9 MINUTES.<br>AS A SUB.', fig('celebrate', 270, 1110, 480, CREAM)),
    P(4.2, h('ROBERT<br>LEWANDOWSKI', 'h2') + s('On at half-time for Bayern, 22 September 2015.', .2) + s('5 goals in <span class="g">8 minutes 59 seconds</span>.', 1.3), five),
    P(4.6, h('BAYERN 5,<br>WOLFSBURG 1', 'h2') + s('Still the fastest 5 goals by one player in the Bundesliga.', .3) + m('What’s the best substitute display you’ve seen?', 1.7),
      far(CREAM) + fig('striker_shot', 90, 1100, 540, CREAM)),
])

# =============================================================== Sun 20 00:00 · Denmark 92
pool('swap-denmark', '2026-12-20_0000_dyk-denmark92.mp4', 'DID YOU KNOW?', 'cream', [
    P(3.4, h('THEY DIDN’T<br>QUALIFY. THEN<br>THEY WON IT.', 'h2'), fig('trophy_lift', 210, 880, 660, INK)),
    P(5.0, h('10 DAYS’<br>NOTICE', 'h2') + s('Denmark replaced Yugoslavia at Euro 92, after UN sanctions.', .3) + m('They had about 10 days to get ready.', 1.9), fig('manager_point', 190, 940, 720, INK)),
    P(5.0, h('THE GROUP', 'h2') + s('0–0 with England. A 1–0 defeat to Sweden.', .3) + s('Then they beat France 2–1.', 1.6), far(INK) + fig('striker_shot', 90, 1060, 560, INK)),
    P(5.2, h('PENALTIES', 'h2') + s('2–2 with the Netherlands in the semi-final.', .3) + m('Peter Schmeichel saved from Marco van Basten. Denmark won the shootout 5–4.', 1.6),
      goal(140, 1560, 800, INK, 400) + fig('keeper_dive', 200, 1010, 680, INK)),
    P(5.4, h('DENMARK 2,<br>GERMANY 0', 'h2') + s('John Jensen and Kim Vilfort scored. Champions of Europe.', .3) + m('What’s your favourite underdog story?', 1.7), fig('celebrate', 270, 1070, 540, INK)),
])

# =============================================================== Sun 20 15:00 · Vasco
def vp(rows, label): return board(90, 1000, 840, rows, NI, size=70, rowh=130) + txt(510, 1370, label, 50, NI, 6)
news('swap-vasco', '2026-12-20_1500_thisday-vasco.mp4', 'WEDNESDAY · 20 DECEMBER 2000', [
    P(3.4, h('3–0 DOWN.<br>THEY WON 4–3.'), vp([('PALMEIRAS', '3'), ('VASCO', '0')], 'HALF-TIME')),
    P(4.4, h('THE DECIDER', 'h2') + s('Copa Mercosur final, third match, away at Palmeiras.', .3), fig('fans', 90, 940, 900, NI)),
    P(4.6, h('THE FIGHT<br>BACK', 'h2') + s('Romário scored 2 penalties. Juninho Paulista made it 3–3.', .3), far(NI) + fig('striker_shot', 90, 1100, 560, NI)),
    P(4.2, h('10 MEN', 'h2') + s('Júnior Baiano was sent off late on.', .3), fig('referee_card', 240, 940, 640, NI).replace('#E5A93B', RED)),
    P(4.8, h('STOPPAGE<br>TIME', 'h2') + s('Romário completed his hat-trick. 4–3, and the cup was Vasco’s.', .3) + m('What’s the greatest comeback you’ve ever watched?', 1.9),
      fig('knee_slide', 180, 1000, 680, NI)),
])

# =============================================================== Sun 20 20:00 · Mourinho
stat('swap-mourinho', '2026-12-20_2000_stat-mourinho.mp4', [
    stat_hook('150', 'HOME LEAGUE<br>GAMES WITHOUT<br>DEFEAT.', fig('manager_point', 250, 1100, 500, CREAM), 400),
    P(4.6, h('JOSÉ<br>MOURINHO', 'h2') + bar('Porto', '38', 63, False, .2) + bar('Chelsea', '60', 100, True, .5) + bar('Inter', '38', 63, False, .8) + bar('Real Madrid', '14', 23, False, 1.1),
      ground(1580, CREAM) + fig('manager_point', 330, 1270, 340, CREAM)),
    P(4.8, h('WHO<br>ENDED IT?', 'h2') + s('Sporting Gijón won 1–0 at the Bernabéu.', .3) + m('2002 to 2011: 125 wins and 25 draws. A Guinness record.', 1.6),
      far(CREAM) + fig('striker_shot', 90, 1100, 540, CREAM)),
])

# =============================================================== Mon 21 00:00 · Streets: Zambia
def beach_scene(flowers=True):
    out = (f'<circle cx="540" cy="1230" r="190" fill="{CREAM}" opacity=".9"/><rect x="0" y="1230" width="1080" height="190" fill="{GREEN}"/>'
           f'<rect x="0" y="1420" width="1080" height="200" fill="#D9C49A"/>')
    out += ''.join(man(x, 1520, 250, DARK) for x in (190, 340, 740, 890))
    if flowers:
        for i, x in enumerate((440, 490, 540, 590, 640)):
            y = 1520 + (i % 2) * 34
            out += ''.join(f'<circle cx="{x+dx}" cy="{y+dy}" r="11" fill="#FFFFFF"/>' for dx, dy in ((0, -12), (12, 0), (0, 12), (-12, 0))) + f'<circle cx="{x}" cy="{y}" r="9" fill="{GOLD}"/>'
    return out
pool('swap-zambia', '2026-12-21_0000_streets-zambia.mp4', 'THE STREETS WON’T FORGET', 'ink', [
    P(4.4, h('THEY LOST A<br>TEAM HERE.<br>THEN THEY WON.', 'h2') + s('Libreville, Gabon.', 1.4), beach_scene(False)),
    P(7.0, years('1993') + st('A plane carrying Zambia’s national team crashes shortly after taking off from Libreville.', .3), f'<path d="M350 1380 A190 190 0 0 1 730 1380 Z" fill="{CREAM}" opacity=".35"/><rect x="0" y="1380" width="1080" height="200" fill="{GREEN}" opacity=".6"/>'),
    P(6.4, h('30 PEOPLE', 'h2') + st('All on board die, including 18 players.', .3) + m('Kalusha Bwalya, travelling separately, was not on it.', 2.4), ''.join(man(165 + (i % 6) * 150, 1220 + (i // 6) * 190, 170, CREAM, True) for i in range(18))),
    P(6.0, years('2012') + st('19 years later, Zambia reach the Africa Cup of Nations final in that same city.', .3), cup(540, 1560, 460, CREAM)),
    P(5.8, h('FLOWERS ON<br>THE BEACH', 'h2') + st('Days before the final, the squad lay flowers on a beach near the airport.', .3), beach_scene()),
    P(6.4, h('8–7 ON<br>PENALTIES', 'h2') + st('0–0 with Ivory Coast. Stoppila Sunzu scores the winning kick.', .3) + m('Bwalya, now president of Zambia’s football association, was there to see it.', 2.4),
      far(CREAM) + fig('striker_shot', 90, 1120, 520, CREAM)),
    P(5.0, f'<div class="s" style="font-size:96px">The streets<br>won’t forget.</div>' + m('Which win meant far more than a trophy?', 1.2), beach_scene()),
])

# Music: nothing on more than 2 posts, never twice in a row (17:30 reels included); Streets keeps Nostalgia.
MUSIC = {
    'swap-leicester': ('nostalgia', 24), 'swap-city': ('bringit', 48), 'swap-milla': ('feelsgood', 0),
    'swap-yashin': ('campfire', 0), 'swap-bosman': ('onfire', 9), 'swap-campnou': ('champions', 27),
    'swap-barbados': ('overdrive', 39), 'swap-america': ('traka', 24), 'swap-sukur': ('success', 9),
    'swap-hearts': ('reflections', 60), 'swap-neymar': ('beautiful', 30), 'swap-villarreal': ('feelsgood', 18),
    'swap-final2022': ('champions', 27), 'swap-haaland': ('traka', 24), 'swap-womens': ('campfire', 0),
    'swap-palomita': ('bringit', 48), 'swap-lewandowski': ('onfire', 9), 'swap-denmark': ('reflections', 60),
    'swap-vasco': ('overdrive', 39), 'swap-mourinho': ('wish', 18), 'swap-zambia': ('nostalgia', 24),
}
for r in REELS:
    name, start = MUSIC[r['slug']]
    r.update(track=name + '.mp4', start=start)
