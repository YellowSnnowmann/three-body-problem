# r2-g4-ledger-K3-margin-from-diameter-bound: a diameter bound gives a margin, and back

Serves g4-ledger. Kind: reduction. Program: `r2-g4-ledger-K3-margin-from-diameter-bound.totum.py`
(runs ok; `--sorries` lists none; its five theorems rest on the givens, which are the joins below).

**Status: proved-conditional.** Both directions are shown. The task's list of tools is corrected in
section 6: the pair floor is not needed, and "E_pair - E >= j" is the conclusion, not an input.
Everything rests on H as a hypothesis and on the hand joins below.
Review fix: the earlier text called the hypothesis "every trip turns" STAY. In the_end_state STAY means a
diameter bound, so that is renamed RETURN. B also needs RETURN as a hypothesis, which the lemma statement omits.

## Joins made by reading, and sources

| Item | Status |
| --- | --- |
| `LEAF_B.md`, H and the node table (definition of u, R and M, "safe prefix") | read |
| `leaves/m0-confinement-bound.md` (g <= P/e, diameter from R) | read in full |
| `leaves/m0-pair-floor-from-spin.md` | read in full. Not used (section 6). |
| `leaves/m2-turn-margin-formula.md` (Jacobi split, formula F) | read in full. Only the split is used. Its tide bound T2 is not needed. |
| `the_end_state.totum.py` ("R is largest at a turn", STAY) | grep and 60 lines read. Quoted, not re-derived. |
| Textbook mechanics (Jacobi coordinates, Cauchy-Schwarz, Lagrange) | not read in a text. Derived below. |

Joins that no program checks:

1. **Safe prefix** is as `LEAF_B.md` says. It is not re-derived. Used only as: H gives one number D_max
   with diameter <= D_max at every time of every safe prefix, and every turn time lies in a safe prefix.
2. The Jacobi split of section 1, the radial equation at a turn, and the distance bounds on d_i, d_j.
   Hand proofs below. The program checks the arithmetic on numbers, not the vectors.
3. A **turn** is a time where, for the nearest pair at that time, the smooth function R has
   R' = 0 and R'' <= 0 (a local maximum of R for that fixed pair). The first zero of R' after an
   outward leg is of this kind. A maximum of R that sits on a switch of the nearest pair
   (a kink) is not covered. That is M2 and is left out here.
4. "R is largest on a trip at a turn" (quoted from `the_end_state.totum.py`), used in direction B.
5. Float evidence only, not proof: 200000 random draws (masses in 10^-1.5 to 10^1.5, R/r in 8 to 1000,
   random orientation of q) of an outer body with R'' = 0 gave u R / B >= 0.498. The proved
   constant is 104/441 = 0.2358, so the proof is not tight.

H itself is not proved here. Nothing here depends on how H is proved.

## Setting and notation

G = 1 (otherwise put G in every B). Masses m1, m2, m3 > 0, E < 0, e = -E, NOHIT(x, d), so every gap
is >= d > 0 on the orbit and the motion is smooth. P = m1 m2 + m1 m3 + m2 m3, as in m0.

Far body k, nearest pair {i, j} at the time, with these (as in m2-turn-margin-formula):

    M_p = m_i + m_j,  n = m_i m_j / M_p,  f = m_k M_p / M,  B_k = m_k M_p,
    alpha = m_j / M_p, beta = m_i / M_p,  q = x_j - x_i,  r = |q|,
    Y = x_k - (m_i x_i + m_j x_j)/M_p,    R = |Y|,
    d_i = |Y + alpha q|,  d_j = |Y - beta q|.

Put B_min = min over k of m_k (M - m_k) and B_max = the max. So B_min <= B_k <= B_max for every
choice of far body and of nearest pair. No pair-change assumption is made, because every estimate
below is pointwise in time and uses B_min and B_max only.

At a time, u = E_pair - E, with E_pair the two-body energy of the pair. At a turn, u is the margin
of `LEAF_B.md`.

**Safe-prefix reading of H.** For each safe prefix [0, T] of the orbit of x, the diameter on it is at
most D(T). H, as the task states it, says sup over T of D(T) = D_max < infinity. A bound that
depends on the prefix is weaker, see section 5.

## 1. Pointwise facts (hand, all times)

