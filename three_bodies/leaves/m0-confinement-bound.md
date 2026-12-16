# Leaf m0-confinement-bound: the tail lies in an explicit compact set

**Status: proved** (textbook; every step is shown, the joins below are by reading).
Program: `m0-confinement-bound.totum.py` (runs ok, no `sorry`; its theorems rest on
the stated givens, which are the hand joins below).

## Joins made by reading, and sources

- Energy is E = T - U, with T the kinetic energy in the centre frame and U > 0 the
  sum of m_i m_j / r_ij. So T >= 0 gives U >= -E. Hand join (definition).
- A point of a segment lies within its length of each end, so the pair bodies lie
  within g of the pair centre. The triangle inequality. The diameter is the largest
  of the three gaps. All hand joins. The program checks the arithmetic only, on
  numbers, not on vectors.
- Source: the energy bound on the smallest gap is textbook (Lagrange-Jacobi era
  material). Not read in any text. It is derived here from scratch.
- `notes/41-b-matched-limits.md` section 1: read. It chooses `a > P/(-E)` and says
  "the nearest gap is always below a by energy". This leaf proves that line.
- `fact_what_is_left.totum.py`: grep only. S1 is taken as a given number here, as
  `max(8 rho, 2 C / K)` there. Nothing here depends on its value, only that it is a
  fixed number, which M0 must supply before t0. Not checked: whether rho and C there are
  fixed in advance or depend on the orbit's later history. If they do, (b) is still
  true for that S1, but its use in M0 needs that check.
- `the_end_state.totum.py`: read earlier by the task. Not re-read. Matching to its
  `J` is not checked here (see "What is not here").

## Setting

G = 1 (for general G put G in P). Masses m1, m2, m3 > 0. Total energy E < 0, so
e = -E > 0. The pairs are 12, 13, 23, with gaps r12, r13, r23.

    P = m1 m2 + m1 m3 + m2 m3        (sum over pairs)
    g = min(r12, r13, r23)           the smallest gap, so it is a nearest pair's gap

The convention of note 41: the nearest pair is the pair with the smallest gap. R is
the distance of the third body from the centre of that pair. At a tie, pick any
nearest pair. The proof below uses only that the chosen pair has gap g, so it holds
for every choice.

## Statement

Take any rational a with a > P/e. For instance a = 2 P / e, or a = P/e + 1.

(a) At every time, g < a. (This holds for the whole orbit, not only the tail.)

(b) Let S1 > 0 be fixed. Suppose that from a time t0 on, R <= S1 at all times,
for the chosen nearest pair. Then for all t >= t0 the diameter of the three bodies is
less than S1 + a.

The two give an explicit set, with the floor d of the setting:

    X0 = { gaps >= d, diameter < S1 + a }   (on the level of energy E).

The orbit stays in X0 for all t >= t0. The floor `gaps >= d` is a hypothesis of the
setting (a hit ends the motion), not a result here.

The bounds are explicit in the input: a = 2 P / e, with P = m1 m2 + m1 m3 + m2 m3
and e = -E, gives diameter < S1 + 2 P / (-E).

## Proof of (a)

1. T >= 0, so U = T + e >= e. (Energy is T - U = -e.)
2. Each r_ij >= g > 0, so m_i m_j / r_ij <= m_i m_j / g. Add the three:
   U <= P / g. (Program: `the_potential_is_at_most_P_over_the_smallest_gap`.)
3. So e <= P / g. Multiply by g > 0: g e <= P.
4. a e > P by choice of a. So g e < a e. As e > 0, g < a.
   (Program: `the_smallest_gap_is_below_any_a_above_P_over_e`.)

The sharper form is g <= P/e. The strict form is only to match note 41's a.
Nothing about time was used, so (a) holds at every time.

## Proof of (b)

Fix t >= t0. Let the nearest pair be i, j, the third body k, the pair centre c
(mass-weighted, so c lies on the segment from x_i to x_j).

1. d_ij = g < a by (a).
2. |x_i - c| <= g and |x_j - c| <= g, as c is on a segment of length g.
   (Sharper: |x_i - c| = m_j g / (m_i + m_j).)
3. d_ik <= |x_i - c| + |x_k - c| <= g + R. Likewise d_jk <= g + R.
4. R <= S1 by hypothesis, so d_ik, d_jk <= S1 + g < S1 + a.
5. The diameter is max(d_ij, d_ik, d_jk). Each is < S1 + a, as S1 > 0 gives
   d_ij = g < a < S1 + a.

(Program: `the_whole_is_within_S1_plus_a`.)

Sharper: diameter <= max(g, R + g max(m_i, m_j)/(m_i + m_j)) <= S1 + a.
The strict `<` holds for the weaker form used.

## Well-posedness and corrections

- Ties. The proof uses only that the chosen pair has the smallest gap. So the
  hypothesis `R <= S1` is read for a chosen nearest pair at each time. If it is
  given only at times with a strictly nearest pair, then at a tie time t the
  positions are limits of positions at other times only when ties are isolated.
  That is not shown here. So the statement is made for the reading "some chosen
  nearest pair has R <= S1 at every t >= t0". Under that reading nothing remains.
- The task's wording "R > S1 never" is used as "R <= S1 for all t >= t0".
- No hypothesis on the angular momentum or on d was used for (a) and (b).
  Only E < 0 and masses > 0.
- Velocity bound, for X0 as a set in phase space (extra, one line): with gaps >= d,
  U <= P / d, so T = U - e <= P/d - e. So the kinetic energy in the centre frame is
  below P/d, and the speeds are bounded by sqrt(2 (P/d) / min m_i)-type bounds
  (hand join: speed of body i about the centre of mass is at most
  sqrt(2T / m_i)). Then X0 with these is compact in the centre frame (closed and
  bounded, once the closure with gaps >= d is taken).

## What is not here

- Matching `X0` to `J` of `the_end_state.totum.py`. Not re-read, so not claimed.
- That the orbit has `R <= S1` from t0 on. That is the case hypothesis of M0.
- Whether S1 is the best size. Any fixed S1 works.
