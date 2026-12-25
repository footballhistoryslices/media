"""Writes the batch doc markdown for the Project. usage: SCRATCH=dir python3 mkbatchdoc.py <out dir with mp4s> <md file>"""
import re, sys, os, datetime as dt, subprocess, importlib.util
os.environ.setdefault('ANIM_DIR', os.environ.get('SCRATCH', '/tmp') + '/anim')
sys.path.insert(0, '.'); sys.path.insert(0, 'reel')
OUT = sys.argv[1]
ns = {}; exec(open('posts_jan04.py').read(), ns); P = ns['P']
sp = importlib.util.spec_from_file_location('slideshow', 'reel/slideshow.py'); sys.modules['slideshow'] = importlib.util.module_from_spec(sp); sp.loader.exec_module(sys.modules['slideshow'])
spec = importlib.util.spec_from_file_location('d', 'reels_jan04.py'); d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
R = {r['slug']: r for r in d.REELS}
txt = lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h.replace('<br>', ' '))).strip()
dur = lambda f: float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
L = ['''# Batch 4 Jan to 11 Jan

**Status: waiting for approval** (drafted Fri 25 Dec 2026 by the Friday batch run). 21 reels, Mon 4 Jan 15:00 to Mon 11 Jan 00:00 (Iași). Every approved reel goes to Facebook (reel) and Instagram (reel, also shared to the feed). Nothing is in Buffer yet. Canva was not used.

Review page (private artifact): REVIEWLINK

## Insights, 7 days to 24 Dec (posts at least 24 h old, small numbers)
- Followers: not available from Buffer for either channel. Rares to paste them from Meta.
- Facebook: 22 reels, median 236 impressions and 222 reach, 9 reactions, 0 comments, 0 shares. Image posts (mostly 3 to 7 Dec and 14 Dec): median 2 impressions, so reels reach about 100 times more.
- Instagram: 21 reels, 905 views, median 37 views, median average watch 2.8 s, 3 reactions, 1 share, 0 saves, 0 comments.
- Instagram by slot (median views): 00:00 = 75, 20:00 = 27, 15:00 = 18. Guess: the 00:00 slot is 17:00 in New York and carries the most sendable series. Facebook is flat across slots.
- Best on Facebook: "53 headed Premier League goals" (280 impressions), Aldo Poy (273), Zambia 2012 (268). Weakest: Vasco 4-3 (37, maybe a stale figure), Shilton (108).
- Best on Instagram: first Women's World Cup (108 views, the only share), Brazil at every World Cup (84), Zambia 2012 (83). Weakest: Athletico Paranaense (1), Vasco (5), the headers reel (8).
- Animation test (14 to 19 Dec, 3 v 3): animated reels had a median of 64 Instagram views and 4.1 s average watch against 28 and 2.3 s for still ones; Facebook 231 v 211 impressions. A hint only, so animation stays the default. Hook test (statement v question, 21 to 27 Dec): too early, reads on 28 Dec and 2 Jan. EXP-CLOSER (28 Dec to 4 Jan): no data yet.
- Not in Buffer: watch time, skip rate, non-follower share, recommendation status. Rares to paste them from the Professional Dashboard and Instagram Insights. The monthly recommendation-status check is due on the first run of January (Fri 1 Jan).

## Adjustments and experiment
1. The most sendable series sit in the 00:00 slot (best on Instagram); the 15:00 This Day reels get sharper hooks.
2. Shares are 0 on both channels, so the on-screen closer stays as the last panel of every reel.
3. Every reel stays animated.
4. **EXP-OPEN** on the 7 This Day reels: variant A (posts 1, 7, 13, 19) opens on a big year, variant B (posts 4, 10, 16) opens on the claim. Read Instagram average watch and views, Facebook reach and shares at 72 hours and 7 days against each channel's 4-week median. 4 v 3 is only a hint.
5. Gap to fill next week: no women's football post this week.

## Calls for Rares
- Post 13 (PSG 5-1 Marseille 1978) is the weakest-sourced This Day post. Reserve for 8 Jan: Exeter 0-0 Man Utd 2005.
- Post 15: the player is not named on purpose.
- Post 8 (Seedorf) has two sources only. Post 17 (Miura): check his status on 9 Jan. Post 19 (Macclesfield): check the FA Cup third-round results on Sat 9 Jan.
- Four of 7 This Day posts are FA Cup stories because the third round falls on 9 Jan.

## Schedule
| # | Goes out (Iași) | Series | Topic | Length | Music | Experiment |
| --- | --- | --- | --- | --- | --- | --- |''']
for p in P:
    i = dt.datetime.fromisoformat(p['due']); p['len'] = dur(f"{OUT}/{p['file']}")
    L.append(f"| {p['n']} | {i:%a %d %b %Y %H:%M} | {p['series']} | {p['topic']} | {p['len']:.1f} s | {p['track']} | {p['exp']} |")
L.append('\n## Posts\n')
for p in P:
    i = dt.datetime.fromisoformat(p['due']); r = R.get(p['slug'])
    if r:
        desc = f"{len(r['panels'])} panels in the {r['theme']} look ({r.get('tag') or 'This Day in History'}), moving pictograms. Opens on: {txt(r['panels'][0]['text'])}. Last panel on screen: \"{txt(r['panels'][-1]['text']) if p['slug'] != 'streets-greece' else txt(r['panels'][-2]['text'])}\". Ends with the FOLLOW US card."
    else:
        desc = "Quiz template (14 s): question, 4 options A to D, 3 s countdown with tick-tock and bell, answer C (Egypt) highlighted, answer card, then \"How did you do?\" and the FOLLOW US card."
    L.append(f"### {p['n']}. {p['series']}: {p['topic']}\n")
    L.append(f"- Goes out (exact dueAt): {p['due']} ({i:%a %d %b %Y %H:%M} Iași)\n- Length: {p['len']:.1f} s\n- Music: {p['track']}\n- Experiment tag: {p['exp'] or 'none'}\n- Instagram cover: {p['cover']} ms\n- File: {p['file']} (repo folder {p['file'][:7]}/)\n- Reel: {desc}\n- Status: waiting for approval\n")
    L.append("Caption:\n\n```\n" + p['caption'] + "\n```\n")
    L.append("Sources:\n" + "\n".join(f"- {t}: {u}" for t, u in p['sources']) + "\n")
    L.append("Notes: " + p['note'] + "\n")
open(sys.argv[2], 'w').write('\n'.join(L)); print(len('\n'.join(L)))
