"""Batch 4 Jan 2027 15:00 - 11 Jan 2027 00:00: 20 slideshow reels (the 21st post is the quiz reel, reel/quiz_jan07.html).
usage: SCRATCH=dir python3 reel/slideshow.py reels_jan04.py [slug ...] [--stills]
Helpers come from reels_dec21.py. EXP-OPEN: This Day reels 1, 7, 13, 19 open on a big year (A), reels 4, 10, 16 open on the claim (B)."""
import os
from slideshow import fig as _fig, ground, goal, ball, cup, board, bar, CREAM, GOLD, GREEN, INK, RED
from reels_dec21 import (far, man, P, h, s, m, tally, mystery, clue, years, st, stat_hook, NI, dots)

SCRATCH = os.environ.get('SCRATCH', '/tmp')
os.environ.setdefault('ANIM_DIR', SCRATCH + '/anim')
OUT_DIR, AUDIO_DIR, STILLS_DIR = SCRATCH + '/out', SCRATCH + '/audio', SCRATCH + '/stills'
REELS = []

def fig(name, x, y, size, ink=INK, k=None):
    """Moving pictogram (same placement as reels_dec28.fig). The loop restarts with each panel."""
    k = k or (1.2 if size >= 440 else 1.0)
    n = round(size * k); feet = y + size * 560 / 600; cx = x + size / 2
    nm = 'keeper_save' if name == 'keeper_dive' else name
    nm += '_ink' if ink in (INK, NI) else ''
    return f'<!--anim:{nm}:{round(max(-40, min(1120 - n, cx - n / 2)))}:{round(feet - n * 560 / 600)}:{n}-->'

def news(slug, file, date, panels): REELS.append(dict(slug=slug, file=file, theme='news', date=date, panels=panels))
def stat(slug, file, panels): REELS.append(dict(slug=slug, file=file, theme='green', tag='STAT OF THE DAY', panels=panels))
def pool(slug, file, tag, theme, panels): REELS.append(dict(slug=slug, file=file, theme=theme, tag=tag, panels=panels))

def yr(year, hook, art, dur=3.4):
    """EXP-OPEN variant A: the first panel opens on a big year."""
    return P(dur, f'<div class="big" style="font-size:290px">{year}</div>' + h(hook, 'h2'), art, top=470)

def lights(y, ink, ghost=False):
    o = ' stroke-dasharray="12 18" opacity=".45"' if ghost else ''
    out = ''
    for x in (190, 890):
        out += (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y-520}" stroke="{ink}" stroke-width="12"{o}/>'
                f'<rect x="{x-70}" y="{y-600}" width="140" height="84" rx="8" fill="{GOLD if not ghost else "none"}" stroke="{ink}" stroke-width="8"{o}/>')
    return out + ground(y, ink)

# ====================================================================== THIS DAY IN HISTORY
news('td-shrewsbury', '2027-01-04_1500_thisday-shrewsbury.mp4', 'SATURDAY · 4 JANUARY 2003', [
    yr('2003', 'SHREWSBURY<br>BEAT EVERTON', fig('celebrate', 270, 1130, 460, NI)),
    P(4.0, h('FA CUP<br>THIRD ROUND', 'h2') + s('Shrewsbury were in the bottom division of the Football League.', .3) + m('Everton were in the Premier League.', 1.5),
      fig('fans', 90, 1000, 900, NI)),
    P(4.0, h('NIGEL<br>JEMSON', 'h2') + s('He scored a free kick just before half-time.', .3),
      far(NI) + fig('striker_shot', 60, 900, 690, NI)),
    P(4.0, h('EVERTON<br>LEVELLED', 'h2') + s('Niclas Alexandersson equalised in the second half.', .3),
      fig('header', 40, 900, 700, NI)),
    P(4.0, h('2–1', 'h') + s('Jemson scored again late on, and Shrewsbury won.', .3),
      board(90, 980, 840, [('SHREWSBURY', '2'), ('EVERTON', '1')], NI, size=70, rowh=130) + fig('celebrate', 305, 1370, 470, NI)),
])

