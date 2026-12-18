# Batch 28 Dec 2026 - 4 Jan 2027: 21 reels. Used by mkreview4.py (review page) and, after approval, by the Buffer scheduling step.
# P = list of dicts: n, due (ISO, +02:00), series, topic, exp, track, secs (filled by mkreview4), cover (ms), file, folder, caption, sources, note
FOLLOW = 'Follow Football History Slices for a football history slice every day.'
def cap(hook, story, closer, tags, streets=False):
    tail = f'{FOLLOW}\n\nThe streets won’t forget.\n\n{tags}' if streets else f'{FOLLOW}\n\n{tags}'
    return f'{hook}\n\n{story}\n\n{closer}\n\n{tail}'

P = []
def add(**k): k['n'] = len(P) + 1; P.append(k)

add(due='2026-12-28T15:00:00+02:00', series='This Day in History', topic='Newcastle 7-1 Tottenham, 1996', exp='', track='Champions (from 0:27)',
    file='2026-12-28_1500_thisday-newcastle.mp4', cover=1200, slug='td-newcastle',
    caption=cap('Spurs lost 7–1 at Newcastle on this day in 1996.',
                'Alan Shearer scored in the 20th minute and Les Ferdinand made it 2–0 two minutes later. It was 4–0 by the 61st. Philippe Albert, Shearer and Robert Lee added three more, and Spurs got one back in the 89th.',
                'Which Newcastle team of the 90s would you bring back?', '#footballhistory #newcastleunited #premierleague #onthisday'),
    sources=[('Back in Tyne: Five memorable victories against Spurs | NUFC', 'https://www.newcastleunited.com/en/news/back-in-tyne-five-memorable-victories-against-spurs'),
             ('Newcastle United v Tottenham Hotspur, 28 December 1996 - 11v11 match report', 'https://www.11v11.com/matches/newcastle-united-v-tottenham-hotspur-28-december-1996-22749/'),
             ('Spurs drown in a sea of black of white (Irish Times)', 'https://irishtimes.com/sport/spurs-drown-in-a-sea-of-black-of-white-1.119882'),
             ('OTD - 28 December (Premier League)', 'https://premierleague.com/news/749746'),
             ('A forensic analysis of Newcastle 7 -1 Spurs, December 1996 (Planet Football)', 'https://www.planetfootball.com/nostalgia/forensic-analysis-newcastles-7-1-demolition-spurs-december-1996')],
    note='Goals: Shearer 20 and 82, Ferdinand 22 and 59, Lee 61 and 88, Albert 79; Nielsen 89 for Spurs. Crowd 36,308. I left out any "record win" claim: it was the joint-best Premier League win at St James’ Park at the time, not a record. Spurs also feature in post 4.')

add(due='2026-12-28T20:00:00+02:00', series='Stat of the Day', topic='Gerd Müller, 365 Bundesliga goals', exp='EXP-CLOSER-SEND (A)', track='Success (from 0:09)',
    file='2026-12-28_2000_stat-muller.mp4', cover=1200, slug='stat-muller',
    caption=cap('Gerd Müller scored 365 Bundesliga goals, and nobody has scored more.',
                'He got them in 427 games for Bayern Munich. The next best total, Robert Lewandowski’s, is 312.',
                'Send this to a friend who thinks that record will fall.', '#footballhistory #bundesliga #gerdmuller #bayernmunich'),
    sources=[('Most Bundesliga goals scored by a player | Guinness World Records', 'https://www.guinnessworldrecords.com/world-records/478174-most-bundesliga-goals-scored-by-a-player'),
             ('Gerd Müller: the Bundesliga’s record goalscorer | Bundesliga', 'https://www.bundesliga.com/en/bundesliga/news/gerd-muller-bayern-munich-record-goalscorer-bomber-24191'),
             ('Gerd Müller’s career in numbers (FC Bayern)', 'https://fcbayern.com/en/news/2020/11/gerd-muller-s-career-in-numbers'),
             ('From Robert Lewandowski to Gerd Müller: Bundesliga goal records', 'https://www.bundesliga.com/en/bundesliga/news/from-robert-lewandowski-to-gerd-muller-bundesliga-goal-records-24333')],
    note='Wording avoids exact season ranges. I did not use the Bundesliga.com claim about the date of his last goal. Müller also appears in post 11 (Messi’s 85-goal rival).')

add(due='2026-12-29T00:00:00+02:00', series='Did You Know?', topic='The first World Cup substitute, 1970', exp='', track='Feels Good (from 0:00)',
    file='2026-12-29_0000_dyk-firstsub.mp4', cover=1200, slug='dyk-sub',
    caption=cap('The first World Cup substitute came on in 1970.',
                'In the opening match at the Azteca on Sunday 31 May 1970, USSR’s Anatoliy Puzach replaced Viktor Serebryanikov at half-time against Mexico. It finished 0–0. Each team could now use 2 substitutes.',
                'Which substitute do you remember best?', '#footballhistory #worldcup #didyouknow #mexico70'),
    sources=[('First substitution at a FIFA World Cup | Guinness World Records', 'https://www.guinnessworldrecords.com/world-records/481757-first-substitution-at-a-fifa-world-cup'),
             ('45 days to go: The World Cup’s first substitute (FIFA.com)', 'https://inside.fifa.com/en/news/45-days-to-go-2945876'),
             ('Moments and innovations from 1970 World Cup in Mexico that shaped soccer today (ESPN)', 'https://africa.espn.com/espn/feature/story/_/id/29209012/moments-innovations-1970-world-cup-mexico-shaped-soccer-today'),
             ('World Cup 1970: Cards, political tension and guaranteed spots (Al Jazeera)', 'https://www.aljazeera.com/sports/2022/11/7/profile-fifa-world-cup-1970')],
    note='The substitution was at half-time (no exact minute). Coach Gavriil Kachalin. The match was the tournament opener.')

