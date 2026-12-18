# Review page for the batch 28 Dec 2026 - 4 Jan 2027 (21 reels). usage: python3 mkreview4.py <out dir with mp4s> <review dir>
import html, sys, pathlib, datetime as dt, subprocess, json
from zoneinfo import ZoneInfo
e = html.escape
OUT, R = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
ns = {}; exec(open(pathlib.Path(__file__).parent / 'posts_dec28.py').read(), ns); P = ns['P']
(R / 'img').mkdir(parents=True, exist_ok=True)
MON = {12: 'Dec', 1: 'Jan'}
def local(p, z): return dt.datetime.fromisoformat(p['due']).astimezone(ZoneInfo(z))
def when(p):
    i, l, n = local(p, 'Europe/Bucharest'), local(p, 'Europe/London'), local(p, 'America/New_York')
    return f"{i:%a} {i.day} {MON[i.month]} {i:%H:%M}", f"London {l:%a %H:%M}", f"New York {n:%a %H:%M}"
def secs(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)]).strip())
YOURCALL = {15, 4, 10, 13}
files = {}
cards, rows = [], []
for p in P:
    f = OUT / p['file']; stem = p['file'].rsplit('.', 1)[0]
    d = secs(f); p['secs'] = round(d)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(f), '-vf', 'scale=432:768', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '30', '-c:a', 'aac', '-b:a', '64k', '-movflags', '+faststart', str(R / f'img/{stem}.mp4')], check=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f"{p['cover']/1000:.2f}", '-i', str(f), '-frames:v', '1', '-vf', 'scale=432:768', '-q:v', '4', str(R / f'img/{stem}.jpg')], check=True)
    files[f'img/{stem}.mp4'] = str(R / f'img/{stem}.mp4'); files[f'img/{stem}.jpg'] = str(R / f'img/{stem}.jpg')
    n = p['n']; a, b, c = when(p)
    src = ''.join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a></li>' for t, u in p['sources'])
    flag = '<span class="flag">Your call</span>' if n in YOURCALL else ''
    exp = f'<span class="exp">{e(p["exp"])}</span>' if p['exp'] else ''
    cards.append(f'''<article class="post" id="p{n}"><header><span class="num">{n}</span><div><h3>{e(p['series'])}{flag}{exp}</h3><p class="topic">{e(p['topic'])}</p><p class="when"><b>{a} Iași</b> · {b} · {c}</p></div></header>
<figure class="media"><video controls playsinline preload="none" poster="img/{stem}.jpg" src="img/{stem}.mp4" aria-label="Reel {n}: {e(p['topic'])}"></video><figcaption>{p['secs']} s, with sound. Music: {e(p['track'])}. Instagram cover: {p['cover']/1000:.1f} s (the poster above). The page preview is smaller than the real file.</figcaption></figure>
<h4>Caption, the same on Facebook and Instagram</h4><pre id="cap{n}">{e(p['caption'])}</pre><button type="button" class="copy" data-t="cap{n}">Copy caption</button>
<details><summary>Sources ({len(p['sources'])})</summary><ul>{src}</ul></details>
<p class="note"><b>Note.</b> {e(p['note'])}</p></article>''')
    rows.append(f'<tr><td><a href="#p{n}">{n}</a></td><td class="t">{a}</td><td><b>{e(p["series"])}</b><br>{e(p["topic"])}</td><td class="t">{p["secs"]} s</td></tr>')
json.dump({'secs': {p['file']: p['secs'] for p in P}}, open(R / 'secs.json', 'w'))
json.dump(files, open(R / 'files.json', 'w'))

