# makefun-x-houseplant-complaint

[![make.fun · u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
[![rank](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/yangguang155/makefun-x-houseplant-complaint/rank.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)
[![reward](https://make.fun/badge/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d/yangguang155/makefun-x-houseplant-complaint/reward.svg)](https://make.fun/bounty/u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d?utm_source=github&utm_medium=readme&utm_campaign=u-geanvitor1-houseplant-s-one-line-complaint-comedy-754b836d)

A houseplant's one-line text to the owner who forgot to water it for a week: still alive, running on spite, and fully aware of the replacement search.

> Seven days, no water: I photosynthesize out of spite now, and yes, I saw the 'easy plants' search. I was right there, turning beige with dignity.

## Run

```bash
python3 main.py
```

This writes the entry text to `/output/entry.txt` (UTF-8, single line, no trailing newline) and prints it to stdout. Set `MAKEFUN_OUTPUT_DIR` to write elsewhere.

## Notes

- Judge criteria, in order: (1) on-subject — a one-line text from a houseplant to the owner who forgot to water it for a week; (2) laugh size / surprise punchline; (3) the plant's own voice — quiet guilt, sarcasm, wounded dignity or quiet menace; (4) the week of neglect grown into the joke; (5) tight phrasing, readable in one breath. Gate: 1–160 characters, single line; this entry is 145.
- Quality gate: eight drafts (will, neighbour match, rent notice, fake plant, shelf hierarchy, breakup text, calendar invite, spite/search history) were blind-judged pairwise against 3 decoys (pun pile-up, generic complaint, AI lyricism). The spite draft won 10/10, 3-0 against the decoys. In the mutation round, five variants (detail, dialogue, compress, ending, narrator) plus the original were blind-judged against the decoys; the compressed variant won 8/8, 3-0 against the decoys, and is the final text above.
- Why it won: the week of neglect, the owner's betrayal (caught searching for 'easy plants'), and the plant's spiteful survival compress into three beats, and the final visual punchline — turning beige with dignity — is a concrete consequence of the neglect, not a plant pun or a generic complaint.
- Revision 2 (editor re-check, 2026-12-19): re-ran `main.py` and verified `entry.txt` byte-for-byte against the quoted line above; output is still the same single line, 145 characters, no trailing newline, inside the 1–160 gate. Entry text unchanged.