add(due='2026-12-29T15:00:00+02:00', series='This Day in History', topic='Tottenham 6-4 Reading, 2007', exp='', track='Campfire Sunset (from 0:00)',
    file='2026-12-29_1500_thisday-spurs-reading.mp4', cover=1200, slug='td-spurs',
    caption=cap('Tottenham 6, Reading 4 on this day in 2007.',
                'Ten goals, and seven of them came in about 20 minutes. Reading went 4–3 up in the 74th minute. Then Malbranque, Defoe and Berbatov scored between the 76th and 83rd, and Berbatov finished with four.',
                'Send this to a Spurs fan who was there.', '#footballhistory #tottenham #premierleague #berbatov'),
    sources=[('Spurs edge ten-goal thriller (Sky Sports)', 'https://www.skysports.com/football/news/3010255/spurs-edge-ten-goal-thriller'),
             ('The Knowledge | Reading | Who stole the show last time we played at Reading? (Tottenham Hotspur)', 'https://www.tottenhamhotspur.com/news/1015815/the-knowledge-reading-who-stole-the-show-last-time-we-played-at-reading'),
             ('Berbatov highlights finer side to Spurs (Irish Times)', 'https://www.irishtimes.com/sport/berbatov-highlights-finer-side-to-spurs-1.995445'),
             ('Tottenham Hotspur v Reading, 29 December 2007 - 11v11 match report', 'https://www.11v11.com/matches/tottenham-hotspur-v-reading-29-december-2007-279837/')],
    note='Berbatov 7, 63, 73, 83; Malbranque 76; Defoe 79. Reading: Cissé 16, Ingimarsson 53 (a header), Kitson 69 and 74. Crowd 36,178. Sources differ by a minute on Berbatov’s third (72 or 73), so the reel gives no minute for it. Spurs again after post 1 (day before): swap candidate if you want less repetition.')

add(due='2026-12-29T20:00:00+02:00', series='Stat of the Day', topic='Sadio Mané, fastest Premier League hat-trick', exp='EXP-CLOSER-ASK (B)', track='Bring It (from 0:48)',
    file='2026-12-29_2000_stat-mane.mp4', cover=1200, slug='stat-mane',
    caption=cap('Sadio Mané’s hat-trick took 2 minutes 56 seconds.',
                'It is the fastest in Premier League history. Southampton beat Aston Villa 6–1 on Saturday 16 May 2015, and Mané scored in the 13th, 14th and 16th minutes. He beat Robbie Fowler’s 1994 record of 4 minutes 33 seconds.',
                'Who do you think will break it?', '#footballhistory #premierleague #sadiomane #southampton'),
    sources=[('Fastest hat-trick in a football (soccer) English Premier League match | Guinness World Records', 'https://www.guinnessworldrecords.com/world-records/385454-fastest-hat-trick-in-a-football-soccer-english-premier-league-match'),
             ('Southampton 6-1 Aston Villa (16 May, 2015) Game Analysis - ESPN (UK)', 'https://www.espn.co.uk/football/report/_/gameId/395428'),
             ('Southampton’s Sadio Mane breaks Robbie Fowler’s record with fastest ever Premier League hat-trick (Sky Sports)', 'https://www.skysports.com/football/news/9852435/southamptons-sadio-mane-breaks-robbie-fowlers-record-with-fastest-ever-premier-league-hat-trick'),
             ('Fastest Premier League Hat Trick In History | Opta Analyst', 'https://theanalyst.com/2024/09/fastest-premier-league-hat-trick-in-history')],
    note='Record still standing per Guinness and the Opta Analyst page (Sept 2024); I did not find a 2026 source that confirms it again.')

