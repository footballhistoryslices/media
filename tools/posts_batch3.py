import datetime as dt
F = 'Follow Football History Slices for a football history slice every day.'
def cap(hook, paras, q, tags, streets=False):
    parts = [hook] + paras + ([q] if q else []) + [F] + (["The streets won't forget."] if streets else []) + [tags]
    return '\n\n'.join(parts)
P = []
def post(day, slot, series, topic, name, caption, alts, sources, note, media=None, n_img=1, ext='png'):
    n = len(P) + 1
    d = dt.date(2026, 12, day)
    if slot == '0000': d = d + dt.timedelta(days=1)
    if n_img == 1: files = [f'{d}_{slot}_{name}.{ext}']
    else: files = [f'{d}_{slot}_{name}-{i}.{ext}' for i in range(1, n_img + 1)]
    if media: files = [f'{d}_{slot}_{m}.{ext}' for m in media]
    P.append(dict(n=n, day=day, slot=slot, due=f'{d}T{slot[:2]}:{slot[2:]}:00+02:00', series=series, topic=topic, name=name, caption=caption, alts=alts, sources=sources, note=note, files=files))

# ---- Fri 11 Dec ----
post(11,'1500','This Day in History · No. 008','NYCFC win their first MLS Cup (2021)','thisday-nycfc',
 cap('A first major trophy, won on penalties. 🏆',
  ['On this day in 2021, New York City FC beat Portland Timbers on penalties to win their first MLS Cup. Portland equalised deep into stoppage time, and it finished 1-1 after extra time.',
   'Sean Johnson saved 2 penalties and Alexander Callens scored the winner, 4-2. It was the first major trophy in the club\'s history.'],
  "What do you remember about your club's first big trophy?", '#footballhistory #NYCFC #MLS #onthisday'),
 ['This Day in History card, Saturday 11 December 2021: New York City FC win their first MLS Cup. A scoreboard shows the penalty shootout, NYCFC 4, Portland 2, beside a pictogram player lifting a gold trophy.'],
 [('New York City FC win MLS Cup 2021 | MLSSoccer.com','https://www.mlssoccer.com/news/2021-mls-cup-recap-portland-timbers-vs-new-york-city-fc'),
  ('Portland 1-1 NYCFC (Dec 11, 2021) Game Analysis - ESPN','https://www.espn.com/soccer/report/_/gameId/622709'),
  ('Portland Timbers lose Major League Soccer Cup to NYCFC in shootout','https://www.opb.org/article/2021/12/11/nycfc-wins-mls-cup-beating-portland-timbers-in-shootout/')],
 'Weekday checked: Saturday 11 December 2021. Played at Providence Park; Castellanos 41\', Mora 90+4\'. "First major trophy" is as ESPN and MLS describe it.')

post(11,'2000','Stat of the Day · No. 008','Mbappé: 22 men\'s World Cup goals','stat-mbappe',
 cap('22 goals in 22 World Cup matches. ⚽',
  ["Kylian Mbappé has more goals than anyone in men's World Cup history: 4 in 2018, 8 in 2022 and 10 in 2026. Lionel Messi is next on 21."],
  "Where do you think Mbappé's total will finish?", '#footballhistory #Mbappe #worldcup #statoftheday'),
 ["Stat of the Day: 22 goals at men's World Cups, Kylian Mbappé of France. Bars show Mbappé 22 and Messi 21."],
 [('Most FIFA World Cup finals goals by a football (soccer) player','https://www.guinnessworldrecords.com/world-records/most-fifa-world-cup-finals-goals-by-a-football-(soccer)-player'),
  ('Mbappé, all-time top scorer in World Cup history','https://www.realmadrid.com/en-US/news/football/first-team/latest-news/mbappe-maximo-goleador-de-la-historia-de-los-mundiales-18-07-2026'),
  ('Kylian Mbappe breaks all-time World Cup scoring record with 22nd goal','https://www.aljazeera.com/sports/2026/7/18/kylian-mbappe-breaks-all-time-world-cup-scoring-record-with-22nd-goal')],
 "Record stands today. Worded \"men's\" on purpose. Mbappé also appears in post 22 (2022 final), a week later.")

post(11,'0000','Gone But Not Forgotten','UEFA Cup Winners\' Cup, 1960–61 to 1998–99','gone-cupwinnerscup',
 cap('Europe once had a cup for cup winners. 🏆',
  ["From 1960-61 to 1998-99, national cup winners had their own European competition: the Cup Winners' Cup. Fiorentina won the first one. Lazio won the last, 2-1 against Mallorca at Villa Park.",
   'Barcelona won it a record 4 times, but no club ever won it 2 years running. UEFA ended it in 1999 and expanded the UEFA Cup.'],
  "Which Cup Winners' Cup night do you remember?", '#footballhistory #CupWinnersCup #UEFA #gonebutnotforgotten'),
 ["Gone But Not Forgotten card: the Cup Winners' Cup, 1961 to 1999, with a dashed outline of a trophy. Fiorentina were the first winners, Barcelona won it 4 times and Lazio were the last winners."],
 [('1978-2000: Ongoing change | UEFA.com','https://www.uefa.com/news-media/news/01ab-0f84767885cc-53a83b4f573c-1000--1978-2000-ongoing-change/'),
  ('Rangers must avoid Fiorentina cup repeat | UEFA Europa League 2007/08 | UEFA.com','https://www.uefa.com/uefaeuropaleague/news/01cc-0e6f47d427b6-afbf37f21ab7-1000/'),
  ('List of UEFA Cup Winners\' Cup finals (cross-check)','https://en.wikipedia.org/wiki/List_of_UEFA_Cup_Winners%27_Cup_finals')],
 "First final May 1961 (Fiorentina 4-1 on aggregate v Rangers); last final Wednesday 19 May 1999. \"No club won it twice in a row\" was checked against the winners list. The trophy drawing is a generic outline, not the real design.")

