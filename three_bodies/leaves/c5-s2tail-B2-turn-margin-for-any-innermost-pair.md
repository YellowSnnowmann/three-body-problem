# c5-s2tail-B2-turn-margin-for-any-innermost-pair

Kind: lemma, gate-free. Serves c5-s2tail, strategy B.

**Status: proved-conditional.** Every inequality is shown (algebra, checked by chemlean). Three
joins are by hand and are written out below. The statement is true as given, with b0 defined as in
section 1. One thing in it needed care: the angular-momentum bound of the old leaf used a lower bound d
on all gaps. Section 5 removes that need.

## Sources and joins

| Source | Status |
| --- | --- |
| `r2-g3-s2-caseII-restated-trichotomy.md`, sections 1 to 3 and 8.1 | read |
| `r2-g3-s2-caseII-restated-trichotomy.chem.py` | read; its algebra is repeated here with b0 for b |
| `ROUND2.md`, `LEAF_B.md` | not needed for the proof; not re-read for this file |

No outside paper was used or looked up.

Joins that no program checks (all three are `sorry` in the `.chem.py`):

* **J2.** The Jacobi equations and R R'' = |Q'|^2 - R'^2 + Q.Q''. Hand calculus, section 3.
* **J5.** In the centre-of-mass frame, L = mr q x q' + nu Q x Q' and the kinetic energy is
  mr |q'|^2/2 + nu |Q'|^2/2. Standard. Conservation of E and L is used.
* **J8.** The innermost pair is locally constant where R > 3 b0, so R is smooth there. Section 2.

Also by reading only: that the energy E is the centre-of-mass-frame energy, with E = -W < 0. The
statement says nothing about hits or about how the orbit ends.

## 1. Statement

Masses m1, m2, m3; G = 1; centre of mass at rest; E = -W < 0. Put

    Sig = m1 m2 + m1 m3 + m2 m3,    b0 = Sig / W.

At a time t let P = {i,j} be a pair with the smallest gap and k the third body. With
q = x_j - x_i, Q = x_k - (m_i x_i + m_j x_j)/mu, R = |Q|, mu = m_i + m_j, M = mu + m_k,
nu = mu m_k/M, c_k = m_k mu = m_k (M - m_k), let E_P = mr |q'|^2/2 - m_i m_j/|q| (mr = m_i m_j/mu)
and u_P = E_P - E.

A **turn** is a time at which R > S, R' = 0 and R'' <= 0, where S >= 6 b0 and P is the innermost pair
at that time.

**Lemma.** At every turn

    (2/21) c_k / R  <=  u_P  <=  c_k / (R - b0).                              (1)

There is a constant Lam, depending only on the masses, W and |L|, with

    c_k - (c_k b0 + Lam^2/(2 nu)) / R  <=  u_P R  <=  c_k + 2 c_k b0 / R,     (2)

so u_P R -> c_k along turns with R -> infinity. No gate and no history of switches is used.

## 2. Proof

**Step 1: the innermost gap is at most b0, at all times** (`the_innermost_gap_is_below_the_energy_scale`).
K >= 0 and E = K - U = -W give U >= W, with U = sum m_a m_b / r_ab. Every gap is at least g, the
smallest. So W <= U <= Sig/g, and g <= Sig/W = b0. This is the whole replacement for the gate bound
r_ij <= b: it holds at every time, for every orbit with E = -W < 0. (A strict gain: K > 0 gives
g < b0.)

**Step 2: the third body is far from both** (`the_far_body_is_far_...`). With a_i = m_i/mu and
a_j = m_j/mu both in (0,1], x_k - x_i = Q + a_j q and x_k - x_j = Q - a_i q. So
R - b0 <= r_ik, r_jk <= R + b0. If R > 3 b0 then r_ik, r_jk > 2 b0 > b0. So no other pair has a gap
<= b0, and P is the unique pair with gap <= b0. The interaction Phi = m_k (m_i/r_ik + m_j/r_jk) then
satisfies c_k/(R + b0) <= Phi <= c_k/(R - b0) (`the_interaction_is_between_two_bounds`).

