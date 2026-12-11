"""Reel versions of the queued weekend image posts (Fri 11 20:00 - Sun 13 20:00 Dec 2026).
Same facts as the approved images and captions.
usage: python3 reel/slideshow.py reels_swap1.py [slug ...] [--stills]"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import reels_dec21 as b
from reels_dec21 import (P, h, s, m, news, stat, pool, stat_hook, fig, far, ground, goal, ball, board, bar,
                         CREAM, GOLD, GREEN, INK, RED, NI, SCRATCH, OUT_DIR, AUDIO_DIR, STILLS_DIR)
REELS = b.REELS
REELS.clear()

DARK = '#141414'

def dashed_cup(x, y, w, ink=GOLD):
    """Generic dashed trophy outline (not the real design), top left at x, y."""
    return (f'<svg x="{x}" y="{y}" width="{w}" height="{w*1.15:.0f}" viewBox="0 0 200 230" fill="none" stroke="{ink}" stroke-width="5" '
            'stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="10 12">'
            '<path d="M50 20 H150 V70 C150 112 128 134 100 134 C72 134 50 112 50 70 Z"/>'
            '<path d="M50 36 H22 C22 78 40 90 62 92 M150 36 H178 C178 78 160 90 138 92"/>'
            '<path d="M100 134 V174"/><path d="M62 214 H138 L124 174 H76 Z"/></svg>')

def light(x, y, k, lit=(True, True, False)):
    cols = [RED, GOLD, '#3E8E5A']
    out = (f'<rect x="{x}" y="{y}" width="{160*k:.0f}" height="{400*k:.0f}" rx="{30*k:.0f}" fill="{DARK}"/>'
           f'<rect x="{x+66*k:.0f}" y="{y+400*k:.0f}" width="{28*k:.0f}" height="{110*k:.0f}" fill="{DARK}"/>')
    for i, c in enumerate(cols):
        out += f'<circle cx="{x+80*k:.0f}" cy="{y+(78+122*i)*k:.0f}" r="{52*k:.0f}" fill="{c if lit[i] else "#2E3A35"}"/>'
    return out

def card(cx, y, w, col, rot):
    h_ = w * 1.4
    return (f'<rect x="{cx-w/2:.0f}" y="{y}" width="{w}" height="{h_:.0f}" rx="22" fill="{col}" stroke="{DARK}" stroke-width="8" '
            f'transform="rotate({rot} {cx} {y+h_/2:.0f})"/>')

def big(num, size=430):
    return f'<div class="big" style="font-size:{size}px">{num}</div>'

# ------------------------------------------------------------------ Fri 11 20:00
stat('swap-mbappe', '2026-12-11_2000_stat-mbappe.mp4', [
    stat_hook('22', 'MEN’S WORLD CUP<br>GOALS. NOBODY<br>HAS MORE.', fig('striker_shot', 270, 1130, 470, CREAM)),
    P(3.8, h('KYLIAN<br>MBAPPÉ', 'h2') + bar('Mbappé, France', '22', 100, True, .2) + bar('Messi, Argentina', '21', 95, False, .6),
      far(CREAM) + fig('striker_shot', 90, 1100, 540, CREAM)),
    P(4.2, h('4. 8. 10.') + s('4 goals in 2018, 8 in 2022 and 10 in 2026.', .3) + m('Where do you think his total will finish?', 1.7),
      fig('celebrate', 280, 1080, 520, CREAM)),
])

# ------------------------------------------------------------------ Sat 12 00:00
pool('swap-cupwinners', '2026-12-12_0000_gone-cupwinnerscup.mp4', 'GONE BUT NOT FORGOTTEN', 'ink', [
    P(3.4, h('EUROPE HAD A<br>CUP FOR CUP<br>WINNERS.') + s('Now it’s gone.', .9), dashed_cup(290, 1040, 500)),
    P(4.2, big('1961', 330) + s('Fiorentina win the first final of the <span class="g">Cup Winners’ Cup</span>, over 2 legs against Rangers.', .3),
      dashed_cup(350, 1120, 380)),
    P(4.2, big('4', 380) + s('Wins for Barcelona, the most.', .3) + m('No club ever won it 2 years running.', 1.5),
      ''.join(dashed_cup(70 + i * 245, 1260, 220) for i in range(4))),
    P(4.6, big('1999', 330) + s('Lazio beat Mallorca 2–1 at Villa Park in the last final.', .3),
      board(90, 1150, 840, [('LAZIO', '2'), ('MALLORCA', '1')], '#2A2A2A', size=70, rowh=130) + ground(1560, CREAM)),
    P(4.2, h('THEN UEFA<br>ENDED IT', 'h2') + s('The UEFA Cup was expanded.', .3) + m('Which Cup Winners’ Cup night do you remember?', 1.4),
      fig('fans', 90, 920, 900, CREAM)),
])

# ------------------------------------------------------------------ Sat 12 15:00
news('swap-enyimba', '2026-12-12_1500_thisday-enyimba.mp4', 'FRIDAY · 12 DECEMBER 2003', [
    P(3.4, h('THEY LOST.<br>THEY STILL<br>WON AFRICA.'), fig('celebrate', 240, 960, 600, NI)),
    P(4.2, h('2–0 UP', 'h2') + s('Enyimba of Aba won the first leg 2–0 at home.', .3) + m('Then they travelled to Ismaily, in Egypt.', 1.5),
      far(NI) + fig('striker_shot', 90, 1100, 560, NI)),
    P(4.4, h('PENALTY<br>TO ISMAILY', 'h2') + s('Awarded in the 27th minute. After a long protest, they scored it.', .3),
      goal(170, 1560, 740, NI, 380) + ball(270, 1250, 40) + fig('keeper_ready', 330, 1110, 480, NI)),
    P(4.4, h('ENYIMBA<br>HELD ON', 'h2') + s('The first Nigerian club to win the CAF Champions League.', .3),
      board(90, 1040, 840, [('ENYIMBA', '2'), ('ISMAILY', '1')], NI, size=70, rowh=130)
      + '<text x="510" y="1400" text-anchor="middle" fill="#1C1A16" font-family="Inter" font-weight="700" font-size="34" letter-spacing="6">ON AGGREGATE</text>'),
    P(4.2, h('AND AGAIN', 'h2') + s('A year later, Enyimba won it once more.', .3) + m('Which African club side should more people know about?', 1.4),
      fig('trophy_lift', 210, 1000, 660, NI)),
])

# ------------------------------------------------------------------ Sat 12 20:00
stat('swap-ceni', '2026-12-12_2000_stat-ceni.mp4', [
    stat_hook('131', 'GOALS. AND HE<br>WAS THE<br>GOALKEEPER.', fig('keeper_ready', 270, 1100, 500, CREAM), 400),
    P(4.0, h('ROGÉRIO<br>CENI', 'h2') + bar('Penalties', '69', 100, True, .2) + bar('Free-kick situations', '62', 90, False, .6) + m('All for São Paulo.', 1.4),
      goal(250, 1560, 580, CREAM, 210) + fig('striker_shot', 90, 1160, 460, CREAM)),
    P(4.2, big('129', 340) + s('Official matches only: the <span class="g">Guinness record</span> for a goalkeeper.', .3) + m('Who would you trust with a free kick?', 1.6),
      fig('celebrate', 300, 1170, 440, CREAM)),
])

# ------------------------------------------------------------------ Sun 13 00:00
pool('swap-cards', '2026-12-13_0000_dyk-cards.mp4', 'DID YOU KNOW?', 'cream', [
    P(3.4, h('FOOTBALL’S CARDS<br>BEGAN AT A<br>TRAFFIC LIGHT.', 'h2'), light(150, 900, 1.3) + fig('referee_card', 400, 940, 620)),
    P(5.2, h('LONDON,<br>1966', 'h2') + s('England v Argentina. Antonio Rattín was slow to leave after being sent off.', .3)
      + m('The Charlton brothers weren’t sure if they’d been cautioned.', 2.0), fig('referee_card', 270, 1120, 480)),
    P(4.6, h('KEN ASTON', 'h2') + s('Driving home from Wembley, the referee chief stopped at the lights.', .3) + m('And had an idea.', 2.2),
      light(380, 960, 1.25) + ground(1598, INK)),
    P(3.8, h('YELLOW: CAUTION.<br>RED: OFF.', 'h2'), card(330, 860, 300, GOLD, -8) + card(720, 940, 300, RED, 8)),
    P(5.4, big('1970', 300).replace('class="big"', 'class="big gr"') + s('Cards arrive at the World Cup.', .3)
      + s('1974: Chile’s Carlos Caszely gets the first World Cup red card.', 1.5) + m('Which card decision still annoys you?', 2.8),
      fig('referee_card', 330, 1220, 380).replace('#E5A93B', RED)),
])

# ------------------------------------------------------------------ Sun 13 15:00
news('swap-flamengo', '2026-12-13_1500_thisday-flamengo.mp4', 'SUNDAY · 13 DECEMBER 1981', [
    P(3.4, h('3–0 UP ON<br>THE CHAMPIONS<br>OF EUROPE.'), far(NI) + fig('striker_shot', 90, 1060, 600, NI)),
    P(4.4, h('TOKYO', 'h2') + s('Flamengo, champions of South America, met Liverpool, champions of Europe.', .3) + m('Before 62,000 people.', 1.7),
      fig('fans', 90, 940, 900, NI)),
    P(4.4, h('12’ · 34’ · 41’', 'h2') + s('Nunes scored twice and Adílio once.', .3) + m('All 3 goals in the first half.', 1.4),
      board(90, 980, 840, [('FLAMENGO', '3'), ('LIVERPOOL', '0')], NI, size=70, rowh=130) + fig('dribble', 330, 1330, 400, NI)),
    P(4.4, h('ZICO', 'h2') + s('Man of the match. Flamengo had their first world title.', .3) + m('Is this the greatest Flamengo side of all?', 1.6),
      fig('trophy_lift', 210, 1000, 660, NI)),
])

# ------------------------------------------------------------------ Sun 13 20:00
stat('swap-milan', '2026-12-13_2000_stat-milan.mp4', [
    stat_hook('58', 'LEAGUE GAMES<br>WITHOUT<br>DEFEAT.', fig('celebrate', 270, 1110, 480, CREAM)),
    P(4.4, h('AC MILAN', 'h2') + s('May 1991 to March 1993: 40 wins, 18 draws.', .2) + bar('Milan', '58', 100, True, .8) + bar('Juventus, next longest', '49', 84, False, 1.2),
      fig('dribble', 300, 1180, 440, CREAM)),
    P(4.2, h('PARMA<br>ENDED IT', 'h2') + s('1–0 in Milan, on 21 March 1993.', .3) + m('Could any club go 59 unbeaten today?', 1.4),
      far(CREAM) + fig('striker_shot', 90, 1060, 560, CREAM)),
])

# Music: 7 different tracks, none matching the 17:30 reel of the same day.
MUSIC = {
    'swap-mbappe': ('onfire', 9), 'swap-cupwinners': ('reflections', 60), 'swap-enyimba': ('bringit', 48),
    'swap-ceni': ('traka', 24), 'swap-cards': ('feelsgood', 0), 'swap-flamengo': ('champions', 27),
    'swap-milan': ('overdrive', 39),
}
for r in REELS:
    name, start = MUSIC[r['slug']]
    r.update(track=name + '.mp4', start=start)