# ---- Sat 12 Dec ----
post(12,'1500','This Day in History · No. 009','Enyimba win the CAF Champions League (2003)','thisday-enyimba',
 cap("Nigeria's first club champions of Africa. 🏆",
  ['On this day in 2003, Enyimba lost 1-0 away to Ismaily in Egypt, but still won the CAF Champions League 2-1 on aggregate. They had won the first leg 2-0 in Aba.',
   'No Nigerian club had won it before. A year later, Enyimba won it again.'],
  'Which African club side should more people know about?', '#footballhistory #Enyimba #CAFCL #onthisday'),
 ['This Day in History card, Friday 12 December 2003: Enyimba are champions of Africa. A scoreboard shows the aggregate score, Enyimba 2, Ismaily 1, beside a pictogram player lifting a gold trophy.'],
 [('Nigeria\'s Enyimba win African Champions League – The Irish Times','https://www.irishtimes.com/news/nigeria-s-enyimba-win-african-champions-league-1.514568'),
  ('All you need to know about past winners of the CAF Champions League','https://www.cafonline.com/caf-champions-league/news/all-you-need-to-know-about-past-winners-of-the-caf-champions-league/'),
  ("Africa's greatest club sides of all-time: Enyimba 2003-04",'https://www.goal.com/en/news/african-legends-club-sides-of-all-time-enyimba-2003-04/4ly8e93d50s215tpswn7kpl1o')],
 'Weekday checked: Friday 12 December 2003. Ismaily were awarded a penalty in the 27th minute and scored it after a long protest (the minute of the goal itself is not sourced). Crowd figure left out (single source).')

post(12,'2000','Stat of the Day · No. 009','Rogério Ceni: 131 goals as a goalkeeper','stat-ceni',
 cap('131 goals. And he was the goalkeeper. 🧤',
  ['Rogério Ceni scored 131 goals for São Paulo, mostly from penalties and free kicks. Counting official matches only, the figure is 129, the Guinness World Record for a goalkeeper.'],
  'Which goalkeeper would you trust with a free kick?', '#footballhistory #RogerioCeni #SaoPaulo #statoftheday'),
 ['Stat of the Day: 131 goals by a goalkeeper, Rogério Ceni of São Paulo. Bars show 69 penalties and 62 from free-kick situations, with a note that 129 came in official matches.'],
 [('25 anos de Rogério Ceni no São Paulo: Recordes e Títulos','https://www.saopaulofc.net/25-anos-de-rogerio-ceni-no-sao-paulo-recordes-e-titulos/'),
  ('Most goals scored by a goalkeeper (career)','https://www.guinnessworldrecords.com/world-records/most-goals-scored-by-a-goalkeeper'),
  ('CONMEBOL: Rogério Ceni farewell (gunner gloves)','https://www.conmebol.com/en/en/noticias/farewell-rogerio-ceni-gunner-gloves/')],
 'Two totals: the club counts 131, Guinness 129 (two goals were in friendlies). Both are shown. The 69/62 split is the club\'s; some sources count 61 free kicks and 1 from open play, so it is worded "free-kick situations".')

post(12,'0000','Did You Know?','Ken Aston and the yellow and red cards','dyk-cards',
 cap('A drive home gave football its cards. 🟨🟥',
  ['At the 1966 World Cup, England v Argentina left confusion behind: Antonio Rattín was slow to leave after being sent off, and the Charlton brothers were not sure if they had been cautioned.',
   'Driving home from Wembley, referee chief Ken Aston stopped at traffic lights and had an idea. Yellow: caution. Red: off.',
   "Cards arrived at the 1970 World Cup. The first World Cup red card went to Chile's Carlos Caszely in 1974."],
  'Which card decision still annoys you?', '#footballhistory #referees #worldcup #didyouknow'),
 ['Slide 1 of 3: a pictogram referee holding up a gold card, with the line Football got its cards from a traffic light.',
  'Slide 2 of 3: London 1966. A traffic light with amber and red, and Ken Aston\'s idea: yellow for a caution, red for off.',
  'Slide 3 of 3: cards debut at the 1970 World Cup, and the first World Cup red card goes to Carlos Caszely of Chile in 1974. Follow for more.'],
 [('1966 World Cup: Gripping tales and inspirational traffic lights','https://inside.fifa.com/en/news/1966-world-cup-gripping-tales-and-inspirational-traffic-lights-2812820'),
  ("What Are the Origins of Soccer's Red and Yellow Cards? | HISTORY",'https://www.history.com/articles/yellow-red-cards-1966-world-cup'),
  ('First player to receive a red card at the FIFA World Cup | Guinness World Records','https://www.guinnessworldrecords.com/world-records/482316-first-player-to-receive-a-red-card-at-the-fifa-world-cup')],
 'Match: Saturday 23 July 1966; Caszely: Friday 14 June 1974. "First red card", not "first sending-off" (players were sent off before cards). No red card was shown in 1970. FIFA also says the 1962 Chile v Italy match shaped Aston\'s thinking.', n_img=3)

# ---- Sun 13 Dec ----
post(13,'1500','This Day in History · No. 010','Flamengo beat Liverpool 3–0 in Tokyo (1981)','thisday-flamengo',
 cap('Zico, Flamengo and 3 goals before half-time. ⚽',
  ['On this day in 1981, Flamengo beat Liverpool, the champions of Europe, 3-0 in Tokyo to win their first world title.',
   'Nunes scored twice and Adílio once, all in the first half. Zico was named man of the match.'],
  'Is this the greatest Flamengo side of all?', '#footballhistory #Flamengo #Zico #onthisday'),
 ['This Day in History card, Sunday 13 December 1981: Flamengo rule the world. A scoreboard shows Flamengo 3, Liverpool 0, beside a pictogram striker shooting.'],
 [('Liverpool 0-3 Flamengo, World Club Championship, 13 December 1981 - LFChistory.net','https://lfchistory.net/games/1243'),
  ('Intercontinental Club Cup 1981','https://rsssf.org/tablest/toyota81.html'),
  ("'Zico is a monster!' - How Flamengo made Liverpool look like 'a pub team'",'https://www.goal.com/en/news/zico-is-a-monster-how-flamengo-made-liverpool-look-like-a/cgtuk8act7nm1mqosdbuz4nrm')],
 'Weekday checked: Sunday 13 December 1981. This was the Intercontinental Cup; FIFA recognised its winners as club world champions in 2017.')

