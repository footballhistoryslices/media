import html
e = html.escape

def W(day, t, third=None):
    ny = {'15:00': '08:00', '20:00': '13:00', '00:00': '17:00'}[t]
    lon = {'15:00': '13:00', '20:00': '18:00', '00:00': '22:00'}[t]
    s = f'{day} · {t} (Iași) · {lon} London · {ny} New York'
    if third:
        s = f'{day} · 00:00 (Iași), {third} third slot · 22:00 London · 17:00 New York'
    return s

posts = [
 dict(n=1, when=W('Sun 6 Dec', '00:00', "Saturday's"), series='Then vs Now', imgs=['29_thenvsnow'],
  alts=['Chart comparing the 1930 and 2026 World Cups. Teams: 13 and 48. Matches: 18 and 104. Goals: 70 and 308. Goals per game: 3.89 and 2.96.'],
  cap="The 1930 World Cup out-scored 2026. Per game. ⚽\n\nUruguay 1930 had 13 teams, 18 matches and 70 goals. USA, Canada and Mexico 2026 had 48 teams, 104 matches and a record 308 goals.\n\nBut the first World Cup averaged 3.89 goals a game. 2026 averaged 2.96.\n\nWhich tournament would you rather have watched?\n\n#footballhistory #worldcup #thenvsnow #football",
  src=[('FIFA: World Cup 2026 records (308 goals, 2.96 a game, 104 matches)', 'https://inside.fifa.com/news/gianni-infantino-world-cup-2026-reaction-records'), ('Al Jazeera: 2026 World Cup in numbers', 'https://www.aljazeera.com/news/2026/7/21/who-scored-the-most-goals-kept-clean-sheets-made-assists-fifa-world-cup-yellow-cards-saves'), ('ESPN: World Cup history, 1930 (13 teams, 70 goals, 3.89)', 'https://www.espn.co.uk/football/story/_/id/37363905/1930'), ('The Analyst: 2026 World Cup summed up', 'https://theanalyst.com/?p=253539')],
  note='Uses 2026 figures, since that tournament has now been played. Goals per game shown as 3.89 and 2.96, the figures FIFA and ESPN print. The 1930 team count (13) and match count (18) come from ESPN and Wikipedia.'),
 dict(n=2, when=W('Sun 6 Dec', '15:00'), series='This Day in History · No. 003', imgs=['09_thisday_liverpool'],
  alts=['Newspaper-style card: Liverpool thrash Keegan\'s Hamburg, Tuesday 6 December 1977. A scoreboard reads Liverpool 6, Hamburg 0 beside a celebrating pictogram figure.'],
  cap="Keegan came back to Anfield. Liverpool hit six. ⚽\n\nOn this day in 1977, Liverpool beat Hamburg 6-0 at Anfield in the second leg of the European Super Cup. Terry McDermott scored a hat-trick, the first in a UEFA Super Cup final. Phil Thompson, David Fairclough and Kenny Dalglish got the rest.\n\nHamburg's star was Kevin Keegan, who had left Liverpool earlier that year. Liverpool won 7-1 on aggregate.\n\nWhere does this rank among Anfield's big European nights?\n\n#footballhistory #LFC #SuperCup #onthisday",
  src=[('UEFA.com: 1977 Super Cup, McDermott treble', 'https://www.uefa.com/uefasupercup/history/1977'), ('DFB Datencenter: match record', 'https://datencenter.dfb.de/datencenter/supercup/1977/0/fc-liverpool-hamburger-sv-2206357'), ('LFC History: Tuesday 6 December 1977', 'https://lfchistory.net/games/1005'), ('Liverpool FC: UEFA Super Cup honours', 'https://www.liverpoolfc.com/history/honours/uefa-super-cup')],
  note='Weekday checked: Tuesday 6 December 1977. Sources disagree by a minute on McDermott\'s second and third goals (56th and 57th or 58th), so the card gives no minutes for them.'),
 dict(n=3, when=W('Sun 6 Dec', '20:00'), series='Stat of the Day · No. 003', imgs=['14_stat_bayern'],
  alts=['Stat card: 11 Bundesliga titles in a row for Bayern Munich, 2013 to 2023. A bar compares Juventus with 9 in Serie A, 2012 to 2020. A pictogram figure lifts a gold trophy.'],
  cap="11 Bundesliga titles in a row. Then it stopped. 🏆\n\nBayern Munich won every Bundesliga title from 2013 to 2023, the longest run of dominance in Europe's top leagues. Juventus won 9 in a row in Serie A between 2012 and 2020.\n\nBayer Leverkusen finally ended it in 2024.\n\nCould any club do that again?\n\n#footballhistory #bayernmunich #bundesliga #statoftheday",
  src=[('Bundesliga.com: the story of Bayern\'s 11-year reign', 'https://www.bundesliga.com/en/bundesliga/news/story-of-bayern-munich-record-breaking-11-year-reign-as-bundesliga-champions-27081'), ('FC Bayern: congratulating Leverkusen, end of the 11-title run', 'https://fcbayern.com/en/news/2024/04/fc-bayern-congratulates-bayer-04-leverkusen-on-title'), ('Juventus.com: nine consecutive titles, 2011/12 to 2019/20', 'https://www.juventus.com/en/news/articles/13-seasons-of-records'), ('Guinness World Records: Juventus, nine in a row', 'https://www.guinnessworldrecords.com/world-records/85317-most-wins-of-the-top-division-in-italian-football-soccer')],
  note='Seasons are shown by the year the title was won (2012–13 to 2022–23 is "2013 to 2023"). The card does not mention that Bayern won the title again in 2024–25.'),
 dict(n=4, when=W('Mon 7 Dec', '00:00', "Sunday's"), series='The Streets Won\'t Forget · 2 slides', imgs=['20_streets_poster', '21_streets_card'],
  alts=['Poster: four penalties, four saves. Helmuth Duckadam, the Hero of Seville. A goalkeeper pictogram dives in front of a setting sun. Seville, 7 May 1986, Steaua 0-0 Barcelona, 2-0 on penalties.', 'Story card: Helmuth Duckadam saved four Barcelona penalties, taken by Alexanko, Pedraza, Pichi Alonso and Marcos. Steaua became Eastern Europe\'s first champions of Europe. It was his last game at the top level.'],
  cap="Four penalties. Four saves. One night in Seville. 🧤\n\nOn 7 May 1986, Steaua București and Barcelona drew 0-0 in the European Cup final. Barcelona were the favourites, and Steaua missed their first two penalties in the shootout.\n\nHelmuth Duckadam saved all four of Barcelona's: Alexanko, Pedraza, Pichi Alonso and Marcos. Steaua won 2-0 and took the trophy to Eastern Europe for the first time.\n\nHe was 27. It was his last game at the top level. Helmuth Duckadam died in December 2024, aged 65.\n\nTell us a goalkeeper performance you'll never forget.\n\nThe streets won't forget.\n\n#footballhistory #EuropeanCup #Steaua #goalkeeper",
  src=[('UEFA.com: Steaua\'s historic triumph', 'https://uefa.com/uefachampionsleague/news/021f-0e8fb376db2f-f8e3d6fb09ab-1000--legendary-moments-steaua-s-historic-triumph'), ('UEFA.com: Romanian football mourns Duckadam', 'https://uefa.com/news-media/news/0294-1c7af2511906-5a1bd77ae860-1000--romanian-football-mourns-goalkeeping-hero-duckadam'), ('FourFourTwo: "it was my last ever game"', 'https://www.fourfourtwo.com/features/what-happened-helmuth-duckadam-i-saved-four-penalties-win-european-cup-it-was-my-last-ever'), ('Wikipedia: 1986 European Cup final (cross-check: names and order)', 'https://en.wikipedia.org/wiki/1986_European_Cup_final')],
  note='Weekday checked: Wednesday 7 May 1986. Duckadam died in December 2024, so the caption says so plainly and keeps the tone respectful. The keeper\'s head is now raised and in line with the dive. Short story caption kept (you can make Sundays longer when a story needs it). Slide 2 now ends with a follow button.'),
 dict(n=5, when=W('Mon 7 Dec', '15:00'), series='This Day in History · No. 004', imgs=['10_thisday_arsenal55'],
  alts=['Newspaper-style card: Arsenal\'s scoring streak ends at 55, Saturday 7 December 2002. A tally of 55 marks, five-bar gates, under the line 55 league games in a row with a goal.'],
  cap="Arsenal scored in 55 league games in a row. ⚽\n\nOn this day in 2002, a 2-0 defeat at Old Trafford ended the longest scoring run in Premier League history. Arsenal had scored in every league game since May 2001, including the whole of the 2001-02 title-winning season.\n\nIt cut their lead at the top to two points.\n\nCould any team match 55 today?\n\n#footballhistory #Arsenal #PremierLeague #onthisday",
  src=[('UEFA.com: weekend round-up, 9 December 2002', 'https://www.uefa.com/insideuefa/news/newsid=45624.html'), ('11v11: Manchester United v Arsenal, 7 December 2002', 'https://www.11v11.com/matches/manchester-united-v-arsenal-07-december-2002-14548/'), ('The Analyst: longest Premier League scoring streaks', 'https://theanalyst.com/articles/longest-premier-league-scoring-streaks-teams/'), ('Footballsite: Arsenal\'s 55', 'https://www.footballsite.co.uk/History/Arsenal\'s%2055.htm')],
  note='Weekday checked: Saturday 7 December 2002. Arsenal also featured in Friday\'s launch post (Arsenal v Spurs, 1909), three days earlier. Tell me if you want this swapped for another club.'),
 dict(n=6, when=W('Mon 7 Dec', '20:00'), series='Stat of the Day · No. 004', imgs=['15_stat_pele'],
  alts=['Stat card: 17 years old, World Cup winner. Pelé, Brazil, Sweden 1958, 17 years 249 days. A pictogram figure dribbles a ball.'],
  cap="17 years old. World Cup winner. Still the youngest. 🏆\n\nPelé was 17 years and 249 days old when Brazil won the 1958 World Cup, and he scored twice in the final. The next youngest is Ronaldo, at 17 years and 298 days, in Brazil's 1994 squad. He didn't play a minute.\n\nWho's the best teenager you've seen at a World Cup?\n\n#footballhistory #Pele #worldcup #statoftheday",
  src=[('Guinness World Records: youngest World Cup winner', 'https://guinnessworldrecords.com/world-records/112330-youngest-winner-of-the-football-soccer-fifa-world-cup'), ('ESPN: youngest and oldest World Cup winners', 'https://africa.espn.com/football/story/_/id/48912587/who-youngest-oldest-fifa-world-cup-winners'), ('Guinness World Records: youngest scorer in a final', 'https://guinnessworldrecords.com/world-records/112332-youngest-player-to-score-in-a-football-soccer-fifa-world-cup-final'), ('Fox Sports: how old were Pelé, Maradona, Messi', 'https://amp.foxsports.com/stories/soccer/lamine-yamal-reaches-world-cup-final-19-how-old-were-pele-maradona-messi')],
  note='Checked against the 2026 World Cup: the youngest 2026 winner (Lamine Yamal, 19) does not threaten the record. Age is as of the final.'),
 dict(n=7, when=W('Tue 8 Dec', '00:00', "Monday's"), series='Guess Who? · 4-slide carousel', imgs=['22_guess_1', '23_guess_2', '24_guess_3', '25_guess_4'],
  alts=['Guess Who? slide 1 of 4. Clue 1: I grew up playing football barefoot, with a ball made of stuffed socks. A mystery pictogram has a question mark for a head.', 'Guess Who? slide 2 of 4. Clue 2: I won the Ballon d\'Or in 1965.', 'Guess Who? slide 3 of 4. Clue 3: I scored four goals in a World Cup quarter-final against North Korea.', 'Answer slide: Eusébio, the Black Panther. 9 goals at the 1966 World Cup, the 1965 Ballon d\'Or with Benfica, and 11 league titles with Benfica.'],
  cap="Three clues, one legend. Guess after each one. ⚽\n\nNo googling! Swipe through the clues, hardest first. Comment your guess after each one, then swipe to the answer.\n\nWho is it?\n\n#footballhistory #guesswho #football #legends",
  src=[('UEFA.com: Eusébio da Silva Ferreira, 1942–2014', 'https://uefa.com/news-media/news/0211-0f8a35876e14-1dd0d4511a73-1000--eusebio-da-silva-ferreira-1942-2014'), ('ESPN: all-time top 20, Eusébio', 'https://www.espn.com/soccer/story/_/id/37372612/no20-eusebio'), ('The FA: Eusébio at the 1966 World Cup', 'https://www.thefa.com/news/2016/May/30/eusebio-020615'), ('FourFourTwo: 1966 profile (barefoot, stuffed socks)', 'https://www.pressreader.com/australia/fourfourtwo/20180501/282265256004716'), ('UEFA.com: Benfica\'s century of success (11 league titles)', 'https://www.uefa.com/news-media/news/019a-0e6acd549833-74fb4b70b4ee-1000--benfica-s-century-of-success')],
  note='The clues are written as statements, not as quotes, so nothing is put in his mouth. The childhood clue rests on one source (FourFourTwo). "9 goals", "1965 Ballon d\'Or" and "11 league titles" each have two or more sources. "Black Panther" is his most common nickname; "Black Pearl" is also used.'),
 dict(n=8, when=W('Tue 8 Dec', '15:00'), series='This Day in History · No. 005', imgs=['11_thisday_laws1863'],
  alts=['Newspaper-style card: football gets its first rules, Tuesday 8 December 1863. A page titled Laws of the Game beside the number 13 and a football.'],
  cap="On this day in 1863, football got its rulebook. 📜\n\nThe new Football Association approved its first laws on 8 December 1863. There were 13 of them, drafted by Ebenezer Cobb Morley, and hacking was banned. Blackheath wanted to keep it and left the FA.\n\nEleven days later, Barnes and Richmond played the first game under the new laws. It finished 0-0.\n\nWhich rule would you change today?\n\n#footballhistory #FA #lawsofthegame #onthisday",
  src=[('The FA: history of the FA', 'https://www.thefa.com/about-football-association/what-we-do/history'), ('FIFA Museum: the quest for a universal code', 'https://www.fifamuseum.com/en/explore/fifamuseumplus/blog/The-quest-for-a-univ'), ('FIFA: Laws of the Game first formalised in London in 1863', 'https://www.fifa.com/en/news/en/news/london-s-football-history-laws-of-the-game-2902981'), ('Newcastle United: football celebrates its 150th birthday', 'https://www.newcastleunited.com/news/archive/football-celebrates-150th-birthday/')],
  note='Weekday checked: Tuesday 8 December 1863; the first game, 19 December 1863, was a Saturday. The FA and FIFA Museum both put approval at the sixth meeting on 8 December. The Freemasons\' Tavern meeting on 26 October is on the card as the formation date.'),
 dict(n=9, when=W('Tue 8 Dec', '20:00'), series='Stat of the Day · No. 005', imgs=['16_stat_common'],
  alts=['Stat card: £1,000, the first £1,000 transfer. Alf Common, Sunderland to Middlesbrough, 1905. Bars compare £1,000 with the previous record of £520. A gold pound coin sits in the corner.'],
  cap="In 1905, one transfer broke the £1,000 barrier. 💷\n\nMiddlesbrough paid Sunderland £1,000 for Alf Common in February 1905, a record fee. Sunderland had paid £520 for him only months earlier. Common scored a penalty on his debut, and Boro stayed in the First Division.\n\nWhat's the most you've seen a club pay for a player?\n\n#footballhistory #transfers #Middlesbrough #statoftheday",
  src=[('Arsenal.com: Alf Common profile', 'https://www.arsenal.com/node/7197'), ('Spartacus Educational: Alf Common', 'https://spartacus-educational.com/SUNDERcommon.htm'), ('Sportskeeda: milestone transfers in football history', 'https://sportskeeda.com/football/6-milestone-transfers-football-history/2'), ('Sunderland Echo: Alf Common\'s medal at auction', 'https://www.sunderlandecho.com/news/black-cat-hero-alfs-title-medal-fetches-aps5000-auction-sale-354739')],
  note='Worded "a record fee", not "world record", since the sources vary. The £520 figure is Sunderland\'s 1904 fee for him. The card gives the month and year only.'),
 dict(n=10, when=W('Wed 9 Dec', '00:00', "Tuesday's"), series='Strange But True', imgs=['19_sbt_arbroath'],
  alts=['Strange But True card: 36-0, Arbroath v Bon Accord, Scottish Cup first round, 12 September 1885. John Petrie scored 13. Dundee Harp beat Aberdeen Rovers 35-0 the same day. Arbroath\'s goalkeeper reportedly sheltered under an umbrella.'],
  cap="Arbroath 36-0 Bon Accord. Yes, really. ⚽\n\nOn 12 September 1885, in the first round of the Scottish Cup, 18-year-old John Petrie scored 13 goals. It is still the most in a senior game in Britain.\n\nThe same day, Dundee Harp beat Aberdeen Rovers 35-0. And Arbroath's goalkeeper reportedly sheltered from the rain under an umbrella.\n\nWhat's the most lopsided game you've ever watched?\n\n#footballhistory #ScottishCup #Arbroath #strangebuttrue",
  src=[('Arbroath FC: 36-0, Saturday 12 September 1885', 'https://arbroathfc.co.uk/36-0'), ('The Courier: the scoring duel that made Arbroath famous', 'https://thecourier.co.uk/fp/past-times/1554649/the-scottish-cup-scoring-duel-which-made-arbroath-fc-world-famous'), ('When Saturday Comes: the world\'s biggest defeat (umbrella)', 'https://www.wsc.co.uk/wp-content/uploads/2020/03/Know_your_history__The_worlds_biggest_defeat.pdf'), ('Wikipedia: Arbroath 36-0 Bon Accord (cross-check)', 'https://en.wikipedia.org/wiki/Arbroath_F.C._36%E2%80%930_Bon_Accord_F.C.')],
  note='Weekday checked: Saturday 12 September 1885. The umbrella detail comes from one article (When Saturday Comes), so it is worded "reportedly". The Harp referee counted 37 but the club recorded 35, which is why the official score is 35-0.'),
 dict(n=11, when=W('Wed 9 Dec', '15:00'), series='This Day in History · No. 006', imgs=['12_thisday_messi'],
  alts=['Newspaper-style card: Messi breaks Müller\'s record, Sunday 9 December 2012. A pictogram striker kicks a ball beside a scoreboard: 86 goals by 9 December, 91 goals for 2012.'],
  cap="Messi passed Gerd Müller on this day in 2012. ⚽\n\nMüller scored 85 goals in 1972. At Real Betis on 9 December 2012, Messi equalled it in the 16th minute and passed it with his second goal of the night.\n\nHe finished the year on 91, 79 for Barcelona and 12 for Argentina. It is still the most in a calendar year.\n\nCould anyone ever beat 91?\n\n#footballhistory #Messi #FCBarcelona #onthisday",
  src=[('RTÉ: Messi breaks Müller\'s record with a Betis brace', 'https://www.rte.ie/sport/soccer/2012/1209/357616-messi-breaks-record-with-betis-brace'), ('Al Jazeera: Majestic Messi rewrites the record books (results list gives Sunday 9 December)', 'https://www.aljazeera.com/sports/2012/12/10/majestic-messi-rewrites-the-record-books'), ('FC Barcelona: Messi ends 2012 with 91 goals (79 + 12)', 'https://www.fcbarcelona.com/en/news/1146881/'), ('Guinness World Records: most football goals in a calendar year (91)', 'https://www.guinnessworldrecords.com/world-records/106274-most-football-goals-scored-in-a-calendar-year'), ('ESPN: recapping Messi\'s record-breaking 2012', 'https://www.espn.com/soccer/story/_/id/37387746/recapping-messi-record-breaking-2012')],
  note='Replaces the Ledley King post. Weekday checked: Sunday 9 December 2012. The 91 total is still the Guinness record, and I found no report of anyone passing it. The caption does not give the minute of the second goal, because sources say 25th or 26th. The card says he arrived on 84 goals, which comes from one report (Bleacher Report) and is consistent with the 85th and 86th goals reported by RTÉ.'),
 dict(n=12, when=W('Wed 9 Dec', '20:00'), series='Stat of the Day · No. 006', imgs=['17_stat_dean'],
  alts=['Stat card: 60 English league goals in a season. Dixie Dean, Everton, 1927-28, 39 games. Bars compare Dean\'s 60 with George Camsell\'s 59 for Middlesbrough in 1926-27. A pictogram striker shoots at a goal.'],
  cap="60 league goals in 39 games. Still the English record. ⚽\n\nDixie Dean scored 60 league goals for Everton in 1927-28, the season they won the First Division. The year before, Middlesbrough's George Camsell had scored 59 in the Second Division, so Dean needed a hat-trick on the final day to break the record. He got it.\n\nCould anyone get close today?\n\n#footballhistory #DixieDean #Everton #statoftheday",
  src=[('Guinness World Records: most goals in a League season', 'https://www.guinnessworldrecords.com/world-records/64295-most-goals-scored-in-a-football-league-season-individual'), ('Everton FC: Dixie\'s 1927/28 season', 'https://www.evertonfc.com:443/news/3335562/how-everton-great-dixie-scored-92-goals-in-one-season'), ('Sky Sports: Dean, Camsell and the record', 'https://www.skysports.com/football/news/8323962/forgotten-figure'), ('Sports Mole: Dean breaks the record', 'https://sportsmole.co.uk/football/everton/on-this-day/feature/otd-dean-breaks-goalscoring-record_219797.html')],
  note='Worded "English league record" on purpose: Guinness also lists James Smith with 66 goals for Ayr United in the Scottish Second Division the same season. The final-day hat-trick against Arsenal comes from Sky Sports and Everton FC.'),
 dict(n=13, when=W('Thu 10 Dec', '00:00', "Wednesday's"), series='Quiz · reel, 14 seconds', imgs=[], video='quiz_wed_9dec.mp4', poster='quiz_poster.png',
  alts=[],
  cap="A, B, C or D? Comment before the reveal. ⚽\n\nWho won the very first European Cup final, in 1956? No googling!\n\nA) AC Milan\nB) Stade de Reims\nC) Real Madrid\nD) Benfica\n\nComment your answer, then watch for the reveal.\n\n#footballhistory #footballquiz #europeancup #quiz",
  src=[('UEFA.com: 1955/56, Madrid claim first crown', 'https://www.uefa.com/uefachampionsleague/news/0258-0e6a0359223b-d180c4119f8e-1000--1955-56-madrid-claim-first-crown/'), ('Real Madrid: 67 years since the first European Cup', 'https://www.realmadrid.com/en-US/news/club/latest-news/today-marks-67-years-since-the-first-european-cup')],
  note='Fixed: all four options are now exactly the same colour until the reveal (option C had a slightly different tint). New end card with a FOLLOW US button. Same approved audio: Let\'s Rock, Tick Tock and Bicycle Bell 01. The text stays out of the bottom 320 px and right 140 px. Weekday checked: Wednesday 13 June 1956. Reims led 2-0 after 10 minutes and Madrid won 4-3. The first live reel is the one to check for sound once it posts.'),
 dict(n=14, when=W('Thu 10 Dec', '15:00'), series='This Day in History · No. 007', imgs=['13_thisday_newcastle'],
  alts=['Newspaper-style card: ten goals at St James\' Park, Saturday 10 December 1960. A scoreboard reads Newcastle 5, West Ham 5.'],
  cap="Ten goals at St James' Park. Nobody won. ⚽\n\nOn this day in 1960, Newcastle United and West Ham drew 5-5 in the First Division. West Ham led 5-2, then conceded three in the last eleven minutes. John Lyall made a goal-line clearance late on to stop them losing.\n\nIt remains the highest-scoring draw in West Ham's history.\n\nWhat's the best draw you've ever seen?\n\n#footballhistory #WestHam #NUFC #onthisday",
  src=[('West Ham United: Ironworks Gazette, ten-goal thriller', 'https://www.whufc.com/news/ironworks-gazette-ten-goal-thriller-and-returning-striker'), ('West Ham United: 50 greatest matches (5-2 lead)', 'https://whufc.com/news/articles/2020/may/13-may/50greatestmatches-48-west-ham-united-5-5-aston-villa'), ('11v11: Newcastle v West Ham, 10 December 1960', 'https://www.11v11.com/matches/newcastle-united-v-west-ham-united-10-december-1960-76307/'), ('Far Post Header: West Ham scorers (blog, cross-check)', 'https://farpostheader.com/?p=4610')],
  note='Weekday checked: Saturday 10 December 1960. Newcastle\'s scorers come from 11v11. West Ham scorer names are now dropped as you asked. The card keeps Newcastle\'s four scorers (11v11 and a second blog agree) and says West Ham led 5–2 with eleven minutes left (from West Ham\'s own site).'),
 dict(n=15, when=W('Thu 10 Dec', '20:00'), series='Stat of the Day · No. 007', imgs=['18_stat_salenko'],
  alts=['Stat card: 5 goals in one World Cup game. Oleg Salenko, Russia 6-1 Cameroon, 28 June 1994. Bars compare five goals with the old record of four, shared by six players. A pictogram figure celebrates.'],
  cap="5 goals in one World Cup game. Still the record. ⚽\n\nOleg Salenko scored five as Russia beat Cameroon 6-1 on 28 June 1994. Before him, the record was four.\n\nRussia still went out in the group stage, but Salenko finished on six goals and shared the Golden Boot. All six of his goals for Russia came at that tournament.\n\nWhat's the most goals you've scored in one game?\n\n#footballhistory #worldcup #Salenko #statoftheday",
  src=[('Guinness World Records: most goals in a World Cup match', 'https://www.guinnessworldrecords.com/world-records/81369-most-football-soccer-fifa-world-cup-goals-scored-in-a-single-match-by-an-indivi'), ('FIFA: Salenko\'s goalscoring exploits', 'https://www.inside.fifa.com/news/5-days-to-go-salenko-goalscoring-exploits-2954092'), ('Olympics.com: most goals in a World Cup match', 'https://olympics.com/en/news/most-goals-scored-fifa-world-cup-match'), ('The Daily Star: Salenko\'s five-goal miracle (the six four-goal players)', 'https://online91.thedailystar.net/sports/sports-special/fifa-world-cup-2026/news/dream-destiny-salenkos-five-goal-miracle-4165776')],
  note='Weekday: Tuesday 28 June 1994. Record confirmed as still standing by Rares.'),
 dict(n=16, when=W('Fri 11 Dec', '00:00', "Thursday's"), series='Origin Story · Juventus · 3-slide carousel', imgs=['26_origin_1', '27_origin_2', '28_origin_3'],
  alts=['Slide 1: a pink football shirt, an arrow, and a black and white striped shirt. Juventus started in pink. The stripes came from England.', 'Slide 2, the problem: PINK, with water drops. Juventus were founded in 1897. Their early shirts were pink and faded in the wash. English player John Savage had a friend in Nottingham who supported Notts County.', 'Slide 3, the fix: a box of Notts County stripes arrived from Nottingham. 1897 Juventus are founded in Turin. The black and white stripes stuck and fans call the team the Bianconeri. 2011 Juventus invite Notts County to open their new stadium.'],
  cap="Juventus used to play in pink. ⚽\n\nTheir early shirts kept fading in the wash. English player John Savage had a friend in Nottingham who supported Notts County, a club in black and white stripes. A set of those shirts went out to Turin, around 1903, and the stripes stuck. Fans have called the team the Bianconeri, the black-and-whites, ever since.\n\nIn 2011, Juventus invited Notts County to open their new stadium.\n\nWhich club's colours have the best backstory?\n\n#footballhistory #Juventus #NottsCounty #originstory",
  src=[('Juventus.com: "Black and white brothers unite in the name of Tom Savage"', 'https://juventus.com/en/news/articles/black-and-white-brothers-unite-in-the-name-of-tom-savage'), ('The National: Bianconeri following in County\'s footsteps', 'https://www.thenationalnews.com/sport/bianconeri-following-in-county-s-footsteps-1.484716'), ('Goal: why Juventus play in black and white', 'https://www.goal.com/en-us/news/why-do-juventus-play-in-black-and-white/szdt01w6llqh1k5ni7lycylqb'), ('LeftLion: the Nottingham man behind Juventus\' stripes', 'https://leftlion.co.uk/features/2021/09/tom-gordon-savage-notts-county-juventus/'), ('Bleacher Report: Juventus and Notts County, 2011', 'https://bleacherreport.com/articles/805755-juventus-and-notts-county-and-encounter-with-history')],
  note='Sources disagree on two details, so the wording is hedged. The date is "around 1903" (Juventus.com and most outlets say 1903, Wikipedia says 1901). His name is John Savage in most English articles, and Tom Gordon Savage on Juventus.com and LeftLion. I used "John Savage" as most readers will know it. The pink period is given as "early shirts" because sources differ on when it began.'),
]

