# 71. Forward tests on the original starts

[The earlier runs](../data/any_start_longer.csv) have
75 departures, 31 hits, 70 late and 19 waiting among the
195 selected starts. This note keeps those historical
labels intact. In particular a time limit is not evidence
that a motion stays.

I read the draw generator in [any_start_map](../any_start_map.py),
the acceptance and hit checks in [settled_by](../settled_by.totum.py),
the interval step interface in
[three_body_ellipsoid](../three_body_ellipsoid.totum.py),
the box extraction in [b_transit_sample](../b_transit_sample.py)
and the permanent departure proof in [b_departure](../b_departure.py).
[b_forward_fates](../b_forward_fates.py) replays the original
fractions in **forward** time, with the original velocities
and positive masses. No external paper is used. The joins
to the step proof, initial values, interpretation of the
intervals and future bounds are by hand. Floating arithmetic
in the original draw generator selected the fractions.
No float forecast supplies a bound here.

## 1. Inputs

Use G = 1 and the original distance 1/1000 for a hit.
The positions in this table are multiplied by 1000 and
velocities by one million. Indices run from zero in the
order shown. Draws 1991, 1769 and 1799 were waiting in the historical
CSV. The other five were late there.

| Draw | Mass | Position | Velocity |
| --- | --- | --- | --- |
| 317 | 1/67 | 320, 826 | 482466, −1005042 |
| | 1/67 | −335, 609 | −270456, 412560 |
| | 65/67 | 244, 317 | 21774, −1080678 |
| 350 | 29/30 | 534, −236, −786 | 160179, −356286, −404190 |
| | 17/660 | −575, 335, −508 | 391715, 419160, 351296 |
| | 1/132 | −228, 698, 863 | −371755, −472553, −358282 |
| 829 | 16/607 | 31, −681, −241 | 119944, 166944, 220336 |
| | 575/607 | 362, 32, −918 | 152656, −131224, 173336 |
| | 16/607 | 823, −548, 542 | −244400, −245904, 218456 |
| 1991 | 188/223 | 130, −593, 698 | −46979, −425397, −168521 |
| | 31/223 | −66, −370, 547 | 72408, −128869, 215931 |
| | 4/223 | 82, −328, −92 | 132748, 419794, 147402 |
| 1769 | 109/117 | 181, −639, 26 | −211560, 434472, 860688 |
| | 1/18 | −769, 332, −722 | 192984, −479880, 841080 |
| | 1/78 | 249, 260, 921 | 52632, 936024, 962856 |
| 1390 | 31/42 | −689, −881, 382 | −449901, −18417, −418329 |
| | 13/84 | −553, −831, 826 | 385880, −32449, 674413 |
| | 3/28 | −649, 178, −205 | 68406, 490243, 278886 |
| 1639 | 150/157 | −146, −610, −525 | −169668, −1223809, −122538 |
| | 6/157 | −853, 63, −333 | 697524, −1539580, −1167253 |
| | 1/157 | 310, 111, 109 | −1275652, −868763, −89547 |
| 1799 | 1/208 | −81, −328, −843 | 449358, −544362, 173082 |
| | 89/104 | 667, −734, −982 | 153972, 406224, 177450 |
| | 29/208 | 303, −896, 928 | −394758, −381108, 46410 |

[The input tests](../../tests/test_b_original_rows.py)
check these fractions and enclose the centre energies.
Multiplying the energies by one million gives numbers
strictly between −32162 and −32161, −6667 and −6666,
−36526 and −36525, −352325 and −352324, −14558 and
−14557, −168746 and −168745, −2371 and −2370,
and −8016 and −8015 in table order.

## 2. Endpoints from the long scan

Draw 1991 used 384 bits, draw 1799 used 640 bits and the other six
used 480 bits. The terminal labels refer to the indicated
pair or escaping body. The time
and distance columns below are **rounded displays** from
the search log. For hits the last column is the displayed
upper bound at the endpoint. It need not locate the first
time a pair crosses the floor.

| Draw | Accepted steps | Approximate time | Test | Displayed distance |
| --- | ---: | ---: | --- | ---: |
| 317 | 97083 | 1486.9321 | Hit of 0 and 2 | 0.0009607901 |
| 350 | 48750 | 23737.9956 | Departure of 2 | |
| 829 | 41787 | 1382.6246 | Hit of 0 and 1 | 0.0007914380 |
| 1991 | 45000 | 537.4001668 | Departure of 2 | |
| 1769 | 51750 | 12525.8776518 | Departure of 2 | |
| 1390 | 48750 | 1375.3225386 | Departure of 2 | |
| 1639 | 73915 | 61345.7444340 | Hit of 0 and 2 | 0.0007763927 |
| 1799 | 66500 | 27017.2663279 | Departure of 0 | |

For draw 1639 the scan's exact clock fraction lies in [61345.744434, 61345.744435],
and its terminal distance interval for pair (0, 2) lies in
[0.000776392594, 0.000776392657]. These decimal endpoints are
rounded outward from the exact fractions in the scan log. The
upper distance endpoint is below 1/1000, so the scan endpoint is
an exact hit certificate.