post(13,'2000','Stat of the Day · No. 010','AC Milan: 58 Serie A games unbeaten','stat-milan',
 cap('58 league games without defeat. 🔴⚫',
  ['AC Milan went unbeaten in Serie A from May 1991 to March 1993: 40 wins and 18 draws. Parma finally stopped them with a 1-0 win in Milan.',
   "The next longest run in Serie A is Juventus' 49."],
  'Could any club go 59 unbeaten today?', '#footballhistory #ACMilan #SerieA #statoftheday'),
 ['Stat of the Day: 58 Serie A games unbeaten, AC Milan, 1991 to 1993. Bars compare Milan 58 with Juventus 49.'],
 [('Longest football (soccer) unbeaten streak by a Serie A team','https://www.guinnessworldrecords.com/world-records/772344-longest-football-soccer-unbeaten-streak-by-a-serie-a-team'),
  ("Milan's series of 58 matches unbeaten in the Serie A",'https://www.rsssf.org/miscellaneous/unb-milan-58.html'),
  ("Juventus' unbeaten run Inter-cepted",'https://www.aljazeera.com/amp/sports/2012/11/3/juventus-unbeaten-run-inter-cepted')],
 'Record stands today. From 26 May 1991 to 14 March 1993; the defeat was on Sunday 21 March 1993.')

post(13,'0000','The Streets Won\'t Forget','Leicester City, champions 2015–16','streets-leicester',
 cap('5,000-1. They did it anyway. 💙',
  ['At Christmas 2014, Leicester City were bottom of the Premier League. At Christmas 2015, they were top.',
   "Claudio Ranieri's side started 2015-16 at 5,000-1 to win it. Jamie Vardy set a Premier League record by scoring in 11 games in a row, 13 goals in all.",
   'On 2 May 2016, Chelsea held Tottenham to 2-2 and the title was Leicester\'s. They finished 10 points clear.'],
  'Where were you when Leicester became champions?', '#footballhistory #LCFC #PremierLeague #footballstories', streets=True),
 ['The Streets Won\'t Forget poster: a pictogram player lifting a gold trophy against a sunburst, with the words 5,000 to 1, Leicester City, champions of England 2015–16.',
  'Slide 2 of 2: Leicester City timeline. Christmas 2014 bottom, Christmas 2015 top, 2 May 2016 champions. 81 points, 10 clear. Follow for more.'],
 [('2015/16 Season Review','https://www.premierleague.com/en/news/693680'),
  ("In Numbers: The Foxes' First Top-Flight English Title",'https://www.lcfc.com/media-article/In-Numbers:-The-Foxes\'-First-Top-Flight-English-Title'),
  ('What are the longest goalscoring streaks in Premier League history?','https://www.premierleague.com/en/news/4520409/what-are-the-longest-goalscoring-streaks-by-premier-league-players'),
  ('Sky Sports: Leicester City 2015/16 Premier League season review','https://www.skysports.com/football/news/10283289/leicester-city-201516-premier-league-season-review')],
 'Title sealed Monday 2 May 2016. The Vardy line says he "set" a record, without claiming it still stands (it was still listed in October 2026, but it could be challenged). 81 points, 10 ahead of Arsenal.', media=['streets-leicester-poster','streets-leicester-card'], n_img=2)

# ---- Mon 14 Dec ----
post(14,'1500','This Day in History · No. 011','Manchester City 6–3 Arsenal (2013)','thisday-city-arsenal',
 cap('9 goals at the Etihad. City got 6. ⚽',
  ['On this day in 2013, Manchester City beat league leaders Arsenal 6-3. Fernandinho scored twice, with one each for Agüero, Negredo, David Silva and Yaya Touré.',
   'Theo Walcott scored 2 for Arsenal and Per Mertesacker added a third.'],
  "What's the wildest game you've seen between title rivals?", '#footballhistory #ManCity #Arsenal #onthisday'),
 ['This Day in History card, Saturday 14 December 2013: nine goals at the Etihad. A scoreboard shows Manchester City 6, Arsenal 3, beside a pictogram player doing a knee slide.'],
 [('Manchester City v Arsenal, 14 December 2013','https://www.11v11.com/matches/manchester-city-v-arsenal-14-december-2013-306136/'),
  ('Manchester City rattle six past leaders Arsenal | UEFA.com','https://www.uefa.com/news-media/news/0210-0f889733f029-9b371a67c144-1000--manchester-city-rattle-six-past-leaders-arsenal'),
  ('Man City match report: City v Arsenal, 14 December','https://www.mancity.com/news/first-team/match-report/2013/december/city-v-arsenal-14-december-epl')],
 "Weekday checked: Saturday 14 December 2013. Agüero's goal is 13' or 14' depending on the source, so no minute is given for it. Arsenal appeared a week ago (7 Dec).")

post(14,'2000','Stat of the Day · No. 011','Roger Milla, oldest men\'s World Cup scorer','stat-milla',
 cap('42 years old and scoring at a World Cup. ⚽',
  ["Roger Milla was 42 years and 39 days old when he scored for Cameroon against Russia on 28 June 1994. He is still the oldest scorer in men's World Cup history."],
  "Who's the oldest player you've watched score?", '#footballhistory #RogerMilla #Cameroon #statoftheday'),
 ["Stat of the Day: 42, the age of Roger Milla when he scored at the 1994 World Cup. Bars compare Milla, 42 years 39 days, with Cristiano Ronaldo, 41 years 147 days, in 2026."],
 [('Oldest goalscorer in a football (soccer) FIFA World Cup','https://www.guinnessworldrecords.com/world-records/oldest-goalscorer-in-a-football-(soccer)-fifa-world-cup'),
  ('Oldest goalscorers in FIFA World Cup history','https://www.fifa.com/en/tournaments/mens/worldcup/canadamexicousa2026/articles/oldest-goalscorers-history-all-time'),
  ('The oldest goalscorers in FIFA World Cup history: from Roger Milla to Cristiano Ronaldo','https://www.beinsports.com/en-us/soccer/fifa-world-cup-2026/articles/the-oldest-goalscorers-in-fifa-world-cup-history-from-roger-milla-to-cristiano-ronaldo-2026-07-08')],
 'Weekday: Tuesday 28 June 1994. Record stands after 2026 (next oldest: Ronaldo, 41 years 147 days). The FIFA page was seen only in a search listing. Same match as last week\'s Salenko stat, not mentioned.')

