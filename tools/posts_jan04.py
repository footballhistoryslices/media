# Batch 4 Jan 2027 15:00 - 11 Jan 2027 00:00: 21 reels. Used by mkbatchdoc5.py / mkreview5.py (review page) and, after approval, by the Buffer scheduling step.
# P = list of dicts: n, due (ISO, +02:00), series, topic, exp, track, secs (filled by mkreview5), cover (ms), file, slug, caption, sources, note
FOLLOW = 'Follow Football History Slices for a football history slice every day.'
def cap(hook, story, closer, tags, streets=False):
    tail = f'{FOLLOW}\n\nThe streets won’t forget.\n\n{tags}' if streets else f'{FOLLOW}\n\n{tags}'
    return f'{hook}\n\n{story}\n\n{closer}\n\n{tail}'

P = []
def add(**k): k['n'] = len(P) + 1; P.append(k)

add(due='2027-01-04T15:00:00+02:00', series='This Day in History', topic='Shrewsbury 2-1 Everton, FA Cup 2003', exp='EXP-OPEN-YEAR', track='Champions (from 0:27)',
    file='2027-01-04_1500_thisday-shrewsbury.mp4', cover=1200, slug='td-shrewsbury',
    caption=cap('Shrewsbury beat Everton in the FA Cup on this day in 2003.',
                'Shrewsbury were in the bottom division of the Football League and Everton were in the Premier League. Nigel Jemson scored a free kick just before half-time, Niclas Alexandersson equalised for Everton, and Jemson scored the winner late on.',
                'Which FA Cup upset do you remember best?', '#footballhistory #facup #shrewsburytown #everton #onthisday'),
    sources=[('Shrewsbury Town v Everton, 04 January 2003 (11v11)', 'https://www.11v11.com/matches/shrewsbury-town-v-everton-04-january-2003-15077/'),
             ('Everton shocked by Shrewsbury (UEFA.com)', 'https://www.uefa.com/news-media/news/025e-0f907fb378c1-210cdaa261f4-1000--everton-shocked-by-shrewsbury'),
             ('Jemson sparkles as Everton fall (Irish Times)', 'https://www.irishtimes.com/sport/jemson-sparkles-as-everton-fall-1.344426'),
             ('Emirates FA Cup third round classic goals: Nigel Jemson (thefa.com)', 'https://www.thefa.com/news/2016/jan/05/cup-classics-nigel-jemson-050115'),
             ('Toffeeweb match report', 'https://www.toffeeweb.com/season/02-03/reports/Shrewsbury(a).asp')],
    note='Saturday 4 January 2003, at Gay Meadow. Sources differ on the minutes (38 or 39 for the free kick, 89 or 90 for the winner, 59 or 60 for Alexandersson) and on the crowd (7,800 or 7,266), so the reel gives no minutes and no crowd. The FA page says "Saturday 3 January" and "third-tier": both are wrong, so I used the other sources. Rooney also played, but I left him out because the claims about his role come from one source. Variant A of EXP-OPEN: opens on the year.')

add(due='2027-01-04T20:00:00+02:00', series='Stat of the Day', topic='Roy Makaay, fastest Champions League goal', exp='', track='Success (from 0:09)',
    file='2027-01-04_2000_stat-makaay.mp4', cover=1200, slug='stat-makaay',
    caption=cap('Roy Makaay scored the fastest Champions League goal, in 10.12 seconds.',
                'Bayern Munich beat Real Madrid 2–1 in Munich on Wednesday 7 March 2007, in the round of 16. The next fastest, by Jonas for Valencia in 2011, took 10.96 seconds.',
                'Send this to someone who is quick off the mark.', '#footballhistory #championsleague #makaay #bayernmunich'),
    sources=[('Roy Makaay Champions League record-setting boots now in the FC Bayern museum (FC Bayern, Jun 2026)', 'https://fcbayern.com/en/news/2026/06/roy-makaay-champions-league-record-setting-boots-now-in-the-fc-bayern-museum'),
             ('Fastest Champions League goal: Roy Makaay still holds record at 10.12 seconds (UEFA.com)', 'https://uefa.com/uefachampionsleague/news/0237-0e966468be2a-209986d8dffd-1000--ten-years-on-makaay-scores-fastest-champions-league-goal'),
             ('Fastest Champions League goal (Guinness World Records)', 'https://www.guinnessworldrecords.com/world-records/fastest-champions-league-goal'),
             ('5 fastest goals in the UEFA Champions League (Sportskeeda), for Jonas 10.96', 'https://sportskeeda.com/football/5-fastest-goals-in-the-uefa-champions-league-ss')],
    note='FC Bayern wrote in June 2026 that it "remains the fastest goal in the history of the Champions League". Guinness rounds it to 10 seconds, UEFA says 10.12, so I used UEFA. Jonas 10.96 (1 Nov 2011) comes from Sportskeeda and a UEFA search listing; I did not open a second full page for it, so say if you want that line dropped. Bayern are also in post 11 (Leverkusen) only as a rival.')

