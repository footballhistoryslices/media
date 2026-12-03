import re, pathlib, textwrap
import os
HERE=pathlib.Path(os.path.dirname(os.path.abspath(__file__)))
FD='file://'+str(HERE/'node_modules/@fontsource')
CSS=f"""
@font-face{{font-family:Anton;src:url({FD}/anton/files/anton-latin-400-normal.woff2) format('woff2');}}
@font-face{{font-family:'DM Serif Display';font-style:normal;src:url({FD}/dm-serif-display/files/dm-serif-display-latin-400-normal.woff2) format('woff2');}}
@font-face{{font-family:'DM Serif Display';font-style:italic;src:url({FD}/dm-serif-display/files/dm-serif-display-latin-400-italic.woff2) format('woff2');}}
@font-face{{font-family:Inter;font-weight:400;src:url({FD}/inter/files/inter-latin-400-normal.woff2) format('woff2');}}
@font-face{{font-family:Inter;font-weight:500;src:url({FD}/inter/files/inter-latin-500-normal.woff2) format('woff2');}}
@font-face{{font-family:Inter;font-weight:700;src:url({FD}/inter/files/inter-latin-700-normal.woff2) format('woff2');}}
body{{margin:0}}
"""
LOGO='''<svg role="img" aria-label="Football History Slices logo" width="52.7" height="54" viewBox="-83.20 -96.84 175.65 180.09" style="flex: none"><g stroke-linejoin="round" stroke-linecap="round"><path d="M77.62,-19.35 A80,80 0 1 1 5.58,-79.81 L0,0 Z" fill="#F3ECDD" stroke="#141414" stroke-width="6.5"/><polygon points="31.05,-7.74 16.96,27.14 -20.57,24.51 -29.67,-11.99 2.23,-31.92 0.00,0.00" fill="#141414" stroke="#141414" stroke-width="2.6"/><g stroke="#141414" stroke-width="5.2"><line x1="16.96" y1="27.14" x2="42.39" y2="67.84"/><line x1="-20.57" y1="24.51" x2="-51.42" y2="61.28"/><line x1="-29.67" y1="-11.99" x2="-74.17" y2="-29.97"/></g><g transform="translate(11.57,-13.79)"><path d="M0,0 L5.58,-79.81 A80,80 0 0 1 77.62,-19.35 Z" fill="#E5A93B" stroke="#141414" stroke-width="6.5"/><polygon points="0.00,0.00 2.23,-31.92 31.05,-7.74" fill="#141414" stroke="#141414" stroke-width="2.6"/></g></g></svg>'''

def inner(svg):  # strip outer svg tag of the 600x600 pictograms
    return re.sub(r'^<svg[^>]*>|</svg>$','',svg.strip())

def recolor(svg_inner,color):
    s=re.sub(r'(<(?:polyline|line)[^>]*?)stroke="#141414"',r'\1stroke="%s"'%color,svg_inner)
    s=re.sub(r'(<circle[^>]*?)fill="#141414"',r'\1fill="%s"'%color,s)
    return s

P=HERE/'pics'
def pic(name): return inner((P/f'{name}.svg').read_text())

def page(body,title='post'):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>'

def footer(dark,right):
    col='#F3ECDD' if dark else '#16201B'
    rule='rgba(243,236,221,0.85)' if dark else '#16201B'
    op='0.65' if dark else '0.7'
    return f'''<div style="display:flex;justify-content:space-between;align-items:center;border-top:3px solid {rule};padding-top:22px;position:relative;color:{col}">
<div style="display:flex;align-items:center;gap:16px">{LOGO}<div style="font-family:Anton,sans-serif;font-size:28px;letter-spacing:2px">FOOTBALL HISTORY SLICES</div></div>
<div style="font-size:22px;font-weight:500;opacity:{op};text-align:right;max-width:430px;line-height:1.25">{right}</div></div>'''

