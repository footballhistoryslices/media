"""History Slice reel: a 10 second 1080x1920 reel (big number counts up, label, comparison bars, note, FOLLOW US end card).

usage:  python3 hs_reel.py <data.py> [slug ...]      (data.py defines REELS, a list of dicts; see reels_dec.py)
Run from the tools/ folder. Writes HTML to reel/build/, frames to /tmp/reelframes/<slug>/ and the mp4 to the path in the data.
Audio: reel/hs_audio.m4a (I Got You, from 0:20, with Bicycle Bell 01 on the number lock at 2.0 s). Build it with mkaudio.sh.
"""
import sys, os, re, json, pathlib, asyncio, shutil, subprocess, importlib.util
from multiprocessing import Pool
HERE = pathlib.Path(__file__).resolve().parent.parent          # tools/
sys.path.insert(0, str(HERE))
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from gen import LOGO, pic, recolor, trophy
CREAM, GOLD, GREEN = '#F3ECDD', '#E5A93B', '#0F3B2E'
FD = 'file://' + str(HERE / 'node_modules/@fontsource')
T, FPS = 10.0, 30

def cream(name):
    return recolor(pic(name), CREAM).replace('stroke="#141414" stroke-width="6" stroke-linecap="round" stroke-opacity="0.35"',
                                             f'stroke="{CREAM}" stroke-width="6" stroke-linecap="round" stroke-opacity="0.35"')

def bar_html(i, left, right, pct, gold):
    c = GOLD if gold else CREAM
    rc = f'color:{GOLD};' if gold else ''
    return (f'<div id="b{i}" class="bar"><div style="display:flex;justify-content:space-between;font-size:30px;margin-bottom:10px">'
            f'<span>{left}</span><span style="font-family:Anton;font-size:36px;{rc}">{right}</span></div>'
            f'<div style="height:22px;background:rgba(243,236,221,.15);border-radius:11px"><div id="f{i}" data-w="{pct}" style="width:0;height:22px;background:{c};border-radius:11px"></div></div></div>')

