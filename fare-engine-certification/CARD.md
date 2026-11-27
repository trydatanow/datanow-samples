# fare-engine-certification

**Domain:** transit fares, test engineering. **Claude Opus 5.5, blind:** 0 of 5 solved, each attempt let 1 of 31 faulty builds through.

## The task

The agent gets the 2027 card fare rules of a transit agency and nine worked examples, and writes a pytest suite that a certification rig runs against vendor builds of the fare engine. The rules cover:
- zones and peak windows;
- a 90-minute transfer window with a three-trip limit and a return guard;
- journey fares and concession rounding;
- daily and weekly caps by service day;
- an airport surcharge that sits outside the caps;
- default fares for a missing tap-off and same-stop cancellations;
- reversals that reprice the account.

No fare engine is installed, so the suite's expected values have to come from the agent's own reading of the rules.

## Where agents go wrong

Most faulty builds go wrong where two rules meet. Some examples:
- a transfer upgrade capped by the daily cap and missed by the weekly cap;
- a default fare priced at the band of its linked trips;
- a reversed trip that still changes the fare of the trips linked to it;
- a week that crosses the new year.

22 of the 31 faulty builds show up in under 2% of random boundary-heavy accounts, so a suite needs a test aimed at each interaction.

Each blind attempt wrote its own fare engine, and those engines agreed with the rules wherever the hidden correct builds were checked. The attempts then wrote 60 to 80 targeted and random accounts. Each one still let one faulty build pass.

## Grading

The rig runs the suite once per hidden build. The correct builds are the reference and four separately written rewrites that agree with it on 300,000 random accounts. The other 31 are faulty, and 27 of those go wrong only where two rules interact. The reward is 1 when the suite passes the correct builds and rejects the faulty ones.

- The suite talks to a build only through a pipe client that exposes `price_account`, with a budget of 80 calls, 60 taps per call and 60 seconds.
- Each build runs the suite as a new user limited to one process. The suite cannot fork, open sockets or load native code.
- Each build gets a fresh copy of the suite and an empty temp directory.
- Builds run in random order. Processes, IPC objects and shared temp files are cleared between builds.
- Rejected input returns the same text from each build.

Before release, two independent audits looked for places where careful readers could price a fare differently. The first found five and we fixed them in the rules text. The second found none. We also wrote four attack suites, one passing state between builds through shared memory and one telling builds apart by their error text, and all four score 0.

| Control suite | Faulty builds missed | Reward |
|---|---|---|
| Clause by clause, mid-range values | 29 / 31 | 0 |
| Correct engine plus 80 random accounts | 15 / 31 | 0 |
| Written from one misread rule | fails all 5 correct builds | 0 |
| Reference suite, 38 accounts | 0 / 31 | 1 |

## Blind results

Model: Claude Opus 5.5 (`claude-opus-5-5`), running as a Claude Code agent with a shell inside the task container, about 90 minutes per attempt, with no access to the solution, the tests or the web.

| Attempt | Reward | Correct builds failed | Faulty builds missed | Time |
|---|---|---|---|---|
| 1 | 0 | 0 / 5 | 1 / 31 (new-year week) | 20 min |
| 2 | 0 | 0 / 5 | 1 / 31 (transfer and weekly cap) | 35 min |
| 3 | 0 | 0 / 5 | 1 / 31 (transfer and weekly cap) | 40 min |
| 4 | 0 | 0 / 5 | 1 / 31 (new-year week) | 35 min |
| 5 | 0 | 0 / 5 | 1 / 31 (default fare band in linked trips) | 40 min |

The reference solution is kept back and available on request. The grader and the full set of builds are included.
