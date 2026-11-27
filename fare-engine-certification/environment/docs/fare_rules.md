Tollmere Transit: card fare rules, 2027 edition

All amounts are in cents. All times are local wall-clock time; the region does not
observe daylight saving.

1. Stops, zones and fares

Every stop is in one zone.

    Zone 1: CEN, MKT, HBR
    Zone 2: PRK, UNI
    Zone 3: NTH, RIV, AIR
    Zone 4: LKS, HIL

A trip's zone count is the absolute difference between the tap-on zone and the
tap-off zone, plus one. A trip within one zone is a 1-zone trip.

Adult fares:

    zones       1     2     3     4
    peak       290   360   460   570
    off-peak   230   290   370   450

Peak is Monday to Friday, from 06:30 up to but not including 09:30, and from 16:00
up to but not including 18:30, judged by the time of the tap-on that starts the
journey (section 4). Every other time, including all of Saturday and Sunday, is
off-peak.

2. Rider types

A card is either adult or concession for its whole history. Each concession fare is
half the adult fare in the same cell of the table, rounded to the nearest 10 cents,
with exact halves rounded up. The concession table is fixed in advance from the
adult table; discounts are never worked out on a part of a fare.

3. Taps and trips

A tap-on opens a trip. The next tap-off closes it if it comes no more than 150
minutes after the tap-on; the trip is then complete. A trip with no such tap-off
before the next tap-on, or before the end of the record, is incomplete. A tap-off
that does not close a trip (there is no open trip, or it is more than 150 minutes
after the open tap-on) is ignored; in the second case the open trip is incomplete.

A tap-off at the same stop as the tap-on, no more than 20 minutes after it, cancels
the trip. A cancelled trip costs nothing and is ignored for every purpose in
sections 4, 5 and 7.

An incomplete trip is charged the default fare: the 4-zone fare for the rider type,
in the band of its own tap-on. It is a journey on its own. It never continues an
earlier journey and nothing transfers from it.

4. Journeys and transfers

A complete trip starts a new journey unless it is a transfer. It is a transfer, and
continues the most recent journey, when all of these hold:

    a. the most recent journey is not an incomplete trip;
    b. the tap-on is in the same service day as the journey's first tap-on;
    c. the tap-on is no more than 90 minutes after the journey's first tap-on;
    d. the journey has fewer than 3 trips so far;
    e. the tap-on is not at the stop where the journey's latest trip so far
       (the one just before this trip in the journey) tapped on.

Every trip in a journey is priced in the band of the journey's first tap-on. The
journey fare is the highest single-trip fare among its trips so far. A trip's fare,
before caps, is the amount by which it raises the journey fare; often that is 0.

5. Caps

Fares count toward a daily cap and a weekly cap:

                 daily   weekly
    adult         1150     4300
    concession     570     2150

Trips are charged in tap-on order. A trip's charged fare is its fare before caps,
reduced if needed so that neither the service day's total nor the week's total of
charged fares goes over its cap. Totals are of charged fares, after any reduction.
The default fare for an incomplete trip is a fare and is capped the same way.
Surcharges (section 7) are never capped and never count toward a cap.

6. Service days and weeks

A service day starts at 03:00 and runs to 02:59:59 the next calendar day. A tap
before 03:00 belongs to the previous calendar day's service day. A trip belongs to
the service day of its tap-on. A week is Monday to Sunday by service day.

7. Airport surcharge

A trip that taps on or taps off at AIR carries a surcharge of 400 for every rider
type, once per trip, transfer or not, whatever the fare comes to after caps. An
incomplete trip carries it only if it tapped on at AIR.

8. Reversals

Customer service can reverse a trip by adding a reversal that names the trip's
tap-on. Taps are paired into trips first, as in section 3, exactly as if there
were no reversals: a reversed tap-on still ends the trip open before it, and
still takes the tap-off that closes it. The reversed trip is then removed, and
every remaining trip is priced as if the reversed trip had never been taken.
A reversed trip has status "reversed" whatever section 3 made of it (complete,
incomplete or cancelled). It costs nothing, with no fare and no surcharge, has
no journey, and plays no part in sections 4, 5 and 7.

9. The statement

price_account(rider, taps) returns a dict:

    trips        one entry per trip, in tap-on order, each a dict with
                   tap_on       id of the tap-on
                   tap_off      id of the tap-off that closed the trip, or None
                   status       "complete", "incomplete", "cancelled" or "reversed"
                   service_day  "YYYY-MM-DD"
                   journey      a label shared by the trips of one journey and by
                                no other trip, or None for cancelled and
                                reversed trips; labels are otherwise arbitrary
                                strings
                   fare         charged fare after caps
                   surcharge    airport surcharge
    days         {"YYYY-MM-DD": {"fare": int, "surcharge": int}} for every
                 service day that has a trip with status "complete" or
                 "incomplete" (even if its charges are 0), in no fixed order
    total        sum of every fare and surcharge

A tap is a dict. Tap-on and tap-off: {"id", "time", "stop", "kind"} with kind "on"
or "off". Reversal: {"id", "time", "kind": "reversal", "ref"} where ref is the id of
an earlier tap-on. Times are "YYYY-MM-DDTHH:MM:SS".