news('td-moore', '2027-01-05_1500_thisday-moore.mp4', 'WEDNESDAY · 5 JANUARY 1966', [
    P(3.4, h('BOBBY MOORE’S<br>FIRST ENGLAND<br>GOAL') + s('Goodison Park, 1966.'),
      fig('header', 40, 990, 700, NI)),
    P(4.0, h('ENGLAND 1,<br>POLAND 1', 'h2') + s('A friendly. Moore headed in late on.', .3),
      board(90, 980, 840, [('ENGLAND', '1'), ('POLAND', '1')], NI, size=70, rowh=130) + fig('header', 305, 1370, 470, NI)),
    P(4.4, h('JUST 2<br>ENGLAND GOALS', 'h2') + s('He played 108 times for England and scored twice.', .3) + m('The other was against Norway, that June.', 1.5),
      fig('dribble', 200, 1010, 680, NI)),
    P(4.2, h('THEN CAME<br>JULY', 'h2') + s('Eight of that night’s team went on to win the World Cup.', .3),
      fig('trophy_lift', 230, 1000, 620, NI)),
])

news('td-sunday', '2027-01-06_1500_thisday-sunday.mp4', 'SUNDAY · 6 JANUARY 1974', [
    yr('1974', 'FA CUP FOOTBALL<br>ON A SUNDAY', fig('fans', 120, 1080, 780, NI)),
    P(4.4, h('THE LIGHTS<br>WENT OUT', 'h2') + s('An energy crisis meant a 3-day working week, and floodlights were banned.', .3),
      lights(1600, NI, ghost=True) + fig('manager_point', 150, 1060, 600, NI)),
    P(5.0, h('4 CUP TIES', 'h2'),
      tally([('BOLTON', '3–2', 'STOKE'), ('BRADFORD CITY', '4–2', 'ALVECHURCH'), ('CAMBRIDGE', '2–2', 'OLDHAM'), ('FOREST', '4–3', 'BRISTOL ROVERS')], 700)
      + fig('celebrate', 330, 1230, 400, NI)),
    P(4.6, h('PAY FOR THE<br>PROGRAMME', 'h2') + s('Charging admission on a Sunday was illegal, so clubs sold programmes at the ticket price.', .3) + m('Bolton drew nearly 40,000.', 1.6),
      fig('fans', 90, 1060, 900, NI)),
])

news('td-sutton', '2027-01-07_1500_thisday-sutton.mp4', 'SATURDAY · 7 JANUARY 1989', [
    P(3.4, h('FIFTH TIER<br>BEAT FIRST<br>DIVISION') + s('Sutton United v Coventry City.'),
      far(NI) + fig('striker_shot', 50, 960, 660, NI)),
    P(4.0, h('SUTTON<br>UNITED', 'h2') + s('A Conference club, in the fifth tier of English football.', .3),
      fig('fans', 90, 1000, 900, NI)),
    P(4.0, h('COVENTRY<br>CITY', 'h2') + s('A First Division side, and FA Cup winners in 1987.', .3),
      fig('trophy_lift', 230, 1000, 620, NI)),
    P(4.2, h('2–1', 'h') + s('The third-round tie at Gander Green Lane finished 2–1 to Sutton.', .3) + m('One of the biggest FA Cup shocks.', 1.6),
      board(90, 1110, 840, [('SUTTON', '2'), ('COVENTRY', '1')], NI, size=70, rowh=120) + fig('celebrate', 330, 1440, 400, NI)),
])

