# Check A (data): weekly compilation 13 Dec 2026

Checked file: `longform/2026-12-13-weekly-compilation/clean.md` as revised at 2026-12-12 23:50:13Z (sha1 0aca99d8b674d5bbb196d1aba4ff72b233efa86e). NB: clean.md changed while this check ran (the 23:43Z version was replaced); every check below runs against the 23:50Z text, and a phrase-binding test in `check_a.py` confirms all checked phrases are present in it. If clean.md changes again, re-run `python3 checka/check_a.py`.

Method: own code (`checka/check_a.py`, output `checka/check_a_out.txt`; exploration dumps `explore*.py`). datapoints.py/.txt not used. Raw = get-dataset-items responses, item = items[0].

Post-match files confirmed: City `statistics.json`, `lineups.json`, `incidents.json`, `shotmap.json`, `averagePositions.json`, `meta.json` are from the 8 Dec 23:36-23:39Z review pull (runs-review.md); `statistics.json` lineups == `lineups.json`; `fresh-match-lineups.json` is the 7 Dec preview and was NOT used. Málaga files from raw/review/, Barça = away side; standings are post-match (Barça P17).

## Items checked: 138 (PASS 135, FAIL 1, NOTE/unverifiable in raw 2)

| # | Claim | Result | Recomputed | Source |
|---|---|---|---|---|
| 0 | City lineups used are post-match: statistics.json lineups == lineups.json (review pull) | PASS | equal | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json vs lineups.json; runs-review.md |
| 0 | fresh-match-lineups.json is the PRE-match (7 Dec) file, not used | PASS | differs from post-match lineups (preview file) | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/runs.md |
| 0 | City meta is finished match | PASS | finished | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/meta.json |
| 0 | Málaga meta is finished match | PASS | finished | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/meta.json |
| 0 | Barça played Málaga as away team | PASS | FC Barcelona | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/meta.json |
| 1 | Lost 4-2 to PSG, in October (PSG home => Paris) | PASS | Paris Saint-Germain 4-2 FC Barcelona 2026-10-20 | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/team-2817-postmatch-noSquad.json lastMatches[16938793] |
| 2 | five days later | PASS | 5 days (20 Oct -> 25 Oct) | same, lastMatches 16938793/16421080 |
| 3 | Real Madrid won 2-1 at our place | PASS | FC Barcelona 1-2 Real Madrid | same, lastMatches[16421080] |
| 4 | No Lamine, no Pedri, no De Jong v City | PASS | [('Frenkie de Jong', 'missing'), ('Lamine Yamal', 'missing'), ('Pedri', 'missing')] | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/lineups.json home.missingPlayers |
| 5 | Barça won 2-1 v City | PASS | 2-1 | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/meta.json |
| 6 | Same eleven at Málaga (11/11) | PASS | overlap 11/11 | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/lineups.json + matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/statistics-incidents-lineups.json |
| 7 | La Rosaleda | PASS | La Rosaleda | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/meta.json |
| 8 | Won 6-0 at Málaga | PASS | 0-6 | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/meta.json |
| 9 | Fermín scored two at Málaga | PASS | 2 goals | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/statistics-incidents-lineups.json incidents/lineups |
| 10 | Jesus came off the bench and scored two | PASS | substitute=True, goals=2 | same |
| 11 | Played the four elite opponents 5 times this season | PASS | 5: [('Paris Saint-Germain', (4, 2), 'FC Barcelona'), ('FC Barcelona', (1, 2), 'Real Madrid'), ('Atlético Madrid', (1, 2), 'FC Barcelona'), ('FC Barcelona', (2, 1), 'Atlético Madrid'), ('FC Barcelona', (2, 1), 'Manchester City')] | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/team-2817-postmatch-noSquad.json lastMatches (season from Jul 2026) |
| 12 | Won 3, lost 2 | PASS | W3 L2 | derived, same 5 |
| 13 | 9 scored, 9 conceded | PASS | 9-9 | derived |
| 14 | All three wins by a single goal | PASS | [1, 1, 1] | derived |
| 15 | xG 1.34 v 0.82 | PASS | 1.34/0.82 | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json ALL expectedGoals |
| 16 | 16 shots to 8 | PASS | 16/8 | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json ALL totalShotsOnGoal |
| 17 | City hit the woodwork twice | PASS | 2 | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json ALL hitWoodwork |
| 18 | "On Tuesday" = City match day | PASS | Tuesday 08 Dec 21:00 CET | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/meta.json startTimestamp |
| 19 | Goal difference of zero against the best | PASS | 0 | derived |
| 20 | ESPN piece "on the day of the City match" (8 Dec) | PASS | sweep #1 date 8 Dec 2026; match 2026-12-08 | sweep.md #1 + meta.json |
| 21 | Ground duels 44 of 85 | PASS | 44/85 (52%) | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json ALL groundDuelsPercentage |
| 22 | Aerial duels 2 of 10 | PASS | 2/10 (20%) | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json ALL aerialDuelsPercentage |
| 23 | Martín 0 key passes v City | PASS | 0 | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/lineups.json home Gerard Martín keyPass (absent) |
| 24 | Martín 0 crosses attempted v City | PASS | 0 | same, totalCross |
| 25 | Martín won 8 duels v City | PASS | 8 | same, duelWon |
| 26 | "Four days later" (8 Dec -> 12 Dec) | PASS | 4 calendar days (3d 21.5h) | both meta.json |
| 27 | Martín 6 key passes at Málaga | PASS | 6 | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/statistics-incidents-lineups.json lineups.away Gerard Martín |
| 28 | ... the most on the pitch | PASS | max 6; next ('Karim Adeyemi', 5) | same, both teams |
| 29 | Martín set up Fermín's headed second goal | PASS | 33' assist Gerard Martín, bodyPart head, 0-2 | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/incidents + shotmap |
| 30 | v City: Fermín scored the first | PASS | [(78, 'Raphinha', 'Dani Olmo'), (34, 'Fermín López', None)] | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/incidents.json |
| 31 | Fermín 3 key passes v City | PASS | 3 | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/lineups.json Fermín keyPass |
| 32 | Olmo laid on Raphinha's winner | PASS | 78' Raphinha assist Dani Olmo | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/incidents.json |
| 33 | Olmo 2 big chances created v City | PASS | 2 | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/lineups.json Olmo bigChanceCreated |
| 34 | "pairing produced both goals" (Fermín goal + Olmo assist) | PASS | 2 Barça goals | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/incidents.json |
| 35 | Started all 11 again | PASS | 11/11 | see #6 |
| 36 | Fermín 58 minutes at Málaga | PASS | 58 | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/lineups.away Fermín |
| 37 | Fermín 5 shots | PASS | lineup 5, shotmap 5 | lineups + shotmap |
| 38 | Fermín 1.22 xG | PASS | 1.216 / shotmap sum 1.2160 | same |
| 39 | Olmo 141 touches | PASS | 141 | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/lineups.away Olmo touches |
| 40 | ... more than anyone on the pitch | PASS | next ('Pau Cubarsí', 121) | both teams |
| 41 | Olmo 113 of 116 passes | PASS | 113/116 | same |
| 42 | Málaga bottom of the table | PASS | pos 20 of 20 | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/team-2817-postmatch-noSquad.json standings.tables[0] |
| 43 | Málaga without a league win after 16 games | PASS | P16 W0 D5 L11 | same |
| 44 | standings are post-Málaga (Barça P17 incl. 6-0) | PASS | 17 | same |
| 45 | Gavi 16 minutes at Málaga | PASS | 16 | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/lineups.away Gavi |
| 46 | Gavi came on for Raphinha | PASS | 74' for Raphinha | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/incidents substitution |
| 47 | Barça conceded 18 in 17 league games | PASS | 18 in 17 | standings |
| 48 | Real Madrid conceded 14 | PASS | 14 in 16 | standings |
| 49 | Athletic and Espanyol 16 each | PASS | Ath 16 in 15, Esp 16 in 15 | standings |
| 50 | "all having played fewer matches" | PASS | 16,15,15 | standings |
| 51 | Only those three teams have conceded fewer than 18 in total | PASS | [('Real Madrid', 14, 16), ('Athletic Club', 16, 15), ('Espanyol', 16, 15)] | standings |
| 52 | "just over one a game" (18/17) | PASS | 1.059 | standings, derived |
| 52.1 | "Second-best in the league" (goals against per game) | PASS | rank 2; top3 per game [('Real Madrid', 0.875), ('FC Barcelona', 1.059), ('Athletic Club', 1.067), ('Espanyol', 1.067)] | standings, derived |
| 52.2 | "level with Athletic Club and Espanyol (16 in 15)" per game | PASS | Barça 1.059 v 1.067 (Barça marginally better; level to 2 dp: 1.06 v 1.07) | standings, derived |
| 52.3 | "well behind Real Madrid (14 in 16)" | PASS | 14 in 16 = 0.875 | standings |
| 52.4 | Athletic and Espanyol "16 in 15" | PASS | 15,15 | standings |
| 53 | Málaga 3 big chances | PASS | 3 | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/statistics ALL bigChanceCreated |
| 54 | missed all 3 | PASS | missed 3, scored 0 | bigChanceMissed/Scored |
| 55 | Málaga hit the woodwork once | PASS | 1 | hitWoodwork |
| 56 | Málaga 1.00 xG | PASS | 1.00 | expectedGoals |
| 57 | Clean sheet | PASS | 0 | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/meta.json |
| 58 | Rodri off at half-time | PASS | [(46, 'Rodri', 'Marc Bernal')] | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/incidents substitutions |
| 59 | Fermín, Gordon and Eric García off just before the hour (58') | PASS | ['Anthony Gordon', 'Eric García', 'Fermín López'] | same |
| 60 | Cancelo set up Jesus's first goal | PASS | [(76, 'João Cancelo'), (80, 'Karim Adeyemi')] | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/incidents goals |
| 61 | Adeyemi set up his second | PASS | see above | same |
| 62 | Balde found Adeyemi for the sixth | PASS | 85' Karim Adeyemi assist Alejandro Balde | same |
| 63 | "four days after City" (same eleven) | PASS | see #26 |  |
| 64 | 1st half Barça 10 shots | PASS | 1ST totalShotsOnGoal home=10 | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json 1ST totalShotsOnGoal |
| 65 | City 2 | PASS | 1ST totalShotsOnGoal away=2 | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json 1ST totalShotsOnGoal |
| 66 | 1st half xG 0.79 | PASS | 1ST expectedGoals home=0.79 | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json 1ST expectedGoals |
| 67 | v 0.13 | PASS | 1ST expectedGoals away=0.13 | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json 1ST expectedGoals |
| 68 | 2nd half shots 6 each (home) | PASS | 2ND totalShotsOnGoal home=6 | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json 2ND totalShotsOnGoal |
| 69 | (away) | PASS | 2ND totalShotsOnGoal away=6 | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json 2ND totalShotsOnGoal |
| 70 | City 2nd-half xG 0.69 | PASS | 2ND expectedGoals away=0.69 | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json 2ND expectedGoals |
| 71 | Barça 0.55 | PASS | 2ND expectedGoals home=0.55 | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json 2ND expectedGoals |
| 72 | City won 54% of 2nd-half duels | PASS | 2ND duelWonPercent away=54% | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json 2ND duelWonPercent |
| 73 | possession 58% before break | PASS | 1ST ballPossession home=58% | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json 1ST ballPossession |
| 74 | 57% after | PASS | 2ND ballPossession home=57% | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json 2ND ballPossession |
| 75 | Rodri, Olmo, Fermín midfield v City (all started) | PASS | all in XI | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/lineups.json |
| 76 | Decisive moment belonged to Olmo and Raphinha (78' winner) | PASS | see #32 | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/incidents.json |
| 77 | Five games v the best, level on goals, last three won | PASS | last3 ['2026-11-08', '2026-12-02', '2026-12-08'] won=[True, True, True] | derived |
| 78 | Lamine is still out (Málaga) | PASS | missing | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/lineups.away.missingPlayers |
| 79 | Next: Real Zaragoza v Barça, Copa del Rey | PASS | Real Zaragoza v FC Barcelona (Copa del Rey) | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/team-2817-postmatch-noSquad.json nextMatches[0] |
| 80 | Tuesday night (CET) | PASS | Tue 15 Dec 21:00 CET | same startTimestamp |
| 81 | Wednesday morning in Sydney | PASS | Wed 16 Dec 07:00 AEDT | same |
| 82 | "Saturday" = Málaga match day | PASS | Sat 12 Dec 18:30 CET / Sun 04:30 Syd | matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/meta.json |
| 83 | Joan García had to make 5 saves v City | PASS | player saves 5, team 5 | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/lineups.json Joan García saves; statistics.json goalkeeperSaves |
| 84 | Martín's average position higher than Koundé's | PASS | Martín X 42.4 v Koundé X 37.4 | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/averagePositions.json home |
| 85 | "improved once Maresca changed things at half-time" | FAIL | City subs: [(50, 'Elliot Anderson', "Nico O'Reilly"), (66, 'Enzo Fernández', 'Rayan Cherki'), (66, 'Jérémy Doku', 'Antoine Semenyo'), (66, 'Matheus Nunes', 'Rico Lewis')] (none at half-time; first at 50') | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/incidents.json substitutions (away) |
| 86 | City equaliser from a set piece (consistent with Elgammal) | PASS | 73' Erling Haaland head set-piece | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/shotmap.json |
| 87 | "García there is the goalkeeper, Joan" (Barça GK = Joan García) | PASS | G | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/lineups.json |
| 88 | "City had the better of the second half" | PASS | 2nd xG 0.55-0.69, duels 46%-54% | matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/statistics.json 2ND |
| 89 | "against a weaker side" (Málaga bottom) | PASS | 20th | standings |
| 90 | "Rodri, a former City midfielder" - in raw data? | NOTE | NOT IN RAW (only sweep #2 ESPN headline "Rodri reminds Man City what they lost"); general knowledge true | sweep.md #2 (not a pick) |
| 91 | "Balde, from La Masia" - in raw data? | NOTE | NOT IN RAW; general knowledge true | - |
| 100 | Title exact in sweep: Drawbacks for every Champions League favorite: From Arsenal  | PASS | found | sweep.md |
| 101 | Quote substring of sweep: "outplayed" | PASS | found | sweep.md |
| 102 | Quote substring of sweep: "The trade-offs certainly seem worth it when you're the better team, bu" | PASS | found | sweep.md |
| 103 | Quote substring of sweep: "Were those matches just a blip or a sign of an inherent weakness to Ba" | PASS | found | sweep.md |
| 104 | Title exact in sweep: Barcelona vs Manchester City: The tactics board - Flick's le | PASS | found | sweep.md |
| 105 | Quote substring of sweep: "were the better team for long spells despite missing three key players" | PASS | found | sweep.md |
| 106 | Quote substring of sweep: "Barcelona won the ground battle and City won the air." | PASS | found | sweep.md |
| 107 | Title exact in sweep: Fermín y Olmo callan bocas y dan la razón a Flick | PASS | found | sweep.md |
| 108 | Quote substring of sweep: "todos los jugadores de calidad, y a estos dos les sobra, son important" | PASS | found | sweep.md |
| 109 | Quote substring of sweep: "Conclusión final: Olmo y Fermín son compatibles juntos y Flick la clav" | PASS | found | sweep.md |
| 110 | Title exact in sweep: Barcelona under Hansi Flick: Europe's most exciting attack a | PASS | found | sweep.md |
| 111 | Quote substring of sweep: "I think Barca under Flick are still good in defence, but not excellent" | PASS | found | sweep.md |
| 112 | Quote substring of sweep: "Barcelona should have signed a left-footed center-back in the summer w" | PASS | found | sweep.md |
| 113 | Title exact in sweep: What this Manchester City side isn't stood out against Barce | PASS | found | sweep.md |
| 114 | Quote substring of sweep: "This City squad isn't built for that." | PASS | found | sweep.md |
| 115 | #1 author/outlet/URL match sweep (Ryan O'Hanlon, ESPN) | PASS | ok | sweep.md ### 1 |
| 116 | #1 date (8 Dec 2026) in sweep block | PASS | ok | sweep.md ### 1 |
| 117 | #1 quote in correct block and in clean: outplayed | PASS | ok | sweep.md ### 1 |
| 118 | #1 quote in correct block and in clean: The trade-offs certainly seem worth it when you're | PASS | ok | sweep.md ### 1 |
| 119 | #1 quote in correct block and in clean: Were those matches just a blip or a sign of an inh | PASS | ok | sweep.md ### 1 |
| 120 | #3 author/outlet/URL match sweep (Moataz Elgammal, GOAL) | PASS | ok | sweep.md ### 3 |
| 121 | #3 quote in correct block and in clean: were the better team for long spells despite missi | PASS | ok | sweep.md ### 3 |
| 122 | #3 quote in correct block and in clean: Barcelona won the ground battle and City won the a | PASS | ok | sweep.md ### 3 |
| 123 | #4 author/outlet/URL match sweep (Fernando Polo, Mundo Deportivo) | PASS | ok | sweep.md ### 4 |
| 124 | #4 date (09/12/2026) in sweep block | PASS | ok | sweep.md ### 4 |
| 125 | #4 quote in correct block and in clean: todos los jugadores de calidad, y a estos dos les  | PASS | ok | sweep.md ### 4 |
| 126 | #4 quote in correct block and in clean: Conclusión final: Olmo y Fermín son compatibles ju | PASS | ok | sweep.md ### 4 |
| 127 | #6 author/outlet/URL match sweep (Aaditya Shah, Barca Blaugranes) | PASS | ok | sweep.md ### 6 |
| 128 | #6 date (9 Dec 2026) in sweep block | PASS | ok | sweep.md ### 6 |
| 129 | #6 quote in correct block and in clean: I think Barca under Flick are still good in defenc | PASS | ok | sweep.md ### 6 |
| 130 | #6 quote in correct block and in clean: Barcelona should have signed a left-footed center- | PASS | ok | sweep.md ### 6 |
| 131 | #13 author/outlet/URL match sweep (Esteemed Kompany, Esteemed Kompany) | PASS | ok | sweep.md ### 13 |
| 132 | #13 date (10 Dec 2026) in sweep block | PASS | ok | sweep.md ### 13 |
| 133 | #13 quote in correct block and in clean: This City squad isn't built for that. | PASS | ok | sweep.md ### 13 |
| 134 | No mention of sofascore | PASS | absent | clean.md |
| 135 | No mention of dkostanjsak | PASS | absent | clean.md |
| 136 | No mention of nealgardner | PASS | absent | clean.md |
| 137 | No mention of robypoto | PASS | absent | clean.md |

Paths: C = matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/ ; M = matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/ (full paths in table).

## ERRORS (must fix)

1. **City half-time change (GOAL section).** Text: "and improved once Maresca changed things at half-time." Raw: City made no change at half-time; subs were at 50' (O'Reilly for Anderson) and 66' (Cherki, Semenyo, Lewis) (C incidents.json). sweep #3 says "Maresca's substitutions improved City after the break".
   Correction: "and improved once Maresca made changes after the break."

2. **Goals-against comparison (Shah section).** Text: "That is just over one a game: level with Athletic Club and Espanyol (16 in 15) and well behind Real Madrid (14 in 16). Second-best in the league, and still a goal a game." Barça 18/17 = 1.059 a game; Athletic and Espanyol 16/15 = 1.067 (1.06 v 1.07 to 2 dp, so not "level"); Madrid 0.875. Barça are second-best only per game (by total conceded they are 4th, behind Madrid 14, Athletic 16, Espanyol 16). "Level with" and "second-best" contradict each other (if level, they would be joint second).
   Correction: "That is just over one a game: fractionally better than Athletic Club and Espanyol (16 in 15) and well behind Real Madrid (14 in 16). Second-best in the league per game, and still a goal a game."

## NOTES (no change required, but be aware)

- Rodri "a former City midfielder" and Balde "from La Masia": true, but not in our raw data. Rodri's City past is supported only by sweep #2 (ESPN, not a pick) headline "Rodri reminds Man City what they lost". Balde's academy origin is general knowledge.
- "It started in Paris": PSG were home (lastMatches 16938793) but the raw has no venue; Paris is inferred. "Tuesday night in Zaragoza": Real Zaragoza are home (nextMatches[0]) but no venue in raw.
- Polo "tried the pairing in the final training session, liked it": "liked it" is not in sweep #4's summary; it matches sweep #8 (Barca Universal, which cites MD: "as it impressed him"). Acceptable as Polo's report only if Polo said it; safer: "tried the pairing in the final training session and kept faith with it".
- Article dates use the European/UTC date (Polo 9 Dec 22:48 CET and Shah 9 Dec 17:00 UTC are 10 Dec in Sydney). Consistent across the piece; fine.
- Day names use European local time (Tuesday City, Saturday Málaga); the Next line correctly gives both: Tue 15 Dec 21:00 CET = Wed 16 Dec 07:00 AEDT.
- "Four days later" / "four days after City": calendar days 8 -> 12 Dec; elapsed time is 3 d 21.5 h. Fine.
- "Elite" five-game record (PSG L 2-4, Madrid L 1-2, at Atlético W 2-1, v Atlético W 2-1, v City W 2-1): 9-9, W3 L2, all wins by one, last three won. Correct for the season list in lastMatches (Aug-Dec 2026; no other games v these four).
- City woodwork (2) comes from statistics hitWoodwork; the shotmap has no "post" entries for City. Málaga's woodwork (1) is in both (Niño 63').
- Martín "pushed up": averageX 42.4 v Koundé 37.4 (C averagePositions.json); consistent.
- Quotes: all 11 quoted strings and 5 titles are exact substrings of sweep.md and sit in the right candidate block (#1, #3, #4, #6, #13), with author, outlet and URL as in sweep.md; curly apostrophe in "didn’t" preserved. Elgammal quote is a truncation of "Flick's side were the better team..."; the clean text supplies "Barça" outside the quotes, which is fine.
- Article statistics are framed as the article's ("The piece projects...", "The piece cites the record...", "The piece uses league goals-against figures", "In his account City threatened mainly from set pieces"). PASS.
- No "Sofascore", @DKostanjsak, @NealGardner_ or @RobyPoto in clean.md. PASS.
