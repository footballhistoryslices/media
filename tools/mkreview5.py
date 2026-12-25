# Review page for the batch 4 Jan 2027 - 11 Jan 2027 (21 reels). usage: python3 mkreview5.py <out dir with mp4s> <review dir>
import html, sys, pathlib, datetime as dt, subprocess, json
from zoneinfo import ZoneInfo
e = html.escape
OUT, R = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
ns = {}; exec(open(pathlib.Path(__file__).parent / 'posts_jan04.py').read(), ns); P = ns['P']
(R / 'img').mkdir(parents=True, exist_ok=True)
MON = {12: 'Dec', 1: 'Jan'}
def local(p, z): return dt.datetime.fromisoformat(p['due']).astimezone(ZoneInfo(z))
def when(p):
    i, l, n = local(p, 'Europe/Bucharest'), local(p, 'Europe/London'), local(p, 'America/New_York')
    return f"{i:%a} {i.day} {MON[i.month]} {i:%H:%M}", f"London {l:%a %H:%M}", f"New York {n:%a %H:%M}"
def secs(f):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(f)]).strip())
YOURCALL = {8, 13, 15, 17, 19}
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

page = f'''<title>Football History Slices: posts 4 Jan to 11 Jan</title>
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
<h1>Football History Slices: posts 4 Jan to 11 Jan</h1>
<p>21 reels, from Mon 4 Jan 15:00 to Mon 11 Jan 00:00 (Iași). Every approved reel goes to both the Facebook Page and Instagram. Nothing from this batch is in Buffer or the book library yet. Reply in the Claude session with <b>approve all</b>, or the numbers to change.</p>
<section class="box"><h2>Insights, 7 days to 24 Dec</h2>
<p class="note">Posts at least 24 hours old. The numbers are small, so treat everything as a first read; guesses are marked as guesses.</p>
<ul>
<li><b>Followers:</b> Buffer does not give follower counts for either channel. Please paste both from Meta so I can track growth.</li>
<li><b>Reels v images:</b> Facebook had 22 reels in the week, with a median of 236 impressions and 222 reach. The page’s image posts (mostly 3 to 7 Dec and 14 Dec) had a median of 2 impressions, so reels reach about 100 times more. Instagram had 21 reels, with 905 views in total, a median of 37 views and a median average watch of 2.8 s.</li>
<li><b>Engagement:</b> Facebook 9 reactions, 0 comments, 0 shares. Instagram 3 reactions and 1 share (the Women’s World Cup reel), 0 comments, 0 saves.</li>
<li><b>Best on Facebook:</b> "53 headed Premier League goals" (280 impressions, guess: an odd, memorable number), the Aldo Poy diving header (273), Zambia 2012 (268). <b>Weakest:</b> Vasco 4–3 (37, guess: a stale Buffer figure), Shilton’s 1,000th game (108). Facebook reach per reel is nearly flat at 200 to 280.</li>
<li><b>Best on Instagram:</b> the first Women’s World Cup (108 views, the only share), Brazil at every World Cup (84), Zambia 2012 (83). <b>Weakest:</b> Athletico Paranaense (1), Vasco (5), the headers reel (8).</li>
<li><b>Slot effect on Instagram (median views):</b> 00:00 gets 75, 20:00 gets 27, 15:00 gets 18. Guess: the 00:00 slot is 17:00 in New York and carries the most sendable series (Guess Who?, quiz, Streets). On Facebook all three slots are within a few impressions of each other.</li>
<li><b>Experiments:</b> animation test (3 v 3, 14 to 19 Dec): animated reels had a median of 64 Instagram views and 4.1 s average watch against 28 views and 2.3 s for still ones, and 231 against 211 Facebook impressions. Only 3 per side, but it favours animation, so it stays the default. Hook test (statement v question, 21 to 27 Dec): 4 reels are old enough and show no clear gap; the 72-hour and 7-day reads fall on 28 Dec and 2 Jan. EXP-CLOSER only starts on 28 Dec. Watch time, skip rate and non-follower share are not in Buffer, so please paste them from the Professional Dashboard and Instagram Insights.</li></ul></section>
<section class="box"><h2>Adjustments in this batch</h2>
<ol><li>The most sendable series sit in the 00:00 slot, where Instagram does best (quiz, Guess Who?, Strange But True, Origin Story, Then vs Now, Did You Know? and The Streets Won’t Forget), and the 15:00 This Day reels get sharper hooks.</li>
<li>Shares are 0 on both channels, so the on-screen closer stays as the last panel of every reel (question or "send this to…").</li>
<li>Every reel stays animated.</li>
<li>This week’s experiment: <b>EXP-OPEN</b>, on the 7 This Day reels. Variant A (posts 1, 7, 13, 19) opens on a big year; variant B (posts 4, 10, 16) opens on the claim. I will read Instagram average watch and views and Facebook reach, plus shares, at 72 hours and 7 days, against each channel’s own 4-week median. With 4 against 3 it can only be a hint, and the 15:00 slot is the weakest on Instagram for both variants.</li>
<li>Gap to fill next week: no women’s football post this week.</li></ol></section>
<section class="box"><h2>Your calls</h2><ul>
<li><a href="#p13">Post 13</a>, PSG 5–1 Marseille 1978, is the weakest-sourced This Day post (the club’s own page plus one hobby blog). The reserve for 8 Jan is Exeter 0–0 Manchester United in 2005, which brings back a very frequent club. I can swap it.</li>
<li><a href="#p15">Post 15</a>, three yellow cards at the 2006 World Cup: I did not name the player; the reel is about the mix-up and is fair to the referee.</li>
<li><a href="#p8">Post 8</a>, Seedorf: only two sources (UEFA and a Wikipedia list), so re-check before it goes out.</li>
<li><a href="#p17">Post 17</a>, Miura at 59: his last sourced match is 7 Nov 2026. Check his status on the morning of 9 Jan.</li>
<li><a href="#p19">Post 19</a>, Macclesfield: the FA Cup third round is on Sat 9 Jan 2027, the day before. Check that morning whether a new shock changes the tone.</li>
<li>Four of the 7 This Day posts are FA Cup stories (posts 1, 7, 10, 19), because the third round is that weekend. Say if you want fewer.</li></ul></section>
<section class="box"><h2>Facts with a caveat</h2><ul>
<li><a href="#p1">Post 1</a>: sources differ on the goal minutes and crowd, so none are given.</li>
<li><a href="#p2">Post 2</a>: the Jonas 10.96 s comparison rests on Sportskeeda and a UEFA listing; I did not open a second full page.</li>
<li><a href="#p3">Post 3</a>: the match and goal totals come from FBref, LiveScore, 11v11 and Wikipedia, not from premierleague.com, so goals per game are shown as about 2.65 and 2.75.</li>
<li><a href="#p6">Post 6</a>: says "first" golden goal, never "only" (Turkey v Senegal in 2002 was also decided by one).</li>
<li><a href="#p9">Post 9</a>: the sources disagree on the date of the 1957 final, so the card says "February 1957". Answer is C (Egypt).</li>
<li><a href="#p10">Post 10</a>: scorers and minutes are single-sourced, so they are left out.</li>
<li><a href="#p16">Post 16</a>: "Milan went on to win the Scudetto" is stated by one source; I know it to be true.</li>
<li><a href="#p21">Post 21</a>: the 150–1 odds are UEFA’s figure (other sources say 100–1 and 250–1).</li>
<li>Music: 13 tracks rotated, none more than twice, no repeat on neighbouring posts, and none repeated across the boundary with the last batch.</li></ul></section>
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
