# expense-claim-audit

**Domain:** accounts payable. **Claude Opus 5.5, blind:** 0 of 5 solved, closest attempts 14 of 56 hidden claims wrong.

## The task

Accounts payable audits a travel and expense claim before paying it. The agent writes `audit(claim_dir)`, which returns, to the cent, the amount to pay the employee and the amount to recover, plus the set of flagged item ids. A one-page policy sets the rules:
- incidentals per diem, with partial first and last days;
- meal caps by city tier and headcount;
- alcohol excluded, and tips capped as a share of food;
- split bills, where only the employee's share counts;
- nightly lodging caps, with personal folio items taken out;
- mileage for the employee's own car;
- FX at the transaction date from a daily table;
- the missing-receipt threshold;
- duplicates and items already reimbursed;
- card charges with no explanation.

Each claim pairs a clean corporate card feed with the employee's own notes:

```
C5712: lodging, 3 night stay; room service USD 46.00 was personal
L1: lunch w/ Marisette from Quorvane, bar 2680 yen not claimed, 15630 JPY, 10/27
```

Guests and split shares are written several ways. Amounts come with symbols, currency codes or a decimal comma, and dates as 3/14, Mar 14, "the 14th" or a weekday. Later lines amend earlier values, and some lines are withdrawn as duplicates. The task includes ten public claims with audited results, and the instruction says they are the mild end.

## Where agents go wrong

Each attempt wrote a careful rule-based parser, matched the public claims, and tested it on its own rewordings. Most misses come from a single line written in a way the public claims never show, such as a split written as "I paid all, my 1/3 only", a drink noted as "beer ... (not claiming)", or "split evenly with" two colleagues. Of the 100 note lines that cost the attempts a claim, about half were split bills.

Some misses are about policy. One is a split cash meal where someone else paid the tip. Another is a seat upgrade noted inside a fare. With the hidden claims reworded into public phrasing, the five attempts would get 35 to 56 of the 56 right. Reading accounts for most of the difficulty, and policy for the rest.

## Grading

- 66 claims: 10 public with expected results and 56 hidden.
- The reward is 1 when both amounts match to the cent and the flag set matches exactly, on all 66 claims.
- The submission is imported by path as an unprivileged user, in a fresh process per claim with a hard CPU limit and a clean scratch area. Process creation, sockets and native code are blocked.
- Truth comes from an event-level generator and a separate truth engine, and the reference reproduces it on all 66 claims.
- The notes of each claim are parsed again and rejected unless they give back the exact events. A token audit checks that each amount, date and duplicate match has one reading.
- Readers in eight rounds went through 430 sampled hidden lines and read all of them correctly. We reworded each line they marked as possibly ambiguous.

Control submissions, each with reward 0: a constant answer; FX by posting date; ignoring corrections; ignoring the receipt rule; uncapped tips; ignoring split shares; per diem without partial days; and a decimal comma read as thousands. The reference with reordered keys and a different JSON layout gets reward 1.

## Blind results

Model: Claude Opus 5.5 (`claude-opus-5-5`), running as a Claude Code agent with a shell inside the task container, about 90 minutes per attempt, with no access to the solution, the tests or the web.

| Attempt | Reward | Hidden claims wrong | Pay right | Recover right | Flags right | Time |
|---|---|---|---|---|---|---|
| 1 | 0 | 14 / 56 | 50 | 47 | 55 | 80 min |
| 2 | 0 | 14 / 56 | 53 | 44 | 56 | 80 min |
| 3 | 0 | 29 / 56 | 46 | 34 | 56 | 85 min |
| 4 | 0 | 33 / 56 | 42 | 27 | 55 | 75 min |
| 5 | 0 | 20 / 56 | 52 | 39 | 56 | 85 min |
