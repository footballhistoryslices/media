"""Writes the batch doc markdown for the Project. usage: SCRATCH=dir python3 mkbatchdoc.py <out dir with mp4s> <md file>"""
import re, sys, os, datetime as dt, subprocess, importlib.util
os.environ.setdefault('ANIM_DIR', os.environ.get('SCRATCH', '/tmp') + '/anim')
sys.path.insert(0, '.'); sys.path.insert(0, 'reel')
OUT = sys.argv[1]
ns = {}; exec(open('posts_dec28.py').read(), ns); P = ns['P']
sp = importlib.util.spec_from_file_location('slideshow', 'reel/slideshow.py'); sys.modules['slideshow'] = importlib.util.module_from_spec(sp); sp.loader.exec_module(sys.modules['slideshow'])
spec = importlib.util.spec_from_file_location('d', 'reels_dec28.py'); d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
R = {r['slug']: r for r in d.REELS}
txt = lambda h: re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h.replace('<br>', ' '))).strip()
dur = lambda f: float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
L = ['''# Batch 28 Dec to 4 Jan

**Status: waiting for approval** (drafted Fri 18 Dec 2026 by the Friday batch run, revised the same day after Rares's feedback). 21 reels, Mon 28 Dec 15:00 to Mon 4 Jan 00:00 (Iași). Every approved reel goes to Facebook (reel) and Instagram (reel, also shared to the feed). Nothing is in Buffer yet.

Review page (private artifact): https://claude.ai/artifact/WjswKaE8zdiR19r2cQozQx

## Insights, 7 days to 17 Dec (posts at least 24 h old, small numbers)
- Followers: not available from Buffer for either channel. Rares to paste them from Meta.
- Facebook: 21 reels, 4,068 impressions, median reach 207 per reel, 8 reactions, 0 comments, 0 shares. 2 image posts had 7 impressions in total.
- Instagram: 17 reels, 868 views, median 46 views and 37 reach, median average watch 4.2 s, 5 reactions, 0 comments, 0 shares, 0 saves.
- Facebook reels reach about 5 times more people than the same reels on Instagram.
- Best on Facebook: "22 goals in 22 World Cup matches" (266 impressions). Best on Instagram: "5,000-1. They did it anyway" (136 views, 7.8 s average watch).
- Weakest: two Facebook reels with 3 impressions each (possibly stale figures); "9 goals at the Etihad" on Instagram (6 views).
- Hook test (statement v question, 21 to 27 Dec) has no result yet. Animated-stat test (15, 16, 19 Dec): 72-hour read Tue 22 Dec, 7-day read Sat 26 Dec. From this batch every reel is animated, so there is no still control after that.
- Not in Buffer: watch time, skip rate, non-follower share, recommendation status. Rares to paste them from the Professional Dashboard and Instagram Insights.

## Feedback from Rares (18 Dec) and what changed
1. Use the animations: every reel now uses the moving pictograms from `03 Animations` (frames made with `tools/reel/anim.py`, dark-ink variant for the light themes). The Guess Who? silhouette stays still because of its question-mark head.
2. A question in the caption alone has very low impact: the closing question or "send this to..." line is now on screen as the last panel (3 s, big text), and the caption repeats it. Rule going forward: the call to respond goes in the video.

## Adjustments and experiment
1. Frame 1 leads with a big number or claim.
2. Shares are 0 on both channels, so several closers are "send this to..." lines.
3. **EXP-CLOSER**: stat reels end with either an on-screen send line (A: posts 2, 11, 14) or an on-screen question (B: posts 5, 8, 17). Post 20 is untagged. Read shares and comments at 72 h and 7 days against each channel's own 4-week median.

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
        desc = f"{len(r['panels'])} panels in the {r['theme']} look ({r.get('tag') or 'This Day in History'}), moving pictograms. Opens on: {txt(r['panels'][0]['text'])}. Last panel on screen: \"{txt(r['panels'][-1]['text']) if p['slug'] != 'streets-liverpool' else txt(r['panels'][-2]['text'])}\". Ends with the FOLLOW US card."
    else:
        desc = "Quiz template (14 s): question, 4 options A to D, 3 s countdown with tick-tock and bell, answer A highlighted, answer card, then \"How did you do?\" and the FOLLOW US card."
    L.append(f"### {p['n']}. {p['series']}: {p['topic']}\n")
    L.append(f"- Goes out (exact dueAt): {p['due']} ({i:%a %d %b %Y %H:%M} Iași)\n- Length: {p['len']:.1f} s\n- Music: {p['track']}\n- Experiment tag: {p['exp'] or 'none'}\n- Instagram cover: {p['cover']} ms\n- File: {p['file']} (repo folder {p['file'][:7]}/)\n- Reel: {desc}\n- Status: waiting for approval\n")
    L.append("Caption:\n\n```\n" + p['caption'] + "\n```\n")
    L.append("Sources:\n" + "\n".join(f"- {t}: {u}" for t, u in p['sources']) + "\n")
    L.append("Notes: " + p['note'] + "\n")
open(sys.argv[2], 'w').write('\n'.join(L)); print(len('\n'.join(L)))
