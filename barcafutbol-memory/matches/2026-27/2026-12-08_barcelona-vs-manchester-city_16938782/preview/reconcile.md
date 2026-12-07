# Reconcile: Gemini prose pass vs verified draft (Barça v Man City preview)

Gemini model gemini-4-argon, sent in two halves (part A temperature 0.4, part B 0.3) with charts as [[CHART NN]] placeholders. Outputs: gemini_out_a.md (part B output kept in the run transcript; summarised below).

Gemini number_check: part A missing ['1 x1','2 x1'], new ['45 x1']; part B missing ['2 x2'], new [].

Decision: the verified draft (draft.md, both checkers at 0 open errors) is the base. Gemini added claims or changed meaning in most paragraphs, so its output was NOT adopted wholesale. Rejected examples:
- "Consequently, City concede 10.5 shots..." (invents a causal link between sprints and shots conceded)
- "They have dominated none of them" (overreach beyond "have not dominated")
- Semenyo "sitting out the line-ups against Arsenal and Leeds" (WRONG: he came off the bench v Leeds)
- bullet list with invented nicknames ("The Finisher", "The Ball-Carrier", "The Quiet Creator", "The Direct Outlet"), "Behind the Norwegian"
- "Haaland's average touch position", "City lost control of the ball", "forced to sit", "A defeat in Catalonia", "dismantled Celta"
- "The latest medical bulletin", "Officially, City's injury list", "is confirmed to referee", "upgrade from out to doubtful", "recovered to play"
- "highest-sprinting team", "Circle one more name, because nobody else will write about him", "do not bank on" (betting-adjacent)
- em dashes throughout part A

Adopted (wording only, no numbers, names or claims changed): 6 polishes
1. "That is the team arriving at Camp Nou on Tuesday: unbeaten in five, yet winners of just one of those five."
2. "The historical record says so, albeit with an asterisk."
3. "Still, history is not much use after a ten-year gap."
4. "The coaches matter far more, and in the dugout Maresca leads Flick 1-0."
5. "Statistically, it is a bad one: ... measure completely different jobs. ... and that is where the worry starts."
6. "Put yourself in Flick's shoes. Lamine and Pedri are injured, and De Jong is out too. What do you do?"

Check: sorted list of every number in final.md (trace comments stripped) is identical to draft.md. Headings identical. Final copy = final.md.
