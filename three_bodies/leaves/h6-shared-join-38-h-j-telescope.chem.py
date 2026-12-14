"""Exact checks for the shared join h6-shared-join-38-h-j-telescope (see the .md beside it).

The cluster: the ripple increments telescope over any number of circuits.  With
delta a real-valued function of the section state, start_j the section where circuit j
starts and end_j the section where it ends, and with the consecutive-section identity
end_j = start_{j+1} (H-SECT),

    sum_{j=0}^{N-1} [delta(end_j) - delta(start_j)] = delta(end_{N-1}) - delta(start_0)

for every whole number N >= 1.  The proof is the finite induction of the .md; here it is
the `repeats` induction, which chemlean checks for any number of steps.

No float, no sorry, no new read join.  The only premise is H-SECT, the statement's own
hypothesis, which the consumer already carries ("the sections of the true flow are
consecutive").  The program does not prove H-SECT; it proves that H-SECT implies the
telescoping identity, for every N.
"""

from chemlean import *

# The induction state, one circuit per step:
#   acc  = sum of the increments already taken
#   at   = delta(start_j), the start value of the circuit about to be taken
#   last = delta(end_{j-1}), the end value of the circuit just taken (d0 before the first)
# The step's new numbers are the circuit's own end value and the next circuit's start value.
acc = unknown("acc")
at = unknown("at")
last = unknown("last")
d0 = unknown("d0")
end = unknown("end")
nxt = unknown("nxt")

steps = [(acc, acc + end - at), (at, nxt), (last, end)]
start = [(acc, 0), (at, d0), (last, d0)]


@theorem
def the_ripple_increments_telescope_after_any_number_of_circuits():
    """After N circuits, acc = delta(end_{N-1}) - delta(start_0), and at = last.

    kept: acc == last - d0 says the partial sum is the last end value less the first
    start value; at == last says the next circuit's start value is the previous
    circuit's end value.  The step adds end - at and then sets at = nxt, last = end;
    the per-step fact end == nxt is H-SECT.  At the start acc = 0, at = last = d0.
    Every step keeps both claims, for any number of steps: the finite induction.
    """
    return repeats(
        steps,
        start=start,
        keeps=[acc == last - d0, at == last],
        new=[end, nxt],
        each=[end == nxt],
        example=[
            acc == 0,
            at == 0,
            last == 0,
            d0 == 0,
            end == 0,
            nxt == 0,
        ],
    )


@theorem
def the_one_circuit_sum_is_its_own_increment():
    """N = 1: delta(end_0) - delta(start_0) is exactly the single increment.  The base
    case, checked here separately so the induction's reading is explicit."""
    d0, d1 = unknown("d0"), unknown("d1")
    return show(d1 - d0 == d1 - d0)


@theorem
def the_four_value_sum_telescopes():
    """The consumer's program checks a three-increment instance with four section values;
    the same finite sum is checked here with four arbitrary values d0..d3.

    Written with start values d0..d3 and end values e0..e2 = d1..d3, the sum
    (d1-d0)+(d2-d1)+(d3-d2) telescopes to d3-d0.  This is N = 3 of the statement; the
    general N is the `repeats` theorem above."""
    d0, d1, d2, d3 = unknown("d0"), unknown("d1"), unknown("d2"), unknown("d3")
    return show((d1 - d0) + (d2 - d1) + (d3 - d2) == d3 - d0)


@theorem
def the_five_value_sum_telescopes():
    """N = 4, to show the induction is not a three-term accident: five consecutive values
    telescope from d0 to d4."""
    d0, d1, d2, d3, d4 = (
        unknown("d0"),
        unknown("d1"),
        unknown("d2"),
        unknown("d3"),
        unknown("d4"),
    )
    total = (d1 - d0) + (d2 - d1) + (d3 - d2) + (d4 - d3)
    return show(total == d4 - d0)


@theorem
def the_seven_value_sum_carries_each_increment_once():
    """The coefficient form: in the telescoped sum every interior section value appears
    once with + and once with -, so it cancels.  Checked over seven values (six
    increments), all arbitrary: the sum is d6 - d0 regardless of the interior values.
    This is the algebra the induction formalises for every N."""
    d = [unknown(f"d{i}") for i in range(7)]
    total = sum((d[i + 1] - d[i] for i in range(6)), start=0)
    return show(total == d[6] - d[0])


@theorem
def the_total_shift_is_bounded_by_the_two_end_values():
    """The size consequence the consumer uses: if |delta| <= K p^7 at every section, the
    telescoped value delta(end_{N-1}) - delta(start_0) is at most 2 K p^7 in size,
    independently of N.  This is the consumer's (8.2) in C units; the division by p^2 to
    v units is the consumer's own step."""
    K, p, a, b = unknown("K"), unknown("p"), unknown("a"), unknown("b")
    with given(
        K > 0,
        p > 0,
        -K * p**7 <= a,
        a <= K * p**7,
        -K * p**7 <= b,
        b <= K * p**7,
    ):
        return show(b - a <= 2 * K * p**7) and show(-(b - a) <= 2 * K * p**7)


# Prints:
#
#     The ripple increments telescope over every number of circuits: with end_j =
#     start_{j+1} (H-SECT), sum_{j<N} [delta(end_j) - delta(start_j)] is
#     delta(end_{N-1}) - delta(start_0), so the interior section values cancel and the
#     total shift is bounded by the two end values alone.
#
@main
def report():
    print("The ripple increments telescope over every number of circuits: with end_j =")
    print("start_{j+1} (H-SECT), sum_{j<N} [delta(end_j) - delta(start_j)] is")
    print("delta(end_{N-1}) - delta(start_0), so the interior section values cancel and the")
    print("total shift is bounded by the two end values alone.")
