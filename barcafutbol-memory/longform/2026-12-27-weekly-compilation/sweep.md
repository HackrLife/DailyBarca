# Sweep: weekly compilation, 21-27 Dec 2026 (Sydney)

PREP ONLY, run Sat 26 Dec 2026, 10:35 Sydney. The piece is due Sun 27 Dec, 12:00 Sydney. Nothing is written yet.

Method: Apify web-search (DuckDuckGo results, 21-26 Dec) and Apify web-fetch. FETCHED = full article text read. SNIPPET = seen only as a search result. Quotes are exact and were checked by script against the fetched text. Statistics in the summaries are the ARTICLE'S claims, not ours. The week is a winter break: no Barça match since 19 Dec, so these are mid-season verdicts and analysis.

Before writing: run a short top-up search for 26-27 Dec, and swap a pick only for something clearly stronger. None of these articles was used in the 20 Dec compilation.

## RECOMMENDED FIVE

### 1. El País: Ramon Besa. FETCHED
- "El salto de calidad del Barcelona de Flick", 25 Dec 2026, 05:30 CET
- https://elpais.com/deportes/futbol/2026-12-25/el-salto-de-calidad-del-barcelona-de-flick.html
- Argument: the side has moved from the thrilling, risky Barça of year one to one with stability and balance. Rodri restored the reference midfielder, the back four was rebuilt from the Atlético match at Camp Nou, and the squad covered for Pedri and Lamine. Flick himself has softened and gained tactical range.
- Quotes:
  - "Rodri ha sido capital para mejorar la lectura del juego y recuperar las esencias del fútbol azulgrana personificadas en la figura del medio centro." (Our translation: "Rodri has been vital in improving the reading of the game and recovering the essence of Barça's football, embodied in the figure of the holding midfielder.")
  - "Olmo puede ser Olmo y también hacer de Pedri" (Our translation: "Olmo can be Olmo and also play the part of Pedri")
  - Rodri, as quoted by Besa: "Los equipos ganadores son los que tienen un buen centro del campo y dominan el tempo de partido" (Our translation: "Winning teams are the ones that have a good midfield and control the tempo of the match")
- Data test: goals conceded before and since 2 Dec (data.json, defence_split).
- Watch: he puts "71 goles a favor, con una media de 3,9" next to the 25-match record; 71 is the LaLiga total (18 matches). All competitions is 94. Do not repeat the pairing.

### 2. The Athletic: Pol Ballús. FETCHED
- "Barcelona squad rankings: With Lamine Yamal and Pedri out, enter Dani Olmo", 22 Dec 2026, 12:00 UTC, updated 14:18 UTC
- https://www.nytimes.com/athletic/7882964/2026/12/22/barcelona-lamine-yamal-dani-olmo-squad-rankings/
- Argument: a tiered verdict on the whole squad at the break. Raphinha, Cubarsí, Fermín and Rodri are in the top tier with Yamal and Pedri; Olmo is up a level; Koundé is up two; Cancelo, De Jong, Gavi and Bernal are "doing just fine"; Balde and Christensen need to improve.
- Quotes:
  - "He has dominated every single midfield battle over the past month." (on Rodri)
  - "The Spain international needed to step up after Pedri’s injury, and he responded with a fantastic performance against City" (on Olmo)
  - "a solid rotation option, but looks a long way from the first XI" (on Gavi)
- Data test: Rodri's LaLiga season (data.json, rodri_laliga).

### 3. Relevo: Miguel Ruiz. FETCHED
- "Dani Olmo se viste de Pedri para ser clave en el Barça de Flick", 21 Dec 2026, 13:33 CET, updated 22 Dec
- https://www.relevo.com/futbol/liga-primera/dani-olmo-barcelona-pedri-flick.html
- Argument: Flick replaced Pedri with a player who thinks like him, not with a defensive midfielder. Olmo dropped beside Rodri, which freed Fermín to attack the box, and it held up with ten men. Pedri should get his place back, but the trio is now a real alternative.
- Quotes:
  - "el sustituto de Pedri tenía que pensar como él antes que defender como un mediocentro puro" (Our translation: "Pedri's replacement had to think like him rather than defend like a pure holding midfielder")
  - "ha pasado de parche a pieza estructural en el sistema de Flick" (Our translation: "has gone from a stopgap to a structural part of Flick's system")
- Data test: Olmo's four starts since 8 Dec (data.json, olmo_four_starts).
- Errors to avoid: dates the City match 9 Dec (it was 8 Dec); gives an eleven-point lead (now eight); Rodri 103/107 passes v Real Sociedad (our file: 104/108).
- Overlap: barcafutbol.com published an Olmo-next-to-Rodri profile on 17 Dec. Keep this item on the Fermín effect, or swap for #6.

