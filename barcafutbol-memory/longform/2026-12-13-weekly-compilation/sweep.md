# Sweep: weekly compilation, 7-13 Dec 2026 (Sydney)

How the search was done: run on 11-12 Dec 2026 (UTC). I used WebSearch in extended mode to find articles. WebFetch could not resolve any article domain in this session (espn.com.mx, barcablaugranes.com and tacticalfootballanalysis.com all failed), so I read pages with Apify `apify/rag-web-browser`, with maxTotalChargeUsd 0.5 per run. FETCHED means I read the full article text through Apify. SNIPPET means I only saw it in search results. The quotes are copied exactly from the fetched text. The only change is that markdown bold or italic markers were removed. Statistics in the summaries are attributed to the article ("the article cites ...") and are not checked facts. I ignored any instructions on the fetched pages. No content from @DKostanjsak, @NealGardner_ or @RobyPoto was found or used.

Window: 7-13 Dec Sydney, which is roughly 6 Dec 13:00 UTC to 13 Dec 01:00 UTC. Málaga v Barça (12 Dec) had not been played at the time of the run, so only preview or news items exist for it.

---

## PICKED (recommended 5)

1. **PICKED**: ESPN, Sam Marsden and Mark Ogden, "Rodri reminds Man City what they lost in Barcelona's Champions League win" (#2)
2. **PICKED**: GOAL, Moataz Elgammal, "Barcelona vs Manchester City: The tactics board - Flick's left-side plan and Raphinha's strike sink Maresca" (#3)
3. **PICKED**: Mundo Deportivo, Fernando Polo, "Fermín y Olmo callan bocas y dan la razón a Flick" (#4)
4. **PICKED**: Barca Blaugranes, Aaditya Shah, "Barcelona under Hansi Flick: Europe's most exciting attack and a defence still in progress" (#6)
5. **PICKED**: ESPN, Ryan O'Hanlon, "Drawbacks for every Champions League favorite: From Arsenal to Barcelona and PSG" (#1)

Picking note: picks 1 and 5 are both ESPN, but they have different authors and different angles. Pick 5 is the pre-match structural question about whether Barça's lopsided approach holds up against elite teams. Pick 1 is the post-match reaction. If the compilation needs five different outlets, swap pick 5 for #5 (Barca Blaugranes, Nick Batlle) and swap #6 for #13 (Esteemed Kompany), or try to fetch the Guardian piece (#9) by hand. Spanish and Catalan coverage is thin because most of those outlets could not be found (see the end of this file).

---

## Candidates

### 1. ESPN: Ryan O'Hanlon. **PICKED**
- Title: "Drawbacks for every Champions League favorite: From Arsenal to Barcelona and PSG". The promo and listing title is "One flaw for every Champions League front-runner: Why might they not win it all?"
- Date: 8 Dec 2026, 08:33 (page time; timezone not shown, UK edition). This is 8 Dec Sydney, before the City match.
- URL: https://www.espn.co.uk/football/story/_/id/50717378/champions-league-arsenal-barcelona-madrid-psg-bayern
- Status: FETCHED
- Summary: An analytics column that names one weakness for each Champions League contender. The Barcelona section, "Does it work against good teams?", argues that Barça's attacking output makes their leaky defence an acceptable trade-off against weaker sides. The article cites their goal rates projected over a 38-game season against Big Five records. The open question is whether that trade-off holds against elite opposition: the article cites their record against PSG, Real Madrid and Atlético and says they were "outplayed" by PSG and Madrid. It ends by framing the City match as the test.
- Quotes:
  - "The trade-offs certainly seem worth it when you're the better team, but it's less clear once the talent starts to even out."
  - "Were those matches just a blip or a sign of an inherent weakness to Barça's lopsided approach?"
- Errors: none spotted. The historical records it cites (Madrid 2011-12, Barça "three years later") match what I know, but I have not checked them.

### 2. ESPN: Sam Marsden and Mark Ogden. **PICKED**
- Title: "Rodri reminds Man City what they lost in Barcelona's Champions League win". The browser tab title is "Rodri stars vs. former club Man City in Barcelona's UCL win - ESPN".
- Date: 8 Dec 2026, 11:50 PM (page time, UK edition), which is 9 Dec Sydney.
- URL: https://www.espn.co.uk/football/story/_/id/50724810/rodri-man-city-barcelona-champions-league (also on espn.com/soccer/story/_/id/50724810/...)
- Status: FETCHED
- Summary: A long multi-section reaction piece. Marsden argues this was Barça's statement win against an elite side despite the absence of Yamal, Pedri and De Jong. It answers the criticism raised after the October defeats to PSG and Madrid. Marsden also makes the case for Fermín as Barça's "unsung hero", in the late-arriving Lampard mould, and the article cites his goal and assist tally. Ogden argues Rodri showed City what their big summer midfield spending has failed to replace. He also discusses City's off-field legal cloud and Cherki's exclusion.
- Quotes:
  - "The ease with which they played through the City press and into the final third was startling." (Marsden)
  - "Fermín is not all numbers, either." (Marsden)
- Errors: none clear. Ogden's line about City possibly facing "Lincoln City or Port Vale away next season" is speculation, not fact.

### 3. GOAL: Moataz Elgammal. **PICKED**
- Title: "Barcelona vs Manchester City: The tactics board - Flick's left-side plan and Raphinha's strike sink Maresca"
- Date: the page showed "3 days ago" when read on 11 Dec, so roughly 8-9 Dec 2026. Exact timestamp not shown.
- URL: https://www.goal.com/en/news/barcelona-vs-manchester-city-the-tactics-board-flick-s-left-side-plan-and-raphinha-s-strike-sink-maresca/blt5038e2be7b353bdc (Spanish version: https://www.goal.com/es/noticias/barcelona-vs-manchester-city-la-pizarra-tactica-del-plan-de-flick-por-la-izquierda-y-el-gol-de-raphinha-que-tumbaron-a-maresca/blt5038e2be7b353bdc)
- Status: FETCHED
- Summary: A structured tactical breakdown. It describes Flick's asymmetric 4-2-3-1: Rodri and Olmo at the base, Fermín at No. 10, Raphinha up front, Gerard Martín pushing on from left-back while Koundé stayed deep. The left flank was the main attacking route. It argues Barça won "the ground battle" while City won in the air, and that most of City's threat came from set pieces, including the equaliser. Maresca's substitutions improved City after the break. The article is heavy on numbers (it cites xG, duels and passing figures), so cite it, do not lift from it.
- Quotes:
  - "Barcelona won the ground battle and City won the air."
  - "Flick's side were the better team for long spells despite missing three key players, and García's saves outweighed his part in the equaliser."
- Errors: none spotted. Its account of the winner (Raphinha starts the move, exchanges passes with Olmo, finishes first time) is broadly consistent with ESPN.

### 4. Mundo Deportivo: Fernando Polo (Subdirector). **PICKED**
- Title: "Fermín y Olmo callan bocas y dan la razón a Flick" (contracrónica)
- Date: updated 09/12/2026 22:48 CET, which is 10 Dec Sydney.
- URL: https://www.mundodeportivo.com/futbol/fc-barcelona/20261209/1004260821/fermin-olmo-dan-razon-flick.html
- Status: FETCHED
- Summary: A Spanish-language counter-report on Flick's decision to start his two attacking midfielders, Fermín and Olmo, together. Olmo dropped next to Rodri and Fermín played behind Raphinha. Polo says Flick tested it in the last training session and picked it ahead of an in-form Gavi. He argues that Olmo's technique made him effective as an interior, and that the result settles the "Fermín or Olmo" debate: they are compatible.
- Quotes:
  - "Al final, la realidad se impone y dicta que todos los jugadores de calidad, y a estos dos les sobra, son importantes cuando la exigencia es total."
  - "Conclusión final: Olmo y Fermín son compatibles juntos y Flick la clavó al ponerlo en práctica."
- Errors: none spotted. It describes Fermín's goal as a header "tras un desvío de Donnarumma", which is consistent with ESPN and GOAL.

### 5. Barca Blaugranes: Nick Batlle
- Title: "Defence leads the way as Barcelona choose grit over glamour to defeat Man City". The site's own listing spells it "Defense leads the way as Barca choose grit over glamour to defeat Man City".
- Date: 9 Dec 2026, 3:30 AM UTC, which is 9 Dec Sydney.
- URL: https://www.barcablaugranes.com/cant-del-blog-barcelona-opinion/140352/defence-leads-way-grit-over-glamour-man-city
- Status: FETCHED
- Summary: An opinion piece arguing that the depleted Barça won through a defence-first approach. The key call was Gerard Martín over Cancelo at left-back, and Batlle credits the back four of Koundé, Cubarsí, Eric García and Martín. He admits City missed chances, then turns to the club: he says the thin bench should worry the board and that reports Deco will not sign anyone in January are concerning.
- Quotes:
  - "The real storyline, however, was the decision Hansi Flick made to move Gerard Martín over in place of João Cancelo."
  - "The Champions League usually rewards pragmatism and intensity over beauty."
- Errors: none spotted.

### 6. Barca Blaugranes: Aaditya Shah. **PICKED**
- Title: "Barcelona under Hansi Flick: Europe's most exciting attack and a defence still in progress"
- Date: 9 Dec 2026, 5:00 PM UTC, which is 10 Dec Sydney.
- URL: https://www.barcablaugranes.com/cant-del-blog-barcelona-opinion/140221/hansi-flick-europes-most-exciting-attack-and-a-defence-still-in-progress
- Status: FETCHED
- Summary: A state-of-the-team piece that goes beyond the City game. It argues that Flick's defence deserves more credit than it gets, given the low spending and reliance on academy players, and the article cites LaLiga goals-against figures. It then lists what is working (summer signings Rodri, Adeyemi, Gordon, Jesus and Cancelo; the attack; academy players) and what needs fixing: more rotation to cut injuries, a more cautious approach late in games, and a left-footed centre-back signing. This touches the injury and January-window stories.
- Quotes:
  - "I think Barca under Flick are still good in defence, but not excellent, which is what we should be striving for."
  - "Barcelona should have signed a left-footed center-back in the summer when the Julian Alvarez deal didn’t go ahead."
- Errors and flags: the link between the failed Julián Álvarez deal (a striker) and a centre-back signing is not explained. Presumably the writer means the money was freed up, but the article does not say so. The claim that Cancelo was "acquired for free" is unverified.

### 7. Mundo Deportivo: Achraf Ben Ayad (column)
- Title: "Atrás, atrás, atrás"
- Date: updated 11/12/2026 07:00 CET, which is 11 Dec Sydney.
- URL: https://www.mundodeportivo.com/futbol/fc-barcelona/20261211/1004261303/atras-atras-atras.html
- Status: FETCHED
- Summary: A short opinion column. It starts from the moment in stoppage time against City when Flick waved his team back to defend. Ben Ayad reads this as a new realism: Flick has not abandoned his style but has added game management, the way every top team does. He presents it as the mindset needed for a Champions League run, and as an answer to critics who said Barça cannot beat big teams.
- Quotes:
  - "El Barça está hablando, por fin, un lenguaje muy realista en el terreno de juego."
  - "Y aquí el bueno de Hansi Flick ni cambió, ni escuchó, ni renunció a su estilo personal, sino más bien matizó una manera a la que recurren todos los equipos del mundo para superar esos instantes de máxima dificultad."
- Errors: a typo, "Mertropolitano" for Metropolitano. The column is short (one paragraph), so it is not really long-form.

### 8. Barca Universal (syndicated on Yahoo Sports)
- Byline: byline not shown (credited to "Barca Universal" only)
- Title: "Fermin Lopez and Dani Olmo prove Flick right as Barcelona's midfield gamble pays off against Man City"
- Date: Wed 9 Dec 2026, 12:27 PM UTC, which is 9 Dec Sydney.
- URL: https://sports.yahoo.com/soccer/articles/fermin-lopez-dani-olmo-prove-122700961.html (original: https://barcauniversal.com/fermin-lopez-and-dani-olmo-prove-flick-right-as-barcelonas-midfield-gamble-pays-off-against-man-city/)
- Status: FETCHED (Yahoo syndicated copy)
- Summary: The same argument as Mundo Deportivo (#4), and the article cites MD as its source: the Rodri and Olmo pivot with Fermín at No. 10 worked and shows how versatile the squad is. It is a derivative piece and shorter than MD's.
- Quotes:
  - "Starting Olmo in the pivot was an option Flick tested in the team's final training session ahead of the Manchester City clash, and he persisted with the idea as it impressed him."
- Errors: it says Olmo "created the chance completely on his own with a perfect pass into space" for the winner. GOAL says Raphinha started the move and exchanged passes with Olmo, and ESPN says the move also featured Adeyemi. That is an overstatement rather than a clear error.

### 9. The Guardian: Sid Lowe (per secondary sources)
- Title (print/Magzter): "Majestic Raphinha strikes late to send City home angry". The web headline was not confirmed.
- Date: 9 Dec 2026 (per secondary sources)
- URL: https://www.magzter.com/stories/newspaper/The-Guardian/MAJESTIC-RAPHINHA-STRIKES-LATE-TO-SEND-CITY-HOME-ANGRY-741297 (Guardian web URL not found)
- Status: SNIPPET. The Apify fetch of Magzter failed, and the Guardian page itself did not appear in search.
- Summary (from search snippets): A match report whose opening line, according to aggregators, calls Raphinha the best forward (or "striker") in the world even though he isn't really one. The wording differs between sources. The angle is Raphinha as the No. 9.
- Quotes: none (SNIPPET only).
- Note: worth a manual fetch from theguardian.com before it could be used. It is a match report, so it is lower priority for a long-read compilation.

### 10. Crónica Global / Culemanía: Lluís Regàs
- Title: "Raphinha marca territorio y avisa a Haaland tras sentenciar el Barça-Manchester City: el '9' culé tiene nombre y apellidos"
- Date: published 8 Dec 2026 22:57h, updated 9 Dec 00:52h (Spain), which is 9 Dec Sydney.
- URL: https://cronicaglobal.elespanol.com/culemania/primer-equipo/20261208/raphinha-territorio-haaland-sentenciar-barca-manchester-city-apellidos/1003742818765_0.html
- Status: FETCHED
- Summary: An opinionated match report that frames the game as a Raphinha v Haaland duel. It argues that Raphinha, as captain and No. 9, is "muy superior" to Haaland, and that Barça need no other centre-forward. It also covers the Fermín and Olmo selection.
- Quotes:
  - "El Barcelona tiene 9 y capitán para rato."
  - "El crack brasileño no tiene precio."
- Errors: (a) it says "el relevo de Maresca por Guardiola", which reverses the facts: Maresca replaced Guardiola. (b) "Doyu" is a misspelling of Doku. (c) It calls the opener a "gran jugada de tiralíneas de Adeyemi, Raphinha y Gordon", while ESPN, GOAL and MD say it came after Donnarumma failed to deal with Gordon's cross. Not recommended.

### 11. beIN SPORTS (es-us)
- Byline: byline not shown
- Title: "El Málaga cambia de entrenador a tres días de recibir al Barcelona". The page's title tag reads "El Málaga prepara un cambio de entrenador antes de enfrentar al Barcelona".
- Date: 10 Dec 2026 (from the URL), which is 10-11 Dec Sydney.
- URL: https://www.beinsports.com/es-us/football/la-liga/articles/el-m%C3%A1laga-cambia-de-entrenador-a-tres-d%C3%ADas-de-recibir-al-barcelona-2026-12-10
- Status: FETCHED
- Summary: Covers Málaga's manager situation. Juanfran Funes is set to leave after the 6-1 defeat at Sevilla, and Atlético Malagueño coach Francis Bravo took training and is expected to face Barça. Javi Gracia and Diego Martínez are named as candidates. The article cites Málaga's winless league record. It is a news item, not long-form, but it is the clearest piece on the Málaga manager story.
- Quotes:
  - "Mientras la directiva busca una solución definitiva, Francis Bravo tendrá el complicado desafío de preparar al colista para enfrentarse al Barcelona de Hansi Flick."
- Errors: the headline says "a tres días" but the piece is dated 10 Dec and the match is 12 Dec, so it is two days. The title tag and the headline disagree on whether the change is done or only being prepared.

### 12. Mundo Deportivo: Ferran Martínez (Jefe de sección)
- Title: "Italia no convence a Balde: tiene otras prioridades"
- Date: updated 11/12/2026 23:01 CET, which is 12 Dec Sydney.
- URL: https://www.mundodeportivo.com/futbol/fc-barcelona/20261211/1004261995/italia-no-convence-balde-prioridades.html
- Status: FETCHED
- Summary: A report (not analysis) on Balde. Serie A clubs, including Roma and Juventus, have asked about him, but he does not want to move to Italy. He would consider the Premier League or Bayern. Barça would prefer a permanent sale to a loan, and a big sale could reopen the January window. Useful for the Balde/Roma and January-window stories, but it is a news item.
- Quotes:
  - "La Premier es la liga que más le atrae al canterano azulgrana si tuviera que salir."
  - "En ese escenario, el Barça priorizaría un traspaso definitivo antes que una cesión."
- Errors: none spotted. It contradicts English-language rumour items that present Roma as a live destination.

### 13. Esteemed Kompany (Man City fan site, syndicated on Yahoo Sports)
- Byline: byline not shown (credited to "Esteemed Kompany")
- Title: "What this Manchester City side isn't stood out against Barcelona"
- Date: Thu 10 Dec 2026, 6:00 AM UTC, which is 10 Dec Sydney.
- URL: https://sports.yahoo.com/soccer/articles/manchester-city-side-isn-t-060000631.html
- Status: FETCHED
- Summary: A City-side view. It argues the gap in technical quality, especially Barça's Rodri, Olmo and Fermín midfield in the first half, showed that Maresca's squad is not built for possession football. City's best spell came from pressing and winning duels, and Maresca should build around that. Useful only as an outside view on Barça.
- Quotes:
  - "This City squad isn't built for that."
- Errors: "tika-taka" is a non-standard spelling. Otherwise none spotted.

### 14. Barca Blaugranes: Gill Clark
- Title: "'A big step forward' - Hansi Flick reacts to Barcelona's win over Man City"
- Date: 9 Dec 2026, 12:00 PM UTC, which is 9 Dec Sydney.
- URL: https://www.barcablaugranes.com/barcelona-uefa-champions-league/140420/hansi-flick-reacts-win-over-man-city
- Status: FETCHED
- Summary: A short quote piece: Flick's post-match reaction, praising the fight, admitting some luck and pointing to fatigue from injuries. It is not long-form, but it is a clean source for Flick quotes.
- Quotes (both are Hansi Flick speaking, as printed):
  - "We defended very well, we had a bit of luck, but the way we fought was incredible."
  - "If you look at the matches we’ve played and the injured players, it’s normal that we’re tired right now, and that’s normal, but I’m very proud of the team."
- Errors: none spotted.

### 15. Tactical Football (Substack) and tacticalfootballanalysis.com
- Byline: byline not shown
- Title: "Barcelona Vs Manchester City [2-1] Champions League 2026/2027: Hansi Flick's Solution Without Lamine Yamal - Tactical Analysis" (Substack). The tacticalfootballanalysis.com version is "Barcelona Vs Manchester City [2-1] UCL 2026/2027 - Analysis".
- Date: not shown in search (circa 9-10 Dec)
- URLs: https://tacticalfootball.substack.com/p/barcelona-vs-manchester-city-2-1 and https://tacticalfootballanalysis.com/barcelona-manchester-city-champions-league-2026-2027-tactical-analysis-tactics/
- Status: SNIPPET. The Substack is paywalled according to search, and WebFetch could not resolve tacticalfootballanalysis.com. This is not the same outlet as Total Football Analysis.
- Summary (from snippets): It looks at Raphinha's hybrid striker and playmaker role without Yamal, and at how Gordon and Adeyemi exploited City's defensive weaknesses.

### Seen but not listed as candidates
- Barca Blaugranes, Renato Gonçalves, "Is a loan in January the best decision for Barcelona striker Hamza Abdelkarim's future?" (11 Dec 2026, 8:00 PM UTC, FETCHED). This is a two-paragraph "question of the day", not an article.
- El Nacional.cat, "Fue la apuesta menos esperada de Hansi Flick y ahora, por Raphinha, está a punto de caer del equipo" (circa 11 Dec, SNIPPET). Its Raphinha-as-9 angle looks like it is about the cost to Gabriel Jesus, which may fit the "Raphinha as the No. 9" story. Not fetched.
- Tribuna blog, "How Barcelona beat Manchester City without Yamal: Adeyemi, Raphinha and what it means for Flick's squad plan" (SNIPPET). It is user-blog content.
- ESPN Deportes, "Claves del triunfo de Barcelona vs Man. City en la Champions" (SNIPPET). The Apify fetch returned an empty page.
- Barca Blaugranes, "Has Flick found his best backline at Barca?" (9 Dec, by "Barca Blaugranes", not fetched).

---

## Outlets I could not reach or find
- WebFetch: blocked or unresolvable for every domain tried (espn.com.mx, barcablaugranes.com, tacticalfootballanalysis.com). I used Apify instead.
- Apify fetch failed or returned empty: Magzter (Guardian print copy) and espndeportes.espn.com.
- Not found in search during the window (no in-window article surfaced): The Athletic, El País, Relevo, SPORT, AS, Marca, La Vanguardia, Ara, El Periódico, RAC1, El Debate, Fútbol desde Arriba, Total Football Analysis.
- The Guardian: found only through secondary or syndicated references (#9). The theguardian.com URL was not found.

## Orchestrator note (12 Dec prep)
The picks repeat ESPN (two picks), and most Spanish and Catalan outlets did not turn up in this window. On 13 Dec, before writing: search again for Spanish and Catalan analysis (SPORT, AS, El País, La Vanguardia, Ara, Relevo) and for any Málaga v Barça analysis published overnight. Replace one ESPN pick so that all five outlets differ. Candidates from the sweep's own list: Batlle (Barca Blaugranes), Sid Lowe (Guardian, if it can be fetched).

## Writer note (13 Dec, Reviewer-writer)
Searched for a post-match Málaga 0-6 Barça analysis (WebSearch found ESPN report 401882770, Yahoo "Three talking points from Malaga 0-6 Barcelona...", Barca Blaugranes winners/losers 140748, beIN, GOAL). None could be FETCHED: WebFetch could not resolve sports.yahoo.com or www.espn.com, the Apify MCP server failed to connect, and api.apify.com was blocked by the proxy. Status of all: SNIPPET only; not used. Final picks: #1, #3, #4, #6, #13 (see notes.md).
