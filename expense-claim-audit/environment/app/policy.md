# Travel and expense claims: audit rules

Finance policy T&E-7. Every claim is audited with these rules before it is paid.

## The claim

A claim covers one business trip by one employee. Its folder holds:

- `trip.csv`: claim id, employee, destination city, and the local date and time of departure and return.
- `card.csv`: the corporate card transactions in the claim: id, transaction date, posting date, merchant, and the amount and currency as charged.
- `notes.txt`: the employee's notes, one line each. A line that starts with a card transaction id (`C1042: ...`) annotates that transaction. A line that starts with `L` and a number (`L3: ...`) is something the employee adds: an out-of-pocket expense, mileage, a correction, or a withdrawal. A line can point to another line by its id (`C1042`, `L3`, `line 3`) or, for a card transaction, by its merchant (`the Ossendry charge`).
- `prior_reimbursed.csv`: out-of-pocket items already paid to this employee on earlier claims.

`/app/cities.csv` gives each destination's tier (A, B or C) and `/app/fx_rates.csv` gives US dollars per unit of each currency for every day of 2026.

## Money and dates

- `$` alone always means US dollars. `€` is euros, `£` pounds, `C$` Canadian dollars, `¥` Japanese yen; the codes USD, EUR, GBP, CAD and JPY may be written instead. A comma followed by exactly two digits is a decimal comma (`42,50` is 42.50); followed by three digits it separates thousands (`3,800`).
- Alcohol, tips and personal items that a line mentions are parts of the charge (the card amount, or the amount on an out-of-pocket line), never added to it.
- Every amount converts to US dollars on its own, at the rate for the day of the transaction, rounded half up to the cent. For a card charge that day is the transaction date, not the posting date. Parts of a charge that the notes state (alcohol, tip, personal items) convert at the charge's day the same way; the rest of the charge is found by subtraction in dollars. US dollar amounts need no conversion.
- Every other result below is rounded half up to the cent where it is computed.
- Dates in the notes are in 2026 and inside the trip. A date written with numbers is month/day (`3/14` is 14 March). A weekday, or a day of the month alone (`the 14th`), means that day within the trip.

## Reimbursable amounts

1. **Air and ground transport** (flights, taxi, rideshare, train, parking): the amount, less any part the employee marks personal (for example a seat upgrade).
2. **Lodging**: the hotel charge less the personal items on it (minibar, movies, room service marked personal), up to the destination tier's nightly cap times the nights stayed. Caps: A 260.00, B 190.00, C 150.00 per night.
3. **Meals**: the food is the charge less alcohol and less the tip. Alcohol is never reimbursable. The tip is reimbursable up to 20% of the food. The meal cap for the destination tier and meal type is: A breakfast 25.00, lunch 35.00, dinner 75.00; B 20.00, 30.00, 60.00; C 15.00, 25.00, 50.00.
   - A meal the employee pays for guests: the people count is the employee plus the guests. Reimbursable: food plus allowed tip, up to the cap times the people count.
   - A split bill: the charge (the card amount, or the amount on an out-of-pocket line) is the whole bill the employee paid, and only the employee's share (a fraction) is claimable: the share of the food plus the share of the allowed tip, each rounded, up to the cap for one person. The other shares are personal.
   - Any other meal is for one person.
4. **Mileage** in the employee's own car: miles times 0.67. Kilometres convert at 0.6214 miles per kilometre. The payment is rounded once, at the end.
5. **Incidentals per diem**, paid without receipts for each calendar day from the departure date to the return date: A 20.00, B 16.00, C 12.00 a day, except that the departure day and the return day are paid at 75% (a trip that starts and ends on the same day: one day at 75%).
6. Anything the employee marks personal is not reimbursable.

## Receipts

An item without a receipt whose whole amount is over 75.00 dollars (after conversion) is not reimbursable at all, and is flagged. An item of 75.00 or less without a receipt is reimbursable as usual. An item has a receipt unless the notes say otherwise.

## Card transactions and out-of-pocket items

The company has already paid the card. The part of a card charge that is not reimbursable is recovered from the employee. A card transaction that no line annotates is personal: it is recovered in full and flagged.

The reimbursable part of an out-of-pocket item is paid to the employee. An out-of-pocket item with the same date, currency and amount as a card transaction in the claim (compared with the card's transaction date, not its posting date), or as an earlier out-of-pocket line, is a duplicate: it is flagged and not paid. An out-of-pocket item with the same date, currency and amount as a line in `prior_reimbursed.csv` was already paid: it is flagged and not paid.

## Corrections and withdrawals

An `L` line added later may change one stated value of an earlier line (nights, guests, share, alcohol, tip, a personal amount, the amount, the date, the distance), or may withdraw an `L` line. Treat a withdrawn line as if it had never been written. When two corrections change the same field of a line, use the newer one. Audit each line in its final, corrected form.

## Result

- `pay_employee`: the per diem, plus mileage, plus the reimbursable parts of out-of-pocket items.
- `recover`: the parts of card charges that are not reimbursable.
- `flags`: the ids of flagged items: the card transaction id for a card item, the `L` id for an out-of-pocket line.
