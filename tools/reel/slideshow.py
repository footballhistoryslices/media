"""Slideshow reel builder: 1080x1920, 30 fps, panels in the series look, slow Ken Burns on the art, text reveals,
a short FOLLOW US end card and a Sound Collection track.

usage:  python3 reel/slideshow.py <data.py> [slug ...] [--stills]
Run from tools/. The data file defines REELS (list of dicts) plus OUT_DIR, AUDIO_DIR and STILLS_DIR.
Reel dict: slug, file, theme (news | green | cream | ink), tag, date (news only), track, start (s into track),
panels = list of dict(dur, text=html, art=svg elements on a 1080x1920 canvas, top=y of the text block).
In panel html: class="r" data-d="0.5" reveals an element 0.5 s after the panel starts; data-w="80" grows a bar.
Elements without class r are visible from the first frame of the panel.
--stills renders only one PNG per panel (+ first frame and end card) and prints layout warnings.
"""
import os, sys, re, pathlib, asyncio, subprocess, importlib.util, io, contextlib
from multiprocessing import Pool
HERE = pathlib.Path(__file__).resolve().parent.parent          # tools/
sys.path.insert(0, str(HERE))
with contextlib.redirect_stdout(io.StringIO()):
    from gen import LOGO, pic, recolor
CREAM, GOLD, GREEN, INK, NEWS, RED = '#F3ECDD', '#E5A93B', '#0F3B2E', '#141414', '#F1E8D4', '#C8452B'
FD = 'file://' + str(HERE / 'node_modules/@fontsource')
FPS, END = 30, 1.4
ANIM = pathlib.Path(os.environ.get('ANIM_DIR', '/tmp/anim'))
THEMES = {'news': (NEWS, '#1C1A16'), 'green': (GREEN, CREAM), 'cream': (CREAM, INK), 'ink': (INK, CREAM)}

# ---------------------------------------------------------------- art helpers (coordinates on the 1080x1920 canvas)
def _paint(svg, ink):
    # recolor() skips <path> outlines (goal frames, trophy), which vanish on dark themes
    return svg if ink == INK else re.sub(r'(<path[^>]*?)stroke="#141414"', r'\g<1>stroke="%s"' % ink, svg)

def fig(name, x, y, size, ink=INK):
    """Pictogram. x, y = top left of its 600x600 box; its ground line is at y + size*560/600."""
    return f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="0 0 600 600" overflow="visible">{_paint(recolor(pic(name), ink), ink)}</svg>'

def ground(y, ink, x1=70, x2=1010, op=.35):
    return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{ink}" stroke-width="5" stroke-linecap="round" stroke-opacity="{op}"/>'

def goal(x, y, w, ink, h=None):
    """Goal standing on ground line y: wider than tall."""
    h = h or round(w * .38)
    net = ''.join(f'<line x1="{x+i*w/8:.0f}" y1="{y-h}" x2="{x+i*w/8:.0f}" y2="{y}"/>' for i in range(1, 8))
    net += ''.join(f'<line x1="{x}" y1="{y-h+i*h/4:.0f}" x2="{x+w}" y2="{y-h+i*h/4:.0f}"/>' for i in range(1, 4))
    return (f'<g stroke="{ink}" stroke-width="2" stroke-opacity=".3">{net}</g>'
            f'<path d="M{x} {y} V{y-h} H{x+w} V{y}" fill="none" stroke="{ink}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>')

def ball(cx, cy, r, ink=INK, fill=CREAM):
    import math
    pts = lambda rr: ' '.join(f'{cx+rr*math.sin(math.radians(a)):.1f},{cy-rr*math.cos(math.radians(a)):.1f}' for a in range(0, 360, 72))
    spokes = ''.join(f'<line x1="{cx+r*.4*math.sin(math.radians(a)):.1f}" y1="{cy-r*.4*math.cos(math.radians(a)):.1f}" x2="{cx+r*math.sin(math.radians(a)):.1f}" y2="{cy-r*math.cos(math.radians(a)):.1f}"/>' for a in range(0, 360, 72))
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{ink}" stroke-width="{max(3, r*.1):.1f}"/>'
            f'<g stroke="{ink}" stroke-width="{max(2, r*.09):.1f}">{spokes}</g><polygon points="{pts(r*.42)}" fill="{INK}"/>')