news('td-psg', '2027-01-08_1500_thisday-psg.mp4', 'SUNDAY · 8 JANUARY 1978', [
    yr('1978', 'PSG 5,<br>MARSEILLE 1', fig('celebrate', 270, 1130, 460, NI)),
    P(4.0, h('LE<br>CLASSIQUE', 'h2') + s('At the Parc des Princes, on Sunday 8 January 1978.', .3),
      fig('fans', 90, 1000, 900, NI)),
    P(4.2, h('M’PELÉ<br>SCORED 2', 'h2') + s('François M’Pelé scored twice. Brisson and Dahleb scored too.', .3),
      far(NI) + fig('striker_shot', 60, 960, 690, NI)),
    P(4.2, h('PLUS AN<br>OWN GOAL', 'h2') + s('Marseille’s Trésor put one into his own net.', .3),
      fig('knee_slide', 180, 940, 700, NI)),
    P(4.4, h('5–1', 'h') + s('PSG say captain Mustapha Dahleb gave the match ball to president Daniel Hechter.', .3),
      fig('celebrate', 270, 1130, 540, NI)),
])

news('td-milan', '2027-01-09_1500_thisday-milan.mp4', 'SUNDAY · 9 JANUARY 2011', [
    P(3.4, h('4–4 AT<br>SAN SIRO') + s('Milan came from behind 3 times.'),
      board(90, 1040, 840, [('MILAN', '4'), ('UDINESE', '4')], NI, size=70, rowh=130) + fig('striker_shot', 305, 1420, 440, NI)),
    P(4.2, h('UDINESE<br>LED', 'h2') + s('They went 3–1 up, and later 4–3 up.', .3) + m('Antonio Di Natale scored twice for them.', 1.5),
      fig('dribble', 180, 1000, 700, NI)),
    P(4.2, h('PATO', 'h') + s('Alexandre Pato scored twice for Milan, one in the 82nd minute.', .3),
      far(NI) + fig('striker_shot', 60, 960, 690, NI)),
    P(4.6, h('IBRAHIMOVIĆ<br>EQUALISED', 'h2') + s('Zlatan scored in injury time, from a Cassano pass.', .3) + m('Milan went on to win the Scudetto.', 1.5),
      fig('knee_slide', 180, 1000, 700, NI)),
])

news('td-macclesfield', '2027-01-10_1500_thisday-macclesfield.mp4', 'SATURDAY · 10 JANUARY 2026', [
    yr('2026', 'SIXTH TIER BEAT<br>THE HOLDERS', fig('celebrate', 270, 1130, 460, NI)),
    P(4.4, h('MACCLESFIELD', 'h2') + s('They play in the National League North, 117 places below Crystal Palace.', .3) + m('Palace had won the FA Cup the May before.', 1.6),
      fig('fans', 90, 1060, 900, NI)),
    P(4.0, h('PAUL<br>DAWSON', 'h2') + s('He headed Macclesfield in front before half-time.', .3),
      fig('header', 40, 960, 700, NI)),
    P(4.6, h('2–1', 'h') + s('Isaac Buckley-Ricketts made it 2–0. Pino got one back late on.', .3),
      board(90, 1040, 840, [('MACCLESFIELD', '2'), ('PALACE', '1')], NI, size=62, rowh=120) + fig('celebrate', 330, 1380, 420, NI)),
])

# ====================================================================== STAT OF THE DAY
stat('stat-makaay', '2027-01-04_2000_stat-makaay.mp4', [
    stat_hook('10.12', 'SECONDS. THE FASTEST<br>CHAMPIONS LEAGUE<br>GOAL EVER.', fig('striker_shot', 110, 1150, 500, CREAM), nsz=330),
    P(3.8, h('ROY MAKAAY') + s('Bayern Munich 2, Real Madrid 1. Wednesday 7 March 2007.', .2) + s('<span class="g">A round of 16 tie in Munich.</span>', 1.2),
      far(CREAM) + fig('striker_shot', 60, 1000, 640, CREAM)),
    P(3.8, h('STILL THE<br>RECORD', 'h2') + bar('Makaay, 2007', '10.12 s', 92, True, .2) + bar('Jonas, 2011', '10.96 s', 100, False, .6),
      fig('celebrate', 300, 1160, 460, CREAM)),
])