add(due='2027-01-05T00:00:00+02:00', series='Then vs Now', topic='Premier League 1992-93 v 2025-26', exp='', track='I Got You (from 0:42)',
    file='2027-01-05_0000_thenvsnow-premierleague.mp4', cover=1200, slug='tvn-premierleague',
    caption=cap('Premier League 1992–93 v 2025–26: 22 clubs then, 20 now.',
                'The first season had 462 matches and 2025–26 had 380. Goals per game were about the same, 2.65 then and 2.75 now. Manchester United won the title with 84 points in 42 games, and Arsenal won it with 85 in 38.',
                'Which era would you rather watch?', '#footballhistory #premierleague #thenvsnow #manchesterunited #arsenal'),
    sources=[('1992/93 Season Review: Man Utd win first PL title (premierleague.com)', 'https://www.premierleague.com/en/news/58731'),
             ('EVERYTHING that’s been decided in 2025/26 Premier League (premierleague.com)', 'https://www.premierleague.com/en/news/4668605/everything-thats-been-decided-in-202526-premier-league'),
             ('1992-93 Premier League stats (FBref)', 'https://aws.fbref.com/en/comps/9/1992-1993/1992-1993-Premier-League-Stats'),
             ('Are we really seeing fewer goals in the Premier League? (LiveScore)', 'https://www.livescore.com/en/news/football/premier-league/are-we-really-seeing-fewer-goals-in-the-premier-league/'),
             ('Premier League, 2026 (2025-26) (11v11)', 'https://www.11v11.com/competitions/premier-league/2026/'),
             ('1992–93 FA Premier League (Wikipedia, cross-check)', 'https://en.wikipedia.org/wiki/1992%E2%80%9393_FA_Premier_League')],
    note='The premierleague.com pages give the points and clubs but not the match or goal totals. Those come from FBref (summed: 1,222 goals in 462 matches), LiveScore, 11v11 and Wikipedia (1,045 goals in 380 matches in 2025–26), so the goals per game are shown as about 2.65 and 2.75. I did not claim "more goals now": the gap is only 0.10. Man Utd and Arsenal both appear because they were the champions.')

add(due='2027-01-05T15:00:00+02:00', series='This Day in History', topic='Bobby Moore’s first England goal, 1966', exp='EXP-OPEN-HOOK', track='Feels Good (from 0:18)',
    file='2027-01-05_1500_thisday-moore.mp4', cover=1200, slug='td-moore',
    caption=cap('Bobby Moore scored his first England goal on this day in 1966.',
                'It came at Goodison Park, a late header for England 1, Poland 1. Moore scored just 2 goals in 108 caps, and the other was against Norway that June. Eight of that night’s team went on to win the World Cup in July.',
                'Send this to an England fan who loves Bobby Moore.', '#footballhistory #bobbymoore #england #onthisday #1966'),
    sources=[('England v Poland, 05 January 1966 (11v11)', 'https://www.11v11.com/matches/england-v-poland-05-january-1966-229282/'),
             ('Bobby Moore, 108 Caps (2 Goals) (englandstats.com)', 'https://englandstats.com/player.php?pid=804'),
             ('Bobby Moore legends profile (englandfootball.com)', 'https://www.englandfootball.com/england/mens-senior-team/squad/Legends-profiles/Bobby-Moore'),
             ('England-Poland: Yellow kits, balls-ups & hat-tricks (FourFourTwo)', 'https://www.fourfourtwo.com/us/features/england-poland-yellow-kits-balls-ups-hat-tricks'),
             ('On This Day in Football: 5th January (essential.football)', 'https://essential.football/on-this-day-in-football-5th-january/')],
    note='Wednesday 5 January 1966. A friendly at Goodison Park. Minutes, scorers for Poland and the crowd are single-sourced (11v11), so the reel says only "a late header". Englandstats and englandfootball both give Moore 2 England goals, and the Poland goal is the earlier of the two. The count of 8 players from that night’s team who won the World Cup (Banks, J. Charlton, Cohen, Moore, Wilson, Ball, Stiles, Hunt) comes from the 11v11 line-up and is repeated by essential.football and footballsite. Variant B of EXP-OPEN: opens on the claim.')

add(due='2027-01-05T20:00:00+02:00', series='Stat of the Day', topic='Ryan Giggs, 162 Premier League assists', exp='', track='Overdrive (from 0:39)',
    file='2027-01-05_2000_stat-giggs.mp4', cover=1200, slug='stat-giggs',
    caption=cap('Ryan Giggs made 162 Premier League assists, and nobody has more.',
                'Kevin De Bruyne is second with 119, then Cesc Fàbregas with 111 and Wayne Rooney with 103.',
                'Who will get closest to 162?', '#footballhistory #premierleague #ryangiggs #manchesterunited'),
    sources=[('Premier League all-time assist leaders (NBC Sports, 6 Dec 2026)', 'https://www.nbcsports.com/soccer/news/premier-league-all-time-assist-leaders'),
             ('Most Premier League assists in history (The Analyst)', 'https://theanalyst.com/2025/04/most-premier-league-assists-in-history'),
             ('Ryan Giggs (premierleague.com, 2018)', 'https://www.premierleague.com/news/1251148')],
    note='The NBC Sports list dated 6 December 2026 has Giggs on 162 with a 43-assist cushion over De Bruyne (119). Mohamed Salah is on about 94 and still playing, so the reel only names the top four. I did not state how many seasons Giggs played.')

