# Check A, final pass (data): Raphinha profile

Files checked: final.md against draft.md and the raw-file results, then raphinha-profile.html against final.md.

- **Open errors: 0.** Clear to ship on data.
- **Blocking warnings: 0**

## Round 2 errors

Both fixed: "Hansi Flick's captain had returned with a thigh problem", and Levante "was 3-2 until stoppage time".

## Polish diff

- Every changed line was read. No number, name, date, minute, score or percentage changed.
- All quotes and translations are the same as in draft.md.
- The set of link addresses is the same. One was added a second time: Band's 5 November report, now also on the Champions League line. That use is correct (Band quotes him: "quero ganhar a Liga dos Campeões").
- No new claim and no shift of meaning that is wrong. Changes checked closely:
  - "hamstring injury" (was "a hamstring"): right, Sofascore lists "Hamstring Injury" and Ara reports a muscle tear.
  - "three of them against Atlético and two of those the Champions League quarter-final": right.
  - "None of those came straight after a match for Brazil": right.
  - "nearly a match and a half": right (1.33 to 1.42).
  - "on the day the deal was announced": right (5 November).
  - "costs Barça little when Gordon, Adeyemi and Gabriel Jesus are there": opinion, fine.

## Venues

- **Newcastle, Camp Nou:** confirmed in dataset h4YwPgVZySjflx1mF, item 15631368.
- **Australia, 29 September, Brisbane:** correct, keep it. The same dataset gives "Accor Stadium" (Sydney) for item 16814491, which is wrong. Diário do Grande ABC says Brisbane, and a web search summary citing the Socceroos match centre, ESPN and FotMob gives Suncorp Stadium, Brisbane.

## HTML

- raphinha-profile.html has the same body text as final.md, word for word, and the same 16 links in the same order.
- All 13 charts are present, in order, with matching alt text. The images are relative paths (charts/...), not embedded, so they must be uploaded or the paths replaced when publishing.
- The title and standfirst are not in the HTML. They are in the front matter of raphinha-profile.md, and match final.md.
