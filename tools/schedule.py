import json, shutil, pathlib
ns={}
exec(open('mkreview2.py').read().split("cards = []")[0], ns)
N={p['n']:p for p in ns['posts']}
CTA="Follow Football History Slices for a football history slice every day."
def addcta(c):
    k=c.rindex("\n\n#"); return c[:k]+"\n\n"+CTA+c[k:]
L1="Arsenal v Spurs started in south-east London. ⚽\n\nOn this day in 1909, Woolwich Arsenal beat Tottenham 1-0 at the Manor Ground in Plumstead. Walter Lawrence scored. It was their first Football League meeting, four years before Arsenal moved to Highbury.\n\nWhat's the best north London derby you remember?\n\n#footballhistory #Arsenal #Tottenham #NorthLondonDerby #onthisday"
L2="13 goals. One World Cup. Still the record. 🏆\n\nJust Fontaine scored 13 goals in six matches for France at the 1958 World Cup. It was his only World Cup, and nobody has scored more at a single tournament. Four of them came in the third-place match against West Germany.\n\nWill anyone ever beat it?\n\n#footballhistory #worldcup #JustFontaine #France #statoftheday"
L3="The World Cup was stolen. A dog found it. 🐕\n\nIn March 1966, the Jules Rimet Trophy was taken from a London exhibition. A week later, a dog called Pickles sniffed out a parcel on a walk. Inside was the World Cup. Swipe for the full story.\n\nWould your dog have found it?\n\n#footballhistory #worldcup #1966 #didyouknow #Pickles"
L4="Sunderland scored nine at Newcastle. And Newcastle still won the league. ⚽\n\nOn this day in 1908, Sunderland won the Tyne-Wear derby 9-1 at St James' Park. It was 1-1 at half-time, then eight goals came in 28 minutes. Billy Hogg and George Holley both scored hat-tricks. It is still the biggest win in the history of the derby.\n\nWhat's the best derby you've ever seen?\n\n#footballhistory #Sunderland #Newcastle #TyneWearDerby #onthisday"
L5="173,850. The biggest official crowd in football history. 🏟️\n\nOn 16 July 1950, 173,850 people paid to watch Uruguay beat Brazil 2-1 at the Maracanã in Rio. Some estimates say more than 200,000 were inside.\n\nWhat's the biggest crowd you've ever been part of?\n\n#footballhistory #worldcup #Maracanazo #statoftheday #Brazil"
a=lambda s:s  # alt texts from the launch review page
LA={
'01_thisday_arsenal_spurs':"Newspaper-style card: Arsenal–Spurs began in south-east London. Woolwich Arsenal 1–0 Tottenham, 4 December 1909. A pictogram player slides in for the ball.",
'02_stat_fontaine':"Stat card: 13 goals at one World Cup, Just Fontaine, France, Sweden 1958. A striker pictogram shoots in the corner. Kocsis scored 11 in 1954.",
'03_dyk_1':"Slide 1: a pictogram lifts a gold trophy. The World Cup was stolen. A dog found it.",
'04_dyk_2':"Slide 2, the theft: 20 March 1966. An empty plinth with a dashed outline of the trophy. It was on show at a stamp exhibition in London and someone took it from its display case.",
'05_dyk_3':"Slide 3, the hunt: one week, no sign of it. A ransom note for 15,000 pounds stamped HOAX.",
'06_dyk_4':"Slide 4, the find: Pickles. A dog pictogram sniffs a parcel of newspaper and string. David Corbett took his dog for a walk and inside the parcel was the World Cup.",
'07_dyk_5':"Slide 5, the payoff: 1966 England win the World Cup and Pickles gets a medal and a film role. 1970 Brazil keep the trophy. 1983 it is stolen again in Rio and never recovered. Follow Football History Slices for a football history slice every day.",
'08_thisday_sunderland':"Newspaper-style card: Sunderland score nine at Newcastle, Saturday 5 December 1908. It was 1-1 at half-time, then eight goals in 28 minutes. A pictogram striker shoots between two goals.",
'07_stat_maracana':"Stat card: 173,850, the official attendance at Uruguay v Brazil, Maracanã, 16 July 1950. A pictogram crowd of fans.",
}
posts=[]
def img(src,name,alt): return dict(src=src,name=name,alt=alt)
def P(due,label,cap,files,video=None):
    posts.append(dict(due=due,label=label,text=cap,files=files,video=video))