add(due='2027-01-06T00:00:00+02:00', series='Did You Know?', topic='The first World Cup golden goal, Blanc 1998', exp='', track='Campfire Sunset (from 0:00)',
    file='2027-01-06_0000_dyk-goldengoal.mp4', cover=1200, slug='dyk-blanc',
    caption=cap('Laurent Blanc scored the first golden goal in World Cup history.',
                'France beat Paraguay 1–0 in the round of 16 in Lens on Sunday 28 June 1998. Blanc scored in the 114th minute of extra time, when the first goal ended the match. France went on to win the tournament.',
                'Would you bring the golden goal back?', '#footballhistory #worldcup #didyouknow #france98 #goldengoal'),
    sources=[('ON THIS DAY: Blanc saves France with "golden goal" (theScore)', 'https://www.thescore.com/news/528437'),
             ('France-Paraguay match page (FFF)', 'https://www.fff.fr/selection/matchs/1029-france-paraguay.html'),
             ('First football (soccer) FIFA World Cup golden goal (Guinness World Records)', 'https://www.guinnessworldrecords.com/world-records/first-golden-goal-in-world-cup-finals'),
             ('1998: Joy at last for France (UEFA.com)', 'https://www.uefa.com/european-qualifiers/news/019c-0e6adb9fe4e0-b699820e9651-1000--1998-joy-at-last-for-france'),
             ('FIFA Association Board abolishes golden goal (DFB)', 'https://dfb.de/news/detail/fifa-association-board-abolishs-golden-goal-1813')],
    note='I say "first", never "only": Turkey v Senegal in 2002 was also decided by a golden goal, and one UEFA page wrongly says "only". The rule was introduced in 1993 and dropped in 2004 (sources differ on who introduced it, so the reel does not say). The Pirès cross and the volley come from one source, so they are not used. Weekday computed: Sunday.')

add(due='2027-01-06T15:00:00+02:00', series='This Day in History', topic='The first Sunday FA Cup ties, 1974', exp='EXP-OPEN-YEAR', track='Reflections (from 1:00)',
    file='2027-01-06_1500_thisday-sunday.mp4', cover=1200, slug='td-sunday',
    caption=cap('Sunday FA Cup ties began on this day in 1974.',
                'Britain was in an energy crisis, with a 3-day working week, and floodlights were banned. So four third-round ties were played on a Sunday, in daylight: Bolton 3–2 Stoke, Bradford City 4–2 Alvechurch, Cambridge United 2–2 Oldham and Nottingham Forest 4–3 Bristol Rovers. Charging admission was illegal on a Sunday, so clubs sold programmes at the ticket price.',
                'Send this to a Sunday league player.', '#footballhistory #facup #onthisday #sundayfootball'),
    sources=[('Cup and International Matches, 6 Jan 1974 (englishfootballleaguetables.co.uk)', 'https://englishfootballleaguetables.co.uk/season/S1973-74/1974-01-06.html'),
             ('On This Weekend in Football: Sunday soccer makes its debut (The Daisycutter)', 'https://www.thedaisycutter.co.uk/2013/01/on-this-weekend-in-football-sunday-soccer-makes-its-debut/'),
             ('When Saturday Comes', 'https://www.wsc.co.uk/?p=6136'),
             ('Football Day by Day, January (footballsite.co.uk)', 'https://www.footballsite.co.uk/OTD/01Jan.htm')],
    note='Sunday 6 January 1974. The reel says "the first Sunday FA Cup ties" (one source says first senior Sunday matches in England, another first FA Cup games on a Sunday), not "first ever Football League Sunday game". Crowds: Bolton "nearly 40,000" (39,138 on the results page), about double a normal gate. I left out Bradford’s crowd (15,000 v 13,062) and the unconfirmed programme rumour. Variant A of EXP-OPEN: opens on the year.')

add(due='2027-01-06T20:00:00+02:00', series='Stat of the Day', topic='Clarence Seedorf, European Cup with 3 clubs', exp='', track='Bring It (from 0:48)',
    file='2027-01-06_2000_stat-seedorf.mp4', cover=1200, slug='stat-seedorf',
    caption=cap('Clarence Seedorf won the European Cup with 3 different clubs.',
                'Ajax in 1995, Real Madrid in 1998, and AC Milan in 2003 and 2007. UEFA called it an unprecedented achievement, and no other player has done it with 3 clubs.',
                'Which player could win it with a third club?', '#footballhistory #championsleague #seedorf #acmilan #ajax'),
    sources=[('One day to go... Seedorf’s unique feat (UEFA.com, 2015)', 'https://www.uefa.com/uefachampionsleague/news/0257-0defa39a11ce-e9e25f5366e3-1000--one-day-to-go-seedorf-s-unique-feat'),
             ('List of footballers who won the UEFA Champions League with more than one club (Wikipedia, cross-check)', 'https://en.wikipedia.org/wiki/List_of_footballers_who_won_the_UEFA_Champions_League_with_more_than_one_club')],
    note='Still true after the 2026 final (PSG beat Arsenal on penalties on 30 May 2026): the Wikipedia list shows only Seedorf with 3 clubs, but the page was read in September 2026, so re-check it before this goes out. Only two sources, one of them Wikipedia: if you want a stricter rule, swap this one.')

