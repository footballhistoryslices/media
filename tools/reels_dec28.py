"""Batch 28 Dec 2026 - 3 Jan 2027: 20 slideshow reels (the 21st post is the quiz reel, reel/quiz_dec31.html).
usage: python3 reel/slideshow.py reels_dec28.py [slug ...] [--stills]
Helpers come from reels_dec21.py (fig, far, man, tally, mystery, ...)."""
import os
from slideshow import fig as _fig, ground, goal, ball, cup, board, bar, CREAM, GOLD, GREEN, INK, RED
from reels_dec21 import (far, man, P, h, s, m, tally, stadium, mystery, clue, years, st, two_cups,
                         stat_hook, NI)

SCRATCH = os.environ.get('SCRATCH', '/tmp')
os.environ.setdefault('ANIM_DIR', SCRATCH + '/anim')   # frames made by reel/anim.py (cream) and reel/anim.py --ink (dark, folders *_ink)
ANIMATED = {'celebrate', 'striker_shot', 'header', 'knee_slide', 'fans', 'trophy_lift', 'dribble', 'manager_point', 'keeper_save', 'keeper_dive'}

def fig(name, x, y, size, ink=INK, k=None):
    """Moving pictogram (same placement as reels_dec21.fig: players big and close). The loop restarts with each panel."""
    k = k or (1.2 if size >= 440 else 1.0)
    n = round(size * k); feet = y + size * 560 / 600; cx = x + size / 2
    nm = 'keeper_save' if name == 'keeper_dive' else name
    nm += '_ink' if ink in (INK, NI) else ''
    return f'<!--anim:{nm}:{round(max(-40, min(1120 - n, cx - n / 2)))}:{round(feet - n * 560 / 600)}:{n}-->'

OUT_DIR, AUDIO_DIR, STILLS_DIR = SCRATCH + '/out', SCRATCH + '/audio', SCRATCH + '/stills'
REELS = []

def news(slug, file, date, panels):
    REELS.append(dict(slug=slug, file=file, theme='news', date=date, panels=panels))
def stat(slug, file, panels):
    REELS.append(dict(slug=slug, file=file, theme='green', tag='STAT OF THE DAY', panels=panels))
def pool(slug, file, tag, theme, panels):
    REELS.append(dict(slug=slug, file=file, theme=theme, tag=tag, panels=panels))

def lights(y, ink, ghost=False):
    """Floodlight pylons and a low stand: a plain old ground. y = ground line."""
    o = ' stroke-dasharray="12 18" opacity=".45"' if ghost else ''
    out = ''
    for x in (190, 890):
        out += (f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y-520}" stroke="{ink}" stroke-width="12"{o}/>'
                f'<rect x="{x-70}" y="{y-600}" width="140" height="84" rx="8" fill="{GOLD if not ghost else "none"}" stroke="{ink}" stroke-width="8"{o}/>')
    out += f'<rect x="330" y="{y-170}" width="420" height="170" fill="none" stroke="{ink}" stroke-width="9"{o}/>'
    out += ''.join(f'<line x1="{x}" y1="{y-170}" x2="{x}" y2="{y}" stroke="{ink}" stroke-width="4" opacity=".5"/>' for x in range(400, 750, 70))
    return out + ground(y, ink)

# ====================================================================== THIS DAY IN HISTORY
news('td-newcastle', '2026-12-28_1500_thisday-newcastle.mp4', 'SATURDAY · 28 DECEMBER 1996', [
    P(3.4, h('SPURS LOST 7–1<br>AT NEWCASTLE') + s('Alan Shearer scored the first.'),
      board(90, 980, 840, [('NEWCASTLE', '7'), ('TOTTENHAM', '1')], NI, size=70, rowh=130) + fig('celebrate', 305, 1370, 470, NI)),
    P(4.0, h('2–0 IN<br>22 MINUTES', 'h2') + s('Shearer scored in the 20th. Ferdinand made it 2–0 in the 22nd.', .3),
      far(NI) + fig('striker_shot', 60, 950, 640, NI)),
    P(4.2, h('4–0 BY THE<br>61ST MINUTE', 'h2') + s('Ferdinand scored again in the 59th. Robert Lee made it four.', .3),
      fig('header', 40, 900, 700, NI)),
    P(4.6, h('THEN THREE<br>MORE', 'h2') + s('Philippe Albert, Shearer and Lee scored late on.', .3) + m('Spurs got one back in the 89th minute.', 1.5),
      fig('knee_slide', 180, 910, 700, NI)),
    P(3.8, h('7–1', 'h') + s('36,308 were at St James’ Park.', .3),
      fig('fans', 90, 880, 900, NI)),
])

