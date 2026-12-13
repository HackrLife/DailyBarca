# Check FINAL: weekly compilation, 13 Dec 2026 (final.md after the Gemini polish)

Final independent check covering data, analysis and sourcing. Checked file: `final.md` (12,346 bytes, 23:58Z). Compared against `clean.md` (the verified pre-Gemini copy), `sweep.md`, round-1 `checka/check-a.md` and `check-b.md`.
RAW (the only authority; item = items[0]): City `matches/2026-27/2026-12-08_barcelona-vs-manchester-city_16938782/raw/` (meta, statistics, lineups, incidents, averagePositions, shotmap; `fresh-match-lineups.json` not used). Málaga `matches/2026-27/2026-12-12_malaga-vs-barcelona_16462535/raw/review/` (meta, statistics-incidents-lineups, shotmap-…, team-2817-postmatch-noSquad).
Code: `checkfinal/check_final.py` with output in `checkfinal/check_final_out.txt`. Paraphrase scan: `checkfinal/overlap.py` with output in `checkfinal/overlap_out.txt`.

## Verdict: FAIL. 7 errors, all wording or sourcing. Every number, date, score and quote passes.

## Items checked (95)

| Area | Items | Result |
|---|---|---|
| City match (Barça home, 2-1, Tue 8 Dec 21:00 CET; Lamine, Pedri and De Jong missing; xG 1.34 v 0.82; shots 16 v 8; GK saves 5; City woodwork 2; ground duels 44/85; aerial duels 2/10; half splits 10 v 2, 0.79 v 0.13, 6 v 6, 0.55 v 0.69, City 54% of 2nd-half duels, possession 58% then 57%; Martín 0 key passes, 0 crosses, 8 duels won; Fermín 3 key passes; Olmo 2 big chances created; Fermín 34' opener; Olmo assist for Raphinha's 78' winner; City subs at 50' and 66', none at half-time; Martín avg X 42.4 v Koundé 37.4; Haaland 73' header from a set piece) | 26 | PASS |
| Málaga match (Barça away at La Rosaleda, 0-6, Sat 12 Dec 18:30 CET; 4 calendar days after City; same XI 11/11; Fermín 2 goals, 58 min, 5 shots, xG 1.216; Jesus off the bench for 2 goals, assisted by Cancelo 76' and Adeyemi 80'; Balde assisted Adeyemi 85' for the sixth; Martín 6 key passes, most on the pitch, and the assist for Fermín's 33' header; Olmo 141 touches (most; next Cubarsí 121) and 113/116 passes; Rodri off 46', Fermín, Gordon and Eric García off 58', Gavi on for Raphinha 74' for 16 min; Málaga 3 big chances, 3 missed, woodwork 1, xG 1.00; clean sheet; Lamine still missing) | 23 | PASS |
| Standings and derived figures: Barça 18 against in 17 (1.059 a game); Madrid 14 in 16 (0.875); Athletic and Espanyol 16 in 15 (1.067). Barça second-best per game and fractionally better than Athletic and Espanyol. Málaga 20th of 20, P16 W0 D5 L11 | 4 | PASS |
| Elite record this season (lastMatches since 1 Jul 2026). L 2-4 at PSG (20 Oct, UCL). L 1-2 v Madrid at home (25 Oct, 5 days later). W 2-1 at Atlético (8 Nov). W 2-1 v Atlético (2 Dec). W 2-1 v City (8 Dec). That is 5 games, W3 L2, 9-9, every win by one goal, the last three won, goal difference 0 | 6 | PASS |
| Next match: nextMatches[0] is Real Zaragoza (home) v FC Barcelona, Copa del Rey R32, 15 Dec 20:00Z. That is Tue 21:00 CET and Wed 16 Dec 07:00 AEDT. It is the very next fixture | 2 | PASS (see N1) |
| Quotes: all 10 quoted strings are exact substrings of sweep.md and sit only in the right block (#1, #3, #4, #6, #13). The curly apostrophe in "didn’t" is kept | 10 | PASS |
| Picks: title, author, outlet, URL and date for each match its sweep block, and all are FETCHED. Esteemed Kompany's missing byline and GOAL's missing date are disclosed | 5 | PASS |
| Article statistics are framed as the article's: O'Hanlon's projections, "The piece cites the record…", "The piece uses league goals-against figures" | 3 | PASS |
| Rules: no "Sofascore", @DKostanjsak, @NealGardner_ or @RobyPoto. Accents correct (Fermín, Martín, Koundé, Málaga, Atlético, Cubarsí, João) outside quotes and outlet names. 2,008 words. Standfirst 194 characters. Headline = notes alt 1 | 13 | PASS |
| Round-1 errors fixed (check-a E1–E2; check-b E1–E8) | 10 | PASS (all 10 fixed and still fixed after Gemini) |
| Round-1 notes (check-b N1 close paraphrase) | 1 | FAIL (only partly fixed, see E3 to E6) |
| Gemini diff (final vs clean, word level) | ~70 edits | FAIL (E1, E2, E3, E7). The rest are neutral; see Notes |

## ERRORS (exact fixes)

**E1. Gemini added an overstatement in the GOAL section, para 1.**
Now: "and the two full-backs did entirely different jobs."
"Entirely" is not in the source. Our own number section then shows Martín with a defender's stat line (0 key passes, 0 crosses), so the overstatement is undercut by our own data.
Fix: "and the two full-backs did different jobs."

**E2. Gemini moved the agency onto Martín in the GOAL section, para 1.**
Now: "while Gerard Martín pushed up on the left, turning that flank into the main route into City's half."
The source (sweep #3) says only that the left flank was the main route. The new wording credits Martín with making it so, which our data cannot show (0 key passes, 0 crosses v City). Restore the clean.md meaning.
Fix: "while Gerard Martín pushed up on the left, and that flank became the main route into City's half."

**E3. Gemini pushed the O'Hanlon summary into close paraphrase of sweep #1.**
Now: "He accepts that a leaky defence is a fair price for that output against ordinary opponents, where the gap in talent covers the risk."
Sweep: "Barça's attacking output makes their leaky defence an acceptable trade-off against weaker sides". The new text swaps synonyms into the same structure, and Gemini added "output".
Fix: "He is relaxed about the goals Barça give away, at least against ordinary opponents, where the gap in talent covers the risk."

**E4. Close paraphrase of sweep #3 in the GOAL section, para 2 (round-1 N1, not fixed).**
Now: "In his account, City threatened mainly from set pieces—the equaliser among them—and improved once Maresca made changes after the break."
Sweep: "most of City's threat came from set pieces, including the equaliser. Maresca's substitutions improved City after the break."
Fix: "In his account, City's danger came from dead balls, the equaliser included, and their best football came after Maresca turned to his bench."
(Still true to RAW: City subs at 50' and 66', none at half-time.)

**E5. Close paraphrase of sweep #13 in the Esteemed Kompany section, para 1.**
Now: "The writer argues that Tuesday showed a gap in technical quality—above all in the first half, when Barça's midfield of Rodri, Olmo and Fermín was simply better on the ball than City's. The conclusion goes beyond one night. Maresca's squad, the piece says, is not built for a possession game"
Sweep: "It argues the gap in technical quality, especially Barça's Rodri, Olmo and Fermín midfield in the first half, showed that Maresca's squad is not built for possession football."
Fix: "For the writer, the first half was a lesson in touch and control: Rodri, Olmo and Fermín kept the ball in a way City's midfield could not. The conclusion goes beyond one night. Maresca, the piece says, does not have the players to win by passing:"

**E6. Close paraphrase of sweep #4 and #6 (round-1 N1, not fixed).**
(a) Polo section. Now: "Polo reports that Flick tried the pairing in the final training session and kept faith with it ahead of a Gavi in good form."
Sweep: "Polo says Flick tested it in the last training session and picked it ahead of an in-form Gavi."
Fix: "According to Polo, the idea was rehearsed in the last session before the game, and it cost an in-form Gavi his place."
(Gavi was on the bench v City and came on at 89' for Olmo. The fix is consistent with that.)
(b) Shah section. Now: "Given how little the club has spent and how much it relies on La Masia, he says, Flick's back line gets less credit than it deserves."
Sweep: "Flick's defence deserves more credit than it gets, given the low spending and reliance on academy players".
Fix: "His argument is that a defence built on a small budget and a lot of La Masia is doing better than its reputation."

**E7. Gemini's dashes are inconsistent with house style.**
Gemini added 9 unspaced em dashes in prose: "pieces—the equaliser among them—and", "2 of 10—a rout", "8 duels—the statistical profile", "6 key passes—the most on the pitch—and", "141 touches—more than anyone on the pitch—and", "technical quality—above all". House copy (2026-12-06 weekly, this piece's own source lines) uses spaced " — ", and clean.md had none in prose.
Fix: restore the commas from clean.md, or at minimum change each "—" in the prose to " — ". If E4 and E5 are applied, the two dashes inside them go away.

## NOTES (no change required)

- N1. Zaragoza venue. nextMatches[0] has homeTeam Real Zaragoza (home, so "in Zaragoza" holds), but its slug is "fc-barcelona-real-zaragoza", which would normally mean Barça at home. There is no venue field. The homeTeam field is the authority and is consistent with a Copa R32 tie at the lower-division side. Recheck the venue before publishing if possible.
- N2. Front matter is new from Gemini. It repeats the title and standfirst, and the body still has an H1 and a "**Standfirst:**" line, so a Ghost/Substack import may print them twice. "author: Dev Das" is not in notes.md, and last week's final.md had no front matter. Confirm the format with the publisher. No tags or custom_excerpt from notes.md are included.
- N3. The other Gemini edits keep the meaning and pass: "outshot them 16 to 8" (16 v 8 total shots: true), "generated 1.34 expected goals", "hardly a comfortable one", "leans towards a blip", "Over a season, however", "the exact question", "the statistical profile of a defender's night", "If his positioning pulled City across", "yet together they show", "On one side sits…", "though the point stands anyway", "withdrew", "even if the one moment…", "though it has shrunk". "Proving" does not appear. Minor style: "That marks the better team on the night" is stiff, and "That was the better team on the night" reads better.
- N4. Polo section redundancy (in clean.md before Gemini): "When the demands are highest, he writes, '…cuando la exigencia es total'. In other words, quality players are important when the demands are total…" The demands clause appears twice. Optional: drop "When the demands are highest, he writes," and use "He writes:".
- N5. The Shah ledger lists the article's points in the article's own order, with the same names as sweep #6 (an unavoidable list overlap). The wording is otherwise ours. Acceptable.
- N6. The following are not in RAW but are true as general knowledge: "Rodri, a former City midfielder" (also in sweep #2, which is not a pick) and "Balde, from La Masia". "Paris" for the PSG game is inferred from PSG being the home side.
- N7. Day names use European local time. Saturday (Málaga) was Sunday 04:30 in Sydney. The Next line gives both time zones correctly.
- N8. RAW lists both Atlético games (8 Nov and 2 Dec) as LaLiga. This does not affect the 5-game record.
- N9. Provider credit: the text never names the data provider (rule PASS). The longform skill asks for a "Data: Sofascore" credit at layout (check-b N10). Resolve this at layout, not in the copy.