add(due='2027-01-07T00:00:00+02:00', series='Quiz', topic='Who won the first Africa Cup of Nations? (1957)', exp='', track='Let’s Rock + Tick Tock + Bicycle Bell 01 (quiz mix)',
    file='2027-01-07_0000_quiz-afcon1957.mp4', cover=1500, slug='quiz',
    caption=cap('Quiz time: which country won the first Africa Cup of Nations?',
                'It was played in Sudan in 1957. No googling! A, B, C or D?',
                'Send this to someone who thinks they know.', '#footballhistory #afcon #quiztime #africanfootball'),
    sources=[('African Nations Cup 1957 (RSSSF)', 'https://rsssf.org/tables/57a-det.html'),
             ('1957 African Cup of Nations (Wikipedia, cross-check)', 'https://en.wikipedia.org/wiki/1957_African_Cup_of_Nations'),
             ('Seven unforgettable matches in CAN history (Al-Ahram)', 'https://english.ahram.org.eg/News/62384.aspx'),
             ('Africa Cup of Nations winners: 1957-2025 (Al-Ahram)', 'https://english.ahram.org.eg/NewsAFCON2025/2025/119104.aspx')],
    note='Correct answer is C (Egypt), because the last four quizzes were C, B, D and A. Egypt 4–0 Ethiopia in the final in Khartoum, Ad-Diba (Mohamed Diab Al-Attar) scoring all four; he was also top scorer. Only 3 teams took part (Egypt, Sudan, Ethiopia). The sources disagree on the date of the final (15 or 16 February 1957), so the card says "February 1957" and shows no weekday. The wrong options (Ghana, Nigeria, Cameroon) first won in 1963, 1980 and 1984. I left out Egypt’s total of titles: ESPN says 6 and Ahram says 7, depending on whether 1959 counts.')

add(due='2027-01-07T15:00:00+02:00', series='This Day in History', topic='Sutton United 2-1 Coventry, FA Cup 1989', exp='EXP-OPEN-HOOK', track='Traka (from 0:24)',
    file='2027-01-07_1500_thisday-sutton.mp4', cover=1200, slug='td-sutton',
    caption=cap('Sutton beat Coventry in the FA Cup on this day in 1989.',
                'Sutton were in the Conference, the fifth tier. Coventry were a First Division side who had won the FA Cup in 1987. The third-round tie at Gander Green Lane finished 2–1 to Sutton.',
                'Send this to a non-league fan.', '#footballhistory #facup #suttonunited #onthisday #nonleague'),
    sources=[('Sutton United 2–1 Coventry City (1989) (Wikipedia, cross-check)', 'https://en.wikipedia.org/wiki/Sutton_United_2%E2%80%931_Coventry_City_(1989)'),
             ('Top 10 greatest FA Cup shocks after Grimsby stun Southampton (ESPN)', 'https://www.espn.com/soccer/blog-the-toe-poke/story/4890739/top-10-greatest-fa-cup-shocks-after-grimsby-stun-southampton'),
             ('Football Day by Day, January (footballsite.co.uk)', 'https://www.footballsite.co.uk/OTD/01Jan.htm'),
             ('FA Cup Upsets and Cupsets #3: Sutton v Coventry 1989 (World Soccer Talk)', 'https://worldsoccertalk.com/news/fa-cup-upsets-and-cupsets-3-sutton-2-v-coventry-1-1989-20110105-CMS-72873.html'),
             ('Look: Sutton United shock Coventry (Coventry Telegraph)', 'https://www.coventrytelegraph.net/sport/football/football-news/gallery/look-sutton-united-shock-coventry-8046269')],
    note='Saturday 7 January 1989. Scorers, minutes, the crowd and the 5,000-1 odds are single-sourced (Wikipedia), so I left them out and the reel says only "one of the biggest FA Cup shocks". I avoided "the biggest ever": ESPN’s January 2026 piece says Macclesfield’s win is bigger (that is post 19). The FA Cup third round this season is Saturday 9 January, so this is topical. Variant B of EXP-OPEN: opens on the claim.')

add(due='2027-01-07T20:00:00+02:00', series='Stat of the Day', topic='Bayer Leverkusen, unbeaten Bundesliga 2023-24', exp='', track='I Wish You Saw That (from 0:18)',
    file='2027-01-07_2000_stat-leverkusen.mp4', cover=1200, slug='stat-leverkusen',
    caption=cap('Bayer Leverkusen went a whole Bundesliga season unbeaten in 2023–24.',
                '34 games, 28 wins and 6 draws under Xabi Alonso. They were the first Bundesliga side to do it, and it was their first German title.',
                'Could any team do it again?', '#footballhistory #bundesliga #bayerleverkusen #unbeaten'),
    sources=[('Xabi Alonso’s Bayer Leverkusen become first Bundesliga team to go unbeaten throughout a season (Bundesliga.com)', 'https://www.bundesliga.com/en/bundesliga/news/bayer-leverkusen-record-unbeaten-run-xabi-alonso-26289'),
             ('First unbeaten football (soccer) Bundesliga season (Guinness World Records)', 'https://www.guinnessworldrecords.com/world-records/777992-first-unbeaten-football-soccer-bundesliga-season'),
             ('The numbers behind Bayern’s 35th title (FC Bayern, Apr 2026), for Bayern’s one loss in 2025-26', 'https://fcbayern.com/en/news/2026/04/the-numbers-behind-bayern-35th-title')],
    note='Guinness dates the final game (2–1 v Augsburg) to Saturday 18 May 2024. The reel gives no date. I did not use the 51-game all-competition run or any "record in Europe" claim. Bayern lost once in 2025-26, so no other unbeaten season has happened since.')