add(due='2026-12-30T00:00:00+02:00', series='Guess Who?', topic='Michel Platini', exp='', track='Beautiful You Are (from 0:30)',
    file='2026-12-30_0000_guess-who.mp4', cover=1200, slug='guess-platini',
    caption=cap('Guess who: 9 goals in 5 matches at one European Championship.',
                'Clue 1 starts hard, and the clues get easier. No googling!',
                'Who is it? Say the name before the end of the reel.', '#footballhistory #guesswho #euro1984 #ballondor'),
    sources=[('EURO history makers: 1984 - Michel Platini (UEFA.com)', 'https://www.uefa.com/uefaeuro/history/news/0253-0d811e08aca4-9adde9d7b0f6-1000--euro-history-makers-1984-michel-platini'),
             ('EURO 1984: All you need to know (UEFA.com)', 'https://www.uefa.com/uefaeuro/history/news/025a-0eb3409cf5d7-59ea269c3fd2-1000--euro-1984-all-you-need-to-know'),
             ('EURO final tournament goals: All you need to know as Austria’s Schmid scores 900th goal (UEFA.com)', 'https://www.uefa.com/uefaeuro/history/news/025d-0f53f87d8dbc-b12ae5e7bfbd-1000--euro-final-tournament-goals-all-you-need-to-know/'),
             ('Ronaldo joins three-time Ballon d’Or winners (UEFA.com)', 'https://uefa.com/uefachampionsleague/news/021d-0e9a72999a12-6db4208239a1-1000--ronaldo-joins-three-time-ballon-d-or-winners'),
             ('Michel Platini (Larousse)', 'https://www.larousse.fr/encyclopedie/personnage/wd/138415')],
    note='The 9 goals is still the record at one Euros after Euro 2024. "First to win the Ballon d’Or 3 years in a row" is true (Messi later won 4 in a row, so the reel never says "only"). Ballon d’Or years rest on UEFA and Larousse (Britannica was blocked). He captained France to the 1984 title (France 2–0 Spain).')

add(due='2026-12-30T15:00:00+02:00', series='This Day in History', topic='Rangers 7-0 Hibernian, 1995', exp='', track='Reflections (from 1:00)',
    file='2026-12-30_1500_thisday-rangers-hibs.mp4', cover=1200, slug='td-rangers',
    caption=cap('Rangers 7, Hibernian 0 at Ibrox on this day in 1995.',
                'Gordon Durie scored four. Paul Gascoigne and Oleg Salenko scored too, in front of 44,692. Rangers finished the season as champions, on 87 points.',
                'Which Rangers team of the 90s was the best?', '#footballhistory #rangers #scottishfootball #onthisday'),
    sources=[('Rangers v Hibs 30 December 1995 | The Rangers Archives', 'https://therangersarchives.co.uk/?p=17201'),
             ('Weekend in numbers | SPFL', 'https://spfl.co.uk/news/weekend-in-numbers-46003'),
             ('1995–96 Rangers F.C. season (Wikipedia, cross-check)', 'https://en.wikipedia.org/wiki/1995%E2%80%9396_Rangers_F.C._season'),
             ('The day Paul Gascoigne’s fake booking got him a real one (Howler Magazine)', 'https://www.whatahowler.com/blog-201612the-day-paul-gascoignes-fake-booking-got-him-a-real-one-html/')],
    note='Durie 40, 52, 77, 85; Miller 30; Gascoigne 76; Salenko 82. The goal minutes rest on a single source (The Rangers Archives). I did not use the claim that Gascoigne’s booking cost him games.')

add(due='2026-12-30T20:00:00+02:00', series='Stat of the Day', topic='Real Madrid, the first 5 European Cups', exp='EXP-CLOSER-ASK (B)', track='Traka (from 0:24)',
    file='2026-12-30_2000_stat-realmadrid.mp4', cover=1200, slug='stat-realmadrid',
    caption=cap('Real Madrid won the first 5 European Cups in a row.',
                'From 1956 to 1960 they beat Reims, Fiorentina, Milan, Reims again and Eintracht Frankfurt in the finals. No club has matched five in a row since.',
                'Could any club do it today?', '#footballhistory #realmadrid #europeancup #championsleague'),
    sources=[('Madrid’s European Cup finals | UEFA Champions League 2013/14 | UEFA.com', 'https://www.uefa.com/uefachampionsleague/news/0250-0c51077e88f5-16d1b98c88fc-1000--madrid-s-european-cup-finals'),
             ('The greatest teams of all time: Real Madrid 1956-60 | UEFA.com', 'https://www.uefa.com/uefachampionsleague/news/0253-0d7ff5480c22-d63d36f4632d-1000--the-greatest-teams-of-all-time-real-madrid-1956-60'),
             ('When was the last UEFA Champions League three-peat? (beIN Sports)', 'https://prod.beinsports.com/en-us/soccer/uefa-champions-league/articles/when-was-the-last-uefa-champions-league-three-peat-2026-08-20'),
             ('Paris retain Champions League: Holders edge Arsenal on penalties | UEFA.com', 'https://www.uefa.com/uefachampionsleague/news/02a5-20c02e59f219-15e92acdc717-1000--paris-retain-champions-league-holders-edge-arsenal-on-penalties/')],
    note='Finals: 4–3 Reims, 2–0 Fiorentina, 3–2 Milan (after extra time), 2–0 Reims, 7–3 Eintracht Frankfurt (Hampden). Ajax and Bayern each won 3 in a row; Real Madrid again 2016 to 2018. PSG won in 2025 and 2026, so no run of 5 is close.')