def cup(cx, y, h, ink=INK):
    """A plain generic cup (never a copy of a real trophy). y = base."""
    k = h / 100
    return (f'<g transform="translate({cx-50*k:.1f} {y-100*k:.1f}) scale({k:.3f})" stroke="{ink}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">'
            f'<path d="M22 6 H78 V38 C78 58 66 68 50 68 C34 68 22 58 22 38 Z" fill="{GOLD}"/>'
            f'<path d="M22 16 H8 C8 38 16 44 26 45 M78 16 H92 C92 38 84 44 74 45" fill="none"/>'
            f'<line x1="50" y1="68" x2="50" y2="86"/><path d="M28 96 H72 L65 85 H35 Z" fill="{GOLD}"/></g>')

def board(x, y, w, rows, ink=INK, fg=CREAM, size=64, rowh=104):
    """Scoreboard: rows of (name, value)."""
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{rowh*len(rows)+24}" rx="12" fill="{ink}"/>'
    for i, (n, v) in enumerate(rows):
        ty = y + 12 + rowh * i + rowh * .68
        out += (f'<text x="{x+34}" y="{ty}" fill="{fg}" font-family="Anton" font-size="{size}" letter-spacing="2">{n}</text>'
                f'<text x="{x+w-34}" y="{ty}" fill="{GOLD}" font-family="Anton" font-size="{size+12}" text-anchor="end">{v}</text>')
        if i: out += f'<line x1="{x+24}" y1="{y+12+rowh*i}" x2="{x+w-24}" y2="{y+12+rowh*i}" stroke="{fg}" stroke-opacity=".3" stroke-width="2"/>'
    return out

def bar(label, value, pct, gold=False, d=.4, fg=CREAM):
    c = GOLD if gold else fg
    return (f'<div class="r" data-d="{d}" style="margin-top:30px"><div style="display:flex;justify-content:space-between;align-items:flex-end;font:700 40px Inter;margin-bottom:12px">'
            f'<span>{label}</span><span style="font:400 64px Anton;line-height:1;color:{c}">{value}</span></div>'
            f'<div style="height:34px;border-radius:17px;background:rgba(128,128,128,.22)"><div data-w="{pct}" data-d="{d+.1}" style="width:0;height:34px;border-radius:17px;background:{c}"></div></div></div>')

def watermark(ink):
    return (f'<div style="position:absolute;right:140px;top:138px;display:flex;align-items:center;gap:14px;opacity:.9">{LOGO}'
            f'<span style="font:400 29px Anton;letter-spacing:2px;color:{ink};white-space:nowrap">FOOTBALL HISTORY SLICES</span></div>')

def endcard():
    return (f'<div id="end" style="position:absolute;inset:0;background:{GREEN};color:{CREAM};opacity:0;display:none">'
            f'<div style="position:absolute;left:0;width:1080px;top:600px;text-align:center">'
            f'<div style="font:400 118px \'DM Serif Display\';line-height:1.1">Another slice<br>tomorrow.</div>'
            f'<div style="margin-top:60px;display:inline-block;background:{GOLD};color:{GREEN};font:400 66px Anton;letter-spacing:3px;padding:20px 52px 26px;border-radius:14px">FOLLOW US</div>'
            f'<div style="margin-top:36px;font:700 42px Inter">A football history slice, every day.</div>'
            f'<svg width="180" height="180" viewBox="-90 -90 180 180" style="margin-top:56px;display:block;margin-left:450px">{ball(0, 0, 80)}</svg></div></div>')

def fonts():
    out = ''
    for fam, pkg, weight, style in (('Anton', 'anton', 400, 'normal'), ("'DM Serif Display'", 'dm-serif-display', 400, 'normal'),
                                    ("'DM Serif Display'", 'dm-serif-display', 400, 'italic'), ('Inter', 'inter', 500, 'normal'), ('Inter', 'inter', 700, 'normal')):
        for sub, rng in (('latin', ''), ('latin-ext', 'unicode-range:U+0100-024F;')):
            out += f"@font-face{{font-family:{fam};font-weight:{weight};font-style:{style};src:url({FD}/{pkg}/files/{pkg}-{sub}-{weight}-{style}.woff2);{rng}}}\n"
    return out