post(14,'0000','Guess Who?','Lev Yashin','guess-yashin',
 cap('Three clues, one legend. How early can you? 🤔',
  ['No googling! Swipe through the clues, hardest first. Comment your guess after each one, then swipe to the answer.'],
  'Who is it?', '#footballhistory #guesswho #football #legends'),
 ['Guess Who clue 1 of 3: I won a Soviet ice hockey cup in 1953, playing in goal.',
  'Guess Who clue 2 of 3: I was an Olympic champion in 1956 and a European champion in 1960.',
  "Guess Who clue 3 of 3: I am still the only goalkeeper to win the men's Ballon d'Or.",
  "The answer: Lev Yashin, the Black Spider. 1963 Ballon d'Or, 5 Soviet league titles and 3 Soviet Cups with Dynamo Moscow. Follow for more."],
 [('Dynamo Moscow: Lev Yashin','https://en.fcdynamo.ru/legend/yashin'),
  ('Lev Ivanovich Yashin | Britannica','https://www.britannica.com/biography/Lev-Ivanovich-Yashin'),
  ("Harry Kane wins 2026 Men's Ballon d'Or | UEFA Champions League | UEFA.com",'https://www.uefa.com/uefachampionsleague/news/02aa-21ec47378e70-b29defb43769-1000--harry-kane-wins-2026-men-s-ballon-d-or/')],
 "Clues are statements, not quotes. Checked that no goalkeeper has won the men's Ballon d'Or since, including 2026 (Harry Kane). \"Black Spider\" chosen over his other nickname \"Black Panther\", used for Eusébio last week.", n_img=4)

# ---- Tue 15 Dec ----
post(15,'1500','This Day in History · No. 012','The Bosman ruling (1995)','thisday-bosman',
 cap('One court ruling changed football transfers. ⚖️',
  ['On this day in 1995, the European Court of Justice ruled for Jean-Marc Bosman. His move from RFC Liège to Dunkerque had collapsed in 1990, after his contract ran out.',
   'From then on, out-of-contract EU players could move to a club in another EU country without a transfer fee. Limits on players from other EU countries went too.'],
  'Did the Bosman ruling make football better or worse?', '#footballhistory #Bosman #transfers #onthisday'),
 ['This Day in History card, Friday 15 December 1995: the Bosman ruling. A contract stamped Expired and a pictogram player dribbling through an open gate.'],
 [('JUDGMENT OF 15. 12. 1995 — CASE C-415/93 - EUR-Lex','https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX:61993CJ0415'),
  ("How Jean-Marc Bosman changed football's transfer system (FIFPRO)",'https://fifpro.org/en/articles/2020/03/how-jean-marc-bosman-changed-footballs-transfer-system')],
 'Weekday checked: Friday 15 December 1995. Scoped to moves between EU countries; the ruling did not end limits on non-EU players.')

post(15,'2000','Stat of the Day · No. 012','91,648 at a women\'s club match','stat-campnou',
 cap("91,648 fans for a women's club match. 🏟️",
  ["Barcelona beat Wolfsburg 5-1 at Camp Nou on 22 April 2022, in the first leg of their Women's Champions League semi-final. It's a record crowd for a women's club match.",
   'Even bigger crowds are credited to the unofficial 1971 World Cup in Mexico.'],
  "What's the biggest crowd you've been part of?", '#footballhistory #womensfootball #FCBarcelona #statoftheday'),
 ["Stat of the Day: 91,648, a record crowd for a women's club match, Barcelona 5–1 Wolfsburg at Camp Nou, 22 April 2022, with pictogram fans."],
 [('Largest attendance at a women\'s football (soccer) club match','https://www.guinnessworldrecords.com/world-records/567892-largest-attendance-at-a-womens-football-soccer-club-match'),
  ('Camp Nou does it again and beats the world record for attendance with 91,648 fans!','https://www.fcbarcelona.com/en/news/2585994/camp-nou-does-it-again-and-beats-the-world-record-for-attendance-with-91648-fans'),
  ("Largest attendance at a women's sporting event",'https://www.guinnessworldrecords.com/world-records/603333-largest-attendance-at-a-womens-sporting-event')],
 'Weekday: Friday 22 April 2022. Deliberately "club match": Guinness lists about 110,000 for the 1971 Mexico v Denmark final, a tournament FIFA did not sanction.')

post(15,'0000','Strange But True','Barbados 4–2 Grenada (1994)','sbt-barbados',
 cap('They scored an own goal on purpose. 🙃',
  ['In a 1994 Caribbean Cup qualifier, Barbados had to beat Grenada by 2 goals. No match could end in a draw, and a golden goal in extra time counted as 2.',
   'Winning only 2-1 with about 3 minutes left, Barbados put the ball into their own net to force extra time.',
   'For the rest of normal time, a 3-2 for either team would send Grenada through. So Grenada tried to score at either end, and Barbados defended both goals. Then Trevor Thorne\'s golden goal made it 4-2.'],
  "What's the strangest competition rule you know?", '#footballhistory #strangebuttrue #Barbados #Grenada'),
 ['Strange But True card: Barbados 4–2 Grenada, 27 January 1994. No draws were allowed. With 3 minutes left Barbados scored a deliberate own goal, then defended both goals until extra time, where Trevor Thorne scored a golden goal that counted double.'],
 [('When Barbados & Grenada both tried to score deliberate own-goals - Planet Football','https://www.planetfootball.com/nostalgia/when-barbados-grenada-both-tried-to-score-deliberate-own-goals'),
  ('Barbados 4–2 Grenada (Wikipedia, cross-check)','https://en.wikipedia.org/wiki/Barbados_4%E2%80%932_Grenada'),
  ('Snopes: the Barbados v Grenada own goal','https://www.snopes.com/sports/soccer/barbados.asp'),
  ('CLASSIC GAMES: BARBADOS V GRENADA, JANUARY 1994','https://somegreengrassandaball.wordpress.com/2019/01/02/classic-games-barbados-v-grenada-january-1994/')],
 'Weekday: Thursday 27 January 1994. The organisers required a winner in every match; with no goal in extra time it would have gone to penalties. No official source found, only media, reference and fan ones. "About 3 minutes left" follows two sources (one says the last five minutes). Sources differ on who scored to make it 2-1, so the post does not say.')