add(due='2026-12-31T00:00:00+02:00', series='Quiz', topic='Who won the first Women’s World Cup? (1991)', exp='', track='Let’s Rock + Tick Tock + Bicycle Bell 01 (quiz mix)',
    file='2026-12-31_0000_quiz-wwc1991.mp4', cover=1500, slug='quiz',
    caption=cap('Quiz time: who won the first Women’s World Cup?',
                'It was played in China in 1991, with 12 teams. No googling! A, B, C or D?',
                'Send this to someone who thinks they know.', '#footballhistory #womensfootball #quiztime #womensworldcup'),
    sources=[('Remembering the first Women’s World Cup Final (FIFA.com)', 'https://inside.fifa.com/en/news/remembering-the-first-womens-world-cup-final'),
             ('The First Star: Thirty Years Ago The U.S. Women’s National Team Won the First Ever FIFA Women’s World Cup (US Soccer)', 'https://ussoccer.com/stories/2021/11/the-first-star'),
             ('Women’s World Cup 1991 (China) (RSSSF)', 'https://rsssf.org/tablesw/wwc91f.html'),
             ('Women’s World Cup game-changing moments No 3: China in 1991 (Guardian via inkl)', 'https://www.inkl.com/news/women-s-world-cup-game-changing-moments-no-3-china-in-1991')],
    note='Correct answer is A (USA), because the last three quizzes were C, B and D. USA 2–1 Norway on Saturday 30 November 1991 in Guangzhou, Michelle Akers 20 and 78, Medalen 29 for Norway. The FIFA tournament page says 2–0 by mistake; the other three sources say 2–1. The event was officially the FIFA Women’s World Championship.')

add(due='2026-12-31T15:00:00+02:00', series='This Day in History', topic='John Jensen’s only Arsenal goal, 1994', exp='', track='I Wish You Saw That (from 0:18)',
    file='2026-12-31_1500_thisday-jensen.mp4', cover=1200, slug='td-jensen',
    caption=cap('John Jensen scored his only Arsenal goal on this day in 1994.',
                'It came in the second half at Highbury, in his 98th game for the club. Arsenal lost 3–1 to QPR, with Gallen, Allen and Impey scoring for the visitors.',
                'Send this to an Arsenal fan who remembers it.', '#footballhistory #arsenal #premierleague #onthisday'),
    sources=[('MINUTES 61-75 (arsenal.com)', 'https://arsenal.com/node/91523'),
             ('John Jensen (premierleague.com)', 'https://premierleague.com/players/17'),
             ('John Jensen (Wikipedia)', 'https://en.wikipedia.org/wiki/John_Jensen'),
             ('We Were There When Jensen Scored….and Gallen, Allen and Impey ! (indyrs.co.uk)', 'https://www.indyrs.co.uk/?p=1061'),
             ('Arsenal vs. Queens Park Rangers Match Report, Saturday December 31, 1994 (FBref)', 'https://aws.fbref.com/en/matches/bf309042/Arsenal-Queens-Park-Rangers-December-31-1994-Premier-League')],
    note='arsenal.com gives the 64th minute, so the reel says "second half". 132 appearances in all competitions. Premier League only: 1 goal in 83 games. The crowd (32,393) is single-sourced, so it is not used. I left out the bung story. Arsenal again with post 13 (1 Jan).')

add(due='2026-12-31T20:00:00+02:00', series='Stat of the Day', topic='Messi, 91 goals in 2012', exp='EXP-CLOSER-SEND (A)', track='Overdrive (from 0:39)',
    file='2026-12-31_2000_stat-messi91.mp4', cover=1200, slug='stat-messi',
    caption=cap('Lionel Messi scored 91 goals in the 2012 calendar year.',
                '79 for Barcelona and 12 for Argentina. It is a Guinness World Record, and it beat Gerd Müller’s 85 from 1972.',
                'Send this to someone who says nobody will ever top it.', '#footballhistory #messi #worldrecord #barcelona'),
    sources=[('Most football goals scored in a calendar year | Guinness World Records', 'https://www.guinnessworldrecords.com/world-records/106274-most-football-goals-scored-in-a-calendar-year'),
             ('Stat of the day | 91: Messi’s goals in a calendar year (FC Barcelona)', 'https://www.fcbarcelona.com/en/football/first-team/news/1670444/-91-/featured'),
             ('Players with most goals in a calendar year (Planet Football, 28 Nov 2026)', 'https://www.planetfootball.com/stats-tables/players-with-most-goals-calendar-year'),
             ('Who is the top scorer of 2026? (Football365, 13 Dec 2026)', 'https://www.football365.com/news/top-scorers-2026-mbappe-haaland-kane')],
    note='Still the record as of December 2026 (Planet Football and Football365). Müller is in posts 2 and 11 this week; swap candidate if you prefer.')