def build(r):
    bg, ink = THEMES[r['theme']]
    fontcss = fonts()
    chrome = watermark(ink)
    tag = r.get('tag', '')
    if r['theme'] == 'news':
        chrome += (f'<div style="position:absolute;left:64px;top:230px;width:876px;text-align:center;color:{ink}">'
                   f'<div style="font:400 82px \'DM Serif Display\';line-height:1.1">This Day in History</div>'
                   f'<div style="margin-top:12px;border-top:6px double {ink};border-bottom:6px double {ink};padding:12px 0;font:700 32px Inter;letter-spacing:5px">{r["date"]}</div></div>')
    else:
        tbg, tfg = (GOLD, GREEN) if r['theme'] in ('green', 'ink') else (GREEN, CREAM)
        chrome += f'<div style="position:absolute;left:64px;top:240px;background:{tbg};color:{tfg};font:400 46px Anton;letter-spacing:2px;padding:10px 28px 14px;border-radius:8px">{tag}</div>'
    panels, t = '', 0
    for i, p in enumerate(r['panels']):
        top = p.get('top', 520 if r['theme'] == 'news' else 380)
        art = p.get('art', '')
        # <!--anim:name:x:y:size--> in the art places a looping pictogram animation (frames made by reel/anim.py)
        moving = ''.join(f'<img data-anim="{n}" data-n="{len(list((ANIM / n).glob("*.png")))}" style="position:absolute;left:{x}px;top:{y}px;width:{z}px;height:{z}px">'
                         for n, x, y, z in re.findall(r'<!--anim:(\w+):(-?\d+):(-?\d+):(\d+)-->', art))
        panels += (f'<section data-s="{t}" data-e="{t+p["dur"]}">'
                   f'<svg class="art" width="1080" height="1920" viewBox="0 0 1080 1920">{art}</svg>'
                   f'<div class="mv">{moving}</div>'
                   f'<div class="tx" style="top:{top}px">{p["text"]}</div></section>')
        t = round(t + p['dur'], 3)
    total = round(t + END, 3)
    html = f'''<!doctype html><html><head><meta charset="utf-8"><style>
{fontcss}
body{{margin:0;width:1080px;height:1920px;background:{bg};color:{ink};position:relative;overflow:hidden;font-family:Inter}}
section{{position:absolute;inset:0}} .art{{position:absolute;left:0;top:0;overflow:visible}}
.tx{{position:absolute;left:64px;width:876px}} .mv{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
.h{{font:400 112px Anton;line-height:1.04}} .h2{{font:400 88px Anton;line-height:1.06}}
.s{{font:400 58px 'DM Serif Display';line-height:1.18;margin-top:28px}} .m{{font:700 42px Inter;line-height:1.35;margin-top:26px}}
.big{{font:400 430px Anton;line-height:1;color:{GOLD if r['theme'] in ('green','ink') else GREEN};white-space:nowrap}}
.g{{color:{GOLD}}} .gr{{color:{GREEN}}} i{{font-style:italic}}
</style></head><body>{panels}<div id="chrome">{chrome}</div>{endcard()}
<script>
const ADIR='file://{ANIM}';
const c=x=>Math.max(0,Math.min(1,x)), f=(t,a,d)=>c((t-a)/d), eo=x=>1-Math.pow(1-x,3);
const S=[...document.querySelectorAll('section')], TOTAL={total}, TE={t};
function setT(t){{
 const wait=[];
 S.forEach((s,i)=>{{
  const a=+s.dataset.s, e=+s.dataset.e, u=t-a;
  const v=(i==0?1:f(t,a,.22))*(i==S.length-1?1:1-f(t,e-.18,.18));
  const on=t>=a-0.001&&t<e+(i==S.length-1?END:0);
  s.style.display=on?'block':'none'; if(!on) return; s.style.opacity=v;
  const k=c(u/(e-a)), art=s.querySelector('.art');
  art.style.transformOrigin=i%2?'40% 70%':'60% 70%';
  art.style.transform=`scale(${{i%2?1.05-0.05*k:1+0.05*k}})`;
  const mv=s.querySelector('.mv'); mv.style.transformOrigin=art.style.transformOrigin; mv.style.transform=art.style.transform;
  mv.querySelectorAll('img').forEach(el=>{{const n=+el.dataset.n, j=Math.max(0,Math.round(u*30))%n, src=ADIR+'/'+el.dataset.anim+'/'+String(j).padStart(4,'0')+'.png'; if(el.getAttribute('src')!==src){{el.src=src; wait.push(el.decode());}}}});
  s.querySelectorAll('.r').forEach(el=>{{const p=eo(f(u,+el.dataset.d||0,.32)); el.style.opacity=p; el.style.transform=`translateY(${{(1-p)*26}}px)`;}});
  s.querySelectorAll('[data-w]').forEach(el=>{{el.style.width=(eo(f(u,+el.dataset.d||0,.8))*el.dataset.w)+'%';}});
 }});
 const q=f(t,TE-0.05,.3), end=document.getElementById('end');
 end.style.display=q>0?'block':'none'; end.style.opacity=q;
 return Promise.all(wait).then(()=>true);
}}
const END={END};
setT(0);
</script></body></html>'''
    return html, total