# ---- Wed 16 Dec ----
post(16,'1500','This Day in History · No. 013','Club América win their 13th title (2018)','thisday-america',
 cap('Two goals, and América had title number 13. 🦅',
  ['On this day in 2018, Club América beat Cruz Azul 2-0 at the Estadio Azteca, after a 0-0 first leg. Edson Álvarez scored both goals.',
   "It gave América their 13th Mexican league title."],
  "What's the fiercest final your club has played?", '#footballhistory #ClubAmerica #LigaMX #onthisday'),
 ['This Day in History card, Sunday 16 December 2018: América win title number 13. A scoreboard shows América 2, Cruz Azul 0, beside a pictogram player heading the ball into a goal.'],
 [('Club America achieve historic 13th title as Cruz Azul curse continues - ESPN','https://africa.espn.com/football/blog/the-match/60/post/3727849/edson-alvarez-gives-club-america-a-13th-title-as-cruz-azul-curse-continues'),
  ('Liga MX: America wins at Cruz Azul to capture Apertura title - NBC Sports','https://nbcsports.com/soccer/news/liga-mx-america-wins-at-cruz-azul-to-capture-apertura-title'),
  ('Club America Wins 13th Liga MX Title, Claims Apertura on Edson Alvarez\'s Brace','https://www.si.com/soccer/2018/12/16/edson-alvarez-brace-gives-club-america-apertura-title-over-cruz-azul')],
 'Weekday checked: Sunday 16 December 2018. Goal minutes differ between sources, so none are given. América have won more titles since, so the post only says it was their 13th.')

post(16,'2000','Stat of the Day · No. 013','Hakan Şükür\'s 11-second World Cup goal','stat-sukur',
 cap('A World Cup goal after 11 seconds. ⏱️',
  ["Hakan Şükür scored for Turkey after 10.8 seconds against South Korea on 29 June 2002, and Turkey won the third-place match 3-2. Nobody has scored faster at a men's World Cup."],
  "What's the quickest goal you've seen live?", '#footballhistory #HakanSukur #worldcup #statoftheday'),
 ['Stat of the Day: 11 seconds, the fastest World Cup goal, scored by Hakan Şükür for Turkey against South Korea in 2002, with a pictogram striker.'],
 [('Fastest goal in a football (soccer) FIFA World Cup match','https://www.guinnessworldrecords.com/world-records/fastest-goal-in-a-football-(soccer)-fifa-world-cup-match'),
  ('Today: Turkey striker Hakan Şükür and the fastest World Cup goal of all time','https://www.guinnessworldrecords.com/news/2014/6/world-cup-rewind-hakan-şuekuer-scores-the-tournament’s-fastest-ever-goal-57884/'),
  ("What is the fastest goal in World Cup history? Hakan Şükür's record that still stands",'https://www.beinsports.com/en-us/soccer/fifa-world-cup-2026/articles/what-is-the-fastest-goal-in-world-cup-history-hakan-%C3%BCk%C3%BCr-s-record-that-still-stands-2026-06-24')],
 'Weekday: Saturday 29 June 2002. Record stands after 2026. Your call: Şükür is a politically divisive figure in Turkey since his football career; the post is only about the goal.')

post(16,'0000','Quiz · reel, 14 seconds','Who won the 1982 European Cup? (Aston Villa)','quiz-1982-european-cup',
 cap('A, B, C or D? Comment before the reveal. ⚽',
  ['Who won the European Cup in 1982? No googling!', 'A) Liverpool\nB) Aston Villa\nC) Bayern Munich\nD) Anderlecht'],
  'Comment your answer, then watch for the reveal.', '#footballhistory #footballquiz #europeancup #quiz'),
 ['Quiz video: Who won the European Cup in 1982? A Liverpool, B Aston Villa, C Bayern Munich, D Anderlecht. A countdown, then the answer: B, Aston Villa, 1–0 against Bayern Munich in Rotterdam.'],
 [('1981/82: Withe brings Villa glory | UEFA Champions League','https://www.uefa.com/uefachampionsleague/news/0254-0d7b1e154752-f2cfb521c62d-1000--1981-82-withe-brings-villa-glory/'),
  ('40 years on: Villa conquer Bayern Munich to win the European Cup','https://www.avfc.co.uk/news/2022/may/26/40-years-on--villa-topple-bayern-munich-to-win-the-european-cup'),
  ('Nigel Spink: The night the novice goalkeeper became an Aston Villa legend','https://www.expressandstar.com/sport/football/aston-villa/2017/05/26/nigel-spink-the-night-the-novice-goalkeeper-became-an-aston-villa-legend')],
 'Weekday checked: Wednesday 26 May 1982. Answer is B this week (it was C last week). Same approved audio and timings.', ext='mp4')

# ---- Thu 17 Dec ----
post(17,'1500','This Day in History · No. 014','Hearts end Celtic\'s 69-game unbeaten run (2017)','thisday-hearts',
 cap('69 unbeaten. Then came Tynecastle. ⚽',
  ['On this day in 2017, Hearts beat Celtic 4-0. 16-year-old Harry Cochrane scored first, Kyle Lafferty added the second and Milinković scored 2.',
   "It ended Celtic's domestic unbeaten run, which went back to May 2016 and is widely cited as a British record."],
  "What's the best streak-ending result you've seen?", '#footballhistory #Hearts #Celtic #onthisday'),
 ['This Day in History card, Sunday 17 December 2017: Hearts end the run. A scoreboard shows Hearts 4, Celtic 0, beside a pictogram player celebrating.'],
 [("Celtic's 69-match unbeaten run ends with Hearts thrashing",'https://fourfourtwo.com/news/celtics-69-match-unbeaten-run-ends-hearts-thrashing'),
  ('Hearts 4-0 Celtic (Dec 17, 2017) Game Analysis - ESPN','https://www.espn.com/soccer/report/_/gameId/485791'),
  ("Celtic's record unbeaten run ends at 69 matches - NBC Sports",'https://www.nbcsports.com/soccer/news/celtics-record-unbeaten-run-ends-at-69-matches'),
  ("Global benchmarks and British bests: All the records Celtic broke or set during their latest nine-title era",'https://www.scotsman.com/sport/football/celtic/global-benchmarks-and-british-bests-all-the-records-celtic-broke-or-set-during-their-latest-nine-title-era-3158797')],
 'Weekday checked: Sunday 17 December 2017. Sources give Milinković different first names, so surname only. "Widely cited as a British record": no 2026 confirmation found.')

