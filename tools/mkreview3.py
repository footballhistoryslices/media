# Review page for batch 3 (11-21 Dec 2026). Reads posts.py, writes review3/.
import html, sys, shutil, pathlib, datetime as dt, subprocess
from zoneinfo import ZoneInfo
e = html.escape
ns = {}; exec(open(sys.argv[1]).read(), ns); P = ns['P']
R = pathlib.Path('review3'); (R/'img').mkdir(parents=True, exist_ok=True)
def local(p, z): return dt.datetime.fromisoformat(p['due']).astimezone(ZoneInfo(z))
def when(p):
    i, l, n = local(p,'Europe/Bucharest'), local(p,'Europe/London'), local(p,'America/New_York')
    return f"{i:%a} {i.day} Dec {i:%H:%M}", f"London {l:%a %H:%M}", f"New York {n:%a %H:%M}"
cards, rows, last = [], [], None
for p in P:
    media = []
    for k, f in enumerate(p['files']):
        stem, ext = f.split('_',2)[2].rsplit('.',1)
        alt = p['alts'][k]
        if ext == 'mp4':
            shutil.copy('reel/quiz.mp4', R/'img/quiz.mp4')
            subprocess.run(['ffmpeg','-y','-loglevel','error','-ss','2.5','-i','reel/quiz.mp4','-frames:v','1','-q:v','3',str(R/'img/quiz.jpg')], check=True)
            media.append(f'<figure><video controls playsinline preload="metadata" poster="img/quiz.jpg" src="img/quiz.mp4" aria-label="Quiz reel"></video><figcaption>Reel, 14 seconds, with sound. {e(alt)}</figcaption></figure>')
        else:
            shutil.copy(f'out3/{stem}.png', R/f'img/{stem}.png')
            media.append(f'<figure><button class="zoom" type="button" aria-label="Enlarge image"><img src="img/{stem}.png" alt="{e(alt)}" width="1080" height="1350" loading="lazy"></button><figcaption>{e(alt)}</figcaption></figure>')
    n = p['n']; a, b, c = when(p)
    cls = 'video' if p['files'][0].endswith('mp4') else ('one' if len(media)==1 else 'many')
    src = ''.join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(t)}</a></li>' for t, u in p['sources'])
    flag = '<span class="flag">Your call</span>' if n in (17, 30) else ''
    cards.append(f'''<article class="post" id="p{n}"><header><span class="num">{n}</span><div><h3>{e(p['series'])}{flag}</h3><p class="topic">{e(p['topic'])}</p><p class="when"><b>{a} Iași</b> · {b} · {c}</p></div></header>
<div class="media {cls}">{''.join(media)}</div>
<h4>Caption</h4><pre id="cap{n}">{e(p['caption'])}</pre><button type="button" class="copy" data-t="cap{n}">Copy caption</button>
<details><summary>Sources ({len(p['sources'])})</summary><ul>{src}</ul></details>
<p class="note"><b>Note.</b> {e(p['note'])}</p></article>''')
    i = local(p,'Europe/Bucharest')
    rows.append(f'<tr><td><a href="#p{n}">{n}</a></td><td class="t">{a}</td><td><b>{e(p["series"].split(" · ")[0])}</b><br>{e(p["topic"])}</td></tr>')