### 4. Barca Blaugranes: Nick Batlle. FETCHED
- "Is Barcelona gambling on its defense this winter with the Champions League on the line?", 23 Dec 2026, 20:00 UTC
- https://www.barcablaugranes.com/cant-del-blog-barcelona-opinion/141704/gambling-on-defense-this-winter-with-the-champions-league-on-the-line
- Argument: the dissent of the week. Better pressing from the forwards has hidden defensive problems, the back line lacks depth, and one spring injury run could undo the European campaign. He disagrees with Flick on Balde.
- Quotes:
  - "Opposing teams still know how to attack Barcelona. There continue to be areas behind the back line to exploit. The trouble for them is that it’s been more difficult getting there."
  - "there isn’t enough depth defensively, and if another injury bug strikes in the spring, Barça could be in trouble"
- Data test: goals conceded, LaLiga v Champions League (data.json, by_competition), and the LaLiga total against Madrid's 14.
- Note: Batlle also had a slot in the 20 Dec compilation.

### 5. El Periódico (Catalan edition): Marcos López. FETCHED
- "Més gols ara que l’equip de Xavi", 21 Dec 2026, 06:01 CET
- https://www.elperiodico.cat/esports/20261221/mes-gols-ara-l-equip-137697607
- Argument: 71 league goals in 18 matches already beats the 70 that Xavi's champions scored in all of 2022-23. The one target left is Mourinho's Madrid, 121 in 2011-12.
- Quotes:
  - "És una màquina que voreja la perfecció" (Our translation: "It is a machine that borders on perfection")
  - "Amb Lamine al camp. O sense ell. Tant li fa: continua guanyant partits" (Our translation: "With Lamine on the pitch. Or without him. It makes no difference: they keep winning matches")
- Data test: goals per match, and the rate needed to pass 121 (data.json, goal_chase). The 70 and 121 are the article's figures: attribute them.
- Confirmed: his 18-2 across five wins without Lamine matches our match list.

## RESERVES
6. La Vanguardia, Roberto Rodríguez, "El Barça de Flick gana como ninguno", 21 Dec 2026, 06:00 CET. FETCHED. https://www.lavanguardia.com/deportes/fc-barcelona/20261221/11713406/barca-flick-records-victorias-2026.html . Best swap for #3 or #5. Best win share by a Spanish side in a calendar year (article: 48 of 57, 84.21%). Quote: "cada vez hay que rebuscar más en los libros de historia para encontrarle un igual" (Our translation: "you have to dig deeper and deeper into the history books to find its equal"). Historical records are its own claims.
7. Mundo Deportivo, Santi Nolla, "Los brazos de Flick en el campo", 25 Dec 2026, 07:00 CET. FETCHED. https://www.mundodeportivo.com/futbol/fc-barcelona/20261225/1004266641/brazos-flick-campo.html . Short column: Rodri is the tactical arm, Raphinha the mental one. Quote: "en el aspecto táctico es Rodri y en el mental es Raphinha" (Our translation: "on the tactical side it is Rodri and on the mental side it is Raphinha").
8. SPORT, German Bona, "Así ha construido Hansi Flick un Barça histórico", 21 Dec 2026, 06:30 CET, updated 10:06. FETCHED. https://www.sport.es/es/noticias/barca/construido-hansi-flick-barca-historico-137695218 . Projections: 108 points, about 150 goals. ERROR: gives a goal difference of +55; the table says 71-18, which is +53.
9. GOAL, "The end of the one-star era: 25 matches reveal Flick's strict policy". SNIPPET. https://www.goal.com/en/news/the-end-of-the-one-star-era-25-matches-reveal-flick-s-strict-policy/blt154172b258d728a7
10. AS (Levante print, via PressReader), "El mejor Flick por Navidad", 23 Dec. SNIPPET. https://www.pressreader.com/spain/as-levante/20261223/281651082242890
11. Barca Blaugranes, Jason Pettigrove, "Rodri has brought control and authority to Barca", 23 Dec. Seen in the site's index only.

## CONTRADICTIONS
- Lead over Madrid: Relevo says eleven, El País and The Athletic say eight. The table (25 Dec 23:35 UTC pull) says eight: 51 v 43, both after 18 matches.
- Goal difference: SPORT +55; the table gives +53.
- Lamine's absence: El Periódico counts five matches without him (from 5 Dec); The Athletic counts six missed. Not resolved. Use "five wins since 5 Dec with neither in the starting XI".

## TOP-UP, Sun 27 Dec (10:35 Sydney)
- SWAP: Relevo (#3) replaced by La Vanguardia, Santiago Segurola, "Monumental Flick", 26 Dec 2026, 23:34 CET. FETCHED. https://www.lavanguardia.com/deportes/20261226/11717479/monumental-flick.html . Reason: Relevo's Olmo piece repeats our own 17 Dec Olmo profile and has three factual slips.
- Quotes used: "Un puñado de entrenadores han marcado a fuego al equipo y la institución."; "Quién lo habría sospechado en la fúnebre primavera del 24."
- Not repeated: Segurola's claim that Real Madrid have won no title since Flick arrived (unverified).
- Barca Blaugranes index, 26 Dec 18:52 UTC: "Flick blocks January exit from Barca for Balde" (headline only).