def build(r):
    num = r['num']
    pre, suf = num.get('prefix', ''), num.get('suffix', '')
    nsz = r.get('nsz', 400)
    bars = ''.join(bar_html(i, *b) for i, b in enumerate(r.get('bars', [])))
    note = ''
    if r.get('note'):
        note = (f'<div id="note" style="margin-top:34px;border:3px solid rgba(243,236,221,.55);border-radius:18px;padding:26px 32px;font-size:34px;line-height:1.38">'
                f'<b style="font-family:Anton;letter-spacing:2px;color:{GOLD};font-weight:400;font-size:34px">{r["note"][0]}</b><br>{r["note"][1]}</div>')
    pic_svg = cream(r['pic'])
    px, py, ps = r.get('pic_pos', (660, 470, 280))
    count_js = json.dumps({k: num.get(k) for k in ('to', 'prefix', 'suffix', 'text')})
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Anton;src:url({FD}/anton/files/anton-latin-400-normal.woff2)}}
@font-face{{font-family:'DM Serif Display';src:url({FD}/dm-serif-display/files/dm-serif-display-latin-400-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:500;src:url({FD}/inter/files/inter-latin-500-normal.woff2)}}
@font-face{{font-family:Inter;font-weight:700;src:url({FD}/inter/files/inter-latin-700-normal.woff2)}}
body{{margin:0;width:1080px;height:1920px;background:{GREEN};position:relative;overflow:hidden;color:{CREAM};font-family:Inter}}
.abs{{position:absolute}}
.tag{{left:72px;top:200px;background:{GOLD};color:{GREEN};font-family:Anton;font-size:52px;letter-spacing:2px;padding:12px 30px 14px;border-radius:8px}}
.brand{{right:140px;top:218px;font-family:Anton;font-size:32px;letter-spacing:3px;opacity:.6}}
.no{{left:430px;top:218px;font-family:Anton;font-size:32px;letter-spacing:3px;opacity:.65}}
#col{{left:72px;top:500px;width:868px}}
#num{{font-family:Anton;color:{GOLD};font-size:{nsz}px;line-height:.9;white-space:nowrap;transform-origin:left bottom}}
#label{{font-family:Anton;font-size:84px;line-height:1.04;margin-top:34px}}
#who{{font-size:36px;line-height:1.35;color:#DCD5C6;margin-top:18px}}
#bars{{margin-top:44px;display:flex;flex-direction:column;gap:24px}}
#end{{left:0;width:1080px;top:640px;text-align:center}}
</style></head><body>
<div class="abs tag" id="tag">HISTORY SLICE</div><div class="abs brand">FOOTBALL HISTORY SLICES</div>
<div id="g1">
<svg id="pic" class="abs" viewBox="0 0 600 600" style="left:{px}px;top:{py}px;width:{ps}px;height:{ps}px">{pic_svg}</svg>
<div id="col" class="abs"><div id="num">{pre}0{suf}</div><div id="label">{r['label']}</div><div id="who">{r['who']}</div><div id="bars">{bars}</div>{note}</div>
</div>
<div id="end" class="abs" style="opacity:0"><div style="font-family:'DM Serif Display';font-size:120px;line-height:1.1">Another slice<br>tomorrow.</div>
<div style="margin-top:56px;display:inline-block;background:{GOLD};color:{GREEN};font-family:Anton;font-size:58px;letter-spacing:3px;padding:18px 44px 22px;border-radius:14px">FOLLOW US</div>
<div style="margin-top:30px;color:{CREAM};font-size:42px;font-weight:700;line-height:1.35;padding:0 40px">A football history slice, every day.</div>
<svg width="170" height="170" viewBox="-90 -90 180 180" style="margin-top:50px"><circle r="80" fill="{CREAM}" stroke="#141414" stroke-width="7"/><polygon points="0,-34 32,-10 20,28 -20,28 -32,-10" fill="#141414"/><g stroke="#141414" stroke-width="6"><line x1="0" y1="-34" x2="0" y2="-78"/><line x1="32" y1="-10" x2="74" y2="-24"/><line x1="20" y1="28" x2="46" y2="64"/><line x1="-20" y1="28" x2="-46" y2="64"/><line x1="-32" y1="-10" x2="-74" y2="-24"/></g></svg></div>
<script>
const N={count_js}; const $=id=>document.getElementById(id), c=x=>Math.max(0,Math.min(1,x)), f=(t,a,d)=>c((t-a)/d), eo=x=>1-Math.pow(1-x,3);
const nb={len(r.get('bars', []))};
function setT(t){{
 const tg=eo(f(t,0,.4)); $('tag').style.opacity=tg; $('tag').style.transform=`translateX(${{(1-tg)*-40}}px)`;
 const p=eo(f(t,.2,.6)); $('pic').style.opacity=p; $('pic').style.transform=`translateY(${{(1-p)*30+Math.sin(t*1.6)*6*p}}px)`;
 const cn=eo(f(t,.4,1.6)); const n=N.text!=null?N.text:((N.prefix||'')+Math.round(N.to*cn).toLocaleString('en-US')+(N.suffix||''));
 $('num').textContent=n;
 let s=1; const lk=f(t,2.0,.3); if(N.text!=null){{ s=.9+.1*eo(f(t,.4,.7)); $('num').style.opacity=f(t,.4,.5); }} else {{ s=1+.07*Math.sin(Math.PI*lk); $('num').style.opacity=f(t,.35,.2); }}
 $('num').style.transform=`scale(${{s}})`;
 const l=eo(f(t,2.0,.5)); $('label').style.opacity=l; $('label').style.transform=`translateY(${{(1-l)*24}}px)`;
 const w=eo(f(t,2.4,.5)); $('who').style.opacity=w; $('who').style.transform=`translateY(${{(1-w)*20}}px)`;
 for(let i=0;i<nb;i++){{ const a=3.0+i*.5, b=eo(f(t,a,.9)); $('b'+i).style.opacity=f(t,a,.3); $('f'+i).style.width=(b*parseFloat($('f'+i).dataset.w))+'%'; }}
 const nt=$('note'); if(nt){{ const a=3.4+nb*.5, q=eo(f(t,a,.5)); nt.style.opacity=q; nt.style.transform=`translateY(${{(1-q)*24}}px)`; }}
 $('g1').style.opacity=1-f(t,7.4,.4);
 const e=eo(f(t,7.9,.5)); $('end').style.opacity=e; $('end').style.transform=`translateY(${{(1-e)*30}}px)`;
 $('tag').style.opacity=Math.min($('tag').style.opacity, 1-f(t,7.4,.4));
}}
</script></body></html>'''

async def render(slug, html_path, frames_dir, check=False):
    from playwright.async_api import async_playwright
    shutil.rmtree(frames_dir, ignore_errors=True); os.makedirs(frames_dir)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto('file://' + str(html_path)); await pg.wait_for_timeout(400)
        await pg.evaluate('document.fonts.ready')
        if check:
            await pg.evaluate('setT(7.2)')
            m = await pg.evaluate('''()=>{const r=e=>{const b=document.getElementById(e).getBoundingClientRect();return [Math.round(b.left),Math.round(b.top),Math.round(b.right),Math.round(b.bottom)]};
              return {num:r('num'),label:r('label'),who:r('who'),bars:r('bars'),note:document.getElementById('note')?r('note'):null,pic:r('pic'),col:r('col')}}''')
            print(slug, 'layout', m, flush=True)
        for i in range(int(T * FPS)):
            await pg.evaluate(f'setT({i / FPS})')
            await pg.screenshot(path=f'{frames_dir}/f{i:04d}.png')
        await b.close()

def job(args):
    r, out_dir, check = args
    slug = r['slug']
    hp = HERE / 'reel' / 'build'; hp.mkdir(exist_ok=True)
    html = hp / f'{slug}.html'; html.write_text(build(r))
    fd = f'/tmp/reelframes/{slug}'
    asyncio.run(render(slug, html, fd, check))
    out = pathlib.Path(out_dir) / r['file']
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{fd}/f%04d.png', '-i', str(HERE / 'reel' / 'hs_audio.m4a'),
                    '-t', str(T), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k',
                    '-movflags', '+faststart', str(out)], check=True)
    return slug, str(out)

if __name__ == '__main__':
    spec = importlib.util.spec_from_file_location('data', sys.argv[1]); d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d)
    want = set(sys.argv[2:])
    todo = [(r, d.OUT_DIR, bool(want)) for r in d.REELS if not want or r['slug'] in want]
    with Pool(min(4, len(todo))) as pool:
        for slug, out in pool.imap_unordered(job, todo): print('done', slug, out, flush=True)
