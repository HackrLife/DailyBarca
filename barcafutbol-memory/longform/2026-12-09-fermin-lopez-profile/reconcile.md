# Gemini reconciliation (gemini_rewrite, model gemini-4-argon, temperature 0.4)
Input: verified_clean.md (draft.md with trace comments stripped, after Check A round 2 and Check B round 2).
Gemini number_check: missing_from_rewrite = [], new_in_rewrite = [] (no number, minute or rating changed).
Method: final.md = verified_clean.md + 55 accepted phrase-level edits from Gemini, applied by script (exact old/new strings), so every number, name, date and heading is carried from the verified draft.
Rejected (added claims or chart walk-through):
- "finishing fiercely from a tight angle" (adds an unverified description of the strike) -> kept "he finished from a tight angle".
- "the pure finisher" for Raphinha (adds a characterisation the xA data contradicts: 0.22 xA per 90) -> kept "the finisher".
- "worth far more than his assists alone suggest" (intensifier is an unmeasured claim) -> kept "worth more than his assists suggest".
- "the pizza chart" -> kept "the pizza" (Dev: never point at the chart).
No quotes were added or changed (the piece carries no direct quotations). Headline, standfirst, headings, image lines, captions unchanged.