stat('stat-giggs', '2027-01-05_2000_stat-giggs.mp4', [
    stat_hook('162', 'PREMIER LEAGUE<br>ASSISTS. NOBODY<br>HAS MORE.', fig('dribble', 140, 1130, 520, CREAM)),
    P(3.6, h('RYAN GIGGS') + s('He set up 162 goals in the Premier League.', .2) + s('<span class="g">The next best is 43 behind.</span>', 1.2),
      fig('celebrate', 220, 1000, 640, CREAM)),
    P(4.2, h('THE TOP 3', 'h2') + bar('Giggs', '162', 100, True, .2) + bar('De Bruyne', '119', 73, False, .6) + bar('Fàbregas', '111', 69, False, 1.0),
      fig('dribble', 340, 1330, 380, CREAM)),
])

def three_clubs():
    out = ''
    for cx, nm in ((210, 'AJAX'), (540, 'REAL MADRID'), (870, 'AC MILAN')):
        out += cup(cx, 1500, 260, CREAM) + f'<text x="{cx}" y="1562" fill="{CREAM}" font-family="Anton" font-size="40" letter-spacing="1" text-anchor="middle">{nm}</text>'
    return out

stat('stat-seedorf', '2027-01-06_2000_stat-seedorf.mp4', [
    stat_hook('3', 'CLUBS. ONE MAN<br>WON THE EUROPEAN<br>CUP WITH EACH.', fig('trophy_lift', 270, 1180, 480, CREAM)),
    P(3.8, h('CLARENCE<br>SEEDORF', 'h2') + s('Ajax in 1995. Real Madrid in 1998.', .2) + s('<span class="g">AC Milan in 2003 and 2007.</span>', 1.2),
      fig('trophy_lift', 190, 1030, 660, CREAM)),
    P(3.8, h('NOBODY<br>ELSE', 'h2') + s('UEFA called it an unprecedented achievement.', .3), three_clubs()),
])

stat('stat-leverkusen', '2027-01-07_2000_stat-leverkusen.mp4', [
    stat_hook('34', 'BUNDESLIGA GAMES.<br>NO DEFEATS.<br>A FIRST.', fig('celebrate', 270, 1160, 500, CREAM)),
    P(3.8, h('BAYER<br>LEVERKUSEN', 'h2') + s('2023–24, under Xabi Alonso.', .2) + s('<span class="g">28 wins and 6 draws.</span>', 1.2),
      fig('manager_point', 140, 1030, 640, CREAM)),
    P(4.0, h('FIRST<br>EVER', 'h2') + s('No Bundesliga side had gone through a season unbeaten before.', .3) + m('It was also their first German title.', 1.6),
      fig('trophy_lift', 230, 1050, 600, CREAM)),
])

stat('stat-dowman', '2027-01-08_2000_stat-dowman.mp4', [
    stat_hook('16', 'YEARS AND 73 DAYS.<br>THE YOUNGEST<br>PREMIER LEAGUE<br>SCORER EVER.', fig('striker_shot', 110, 1180, 480, CREAM), nsz=380),
    P(3.8, h('MAX DOWMAN') + s('Arsenal 2, Everton 0, on Saturday 14 March 2026.', .2) + s('<span class="g">He scored in injury time.</span>', 1.2),
      far(CREAM) + fig('striker_shot', 60, 1000, 640, CREAM)),
    P(4.0, h('197 DAYS<br>YOUNGER', 'h2') + bar('Dowman, 2026', '16y 73d', 97, True, .2) + bar('Vaughan, 2005', '16y 270d', 100, False, .6) + m('He beat the old record by 197 days.', 1.4),
      fig('celebrate', 330, 1330, 400, CREAM)),
])