# ---------- This Day ----------
def this_day(no,date,h1,h2,sub,cols,scene,source,hatch_h=80):
    band='' if hatch_h==0 else f'<rect width="888" height="{hatch_h}" fill="url(#hatch)"></rect><line x1="0" y1="{hatch_h}" x2="888" y2="{hatch_h}" stroke="#1C1A16" stroke-width="3"></line>'
    c1,c2,c3=cols
    return page(f'''<div style="width:1080px;height:1350px;box-sizing:border-box;padding:44px;background:#D8CBB0">
<div style="width:100%;height:100%;box-sizing:border-box;padding:36px 48px;background:#F1E8D4;color:#1C1A16;font-family:'DM Serif Display',serif;display:flex;flex-direction:column;box-shadow:0 6px 0 #B9AA8A">
<div style="display:flex;justify-content:space-between;font-family:Inter,sans-serif;font-size:20px;font-weight:700;letter-spacing:3px;border-bottom:2px solid #1C1A16;padding-bottom:10px"><span>No. {no}</span><span>FOOTBALL HISTORY SLICES</span><span>DAILY EDITION</span></div>
<div style="text-align:center;font-size:78px;line-height:1.1;margin-top:8px">This Day in History</div>
<div style="text-align:center;font-family:Inter,sans-serif;font-size:24px;font-weight:700;letter-spacing:5px;border-top:5px double #1C1A16;border-bottom:5px double #1C1A16;padding:10px 0;margin-top:4px">{date}</div>
<div style="margin-top:26px;text-align:center;font-family:Anton,sans-serif;font-size:80px;line-height:1.02">{h1}<br>{h2}</div>
<div style="margin-top:12px;text-align:center;font-style:italic;font-size:34px;line-height:1.2">{sub}</div>
<div style="position:relative;margin-top:22px;height:290px;border:3px solid #1C1A16;background:#E9DEC6;overflow:hidden">
<svg aria-hidden="true" width="888" height="290" viewBox="0 0 888 290" style="position:absolute;left:0;top:0"><defs><pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="10" stroke="#1C1A16" stroke-width="2" stroke-opacity="0.3"></line></pattern></defs>{band}<line x1="0" y1="262" x2="888" y2="262" stroke="#1C1A16" stroke-width="3" stroke-opacity="0.35"></line></svg>
{scene}
</div>
<div style="margin-top:22px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:26px;font-family:Inter,sans-serif;font-size:22px;line-height:1.45">
<div>{c1}</div><div style="border-left:2px solid #1C1A16;padding-left:24px">{c2}</div><div style="border-left:2px solid #1C1A16;padding-left:24px">{c3}</div></div>
<div style="flex:1"></div>
<div style="border-top:2px solid #1C1A16;padding-top:12px;display:flex;justify-content:space-between;align-items:center;font-family:Inter,sans-serif;font-size:20px;font-weight:700;letter-spacing:2px"><div style="display:flex;align-items:center;gap:12px"><div style="transform:scale(.75);transform-origin:left center;width:40px">{LOGO}</div><span style="white-space:nowrap">FOOTBALL HISTORY SLICES</span></div><span style="opacity:.6;font-size:15px;letter-spacing:1px;text-align:right;white-space:nowrap">{source}</span></div>
</div></div>''')

# scene 1: slide tackle between two goals
goals='<svg aria-hidden="true" width="888" height="290" viewBox="0 0 888 290" style="position:absolute;left:0;top:0"><line x1="0" y1="196" x2="888" y2="196" stroke="#1C1A16" stroke-width="2" stroke-opacity=".3"></line><path d="M620 196 V136 H800 V196" fill="none" stroke="#1C1A16" stroke-width="4" stroke-linejoin="round"></path><g stroke="#1C1A16" stroke-width="1.5" stroke-opacity=".3"><line x1="650" y1="136" x2="650" y2="196"/><line x1="680" y1="136" x2="680" y2="196"/><line x1="710" y1="136" x2="710" y2="196"/><line x1="740" y1="136" x2="740" y2="196"/><line x1="770" y1="136" x2="770" y2="196"/><line x1="620" y1="151" x2="800" y2="151"/><line x1="620" y1="166" x2="800" y2="166"/><line x1="620" y1="181" x2="800" y2="181"/></g></svg>'
scene1=goals+f'<svg role="img" aria-label="Pictogram of a sliding tackle" width="300" height="300" viewBox="0 0 600 600" style="position:absolute;left:170px;top:-12px">{recolor(pic("slide_tackle"),"#1C1A16")}</svg>'
# scene 2: dribbler heading to a closed gate
gate='''<svg aria-hidden="true" width="888" height="290" viewBox="0 0 888 290" style="position:absolute;left:0;top:0">
<rect x="560" y="96" width="34" height="166" fill="#1C1A16"/><rect x="800" y="96" width="34" height="166" fill="#1C1A16"/>
<rect x="548" y="82" width="298" height="22" fill="#1C1A16"/>
<g stroke="#1C1A16" stroke-width="7" stroke-linecap="round"><line x1="620" y1="108" x2="620" y2="262"/><line x1="660" y1="108" x2="660" y2="262"/><line x1="700" y1="108" x2="700" y2="262"/><line x1="740" y1="108" x2="740" y2="262"/><line x1="774" y1="108" x2="774" y2="262"/></g>
<rect x="594" y="170" width="206" height="14" fill="#1C1A16"/>
<g transform="translate(697 205)"><path d="M-18 -26 V-40 A18 18 0 0 1 18 -40 V-26" fill="none" stroke="#1C1A16" stroke-width="8" stroke-linecap="round"/><rect x="-30" y="-28" width="60" height="50" rx="6" fill="#E5A93B" stroke="#1C1A16" stroke-width="6"/><circle cx="0" cy="-4" r="6" fill="#1C1A16"/><rect x="-3" y="-4" width="6" height="16" fill="#1C1A16"/></g>
</svg>'''
scene2=gate+f'<svg role="img" aria-label="Pictogram of a player dribbling toward a closed gate" width="300" height="300" viewBox="0 0 600 600" style="position:absolute;left:250px;top:-8px">{recolor(pic("dribble"),"#1C1A16")}</svg>'