news('td-spurs', '2026-12-29_1500_thisday-spurs-reading.mp4', 'SATURDAY · 29 DECEMBER 2007', [
    P(3.4, h('10 GOALS.<br>7 CAME IN<br>20 MINUTES.'),
      board(90, 980, 840, [('TOTTENHAM', '6'), ('READING', '4')], NI, size=70, rowh=130) + fig('striker_shot', 305, 1370, 470, NI)),
    P(4.4, h('SPURS<br>TRAILED', 'h2') + s('Reading went 3–2 up in the 69th minute, and 4–3 up in the 74th.', .3),
      fig('dribble', 160, 900, 720, NI)),
    P(4.4, h('DIMITAR<br>BERBATOV', 'h2') + s('He scored 4, the last in the 83rd minute.', .3),
      far(NI) + fig('striker_shot', 60, 900, 690, NI)),
    P(4.6, h('THE FINISH', 'h2') + s('Malbranque, Defoe and Berbatov scored between the 76th and 83rd minutes.', .3) + m('36,178 saw Spurs win 6–4.', 1.6),
      fig('celebrate', 220, 950, 640, NI)),
])

news('td-rangers', '2026-12-30_1500_thisday-rangers-hibs.mp4', 'SATURDAY · 30 DECEMBER 1995', [
    P(3.4, h('7–0 AT IBROX.<br>ONE MAN<br>SCORED 4.'),
      board(90, 1000, 840, [('RANGERS', '7'), ('HIBERNIAN', '0')], NI, size=70, rowh=130) + fig('celebrate', 305, 1390, 450, NI)),
    P(4.2, h('GORDON<br>DURIE', 'h2') + s('He scored in the 40th, 52nd, 77th and 85th minutes.', .3),
      far(NI) + fig('striker_shot', 60, 900, 690, NI)),
    P(4.4, h('GASCOIGNE AND<br>SALENKO', 'h2') + s('Paul Gascoigne scored in the 76th minute. Oleg Salenko got the seventh in the 82nd.', .3),
      fig('dribble', 180, 960, 700, NI)),
    P(4.2, h('44,692', 'h') + s('That was the crowd at Ibrox.', .3) + m('Rangers finished the season champions, on 87 points.', 1.5),
      fig('trophy_lift', 230, 1000, 620, NI)),
])

news('td-jensen', '2026-12-31_1500_thisday-jensen.mp4', 'SATURDAY · 31 DECEMBER 1994', [
    P(3.4, h('GAME 98.<br>HIS ONLY<br>ARSENAL GOAL.'),
      far(NI) + fig('striker_shot', 60, 960, 660, NI)),
    P(4.4, h('ARSENAL 1<br>QPR 3', 'h2') + s('John Jensen scored in the second half, at Highbury.', .3) + m('Gallen, Allen and Impey scored for QPR.', 1.5),
      board(90, 1130, 840, [('ARSENAL', '1'), ('QPR', '3')], NI, size=70, rowh=120) + fig('knee_slide', 330, 1450, 420, NI)),
    P(4.0, h('THE DANE', 'h2') + s('The midfielder had won Euro 1992 with Denmark.', .3),
      fig('dribble', 180, 900, 720, NI)),
    P(4.2, h('1 GOAL,<br>132 GAMES', 'h2') + s('That was his whole Arsenal record, in all competitions.', .3),
      fig('fans', 90, 900, 900, NI)),
])