Draw 317 completed an independent 480-bit replay. At step
97083 the clock lies in [1486.932126, 1486.932127] and
the distance of pair (0, 2) lies in
[0.000960790096, 0.000960790097]. These bounds are rounded
outward from the exact replay fractions. The earlier scan
recorded only rounded values for these quantities.

Draw 829 has also completed an independent 480-bit replay. This is
separate from the scan row above. At step 41787 its exact clock lies
in the outward-rounded interval [1382.624550, 1382.624551], and
the terminal distance for pair (0, 1) lies in
[0.000791437953, 0.000791437954]. The endpoints are rational
decimals rounded outward from the exact clock and distance fractions
in the replay log. In particular the upper distance endpoint is below
1/1000.

The scan also saved [exact departure bounds](../data/b_forward_departures.csv)
for draws 1991, 1769, 1390 and 1799. The table below rounds lower bounds down and
upper bounds up to six decimal places by integer division. The speed
is the lower bound on the outward radial speed. The middle interval
bounds the remaining pair distance throughout the future. The far
bound applies to each distance from the escaping body, body 2 in
the first three rows and body 0 in the last. The final column
bounds the magnitude of the change in angular momentum of the pair.

| Draw | Speed at least | Pair distance | Far at least | Spin loss at most |
| --- | ---: | ---: | ---: | ---: |
| 1991 | 1.239575 | [0.028894, 0.291436] | 3.207452 | 0.000010 |
| 1769 | 0.279958 | [0.355721, 3.082553] | 28.332038 | 0.000017 |
| 1390 | 0.490123 | [0.197428, 0.436348] | 4.275950 | 0.000144 |
| 1799 | 0.176751 | [1.933873, 12.813256] | 122.695528 | 0.000023 |

For 1799 the scan clock is 1856612404888485/68719476736,
in [27017.266327, 27017.266328]. A separate 640-bit replay
completed all 66500 steps. The clock and every departure bound
match the saved scan fractions exactly. This start is on one of the 20 levels
of [note 42](42-b-retrograde.md). The existence of real
repeating motions on its level is compatible with escape
from the rational start itself.

The separate 480-bit replay of draw 350 reached step 48750
at a clock in [23737.995601, 23737.995602]. It certified
departure of body 2 with outward speed at least 0.074059,
a pair distance in [1.019027, 2.704603] and both far
distances at least 29.670543. These bounds are rounded
outward from the exact replay fractions. The scan log for 350
recorded the leaver and displayed time without these bounds.

Draw 1991 completed an independent 384-bit replay. At step
45000 its exact clock lies in [537.400166, 537.400167].
Rounding the printed fractions outward gives speed at least
1.239575, pair distance in [0.028894, 0.291436], and far
distance at least 3.207452. The exact clock, leaver and
these four bounds match the saved fractions. The printed
tuple omits spin loss, so the table uses the original scan
for that bound.

Draws 1390 and 1769 completed independent 480-bit replays.
For 1390 the clock at step 48750 was 189022890389915/137438953472,
in [1375.322538, 1375.322539]. For 1769 the clock at step 51750
was 860771757888411/68719476736, in [12525.877651, 12525.877652].
Both agreed with the saved scans, including body 2 and all
five bounds.

Draw 1639 completed an independent 480-bit replay. At step
73915 the clock was 4215647457485959/68719476736. The distance
of 0 and 2 lay in [0.000776392594, 0.000776392657], rounded
outwards. The step count, clock, pair and both exact distance
endpoints agreed with the scan.

These are results from the long scan. The replay command checks
the clock and all five bounds for exact agreement with the file.
The table alone cannot establish arrival at the indicated endpoint.

The stepper can report an approach up to 101/100 times
the hit distance. For this reason the replay requires
a separate exact check that the terminal interval for
the reported pair lies strictly between zero and 1/1000.
A strict upper bound suffices for a hit even if another
pair met the floor earlier. This calculation makes no
claim about the motion after a hit.

For all five departures the scan tested for escape every 250 steps.
The replay needs only the successful endpoint. Every
preceding step through that endpoint must clear the floor,
using the bound over the whole step. The endpoint intervals
are left in physical units. With the original energy,
b_departure checks positive outward speed, positive
remaining radial work and a bound on subsequent torque
that prevents a hit in the surviving binary. Thus the
departure test concerns the entire future and also checks
the no-hit margin.

## 3. Reproduction

The default command lists the finite checks. The fast
tests check the catalog, strict comparison and original
data. Only the long runs below recompute the enclosures.

~~~sh
uv run pytest tests/test_b_forward_fates.py tests/test_b_original_rows.py
uv run python three_bodies/b_forward_fates.py --replay --draw 317
uv run python three_bodies/b_forward_fates.py --replay --draw 350
uv run python three_bodies/b_forward_fates.py --replay --draw 829
uv run python three_bodies/b_forward_fates.py --replay --draw 1991
uv run python three_bodies/b_forward_fates.py --replay --draw 1769
uv run python three_bodies/b_forward_fates.py --replay --draw 1390
uv run python three_bodies/b_forward_fates.py --replay --draw 1639
uv run python three_bodies/b_forward_fates.py --replay --draw 1799
~~~

These tests do not classify any other draw. A failure to
prove clearance, exhaustion of precision or reaching a
step budget leaves the start unresolved.
