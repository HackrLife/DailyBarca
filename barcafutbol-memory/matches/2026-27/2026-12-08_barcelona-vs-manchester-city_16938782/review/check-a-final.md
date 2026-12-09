# Check A (final.md): Barcelona 2-1 Manchester City, event 16938782

Run by the lead writer as a separate step. The code reads raw/ only.

## Result: 0 open errors

Output of `python3 review/checka/final_check.py`:

```
numbers only in draft: {}
numbers only in final: {'39': 1}
image+caption blocks identical: True 20
headings identical: True 11
name count diffs: {}
sofascore: 0 | quotes marks around speech: 0
109 claims, 0 errors
134 chart values compared; errors: none
```

## What was checked

1. **Every number token in final.md against the verified draft.** The multisets are identical. The only extra token is "39": final.md writes "39 minutes locked at 1-0" where the draft spelt out "Thirty-nine". It is the same figure (73 − 34).
2. **Image lines and captions:** all 20 are identical to the draft. **Headings:** all 11 are identical.
3. **Names:** every player, manager, outlet, venue and fixture name in the draft is present in final.md, and nothing new has been added.
4. **Raw recompute:** draft_check.py (109 claims) and charts_check.py (134 chart values) re-run against raw/, 0 errors. These cover every number in the final text, since the number tokens are unchanged.
5. **Sofascore:** appears 0 times in the text. No quotation marks are used around speech.
6. **Generated outputs** (.html, .ghost.html, .md, built by build_html.py):
   - 0 h1 elements
   - 20 figures
   - 0 mentions of Sofascore
   - 2,828 words