news('td-giroud', '2027-01-01_1500_thisday-giroud.mp4', 'SUNDAY · 1 JANUARY 2017', [
    P(3.4, h('THE SCORPION<br>KICK') + s('New Year’s Day at the Emirates.'),
      far(NI) + fig('striker_shot', 50, 940, 660, NI)),
    P(4.8, h('ARSENAL 2<br>PALACE 0', 'h2') + s('Olivier Giroud met Sánchez’s delivery with a scorpion kick in the 17th minute.', .3) + m('It went in off the underside of the bar.', 1.8),
      far(NI) + fig('knee_slide', 100, 990, 640, NI)),
    P(4.0, h('THEN<br>IWOBI', 'h2') + s('Alex Iwobi headed the second after 56 minutes.', .3) + m('59,975 were there.', 1.4),
      fig('header', 40, 960, 700, NI)),
    P(4.4, h('PUSKÁS<br>AWARD', 'h2') + s('FIFA named it goal of the year on 23 October 2017.', .3),
      fig('trophy_lift', 230, 1000, 620, NI)),
])

news('td-celtic', '2027-01-02_1500_thisday-celtic.mp4', 'TUESDAY · 2 JANUARY 2001', [
    P(3.4, h('4 GOALS IN<br>THE SECOND<br>HALF'),
      board(90, 1000, 840, [('CELTIC', '6'), ('KILMARNOCK', '0')], NI, size=70, rowh=130) + fig('celebrate', 305, 1390, 450, NI)),
    P(4.2, h('SUTTON<br>FIRST', 'h2') + s('Chris Sutton scored in the 31st and 61st minutes.', .3),
      far(NI) + fig('header', 40, 900, 700, NI)),
    P(4.4, h('HENRIK<br>LARSSON', 'h2') + s('He scored in the 53rd, 69th, 72nd and 86th minutes.', .3),
      far(NI) + fig('striker_shot', 60, 900, 690, NI)),
    P(4.0, h('59,380', 'h') + s('That was the crowd at Celtic Park.', .3) + m('Celtic won 6–0.', 1.4),
      fig('fans', 90, 920, 900, NI)),
])

news('td-threesix', '2027-01-03_1500_thisday-threesix.mp4', 'WEDNESDAY · 3 JANUARY 1973', [
    P(3.4, h('THE THREE<br>V THE SIX') + s('A Wembley match to celebrate joining the Common Market.'),
      fig('manager_point', 140, 1000, 640, NI)),
    P(4.6, h('THE THREE', 'h2') + s('Britain, Ireland and Denmark had just joined the Common Market.', .3) + m('Alf Ramsey managed them. Helmut Schön managed the Six.', 1.6),
      fig('fans', 90, 960, 900, NI)),
    P(4.6, h('CHARLTON<br>CAPTAIN', 'h2') + s('Bobby Charlton led The Three out, in his first Wembley game for almost 3 years.', .3) + m('Netzer captained the Six.', 1.7),
      fig('dribble', 200, 1010, 680, NI)),
    P(4.6, h('2–0', 'h') + s('Jensen scored early in the second half, from a Charlton cross.', .3) + m('Stein made it 2–0 on 70. 36,500 watched.', 1.6),
      fig('celebrate', 270, 1080, 540, NI)),
])

# ====================================================================== STAT OF THE DAY (closer test: send-line v question)
stat('stat-muller', '2026-12-28_2000_stat-muller.mp4', [
    stat_hook('365', 'BUNDESLIGA GOALS.<br>NOBODY HAS<br>MORE.', fig('striker_shot', 110, 1090, 540, CREAM)),
    P(3.6, h('GERD MÜLLER') + s('He scored them for Bayern Munich.', .2) + s('<span class="g">In 427 games.</span>', 1.0),
      far(CREAM) + fig('striker_shot', 60, 900, 690, CREAM)),
    P(3.6, h('STILL THE<br>RECORD', 'h2') + bar('Gerd Müller', '365', 100, True, .2) + bar('Robert Lewandowski', '312', 85, False, .6),
      fig('celebrate', 300, 1160, 460, CREAM)),
])