**J8 (hand).** Let t0 have R_P(t0) > 3 b0 and gap_P(t0) <= b0. The three gaps are continuous. At t0
the other two gaps exceed 2 b0 and gap_P is at most b0, so in a neighbourhood of t0 gap_P is strictly
the smallest. So P is the innermost pair near t0, R = R_P there, and R is smooth (R > 0). At a tie
between two pairs, both gaps are at most b0, so all three bodies lie within 2 b0 of each other and
R <= 2 b0. So {R > 3 b0} is open, P is constant on each of its components, and R is continuous on it.
A turn is therefore a genuine local maximum of a smooth function, with R' = 0 and R'' <= 0.

**Step 3: the energy split** (`the_energy_split_at_a_turn`). E = E_P + K - Phi, with K = nu |Q'|^2/2
(J5). So u_P = Phi - K <= Phi <= c_k/(R - b0). That is the right half of (1). It uses nothing but
K >= 0 and Step 2.

**Step 4: the lower bound (J2, by hand).** With F(x) = x/|x|^3 and G = 1, Newton gives
x_k'' = -m_i F(x_k - x_i) - m_j F(x_k - x_j). The pair's centre of mass accelerates by
m_k [m_i F(x_k - x_i) + m_j F(x_k - x_j)]/mu (the internal forces cancel). Subtracting,

    Q'' = -(1 + m_k/mu) [ ... ] = -(M/mu) [ m_i F(Q + a_j q) + m_j F(Q - a_i q) ].

Also R^2 = Q.Q gives R R' = Q.Q' and R R'' + R'^2 = |Q'|^2 + Q.Q''. At a turn R' = 0 and R'' <= 0, so

    |Q'|^2 <= -Q.Q''.

For x = Q + a_j q, |x| >= R - b0 and F(x).Q <= |x||Q|/|x|^3 = R/|x|^2 <= R/(R - b0)^2, the same for
the other term. So -Q.Q'' <= (M/mu)(m_i + m_j) R/(R - b0)^2 = M R/(R - b0)^2, and

    K <= nu M R / (2 (R - b0)^2) = c_k R / (2 (R - b0)^2)

(`the_turn_gives_a_bound_on_the_outer_kinetic_energy`). Then, with Step 2,

    u_P >= c_k/(R + b0) - c_k R / (2 (R - b0)^2).

For R >= 6 b0, with x = b0/R <= 1/6: the numerator 1 - 5x + 2x^2 falls with x, so it is at least
2/9; and (R + b0)(R - b0)^2 <= (7/6) R^3. So u_P >= (2/21) c_k/R
(`the_margin_at_a_turn_is_positive_from_six_b0`, exact). That is the left half of (1).

**Step 5: the angular form (2).** At a turn Q.Q' = 0, so by Lagrange's identity
|Q|^2 |Q'|^2 = |Q x Q'|^2, and with Lo = nu Q x Q',

    K = Lo^2 / (2 nu R^2)     (`at_a_turn_the_outer_kinetic_energy_is_angular`).

By J5, L = Lp + Lo with Lp = mr q x q', so |Lo| <= |L| + |Lp|. The old leaf bounded |Lp| by
mr b V with V a bound on the pair speed. V came from U <= Um, which needs a lower bound d on all gaps.
That is a hypothesis on the orbit and is not available here. It is not needed either:

* mr |q'|^2/2 = E_P + m_i m_j/|q| = (u_P - W) + m_i m_j/|q|, with g = |q| in (0, b0].
* Multiply by g: mr |q'|^2 g = 2 (u_P - W) g + 2 m_i m_j <= 2 u_P g + 2 m_i m_j.
* So mr |q x q'|^2 <= mr g^2 |q'|^2 <= 2 u_P g^2 + 2 m_i m_j g <= 2 u_P b0^2 + 2 m_i m_j b0.
* The program takes u_P >= 0 as a hypothesis (it is used in 2 u_P g^2 <= 2 u_P b0^2). It holds at a turn by the
  left half of (1), u_P >= (2/21) c_k/R > 0.
* By (1), at R >= 6 b0, u_P <= c_k/(5 b0), so mr |q x q'|^2 <= 2 b0 (c_k/5 + m_i m_j).