page = f'''<title>Football History Slices: posts 28 Dec to 4 Jan</title>
<meta name="claude:search" content="Review page for a week of 21 football history reels for the Facebook Page and Instagram account Football History Slices. Each card has the reel with sound, its caption with a copy button, sources and notes. Reader approves all or lists numbers to change.">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@400;600;700&display=swap">
<style>
/* one column: status, summary, insights, calls, schedule, then one card per reel */
:root{{--bg:#F3ECDD;--fg:#16201B;--card:#FBF7EE;--line:#d9ceb6;--mut:#56625b;--green:#0F3B2E;--oncg:#F3ECDD;--gold:#E5A93B;--ongold:#141414;--link:#0F3B2E}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#0e1512;--fg:#F3ECDD;--card:#17211c;--line:#2c3c34;--mut:#a8b5ac;--link:#E5A93B;color-scheme:dark}}}}
:root[data-theme="dark"]{{--bg:#0e1512;--fg:#F3ECDD;--card:#17211c;--line:#2c3c34;--mut:#a8b5ac;--link:#E5A93B;color-scheme:dark}}
body{{background:var(--bg);color:var(--fg);font:15px/1.55 Inter,system-ui,sans-serif;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}}
.wrap{{max-width:900px;margin:0 auto;padding-block:28px 80px;display:flex;flex-direction:column;gap:20px}}
h1,h2,.num{{font-family:Anton,Impact,sans-serif;font-weight:400;letter-spacing:.5px}}
h1{{font-size:clamp(28px,6vw,42px);line-height:1.1;margin:0;text-wrap:balance}} h2{{font-size:22px;margin:0 0 8px}}
p{{margin:0}} a{{color:var(--link)}} ul,ol{{margin:0;padding-left:20px}} li{{margin:4px 0}}
.status{{align-self:flex-start;background:var(--gold);color:var(--ongold);font-weight:700;padding:5px 12px;border-radius:6px}}
.box,.post{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:18px}}
.scroll{{overflow-x:auto}} table{{border-collapse:collapse;width:100%;font-size:13.5px}} td{{padding:7px 6px;border-top:1px solid var(--line);vertical-align:top}} td.t{{white-space:nowrap;font-variant-numeric:tabular-nums}}
.post{{scroll-margin-top:12px;display:flex;flex-direction:column;gap:10px}}
.post header{{display:flex;gap:14px;align-items:flex-start}} .post header div{{min-width:0}}
.num{{background:var(--green);color:var(--oncg);min-width:44px;height:44px;border-radius:8px;display:grid;place-items:center;font-size:22px;flex:none}}
h3{{font-size:17px;margin:0}} .topic{{font-weight:600}} .when{{color:var(--mut);font-size:13px;font-variant-numeric:tabular-nums}}
.flag,.exp{{font-size:12px;padding:2px 8px;border-radius:5px;margin-left:8px;white-space:nowrap;font-weight:600}}
.flag{{background:var(--gold);color:var(--ongold)}} .exp{{background:var(--green);color:var(--oncg)}}
.media{{margin:0;max-width:300px;min-width:0}} video{{display:block;width:100%;height:auto;aspect-ratio:9/16;border-radius:6px;border:1px solid var(--line);background:#000}} figcaption{{font-size:12px;color:var(--mut);margin-top:4px}}
h4{{margin:6px 0 0;font-size:13px;color:var(--mut)}}
pre{{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit;background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:12px;margin:0}}
.copy{{align-self:flex-start;border:0;background:var(--green);color:var(--oncg);padding:8px 14px;border-radius:7px;font:inherit;font-weight:600;cursor:pointer}}
button:focus-visible,summary:focus-visible,a:focus-visible,video:focus-visible{{outline:3px solid var(--gold);outline-offset:2px}}
summary{{cursor:pointer;font-weight:600}} details ul{{margin-top:6px;overflow-wrap:anywhere}} .note{{font-size:13.5px;color:var(--mut)}}
</style>
<main class="wrap">
<span class="status">Waiting for your approval</span>
<h1>Football History Slices: posts 28 Dec to 4 Jan</h1>
<p>21 reels, from Mon 28 Dec 15:00 to Mon 4 Jan 00:00 (Iași). Every approved reel goes to both the Facebook Page and Instagram. Nothing from this batch is in Buffer or the book library yet. Reply in the Claude session with <b>approve all</b>, or the numbers to change.</p>
<section class="box"><h2>Insights, 7 days to 17 Dec</h2>
<p class="note">Posts at least 24 hours old. The numbers are small, so treat everything as a first read.</p>
<ul>
<li><b>Followers:</b> Buffer does not give follower counts for either channel. Please paste both from Meta so I can track growth.</li>
<li><b>Reels v images:</b> Facebook had 21 reels and 2 image posts. The reels had 4,068 impressions and a median reach of 207 per reel. The 2 images had 7 impressions between them. Instagram had 17 reels, with a median of 46 views and 37 reach.</li>
<li><b>Engagement:</b> 8 reactions on Facebook, 5 on Instagram, 0 comments and 0 shares on both. Facebook reels reach about 5 times more people than the same reels on Instagram.</li>
<li><b>Best:</b> on Facebook "22 goals in 22 World Cup matches" (266 impressions). On Instagram "5,000-1. They did it anyway" (136 views, 7.8 s average watch). <b>Weakest:</b> two Facebook reels with 3 impressions each, possibly stale figures, and "9 goals at the Etihad" on Instagram (6 views).</li>
<li><b>Experiments:</b> the hook test (statement v question) goes out from 21 Dec, so it has no result yet. The animated-stat test (15, 16 and 19 Dec) is too early: its 72-hour read is Tue 22 Dec. From this batch on every reel is animated, so there is no still control after that. Watch time, skip rate and non-follower share are not in Buffer, so please paste them from the Professional Dashboard and Instagram Insights.</li></ul></section>
<section class="box"><h2>Adjustments in this batch</h2>
<ol><li>Every reel now uses the moving pictograms from 03 Animations (the Guess Who? silhouette stays still, because of its question-mark head).</li>
<li>The closing question or "send this to…" line is on screen, in its own 3-second last panel, and the caption repeats it. A question in the caption alone gets little response.</li>
<li>Frame 1 leads with a big number or claim (all 7 stat reels and most This Day reels).</li>
<li>This week’s experiment: <b>EXP-CLOSER</b>. On the stat reels the on-screen closer is either a send line (A: posts 2, 11, 14) or a question (B: posts 5, 8, 17). Post 20 is untagged. I will read shares and comments at 72 hours and at 7 days, against each channel’s own 4-week median. There is too little history to apply the keep or cut rules yet.</li></ol></section>
<section class="box"><h2>Your calls</h2><ul>
<li><a href="#p15">Post 15</a>, Zaire v Brazil 1974: the context behind Ilunga’s run (bonuses and threats) is left out. Say if you would rather swap it for a lighter story.</li>
<li><a href="#p4">Post 4</a> follows Spurs in post 1, and <a href="#p13">post 13</a> follows Arsenal in <a href="#p10">post 10</a>. Gerd Müller is in posts 2 and 11. I can swap any of them.</li></ul></section>
<section class="box"><h2>Facts with a caveat</h2><ul>
<li><a href="#p4">Post 4</a>: sources differ by a minute on Berbatov’s third goal, so no minute is given.</li>
<li><a href="#p9">Post 9</a>: the FIFA page says 2–0, but the other three sources say 2–1. The quiz answer is A.</li>
<li><a href="#p12">Post 12</a>: sources disagree on the first match in yellow, so only the year is given.</li>
<li><a href="#p19">Post 19</a>: goal minutes are single-source and are hedged.</li>
<li><a href="#p20">Post 20</a>: no source states that the list is still three after the 2026 World Cup; that is my reading of the results.</li>
<li>Music: 14 tracks rotated, none more than twice, and no repeat on neighbouring posts.</li></ul></section>
<section class="box"><h2>Schedule</h2><p class="note">Iași time. Tap a number to jump to the reel.</p><div class="scroll"><table>{''.join(rows)}</table></div></section>
{''.join(cards)}
</main>
<script>
document.querySelectorAll('.copy').forEach(b=>b.addEventListener('click',async()=>{{const el=document.getElementById(b.dataset.t);
try{{await navigator.clipboard.writeText(el.textContent);b.textContent='Copied'}}catch(err){{const r=document.createRange();r.selectNodeContents(el);getSelection().removeAllRanges();getSelection().addRange(r);b.textContent='Text selected, copy it'}}
setTimeout(()=>b.textContent='Copy caption',2000)}}));
</script>
'''
(R / 'index.html').write_text(page)
print(len(P), 'posts', len(page), 'bytes')
