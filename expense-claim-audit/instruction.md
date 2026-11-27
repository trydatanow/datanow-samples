Build `/app/audit.py`: one Python 3.13 file, standard library only, with a function `audit(claim_dir)` that audits a single travel and expense claim under policy T&E-7 (`/app/policy.md`).

**Input.** `claim_dir` is a folder shaped like the ones under `/app/claims/`:

- `trip.csv` - who travelled, where, and when they left and came back;
- `card.csv` - the corporate card transactions included in the claim;
- `notes.txt` - the employee's free-text lines, one per annotated card transaction or added item;
- `prior_reimbursed.csv` - out-of-pocket items paid on earlier claims.

Destination tiers come from `/app/cities.csv` and daily dollar rates from `/app/fx_rates.csv`. Read nothing else. The grader blocks network access, starting processes, and importing `socket`, `ssl`, `ctypes` or `multiprocessing` (directly or through another module), so keep to the rest of the standard library.

**Output.** A dict with exactly these three keys and no others, for example

```
{"pay_employee": "312.07", "recover": "48.10", "flags": ["C1042", "L4"]}
```

Dollar amounts are strings with two decimal places. `flags` holds each flagged transaction or line id once, in any order.

**Reports.** Once the module works, run it over each folder in `/app/claims/` and write the dict to `/app/reports/<folder>.json`. The accepted audits of those ten claims are in `/app/examples/` for comparison.

## About the notes

Employees write their notes however they like, so the same expense turns up in different words. Keywords are a poor guide: "airport" appears in taxi, train and parking lines alike, and "hotel" can sit in a line about a taxi. Work out which expense a line describes, as an accounts-payable reviewer would, and only then apply T&E-7.

## The ten examples and the hidden set

The ten claims in `/app/claims/` are easy: two- or three-day trips, short card feeds, few added lines, hardly any corrections, no typing mistakes, and a narrow selection of the ways people phrase things. The hidden set adds 56 claims under the same policy, cities and currencies. Those trips last from one to six days and carry more card charges, more out-of-pocket items, more corrections and withdrawals, typos, and wording, shorthand and number formats that never appear in the ten examples. None of them is ambiguous to someone reading it against T&E-7.

## Scoring

The grader imports your module as an unprivileged user and calls `audit()` once per claim, each in a new process with a hard limit of 10 seconds of CPU, no network, and the two tables at their usual paths. Nothing one call writes is left for the next. It runs all 66 claims: the 56 hidden ones and the ten examples. The reward is 1 only when every claim has `pay_employee` and `recover` equal to the cent and exactly the right set of flags, and your files in `/app/reports/` agree with the expected audits of the ten examples. Otherwise it is 0.

You have 28800 seconds to complete this task.