add(due='2027-01-08T00:00:00+02:00', series='Guess Who?', topic='Ronaldo Nazário', exp='', track='Beautiful You Are (from 0:30)',
    file='2027-01-08_0000_guess-who.mp4', cover=1200, slug='guess-ronaldo',
    caption=cap('Guess who: in a World Cup-winning squad at 17, with no minutes.',
                'Clue 1 starts hard, and the clues get easier. No googling!',
                'Did you get it?', '#footballhistory #guesswho #brazil #ballondor'),
    sources=[('All-time Top 20: No. 6 Ronaldo (ESPN)', 'https://global.espn.com/football/story/_/id/37372687/no-6-ronaldo'),
             ('Ronaldo reaps another reward (UEFA.com)', 'https://www.uefa.com/news-media/news/018c-0e6a576f930e-1254ea00b430-1000--ronaldo-reaps-another-reward'),
             ('Ballon d’Or: Full List of Winners (SI)', 'https://www.si.com/soccer/men-s-ballon-d-or-full-list-of-winners'),
             ('2002 World Cup revisited: Ronaldo lights up final (The National)', 'https://www.thenationalnews.com/sport/2002-world-cup-revisited-ronaldo-lights-up-final-scoreboard-for-brazil-1.248303'),
             ('Year Zero: The making of Ronaldo (Barcelona 1996/97) (FourFourTwo)', 'https://www.fourfourtwo.com/us/features/year-zero-making-ronaldo-barcelona-199697'),
             ('1996–97 FC Barcelona season (Wikipedia, cross-check)', 'https://en.wikipedia.org/wiki/1996%E2%80%9397_FC_Barcelona_season')],
    note='Clue 1: in the Brazil squad that won the 1994 World Cup at 17, without playing. Clue 2: Ballon d’Or 1997 (Inter) and 2002 (Real Madrid). Clue 3: 8 goals at the 2002 World Cup, both in the final against Germany (2–0). Reveal: 34 league goals in 37 games in his one season at Barcelona (1996–97). Not used because sources disagree: birth date and place, PSV totals, games for Barcelona. Not used because unverified: any nickname. He won 2 World Cups (1994 as a squad member, 2002), not 3.')

add(due='2027-01-08T15:00:00+02:00', series='This Day in History', topic='PSG 5-1 Marseille, 1978', exp='EXP-OPEN-YEAR', track='Champions (from 0:27)',
    file='2027-01-08_1500_thisday-psg.mp4', cover=1200, slug='td-psg',
    caption=cap('PSG beat Marseille 5–1 on this day in 1978.',
                'It was at the Parc des Princes on Sunday 8 January 1978. François M’Pelé scored twice, Brisson and Dahleb scored too, and Marseille’s Trésor put one into his own net.',
                'Send this to a PSG fan who remembers it.', '#footballhistory #psg #olympiquedemarseille #leclassique #onthisday'),
    sources=[('50 Legendary Matches: A Classique for Hechter (PSG official)', 'https://en.psg.fr/teams/club/content/50-legendary-matches-a-classique-for-hechter'),
             ('8 January 1978: A Revolution in Paris (This Day in Football History blog)', 'https://tdifh.blogspot.com/2018/01/8-january-1978-revolution-in-paris.html'),
             ('Le Classique (Wikipedia mirror, cross-check)', 'https://wiki.pingponghomelab.duckdns.org/content/wikipedia_en_all_nopic_2026-03/Le_Classique')],
    note='This is the weakest-sourced This Day post: the club’s own page and one hobby blog agree on the score and scorers (M’Pelé 2, Brisson, Dahleb, Trésor own goal); I could not open Wikipedia directly. Say if you want to swap it for the Milan 4–4 reserve. I do NOT call it a record margin: PSG beat Marseille 5–0 on 8 February 2026 and Marseille won 4–0 in 1986. Crowd (34,000 or 33,386) and M’Pelé’s second-goal minute are left out. Variant A of EXP-OPEN: opens on the year.')

add(due='2027-01-08T20:00:00+02:00', series='Stat of the Day', topic='Max Dowman, youngest Premier League scorer', exp='', track='Success (from 0:09)',
    file='2027-01-08_2000_stat-dowman.mp4', cover=1200, slug='stat-dowman',
    caption=cap('Max Dowman is the youngest goalscorer in Premier League history.',
                'He was 16 years 73 days old when he scored for Arsenal against Everton on Saturday 14 March 2026. He beat James Vaughan’s record, set in 2005, by 197 days.',
                'Who is the next teenage star?', '#footballhistory #premierleague #maxdowman #arsenal'),
    sources=[('Youngest goalscorer in the football (soccer) English Premier League (Guinness World Records)', 'https://www.guinnessworldrecords.com/world-records/youngest-goalscorer-in-the-football-(soccer)-premier-league'),
             ('Premier League youngest goalscorers: Max Dowman, Wayne Rooney, Cesc Fabregas, more (ESPN, 15 Mar 2026)', 'https://africa.espn.com/football/story/_/id/48207115/premier-league-youngest-goalscorers-max-dowman-wayne-rooney-cesc-fabregas-more'),
             ('Dowman becomes Arsenal’s and Premier League’s youngest scorer (arsenal.com)', 'https://www.arsenal.com/news/dowman-becomes-arsenals-and-premier-leagues-youngest-scorer-ag5Xq9P2eIql')],
    note='Arsenal 2–0 Everton, Dowman scored as a substitute in injury time. Vaughan’s mark was 16 years 270 days (10 April 2005). 270 minus 73 is 197 days. Arsenal’s own page gives only "March 2026"; the exact date comes from Guinness and ESPN. Arsenal appear in several recent posts: swap candidate if you want less Arsenal.')