# ---------- Stat ----------
def stat(no,number,numsize,label,whowhat,bars,notebox,pictogram_inner,pic_style,source,lm=26):
    return page(f'''<div style="width:1080px;height:1350px;box-sizing:border-box;padding:72px;background:#0F3B2E;color:#F3ECDD;font-family:Inter,sans-serif;display:flex;flex-direction:column;position:relative;overflow:hidden">
<svg role="img" aria-label="Pictogram" viewBox="0 0 600 600" style="position:absolute;{pic_style}">{pictogram_inner}</svg>
<div style="display:flex;align-items:center;gap:22px;position:relative"><div style="background:#E5A93B;color:#0F3B2E;font-family:Anton,sans-serif;font-size:42px;letter-spacing:2px;padding:10px 26px 12px;border-radius:6px">STAT OF THE DAY</div><div style="font-family:Anton,sans-serif;font-size:30px;letter-spacing:3px;opacity:.65">No. {no}</div></div>
<div style="margin-top:150px;font-family:Anton,sans-serif;font-size:{numsize}px;line-height:.85;color:#E5A93B;position:relative">{number}</div>
<div style="margin-top:{lm}px;font-family:Anton,sans-serif;font-size:78px;line-height:1.02;position:relative">{label}</div>
<div style="margin-top:18px;font-size:34px;line-height:1.35;color:#DCD5C6;position:relative">{whowhat}</div>
<div style="margin-top:44px;display:flex;flex-direction:column;gap:22px;position:relative">{bars}{notebox}</div>
<div style="flex:1"></div>
{footer(True,source)}
</div>''')

def bar(left,right,pct,gold):
    c='#E5A93B' if gold else '#F3ECDD'
    rc='color:#E5A93B;' if gold else ''
    return f'''<div><div style="display:flex;justify-content:space-between;font-size:28px;margin-bottom:10px"><span>{left}</span><span style="font-family:Anton,sans-serif;font-size:34px;{rc}">{right}</span></div><div style="height:20px;background:rgba(243,236,221,.15);border-radius:10px"><div style="width:{pct}%;height:20px;background:{c};border-radius:10px"></div></div></div>'''

