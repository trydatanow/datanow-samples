The inpatient pharmacy closes the controlled-substance books for its dispensing cabinets at the end of every shift, by hand, and wants that automated. /app/shifts/ holds ten past shifts that were reconciled by hand; their reports are in /app/examples/. Each shift folder holds log.txt, the shift's controlled-substance log as the nurses, technicians and pharmacists write it, one numbered entry per line (`#<entry> <time written> <author>: <text>`); roster.csv, the staff on the shift with their roles; and start_counts.csv, the count of every cabinet pocket when the shift opened.

The rules are pharmacy policy CS-14 in /app/policy.md, which also explains the floor shorthand and how entries point back to earlier ones. Products, count units, unit strengths, volumes and the names staff use for each product are in /app/formulary.csv.

Most of the work is reading the log correctly. Entries are free text: one transaction can be worded many ways, and a word that often goes with one kind of entry can turn up in another. Decide what each entry records from what it says as a whole, the way a pharmacist reading the log would, then apply the policy.

Write /app/reconcile.py, a single Python 3.13 file that uses only the standard library and defines `reconcile(shift_dir)`. Given the path of one shift folder like those in /app/shifts, it returns the shift-close report as a dict:

```
{"on_hand": {"<cabinet>": {"<product code>": <int>, ...}, ...},
 "open_discrepancies": ["<entry number>:<product code>", ...]}
```

`on_hand` has one integer for every cabinet and product in the shift's starting counts: the expected count at shift close. `open_discrepancies` lists the id of every discrepancy that is open at shift close, as the policy defines it, each once, in any order. The function reads /app/formulary.csv and the shift folder only. It must not use the network or start other processes.

Also run it on every folder in /app/shifts and save each report as JSON at /app/reports/<folder name>.json.

Grading: reconcile() is called on 48 hidden shift folders and on the 10 public shifts. The public shifts are the mild end of the set: two cabinets each, about 35 entries, few corrections and late entries, clean typing, and only a small share of the phrasings staff use. The hidden shifts come from the same units, products, policy and log format, but most cover three cabinets and run to about 65 entries (up to 80), with more corrections, late entries and back references. Their logs use many phrasings, abbreviations and number formats (such as `.5mg`) that the public logs do not show, and typos. Every entry is still clear to a careful pharmacist who knows the policy. Each call runs as an unprivileged user with no network and a 10 second CPU limit, with /app/formulary.csv in place. You pass only if, for every shift, every on-hand count and the exact set of open discrepancy ids match. Your saved reports for the public shifts must match as well.

You have 28800 seconds to complete this task.