add(due='2027-01-09T00:00:00+02:00', series='Strange But True', topic='Three yellow cards, World Cup 2006', exp='', track='On Fire (from 0:09)',
    file='2027-01-09_0000_sbt-threeyellows.mp4', cover=1200, slug='sbt-poll',
    caption=cap('Graham Poll booked one player 3 times at the 2006 World Cup.',
                'It was Croatia 2, Australia 2 in Stuttgart on Thursday 22 June 2006. The defender was booked just after the hour and again in the 90th minute, but stayed on. The red card only came after his third yellow, in stoppage time. FIFA said it was a mistake, and none of the match officials spotted it.',
                'Send this to a referee you know.', '#footballhistory #worldcup #worldcup2006 #strangebuttrue'),
    sources=[('Poll/FIFA statement (RTÉ Sport, 24 Jun 2006)', 'https://www.rte.ie/sport/soccer/2006/0624/206093-pollg/'),
             ('Poll and Simunic (Dawn, Reuters)', 'https://www.dawn.com/news/198447'),
             ('Blatter, Poll axes referees (Al Jazeera, AFP)', 'https://www.aljazeera.com/amp/news/2006/6/23/blatter-poll-axes-referees'),
             ('Two criticized referees tossed from World Cup (NPR, AP)', 'https://www.npr.org/2006/06/28/5518811/two-criticized-referees-tossed-from-world-cup'),
             ('Law 12: Fouls and misconduct (The FA)', 'https://www.thefa.com/football-rules-governance/lawsandrules/laws/football-11-11/law-12---fouls-and-misconduct')],
    note='I did not name the player on purpose: the story is the mix-up, and the name adds nothing. The first yellow is 61st minute in most sources and 62nd in Reuters, so the reel says "just after the hour". I left out the claim that his Australian birth caused the mix-up (one source) and the article from These Football Times (it contradicts other sources). The reel is fair to the referee: it says FIFA confirmed a mistake and that the whole officiating team missed it.')

add(due='2027-01-09T15:00:00+02:00', series='This Day in History', topic='AC Milan 4-4 Udinese, 2011', exp='EXP-OPEN-HOOK', track='Feels Good (from 0:18)',
    file='2027-01-09_1500_thisday-milan.mp4', cover=1200, slug='td-milan',
    caption=cap('AC Milan and Udinese drew 4–4 on this day in 2011.',
                'Udinese led 3–1 and 4–3 at San Siro, and Milan came back each time. Alexandre Pato scored twice, and Zlatan Ibrahimović equalised in injury time. Milan went on to win the Scudetto.',
                'Send this to a Milan fan who was there.', '#footballhistory #acmilan #udinese #seriea #onthisday'),
    sources=[('Milan dig deep to deny Udinese (UEFA.com)', 'https://www.uefa.com/news-media/news/0254-0d7cf857f11b-fba506693570-1000--milan-dig-deep-to-deny-udinese'),
             ('Pazzo Milan a San Siro: 4-4! (Sky Sport Italia)', 'https://sport.sky.it/calcio/2011/01/09/commento_19a_giornata_serie_a'),
             ('Milan fell behind 3-1 following two goals from Udinese’s… (Arab News)', 'https://www.arabnews.com/node/365005'),
             ('Il 9 gennaio è il giorno delle rimonte pazze di Inter e Milan a San Siro (90min Italia)', 'https://www.90min.com/it/posts/il-9-gennaio-e-il-giorno-delle-rimonte-pazze-di-inter-e-milan-a-san-siro')],
    note='Sunday 9 January 2011, Serie A matchday 19. The sources disagree on the order of the later goals and on the minutes of Denis’s goal, so the reel gives only Pato’s 82nd minute and "injury time" for Ibrahimović. "Milan went on to win the Scudetto" is stated on 90min.com only, but I know it to be true: say if you want it removed. Variant B of EXP-OPEN: opens on the claim.')

add(due='2027-01-09T20:00:00+02:00', series='Stat of the Day', topic='Kazuyoshi Miura, still playing at 59', exp='', track='Traka (from 0:24)',
    file='2027-01-09_2000_stat-miura.mp4', cover=1200, slug='stat-miura',
    caption=cap('Kazuyoshi Miura was still playing professional football aged 59.',
                'On Saturday 7 November 2026 he came on in stoppage time for Fukushima United, in Japan’s third tier. Reuters called it the oldest appearance in that division. He also scored in the Emperor’s Cup in July.',
                'Would you still play at 59?', '#footballhistory #jleague #japan #kazumiura'),
    sources=[('Japan great "King Kazu" Miura sets oldest appearance record at 59 (Reuters via The Star, 7 Nov 2026)', 'https://www.thestar.com.my/sport/football/2026/11/07/soccer-japan-great-039king-kazu039-miura-sets-oldest-appearance-record-at-59'),
             ('Japanese football legend "King Kazu", 59, scores first goal in four years (Al Jazeera, 26 Jul 2026)', 'https://www.aljazeera.com/sports/2026/7/26/japanese-football-legend-king-kazu-59-scores-first-goal-in-four-years'),
             ('Kazuyoshi Miura (Wikipedia, cross-check)', 'https://en.wikipedia.org/wiki/Kazuyoshi_Miura')],
    note='Born 26 February 1967, so he is 59 until 26 February 2027. The reel says "still playing" about 2026, and the last sourced appearance is 7 November 2026: check his status on the morning of 9 January. I did not use "oldest goalscorer" (the Guinness page is out of date and Wikipedia’s account of his goals is partly contradictory).')

