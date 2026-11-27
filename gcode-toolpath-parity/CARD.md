# gcode-toolpath-parity

**Domain:** CNC machining. **Claude Opus 5.5, blind:** 0 of 5 solved, closest attempt 10 of 600 hidden programs wrong.

## The task

The agent writes `simulate(program, setup)` in standard-library Python. For a G-code program it returns the rapids, feeds, arcs and dwells that the LinuxCNC 2.9.4 `rs274` interpreter would command, in machine millimetres. When the interpreter refuses a program, the function returns the error and the line where the interpreter stopped.

The real interpreter is installed in the agent's image, where the agent can run it on any program it writes, and the verifier image does not have it. The task comes with 59 public examples.

## Where agents go wrong

The interpreter is a long list of small rules that act on each other. Cutter radius compensation is resolved one block late through a look-ahead queue. Canned cycles carry an initial level across a run of cycle blocks. Offsets, tool length and arc tolerances each follow their own conventions.

The agents worked through the examples, then fuzzed their code against the real interpreter with 2,000 to 75,000 random programs per attempt and got close. They lost on branches that random programs rarely reach. In 9 of the 10 blind attempts we ran, the agent missed this one: while G2 or G3 is active, a block with only I and J words cuts another arc, here a full circle. In 5 of the 10 attempts the agent also missed one or more of these:
- a G43.2 block with a Z word adds Z to the active tool length offset;
- under cutter compensation, a G0 move at a convex corner gets an extra straight rapid;
- when compensation starts on an arc, the arc centre moves;
- a G98 cycle that follows a G99 cycle uses the current height for its first move.

All of these fall inside the input domain the instruction declares, and one run of the interpreter shows each of them. The public examples include none of them.

## Grading

- 600 hidden programs of three kinds: realistic job-shop programs, random programs over the declared domain, and short corner cases.
- Answers come from the real interpreter, recaptured on linux/amd64 with identical output.
- About 5% of generated programs were dropped, and the instruction says so. They stopped on an error outside the listed codes, or hit a last-bit floating point tie that differs between CPU architectures.
- Discrete fields must match exactly. Coordinates must match within 0.01 mm, the rounding of the interpreter's printed output.
- The submission is loaded by path as an unprivileged user, in a fresh process per program with a hard CPU limit. It cannot start processes, open sockets or load native code.
- The reward is 1 when all 600 programs match.

| Control submission | Hidden programs wrong | Reward |
|---|---|---|
| Interpreter without cutter compensation | 376 | 0 |
| Reference without concave-corner handling | 141 | 0 |
| Wrong canned-cycle retract | 72 | 0 |
| Constant answer | 600 | 0 |
| Disables the CPU timer | 7 | 0 |
| Sleeps past the limit | 7 | 0 |
| Reference with its output reformatted | 0 | 1 |

## Blind results

Model: Claude Opus 5.5 (`claude-opus-5-5`), running as a Claude Code agent with a shell inside the task container, about 90 minutes per attempt, with no access to the solution, the tests or the web.

| Attempt | Reward | Hidden programs wrong | Time |
|---|---|---|---|
| 1 | 0 | 13 / 600 | 85 min |
| 2 | 0 | 36 / 600 | 120 min |
| 3 | 0 | 10 / 600 | 85 min |
| 4 | 0 | 13 / 600 | 150 min |
| 5 | 0 | 10 / 600 | 80 min |

All five attempts passed the 59 public examples. A first round of five attempts also scored 0 of 5, with 8 to 14 programs wrong each.

The reference solution is kept back and available on request. The grader and the full hidden set are included.
