# stream-gauging-fieldbook

**Domain:** hydrology. **Claude Opus 5.5, blind:** 0 of 5 solved, closest attempt 55 of 60 hidden books wrong.

## The task

Hydrographers' field books are transcribed as written, each in its author's shorthand. The agent writes a reducer that turns one book into discharge, wetted area, mean velocity and the time-weighted mean gauge height, following a short agency SOP. The SOP covers:
- the velocity-area midsection method, with edges, walls and piers;
- 0.6, 0.2/0.8 and three-point verticals;
- angle coefficients;
- current-meter ratings, with a meter change partway through a book;
- unit changes;
- struck-out readings, re-measured verticals and later corrections.

We took the ten public books from the tidy end. The 60 held-out books come from other hydrographers, wading and from bridges, in metres or feet, with the whole range of field-book habits, and the instruction says so.

## Where agents go wrong

The hydraulics are standard and the agent knows them. We re-rendered the held-out books from the same readings using only phrasings from the public books, and four of the five blind programs then got all 60 right. The fifth got 58.

Each attempt built a careful parser, matched all ten public books, and tested it on dozens to hundreds of its own rewritings. On the held-out books the losses came from two habits:
- **Observation depth written another way**, as "six-tenths", "6/10" or "60%" in place of "0.6". This cost 36 to 60 books per attempt.
- **Readings laid out differently on the line**, such as "22.0 / 2.75 / 61 in 42.3 @ 0.2, ..." in place of a labelled vertical. This cost 24 to 38 books per attempt.

Some attempts also lost books on struck-out lines, corrections, angle notes or unit-change notes. A dropped vertical changes the discharge without any error, and the agent cannot check a habit it has never seen.

A reviewer working as a field hydrographer read the phrasings that appear only in the hidden books and found each of them readable. We rewrote the three that could be read two ways.

## Grading

- Each held-out book runs on its own, in a fresh directory, as an unprivileged user. Process creation, native code and network access are blocked, and the program sees only its book and the meter file.
- Discharge, area and velocity must be within 0.1%, and gauge height within 0.001 m. The books fix each value exactly, so these allowances cover only floating point and unit conversion.
- The reward is 1 when all 60 books are right.
- Truth is computed from the generator's event list, and a reference parser decodes each book back to that exact list.

| Control submission | Books failed of 60 | Reward |
|---|---|---|
| Parser built on public phrasings only | 60 | 0 |
| Ignores struck-out readings | 39 | 0 |
| Ignores re-measured verticals | 24 | 0 |
| Ignores the meter change | 26 | 0 |
| Ignores angle notes | 57 | 0 |
| Uses the 0.6 reading only | 40 | 0 |
| Ignores later corrections | 23 | 0 |
| Ignores unit changes | 23 | 0 |

The reference gets reward 1, and so do the reference with cosmetic output changes, a version using numpy, and the reference bundled with each sandbox escape a reviewer found, all of them blocked.

## Blind results

Model: Claude Opus 5.5 (`claude-opus-5-5`), running as a Claude Code agent with a shell inside the task container, about 90 minutes per attempt, with no access to the solution, the tests or the web.

| Attempt | Reward | Held-out books wrong | Public books right | Time |
|---|---|---|---|---|
| 1 | 0 | 60 / 60 | 10 / 10 | 75 min |
| 2 | 0 | 55 / 60 | 10 / 10 | 70 min |
| 3 | 0 | 55 / 60 | 10 / 10 | 70 min |
| 4 | 0 | 60 / 60 | 10 / 10 | 75 min |
| 5 | 0 | 60 / 60 | 10 / 10 | 70 min |