def L(key,d,name): return img(f'out/{key}.png',f'{d}_{name}.png',LA[key])
P('2026-12-04T15:00:00+02:00','L1 Fri 4 Dec 15:00 This Day 001',addcta(L1),[L('01_thisday_arsenal_spurs','2026-12-04_1500','thisday-arsenal-spurs')])
P('2026-12-04T20:00:00+02:00','L2 Fri 4 Dec 20:00 Stat 001',addcta(L2),[L('02_stat_fontaine','2026-12-04_2000','stat-fontaine')])
P('2026-12-05T00:00:00+02:00','L3 Sat 5 Dec 00:00 DYK carousel',addcta(L3),[L(k,'2026-12-05_0000',f'dyk-pickles-{i+1}') for i,k in enumerate(['03_dyk_1','04_dyk_2','05_dyk_3','06_dyk_4','07_dyk_5'])])
P('2026-12-05T15:00:00+02:00','L4 Sat 5 Dec 15:00 This Day 002',addcta(L4),[L('08_thisday_sunderland','2026-12-05_1500','thisday-sunderland')])
P('2026-12-05T20:00:00+02:00','L5 Sat 5 Dec 20:00 Stat 002',addcta(L5),[L('07_stat_maracana','2026-12-05_2000','stat-maracana')])
# next batch: (n, due, date_tag)
M=[(1,'2026-12-06T00:00:00+02:00','2026-12-06_0000'),(2,'2026-12-06T15:00:00+02:00','2026-12-06_1500'),(3,'2026-12-06T20:00:00+02:00','2026-12-06_2000'),
(4,'2026-12-07T00:00:00+02:00','2026-12-07_0000'),(5,'2026-12-07T15:00:00+02:00','2026-12-07_1500'),(6,'2026-12-07T20:00:00+02:00','2026-12-07_2000'),
(7,'2026-12-08T00:00:00+02:00','2026-12-08_0000'),(8,'2026-12-08T15:00:00+02:00','2026-12-08_1500'),(9,'2026-12-08T20:00:00+02:00','2026-12-08_2000'),
(10,'2026-12-09T00:00:00+02:00','2026-12-09_0000'),(11,'2026-12-09T15:00:00+02:00','2026-12-09_1500'),(12,'2026-12-09T20:00:00+02:00','2026-12-09_2000'),
(13,'2026-12-10T00:00:00+02:00','2026-12-10_0000'),(14,'2026-12-10T15:00:00+02:00','2026-12-10_1500'),(15,'2026-12-10T20:00:00+02:00','2026-12-10_2000'),
(16,'2026-12-11T00:00:00+02:00','2026-12-11_0000')]
for n,due,tag in M:
    p=N[n]
    if p.get('video'):
        P(due,f'N{n} {p["series"]}',p['cap'],[],video=dict(src='reel/quiz_wed_9dec.mp4',name=f'{tag}_quiz-first-european-cup.mp4'))
    else:
        files=[img(f'out2/{k}.png',f'{tag}_{k.split("_",1)[1].replace("_","-")}.png',alt) for k,alt in zip(p['imgs'],p['alts'])]
        P(due,f'N{n} {p["series"]}',p['cap'],files)
BASE='https://raw.githubusercontent.com/footballhistoryslices/media/main/2026-12/'
out=[]
for p in posts:
    o=dict(due=p['due'],label=p['label'],text=p['text'],assets=[])
    for f in p['files']:
        shutil.copy(f['src'],'/home/claude/media/2026-12/'+f['name']); o['assets'].append(dict(url=BASE+f['name'],alt=f['alt']))
    if p['video']:
        shutil.copy('/home/claude/reel/quiz_wed_9dec_v2.mp4','/home/claude/media/2026-12/'+p['video']['name']); o['video']=BASE+p['video']['name']
    out.append(o)
json.dump(out,open('schedule.json','w'),ensure_ascii=False,indent=1)
print(len(out),'posts')
