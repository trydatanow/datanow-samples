# DataNow sample tasks

DataNow builds hard, checkable tasks for training and evaluating AI models. Our engineers and scientists wrote the five tasks in this folder. Each one is a complete environment with a grader, a reference solution and a hidden test set.

## The tasks

| Task | Domain | What the agent has to do | Graded against |
|---|---|---|---|
| [`gcode-toolpath-parity`](gcode-toolpath-parity/CARD.md) | CNC machining | Reproduce the exact tool path of the LinuxCNC G-code interpreter in pure Python, cutter compensation and canned cycles included | The real interpreter's output on 600 hidden programs |
| [`controlled-count-close`](controlled-count-close/CARD.md) | Hospital pharmacy | Reconcile controlled-substance cabinets at shift close, from a clean database (`db/`) or from the shift's free-text log (`notes/`) | Counts and open discrepancies on 48 hidden shifts |
| [`stream-gauging-fieldbook`](stream-gauging-fieldbook/CARD.md) | Hydrology | Reduce hydrographers' field books to discharge by the midsection method | Discharge, area, velocity and gauge height on 60 hidden books |
| [`fare-engine-certification`](fare-engine-certification/CARD.md) | Transit fares, test engineering | Write a certification test suite from a fare policy, with no fare engine to copy from | Pass 5 hidden correct builds and reject 31 hidden faulty ones |
| [`expense-claim-audit`](expense-claim-audit/CARD.md) | Accounts payable | Audit travel and expense claims from a card feed and the employee's own notes | Pay, recover and flags, to the cent, on 56 hidden claims |

## How Claude Opus 5.5 did

We gave each task to Claude Opus 5.5 (`claude-opus-5-5`) five times, running as a Claude Code agent with a shell inside the task container. Each attempt had about 90 minutes and no access to the solution, the tests or the web. The runs took place on 9 and 10 October 2026.

| Task | Solved | Closest attempt |
|---|---|---|
| gcode-toolpath-parity | 0 / 5 | 10 of 600 hidden programs wrong |
| controlled-count-close, `notes/` | 0 / 5 | 5 of 48 hidden shifts right, 97.5% of counts right |
| controlled-count-close, `db/` | 3 / 3 | solved in 12 to 25 minutes |
| stream-gauging-fieldbook | 0 / 5 | 55 of 60 hidden books wrong |
| fare-engine-certification | 0 / 5 | 1 of 31 faulty builds missed |
| expense-claim-audit | 0 / 5 | 14 of 56 hidden claims wrong |

Both variants of controlled-count-close contain the same shifts and the same answers. The agent solved the database version in minutes and failed all five times on the log, so its failures come from reading the log.

## What comes with each task

- A reference solution that scores 1 through the same grader a submission goes through.
- A do-nothing run that scores 0.
- Near-miss submissions that score 0: the textbook method, the reference with one rule taken out, and a constant answer.
- Attack submissions that score 0. They try to read the answer files, get out of the sandbox, or carry state from one graded run to the next.
- The blind results, attempt by attempt, in each task's card.

A task scores 1 only when the submission gets the whole hidden set right. The public examples sit at the easy end of the range, and the instruction tells the agent so.

## Running a task

Each task uses the Harbor (Terminal-Bench) layout: `instruction.md`, `task.toml`, `environment/Dockerfile`, `solution/solve.sh`, and a separate verifier image in `tests/`. With Docker and Harbor installed:

```
harbor run -p <task> --agent oracle --env docker   # reference solution, expect reward 1
harbor run -p <task> --agent nop --env docker      # no action, expect reward 0
```

Run `controlled-count-close/db` and `controlled-count-close/notes` as two separate tasks.

## Answer keys

We kept back the reference solutions for `gcode-toolpath-parity` and `fare-engine-certification`, and we'll share them on request. Their graders and hidden sets are here, so you can still score a submission against them.

## Files

- `data/tasks.jsonl`: one row per task, with the full instruction, the hidden set size, the grading rule and the blind result.
- `results/blind_runs.jsonl`: one row per blind attempt, with the hidden cases it got right and its time.
- One folder per task in the Harbor layout.

The held-back answer keys are fixed. Each hash below is the sha256 of the sorted `shasum -a 256` listing of the key's `solution/` folder (`cd solution && find . -type f | LC_ALL=C sort | xargs shasum -a 256 | shasum -a 256`):

- `gcode-toolpath-parity`: `b95ccb1b52361f7014326e699b4550dc148c31b7af14d6b514a296f8164989f5`
- `fare-engine-certification`: `7c5abd2a31770ebd41afc65fb16d20a1b0b6bf01393809cdd017783a05003f0a`

## License

Apache 2.0. Please keep these tasks out of training data; each file carries a canary string.


## About DataNow

DataNow LLC is an AI training data company. It runs expert teams that build training tasks and evaluations for AI labs, and helps companies sell or license their records for AI training.

- Website: https://www.trydatanow.com
- This dataset on the DataNow site, with a walkthrough: https://www.trydatanow.com/samples
- Expert teams for AI labs: https://www.trydatanow.com/for-labs
- Contact: support@trydatanow.com