stat('stat-miura', '2027-01-09_2000_stat-miura.mp4', [
    stat_hook('59', 'AND STILL PLAYING<br>PROFESSIONAL<br>FOOTBALL.', fig('dribble', 140, 1130, 520, CREAM)),
    P(3.8, h('KAZUYOSHI<br>MIURA', 'h2') + s('On Saturday 7 November 2026 he came on for Fukushima United.', .2) + s('<span class="g">In Japan’s third tier.</span>', 1.2),
      fig('dribble', 200, 1040, 640, CREAM)),
    P(4.2, h('OLDEST<br>APPEARANCE', 'h2') + s('Reuters called it the oldest in that division.', .3) + m('He also scored in the Emperor’s Cup in July.', 1.5),
      fig('celebrate', 270, 1080, 540, CREAM)),
])

stat('stat-etoo', '2027-01-10_2000_stat-etoo.mp4', [
    stat_hook('18', 'AFRICA CUP OF<br>NATIONS GOALS.<br>THE RECORD.', fig('striker_shot', 110, 1130, 540, CREAM)),
    P(3.8, h('SAMUEL ETO’O') + s('29 games and 6 tournaments, from 2000 to 2010.', .2) + s('<span class="g">He scored in every one.</span>', 1.2),
      far(CREAM) + fig('striker_shot', 60, 1000, 640, CREAM)),
    P(4.2, h('THE TOP 3', 'h2') + bar('Samuel Eto’o', '18', 100, True, .2) + bar('Laurent Pokou', '14', 78, False, .6) + bar('Rashidi Yekini', '13', 72, False, 1.0),
      fig('celebrate', 340, 1330, 380, CREAM)),
])

# ====================================================================== THEN VS NOW
def lab(x, t): return f'<text x="{x}" y="1620" font-family="Anton" font-size="52" fill="{INK}" text-anchor="middle">{t}</text>'
pool('tvn-premierleague', '2027-01-05_0000_thenvsnow-premierleague.mp4', 'THEN VS NOW', 'cream', [
    P(3.4, h('22 CLUBS THEN.<br>20 NOW.') + s('The first Premier League season v 2025–26.'),
      dots(22, 130, 1060, 4, 28, 84, CREAM) + dots(20, 600, 1060, 4, 28, 84, GOLD) + lab(258, '1992–93') + lab(730, '2025–26')),
    P(4.0, h('MATCHES') + bar('1992–93', '462', 100, False, .2, INK) + bar('2025–26', '380', 82, True, .7, INK),
      fig('dribble', 280, 1060, 560, INK)),
    P(4.2, h('GOALS PER<br>GAME', 'h2') + bar('1992–93', '2.65', 96, False, .2, INK) + bar('2025–26', '2.75', 100, True, .7, INK) + m('About the same: the gap is 0.10.', 1.6),
      far(INK) + fig('striker_shot', 90, 1100, 520, INK)),
    P(4.6, h('THE CHAMPIONS', 'h2') + s('Then: Manchester United, 84 points in 42 games.', .3) + s('Now: Arsenal, 85 points in 38 games.', 1.2),
      fig('trophy_lift', 240, 1030, 600, INK)),
])

# ====================================================================== DID YOU KNOW
pool('dyk-blanc', '2027-01-06_0000_dyk-goldengoal.mp4', 'DID YOU KNOW?', 'cream', [
    P(3.4, h('THE FIRST<br>WORLD CUP<br>GOLDEN GOAL') + s('Laurent Blanc, 1998.'),
      fig('striker_shot', 60, 1050, 660, INK)),
    P(4.2, h('FRANCE 1,<br>PARAGUAY 0', 'h2') + s('The round of 16, in Lens, on Sunday 28 June 1998.', .3),
      board(90, 1100, 840, [('FRANCE', '1'), ('PARAGUAY', '0')], INK, size=70, rowh=120) + fig('header', 310, 1440, 400, INK)),
    P(4.6, h('114TH<br>MINUTE', 'h2') + s('Blanc scored in extra time.', .3) + m('Under the golden goal rule, the first goal ended the match.', 1.4),
      fig('knee_slide', 180, 980, 700, INK)),
    P(4.2, h('FRANCE WENT<br>ON TO WIN', 'h2') + s('They beat Brazil 3–0 in the final.', .3),
      fig('trophy_lift', 230, 1020, 620, INK)),
])