add(due='2027-01-01T00:00:00+02:00', series='Origin Stories', topic='Why Brazil wear yellow', exp='', track='On Fire (from 0:09)',
    file='2027-01-01_0000_origin-brazilyellow.mp4', cover=1200, slug='origin-yellow',
    caption=cap('Brazil used to play in white.',
                'After losing the decisive match of the 1950 World Cup at the Maracanã, many fans came to see white as unlucky. In 1953 the newspaper Correio da Manhã ran a contest for a new kit, and a teenage illustrator from Rio Grande do Sul, Aldyr Garcia Schlee, won it. The yellow shirt first appeared in 1954.',
                'Which national kit do you love most?', '#footballhistory #brazil #footballkits #originstory'),
    sources=[('The origins of Brazil’s national jersey and its changing symbolism 70 years later (Global Voices)', 'https://globalvoices.org/2023/06/13/the-origins-of-brazils-national-jersey-and-its-changing-symbolism-70-years-later/'),
             ('Brazil 1958: The Real Birth of International Football’s Most Iconic Kit (90min)', 'https://www.90min.com/posts/brazil-1958-the-real-birth-of-international-football-s-most-iconic-kit'),
             ('New Jersey (99% Invisible)', 'https://99percentinvisible.org/episode/new-jersey/'),
             ('Designer of Iconic Brazil National Team Uniform Dies at 83 (Sports Illustrated)', 'https://www.si.com/soccer/2018/11/16/brazil-uniform-designer-dies-aldyr-schlee'),
             ('Uruguay, Maracana and the Brazilian national team jersey, ‘verde e amarela’ (MercoPress)', 'https://en.mercopress.com/2018/11/21/uruguay-maracana-and-the-brazilian-national-team-jersey-verde-e-amarela'),
             ('History of the Brazilian yellow jersey (Google Arts & Culture, Museu do Futebol)', 'https://artsandculture.google.com/exhibit/history-of-the-brazilian-yellow-jersey-how-the-yellow-gold-became-brazil-s-color-museu-do-futebol/VAKCCiIxN2jqKQ?hl=en'),
             ('Por que a Seleção Brasileira usa camisa amarela? (Lance!)', 'https://www.lance.com.br/lancepedia/por-que-a-selecao-brasileira-usa-camisa-amarela.html')],
    note='Sources disagree on the first match in yellow (a Chile qualifier, 28 Feb or 14 Mar 1954), so the post gives only the year. I did not open a FIFA or BBC page. In the 1958 final Brazil wore blue, so the post does not say they won it in yellow; it only says they won the 1958 World Cup. The contest was run with the federation (the CBD).')

add(due='2027-01-01T15:00:00+02:00', series='This Day in History', topic='Giroud’s scorpion kick, 2017', exp='', track='I Got You (from 0:42)',
    file='2027-01-01_1500_thisday-giroud.mp4', cover=1200, slug='td-giroud',
    caption=cap('Olivier Giroud’s scorpion kick came on New Year’s Day 2017.',
                'Arsenal beat Crystal Palace 2–0 at the Emirates. Giroud scored in the 17th minute, off the underside of the bar, from Sánchez’s delivery. FIFA gave it the Puskás Award on 23 October 2017.',
                'Where does it rank among the best goals you have seen?', '#footballhistory #arsenal #giroud #puskasaward'),
    sources=[('Arsenal vs Crystal Palace | Crystal Palace F.C.', 'https://www.cpfc.co.uk/matches/men/epl/2016-17/arsenal-vs-crystal-palace-2017-01-01/855352/'),
             ('Match report (arsenal.com)', 'https://arsenal.com/node/11327'),
             ('On This Day in 2017 – Olivier Giroud scores scorpion kick as Arsenal beat Palace (FourFourTwo)', 'https://www.fourfourtwo.com/news/on-this-day-in-2017-olivier-giroud-scores-scorpion-kick-as-arsenal-beat-palace-1609416037000'),
             ('Match Report: Arsenal 2-0 Crystal Palace (ITV News)', 'https://www.itv.com/news/2017-01-01/match-report-arsenal-2-0-crystal-palace'),
             ('Giroud’s Arsenal wondergoal wins FIFA Puskas Award (Goal.com)', 'https://www.goal.com/en/news/olivier-giroud-wins-fifa-puskas-award/e9bxv1bntfyg1j0v2vjdwxl50'),
             ('Giroud delighted to win Puskas award (premierleague.com)', 'https://www.premierleague.com/news/500421')],
    note='Iwobi headed the second (56). Crowd 59,975. Sources differ on who started the move, so the post says only "Sánchez’s delivery". Arsenal returns after post 10 (the day before). Alternative if you want a different club: Tottenham 5–3 Chelsea, 1 Jan 2015.')

add(due='2027-01-01T20:00:00+02:00', series='Stat of the Day', topic='Real Madrid, Barcelona and Athletic never relegated', exp='EXP-CLOSER-SEND (A)', track='Traka (from 0:24)',
    file='2027-01-01_2000_stat-athletic.mp4', cover=1200, slug='stat-athletic',
    caption=cap('Only 3 clubs have never been relegated from LaLiga.',
                'Real Madrid, Barcelona and Athletic Club have played every season since the league began in 1929.',
                'Send this to an Athletic Club fan.', '#footballhistory #laliga #athleticclub #realmadrid'),
    sources=[('An Unforgettable Honeymoon | LALIGA', 'https://www.laliga.com/en-US/news/an-unforgettable-honeymoon'),
             ('Athletic’s LaLiga 2026/27 opponents now confirmed (Athletic Club)', 'https://www.athletic-club.eus/en/news/2026/06/23/the-20-laliga-2026-27-sides-now-known/'),
             ('Match Pack: Athletic Club vs Real Madrid (LaLiga MD19) (Athletic Club)', 'https://www.athletic-club.eus/en/news/2024/12/03/match-pack-athletic-club-vs-real-madrid-laliga-md19/'),
             ('Have Barcelona and Real Madrid ever been relegated from La Liga? (Goal.com)', 'https://www.goal.com/en/news/have-barcelona-real-madrid-been-relegated-from-la-liga/1aha3d8yt25b31al5alcffj76l'),
             ('2025–26 La Liga (Wikipedia, cross-check)', 'https://en.wikipedia.org/wiki/2025%E2%80%9326_La_Liga')],
    note='I avoided any year-based count of seasons. 2025–26 was the 95th edition; Mallorca, Girona and Oviedo went down, and all three clubs stayed up (Barcelona champions, Real Madrid 2nd, Athletic 12th).')

