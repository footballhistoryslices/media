OUT_DIR='/home/claude/media/2026-12'
def R(no,d,slug,num,label,who,pic,bars=(),note=None,nsz=400):
    return dict(no=no,slug=slug,file=f'2026-12-{d:02d}_1730_{slug}.mp4',num=num,label=label,who=who,pic=pic,bars=list(bars),note=note,nsz=nsz)
REELS=[
R(1,8,'reel-ronaldo-ucl',dict(to=140),'CHAMPIONS LEAGUE GOALS','Cristiano Ronaldo, in 183 games. The all-time record.','striker_shot',[('Ronaldo','140',100,True),('Messi','129',92,False)]),
R(2,9,'reel-sinclair',dict(to=190),'INTERNATIONAL GOALS','Christine Sinclair, Canada women\'s team. The most by any player, men or women.','celebrate',[('Sinclair','190',100,True),('Abby Wambach, USA women','184',97,False)]),
R(3,10,'reel-aus-31-0',dict(text='31–0'),'AUSTRALIA v AMERICAN SAMOA','Wed 11 Apr 2001, men\'s 2002 World Cup qualifier. Archie Thompson scored 13.','striker_shot',[],('THE SEQUEL','American Samoa won their first ever match in 2011.'),nsz=330),
R(4,11,'reel-messi-bdo',dict(to=8),'BALLON D\'OR WINS','Lionel Messi: 2009, 2010, 2011, 2012, 2015, 2019, 2021, 2023.','trophy_lift',[('Messi','8',100,True),('Ronaldo','5',62,False)]),
R(5,12,'reel-marta-17',dict(to=17),'WOMEN\'S WORLD CUP GOALS','Marta, Brazil women\'s team. The most in Women\'s World Cup history.','celebrate',[]),
R(6,13,'reel-shearer-260',dict(to=260),'PREMIER LEAGUE GOALS','Alan Shearer, in 441 appearances. Still the record.','header',[('Shearer','260',100,True),('Harry Kane','213',82,False)]),
R(7,14,'reel-barca-2009',dict(to=6),'TROPHIES IN ONE YEAR','Barcelona, 2009. The first club to win all six.','trophy_lift',[],('LAST ONE','The Club World Cup, 19 Dec 2009.')),
R(8,15,'reel-city-100',dict(to=100),'POINTS IN A SEASON','Manchester City, 2017-18. Still the Premier League record.','manager_point',[('Man City 2017-18','100',100,True),('Liverpool 2019-20','99',99,False)]),
R(9,16,'reel-ferguson-13',dict(to=13),'PREMIER LEAGUE TITLES','Sir Alex Ferguson, Manchester United. More than any other manager.','manager_point',[('Ferguson','13',100,True),('Guardiola','6',46,False)]),
R(10,17,'reel-morocco-2022',dict(text='1st'),'AFRICAN SEMI-FINALIST','Morocco, Qatar 2022. They beat Portugal 1–0 on 10 Dec.','fans',[]),
R(11,18,'reel-japan-2011',dict(text='1st'),'FIRST ASIAN WORLD CUP WINNERS','Japan women\'s team, Women\'s World Cup final, 17 Jul 2011. 2–2 with the USA, then 3–1 on penalties.','trophy_lift',[]),
R(12,19,'reel-spain-3',dict(to=3),'MAJOR TITLES IN A ROW','Spain: Euro 2008, World Cup 2010, Euro 2012. A first for any team.','celebrate',[]),
R(13,20,'reel-brazil-23',dict(to=23),'WORLD CUPS PLAYED','Brazil, the only team at every single one since 1930.','dribble',[],('FIVE TITLES','1958, 1962, 1970, 1994 and 2002.')),
]
# background music rotation (Meta Sound Collection, stats folder), applied by remuxing audio onto the rendered video
TRACKS=['igotyou','success','beautiful','wish']
TRACK_NAMES={'igotyou':'I Got You','success':'Success','beautiful':'Beautiful, You Are','wish':'I Wish You Saw That'}
for i,r in enumerate(REELS): r['track']=TRACKS[i%4]
