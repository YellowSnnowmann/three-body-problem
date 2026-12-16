# h4-k5-tie-nonzero-or-counterarc

Serves G6b / note 187 repair (k5). Kind: new-math, falsification-first.

Program: [h4-k5-tie-nonzero-or-counterarc.totum.py](h4-k5-tie-nonzero-or-counterarc.totum.py).

**Status: reduced.** The minimal-jet programme is carried out on every
stratum the task names, and it terminates in an obstruction on the
ordinary, `N1 = 0` and Wieferich strata (conditional on the read joins),
so note 187's order-six method is not refuted there. On `U_a` it reduces
to one open statement `(R)`; on `U_b` it reduces to the order-nine
logarithm, conditional on the lifts K4 and K5. The counterarc branch
(the tie cancels) is **not** completed: no full formal tie and no
counterexample arc is produced. Nothing here is unconditional, so the
lemma is not closed.

The task asked: at a minimal jet on each stratum compute a
coordinate-invariant obstruction (highest Laurent coefficient, two-root
minor in the merged blow-up, or monodromy of `log G`); if nonzero derive
the contradiction and the next vanishing; if all vanish, build the next
arc coefficient or a complete formal tie. Sections 1 and 2 define the tie
and the three invariants; section 3 computes the order-six invariant on
the ordinary, `N1 = 0` and Wieferich strata; section 4 is `U_a`; section 5
is `U_b`; section 6 is the counterarc branch and the two refutations; and
section 7 is the state of the note 187 repair. A formal counterexample
would refute note 187's **method**, not the physical orbit claim; no
realised rational NO-HIT sequence and no `U_c` orbit is produced.

## Joins made by reading, and sources

Nothing in this leaf is checked except the polynomial and scalar
identities in the program. The joins:

* **E (enumeration; read).** The row list of note 130 sec 1 (table of
  `r,b,k,L,J0,loss,difference`) and note 129 sec 3-4 is complete up to
  difference six. Used to assert the tie has no omitted column.
  Note 130 sec 1, note 129 sec 3-4: **read**, not re-derived. This is
  the join that makes the tie "complete".
* **J-row (row form; read).** Row 1 is `B0^j (R^2/G_s^3)`, row 2 is
  `B0^j B0(R/G_s)`, radial is `B0^(j+1)(1/R)`, `A_a = R^(2a-2)/G_s^a`,
  `B_1 = B0(R/G_s)`, order six is `D* Y3^2/R^5`. Notes 129 (3),(4),
  130 sec 2, 181 sec 2: **read**. Note 127 sums: **only quoted**, and
  nothing rests on the exponents (they drop on Sigma).
* **J-phase (read).** `A = N.g_+`, `C = N.g_-`, `J = P.g_+`,
  `D = P.g_-`, `G = A(1-u^2)+2Ju`, `F = C(1-u^2)-2Du`,
  `AD + JC = -nl/2`, `Y3 = n(1-u^2)+2lu`, `p = n(1-u^2)+2lu`,
  `m = n(1-u^2)-2lu`. Leaf r2-g6b-phase-convention-N1-N2: **read**.
* **J-count (the tie sign; read).** In the notes' rows the number `n` of
  divisions by `s p` equals the number `k` of real-time derivatives, so
  the net count `N = n-k` is even: the two signed terms **add** on Sigma.
  Read from note 129 (3),(4) displays. This is J3 of
  r3-k5-tie-single-convention-derivation; the sign rests on it.
* **J-parity (read).** Time reversal `T` (reversibility) makes the clock
  `J` T-even and O(3)-invariant, so `J_{-p}(x0) = J_p(x0)` at a
  symmetric launch and the pair is `2 J_p`. Leaf
  r3-k5-tie-reality-parity-principle: **read** (Lemma R, Theorem A,
  Corollaries B, C, D there).
* **J-pole (read).** The pole comparison: at a simple zero `z` of `G`
  the leading Laurent coefficients of `R^2/G^3` and `(a/R)(R/G)'` are
  `R(z)^2/G'(z)^3` and `-a/G'(z)`, both nonzero; at `u = +-i` the radial
  function has a cubic pole `a/4`. Leaf
  r3-k5-tie-pole-comparison-on-G-eq-F sec 1-2: **read** (its sorries S1,
  S2 are textbook Laurent and degree-count steps, taken as read here too).