stat('stat-mane', '2026-12-29_2000_stat-mane.mp4', [
    stat_hook('2:56', 'THE FASTEST<br>HAT-TRICK IN<br>PREMIER LEAGUE<br>HISTORY.', fig('striker_shot', 110, 1150, 500, CREAM), nsz=380),
    P(3.8, h('SADIO MANÉ') + s('Southampton 6, Aston Villa 1. Saturday 16 May 2015.', .2) + s('<span class="g">3 goals</span> in 2 minutes 56 seconds.', 1.2),
      far(CREAM) + fig('striker_shot', 60, 1000, 640, CREAM)),
    P(3.6, h('BEATING A<br>LEGEND', 'h2') + bar('Mané, 2015', '2:56', 64, True, .2) + bar('Robbie Fowler, 1994', '4:33', 100, False, .6),
      fig('celebrate', 300, 1160, 460, CREAM)),
])

def tbl(rows, y):
    return tally(rows, y)

stat('stat-realmadrid', '2026-12-30_2000_stat-realmadrid.mp4', [
    stat_hook('5', 'EUROPEAN CUPS<br>IN A ROW. THE<br>FIRST 5 EVER.', cup(540, 1600, 380, CREAM)),
    P(3.6, h('REAL MADRID') + s('The first 5 European Cups, from 1956 to 1960.', .2) + s('<span class="g">Nobody has matched it.</span>', 1.2),
      fig('trophy_lift', 190, 1000, 660, CREAM)),
    P(5.0, h('THE 5 FINALS', 'h2'),
      tally([('REAL MADRID', '4–3', 'REIMS'), ('REAL MADRID', '2–0', 'FIORENTINA'), ('REAL MADRID', '3–2', 'MILAN'), ('REAL MADRID', '2–0', 'REIMS'), ('REAL MADRID', '7–3', 'FRANKFURT')], 640)
      + fig('celebrate', 330, 1210, 400, CREAM)),
    P(3.8, h('SINCE THEN', 'h2') + s('Ajax and Bayern each won 3 in a row.', .3) + s('Real Madrid did it again, from 2016 to 2018.', 1.2),
      fig('trophy_lift', 230, 1030, 600, CREAM)),
])

stat('stat-messi', '2026-12-31_2000_stat-messi91.mp4', [
    stat_hook('91', 'GOALS IN ONE<br>CALENDAR YEAR.<br>STILL THE RECORD.', fig('striker_shot', 110, 1090, 540, CREAM)),
    P(3.8, h('LIONEL MESSI') + s('In 2012: 79 for Barcelona and 12 for Argentina.', .2) + s('<span class="g">A Guinness World Record.</span>', 1.2),
      far(CREAM) + fig('striker_shot', 60, 1000, 640, CREAM)),
    P(3.6, h('THE OLD<br>RECORD', 'h2') + bar('Messi, 2012', '91', 100, True, .2) + bar('Gerd Müller, 1972', '85', 93, False, .6),
      fig('celebrate', 300, 1160, 460, CREAM)),
])

def three_cups():
    out = ''
    for cx, nm in ((210, 'REAL MADRID'), (540, 'BARCELONA'), (870, 'ATHLETIC')):
        out += cup(cx, 1500, 260, CREAM) + f'<text x="{cx}" y="1562" fill="{CREAM}" font-family="Anton" font-size="40" letter-spacing="1" text-anchor="middle">{nm}</text>'
    return out

stat('stat-athletic', '2027-01-01_2000_stat-athletic.mp4', [
    stat_hook('3', 'CLUBS HAVE NEVER<br>BEEN RELEGATED<br>FROM LALIGA.', fig('manager_point', 190, 1090, 520, CREAM)),
    P(3.6, h('SINCE 1929', 'h') + s('That is the year the league began.', .2) + s('<span class="g">Real Madrid. Barcelona. Athletic Club.</span>', 1.2),
      fig('fans', 90, 1000, 900, CREAM)),
    P(3.6, h('EVERY SEASON.<br>NEVER DOWN.', 'h2') + s('Only those three have played them all.', .3), three_cups()),
])

