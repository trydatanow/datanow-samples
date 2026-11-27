# Controlled substance cabinet reconciliation: shift close

Pharmacy policy CS-14. Applies to the automated dispensing cabinets (ADCs) on the inpatient units.

## Products and count units

Every product is counted in whole count units (carpuject, vial or tablet), as listed in `/app/formulary.csv`. The formulary gives the strength of one count unit and, for liquids, its volume, so an amount written in mg, mcg or mL can be converted exactly. A tablet can be split in half; nothing else is split.

## Record

The shift record is a numbered list of entries, in the order they were written. Each entry has a number, the time it was written, its author, and one or more transactions (some entries are notes with none). Staff roles come from the shift roster. A day shift runs from 0700 to 1900 on its date; a night shift runs from 1900 on its date to 0700 the next morning. Every time in a shift's record (the time an entry was written, the time a late entry states, or a time used to point back to an entry) is a 24-hour clock time at or after the shift's start and before its end, so on a night shift a time before 0700 is on the morning after the start date.

On the paper log an entry can point back to an earlier one by its number (`#14`, `entry 14`, `line #14`), or, for the author's own removal, by the time that removal was written (`my 0932 pull`) or by its room and drug (`the rm 412 dilaudid`). Floor shorthand: `wd` withdrawn; `x2` two units; `qty` quantity; `+12` twelve units added; `rm`/`pt` room, `bay` a PACU space, `bed` an ICU space; `RTS` return to stock; `RB` return bin; `rx destroyer` the waste container; `w/` or `wit.` witness; `need cosign`, `cosign pending`, `cosign later` or `witness to follow` means the waste has no witness yet; `rec'd` received; `transfer in` a receipt against the sending entry; `pt refused` or `held` means a dose of zero; `dup` duplicate; `par` the stocking level, and `exp` or `outdated` expired (reasons for sending stock back to pharmacy). Cabinets are named by unit: 4W (4 West), 5E (5 East), 6N (6 North), PACU, ICU. Drug names follow the formulary's `also_written_as` column, with or without the strength.

## What changes the cabinet count

- **Removal** for a patient: count goes down by the units removed. The quantity can be written as an amount of drug instead of a number of units; it converts with the formulary. A removal also states the dose given. If it does not, the whole amount removed was given.
- **Return to stock** (unopened unit put back in its pocket): count goes up.
- **Return bin** (unit dropped in the cabinet's return bin): the count does not change. Return-bin units belong to pharmacy until collected.
- **Restock** by pharmacy: count goes up.
- **Removal to pharmacy** (expired, recalled, par change): count goes down.
- **Transfer** to another cabinet: the sending cabinet goes down by the quantity sent. The receiving cabinet goes up by the quantity it records as received. Units sent but never received are on hand in neither cabinet.
- **Waste** does not change the count. It accounts for the part of a removed unit that was not given.

The expected on-hand count of a pocket at shift close is its starting count plus every transaction in the record at close.

## Waste and witness

For each removal, the amount removed (units removed less units returned to stock or to the return bin against that removal, times the unit strength) minus the dose given is the remainder. A remainder above zero must be wasted in one waste transaction for exactly that amount, witnessed by an RN or a pharmacist (RPh) other than the person wasting. A witness can sign at the time of the waste, or co-sign later in the shift with an entry of their own that names the waste; either counts. A pharmacy technician (CPhT), an LPN or a student nurse (SN) cannot witness.

## Discrepancies

A discrepancy is open at shift close when any of these holds, and no pharmacist has resolved it:

1. A removal has a remainder above zero and no waste against it. Id: the removal's entry.
2. A waste amount does not equal the remainder of its removal, or the waste has no valid witness by shift close. Id: the waste's entry.
3. A transfer was sent and never received. Id: the sending entry. A transfer received in a different quantity than sent. Id: the receiving entry.

A discrepancy id is the entry number and the product code joined by a colon, for example `27:HYD2`.

Only a pharmacist resolves a discrepancy, with an entry that names it (the entry number, and the product when that entry has more than one). A resolution does not change any count.

## Late entries and corrections

A late entry states the time its transactions actually happened, always earlier in the same shift. Its transactions count like any other.

An entry can be corrected only by a later entry that names it by number. A void removes the named entry completely. An amendment replaces one stated value of the named entry (quantity, dose, waste amount or witness); everything else in that entry stands. If the same value is amended twice, the later amendment wins. A void or an amendment that is itself voided has no effect.

The record as it stands at shift close, after every late entry and correction, is the record that counts.