striker=inner('''<svg>'''+'''<line x1="90" y1="560" x2="510" y2="560" stroke="#F3ECDD" stroke-width="6" stroke-linecap="round" stroke-opacity="0.35"></line><polyline points="285.0,365.0 280.0,455.0 276.0,550.0" fill="none" stroke="#F3ECDD" stroke-width="30.0" stroke-linecap="round" stroke-linejoin="round"></polyline><polyline points="285.0,365.0 368.0,425.0 445.0,478.0" fill="none" stroke="#F3ECDD" stroke-width="30.0" stroke-linecap="round" stroke-linejoin="round"></polyline><polyline points="310.0,222.0 285.0,365.0" fill="none" stroke="#F3ECDD" stroke-width="46.0" stroke-linecap="round" stroke-linejoin="round"></polyline><polyline points="308.2,232.0 240.0,245.0 195.0,212.0" fill="none" stroke="#F3ECDD" stroke-width="28.0" stroke-linecap="round" stroke-linejoin="round"></polyline><polyline points="308.2,232.0 352.0,285.0 392.0,322.0" fill="none" stroke="#F3ECDD" stroke-width="28.0" stroke-linecap="round" stroke-linejoin="round"></polyline><circle cx="322.0" cy="166.0" r="34.0" fill="#F3ECDD"></circle><circle cx="492" cy="496" r="30" fill="#F3ECDD" stroke="#141414" stroke-width="6"></circle><polygon points="492.0,484.6 502.8,492.5 498.7,505.2 485.3,505.2 481.2,492.5" fill="#141414"></polygon><line x1="532" y1="480" x2="585" y2="468" stroke="#F3ECDD" stroke-width="7" stroke-linecap="round" stroke-opacity="0.35"></line><line x1="537" y1="512" x2="590" y2="512" stroke="#F3ECDD" stroke-width="7" stroke-linecap="round" stroke-opacity="0.35"></line></svg>''')
fans=recolor(pic('fans'),'#F3ECDD')

# ---------- Dog (Pickles) ----------
def dog(ink, ground=True):
    g=f'<line x1="40" y1="508" x2="610" y2="508" stroke="{ink}" stroke-width="6" stroke-linecap="round" stroke-opacity="0.35"/>' if ground else ''
    return f"""{g}
<path d="M156 366 Q104 346 92 282" fill="none" stroke="{ink}" stroke-width="20" stroke-linecap="round"/>
<polyline points="205,395 200,498" fill="none" stroke="{ink}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>
<polyline points="254,395 258,498" fill="none" stroke="{ink}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>
<polyline points="170,372 350,372" fill="none" stroke="{ink}" stroke-width="70" stroke-linecap="round" stroke-linejoin="round"/>
<polyline points="332,395 340,498" fill="none" stroke="{ink}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>
<polyline points="378,392 400,498" fill="none" stroke="{ink}" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/>
<polyline points="364,352 410,392" fill="none" stroke="{ink}" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="472" cy="426" r="34" fill="{ink}"/>
<polyline points="492,444 524,474" fill="none" stroke="{ink}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/>
<polyline points="452,402 440,372 468,386" fill="none" stroke="{ink}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>
<g transform="translate(548 450)"><rect x="0" y="0" width="60" height="58" rx="5" fill="#F3ECDD" stroke="{ink}" stroke-width="6"/><line x1="12" y1="18" x2="48" y2="18" stroke="{ink}" stroke-width="5" stroke-linecap="round"/><line x1="12" y1="32" x2="40" y2="32" stroke="{ink}" stroke-width="5" stroke-linecap="round"/><line x1="12" y1="46" x2="48" y2="46" stroke="{ink}" stroke-width="5" stroke-linecap="round"/><line x1="30" y1="0" x2="30" y2="58" stroke="#E5A93B" stroke-width="7"/></g>
<g stroke="{ink}" stroke-width="7" stroke-linecap="round" stroke-opacity="0.35" fill="none"><path d="M566 414 q14 -14 0 -28"/><path d="M592 420 q14 -14 0 -28"/></g>"""

def trophy(ink):
    return f'''<line x1="90" y1="560" x2="510" y2="560" stroke="{ink}" stroke-width="6" stroke-linecap="round" stroke-opacity="0.35"/><polyline points="300.0,415.0 268.0,495.0 255.0,555.0" fill="none" stroke="{ink}" stroke-width="30.0" stroke-linecap="round" stroke-linejoin="round"/><polyline points="300.0,415.0 332.0,495.0 345.0,555.0" fill="none" stroke="{ink}" stroke-width="30.0" stroke-linecap="round" stroke-linejoin="round"/><polyline points="300.0,275.0 300.0,415.0" fill="none" stroke="{ink}" stroke-width="46.0" stroke-linecap="round" stroke-linejoin="round"/><polyline points="300.0,284.8 215.0,245.0 281.0,162.0" fill="none" stroke="{ink}" stroke-width="28.0" stroke-linecap="round" stroke-linejoin="round"/><polyline points="300.0,284.8 385.0,245.0 319.0,162.0" fill="none" stroke="{ink}" stroke-width="28.0" stroke-linecap="round" stroke-linejoin="round"/><circle cx="300.0" cy="217.0" r="34.0" fill="{ink}"/><g transform="translate(255 64)" stroke="{ink}" stroke-width="6" stroke-linejoin="round"><path d="M15 0 H75 V30 C75 52 62 64 45 64 C28 64 15 52 15 30 Z" fill="#E5A93B"/><path d="M15 10 H0 C0 32 8 38 18 40 M75 10 H90 C90 32 82 38 72 40" fill="none"/><line x1="45" y1="64" x2="45" y2="82"/><path d="M24 96 H66 L60 82 H30 Z" fill="#E5A93B"/></g>'''