stat('stat-lyon', '2027-01-02_2000_stat-lyon.mp4', [
    stat_hook('8', 'WOMEN’S CHAMPIONS<br>LEAGUE TITLES.<br>NO CLUB HAS MORE.', cup(540, 1600, 380, CREAM)),
    P(3.8, h('OL LYONNES') + s('2011, 2012, 2016 to 2020, and 2022.', .2) + s('<span class="g">Eight titles.</span>', 1.2),
      fig('trophy_lift', 190, 1000, 660, CREAM)),
    P(3.8, h('LYON AND<br>BARCELONA', 'h2') + bar('Lyon', '8', 100, True, .2) + bar('Barcelona', '4', 50, False, .6) + m('Barcelona beat Lyon 4–0 in the 2026 final, in Oslo.', 1.5),
      fig('celebrate', 300, 1250, 400, CREAM)),
])

stat('stat-triple', '2027-01-03_2000_stat-triple.mp4', [
    stat_hook('3', 'MEN HAVE WON THE<br>WORLD CUP AS BOTH<br>PLAYER AND COACH.', fig('trophy_lift', 270, 1180, 480, CREAM)),
    P(3.6, h('ZAGALLO.<br>BECKENBAUER.<br>DESCHAMPS.', 'h2') + s('Three men in the whole history of the World Cup.', .4),
      fig('manager_point', 140, 1080, 600, CREAM)),
    P(4.6, h('PLAYER,<br>THEN COACH', 'h2') + s('<span class="g">Zagallo</span> · 1958, 1962 · 1970', .2) + s('<span class="g">Beckenbauer</span> · 1974 · 1990', 1.0) + s('<span class="g">Deschamps</span> · 1998 · 2018', 1.8),
      fig('celebrate', 300, 1200, 440, CREAM)),
])

# ====================================================================== DID YOU KNOW
pool('dyk-sub', '2026-12-29_0000_dyk-firstsub.mp4', 'DID YOU KNOW?', 'cream', [
    P(3.4, h('THE WORLD CUP’S<br>FIRST SUBSTITUTE<br>CAME IN 1970') + s('Substitutes were allowed at a World Cup for the first time.'),
      fig('manager_point', 140, 1050, 600, INK)),
    P(4.2, h('USSR 0,<br>MEXICO 0', 'h2') + s('The opening match, at the Azteca in Mexico City, on Sunday 31 May 1970.', .3),
      board(90, 1100, 840, [('USSR', '0'), ('MEXICO', '0')], INK, size=70, rowh=120) + fig('dribble', 310, 1440, 400, INK)),
    P(4.4, h('AT<br>HALF-TIME', 'h2') + s('Gavriil Kachalin sent on Anatoliy Puzach for Viktor Serebryanikov.', .3),
      fig('manager_point', 140, 960, 700, INK)),
    P(4.0, h('2 SUBS<br>PER TEAM', 'h2') + s('That was the new rule in 1970.', .3) + m('Nobody had done it at a World Cup before.', 1.4),
      fig('celebrate', 270, 1040, 560, INK)),
])

# ====================================================================== GUESS WHO
pool('guess-platini', '2026-12-30_0000_guess-who.mp4', 'GUESS WHO?', 'cream', [
    P(3.6, h('WHO AM I?') + '<div class="s" style="font-size:62px"><b class="gr">Clue 1:</b> I was born in Jœuf. I played for Nancy, Saint-Étienne and Juventus.</div>' + m('No googling.'), mystery()),
    P(3.6, clue(2, 'At one European Championship, I scored 9 goals in 5 matches. It is still the record.'), mystery()),
    P(3.4, clue(3, 'I was the first man to win the Ballon d’Or 3 years in a row.'), mystery()),
    P(1.8, h('GOT IT?') + s('Say the name before it appears.'), mystery()),
    P(4.6, h('MICHEL<br>PLATINI') + s('He captained France to the Euro 1984 title.', .3) + m('Ballon d’Or 1983, 1984, 1985 · later UEFA president', 1.3),
      fig('trophy_lift', 230, 1030, 620, INK)),
])