add(due='2027-01-10T00:00:00+02:00', series='Origin Stories', topic='Why Dortmund are called Borussia', exp='', track='Campfire Sunset (from 0:00)',
    file='2027-01-10_0000_origin-borussia.mp4', cover=1200, slug='origin-bvb',
    caption=cap('Borussia Dortmund took their name from a brewery in 1909.',
                'On 19 December 1909, 18 young men from a church youth group founded the club in a Dortmund pub, according to the club. The pub had pictures of the local Borussia brewery on its walls, and the name stuck. Borussia is Latin for Prussia. The first kit was blue and white, and black and yellow came around 1913.',
                'Which club has the best name story?', '#footballhistory #bvb #borussiadortmund #originstory'),
    sources=[('1909 – The founding years (BVB)', 'https://bvb.de/de/en/borussia-dortmund/history/decades/1909.html'),
             ('It all started with an act of rebellion (BVB)', 'https://www.bvb.de/de/en/news/news-overview/news.html/eng/News/Overview/It-all-started-with-an-act-of-rebellion.html'),
             ('Von Blau-Weiß zu Schwarz-Gelb (BVB, German)', 'https://www.bvb.de/News/Uebersicht/Von-Blau-Weiss-zu-Schwarz-Gelb'),
             ('What does "Borussia" mean? (Bundesliga.com)', 'https://bundesliga.com/en/bundesliga/news/what-does-borussia-mean-dortmund-monchengladbach-name-explained-3337'),
             ('Borussia Dortmund (Wikipedia, cross-check)', 'https://en.wikipedia.org/wiki/Borussia_Dortmund')],
    note='19 December 1909 was a Sunday. The club’s own pages say 18 founders, and admit parts of the story rest on later memories, so the reel says "according to the club". I did not say WHY they chose black and yellow, because no source gives a reason. The chaplain who opposed their football is mentioned lightly in the reel (kept out of the meeting) and not in the caption. The black-and-yellow date is "around 1913" (BVB says 1912/13, Wikipedia 1913).')

add(due='2027-01-10T15:00:00+02:00', series='This Day in History', topic='Macclesfield 2-1 Crystal Palace, FA Cup 2026', exp='EXP-OPEN-YEAR', track='I Got You (from 0:42)',
    file='2027-01-10_1500_thisday-macclesfield.mp4', cover=1200, slug='td-macclesfield',
    caption=cap('Macclesfield beat FA Cup holders Crystal Palace a year ago today.',
                'Macclesfield, in the National League North, were 117 places below Palace in the pyramid. Paul Dawson headed them in front before half-time, Isaac Buckley-Ricketts added a second just before the hour, and Palace replied with a late free kick from Yéremy Pino.',
                'Where does this rank among FA Cup shocks?', '#footballhistory #facup #macclesfield #crystalpalace #onthisday'),
    sources=[('Macclesfield 2-1 Crystal Palace: Silkmen stun holders (Sky Sports)', 'https://www.skysports.com/football/news/34651/13492565/macclesfield-2-1-crystal-palace-national-league-north-silkmen-stun-holders-in-biggest-shock-in-fa-cup-history'),
             ('Emirates FA Cup third round wrap: Saturday (The FA)', 'https://www.thefa.com/news/2026/jan/10/emirates-fa-cup-third-round-wrap-saturday-20261001'),
             ('Holders Crystal Palace suffer greatest FA Cup shock at Macclesfield Town (Al Jazeera)', 'https://www.aljazeera.com/amp/sports/2026/1/10/holders-crystal-palace-suffer-greatest-fa-cup-shock-at-macclesfield-town'),
             ('FA Cup takeaways (CBS Sports)', 'https://www.cbssports.com/soccer/news/fa-cup-scores-takeaways-crystal-palace-macclesfield-man-city-chelsea/'),
             ('Biggest FA Cup shock: Macclesfield stun Crystal Palace (ESPN)', 'https://africa.espn.com/football/story/_/id/47569807/biggest-fa-cup-shock-macclesfield-stun-crystal-palace')],
    note='Saturday 10 January 2026, so the post is "a year ago today". Sky and ESPN call it the biggest FA Cup shock ever; that is an opinion, so the reel does not say "biggest". The FA Cup third round is on Saturday 9 January 2027, the day before this goes out: look at the results that morning, because a new shock could change the tone of the question. One report mentioned a Macclesfield player who died in December 2025; the reel leaves that out and stays on the match. No crowd figure appears in any source. Variant A of EXP-OPEN: opens on the year.')

