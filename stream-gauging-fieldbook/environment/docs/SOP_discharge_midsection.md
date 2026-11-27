# SOP HY-07: Computing a velocity-area discharge measurement (midsection method)

Applies to wading and bridge measurements made with mechanical current meters. Field books are transcribed as written; this SOP says how the office computes the measurement from them.

## 1. Units
Results are reported in metric units: discharge in m^3/s, area in m^2, mean velocity in m/s, gauge height in m. The book header states whether distances and depths are in metres or feet. A note in the book can switch the units for everything recorded after it, including corrections and re-measurements written later. Gauge heights are in the unit written with them, or in the book's units if none is written. 1 ft = 0.3048 m.

## 2. Current meters
`meters.csv` gives each meter's rating by serial number: `velocity = a + b * N`, where N = revolutions / seconds and velocity is in the unit given in the file. The formula applies at every N, including N = 0. When a meter has more than one row, use the row with the smallest `n_max` that is at least N (a blank `n_max` means no upper limit). A book may switch meters part way through; readings after the switch use the new meter.

## 3. Velocity in a vertical
Observation depths are fractions of the depth measured down from the water surface.
- 0.6 only: mean velocity = v(0.6).
- 0.2 and 0.8: mean velocity = (v(0.2) + v(0.8)) / 2.
- 0.2, 0.6 and 0.8: mean velocity = ((v(0.2) + v(0.8)) / 2 + v(0.6)) / 2.

## 4. Horizontal angle
When the flow is not at right angles to the tag line, the book gives either an angle coefficient (the cosine of the angle between the flow and the normal to the section) or the angle in degrees. Multiply the vertical's mean velocity by the coefficient (or by the cosine of the angle). With no note, the coefficient is 1.

## 5. Edges and spans
A wetted span runs from one edge to the next: a bank edge of water, a wall or abutment, or a pier face. The book gives each edge's station and depth (0 at a sloping bank). The velocity at an edge is 0 when its depth is 0, otherwise 0.7 times the mean velocity (after the angle coefficient) of the nearest vertical in the same span. A pier splits the section into two spans; nothing flows through the pier.

## 6. Midsection computation
In each span, order the points (edges and verticals) by station: b0 ... bn, with edges at b0 and bn. Partial widths:
- interior point i: (b(i+1) - b(i-1)) / 2
- first edge: (b1 - b0) / 2, last edge: (bn - b(n-1)) / 2

Partial area = depth x width; partial discharge = mean velocity x depth x width. Measurement discharge and area are the sums over all spans; mean velocity = discharge / area. A measurement may start from either bank.

## 7. Book keeping
- Readings that are struck out or marked void are not used.
- When a vertical is measured again, the later complete set of readings replaces the earlier one. A complete set has every observation depth of one of the methods in section 3; a later entry that is not a complete set does not replace anything.
- A correction written later in the book replaces the value it names.

## 8. Gauge height
The mean gauge height is the time-weighted mean of the gauge readings from the first reading to the last: trapezoids between successive readings, divided by the elapsed time. With a single reading, it is that reading.