CTA = "Follow Football History Slices for a football history slice every day."
for p in posts:
    c = p['cap']
    if "The streets won't forget." in c:
        c = c.replace("\n\nThe streets won't forget.", "\n\n"+CTA+"\n\nThe streets won't forget.")
    else:
        k = c.rindex("\n\n#")
        c = c[:k] + "\n\n" + CTA + c[k:]
    p['cap'] = c
cards = []
for p in posts:
    media = ''
    if p.get('video'):
        media = f'<figure><video controls playsinline preload="metadata" poster="img/{p["poster"]}" src="img/{p["video"]}" aria-label="Quiz reel: who won the first European Cup final in 1956?"></video><figcaption>Reel, 1080 × 1920, 14 seconds, with sound. Tap to play.</figcaption></figure>'
    else:
        media = ''.join(f'<figure><img src="img/{i}.png" alt="{e(a)}" loading="lazy"><figcaption>{e(a)}</figcaption></figure>' for i, a in zip(p['imgs'], p['alts']))
    cls = 'imgs'
    if len(p['imgs']) == 4: cls += ' four'
    elif len(p['imgs']) == 3: cls += ' three'
    elif len(p['imgs']) == 2: cls += ' two'
    if p.get('video'): cls += ' vid'
    src = ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{e(t)}</a></li>' for t, u in p['src'])
    cards.append(f'''<section class="post" id="p{p['n']}">
<div class="head"><span class="num">{p['n']}</span><div><h2>{e(p['series'])}</h2><p class="when">{e(p['when'])}</p></div></div>
<div class="{cls}">{media}</div>
<h3>Caption</h3><pre class="cap" id="cap{p['n']}">{e(p['cap'])}</pre><button class="copy" data-t="cap{p['n']}">Copy caption</button>
<h3>Sources</h3><ul>{src}</ul>
<p class="note"><b>Note:</b> {e(p['note'])}</p></section>''')

