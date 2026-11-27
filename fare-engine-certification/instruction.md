Tollmere Transit is certifying fare engines from outside vendors against its 2027 card fare rules. Write the certification suite that the agency's test rig will run against each vendor build.

The rules are in /app/docs/fare_rules.md and are the only authority. Every build implements one function, `farecalc.price_account(rider, taps)`, described in section 9 of the rules. /app/docs/examples.json has a few accounts priced correctly. No engine is installed here; you may write your own to develop against.

Deliverable: a pytest suite in /app/suite/. That is one or more `test_*.py` files, optionally a `conftest.py` and `.json` data files, no subdirectories, at most 40 files and 512 KB in total. The suite must `import farecalc` and use only `farecalc.price_account`. It may use pytest 9.1.1 and the Python standard library, nothing else.

How it is run: `python3 /app/rig/run_suite.py /app/suite --engine DIR` runs the suite exactly as certification does, against the engine package at DIR/farecalc (default DIR is /app/engine). The build runs in a separate process, and inside the suite `farecalc` is a thin client that forwards `price_account` calls to it. Nothing else from the package is available and the build's source cannot be read. One run allows at most 80 `price_account` calls, at most 60 taps per call, and 60 seconds. A call past a limit raises RuntimeError. The suite cannot start processes, open sockets or load native code (ctypes, cffi and similar modules will not import). For every build it runs under a new user with a fresh copy of /app/suite and an empty temp dir, and the builds come in a random order, so nothing carries over from one build to the next.

The declared input domain:

- `rider` is "adult" or "concession".
- `taps` is a list of tap dicts as in section 9, in strictly increasing time order, with unique non-empty string ids, stops from the table in section 1, and times within calendar year 2027.
- Each reversal names the id of an earlier tap-on, and no tap-on is reversed twice.

Outside this domain behaviour is unspecified: a build may reject such input with any exception, or price it any way it likes. Inside it, a build may vary only what section 9 leaves open: the text of journey labels (only which trips share a label is specified) and the order of keys in `days`. Results are plain dicts, lists, strings, ints and None.

Grading: the suite is run against a hidden set of builds. Some are correct, independent implementations of the rules; the suite must pass on every one of them. The rest each misread the fare rules somewhere; the suite must fail (at least one failing or erroring test) on every one of them. Each faulty build gives a wrong statement for some input in the declared domain. The result is all or nothing: failing one correct build, or passing one faulty build, scores zero.

You have 28800 seconds to complete this task.