def tag(text,dark,outline=False):
    if outline: return f'<div style="border:3px solid #E5A93B;color:#E5A93B;font-family:Anton,sans-serif;font-size:36px;letter-spacing:2px;padding:6px 22px 8px;border-radius:6px">{text}</div>'
    if dark: return f'<div style="background:#0F3B2E;color:#F3ECDD;font-family:Anton,sans-serif;font-size:40px;letter-spacing:2px;padding:10px 26px 12px;border-radius:6px">{text}</div>'
    return f'<div style="background:#16201B;color:#F3ECDD;font-family:Anton,sans-serif;font-size:40px;letter-spacing:2px;padding:10px 26px 12px;border-radius:6px">{text}</div>'

def slide(bg,fg,top,content,right,n,tot=3):
    dark = bg=='#0F3B2E'
    return page(f'''<div style="width:1080px;height:1350px;box-sizing:border-box;padding:72px;background:{bg};color:{fg};font-family:Inter,sans-serif;display:flex;flex-direction:column;position:relative;overflow:hidden">
<div style="display:flex;justify-content:space-between;align-items:center">{top}<div style="font-family:Anton,sans-serif;font-size:30px;letter-spacing:3px;opacity:{.6 if dark else .55}">{n} / {tot}</div></div>
{content}
<div style="flex:1"></div>
{footer(dark,right)}</div>''')

out={}
out['01_thisday_arsenal_spurs']=this_day('001','SATURDAY, 4 DECEMBER 1909','ARSENAL–SPURS BEGAN','IN SOUTH-EAST LONDON',
  'Woolwich Arsenal 1–0 Tottenham in their first Football League meeting',
  ('<b>PLUMSTEAD, LONDON.</b> Woolwich Arsenal hosted Tottenham Hotspur at the Manor Ground on a Saturday in December 1909.',
   'Walter Lawrence scored the only goal of the game. Woolwich Arsenal won <b>1–0</b>.',
   'It was the first Football League meeting between the clubs. Four years later, Arsenal moved to <b>north London</b>.'),
  scene1,'SOURCES: ARSENAL.COM · TOTTENHAM HOTSPUR',hatch_h=0)
out['02_stat_fontaine']=stat('001','13',400,'GOALS AT ONE WORLD CUP','<b style="color:#F3ECDD">Just Fontaine</b> · France · Sweden 1958',
  bar('<b>Fontaine, 1958</b> · 13 goals in 6 games','13',100,True)+bar('<b>Kocsis, 1954</b> · Hungary','11',85,False),'',striker,'left:690px;top:120px;width:330px;height:330px','Sources: FIFA, Guinness World Records')