# ====================================================================== ORIGIN STORY
pool('origin-yellow', '2027-01-01_0000_origin-brazilyellow.mp4', 'ORIGIN STORY', 'cream', [
    P(3.4, h('BRAZIL USED<br>TO PLAY<br>IN WHITE.'), fig('dribble', 190, 1000, 700, INK)),
    P(4.4, h('1950', 'h') + s('Brazil lost the decisive match to Uruguay, at the Maracanã.', .3) + m('Many fans came to see white as unlucky.', 1.5),
      fig('fans', 90, 1000, 900, INK)),
    P(4.4, h('1953', 'h') + s('The newspaper Correio da Manhã ran a contest with the federation.', .3) + m('The new kit had to use the 4 colours of the flag.', 1.5),
      fig('manager_point', 150, 1020, 640, INK)),
    P(4.6, h('A TEENAGER<br>WON', 'h2') + s('Aldyr Garcia Schlee, an illustrator from Rio Grande do Sul.', .3) + m('Yellow shirt, green trim, blue shorts, white socks.', 1.6),
      fig('celebrate', 270, 1070, 540, INK)),
    P(4.4, h('1954<br>AND 1958', 'h2') + s('The yellow shirt first appeared in 1954.', .3) + s('In 1958, Brazil won their first World Cup.', 1.3),
      fig('trophy_lift', 230, 1020, 620, INK)),
])

# ====================================================================== STRANGE BUT TRUE
def wall(ink):
    out = ''.join(man(cx, 1500, 300, ink) for cx in (190, 300, 410, 520))
    out += man(790, 1500, 300, ink, ghost=True)
    out += f'<path d="M750 1300 L640 1300" stroke="{ink}" stroke-width="6" fill="none" stroke-dasharray="6 14" stroke-linecap="round"/>'
    return out + ground(1500, ink) + ball(930, 1550, 36, ink)

pool('sbt-zaire', '2027-01-02_0000_sbt-zaire.mp4', 'STRANGE BUT TRUE', 'cream', [
    P(3.4, h('HE RAN OUT<br>OF THE WALL.') + s('A free kick at the 1974 World Cup.'), wall(INK)),
    P(4.2, h('22 JUNE<br>1974', 'h2') + s('Zaire v Brazil, in Gelsenkirchen.', .3) + m('Zaire were the first team from sub-Saharan Africa at a World Cup.', 1.4),
      fig('fans', 90, 1000, 900, INK)),
    P(4.4, h('BRAZIL<br>2–0 UP', 'h2') + s('Late in the game, they had a free kick. Rivellino was to take it.', .3), wall(INK)),
    P(4.6, h('MWEPU<br>ILUNGA', 'h2') + s('Zaire’s defender ran out and kicked the ball away. He was shown a yellow card.', .3) + m('Brazil won 3–0.', 1.7),
      fig('striker_shot', 60, 1000, 660, INK)),
])

# ====================================================================== GONE BUT NOT FORGOTTEN
pool('gone-ayresome', '2027-01-03_0000_gone-ayresome.mp4', 'GONE BUT NOT FORGOTTEN', 'cream', [
    P(3.4, h('AYRESOME PARK<br>IS GONE') + s('Middlesbrough’s home from 1903 to 1995.'), lights(1600, INK)),
    P(4.6, h('1966', 'h') + s('It hosted World Cup matches.', .3) + m('North Korea 1, Italy 0 on 19 July. Pak Doo-ik scored, and Italy went out.', 1.4),
      fig('knee_slide', 160, 1030, 700, INK)),
    P(4.2, h('53,802', 'h') + s('The record crowd: Middlesbrough v Newcastle, 27 December 1949.', .3),
      fig('fans', 90, 1000, 900, INK)),
    P(4.4, h('30 APRIL<br>1995', 'h2') + s('The last competitive match: Middlesbrough 2, Luton Town 1.', .3), lights(1600, INK, ghost=True)),
    P(4.4, h('NOW:<br>HOUSES', 'h2') + s('A housing estate stands on the site. The club moved to the Riverside.', .3),
      ground(1600, INK) + ''.join(f'<path d="M{x} 1600 V1480 L{x+60} 1420 L{x+120} 1480 V1600 Z" fill="none" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>' for x in (150, 330, 510, 690, 870)[:4])),
])