AUDIT = '''()=>{const out=[];document.querySelectorAll('section').forEach((s,i)=>{if(s.style.display=='none')return;
 s.querySelectorAll('.tx *').forEach(el=>{if(!el.textContent.trim()||el.children.length&&getComputedStyle(el).display!='inline')return;
  const rg=document.createRange();rg.selectNodeContents(el);const b=rg.getBoundingClientRect();
  if(b.right>942||b.left<40||b.bottom>1600||b.top<300)out.push([el.textContent.slice(0,40),Math.round(b.left),Math.round(b.top),Math.round(b.right),Math.round(b.bottom)]);});
 const tx=s.querySelector('.tx').getBoundingClientRect(); let top=9999,bot=0;
 s.querySelectorAll('.art circle,.art polyline,.art path,.art rect,.art text,.art polygon').forEach(el=>{if(+(el.getAttribute('opacity')||1)<.3)return;const r=el.getBoundingClientRect();if(!r.height)return;top=Math.min(top,r.top);bot=Math.max(bot,r.bottom);});
 const gap=Math.round(top-tx.bottom); if(gap<20)out.push(['OVERLAP-art',gap]); out.push(['textbottom',Math.round(tx.bottom),'art',Math.round(top),Math.round(bot)]);});return out}'''

async def run(r, d, stills):
    from playwright.async_api import async_playwright
    html, total = build(r)
    hp = HERE / 'reel' / 'build'; hp.mkdir(exist_ok=True)
    path = hp / f'{r["slug"]}.html'; path.write_text(html)
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1080, 'height': 1920})
        await pg.goto('file://' + str(path)); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
        if stills:
            sd = pathlib.Path(d.STILLS_DIR); sd.mkdir(exist_ok=True)
            t, shots = 0, [('00', 0.0)]
            for i, pn in enumerate(r['panels']):
                shots.append((f'{i+1:02d}', t + pn['dur'] - .25)); t += pn['dur']
            shots.append(('99', total - .2))
            for name, at in shots:
                await pg.evaluate(f'setT({at})')
                await pg.screenshot(path=str(sd / f'{r["slug"]}-{name}.png'))
                if name not in ('00', '99'):
                    print(r['slug'], name, await pg.evaluate(AUDIT), flush=True)
        else:
            start = r.get('start', 0)
            out = pathlib.Path(d.OUT_DIR) / r['file']
            sound = (['-i', r['audio_from'], '-map', '0:v', '-map', '1:a', '-c:a', 'copy'] if r.get('audio_from') else [
                '-ss', str(start), '-t', str(total), '-i', str(pathlib.Path(d.AUDIO_DIR) / r['track']),
                '-map', '0:v', '-map', '1:a', '-af', f'loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100,afade=t=in:d=0.12,afade=t=out:st={total-0.6}:d=0.6',
                '-c:a', 'aac', '-b:a', '160k'])
            ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', str(FPS), '-i', '-',
                *sound, '-t', str(total), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p',
                '-movflags', '+faststart', str(out)], stdin=subprocess.PIPE)
            for i in range(round(total * FPS)):
                await pg.evaluate(f'setT({i / FPS})')
                ff.stdin.write(await pg.screenshot(type='jpeg', quality=93))
            ff.stdin.close()
            if ff.wait(): raise RuntimeError('ffmpeg failed for ' + r['slug'])
        await b.close()
    return r['slug'], total

def load(path):
    spec = importlib.util.spec_from_file_location('data', path); d = importlib.util.module_from_spec(spec); spec.loader.exec_module(d); return d

def job(a):
    data, slug, stills = a
    d = load(data)
    return asyncio.run(run(next(x for x in d.REELS if x['slug'] == slug), d, stills))

if __name__ == '__main__':
    sys.modules['slideshow'] = sys.modules['__main__']
    stills = '--stills' in sys.argv
    args = [a for a in sys.argv[1:] if a != '--stills']
    d = load(args[0])
    slugs = args[1:] or [x['slug'] for x in d.REELS]
    with Pool(2) as pool:
        for slug, total in pool.imap_unordered(job, [(args[0], s, stills) for s in slugs]):
            print('done', slug, total, flush=True)