add(due='2027-01-02T00:00:00+02:00', series='Strange But True', topic='Zaire v Brazil, 1974: the free-kick run', exp='', track='Overdrive (from 0:39)',
    file='2027-01-02_0000_sbt-zaire.mp4', cover=1200, slug='sbt-zaire',
    caption=cap('He ran out of the wall at the 1974 World Cup.',
                'Zaire were the first team from sub-Saharan Africa at a World Cup. On 22 June 1974, with Brazil 2–0 up late on, Mwepu Ilunga ran out of the wall before Rivellino could take a free kick and kicked the ball away. He was booked, and Brazil won 3–0.',
                'Have you ever seen anything stranger at a World Cup?', '#footballhistory #worldcup #zaire #strangebuttrue'),
    sources=[('22 juin 1974 : Le Zaïre entre dans l’histoire et en sort sans gloire (FIFA.com)', 'https://www.inside.fifa.com/fr/news/le-zaire-entre-dans-l-histoire-et-en-sort-sans-gloire-2380908'),
             ('Zaire v Brazil | Group 2 | 1974 FIFA World Cup Germany Highlights (FIFA+)', 'https://www.plus.fifa.com/en/content/zaire-v-brazil-first-round-1974-fifa-world-cup-germany-highlights/017aee40-c62f-4619-a002-07d26db6f5db'),
             ('Leopards roar to Germany 1974 (FIFA.com)', 'https://inside.fifa.com/en/news/leopards-roar-germany-1974-771439'),
             ('Ilunga reveals Zaire issues in 1974 (ESPN)', 'https://www.espn.com/soccer/league-name/story/1916727/headline'),
             ('World Cup Countdown: 11 Weeks to Go - Broken Promises, a Dictator & the Tragedy of Zaire 1974 (Sports Illustrated)', 'https://www.si.com/soccer/2018/04/07/world-cup-countdown-11-weeks-go-broken-promises-dictator-tragedy-zaire-1974'),
             ('The dark story of Zaire’s 9-0 defeat in the 1974 World Cup (History.co.uk)', 'https://www.history.co.uk/article/the-dark-story-of-zaires-9-nil-defeat-in-the-1974-world-cup')],
    note='YOUR CALL: several sources report that Zaire’s squad had been threatened and had bonuses withheld, and that Ilunga’s run is often explained by that. The post stays on the facts and does not quote him, and a lighter story could replace it. It was 2–0 (about the 78th minute) when the free kick came; Valdomiro scored the third at 79.')

add(due='2027-01-02T15:00:00+02:00', series='This Day in History', topic='Celtic 6-0 Kilmarnock, 2001', exp='', track='Champions (from 0:27)',
    file='2027-01-02_1500_thisday-celtic.mp4', cover=1200, slug='td-celtic',
    caption=cap('Celtic 6, Kilmarnock 0 on this day in 2001.',
                'Henrik Larsson scored four in the second half, in the 53rd, 69th, 72nd and 86th minutes. Chris Sutton added two, in the 31st and 61st. 59,380 were at Celtic Park.',
                'Send this to a Celtic fan.', '#footballhistory #celtic #larsson #scottishfootball'),
    sources=[('Celtic v Kilmarnock, 02 January 2001 - 11v11 match report', 'https://www.11v11.com/matches/celtic-v-kilmarnock-02-january-2001-3944/'),
             ('Celtic slam Kilmarnock 6-0 (Irish Times)', 'https://www.irishtimes.com/news/celtic-slam-kilmarnock-6-0-1.370804'),
             ('2nd January – Five Memorable Celtic Moments on This Day (The Celtic Star)', 'https://thecelticstar.com/2nd-january-five-memorable-celtic-moments-on-this-day/amp/')],
    note='The "Celtic’s 100th goal of the season" claim is single-sourced (Irish Times), so it is left out. I did not use Celtic v Rangers on 2 January 1988 because of the racist abuse story. Celtic and Rangers are both in this batch (1995 and 2001), a week apart.')