* **J-merge (read).** In the merged blow-up (`nl -> 0`) the kernel is
  `c_F = -c_G` (normalised basis) of dimension 3, and the extended
  family `{f_a, g_a, 1/R^3}` has rank `2P+1`: no rank drop, so no
  resonance; only the right side `r` is open. Leaf
  r2-g6b-merged-limit-kernel Results 1-3: **read**.
* **J-log (read).** At `U_b`, the order-nine second-digit term is
  `p g D* (log G - log G(0)) H_+`, and the coefficient of `log G` does
  not vanish: the `u`-coefficient of `Y3^2 + c R^2` is `4nl != 0` for
  every `c`. Leaf r3-k9-uc-ub-order-eight-nine-rows sec 6: **read**
  (conditional there on K1-K5).

Sources, with read status:

| Source | Status |
| --- | --- |
| Note 187 sec 1-5 | read |
| Notes 129 sec 3-5, 130 sec 1-3, 181 sec 2 and 5 | read |
| Leaves r3-k5-tie-single-convention-derivation, -reality-parity-principle, -pole-comparison-on-G-eq-F, -n1-zero-order-six-audit, -wieferich-per-prime-audit, -ub-excluded-by-hypothesis-and-order-ten, -cancel-branch-next-order, -a-a-b1-leading-scalars | read |
| Leaves r2-g6b-merged-limit-kernel, r2-g6b-phase-convention-N1-N2, r2-g6b-sigma-symmetric-set-classification, r2-g6b-cplus-minus-nonzero-A-a-B1 | read |
| Leaf r3-k9-uc-ub-order-eight-nine-rows, r3-k9-uc-ub-order-ten-pole-not-in-span | read |
| Notes 74, 124, 126, 127, 128, 177, 186 | only quoted; nothing rests on them beyond the named joins |
| Murray-Dermott, Arnold-Kozlov-Neishtadt, Silverman (non-Wieferich), Herman | not read, not used |
| Wieferich finiteness, abc | open; **not used** |

## 1. The complete formal tie

Fix a launch of the apsidal family of note 187 sec 1: inner masses
unequal, `E <= -1/4`, `Y.V = 0`, fixed lower bounds `|nl| >= m_y > 0`
and `|n^2 - l^2| >= m_x > 0`, `|B_physical| <= eta p^2`. Let `K` be the
number field generated by the launch data.

A **formal tie** is a relation among the row functions, in the chart
variable `u`,

    sum_i c_i Phi_i(u) = 0,                                            (TIE)

where the `Phi_i` are all functions of the row list E up to a difference
bound `rho`, the `c_i` are in `K`, and (TIE) is imposed through its
Taylor derivatives at `u = 0`: the finite equations are `M(rho) c = 0`
with `M` the matrix of the first `rho` derivative rows. The tie is
**complete at difference `rho`** when no column of E at difference
`<= rho` is omitted. Columns that were inherited-omitted in earlier
passes and must be present:

* the radial column `kappa_p e_1(t^p)` (leaf
  r3-k5-tie-radial-scalar-frobenius-join), present with nonzero scalar
  at difference exactly 5, or absent below `5 + p/l`, per prime;
* the `A_a` columns (present at `4 + a delta_sigma`) — now known to be
  **zero mod p** for every `a >= 1` (leaf a-a-b1, refutation in sec 6);
* the `r = 2, L = p` row with loss (its initial component is `p` times a
  `p`-integral number, so it is absent below difference 7);
* the arc variations of the lower rows and the second `p`-adic digits
  (needed only on `U_b`, sec 5).

The "next required vanishing" at a minimal jet is the statement that
`M(rho) c = 0` forces `c_i = 0` on the present columns, or that one
scalar combination is constrained to vanish and the next difference must
be examined. The **alternation** the task asks for is: either a column
has a nonzero scalar at `rho` and the pole comparison contradicts
`M(rho) c = 0` (obstruction), or every present scalar vanishes and one
passes to the next arc coefficient (counterarc).