post(17,'2000','Stat of the Day · No. 014','Neymar\'s €222m transfer','stat-neymar',
 cap('€222 million for one player. 💶',
  ['Paris Saint-Germain paid Barcelona €222m for Neymar in August 2017. As of December 2026, no single transfer fee has beaten it.'],
  'Was any player ever worth that much?', '#footballhistory #Neymar #transfers #statoftheday'),
 ['Stat of the Day: 222 million euros, the fee Paris Saint-Germain paid Barcelona for Neymar in 2017. Bars compare it with the next highest fee, 180 million euros for Mbappé.'],
 [('Most expensive football player (soccer player), single transfer','https://www.guinnessworldrecords.com/world-records/most-expensive-football-player-soccer-player-single-transfer'),
  ('What are the most expensive transfers of all time? The 50 highest fees in history','https://www.footballtransfers.com/us/transfer-news/uk-premier-league/2026/11/what-are-the-most-expensive-transfers-of-all-time-the-50-highest-fees-in-history')],
 'Record stands as of December 2026. Euros used because sterling conversions differ. Barcelona also appear two days earlier (post 14).')

post(17,'0000','Origin Story','How Villarreal became the Yellow Submarine','origin-villarreal',
 cap('Why are Villarreal the Yellow Submarine? 💛',
  ['The yellow came first. In 1947 the club wanted new white shirts, but the shop in Valencia only had enough in yellow.',
   "Then, in 1967, as the club rose into Spain's third tier, fans played a version of the Beatles' Yellow Submarine on a record player behind a goal. The nickname stuck."],
  'Which club nickname has the best story?', '#footballhistory #Villarreal #LaLiga #originstory'),
 ['Slide 1 of 3: a yellow football shirt and a record, with the line Villarreal became the Yellow Submarine thanks to a record player.',
  'Slide 2 of 3: 1947. The club wanted white shirts but the shop in Valencia only had enough yellow ones.',
  'Slide 3 of 3: 1967. Fans played Yellow Submarine on a record player behind a goal, and the nickname stuck. Follow for more.'],
 [('Why Villarreal are known as the Yellow Submarine (UEFA)','https://www.uefa.com/uefachampionsleague/news/022c-0e9411486b94-bad6e1e8997f-1000--why-villarreal-are-known-as-the-yellow-submarine/'),
  ("Why are Villarreal called 'Yellow submarine'? | LALIGA",'https://www.laliga.com/en-GB/news/why-are-villarreal-called-yellow-submarine'),
  ("1967/68: The 'Yellow Submarine' nickname is Born (Villarreal CF)",'https://villarrealcf.es/en/?p=63783'),
  ('The colour: how yellow came into our lives (Villarreal CF)','https://villarrealcf.es/en/?p=267447')],
 'Sources differ on whether 1967 was the promotion itself or the season of the push, so "rose into". LALIGA says the version played was a Spanish cover. The two club pages did not load their text; UEFA and LALIGA carry the facts. No lyrics or song audio used.', n_img=3)

# ---- Fri 18 Dec ----
post(18,'1500','This Day in History · No. 015','The 2022 World Cup final','thisday-final2022',
 cap('3-3, then penalties. What a final. 🏆',
  ['On this day in 2022, Argentina and France drew 3-3 in Lusail, and Argentina won 4-2 on penalties to become world champions.',
   "Kylian Mbappé scored a hat-trick, only the second in a men's World Cup final after Geoff Hurst in 1966. 2 of his goals came 97 seconds apart."],
  'Is it the best World Cup final ever?', '#footballhistory #worldcup #Argentina #onthisday'),
 ['This Day in History card, Sunday 18 December 2022: Argentina win a final for the ages. A scoreboard shows Argentina 3, France 3, penalties 4–2, beside a pictogram keeper diving to stop a penalty.'],
 [('Mbappé electrifies in World Cup epic, ends up on losing side | FOX Sports','https://www.foxsports.com/articles/soccer/mbappe-electrifies-in-world-cup-epic-ends-up-on-losing-side'),
  ('Most goals by a player in a FIFA World Cup Final | Guinness World Records','https://guinnessworldrecords.com/world-records/481393-most-goals-by-a-football-soccer-player-in-a-fifa-world-cup-final'),
  ('Which players have scored a hat trick in the World Cup? - ESPN','https://www.espn.com/soccer/story/_/id/48780088/which-players-scored-hat-trick-world-cup'),
  ('Spain battle past 10-man Argentina 1-0 in extra time to win 2026 World Cup','https://www.aljazeera.com/sports/2026/7/19/spain-battle-past-10-man-argentina-1-0-in-extra-time-to-win-2026-world-cup')],
 'Weekday checked: Sunday 18 December 2022. The 2026 final had no hat-trick, so "only the second" still holds.')

post(18,'2000','Stat of the Day · No. 015','Haaland: 36 Premier League goals in a season','stat-haaland',
 cap('36 Premier League goals in one season. ⚽',
  ["Erling Haaland scored them for Manchester City in 2022-23, his first season in England. It's still the most in a Premier League season."],
  'Will anyone ever reach 40?', '#footballhistory #Haaland #PremierLeague #statoftheday'),
 ['Stat of the Day: 36 goals, the most in a Premier League season, Erling Haaland of Manchester City, 2022–23, with a pictogram striker.'],
 [('Most goals by a football (soccer) player in an English Premier League season (38 games)','https://www.guinnessworldrecords.com/world-records/523344-most-goals-by-a-football-soccer-player-in-an-english-premier-league-season-38'),
  ('Which Premier League records were set in 2022/23?','https://premierleague.com/news/3494723'),
  ('Haaland sets Premier League goal record as Manchester City go top','https://www.aljazeera.com/sports/2023/5/4/haaland-sets-premier-league-goal-record-as-manchester-city-go-top')],
 'Record stands today. Worded "Premier League", not "English top flight". Manchester City also feature in post 10, four days earlier.')

