# Notes: weekly compilation, Sunday 13 Dec 2026 (Sydney)

## Headline
The Week Barça Answered the Big-Team Question: The Five Best Reads

Alternatives:
1. Barça beat City and Málaga in one week. The five best reads on the big-team question
2. Yes, but against whom? The week's best Barça writing

## Standfirst (194 chars)
Manchester City beaten, Málaga swept aside, and an October doubt put on trial. The week's best Barça writing, from an analytics column to a City fan's lament, read and tested against the numbers

## Picks (five different outlets)
1. ESPN, Ryan O'Hanlon, "Drawbacks for every Champions League favorite: From Arsenal to Barcelona and PSG" (8 Dec), https://www.espn.co.uk/football/story/_/id/50717378/champions-league-arsenal-barcelona-madrid-psg-bayern (sweep #1)
2. GOAL, Moataz Elgammal, "Barcelona vs Manchester City: The tactics board - Flick's left-side plan and Raphinha's strike sink Maresca" (exact date not shown), https://www.goal.com/en/news/barcelona-vs-manchester-city-the-tactics-board-flick-s-left-side-plan-and-raphinha-s-strike-sink-maresca/blt5038e2be7b353bdc (sweep #3)
3. Mundo Deportivo, Fernando Polo, "Fermín y Olmo callan bocas y dan la razón a Flick" (9 Dec), https://www.mundodeportivo.com/futbol/fc-barcelona/20261209/1004260821/fermin-olmo-dan-razon-flick.html (sweep #4)
4. Barca Blaugranes, Aaditya Shah, "Barcelona under Hansi Flick: Europe's most exciting attack and a defence still in progress" (9 Dec), https://www.barcablaugranes.com/cant-del-blog-barcelona-opinion/140221/hansi-flick-europes-most-exciting-attack-and-a-defence-still-in-progress (sweep #6)
5. Esteemed Kompany (City fan site, syndicated on Yahoo Sports, no individual byline), "What this Manchester City side isn't stood out against Barcelona" (10 Dec), https://sports.yahoo.com/soccer/articles/manchester-city-side-isn-t-060000631.html (sweep #13)

## Swaps and why
- Dropped sweep #2 (ESPN, Marsden and Ogden) to avoid two ESPN picks, as the orchestrator note asked. O'Hanlon was kept over Marsden/Ogden because his question ("does it work against good teams?") is the frame of the whole piece, and Marsden's Fermín angle is covered by Polo (MD). Esteemed Kompany comes in as the opponent's view (house style: generosity to the losing side). Weakness: it has no individual byline; the draft says so.
- Málaga post-match swap: NOT done. WebSearch found post-match candidates (ESPN match report gameId 401882770; Yahoo "Three talking points from Malaga 0-6 Barcelona as Fermin Lopez helps create history"; Barca Blaugranes winners/losers 140748; beIN; GOAL), but WebFetch failed (getaddrinfo ENOTFOUND for sports.yahoo.com and www.espn.com, i.e. not in the session's allowed domains), the Apify MCP server failed to connect (ERR_PROXY_TUNNEL), and curl to api.apify.com was refused by the proxy (403). Nothing was fetched, so nothing was quoted or used; sweep.md is unchanged apart from an appended note. Most were match reports/ratings rather than long-form anyway.
- The Málaga match is used only through our own data points (Polo, Shah and Elgammal sections, intro and close).

## Could not verify / flags
- GOAL piece date: the page showed only "3 days ago" on 11 Dec; the draft says "published after the match (exact date not shown on the page)".
- All article summaries rest on the sweep's FETCHED reading (I could not re-open any article this session). Quotes are copied from sweep.md and checked by script as exact substrings (including the curly apostrophe in Shah's "didn’t").
- Brief said Gabriel Jesus scored at 77'. The raw incidents give 76'; the raw shotmap gives 77'. The draft gives no minute for either Jesus goal, and no gap between them, to avoid the conflict.
- Brief scorers otherwise match raw: Fermín 15' (assist Raphinha), 33' (assist Gerard Martín, header per shotmap bodyPart), Raphinha pen 45+4', Jesus 80' (assist Adeyemi), Adeyemi 85' (assist Balde), Jesus first goal assist Cancelo.
- "Elite" set for O'Hanlon's test is our choice (PSG, Real Madrid, Atlético, City, i.e. the three he names plus City). 5 matches: L 2-4 PSG, L 1-2 Madrid, W 2-1 at Atlético, W 2-1 v Atlético, W 2-1 v City. 9-9 on goals.
- Goals-against comparison: Barça 18 in 17; Madrid 14 in 16; Athletic and Espanyol 16 in 15. Different games played, so the draft says "all having played fewer matches" and draws no per-game ranking.
- "Rodri, a former City midfielder": from sweep #2 summary (Ogden's piece), not from our data.
- "at our place" for the Madrid defeat: lastMatches has FC Barcelona as home team (venue not named).
- Next match: Real Zaragoza v Barça, Copa del Rey, 15 Dec 20:00 UTC = Wed 16 Dec 07:00 Sydney (nextMatches[0]).
- No chart made.
- Text never names the data provider; add "Data: Sofascore" at layout stage per house practice.

## Suggested tags
Weekly Compilation (primary), FC Barcelona, Champions League, LaLiga, Manchester City, Málaga, Hansi Flick, Fermín López, Dani Olmo, Gerard Martín

## custom_excerpt (<=300 chars)
PSG and Madrid raised the question in October; City and Málaga answered it this week. The five best Barça reads, from ESPN, GOAL, Mundo Deportivo, Barca Blaugranes and a City fan site, each tested against the numbers.
