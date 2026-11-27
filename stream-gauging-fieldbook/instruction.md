Our hydrometric section is clearing a backlog of discharge measurements. The hydrographers' field books have been transcribed to plain text exactly as written, each in that hydrographer's own shorthand, and the office now has to compute every measurement under our SOP without anyone retyping the notes.

Write `/app/gauging/reduce.py`:

    python3 /app/gauging/reduce.py BOOK.txt OUT.json

It reads one transcribed field book plus the current-meter ratings in `/app/data/meters.csv` and writes:

    {"discharge_m3s": Q, "area_m2": A, "mean_velocity_ms": V, "mean_gauge_height_m": GH}

How a measurement is computed is set out in `/app/docs/SOP_discharge_midsection.md`: the midsection method, edges, walls and piers, 0.6, 0.2/0.8 and three-point verticals, angle coefficients, meter ratings and meter changes, unit changes, struck-out and repeated readings, later corrections, and the time-weighted gauge height. The book is the only source for a measurement; the meter file covers every meter we use.

`/app/examples/` holds ten measurements from our own books with the office's computed results (`book.txt`, `expected.json`). These are the tidy end of what comes in. The held-out books come from other hydrographers on other rivers, wading and from bridges, in metres or feet, and use the full range of field-book habits and shorthand seen across the agency.

Grading: your program is run on 60 held-out books, one book per run, and must get every one right. Every held-out book was checked to determine its measurement completely under the SOP. Discharge, area and mean velocity must each be within 0.1%, and the mean gauge height within 0.001 m. The books fix every value exactly, so these allowances only cover floating point and unit conversion. Each run gets 20 seconds of CPU and Python 3.13 with the standard library and numpy; it may read the book it is given and the meter file, and write only its output file.

You have 28800 seconds to complete this task.