post(18,'0000','Then vs Now','Women\'s World Cup: 1991 v 2023','thenvsnow-womens',
 cap("The first Women's World Cup had 12 teams. 🌍",
  ['China 1991: 12 teams, 26 matches, 99 goals and about 510,000 fans. Australia and New Zealand 2023: 32 teams, 64 matches, 164 goals and nearly 2 million fans.',
   '1991 averaged 3.81 goals a game, even with 80-minute matches. 2023 averaged 2.56.'],
  "Which Women's World Cup moment stays with you?", '#footballhistory #womensfootball #FIFAWWC #thenvsnow'),
 ["Then vs Now: the Women's World Cup, China 1991 against Australia and New Zealand 2023. Teams 12 to 32, matches 26 to 64, goals 99 to 164, attendance about 510,000 to nearly 2 million, goals per game 3.81 to 2.56."],
 [('FIFA Women\'s World Cup 2023 tournament recap','https://inside.fifa.com/en/tournament-organisation/fifa-womens-world-cup-2023-tournament-recap'),
  ('A milestone for women\'s football (FIFA Museum)','https://editorial.fifamuseum.com/en/read/1991-the-first-women-s-world-cup/'),
  ('The most competitive FIFA Women\'s World Cup ever','https://www.fifatrainingcentre.com/en/game/tournaments/fifa-womens-world-cup/2023/post-tournament-analysis/the-most-competitive-fifa-womens-world-cup-ever.php'),
  ("Women's World Cup 2023 in numbers",'https://www.90min.com/posts/womens-world-cup-2023-in-numbers'),
  ('1991 FIFA Women\'s World Cup (Wikipedia, cross-check)','https://en.wikipedia.org/wiki/1991_FIFA_Women%27s_World_Cup')],
 'Hedge: the 1991 goals and attendance come from Wikipedia only (FIFA\'s 1991 page did not load), so the crowd is worded "about 510,000".')

# ---- Sat 19 Dec ----
post(19,'1500','This Day in History · No. 016','Aldo Poy\'s diving header, "La palomita" (1971)','thisday-palomita',
 cap('A diving header still celebrated today. 🕊️',
  ["On this day in 1971, Aldo Poy's diving header gave Rosario Central a 1-0 win over great rivals Newell's Old Boys in a semi-final in Buenos Aires. Central went on to win their first professional league title.",
   'The goal is known as la palomita, and some fans still re-stage it every December.'],
  'Which goal does your club still celebrate?', '#footballhistory #RosarioCentral #Argentina #onthisday'),
 ["This Day in History card, Sunday 19 December 1971: La palomita. A pictogram player dives to head the ball towards a distant goal, beside the score Rosario Central 1, Newell's 0."],
 [('La palomita de Poy: el vuelo eterno que definió la identidad de Rosario Central en el Monumental','https://www.perfil.com/noticias/deportes/la-palomita-de-poy-el-vuelo-eterno-que-definio-la-identidad-de-rosario-central-en-el-monumental-a35.phtml'),
  ('El gol de palomita de Poy se sigue festejando después de medio siglo','https://442.perfil.com/noticias/futbol/el-gol-de-palomita-de-poy-se-sigue-festejando-despues-de-medio-siglo.phtml'),
  ('Los años 70, el inicio de la gloria de Central','https://www.lacapital.com.ar/c10167579')],
 'Weekday checked: Sunday 19 December 1971 (Nacional semi-final at River Plate\'s Monumental). "First professional" title: the club had amateur-era titles. Spanish-language sources. In the final re-check only the Perfil pages were loaded.')

post(19,'2000','Stat of the Day · No. 016','Lewandowski: 5 goals in under 9 minutes','stat-lewandowski',
 cap('5 goals in under 9 minutes. As a sub. ⚽',
  ["On 22 September 2015, Robert Lewandowski came on at half-time and scored 5 in 8 minutes and 59 seconds as Bayern beat Wolfsburg 5-1. It's still the fastest 5-goal haul by one player in the Bundesliga."],
  "What's the best substitute display you've seen?", '#footballhistory #Lewandowski #Bundesliga #statoftheday'),
 ['Stat of the Day: 5 goals in 8 minutes 59 seconds by Robert Lewandowski as a substitute, Bayern 5–1 Wolfsburg, 2015, with a pictogram player celebrating.'],
 [('Fastest five goals in a Bundesliga football (soccer) match by an individual','https://www.guinnessworldrecords.com/world-records/407582-fastest-five-goals-in-a-bundesliga-football-soccer-match-by-an-individual'),
  ('Bayern Munich hotshot Robert Lewandowski nets four Guinness World Records titles for goal scoring spree','https://www.guinnessworldrecords.com/news/2015/11/bayern-munich-hotshot-robert-lewandowski-nets-four-guinness-world-records-titles-407863'),
  ("Five for Bayern's Lewandowski: records, reaction (UEFA)",'https://uefa.com/uefachampionsleague/news/0253-0d804e4ec27a-381de5b16e26-1000--five-for-bayern-s-lewandowski-records-reaction')],
 'Weekday: Tuesday 22 September 2015. Guinness still lists it as a Bundesliga record (not a world record).')

post(19,'0000','Did You Know?','Denmark, late entrants who won Euro 92','dyk-denmark92',
 cap("Denmark didn't qualify. Then they won it. 🏆",
  ['Denmark replaced Yugoslavia at Euro 92, after UN sanctions, with about 10 days\' notice.',
   'They beat France in the group, knocked out the Netherlands on penalties and beat Germany 2-0 in the final.'],
  "What's your favourite underdog story?", '#footballhistory #Euro92 #Denmark #didyouknow'),
 ["Slide 1 of 3: a pictogram player lifting a gold trophy, with the line Denmark didn't qualify for Euro 92. They won it.",
  'Slide 2 of 3: the route. 0–0 England, 0–1 Sweden, 2–1 France, then the Netherlands beaten 5–4 on penalties.',
  'Slide 3 of 3: the final in Gothenburg, Denmark 2, Germany 0, goals by John Jensen and Kim Vilfort. Follow for more.'],
 [('Denmark stun Germany to complete EURO fairy tale','https://www.uefa.com/uefaeuro/history/news/0253-0d7bc692e3d2-0b7c36b7c615-1000--denmark-stun-germany-to-complete-euro-fairy-tale/'),
  ('Schmeichel helps Denmark down Netherlands in EURO 1992 semi-finals','https://uefa.com/uefaeuro/history/news/0253-0d7b304421ec-0ee876f51d67-1000--schmeichel-helps-denmark-down-netherlands-in-euro-1992-s'),
  ('EURO 1992: All you need to know | UEFA.com','https://www.uefa.com/uefaeuro/history/news/025a-0eb91faf9bf0-942d69c5a0a8-1000--uefaeuro1992-all-you-need-to-know/'),
  ('Danmarks sejr ved EM i fodbold for mænd i 1992 (lex.dk)','https://lex.dk/Danmarks_sejr_ved_EM_i_fodbold_for_m%C3%A6nd_i_1992')],
 'Final: Friday 26 June 1992. "About 10 days": sources differ on the exact notice. The "players came off the beach" story is left out.', n_img=3)