out['03_dyk_1']=slide('#F3ECDD','#16201B',tag('DID YOU KNOW?',False),f'''<div style="margin-top:36px;height:560px;display:flex;justify-content:center"><svg viewBox="0 0 600 600" width="560" height="560" role="img" aria-label="Pictogram of a figure lifting a gold trophy">{trophy('#16201B')}</svg></div>
<div style="margin-top:34px;font-family:'DM Serif Display',serif;font-size:96px;line-height:1.03;letter-spacing:-1px">The World Cup was stolen. <span style="font-style:italic;color:#0F3B2E">A dog found it.</span></div>''','SWIPE →',1,5)
case='''<svg viewBox="0 0 600 330" width="640" height="352" role="img" aria-label="An empty plinth with a dashed outline of a trophy" fill="none" stroke="#F3ECDD" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><g stroke="#E5A93B" stroke-dasharray="14 14"><path d="M255 40 H345 V82 C345 114 326 130 300 130 C274 130 255 114 255 82 Z"/><path d="M255 54 H232 C232 90 246 98 262 100 M345 54 H368 C368 90 354 98 338 100"/><line x1="300" y1="130" x2="300" y2="170"/><path d="M268 210 H332 L322 170 H278 Z"/></g><rect x="220" y="226" width="160" height="74" rx="6" fill="#F3ECDD" fill-opacity=".15"/><path d="M140 70 V24 H186 M460 70 V24 H414 M140 260 V306 H186 M460 260 V306 H414" stroke-opacity=".55"/></svg>'''
out['04_dyk_2']=slide('#0F3B2E','#F3ECDD',tag('THE THEFT',True,True),f'''<div style="margin-top:34px;font-family:Anton,sans-serif;font-size:190px;line-height:.92;color:#E5A93B">20 MARCH<br><span style="color:#F3ECDD">1966</span></div>
<div style="margin-top:8px;display:flex;justify-content:center">{case}</div>
<div style="margin-top:16px;font-family:'DM Serif Display',serif;font-size:50px;line-height:1.12">The World Cup trophy was on show at a stamp exhibition in London. Someone <span style="font-style:italic;color:#E5A93B">took it from its display case.</span></div>''','Months before the World Cup kicked off',2,5)
note='''<svg viewBox="0 0 700 380" width="780" height="424" role="img" aria-label="A ransom note for 15,000 pounds stamped HOAX"><g transform="rotate(-4 350 190)"><rect x="60" y="30" width="580" height="320" rx="8" fill="#FBF7EE" stroke="#16201B" stroke-width="7"/><g stroke="#16201B" stroke-width="7" stroke-linecap="round"><line x1="110" y1="90" x2="350" y2="90"/><line x1="110" y1="130" x2="300" y2="130"/></g><text x="110" y="250" font-family="Anton" font-size="110" fill="#16201B">£15,000</text><g transform="rotate(-10 500 290)"><rect x="390" y="248" width="200" height="74" rx="6" fill="none" stroke="#C8452B" stroke-width="8"/><text x="490" y="302" text-anchor="middle" font-family="Anton" font-size="56" letter-spacing="4" fill="#C8452B">HOAX</text></g></g></svg>'''
out['05_dyk_3']=slide('#F3ECDD','#16201B',tag('THE HUNT',False),f'''<div style="margin-top:34px;font-family:Anton,sans-serif;font-size:250px;line-height:.9;color:#0F3B2E">1 WEEK</div>
<div style="font-family:Anton,sans-serif;font-size:60px;letter-spacing:2px;margin-top:4px">NO SIGN OF IT</div>
<div style="margin-top:20px;display:flex;justify-content:center">{note}</div>
<div style="margin-top:20px;font-family:'DM Serif Display',serif;font-size:50px;line-height:1.12">The FA got a ransom demand for £15,000. It was a <span style="font-style:italic;color:#0F3B2E">hoax.</span> Nobody knew where the trophy was.</div>''','Sources: FIFA, Channel 4 News',3,5)
out['06_dyk_4']=slide('#0F3B2E','#F3ECDD',tag('THE FIND',True,True),f'''<div style="margin-top:34px;font-family:Anton,sans-serif;font-size:200px;line-height:.9;color:#E5A93B">PICKLES</div>
<div style="margin-top:20px;display:flex;justify-content:center"><svg viewBox="50 250 580 270" width="820" height="382" role="img" aria-label="Pictogram of a dog sniffing a newspaper parcel">{dog('#F3ECDD')}</svg></div>
<div style="margin-top:20px;font-family:'DM Serif Display',serif;font-size:50px;line-height:1.12">David Corbett took his dog for a walk. Pickles sniffed out a parcel of newspaper and string. <span style="font-style:italic;color:#E5A93B">Inside was the World Cup.</span></div>''','Sources: FIFA, Channel 4 News',4,5)
out['07_dyk_5']=slide('#F3ECDD','#16201B',tag('THE PAYOFF',False),f'''<div style="margin-top:36px;font-family:'DM Serif Display',serif;font-size:76px;line-height:1.05">A medal for Pickles. <span style="font-style:italic;color:#0F3B2E">A trophy for England.</span></div>
<div style="margin-top:34px;display:flex;flex-direction:column;gap:18px">
<div style="background:#0F3B2E;color:#F3ECDD;border-radius:16px;padding:22px 36px;display:flex;align-items:center;gap:32px"><div style="font-family:Anton,sans-serif;font-size:120px;line-height:1;color:#E5A93B">1966</div><div style="font-size:34px;font-weight:700;line-height:1.28">England win the World Cup that July. Pickles gets a medal and a film role.</div></div>
<div style="background:#16201B;color:#F3ECDD;border-radius:16px;padding:22px 36px;display:flex;align-items:center;gap:32px"><div style="font-family:Anton,sans-serif;font-size:120px;line-height:1;color:#E5A93B">1970</div><div style="font-size:34px;font-weight:700;line-height:1.28">Brazil win it for the third time and keep the trophy for good.</div></div>
<div style="background:#FBF7EE;border:3px solid #16201B;border-radius:16px;padding:22px 36px;display:flex;align-items:center;gap:32px"><div style="font-family:Anton,sans-serif;font-size:120px;line-height:1;color:#0F3B2E">1983</div><div style="font-size:34px;font-weight:700;line-height:1.28">It is stolen again, in Rio. This time it is never recovered.</div></div></div><div style="margin-top:30px;margin-bottom:26px;background:#E5A93B;color:#0F3B2E;border-radius:12px;padding:20px 28px 24px;display:flex;align-items:center;justify-content:center;font-family:Anton,sans-serif;font-size:38px;letter-spacing:2px;text-align:center;line-height:1.1">FOLLOW FOR A FOOTBALL HISTORY SLICE EVERY DAY</div>''','Sources: FIFA, Channel 4 News',5,5)
sg='<svg aria-hidden="true" width="888" height="290" viewBox="0 0 888 290" style="position:absolute;left:0;top:0"><line x1="0" y1="196" x2="888" y2="196" stroke="#1C1A16" stroke-width="2" stroke-opacity=".3"></line><path d="M620 196 V136 H800 V196" fill="none" stroke="#1C1A16" stroke-width="4" stroke-linejoin="round"></path><g stroke="#1C1A16" stroke-width="1.5" stroke-opacity=".3"><line x1="650" y1="136" x2="650" y2="196"/><line x1="680" y1="136" x2="680" y2="196"/><line x1="710" y1="136" x2="710" y2="196"/><line x1="740" y1="136" x2="740" y2="196"/><line x1="770" y1="136" x2="770" y2="196"/><line x1="620" y1="151" x2="800" y2="151"/><line x1="620" y1="166" x2="800" y2="166"/><line x1="620" y1="181" x2="800" y2="181"/></g></svg>'
st=striker.replace('stroke="#F3ECDD"','stroke="#1C1A16"').replace('cx="322.0" cy="166.0" r="34.0" fill="#F3ECDD"','cx="322.0" cy="166.0" r="34.0" fill="#1C1A16"').replace('r="30" fill="#F3ECDD" stroke="#141414"','r="30" fill="#F3ECDD" stroke="#141414"')
scene3=sg+f'<svg role="img" aria-label="Pictogram of a striker shooting" width="300" height="300" viewBox="0 0 600 600" style="position:absolute;left:230px;top:-12px">{st}</svg>'
out['08_thisday_sunderland']=this_day('002','SATURDAY, 5 DECEMBER 1908','SUNDERLAND SCORE NINE','AT NEWCASTLE',
  'It was 1–1 at half-time. Then came eight goals in 28 minutes',
  ('<b>NEWCASTLE.</b> At least 50,000 packed St James’ Park for the Tyne–Wear derby on a Saturday in December 1908.',
   'Billy Hogg and George Holley each scored a hat-trick. Arthur Bridgett got two and Jackie Mordue one. Final score: <b>1–9</b>.',
   'It is still the biggest win in Tyne–Wear derby history. Newcastle <b>won the league</b> that season anyway.'),
  scene3,'SOURCES: FOURFOURTWO · THE NATIONAL · NUFC-HISTORY',hatch_h=0)
out['07_stat_maracana']=stat('002','173,850',290,'OFFICIAL ATTENDANCE','<b style="color:#F3ECDD">Uruguay 2–1 Brazil</b> · Maracanã, Rio · 16 July 1950',
  '',
  '<div style="width:560px;box-sizing:border-box;border:3px solid rgba(243,236,221,.55);border-radius:16px;padding:26px 32px;font-size:30px;line-height:1.4"><b style="font-family:Anton,sans-serif;letter-spacing:2px;color:#E5A93B;font-weight:400;font-size:32px">THE RECORD</b><br>The largest crowd ever recorded at a football match. Some estimates run past 200,000.</div>',
  fans,'right:72px;top:770px;width:330px;height:330px','Sources: Guinness World Records, FIFA',lm=58)
pathlib.Path('build').mkdir(exist_ok=True)
for k,v in out.items(): pathlib.Path(f'build/{k}.html').write_text(v)
print(list(out))