(F1) Jacobi split. In the centre frame the kinetic energy is (n/2)|q'|^2 + (f/2)|Y'|^2, so

    E = E_pair + (f/2)|Y'|^2 - m_k (m_i/d_i + m_j/d_j),
    u = m_k (m_i/d_i + m_j/d_j) - (f/2)|Y'|^2.                                 (U)

(F2) Distances. The pair centre c lies on the segment [x_i, x_j], so x_k - x_i = Y + alpha q with
|alpha q| <= r, and likewise for j. Hence, as long as R > r,

    R - r <= d_i, d_j <= R + r.

(F3) The nearest gap obeys r <= P/e. This is m0-confinement-bound part (a), sharp form: U >= e and
U <= P/g give g e <= P for the smallest gap g. The pair is a nearest pair, so r = g.

(F4) R <= diameter. c is on the segment [x_i, x_j], and the distance from a point to a point of a
segment is at most the larger of its distances to the ends. So R <= max(d_ik, d_jk) <= diameter.

(F5) Upper bound on u everywhere. In (U) drop the term -(f/2)|Y'|^2 <= 0 and use (F2):
u <= m_k M_p/(R - r) = B_k/(R - r), for R > r.

## 2. The radial equation at a turn (hand)

The pair is isolated from k in its own motion, so c'' = -F_k/M_p, where F_k = force on k. Then
Y'' = x_k'' - c'' = F_k (1/m_k + 1/M_p) = F_k / f, with

    F_k = -m_k [ m_i (Y + alpha q)/d_i^3 + m_j (Y - beta q)/d_j^3 ].

From R^2 = Y.Y we get R'^2 + R R'' = |Y'|^2 + Y.Y''. At a turn R' = 0, so Y' is perpendicular to Y,
h = |Y x Y'| = R|Y'|, and

    R'' = h^2/R^3 + Yhat.Y'' ,   so   f R'' = f h^2/R^3 + Yhat.F_k.

Now |Yhat.(Y + alpha q)| <= d_i, so by Cauchy-Schwarz each term of -Yhat.F_k is at most m_k m_i/d_i^2.
By (F2), -Yhat.F_k <= m_k M_p/(R - r)^2 = B_k/(R - r)^2. A turn has R'' <= 0, so

    f h^2 / R^3 <= B_k/(R - r)^2,   hence   (f/2)|Y'|^2 = f h^2/(2R^2) <= B_k R / (2 (R - r)^2).   (K)

## 3. Direction A: a diameter bound gives a margin

**Claim A.** Let S1 = 8P/e. At every turn with R >= S1, and for every choice of nearest pair and far body,

    u >= 104 B_k / (441 R) >= 104 B_min / (441 R).

If also R <= D_max, then u >= u* := 104 B_min / (441 D_max) > 0.

Proof. By (F3), r <= P/e = S1/8 <= R/8, so R >= 8r > r and (F2) applies. Three steps.

1. Potential. By (F2), d_i, d_j <= R + r <= 9R/8, so m_k(m_i/d_i + m_j/d_j) >= 8 B_k/(9R).
2. Kinetic. By (K) and R - r >= 7R/8: R/(R - r)^2 <= 64/(49 R), so (f/2)|Y'|^2 <= 32 B_k/(49 R).
3. By (U), u >= (8/9 - 32/49) B_k/R = (392 - 288)/441 B_k/R = 104 B_k/(441 R).

Then B_k >= B_min, and by (F4) R <= D_max. QED.
Program: `a_far_turn_keeps_a_fixed_part_of_B_over_R` (steps 1 to 3 on numbers) and
`a_diameter_bound_gives_the_common_margin`.

The constant 104/441 is not tight (evidence 0.498). `the_end_state` has B/(4S); this one is
B/(4.25 R) with no tide estimate and no pair-floor input.

**Per-trip constants.** The trip n turns at R_n >= S1 with R_n <= D_max. So

    u_n >= 104 B_min / (441 R_n) >= u*      (for every n).

The bound on R_n alone gives u_n; the bound is used at the turn times only. Turns with R < S1 are
inside the section S1 and are not trips of the end-state statement. Nothing is claimed for them.

## 4. Direction B: a common margin gives a diameter bound

**Claim B.** Suppose RETURN: every trip beyond S1 ends in a turn, and each turn has u_n >= u* > 0.
Then R_n <= r_n + B_max/u* <= P/e + B_max/u* at every turn. Let

    S = max( S1, R(0), P/e + B_max/u* ).