# ---- Sun 20 Dec ----
post(20,'1500','This Day in History · No. 017','Vasco come back from 3–0 down (2000)','thisday-vasco',
 cap('3-0 down at half-time. Vasco won 4-3. 🔥',
  ['On this day in 2000, Vasco da Gama came back against Palmeiras, away from home, in the deciding match of the Copa Mercosur final.',
   'Romário scored a hat-trick, including the winner in stoppage time, and Juninho Paulista got the other. Vasco even finished with 10 men.'],
  "What's the greatest comeback you've ever watched?", '#footballhistory #Vasco #Romario #onthisday'),
 ['This Day in History card, Wednesday 20 December 2000: the comeback. Two scoreboards show half-time Palmeiras 3, Vasco 0, and full-time Palmeiras 3, Vasco 4.'],
 [('Campeão da Copa Mercosul de 2000','https://netvasco.com.br/historia/decisoes/Sumula20001220.html'),
  ('VIRADA DO SÉCULO COMPLETA 25 ANOS | NETVASCO','https://www.netvasco.com.br/n/375329/virada-do-seculo-completa-25-anos'),
  ('Maiores viradas do Vasco da Gama na história (Lance)','https://www.lance.com.br/lancepedia/maiores-viradas-do-vasco.html'),
  ('O dia em que o vascaíno lembrou-se de sempre acreditar, e o palmeirense, de como chorar (Trivela)','https://trivela.com.br/brasil/o-dia-em-que-o-vascaino-lembrou-se-de-sempre-acreditar-e-o-palmeirense-de-como-chorar/')],
 'Weekday checked: Wednesday 20 December 2000. NetVasco is a Vasco fan site; Lance and Trivela back up the story. The red card came late (77th minute, at 3-2).')

post(20,'2000','Stat of the Day · No. 017','Mourinho: 150 home league games unbeaten','stat-mourinho',
 cap('150 home league games without defeat. 🔒',
  ["From 2002 to 2011, José Mourinho's teams went 150 home league matches unbeaten: 125 wins and 25 draws with Porto, Chelsea, Inter and Real Madrid. Guinness recognised the run as a record.",
   'Sporting Gijón finally ended it with a 1-0 win at the Bernabéu.'],
  'Which manager would you back to stay unbeaten at home?', '#footballhistory #Mourinho #managers #statoftheday'),
 ['Stat of the Day: 150 home league matches unbeaten, José Mourinho, 2002 to 2011. Bars show Porto 38, Chelsea 60, Inter 38 and Real Madrid 14.'],
 [('A SPECIAL HONOUR FOR JOSÉ MOURINHO','https://footballwriters.co.uk/news/a-special-honour-for-jose-mourinho/'),
  ("Jose Mourinho's Unbeaten Home Record Ends as Sporting Gijon Beat Real Madrid",'https://bleacherreport.com/articles/652879-jose-mourinhos-unbeaten-home-record-ends-as-sporting-gijon-beat-real-madrid'),
  ('Barça soar ahead after Sporting stun Madrid (UEFA, says 151)','https://uefa.com/news-media/news/01f0-0e77a8c7aafe-5549de92703a-1000--barca-soar-ahead-after-sporting-stun-madrid')],
 'Disputed number: UEFA and beIN say 151; the club-by-club split adds to 150, which is also the figure reported as Guinness\'s. Ended Saturday 2 April 2011.')

post(20,'0000','The Streets Won\'t Forget','Zambia, African champions 2012','streets-zambia',
 cap('19 years later, Zambia won in Libreville. 🇿🇲',
  ["In April 1993, a plane carrying Zambia's national team crashed shortly after taking off from Libreville, Gabon. All 30 people on board died, including 18 players. Kalusha Bwalya, travelling separately, was not on it.",
   'In February 2012, Zambia reached the Africa Cup of Nations final in that same city. Days before it, the squad laid flowers on a beach near the airport.',
   'They drew 0-0 with Ivory Coast and won 8-7 on penalties. Stoppila Sunzu scored the winning kick. Bwalya, by then president of Zambia\'s football association, was there to see it.'],
  'Which win meant far more than a trophy?', '#footballhistory #Zambia #AFCON #footballstories', streets=True),
 ["The Streets Won't Forget poster: pictogram figures standing at the water's edge at sunset, with flowers on the sand. Zambia, champions of Africa 2012, 19 years on.",
  'Slide 2 of 2: Zambia remembered the 30 people lost in 1993, then won the 2012 Africa Cup of Nations final in Libreville, 8–7 on penalties against Ivory Coast. Follow for more.'],
 [('Tragedy spurs fairytale story for Zambia (FIFA)','https://inside.fifa.com/en/news/tragedy-spurs-fairytale-story-for-zambia-2064751'),
  ('Zambia return to honour crash victims','https://www.capitalfm.co.ke/sports/2012/02/10/after-19-years-zambia-return-to-honour-crash-victims/'),
  ('A fairytale ending for champions Zambia | Al Jazeera','https://www.aljazeera.com/news/2012/2/12/a-fairytale-ending-for-champions-zambia'),
  ('Bwalya finally lifts African Cup as FA president','https://www.foxsports.com/stories/soccer/bwalya-finally-lifts-african-cup-as-fa-president'),
  ('Tragedy to glory: Remembering Zambia’s touching AFCON triumph','https://www.planetfootball.com/nostalgia/zambia-afcon-africa-cup-of-nations-2012-winners-tragedy-mweene-katongo')],
 'Your call: this story includes the 1993 air crash. It is told respectfully, with no crash imagery. Crash: Tuesday 27 April 1993; final: Sunday 12 February 2012. Worded "30 people, including 18 players" because sources count passengers and crew differently.', media=['streets-zambia-poster','streets-zambia-card'], n_img=2)
assert len(P) == 30