page = f'''<title>Football History Slices: posts 11 Dec to 21 Dec</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@400;600;700&display=swap">
<style>
/* one column: summary, calls, schedule, then a card per post */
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
.flag{{background:var(--gold);color:var(--ongold);font-size:12px;padding:2px 8px;border-radius:5px;margin-left:8px;white-space:nowrap}}
.media{{display:grid;gap:12px;align-items:start}} .media.one{{grid-template-columns:minmax(0,420px)}} .media.video{{grid-template-columns:minmax(0,300px)}} .media.many{{grid-template-columns:repeat(auto-fill,minmax(min(100%,190px),1fr))}}
figure{{margin:0;min-width:0}} img,video{{display:block;width:100%;height:auto;border-radius:6px;border:1px solid var(--line)}} figcaption{{font-size:12px;color:var(--mut);margin-top:4px}}
.zoom{{all:unset;display:block;cursor:zoom-in;width:100%}} .zoom:focus-visible,button:focus-visible,summary:focus-visible,a:focus-visible{{outline:3px solid var(--gold);outline-offset:2px}}
h4{{margin:6px 0 0;font-size:13px;color:var(--mut)}}
pre{{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit;background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:12px;margin:0}}
.copy{{align-self:flex-start;border:0;background:var(--green);color:var(--oncg);padding:8px 14px;border-radius:7px;font:inherit;font-weight:600;cursor:pointer}}
summary{{cursor:pointer;font-weight:600}} details ul{{margin-top:6px;overflow-wrap:anywhere}} .note{{font-size:13.5px;color:var(--mut)}}
dialog{{border:0;padding:0;background:transparent;max-width:94vw;max-height:94vh}} dialog img{{width:auto;max-width:94vw;max-height:92vh;cursor:zoom-out}} dialog::backdrop{{background:rgba(0,0,0,.85)}}
</style>
<main class="wrap">
<span class="status">Waiting for your approval</span>
<h1>Football History Slices: posts 11 Dec to 21 Dec</h1>
<p>30 posts, from Fri 11 Dec 15:00 to Mon 21 Dec 00:00 (Iași). 40 images and 1 quiz reel. Nothing from this batch is in Buffer or the book library yet. Reply in the Claude session with <b>approve all</b>, or the numbers to change.</p>
<section class="box"><h2>Insights, last 7 days</h2>
<p>Only 2 posts had been sent and none came from a batch, so there is nothing to compare series on, and no best or worst 3.</p>
<ul><li>Welcome post: 18 impressions, 3 reach, 0 reactions, comments or shares, 1 click, 5.56% engagement.</li><li>Other image post: 7 impressions, 1 reach, 0 on everything else.</li><li>Buffer returned no follows figure.</li></ul></section>
<section class="box"><h2>Adjustments in this batch</h2><p>These are judgement calls, since the data is too thin to drive them.</p>
<ol><li>Easy, specific questions to invite first comments.</li><li>Hooks that lead with recognisable names and numbers.</li><li>A steady series mix, so results can be compared later.</li></ol></section>
<section class="box"><h2>Your calls</h2><ul>
<li><a href="#p30">Post 30</a>, Zambia 2012: the story includes the 1993 air crash. Told respectfully, with no crash imagery.</li>
<li><a href="#p17">Post 17</a>, Hakan Şükür's fastest goal: he is a politically divisive figure in Turkey. The post sticks to the 2002 goal.</li></ul></section>
<section class="box"><h2>Facts with a caveat</h2><ul>
<li><a href="#p29">Post 29</a>: Mourinho's run is 150 home games in our sources' club-by-club split. UEFA and beIN say 151.</li>
<li><a href="#p5">Post 5</a>: Rogério Ceni's goals are 131 by the club's count and 129 by Guinness.</li>
<li><a href="#p14">Post 14</a>: the Camp Nou crowd is a record for a club match only.</li>
<li><a href="#p24">Post 24</a>: the 1991 goals and attendance rest on Wikipedia.</li>
<li>Mbappé appears in posts 2 and 22, Manchester City in 10 and 23, and Arsenal returns a week after 7 Dec.</li>
<li>This week's quiz answer is B (last week's was C).</li></ul></section>
<section class="box"><h2>Schedule</h2><p class="note">Iași time. Tap a number to jump to the post.</p><div class="scroll"><table>{''.join(rows)}</table></div></section>
{''.join(cards)}
</main>
<dialog id="lb" aria-label="Enlarged image"><img id="lbi" alt=""></dialog>
<script>
const lb=document.getElementById('lb'), lbi=document.getElementById('lbi');
document.querySelectorAll('.zoom').forEach(b=>b.addEventListener('click',()=>{{const i=b.querySelector('img');lbi.src=i.src;lbi.alt=i.alt;lb.showModal()}}));
lb.addEventListener('click',()=>lb.close());
document.querySelectorAll('.copy').forEach(b=>b.addEventListener('click',async()=>{{const el=document.getElementById(b.dataset.t);
try{{await navigator.clipboard.writeText(el.textContent);b.textContent='Copied'}}catch(err){{const r=document.createRange();r.selectNodeContents(el);getSelection().removeAllRanges();getSelection().addRange(r);b.textContent='Text selected, copy it'}}
setTimeout(()=>b.textContent='Copy caption',2000)}}));
</script>
'''
(R/'index.html').write_text(page)
print(len(P), 'posts', len(page), 'bytes;', len(list((R/'img').iterdir())), 'media files')