(`the_pair_angular_momentum_needs_no_lower_bound_on_the_gaps`.) Hence
|Lp|^2 = mr^2 |q x q'|^2 <= 2 mr b0 (c_k/5 + m_i m_j), and

    Lam := |L| + max over the three choices of P of sqrt( 2 mr b0 (c_k/5 + m_i m_j) )

works, for every pair that may be innermost (`the_outer_angular_momentum_is_bounded_at_a_turn`). Lam
depends only on the masses, W and |L|. With Step 2, K <= Lam^2/(2 nu R^2), and for R >= 2 b0
(`u_times_R_tends_to_c`)

    c_k - (c_k b0 + Lam^2/(2 nu))/R <= u_P R <= c_k + 2 c_k b0/R.

Both ends tend to c_k. QED (on J2, J5, J8).

## 3. What the lemma does and does not give

* The margin exists at every far turn and is read from the turn state, on every level, gated or not.
  It is at least (2/21) c_k/R. It is **not** a common margin: it tends to 0 as R grows. A common
  margin needs sup R over the turns to be finite.
* The lemma says nothing about turns with R <= 6 b0. The compact phase is not covered.
* b0 = Sig/W may be larger than the gate bound b of the old leaf, so S = 6 b0 may be larger than the
  old S. The old file notes that raising S needs the same join as in the m2 leaf (the_end_state uses only that
  S1 is large). I did not re-read that proof for the larger S here.
* Pair changes. The lemma is pointwise: it needs only the state at the turn, and by Step 1 the
  innermost pair is within b0 at every time, so a switch does not enter. This is what the strategy
  needs, and it is correct.

## 4. Consequence for the dichotomy (hand, not in the program)

The proof of Theorem T of the Case II file uses a single function R(t). With pair changes, define
R(t) = R_P(t) for the innermost pair. By J8 it is continuous on {R > 3 b0}, with jumps only where R <= 2 b0.
In Theorem T take C and M0 above 6 b0. The excursion of {R > max(C, S)} containing t1 is an interval
(alpha, beta) with R(alpha) = R(beta) = max(C, S): at alpha, R jumps nowhere, because a jump would
need R <= 2 b0 on both sides and R(alpha+) > 6 b0. So the interior maximum argument carries over, and the maximum
is a turn in the sense of section 1. The rest of the proof of Theorem T uses only (1) and the finiteness
of sup R. So, for **any** orbit with E < 0 and no final departure (liminf R < infinity, in the
sense of a body leaving for good), and no gate at all:

* either sup R < infinity, and every turn beyond S has u_P >= (2/21) c_k/sup R;
* or sup R = infinity, with infinitely many turns, u_P R -> c_k along them, and inf u_P = 0.

This is stated as a consequence and proved only by the sketch above. The hand points are: (a) that
"no final departure" in the end-state vocabulary means R(t) does not tend to infinity (join J4 of the
old file, not re-examined); (b) global existence, which is the "no hit" hypothesis.
I did not check these against `the_end_state`. Treat this section as a plan, not a theorem.

## 5. What remains open

The lemma replaces (Sw) by a pointwise fact. It does not decide the dichotomy. The open core is
unchanged: is sup R < infinity, or can an orbit of kind O (far turns, R -> infinity along them,
u_P R -> c_k) exist? The static bounds here, like those of the Case II file, are consistent with O.
Nothing here excludes it.

## 6. Checks

~~~sh
uv run chemlean three_bodies/leaves/c5-s2tail-B2-turn-margin-for-any-innermost-pair.chem.py
uv run chemlean --sorries three_bodies/leaves/c5-s2tail-B2-turn-margin-for-any-innermost-pair.chem.py
~~~

The first runs with no false claim: 14 theorems, 4 resting on a sorry. `--sorries` lists three:
`the_jacobi_equations_and_the_radial_second_derivative` (J2),
`the_jacobi_split_of_angular_momentum_and_kinetic_energy` (J5),
`where_the_far_body_is_beyond_three_b0_the_innermost_pair_is_locally_constant` (J8).
No float is used.