# ====================================================================== THE STREETS WON'T FORGET
def st2(text, delay=.5): return f'<div class="s r" data-d="{delay}" style="font-size:64px">{text}</div>'
G = lambda name, x, y, sz: fig(name, x, y, sz, CREAM)
REELS.append(dict(slug='streets-liverpool', file='2027-01-04_0000_streets-istanbul.mp4', theme='ink', tag='THE STREETS WON’T FORGET', panels=[
    P(4.8, h('ISTANBUL<br>2005') + '<div class="s" style="font-size:68px">Liverpool were 3–0 down at half-time in the Champions League final.</div>', G('fans', 90, 990, 900)),
    P(5.2, years('MINUTE 1') + st2('Atatürk Olympic Stadium. AC Milan against Liverpool.', .3) + m('Paolo Maldini scored inside the first minute.', 2.2), G('striker_shot', 50, 960, 700)),
    P(6.0, years('0–3') + st2('Hernán Crespo scored twice before the break.', .3) + m('Liverpool’s fans kept singing “You’ll Never Walk Alone”.', 2.4), G('fans', 90, 990, 900)),
    P(5.4, years('54 · 56') + st2('Steven Gerrard scored. Then Vladimír Šmicer scored. 3–2.', .3), G('header', 30, 980, 700)),
    P(6.0, years('3–3') + st2('Gerrard was fouled. Xabi Alonso’s penalty was saved, and he scored the rebound.', .3) + m('Three goals in about six minutes.', 2.8), G('knee_slide', 160, 980, 740)),
    P(5.6, years('EXTRA TIME') + st2('Jerzy Dudek made a double save from Andriy Shevchenko, late on.', .3), cup(540, 1600, 0) if False else G('keeper_dive', 180, 960, 720) + goal(120, 1600, 840, CREAM, 360)),
    P(6.0, years('PENALTIES') + st2('Dudek saved from Pirlo, then from Shevchenko. Liverpool won 3–2.', .3) + m('Liverpool were champions of Europe.', 2.6), G('trophy_lift', 190, 1000, 700)),
    P(3.4, f'<div class="s" style="font-size:110px;margin-top:240px">The streets<br>won’t forget.</div>', G('fans', 90, 920, 900)),
]))

# ---------------------------------------------------------------- the closing question or send line goes on screen too
_ns = {}; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'posts_dec28.py')).read(), _ns)
CLOSER = {p['slug']: p['caption'].split('\n\n')[2] for p in _ns['P']}
for r in REELS:
    q = CLOSER[r['slug']]
    send = q.startswith('Send')
    ink = {'news': NI, 'cream': INK}.get(r['theme'], CREAM)
    col = GREEN if r['theme'] in ('news', 'cream') else GOLD
    pose = ('manager_point', 150, 1010, 640) if send else (('fans', 90, 1000, 900) if r['theme'] in ('news', 'cream') else ('celebrate', 270, 1040, 560))
    panel = P(3.0, f'<div class="{"h" if len(q) <= 40 else "h2"}" style="color:{col}">{q.upper()}</div>', fig(*pose[:4], ink), top=(520 if r['theme'] == 'news' else 380))
    if r['slug'] == 'streets-liverpool':
        r['panels'].insert(len(r['panels']) - 1, panel)       # the streets line stays last
    else:
        r['panels'].append(panel)

# ---------------------------------------------------------------- music: (track in AUDIO_DIR, start second)
MUSIC = {
    'td-newcastle': ('champions', 27), 'stat-muller': ('success', 9), 'dyk-sub': ('feelsgood', 0),
    'td-spurs': ('campfire', 0), 'stat-mane': ('bringit', 48), 'guess-platini': ('beautiful', 30),
    'td-rangers': ('reflections', 60), 'stat-realmadrid': ('traka', 24),
    'td-jensen': ('wish', 18), 'stat-messi': ('overdrive', 39), 'origin-yellow': ('onfire', 9),
    'td-giroud': ('igotyou', 42), 'stat-athletic': ('traka', 24), 'sbt-zaire': ('overdrive', 39),
    'td-celtic': ('champions', 27), 'stat-lyon': ('bringit', 48), 'gone-ayresome': ('reflections', 60),
    'td-threesix': ('campfire', 0), 'stat-triple': ('success', 9), 'streets-liverpool': ('nostalgia', 24),
}
for r in REELS:
    name, start = MUSIC[r['slug']]
    r.update(track=name + '.mp4', start=start)