Then R <= S at all times, and diameter <= S + P/e at all times.

Proof. By (F5) at the turn n, u* <= u_n <= B_k/(R_n - r_n) if R_n > r_n, so R_n - r_n <= B_max/u*.
If R_n <= r_n the same bound is trivial. With (F3), R_n <= P/e + B_max/u*. Program:
`a_common_margin_bounds_every_turn_radius`.
On a trip beyond S1 the largest R is at a turn (join 4), so R <= P/e + B_max/u* on the trip. Off the
trips R <= S1, and at t = 0 the value R(0) covers a first leg that does not start beyond S1. So
R <= S at all times. Now for the nearest pair at time t, d_ij = g <= P/e and
d_ik, d_jk <= R + g by the triangle inequality (F2). So all three are <= S + P/e.
Program: `a_radius_bound_gives_a_diameter_bound`. QED.

Note that B needs RETURN (not STAY: in `the_end_state.totum.py` STAY is itself Lagrange stability, a diameter bound, so using it here would be circular): without "every trip turns" a final outward leg is allowed, and then u is
never evaluated on it. This is why `LEAF_B.md` says R and M together, not M alone, are equivalent
to a bounded diameter.

## 5. The two directions, and what "per safe prefix" means

On the domain E < 0, NOHIT, positive masses, RETURN (every trip beyond S1 turns; A gives it from a diameter bound by the turn-or-escape dichotomy of the end state, quoted), and no pair-change assumption:

    sup over safe prefixes of diameter < infinity   <=>   (RETURN and inf over turns beyond S1 of u_n > 0).

A gives (=>) with u* = 104 B_min/(441 D_max). B gives (<=) with diameter <= S + P/e.
The pair change question (M2) is not touched. Both directions are pointwise in time, apart from
join 3 (a turn is a smooth local maximum) and join 4.

What a per-prefix bound gives. If the diameter on [0, T_n] is at most D(T_n), where T_n is the turn
time of trip n, then u_n >= 104 B_min / (441 D(T_n)). That is a per-trip constant. It stays bounded
away from 0 exactly when sup D(T_n) < infinity, by B. So

* a bound D(T) for each prefix, with no uniform control in T, gives u_n > 0 for each n and nothing
  more. It cannot give u*. Orbits of type O, with turn radii tending to infinity, have a finite D(T)
  for each T and u_n tending to 0, and by B no u* exists for them.
* H must therefore be read as a bound uniform over all safe prefixes. A per-trip bound is not H.

This fixes the implication in `LEAF_B.md`: M1.MARGIN_COMMON follows from H (with D_max from H),
given S1 = 8P/e as a section size and joins 1 to 4. H is the one hypothesis. R is covered by B in the other
direction. The statement "H supplies R and M" holds with R = (the bound on turn radii, from B's
proof) and M = (the margin u*, from A).

## 6. Corrections to the task wording

1. The pair floor r >= s^2/(2 kappa) is **not used**. The lower bound on u needs only an upper bound
   on r (F3 gives r <= P/e), because the potential lower bound uses d_i, d_j <= R + r and the kinetic
   upper bound uses d_i, d_j >= R - r. A floor on r never enters. The floor serves S, not K3.
2. "The energy gap E_pair - E >= j at each turn" is the margin u_n itself. Used as an input it is
   circular for A. It is correct as the hypothesis of B (j = u*), and that is where it appears.
3. The condition R >= 8r at the turn is not free. It holds at turns beyond S1 = 8P/e only. For a turn
   inside the section no margin is claimed (u there can be negative, since the far body is not far).
4. "No assumption on pair changes" is met only for a turn that is a smooth local maximum of R for
   the pair. A maximum of the nearest-pair R at a switch is M2.
5. The diameter bound is on "every safe prefix", so the safe-prefix definition from `LEAF_B.md` is
   needed. A bound for only the turn radii R_n would do for A, since only R_n <= D_max is used.

## What is not shown

* H. Nothing here proves a diameter bound.
* The definition of safe prefix is not re-derived (join 1).
* Join 4 and the smooth-turn convention (join 3) are not proved in the program. Join 4 is quoted from
  `the_end_state.totum.py`.
* The vector steps (F1), (F2), section 2 are hand proofs. The program checks only arithmetic, on
  numbers.
* The float run is evidence for the constant only, not part of the proof.