## 2. Three coordinate-invariant obstructions

The chart variable `u` is a coordinate on the arc, defined up to a
biholomorphism `u -> w = c (u - u_0) + O((u-u_0)^2)`, `c != 0`, at each
base point `u_0`. Vanishing of a single local datum must not depend on
this choice. The three invariants used are:

**(Inv-1) Highest Laurent coefficient.** If a function `f` has a pole of
order `k` at `u_0`, its expansion is `sum_{j=1}^{k} a_j (u-u_0)^{-j} +
regular`. The number `a_k` is not invariant, but **its vanishing is**: under
`u = u_0 + s/c` one has `a_k (u-u_0)^{-k} = a_k c^k s^{-k}`, so the
`s^{-k}` coefficient is `a_k c^k`, zero iff `a_k = 0`. So "the top pole
is present at `u_0`" is an intrinsic property of the arc, not of the
chart. (Program: `top_laurent_coefficient_vanishing_is_invariant`.)

**(Inv-2) Two-root minor.** If two functions have poles at two distinct
points `z_1 != z_2` of orders `k_1 != k_2`, or at colliding points with
distinct leading data, the `2 x 2` matrix of their top Laurent
coefficients at `z_1, z_2` has a determinant; its vanishing is
invariant. On the merged blow-up (`nl -> 0`) the two quadratics `G, F`
have zeros tending to a common point `z_0`, and the minor is the
quantity `rho(z_1) - rho(z_2)`, `rho(z) = z/R(z)^2`, whose nonvanishing
is the rank statement `rank M_0 = 2P+1` (J-merge).

**(Inv-3) Monodromy of `log G`.** If a term of the tie is
`g (log G - log G(0)) H(u)` with `g, H` rational, then continuing along
a small loop about a zero `u_0` of `G` changes it by
`2 pi i * mult(u_0) * g * A * H(u_0)`. This jump is chart-invariant up
to the nonzero factor `c` (the mult and `2 pi i` are absolute). So
`H(u_0) != 0` is an intrinsic obstruction at the `log` level. The
order-nine term for `U_b` is of this shape (J-log).

## 3. The order-six invariant (ordinary, `N1 = 0`, Wieferich strata)

The order-six fixed function of note 129 (4) is

    T(u) = [ A p(u)^2 + C m(u)^2 ] / R^5,
    p = n(1-u^2)+2lu,   m = n(1-u^2)-2lu.                              (T)

Put `P+ = (n+il)^2 A + (n-il)^2 C`, `P- = (n-il)^2 A + (n+il)^2 C`.
At `u = i`, `R^5 = (u-i)^5 (u+i)^5` with `(u+i)^5 = (2i)^5`, and
`p(i) = 2(n+il)`, `m(i) = 2(n-il)`, so the numerator is
`A p(i)^2 + C m(i)^2 = 4[A(n+il)^2 + C(n-il)^2] = 4 P+`. Hence

    coefficient of (u - i)^{-5} in T  =  4 P+ / (2i)^5  =  P+ / (8i), (T+)

and the same at `u = -i` with `P-` (program:
`order_five_coefficient_numerator_at_plus_i`,
`order_five_coefficient_numerator_at_minus_i`).

**Lemma ORD (order-six obstruction).** On the ordinary stratum
(`|nl| >= m_y`, `|n^2 - l^2| >= m_x`, `m = min(m_x, 2m_y)`), at least
one of `P+, P-` is nonzero: `P+^2 + P-^2 = 2[(N1 x)^2 + (N2 y)^2] >=
m^4/2 > 0`, `x = n^2-l^2`, `y = 2nl`. The pair determinant (the
two-root minor) is `8i nl (n^2-l^2)`, with
`|8i nl(n^2-l^2)|^2 = 64 n^2 l^2 (n^2-l^2)^2 >= 64 m_x^2 m_y^2 > 0`.
So the top pole is present at `u = +-i`, and its vanishing is
chart-invariant (Inv-1).