# ====================================================================== GUESS WHO
pool('guess-ronaldo', '2027-01-08_0000_guess-who.mp4', 'GUESS WHO?', 'cream', [
    P(3.8, h('WHO AM I?') + '<div class="s" style="font-size:62px"><b class="gr">Clue 1:</b> I was in a World Cup-winning squad at 17, and I did not play a minute.</div>' + m('No googling.'), mystery()),
    P(3.6, clue(2, 'I won the Ballon d’Or with two different clubs, in 1997 and in 2002.'), mystery()),
    P(3.4, clue(3, 'At the 2002 World Cup, I scored 8 goals, including both in the final.'), mystery()),
    P(1.8, h('GOT IT?') + s('Say the name before it appears.'), mystery()),
    P(4.6, h('RONALDO<br>NAZÁRIO') + s('Brazil’s striker, a World Cup winner in 1994 and 2002.', .3) + m('34 league goals in 37 games for Barcelona, in 1996–97.', 1.3),
      fig('trophy_lift', 230, 1030, 620, INK)),
])

# ====================================================================== STRANGE BUT TRUE
pool('sbt-poll', '2027-01-09_0000_sbt-threeyellows.mp4', 'STRANGE BUT TRUE', 'cream', [
    P(3.4, h('3 YELLOW<br>CARDS. 1 PLAYER.') + s('One match at the 2006 World Cup.'),
      fig('referee_card', 190, 1000, 700, INK)),
    P(4.2, h('CROATIA 2,<br>AUSTRALIA 2', 'h2') + s('Stuttgart, Thursday 22 June 2006. The referee was Graham Poll.', .3),
      fig('fans', 90, 1060, 900, INK)),
    P(4.6, h('2 YELLOWS<br>MEANS RED', 'h2') + s('A defender was booked just after the hour, and again in the 90th minute.', .3) + m('He stayed on the pitch.', 1.6),
      fig('referee_card', 190, 1020, 680, INK)),
    P(4.8, h('THE THIRD', 'h2') + s('Only after a third yellow did the red card come, in stoppage time.', .3) + m('FIFA said it was a mistake. Nobody on the officiating team spotted it.', 1.6),
      fig('referee_card', 200, 1090, 620, INK)),
])

# ====================================================================== ORIGIN STORY
pool('origin-bvb', '2027-01-10_0000_origin-borussia.mp4', 'ORIGIN STORY', 'cream', [
    P(3.4, h('WHY IS IT<br>CALLED<br>BORUSSIA?'), fig('manager_point', 140, 1030, 660, INK)),
    P(4.6, h('1909', 'h') + s('18 young men from a church youth group started a club in a Dortmund pub, says the club.', .3) + m('A chaplain who disliked their football was kept out of the meeting.', 1.6),
      fig('fans', 90, 1080, 900, INK)),
    P(4.6, h('THE<br>BREWERY', 'h2') + s('The pub had pictures of the local Borussia brewery on its walls. The name stuck.', .3) + m('Borussia is Latin for Prussia.', 1.6),
      fig('celebrate', 270, 1100, 540, INK)),
    P(4.4, h('BLUE AND<br>WHITE FIRST', 'h2') + s('Black and yellow came around 1913.', .3) + m('The 09 in Borussia 09 is the year they began.', 1.4),
      fig('trophy_lift', 230, 1050, 600, INK)),
])

