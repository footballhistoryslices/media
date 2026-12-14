"""EXP-animation: animated versions of three queued Stat of the Day reels (Tue 15, Wed 16, Sat 19 Dec, 20:00).
Same text, timing and audio as reels_swap2.py; only the pictograms move.
usage: SCRATCH=dir ANIM_DIR=dir/anim python3 reel/slideshow.py reels_anim1.py [slug ...] [--stills]"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import reels_swap2 as w
from reels_swap2 import P, h, s, m, stat, stat_hook, far, clock, five, bar, CREAM, SCRATCH, OUT_DIR, AUDIO_DIR, STILLS_DIR

def anim(name, x, y, size):
    """Same placement as reels_dec21.fig: the animation box matches the 600x600 pictogram box."""
    k = 1.2 if size >= 440 else 1.0
    n = round(size * k); feet = y + size * 560 / 600; cx = x + size / 2
    return f'<!--anim:{name}:{round(max(-40, min(1120 - n, cx - n / 2)))}:{round(feet - n * 560 / 600)}:{n}-->'

REELS = w.REELS
REELS.clear()
stat('anim-campnou', '2026-12-15_2000_stat-campnou-anim.mp4', [
    stat_hook('91,648', 'FANS AT A<br>WOMEN’S CLUB<br>MATCH.', anim('fans', 140, 1020, 800), 290),
    P(4.2, h('CAMP NOU') + s('22 April 2022. Barcelona beat Wolfsburg 5–1.', .3) + m('First leg of the Women’s Champions League semi-final.', 1.4),
      far(CREAM) + anim('striker_shot', 90, 1100, 540)),
    P(4.4, h('A RECORD<br>CROWD', 'h2') + s('Bigger ones are credited to the unofficial 1971 World Cup in Mexico.', .3) + m('What’s the biggest crowd you’ve been part of?', 1.6),
      anim('fans', 90, 940, 900)),
])
stat('anim-sukur', '2026-12-16_2000_stat-sukur-anim.mp4', [
    stat_hook('11', 'SECONDS TO SCORE<br>AT A WORLD CUP.', anim('striker_shot', 230, 1020, 540)),
    P(3.8, h('HAKAN<br><span style="line-height:1.3">ŞÜKÜR</span>', 'h2') + s('Turkey v South Korea, 29 June 2002.', .2) + s('The ball was in after <span class="g">10.8 seconds</span>.', 1.2), clock(540, 1300, 250)),
    P(4.2, h('STILL THE<br>FASTEST', 'h2') + s('Turkey won the third-place match 3–2.', .3) + m('What’s the quickest goal you’ve seen live?', 1.4), anim('celebrate', 280, 1080, 520)),
])
stat('anim-lewandowski', '2026-12-19_2000_stat-lewandowski-anim.mp4', [
    stat_hook('5', 'GOALS IN UNDER<br>9 MINUTES.<br>AS A SUB.', anim('celebrate', 270, 1110, 480)),
    P(4.2, h('ROBERT<br>LEWANDOWSKI', 'h2') + s('On at half-time for Bayern, 22 September 2015.', .2) + s('5 goals in <span class="g">8 minutes 59 seconds</span>.', 1.3), five),
    P(4.6, h('BAYERN 5,<br>WOLFSBURG 1', 'h2') + s('Still the fastest 5 goals by one player in the Bundesliga.', .3) + m('What’s the best substitute display you’ve seen?', 1.7),
      far(CREAM) + anim('striker_shot', 90, 1100, 540)),
])
# keep the comma of the big number clear of the line under it
for k, v in REELS[0]['panels'][0].items():
    if isinstance(v, str) and 'class="big"' in v:
        REELS[0]['panels'][0][k] = v.replace('font-size:290px', 'font-size:290px;margin-bottom:34px')
for r in REELS:
    old = pathlib.Path(__file__).resolve().parent.parent / '2026-12' / r['file'].replace('-anim', '')
    r.update(audio_from=str(old), track=None)
