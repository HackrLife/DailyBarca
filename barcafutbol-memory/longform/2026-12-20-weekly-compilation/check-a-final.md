# Check A (data), final pass: final.md

Checker A, independent of the writer. I checked `final.md` (the Gemini-polished copy) against the raw files (FR, RS, ZR as in check-a.md) and sweep.md, using draft.md's trace comments as a map. I also compared it sentence by sentence with `clean.md` (the verified draft without comments) to find wording Gemini added.

**Items checked: 116 data and attribution items (the check-a-r3 set), plus 46 reworded sentences compared with clean.md.**
**Open data errors: 0. UNVERIFIABLE: 0. Added-nuance flags: 1 (recommend revert). Formatting flags: 1.**

## 1. Numbers, names, minutes, dates

- Every number token in final.md is identical to clean.md, as a multiset. I extracted and compared all of them: scores, points, gap, games, 71/59.32/11.68, 18/18.70, 34 s, 0.86, 0.04, 1.20, 72', 38', 66', 111, 165/176, 94%, 101, 120, 104/108, 10/11, 59%, 372/256, 5-5, 0.38/0.32, 29/18, offside 4, 3 saves, 37/39, 18', 3.6/0.6, eight pairings in 24 games, 52 minutes, and the fixture dates and times. Each was verified against raw in check-a.md, check-a-r2.md and check-a-r3.md and re-confirmed here. PASS.
- Names, minutes, scorers, cards and competitions are unchanged: Raphinha (1', 5'), Cancelo (assists at 7', 12', 42'; straight red at 66', "Argument"; goal at 51'), Gerard Martín (red at 38', VAR upgrade, Foul), Livaković for the injured Joan García, Pedri for Olmo, Lamine missing. PASS.
- Event identity, "Barça won 3-0" at Zaragoza (away), Madrid's game in hand, then 51-43 on 18 games each. PASS.
- Next fixtures: Espanyol v Barça, Sat 2 Jan 21:00 CET / Sun 3 Jan 07:00 Sydney; Sporting Gijón v Barça, Copa R16, Wed 6 Jan. PASS.

## 2. Quotes, outlets, authors, titles, dates, URLs

- All 5 headers (outlet, author, date, title) match sweep #1, #2, #3, #4 and #6. PASS.
- All 5 URLs are exact matches in sweep.md. PASS.
- Every quote, Spanish and English, is an exact substring of sweep.md. The one exception is our Peyret translation ("proving decisive in understanding"), which is faithful and marked "Our translation". PASS.
- Article statistics are still attributed: "The piece points to five straight wins ... averaging 3.6 ... 0.6" (SPORT), "eight pairings" (inside the El País quote), "52 minutes" (Gascón). PASS.
- Banned items: "Sofascore" 0, em-dash 0, en-dash 0, @DKostanjsak, @NealGardner_ and @RobyPoto 0. PASS.

## 3. Wording Gemini added that is not in clean.md

| # | final.md | clean.md | Verdict |
|---|---|---|---|
| G1 | "The defence is sturdier: 18 conceded against 18.70 expected" | "The defence is another matter: ..." | **FLAG, recommend revert.** This adds a comparative judgement that the data does not state. 18 against 18.70 shows the defence conceding at expectation (not luck). It does not show the defence being "sturdier" than the attack or than before. Clean's "another matter" makes the actual point. |
| G2 | "The BarcaFutbol number." (plain text, 5 times) | "**The BarcaFutbol number.**" (bold) | **FORMATTING FLAG.** The bold run-in labels were lost in all five sections. Restore them. |
| G3 | "a defence that remains Flick's biggest puzzle" | "a defence that is Flick's biggest puzzle" | OK. It matches the article's present tense ("tiene en la defensa su mayor rompecabezas", sweep #2). |
| G4 | "the number splashed across most reports was eleven" / "dispatched" / "struck twice" | "printed" / "beaten" / "scored twice" | OK, tone only. |
| G5 | "had built that cushion" | "had built it" | OK. Same referent (the gap). |
| G6 | "Rodri, operating as one of three centre-backs" | "one of its three centre-backs" | OK. Same claim (Gascón's back five). |
| G7 | "derailing Flick's plans", "Cancelo crafting all three goals", "supplied ... carved out", "Barça edged it seven to six", "breather" | equivalent | OK. Meaning and figures unchanged. |
| G8 | "Delorenzo examines", "Padilla divides his piece", "he argues that", "The one warning of the week belongs to Batlle, aimed at..." | equivalent | OK. What each article argues is unchanged. |
| G9 | "Barça still held 59 per cent", "The audit, though,", "Still, the line caught them offside" | no connectives | OK. The connectives do not alter the claims. |
| G10 | "Lamine remains on the missing list" | "Lamine is still on the missing list" | OK. Latest raw status is 19 Dec. |

None of the other reworded sentences changes a fact, a figure or what an article argues.

## Summary

- **Open data errors: 0.**
- **Flags to fix before publishing (2):** G1, revert "The defence is sturdier" to "The defence is another matter" (an evaluative claim our data does not support); G2, restore bold on the five "The BarcaFutbol number." labels.
- Quotes, URLs, attributions and all figures in final.md match the raw files and sweep.md.
