# 71. Forward tests on the original starts

[The earlier runs](../data/any_start_longer.csv) have
75 departures, 31 hits, 70 late and 19 waiting among the
195 selected starts. This note keeps those historical
labels intact. In particular a time limit is not evidence
that a motion stays.

I read the draw generator in [any_start_map](../any_start_map.py),
the acceptance and hit checks in [settled_by](../settled_by.chem.py),
the interval step interface in
[three_body_ellipsoid](../three_body_ellipsoid.chem.py),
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
order shown. The first three were late in the historical
CSV. Draw 1991 was waiting there.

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

[The input tests](../../tests/test_b_original_rows.py)
check these fractions and enclose the centre energies.
Multiplying the energies by one million gives numbers
strictly between −32162 and −32161, −6667 and −6666,
−36526 and −36525, and −352325 and −352324. The last
start was historically labelled `waiting` in the CSV; that
time-limit label is retained there.

## 2. Endpoints from the long scan

The calculations for 317, 350 and 829 used 480 bits; 1991
used 384 bits. The terminal labels refer to the indicated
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

Draw 829 has also completed an independent 480-bit replay. This is
separate from the scan row above. At step 41787 its exact clock lies
in the outward-rounded interval [1382.624550, 1382.624551], and
the terminal distance for pair (0, 1) lies in
[0.000791437953, 0.000791437954]. The endpoints are rational
decimals rounded outward from the exact clock and distance fractions
in the replay log. In particular the upper distance endpoint is below
1/1000.

Draw 1991 is a result from the long scan, not an independent
replay. Its logged stepper clock value is exactly
144257258835/268435456 (the displayed decimal above is
rounded). At that endpoint the logged departure certificate
has leaver 2, outward speed lower bound
995960732594281263665447875645143986134780676523619869397223 /
803469022129495137770981046170581301261101496891396417650688,
pair-distance bounds
46431860038426694210429304521647598671866560581278809990853 /
1606938044258990275541962092341162602522202993782792835301376
and
234159081446859175038032073014619307395401040475100935884009 /
803469022129495137770981046170581301261101496891396417650688,
and far-distance lower bound
376254938236832949059463603118483331904842550488287550893361281 /
117306477230906290114563232740904869984120818546143876977000448.
The logged spin-loss bound is
7351759403799731141691103240348638487635415821124140249 /
803469022129495137770981046170581301261101496891396417650688.

The stepper can report an approach up to 101/100 times
the hit distance. For this reason the replay requires
a separate exact check that the terminal interval for
the reported pair lies strictly between zero and 1/1000.
A strict upper bound suffices for a hit even if another
pair met the floor earlier. This calculation makes no
claim about the motion after a hit.

For 350 and 1991 the scan tested for escape every 250 steps.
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
~~~

These tests do not classify any other draw. A failure to
prove clearance, exhaustion of precision or reaching a
step budget leaves the start unresolved.
