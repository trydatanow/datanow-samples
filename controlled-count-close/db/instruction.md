The inpatient pharmacy closes the controlled-substance books for its dispensing cabinets at the end of every shift, by hand, and wants that automated. /app/shifts/ holds ten past shifts that were reconciled by hand; their reports are in /app/examples/. Each shift folder holds shift.sqlite, the cabinet system's export for that shift: the shift window, the roster with roles, the starting count of every cabinet pocket, and every numbered log entry with its transactions, co-signs, corrections and pharmacist resolutions.

The rules are pharmacy policy CS-14 in /app/policy.md. Products, count units, unit strengths and volumes are in /app/formulary.csv.

How the export stores things: times are local `YYYY-MM-DD HH:MM`. `entry.late_for` is set only on a late entry, and holds the time it states. In `txn`, `units` is the number of count units moved; `dose_mcg` and `amount_mcg` are in micrograms, and a NULL `dose_mcg` on a removal means no dose was written; `ref_entry` is the entry a waste, return or receipt is against; `other_cabinet` is the other end of a transfer. A `cosign` row is a co-sign by the entry's author. A `correction` row either voids or amends `target_entry`; for an amendment `field` is one of `qty`, `dose`, `amount`, `witness`, and `new_value` is written in the same units as the column it replaces (units, mcg or an employee id). A `resolution` row names the discrepancy by `target_entry` and `product`.

Write /app/reconcile.py, a single Python 3.13 file that uses only the standard library and defines `reconcile(shift_dir)`. Given the path of one shift folder like those in /app/shifts, it returns the shift-close report as a dict:

```
{"on_hand": {"<cabinet>": {"<product code>": <int>, ...}, ...},
 "open_discrepancies": ["<entry number>:<product code>", ...]}
```

`on_hand` has one integer for every cabinet and product in the shift's starting counts: the expected count at shift close. `open_discrepancies` lists the id of every discrepancy that is open at shift close, as the policy defines it, each once, in any order. The function reads /app/formulary.csv and the shift folder only. It must not use the network or start other processes.

Also run it on every folder in /app/shifts and save each report as JSON at /app/reports/<folder name>.json.

Grading: reconcile() is called on 48 hidden shift folders exported by the same system and on the 10 public shifts. The public shifts are the mild end of the set: two cabinets each, about 35 entries, few corrections and late entries. The hidden shifts come from the same units, products and policy, but most cover three cabinets and run to about 65 entries (up to 80), with more corrections, late entries and back references. Each call runs as an unprivileged user with no network and a 10 second CPU limit, with /app/formulary.csv in place. You pass only if, for every shift, every on-hand count and the exact set of open discrepancy ids match. Your saved reports for the public shifts must match as well.

You have 28800 seconds to complete this task.