add(due='2027-01-02T20:00:00+02:00', series='Stat of the Day', topic='Lyon women, 8 Women’s Champions League titles', exp='EXP-CLOSER-ASK (B)', track='Bring It (from 0:48)',
    file='2027-01-02_2000_stat-lyon.mp4', cover=1200, slug='stat-lyon',
    caption=cap('Lyon’s women have won 8 Women’s Champions League titles.',
                'No club has won more: 2011, 2012, 2016 to 2020 and 2022. Barcelona have 4, and beat Lyon 4–0 in the 2026 final in Oslo.',
                'Can Barcelona catch them?', '#footballhistory #womensfootball #olympiquelyonnais #championsleague'),
    sources=[('Women’s Champions League records (UEFA.com)', 'https://www.uefa.com/womenschampionsleague/news/025b-0ef163bc672f-4f70d38ff3af-1000--women-s-champions-league-records'),
             ('Where the 2026 Women’s Champions League final was won (UEFA.com)', 'https://www.uefa.com/womenschampionsleague/news/02a5-20b2372a6365-2baba1547370-1000--where-the-2026-women-s-champions-league-final-was-won-barc/'),
             ('2025-26 Women’s Champions League: all the results (UEFA.com)', 'https://www.uefa.com/womenschampionsleague/news/029d-1ec473028e10-d6692ff08ff4-1000--2025-26-womens-champions-league-all-the-results/'),
             ('Barcelona push four past Lyon to win Champions League (RTE Sport)', 'https://www.rte.ie/sport/soccer/2026/0523/1574878-barcelona-push-four-past-lyon-to-win-champions-league/')],
    note='Barcelona’s 4 titles are 2021, 2023, 2024 and 2026. I did not verify Arsenal’s 2025 title, so the post says nothing about who is second. The final was on 23 May 2026.')

add(due='2027-01-03T00:00:00+02:00', series='Gone But Not Forgotten', topic='Ayresome Park, Middlesbrough', exp='', track='Reflections (from 1:00)',
    file='2027-01-03_0000_gone-ayresome.mp4', cover=1200, slug='gone-ayresome',
    caption=cap('Ayresome Park, Middlesbrough’s home for 92 years, is gone.',
                'It hosted World Cup matches in 1966, including North Korea 1, Italy 0 on 19 July, when Pak Doo-ik scored and Italy went out. The record crowd was 53,802, against Newcastle on 27 December 1949. The last competitive match was Middlesbrough 2, Luton Town 1 on 30 April 1995. A housing estate stands on the site now.',
                'Which old ground do you miss most?', '#footballhistory #middlesbrough #ayresomepark #gonebutnotforgotten'),
    sources=[('Ayresome Park (Wikipedia)', 'https://en.wikipedia.org/wiki/Ayresome_Park'),
             ('On this day in 1995: Middlesbrough say goodbye to Ayresome Park (FourFourTwo)', 'https://www.fourfourtwo.com/us/news/on-this-day-in-1995-middlesbrough-say-goodbye-to-ayresome-park-1588158056000'),
             ('On this day: Middlesbrough bid farewell to Ayresome Park (Sports Mole)', 'https://www.sportsmole.co.uk/football/middlesbrough/on-this-day/feature/on-this-day-middlesbrough-bid-farewell-to-ayresome-park_398014.html'),
             ('Memories of 1966 (Gazette Live)', 'https://www.gazettelive.co.uk/sport/football/football-news/we-cheered-for-north-korea-3850729'),
             ('Middlesbrough v Newcastle United, 27 December 1949 - 11v11 match report', 'https://www.11v11.com/matches/middlesbrough-v-newcastle-united-27-december-1949-71265/'),
             ('Ayresome Park | Home of Middlesbrough FC 1903-1995 (FootballGroundGuide)', 'https://footballgroundguide.com/clubs/middlesbrough-ayresome-park'),
             ('El David coreano derrota al Goliat italiano (FIFA.com)', 'https://www.inside.fifa.com/es/news/el-david-coreano-derrota-al-goliat-italiano-2860332')],
    note='The 1966 matches there: 12 July USSR 3–0 North Korea, 15 July North Korea 1–1 Chile, 19 July North Korea 1–0 Italy. Sources differ on the minute of Pak Doo-ik’s goal (41 or 42) and on the Italy crowd, so neither is used. I avoid "last ever match" because the last competitive game was on 30 April 1995.')

add(due='2027-01-03T15:00:00+02:00', series='This Day in History', topic='The Three v The Six, Wembley, 1973', exp='', track='Campfire Sunset (from 0:00)',
    file='2027-01-03_1500_thisday-threesix.mp4', cover=1200, slug='td-threesix',
    caption=cap('The Three beat The Six at Wembley on this day in 1973.',
                'Britain, Ireland and Denmark had just joined the Common Market, so a match was played to celebrate. Bobby Charlton captained The Three, in his first Wembley game for almost 3 years, and they beat the six existing members 2–0 in front of 36,500.',
                'Send this to someone who loves a strange fixture.', '#footballhistory #wembley #bobbycharlton #onthisday'),
    sources=[('The Three versus The Six: how politics brought Charlton and Beckenbauer back to Wembley 50 years ago (Inside World Football)', 'https://www.insideworldfootball.com/2023/01/03/three-versus-six-politics-brought-charlton-beckenbauer-back-wembley-50-years-ago/'),
             ('Getting into Europe: The 1973 Common Market Match (When Saturday Comes)', 'https://www.wsc.co.uk/stories/getting-into-europe-the-1973-common-market-match/'),
             ('When Three Beat Six: The Common Market Match (By Far the Greatest Team)', 'https://www.byfarthegreatestteam.com/posts/three-beat-six-common-market-match/'),
             ('The Three v The Six, 03 January 1973 - 11v11 match report', 'https://www.11v11.com/matches/british-three-v-common-market-six-03-january-1973-232278/'),
             ('THE COMMON MARKET MATCH – WHEN FOOTBALL MET ECONOMICS (The Football Historian)', 'https://www.thefootballhistorian.com/post/2018/03/16/the-common-market-match-when-football-met-economics-my-piece-for-the-football-pink')],
    note='Ramsey managed The Three, Schön The Six, and Netzer captained the Six. Goal minutes are single-source, so the reel says "early in the second half" for Jensen (after a Charlton cross) and 70 for Stein. I did not use the Back Page Football claim that Ball scored the second. I did not claim it was Charlton’s final Wembley appearance.')