# ====================================================================== THE STREETS WON'T FORGET
G = lambda name, x, y, sz: fig(name, x, y, sz, CREAM)
REELS.append(dict(slug='streets-greece', file='2027-01-11_0000_streets-greece2004.mp4', theme='ink', tag='THE STREETS WON’T FORGET', panels=[
    P(4.8, h('GREECE<br>2004') + '<div class="s" style="font-size:68px">UEFA calls them the 150–1 outsiders. This is how they won Euro 2004.</div>', G('fans', 90, 1020, 900)),
    P(5.4, years('THE OPENER') + st('Porto, 12 June. The hosts, Portugal, against Greece.', .3) + m('Karagounis scored early. Basinas added a penalty. Greece won 2–1.', 2.2), G('striker_shot', 50, 1000, 700)),
    P(5.6, years('GROUP') + st('A 1–1 draw with Spain, then a 2–1 loss to Russia.', .3) + m('Greece went through on goals scored.', 2.4), G('keeper_ready', 160, 1010, 700)),
    P(5.6, years('FRANCE') + st('The holders, in the quarter-final. Angelos Charisteas headed the only goal in the 65th minute.', .3), G('header', 30, 1020, 700)),
    P(6.0, years('SILVER GOAL') + st('The semi-final against the Czech Republic was 0–0 after 90 minutes.', .3) + m('Traianos Dellas headed in from a corner, at the end of the first period of extra time.', 2.4), G('knee_slide', 160, 1010, 740)),
    P(6.4, years('THE FINAL') + st('Lisbon, Sunday 4 July. Portugal again.', .3) + m('Charisteas headed in a Basinas corner in the 57th minute. Greece 1, Portugal 0.', 2.2), G('celebrate', 190, 1030, 700)),
    P(6.0, h('150–1 TO<br>CHAMPIONS', 'h2') + st('Otto Rehhagel, nicknamed “King Otto”, led them.', .3) + m('“The Greeks made football history today. It’s a sensation.”', 2.4), G('trophy_lift', 190, 1060, 660)),
    P(3.4, f'<div class="s" style="font-size:110px;margin-top:240px">The streets<br>won’t forget.</div>', G('fans', 90, 920, 900)),
]))

# ---------------------------------------------------------------- the closing question or send line goes on screen too
_ns = {}; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'posts_jan04.py')).read(), _ns)
CLOSER = {p['slug']: p['caption'].split('\n\n')[2] for p in _ns['P']}
for r in REELS:
    q = CLOSER[r['slug']]
    send = q.startswith('Send')
    ink = {'news': NI, 'cream': INK}.get(r['theme'], CREAM)
    col = GREEN if r['theme'] in ('news', 'cream') else GOLD
    pose = ('manager_point', 150, 1010, 640) if send else (('fans', 90, 1000, 900) if r['theme'] in ('news', 'cream') else ('celebrate', 270, 1040, 560))
    panel = P(3.0, f'<div class="{"h" if len(q) <= 40 else "h2"}" style="color:{col}">{q.upper()}</div>', fig(*pose[:4], ink), top=(520 if r['theme'] == 'news' else 380))
    if r['slug'] == 'streets-greece':
        r['panels'].insert(len(r['panels']) - 1, panel)       # the streets line stays last
    else:
        r['panels'].append(panel)

# ---------------------------------------------------------------- music: (track in AUDIO_DIR, start second). No track more than twice, never twice in a row.
MUSIC = {
    'td-shrewsbury': ('champions', 27), 'stat-makaay': ('success', 9), 'tvn-premierleague': ('igotyou', 42),
    'td-moore': ('feelsgood', 18), 'stat-giggs': ('overdrive', 39), 'dyk-blanc': ('campfire', 0),
    'td-sunday': ('reflections', 60), 'stat-seedorf': ('bringit', 48),
    'td-sutton': ('traka', 24), 'stat-leverkusen': ('wish', 18), 'guess-ronaldo': ('beautiful', 30),
    'td-psg': ('champions', 27), 'stat-dowman': ('success', 9), 'sbt-poll': ('onfire', 9),
    'td-milan': ('feelsgood', 18), 'stat-miura': ('traka', 24), 'origin-bvb': ('campfire', 0),
    'td-macclesfield': ('igotyou', 42), 'stat-etoo': ('overdrive', 39), 'streets-greece': ('nostalgia', 24),
}
for r in REELS:
    name, start = MUSIC[r['slug']]
    r.update(track=name + '.mp4', start=start)
