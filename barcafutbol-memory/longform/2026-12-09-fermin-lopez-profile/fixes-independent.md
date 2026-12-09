# Fixes from the independent checkers (check-a-independent.md, check-b-independent.md), 9 Dec 2026
Applied to draft.md (with trace comments) and final.md; verified_clean.md, fermin-lopez-profile.html and fermin-lopez-profile.md rebuilt from final.md (HTML/MD plain text identical). Script: checks/apply_fixes.py. Numbers unchanged except where a checker supplied a new verified figure (0.86 x3, nine regains, 0.71).

## Checker A
1. Pizza colour wording: "The blue slices are honest about the rest" -> "The rest is more ordinary." (Checker B 5 wording; removes the wrong colour claim.)
2. Comparison set: "every Barcelona attacker or midfielder in the data" -> "every player in our pull of eleven Barcelona attacking and central players with at least 450 LaLiga minutes"; added "Gabriel Jesus, Roony Bardghji and Òscar Gistau were not in the pull." (trace also lists Hamza Abdelkarim, Jesse Bisiwu, Brian Fariñas). Chart 06/10/12 subtitles and caption 06 now say "Barça attacking and central players".
- Advisory: "Camp Nou" removed (prose "at home"; chart 09 subtitle "Home 7 games").

## Checker B
1. "Barca's" -> "Barça's" in headline, .md title and meta_description. Headings now use "Barça" (H2 "Fermín Against Barça's Own Attack").
2. "a real improvement" -> "a recovery rather than a breakthrough: back to roughly his 24/25 level of 0.71 after last season's dip. A step, not a leap." What Next: "up from 0.57 last season and close to his 24/25 level" (trace comment there also corrected to 25/26 = 0.574).
3. Attacking-third regains: appended "— though Olmo, Adeyemi and Pedri are all on 0.86, so it is a near tie built on nine regains."
4. "the pressing number from the pizza" -> "the hunger to win the ball back, turned directly into a goal."
5. Walk-throughs removed: brightest patch -> "His busiest zone is ..."; "Start with what he produced" -> "His output has gone from ..."; "Then look at what the chances were worth" -> "The chances tell a calmer story."; "Three red slices" -> "Three numbers put him near the top of the dressing room"; blue slices line replaced; "Follow the colours in minute order." deleted; chart 12 paragraph rewritten without positions on the map; caption 04 -> "Per 90, LaLiga only: what he produced against what his chances were worth."; caption 06 -> set list; "Start with the comforting part." -> "The comforting part comes first."
6. Every press paraphrase now names an outlet from sweep.md, or is cut:
   - injury/surgery/World Cup: "as Ara and the club's medical update reported" (F1); "told Catalunya Ràdio, in an interview reported by 3Cat" (Q1)
   - shirt number: "the club's official 2026/27 squad-number list" (R1, club site)
   - red-card circumstances: "as Goal reported" (Q6); ban and appeal: "which stood after the Competition Committee rejected the club's appeal, according to SI and Comuniate" (F4)
   - Flick's bench remark: CUT (outlet unclear in sweep Q5); "That edge is part of why he presses..." also cut (unsupported link)
   - Olmo/Fermín pecking order: "Fichajes.net had Olmo back in the side in September; El Gol Digital had Fermín in front by October" (R2)
   - transfer story: "has gone quiet" cut; now "Two summers ago, Flick said, as Grada3 reported, that he was convinced Fermín would stay." (Q7)
   - role report: "SPORT's pre-City report had him considering Fermín wider" (R4); Ara interview remarks kept with Ara named (Q2/Q3)
7. Headings: no stock prefixes, no "Elite", no "City Test": "Fourteen Goal Involvements in 934 LaLiga Minutes, After a Summer Lost to Surgery" / "A No. 10 Who Lives on Lamine's Side" / "Club and Country, and Four LaLiga Seasons" / "Fermín Against Barça's Own Attack" / "Barcelona 6-1 Alavés: The Half That Explains Him" / "Hot Finishing, Lost Balls and a Red Card" / "Lamine's Partner, Raphinha's Supplier, Olmo's Rival" / "The Finishing, the Olmo Question and a Contract to 2031".
8. Cut ", and very probably kinder".
9. Chart 12: title "WHERE HE SITS IN BARÇA'S ATTACK AND MIDFIELD"; all non-Fermín points grey; key added (Fermín López / Other players in the set); subtitle names the set.
10. Chart 07: note "Bar length normalised to the higher value in each row".
11. Caption 08: " (event 16421091)" removed.

## Charts re-rendered
06 (subtitle), 07 (scale note), 09 (subtitle "Home" not "Camp Nou"), 10 (subtitle), 12 (title, colours, key, subtitle); chart-data 06, 07, 09, 10, 12 rewritten by the same build. All re-opened; validator passed.

## Re-check
checks/checker_a.py (raw-only recompute) on new final.md and all 12 chart-data files: 164 PASS, 0 FAIL, no unmapped numeric tokens (checks/check-a-independent-fixes-run.txt); draft.md also 0 FAIL. New checks added: 0.86 near-ties, 9 regains, 24/25 xG+xA 0.71, pull size 11, the three named squad players not pulled. "Sofascore" in final.md/html/md: 0; "Barca's": 0. Words: about 2,910.
Not re-run: the independent checker agents (orchestrator).

## Round 2 fixes (orchestrator)
Applied the 4 open errors from check-round2.md verbatim, with one wording tweak: Pedri's 0.24 xA per 90 is 'almost level with Fermín's 0.25' (0.242 v 0.247; chart-data/12). checks/checker_a.py re-run on the revised files: FAILURES: 0.