add(due='2027-01-03T20:00:00+02:00', series='Stat of the Day', topic='Zagallo, Beckenbauer and Deschamps', exp='', track='Success (from 0:09)',
    file='2027-01-03_2000_stat-triple.mp4', cover=1200, slug='stat-triple',
    caption=cap('3 men have won the World Cup as a player and as a coach.',
                'Mário Zagallo, Franz Beckenbauer and Didier Deschamps. Zagallo won in 1958, 1962 and 1970, Beckenbauer in 1974 and 1990, and Deschamps in 1998 and 2018.',
                'Which manager could be next?', '#footballhistory #worldcup #beckenbauer #deschamps'),
    sources=[('Didier Deschamps Becomes Third to Win World Cup as Player and Manager (Sports Illustrated)', 'https://www.si.com/soccer/2018/07/15/world-cup-wins-manager-player-zagallo-beckenbauer-deschamps'),
             ('Who has won the World Cup as a player and a manager? (ESPN)', 'https://www.espn.com.sg/soccer/story/_/id/48838254/who-won-world-cup-player-manager'),
             ('Participating in the World Cup as Player and as Coach (RSSSF)', 'https://rsssf.org/players/wk-playercoach.html'),
             ('Spain unprecedented global double, new milestones, historic World Cup 2026 (FIFA)', 'https://inside.fifa.com/en/news/spain-unprecedented-global-double-new-milestones-historic-world-cup-2026')],
    note='The list is still three after 2026 by my reading: Spain won 1–0 after extra time against Argentina on 19 July 2026, and no source says explicitly that the list stayed at three, so the post says "3 men have" without "only".')

add(due='2027-01-04T00:00:00+02:00', series='The Streets Won’t Forget', topic='Liverpool, Istanbul 2005', exp='', track='Nostalgia (from 0:24)',
    file='2027-01-04_0000_streets-istanbul.mp4', cover=1500, slug='streets-liverpool',
    caption=cap('Istanbul, 2005: Liverpool were 3–0 down at half-time.',
                'Maldini scored inside the first minute and Crespo added two before the break. Then Gerrard, Šmicer and Alonso scored in about six minutes, and Dudek’s saves won it on penalties, 3–2. They call it the Miracle of Istanbul.',
                'Send this to a Liverpool fan who was there.', '#footballhistory #liverpoolfc #istanbul2005 #championsleague', streets=True),
    sources=[('2004/05 AC Milan 3-3 Liverpool FC (2-3 on pens): Report (UEFA.com)', 'https://www.uefa.com/uefachampionsleague/news/01e8-0e7502f7f2cb-2ca1e01eea38-1000--2004-05-ac-milan-3-3-liverpool-fc-2-3-on-pens-report/'),
             ('Steven Gerrard and Cafu on the 2005 UEFA Champions League final between Liverpool and AC Milan (UEFA.com)', 'https://www.uefa.com/uefachampionsleague/news/0281-181857da3b19-bf9253510a18-1000--gerrard-cafu-on-miracle-of-istanbul/'),
             ('Miracle of Istanbul: 2005 Champions League final in the words of Liverpool’s unlikely heroes (UEFA.com)', 'https://www.uefa.com/uefachampionsleague/news/025d-0f782b45c942-3e20b8c30dfa-1000--miracle-of-istanbul-an-oral-history-of-liverpool-s-2005-champio/'),
             ('Liverpool pull off greatest comeback (Irish Times)', 'https://www.irishtimes.com/news/liverpool-pull-off-greatest-comeback-1.1177927'),
             ('Inside half-time of Liverpool’s Istanbul 2005 miracle with Steven Gerrard (liverpoolfc.com)', 'https://www.liverpoolfc.com/news/inside-half-time-liverpools-istanbul-2005-miracle-steven-gerrard?amp=1'),
             ('AC Milan v Liverpool, 25 May 2005 - 11v11 match report', 'https://www.11v11.com/matches/ac-milan-v-liverpool-25-may-2005-197776/')],
    note='Wednesday 25 May 2005, Atatürk Olympic Stadium. Crespo 39 and 44, Gerrard 54, Šmicer 56, Alonso 59 or 60 (the rebound after Dida saved his penalty). Dudek saved from Pirlo and Shevchenko; Serginho missed. Sources differ on when the fans sang You’ll Never Walk Alone, so the reel says only that they kept singing. Safe wording used: "inside the first minute".')