rows = ''.join(f'<tr><td><a href="#p{p["n"]}">{p["n"]}</a></td><td>{e(p["when"].split(" (")[0])}</td><td>{e(p["series"])}</td></tr>' for p in posts)

calls = [
 'Post 4 (Duckadam poster): the keeper\'s head is raised and in line with the dive, with a clean gap from the arms.',
 'Post 11 is new: Messi passes Müller on 9 December 2012. It replaces the Ledley King post, because that goal stopped being the record in 2019.',
 'Post 13 (quiz reel): all four options are the same colour until the reveal. The end card now has a FOLLOW US button.',
 'Follow call to action: added to the end of every reel and carousel (last slide), and as a line before the hashtags in every caption.',
 'Post 14 (Newcastle 5-5): West Ham scorer names dropped.',
 'Arsenal twice, the short Sunday story, Salenko and the Juventus hedges are kept as they were.',
]
callhtml = ''.join(f'<li>{e(c)}</li>' for c in calls)

page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Football History Slices: next 5 days for approval</title>
<style>
:root{{--g:#0F3B2E;--c:#F3ECDD;--gold:#E5A93B;--ink:#16201B}}
@media(prefers-color-scheme:dark){{:root{{--bg:#101512;--fg:#F3ECDD;--card:#18211C;--line:#2c3a33;--mut:#aab5ad}}}}
@media(prefers-color-scheme:light){{:root{{--bg:#F3ECDD;--fg:#16201B;--card:#FBF7EE;--line:#d9ceb6;--mut:#5b665f}}}}
body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.5 Inter,system-ui,sans-serif}}
.wrap{{max-width:980px;margin:0 auto;padding:32px 20px 80px}}
h1{{font-size:28px;margin:0 0 6px}} .lead{{color:var(--mut);margin:0 0 20px}}
.box{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 22px;margin:18px 0}}
.box h2{{font-size:17px;margin:0 0 8px}} .box ul{{margin:0;padding-left:20px}} .box li{{margin:4px 0}}
table{{border-collapse:collapse;width:100%;font-size:14px}} td{{padding:5px 8px;border-top:1px solid var(--line)}} td:first-child{{width:32px}}
.post{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px;margin:22px 0}}
.head{{display:flex;gap:14px;align-items:center}} .num{{background:var(--g);color:var(--c);width:38px;height:38px;border-radius:50%;display:grid;place-items:center;font-weight:700;flex:none}}
h2{{font-size:19px;margin:0}} .when{{margin:2px 0 0;color:var(--mut);font-size:14px}}
h3{{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:var(--mut);margin:20px 0 6px}}
.imgs{{display:grid;gap:14px;margin-top:16px;grid-template-columns:minmax(0,420px)}} .imgs.two{{grid-template-columns:repeat(2,minmax(0,1fr))}} .imgs.three{{grid-template-columns:repeat(3,minmax(0,1fr))}} .imgs.four{{grid-template-columns:repeat(4,minmax(0,1fr))}} .imgs.vid{{grid-template-columns:minmax(0,300px)}}
figure{{margin:0;min-width:0}} img,video{{width:100%;height:auto;border-radius:8px;display:block;border:1px solid var(--line)}} figcaption{{font-size:12px;color:var(--mut);margin-top:4px}}
.cap{{white-space:pre-wrap;font:inherit;background:var(--bg);border:1px solid var(--line);border-radius:10px;padding:14px;margin:0}}
.copy{{margin-top:8px;border:0;background:var(--g);color:var(--c);padding:8px 14px;border-radius:8px;font:inherit;cursor:pointer}}
ul{{margin:0;padding-left:20px}} a{{color:inherit}} .note{{color:var(--mut);font-size:14px}}
@media(max-width:700px){{.imgs.three,.imgs.four,.imgs.two{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media(max-width:420px){{.imgs.three,.imgs.four,.imgs.two{{grid-template-columns:minmax(0,1fr)}}}}
</style></head><body><div class="wrap">
<h1>Football History Slices: the next 5 days</h1>
<p class="lead">16 posts, from Sun 6 Dec 00:00 (Saturday's third slot) to Fri 11 Dec 00:00 (Thursday's third slot), Iași time. Nothing is scheduled in Buffer, and the five launch posts are unchanged and unscheduled too. This is the second version, after your feedback. Tell me what to change, or say which ones are approved. Images are 1080 × 1350, the reel is 1080 × 1920.</p>
<div class="box"><h2>Changes since your review</h2><ul>{callhtml}</ul></div>
<div class="box"><h2>Schedule</h2><table>{rows}</table></div>
{''.join(cards)}
</div>
<script>
document.querySelectorAll('.copy').forEach(b=>b.addEventListener('click',async()=>{{try{{await navigator.clipboard.writeText(document.getElementById(b.dataset.t).textContent);b.textContent='Copied';setTimeout(()=>b.textContent='Copy caption',1500)}}catch(e){{b.textContent='Select the text to copy'}}}}));
</script></body></html>'''
open('review2/index.html', 'w').write(page)
print(len(posts), 'posts', len(page))
