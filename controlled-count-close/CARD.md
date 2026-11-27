# controlled-count-close

**Domain:** hospital pharmacy. **Claude Opus 5.5, blind:** `notes/` 0 of 5 solved, `db/` 3 of 3 solved.

Both folders have the same job, the same rules and the same graded answers. In `db/` the shift arrives as the cabinet system's SQLite export. In `notes/` it arrives as the controlled-substance log that nurses, technicians and pharmacists keep. The agent solves the database version in minutes, so the pair separates reading the log from doing the arithmetic.

## The task

At shift close a hospital pharmacy reconciles its automated dispensing cabinets. The agent writes `reconcile(shift_dir)`, which returns the expected count for each cabinet pocket and the ids of the discrepancies still open. A one-page policy sets the rules:
- removals with the dose given;
- partial-dose waste, witnessed by an RN or pharmacist other than the person wasting, at the time or by a later co-sign;
- return to stock, the return bin, restock and removal to pharmacy;
- transfers, which count once they are received;
- resolutions that only a pharmacist can make;
- late entries, voids and amendments, voided voids included.

Lines in the `notes/` log look like this:

```
#9 2148 G. Varcoe: PACU: wd fent 100mcg x1 bay 8 (dose 50 mcg), 50 mcg wasted, w/ Brockless
#32 1257 Caddowen Chelwyn: RTS x1 oxy from my 1244 pull
#36 Esmery Selbourne: #11 number pulled was charted as 2 in error, correct number pulled is 1
```

Writers use brand names, put the strength next to the quantity, and give amounts in mg, mcg, mL or half tablets. A removal and its waste can share an entry. People point to earlier entries by entry number, by their own earlier time or by room, write the corrected value next to the old one, co-sign hours later, and make the odd typo. The task includes ten reconciled public shifts, and the instruction calls them the mild end.

## Where agents go wrong

Each attempt built a careful rule-based parser, matched all ten public shifts, and tested it on dozens to hundreds of its own rewordings. The hidden logs then use familiar words with other meanings:
- "in error" also marks an amendment that gives the correct value, where the parsers only expected a void;
- "need cosign" means the waste has no witness yet;
- "transfer #N in" is a receipt, and the parsers read it as a send.

A dose written with its volume, such as "2 mg/0.5 mL", was also taken for a strength. One misread entry creates a phantom discrepancy or a wrong count, and that fails the shift.

Our audit traced 99% of the wrong decisions to plain wording the parser misread. Rewording 1 to 3 entries into public phrasing fixed each of those decisions, and the audit found zero errors in policy logic. With the hidden events rewritten in public phrasing, the same programs would get 39 to 42 of the 48 hidden shifts right.

## Grading

- 58 shifts per variant, the same in both: 10 public with reconciled reports and 48 hidden.
- The reward is 1 when the on-hand counts and the exact set of open discrepancy ids match on all 58 shifts.
- The submission is imported by path as an unprivileged user, in a fresh process per shift with 10 s of CPU. It cannot start processes or open sockets.
- Truth comes from an event-level generator and a separate truth engine, and both reference solutions reproduce it. The reference parser re-reads each log and has to get back the exact event list. Further checks confirm that each time and amount has one reading.
- We had two reviewers read 67 hidden lines, 43 of them lines the agents misread. A pharmacist who knows the policy reads 66 of them one way. We fixed the policy text for the last one, and the graded answers did not change.

Control submissions, each with reward 0: a constant answer; ignoring corrections; ignoring the witness rule; treating a return-bin drop as a return to stock; letting a nurse resolve a discrepancy; and, in `notes/`, reading mL as mg. The reference with reordered keys and a different JSON layout gets reward 1.

## Blind results

Model: Claude Opus 5.5 (`claude-opus-5-5`), running as a Claude Code agent with a shell inside the task container, about 90 minutes per attempt, with no access to the solution, the tests or the web.

`db/`: 3 of 3 solved, in 12, 15 and 25 minutes.

`notes/`: 0 of 5 solved.

| Attempt | Hidden shifts right | Pockets right | Real discrepancies found | Reported ids that were real | Time |
|---|---|---|---|---|---|
| 1 | 0 / 48 | 90.8% | 99.4% | 39.6% | 80 min |
| 2 | 0 / 48 | 77.8% | 95.7% | 50.6% | 75 min |
| 3 | 5 / 48 | 97.5% | 98.2% | 54.6% | 75 min |
| 4 | 2 / 48 | 92.8% | 97.5% | 54.3% | 90 min |
| 5 | 0 / 48 | 91.5% | 95.7% | 40.2% | 85 min |

All five attempts got the ten public shifts right.