*Proof.* `P+^2 + P-^2 = 2[(N1 x)^2 + (N2 y)^2]` is a polynomial
identity (program: `pair_square_sum_is_twice_the_sum_of_squares`). By
`N1^2 + N2^2 = 1 - n^2 >= l^2` and `y^2 = 4 n^2 l^2`, the lower bound
`>= m^4/2` follows (program: `order_six_pole_pair_is_nonzero_given_x_and_N1`;
this is ub-excluded sec 2). The determinant is checked by the program
(`two_root_minor_is_8_i_n_l_x`). QED

**Contradiction.** All other columns of the complete tie at difference
six (row 1, row 2, radial, `B_1`, `C_sigma/R^3`, constants) have pole
order at most 4 at `u = +-i` (n1-zero sec 4 pole table; program:
`other_functions_have_pole_order_at_most_four`). The identity (TIE)
therefore forces the order-5 coefficient in (T+) to vanish. By Lemma ORD
it is nonzero. Contradiction. This is note 187 sec 4, restated with the
invariant. It uses the joins E, J-row, J-phase, J-pole, and (for the
last step) that the tie doubles: J-count or J-parity.

**`N1 = 0`.** With `N1 = 0`: `A = -i N2/2`, `C = i N2/2 = -A`, and
directly `P+ = 2 N2 nl`, `P- = -2 N2 nl` (program:
`n1_zero_p_plus_and_p_minus`). These are nonzero iff `nl N2 != 0`. Under
187's hypotheses `nl != 0`; and `N1 = 0` with `n^2 + l^2 <= 1` gives
`N2^2 = 1 - n^2 >= l^2 > 0`, so `N2 != 0`. So both order-5 poles are
present, and the order-six contradiction survives, **whatever the value
of the radial scalar**: the radial term is at most cubic at `+-i`
(n1-zero sec 3). The other relative-sign reading is also nonzero
(`n^2 != l^2`). This is n1-zero, rephrased as "the order-six invariant is
nonzero on the `N1 = 0` stratum".

**Wieferich.** The radial scalar `r_p = kappa_p e_1(t^p)` is a formal
Frobenius image: either present at difference exactly 5 or absent below
`5 + p/l` (J-radial / per-prime audit). Either way it does not appear in
(T): it has at most a cubic pole at `+-i`, which cannot cancel the
order-five pole. So the order-six invariant is **unchanged** on the
Wieferich stratum: `P+, P-` are fixed algebraic numbers of the arc,
containing no `M_p/p`. The contradiction is per-prime outside the finite
bad set, not "for all large primes".

## 4. The merged blow-up and `U_a`

`U_a` is `nl -> 0` (near polar alignment). Then `y = 2nl -> 0` and the
two quadratics `Gh = G/A`, `Fh = F/C` merge: `Fh = Gh + delta u`,
`delta = nl/(AC) -> 0`. The two columns `phi^a_G, phi^a_F` nearly
coincide, and the two-root minor of Lemma ORD degenerates.

At a minimal jet one asks: does the first-order matrix `M_0` lose rank?

**Lemma UA.** For every tilt with `t^2 != -1` (and `t^2 = -1` at `P=3`
by computation), the extended family `{f_a, g_a, 1/R^3}`, `f_a =
R^(2a-2)/Gh^a`, `g_a = u R^(2a-2)/Gh^(a+1)`, `a = 1..P`, is independent
mod constants, and `rank M_0 = 2P+1`. The survivor of the merged kernel
is `psi_a / delta -> -a g_a`, a function with pole order `a+1`, one
**higher** than `f_a`; it is independent of the seven columns. So there
is no rank drop and no "second-order resonance": the invariant is
nonvanishing of `g_a`, and the tie closes at first order in `delta`.

*Proof.* J-merge (r2-g6b-merged-limit-kernel Result 3): the pole table
at the two simple zeros `z_1, z_2` of `Gh` separates `g_P` (order `P+1`,
`z_1 != 0`) and then descends using `rho(z_1) != rho(z_2)`, the
two-root minor (Inv-2). QED

**What `U_a` needs.** With `M_0` full rank, all of the tie's scalars are
controlled by the right side `r(u)` (the part of the tie not in the
`2P+1` functions) through the bounded pseudo-inverse, with exactly one
power `1/|nl|` in the `c_F^a` coordinates. So `U_a` is **not** resolved
by an invariant; it reduces to the open statement `(R)`:

> **(R)** For the actual apsidal orbit, determine the
> `G`-coordinates of `r` against its `psi`-coordinates. If `r` has no
> `G`-part, then `c_+ + c_- = 0` identically (A' holds); if `r` has a
> `G`-part of order 1, A' fails through the sum coordinate, which is a
> bounded additional constraint, and the tie must be closed by the pole
> comparison of note 187 on the sum coordinates, exactly as for
> `|nl| >= m_y`.

`(R)` is not decided here. This is the honest status of `U_a`: **reduced
to `(R)`**, no counterarc and no obstruction at this jet. Note that on
`U_a` with `x = n^2 - l^2` bounded below, the order-six invariant of
sec 3 is actually still present (`P+- -> N1 x`); the degeneracy is in
the descent's rank, not in the pole. So `U_a` with `|x| >= m_x` is not a
counterexample to note 187; only the boundary `x -> 0` (i.e. `U_b`) is.

## 5. `U_b`: order six is empty, order nine is the obstruction

`U_b = { n^2 = l^2, N2 = 0 }`. Then `x = 0` and `N2 = 0`, so
`P+ = P- = 0` (program: `u_b_order_five_coefficients_vanish`): the
order-six invariant is **zero**. `U_b` is also outside note 187's
hypotheses (the bound `|x| >= m_x` fails). The task warns not to discard
it: the programme continues to the next jets, in order.

**(a) Order six.** Both order-5 poles vanish. No obstruction. This is not
a counterarc yet.

**(b) Orders seven and eight (O7, R7c; lower digits).** At difference
seven the third pass finds a row `O7 = (r=2, L=p-1, loss=0, x=0, d=0)`
with pole 5; "order seven is empty" is **false** (this is refutation (8)
of ROUND3, read from r3-k9 order-eight-nine). At `Delta = 8` no row has a
fixed nonzero scalar: the two-tide row forces `c_+ = c_-` and one linear
condition on unknowns, and all-unknowns-zero satisfies it (order-eight-nine
sec 2; program: `delta_eight_two_tide_row_forces_equal_scalars`). So
orders six to eight give no contradiction
on `U_b`.

**(c) Order nine (the monodromy invariant).** At `Delta = 9 = N(j+1)`,
the second `p`-adic digit contains the fixed term

    L_sigma(T) = g (log G_sigma - log G_sigma(0)) H_sigma,
    H_+ = (C_+ R^2 + D* Y3^2)/R^5,

with `g = G^p R^(-2p)` at the launch point, `D* = 3c alpha gamma
(alpha^2 - gamma^2)/4`. By Inv-3 the monodromy about a zero `u_0` of `G`
is `2 pi i * g * A * H_+(u_0)`. It vanishes only if `H_+` is zero, and
`H_+ != 0` because `A != 0`, `D* != 0` (alpha != gamma), and the
`u`-coefficient of `Y3^2 + c R^2` is `4nl != 0` for every `c` (J-log;
program: `log_coefficient_is_four_n_l`). On `U_b`, `A = C = N1/2 != 0`
and `nl = +-n^2 != 0`. So the monodromy is nonzero: order nine is an
obstruction on `U_b`.

**(d) Order ten (Q10) is not leading.** On `U_b`, `Q10+ = Q10- = -4 n^4 N1`,
with `|Q10| >= 2 sqrt(2) n^4` (program: `q10_on_u_b_nonzero`). But the
order-nine equation comes first: at the same `t`-degree, the order of the
`Q10` row equals `N(j+1)+1`, and the highest equation there is the
order-seven equation for `j+1`; the `O7` and `R7c` scalars must vanish
mod `p` one by one before the `Q10` equation exists. So `Q10` is
**not** shown to be a pole obstruction, and the parent `U_b` case stays
open. This is refutation (9) of ROUND3, carried through (order-eight-nine
sec 6, order-ten-pole sec 5).

**(e) What `U_b` still needs (K4, K5).** The order-nine obstruction
rests on the joins K4 (every first-digit term other than `L_sigma` has a
generating function meromorphic at the zeros of `G, F`) and K5 (the
second-digit equation lifts to characteristic zero), and on
`arc_variations_are_meromorphic`. Item K4's arc-variation part is only
outlined. So the `U_b` obstruction is **conditional**, not proved.

## 6. The counterarc branch, and the two refutations

**The counterarc branch.** The tie on Sigma is decided by J-count (or
J-parity) in favour of **doubling**: the two signed terms add, `e = m`,
so the order-six row and the fixed function survive. The cancel-branch
leaf corrects the task premise: if instead the true count is `e = m+1`
(off by one), then **all** rows, including the order-six row, cancel
together on Sigma; the order-six pole is `16 i A nl`, which is `0` on
Sigma (`nl = 0`). So a split ("rows 1, 2 cancel, order six survives") is
impossible; the branch is uniform.

> **Cancel branch:** no invariant at difference `<= 6`. The first
> survivor is at difference `>= 7`, its function is `B0` of a listed
> function (a derivative not tied to a division), and its pole is given
> by the pole ladder `B0^k f_a` having order `a + k` at `u_1` with
> leading coefficient `c_a (-alpha/R(u_1))^k a(a+1)...(a+k-1) != 0`
> (Lemma PC, cancel-branch sec 5). The survivor is **not constructed**:
> this is the open statement **S-next**.

So the programme does **not** produce a complete formal tie and does
**not** produce a counterexample arc. The alternating conclusion is:
"obstruction" on the ordinary, `N1 = 0` and Wieferich strata (conditional
on the reads and on the doubling convention); "no obstruction yet, reduced
to `(R)`" on `U_a`; "obstruction at order nine, conditional on K4/K5" on
`U_b`; "no obstruction at difference <= 6, reduced to S-next" in the
cancel branch.

**The two refutations to carry.**

1. **The `A_a` scalar is zero.** At every large selected prime, for every
   `a >= 1` and both signs, the initial frequency-`sigma p` component of
   the `r = 2` row is `p` times a `p`-integral number, hence `0` mod `p`
   (leaf a-a-b1, C1). So no `A_a`
   occurs at any difference up to six. **Consequence:** note 187 sec 4's
   sentences on `4 + a delta = 5 + delta < 6` and "the higher pole of
   `A_a`" are **stale** and must be deleted; the finite list below six is
   the radial term and `B_1^+-` only. The refutation is conditional on
   the joins J1, J2, J3 of that leaf. It does **not** refute note 187;
   it removes a column and simplifies the pole comparison (a-a-b1 sec 7).
2. **The order-ten row is not leading; order nine comes first.** See
   sec 5(d). **Consequence:** ROUND3 line 173 (order-ten row is an
   obstruction near `U_b`) must not be propagated; the honest statement
   is order-eight-nine (b). `Q10` is algebra only (the bound
   `min(t^2/2, 3t^3/2)` is not an obstruction).

**Degenerate launches stay open (not discarded).**

* `U_a` (`nl -> 0`): reduced to `(R)` (sec 4).
* `U_c` (low-spin plunge, `P0` depends on `mu` and the sense of
  rotation): the exact `U_c` test, the kick remainder and a certified
  `P0` are open (r3-k9).
* Exact spin tracking and the distance floor on the surviving bounded
  set: open.
* The near-coincident quadratics (the `t^2 = -1` corner of Result 3 and
  the `A'` case) and the `1/|nl|` descent: open.

## 7. State of the note 187 repair

The task asked to repair note 187: derive the Sigma-symmetric tie sign in
one convention; cover `N1 = 0` and Wieferich; pole comparison;
reality/parity; the two refutations' consequences. State of the repair:

* **Tie sign.** Derived in one convention (J-count: `kappa_-/kappa_+ =
  (-1)^n q`; on Sigma `q = 1`, `n = k`, so rows add), and independently
  by reality/parity (J-parity: `J_{-p}(x0) = J_p(x0)` from T-evenness
  and O(3)-invariance, so the pair is `2 J_p`). The first rests on one
  read count; the second on the joins T, K, Id (and W off the real arc).
  Neither is a program check.
* **`N1 = 0`.** Covered: both order-5 poles are `+-2 N2 nl`, nonzero
  (sec 3).
* **Wieferich.** Covered: the radial scalar is a Frobenius image,
  present or absent per prime; the order-six invariant is unchanged
  (sec 3).
* **Pole comparison.** Two-quadratic comparison on `G = F` (Sigma) is a
  complete characteristic-0 hand proof (J-pole); the transfer to `F_p`
  is read, not proved.
* **Reality/parity.** Lemma R and Theorem A (J-parity), read, not
  re-derived.
* **The two refutations' consequences.** Carried in sec 6.

**Not repaired.** Note 187 is **not** repaired: its sec 4 still lists
`A_a` (refuted) and its `U_b`/`U_a`/`U_c` cases are not closed. The
repair is blocked on: `(R)` for `U_a`; K4/K5 (and
`arc_variations_are_meromorphic`) for `U_b`; S-next for the cancel
branch; the tie joins for the sign. Nothing here is unconditional.

## 8. What is proved, reduced, and open

Proved (program, no sorry; see sec 9 for the theorems):

* Inv-1: vanishing of the top Laurent coefficient is chart-invariant.
* Lemma ORD: `P+^2 + P-^2 = 2[(N1 x)^2 + (N2 y)^2] >= m^4/2`; the
  two-root minor is `8i nl(n^2-l^2)` with modulus `>= 8 m_x m_y`.
* The order-5 coefficient of `T` is `P+/(8i)` at `u = i`, `P-/(8i)` at
  `u = -i`.
* `N1 = 0`: `P+ = 2 N2 nl`, `P- = -2 N2 nl`; and the opposite
  relative-sign reading gives `A * 8(n^2-l^2)`.
* `U_b`: `P+ = P- = 0`; `Q10+ = Q10- = -4 n^4 N1`, `|Q10| >= 2sqrt(2) n^4`.
* The `log G` coefficient: `u`-coeff of `Y3^2 + c R^2` is `4nl`.
* Cancel branch: order-six sum `8A(n^2-l^2)`, difference `16 i A nl = 0`
  on Sigma.

Reduced (smaller open statements, no full proof):

* `U_a` to `(R)` (J-merge).
* `U_b` to K4, K5, `arc_variations_are_meromorphic` (J-log).
* Cancel branch to S-next (cancel-branch sec 6).

Open (named `sorry`, all in the program):

* **S-tie** (J-count or J-parity): the net count is even / the clock is
  T-even. The whole Sigma tie rests on it.
* **S-pole:** the pole comparison transfers to `F_p` (large primes).
* **S-R:** statement `(R)` for `U_a`.
* **S-K45:** the lifts K4, K5 and `arc_variations_are_meromorphic`.
* **S-next:** the first survivor in the cancel branch.
* **S-complete:** the enumeration E is complete up to difference six.

**No stratum is closed.** The strict rule is not met: there are `sorry`
steps, read-only joins, an open reduction (S-next), and the `U_b`
obstruction rests on unproved K4/K5. `status = reduced`,
`strict_closed = false`.

## 9. Program and checks

Program: `h4-k5-tie-nonzero-or-counterarc.totum.py`. It carries the joins
E, J-row, J-phase, J-count, J-parity, J-pole, J-merge, J-log as its
docstring header, and checks only the polynomial and scalar identities
listed in sec 8, over `Q(i)` (complex numbers as `(re, im)` pairs of
exact rationals). It carries six named `sorry` (S-tie, S-pole, S-R,
S-K45, S-next, S-complete) inside the theorems that would use them.

Ran `uv run totum three_bodies/leaves/h4-k5-tie-nonzero-or-counterarc.totum.py`:
prints the report line and
`not finished (27 theorems; resting 6 on sorry, 10 on assumptions)`.
`--sorries` lists exactly S-tie, S-pole, S-R, S-K45, S-next and
S-complete (the six). I did not run the full test suite, `ruff`, or
`--sorries` on `general_theorem.totum.py`, as instructed. A float run is
evidence, not proof; no float is used here.

I wrote only this file and its program. No other file was edited.