add(due='2027-01-10T20:00:00+02:00', series='Stat of the Day', topic='Samuel Eto’o, 18 Africa Cup of Nations goals', exp='', track='Overdrive (from 0:39)',
    file='2027-01-10_2000_stat-etoo.mp4', cover=1200, slug='stat-etoo',
    caption=cap('Samuel Eto’o scored 18 Africa Cup of Nations goals, still a record.',
                'He got them in 29 appearances across 6 tournaments between 2000 and 2010, and scored in every one. Laurent Pokou of Côte d’Ivoire is second with 14.',
                'Send this to an Africa Cup of Nations fan.', '#footballhistory #afcon #etoo #cameroon'),
    sources=[('TotalEnergies AFCON Records: No one scores like Eto’o (CAF)', 'https://www.cafonline.com/afcon2025/news/afcon-records-no-one-scores-like-eto-o/'),
             ('The TotalEnergies CAF Africa Cup of Nations’ greatest goal-scorers (CAF)', 'https://www.cafonline.com/afcon2025/news/the-totalenergies-caf-africa-cup-of-nations-greatest-goal-scorers-2025/'),
             ('The All-Time Top Scorers in AFCON History (beIN Sports, 2 Dec 2025)', 'https://www.beinsports.com/en-us/soccer/africa-cup-of-nations/articles/the-all-time-top-scorers-in-afcon-history-2025-12-02'),
             ('2026 Year in Review: Senegal’s triumph (CAF)', 'https://www.cafonline.com/afcon/news/2026-year-in-review-senegals-triumph-crowns-unforgettable-totalenergies-caf-afcon-in-morocco/')],
    note='CAF’s own record pages pre-date AFCON 2025 (December 2025 to January 2026); the check that it still stands is indirect: the top scorer at that tournament had only 5 goals. Post 9 (the quiz) is also about the Africa Cup of Nations, three days earlier.')

add(due='2027-01-11T00:00:00+02:00', series='The Streets Won’t Forget', topic='Greece win Euro 2004', exp='', track='Nostalgia (from 0:24)',
    file='2027-01-11_0000_streets-greece2004.mp4', cover=1500, slug='streets-greece',
    caption=cap('Greece won Euro 2004 as 150–1 outsiders.',
                'They beat the hosts Portugal in the opener, went through the group on goals scored, then beat holders France 1–0 and the Czech Republic with a silver goal. In the final in Lisbon on Sunday 4 July 2004, Angelos Charisteas headed the only goal, and Otto Rehhagel’s Greece were champions of Europe.',
                'Send this to someone who remembers Euro 2004.', '#footballhistory #euro2004 #greece #ottorehhagel', streets=True),
    sources=[('Greece spoil party for hosts Portugal (UEFA.com)', 'https://uefa.com/uefaeuro/history/news/0254-0d7b43a5f08b-621753d2d96b-1000--greece-spoil-party-for-hosts-portugal'),
             ('Greece edge through despite Russia loss in EURO 2004 Group A (UEFA.com)', 'https://uefa.com/uefaeuro/history/news/0254-0d7b42af8cb8-ceb7e56b1d14-1000--greece-edge-through-despite-russia-loss-in-euro-2004-group-a'),
             ('Slick Greece shock holders France in EURO 2004 quarter-finals (UEFA.com)', 'https://www.uefa.com/uefaeuro/history/news/0254-0d7b2525d006-ee6773aa3e1b-1000--slick-greece-shock-holders-france-in-euro-2004-quarter-finals/'),
             ('Dellas delights Greece and stuns Czech Republic in EURO 2004 semi-final (UEFA.com)', 'https://www.uefa.com/news/newsid=203858.html'),
             ('Greece crowned kings of Europe after EURO 2004 final win against hosts Portugal (UEFA.com)', 'https://uefa.com/uefaeuro/history/news/0254-0d7b673abd33-d04e3bb2cd62-1000--greece-crowned-kings-of-europe-after-euro-2004-final-win-ag'),
             ('Portugal v Greece, 04 July 2004 (11v11)', 'https://www.11v11.com/matches/portugal-v-greece-04-july-2004-253488/'),
             ('Otto Rehhagel: the king who turned 150/1 Greek outsiders into champions of Europe (Sports Illustrated)', 'https://www.si.com/soccer/2019/07/19/otto-rehhagel-king-who-turned-1501-greek-outsiders-champions-europe'),
             ('Remembering the short-lived silver goal (Planet Football)', 'https://www.planetfootball.com/nostalgia/remembering-short-lived-silver-goal-2004-czech-side-robbed')],
    note='The odds differ by source (UEFA and Sports Illustrated say 150-1, an older UEFA profile 100-1, the Irish Times 250-1) and no source names a bookmaker, so the reel says "UEFA calls them the 150-1 outsiders". Group: 1–1 with Spain, 2–1 loss to Russia, through on goals scored (UEFA); I left out the group table. Minutes used: Karagounis 7th (UEFA, ESPN, FourFourTwo), Charisteas 65th v France, Dellas at the end of the first period of extra time (105+1), Charisteas 57th in the final. Venue of the quarter-final is Lisbon only. The Rehhagel quote is copied from UEFA exactly. I did not say Greece’s only major title: no source states it. Sunday 4 July 2004 (weekday computed).')
