# b4-p-parabolic-b5-exact-arithmetic-exclusion

Serves node P2 of `LEAF_B.md` (the exact-arithmetic exclusion at the escape threshold) and the
group p-parabolic residuals

    p-parabolic-r24  the work bound W
    p-parabolic-r25  the second-order case N2 at D = 0
    p-parabolic-r26  later crossings LATER
    p-parabolic-r27  the exceptions of Theorem D are real
    p-parabolic-r90  the first-return defect (J-E / J-PAR / H-conv / PASS / L-exp)

Kind: new-math. Status: **proved-conditional on W; NEW in that the circular case of N2 is
resolved (the magic-angle stratum is empty on rational data); reduced on the eccentric case of N2,
on LATER and on r90.** Not strictly closed: W rests on hand dynamical joins (H16 and J1, J2), and
the eccentric stratum, LATER, PASS, L-exp stay open. Program: [the exact checks]
(b4-p-parabolic-b5-exact-arithmetic-exclusion.chem.py) (36 theorems, 8 named sorries).

## What is new against the previous attempt

The previous leaf reduced N2 to the bare stratum `{d_4 = 0}` and had no arithmetic content there.
This leaf **resolves the circular case of that stratum**: when the inner pair is circular and the
data are rational, `d_4` is never zero. The proof is a Gram-determinant argument (the determinant
of the rational vectors `q, s, e` is a rational square) that forces `H^2 + 3 G^2 = 18` with `H, G`
rational, and that has no solution by a 2-adic parity obstruction (2 is inert in `Q(sqrt -3)`).
The eccentric stratum is reduced to two explicit Diophantine conditions (a Pythagorean angle and a
sum of three rational squares), which is the precise reason it is hard. The exception locus (r27) is
upgraded from one example to a full density statement, and LATER and r90 get precise obstructions.

## Joins by reading, and sources

- [p2-rational-start-diophantine](p2-rational-start-diophantine.md): **read in full.** Prop W,
  Theorem D, the grid, the F = 0 exceptions, the later-crossing reduction.
- [r2-g5-p2-first-return-defect-all-orders](r2-g5-p2-first-return-defect-all-orders.md):
  **read in full.** Proposition 1 (the exact defect identity), the telescoping (2.1), Proposition
  3 (the leg bound `O(S^-9/2)`), and the open items PASS and L-exp.
- [note 16](../notes/16-b-radial-graph.md): **read in full.** Sections 1, 2 and 8 give the exterior
  bounds and the critical-shot law; the whole file is a hand proof under review. It is H16 here.
- [b4-x-integration-p2-equality](b4-x-integration-p2-equality.md): **read in full.** FR1
  `|Phi - d_4 S^-2| <= C_5 S^-3`, the descent D4 on `D = 0`, the closed form of `d_4`, and the
  descent sign `d_4 = 9/16 = +3/64` in eps units. Used in sections 4 and 5.
- [p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md): **read in full.** H16
  (section 1) and Theorem A (the graph and the sign).
- [r2-g5-p2-ivt-criterion-for-later-preimages](r2-g5-p2-ivt-criterion-for-later-preimages.md):
  **read in full.** Theorem N (a both-signs criterion gives a real start), Lemma DR0 (slow-data
  drift over one excursion `O(S^-3/2)`). Used in sections 6 and 7.
- [c3-p2-s1-l5-beyond-all-orders-remainder](c3-p2-s1-l5-beyond-all-orders-remainder.md):
  **read in full.** The order table, Prop. S, the `a_4..a_8` cancelling point, and V-PH. Its
  section 4 shows the magic angle survives to `a_8` on the real locus.
- [r2-g5-p2-return-both-signs-witness](r2-g5-p2-return-both-signs-witness.md): **read in full.**
  Why no rational witness comes out of the both-signs route.
- `CORE-c3-p2.md`, `LEAF_B.md` (nodes P1 to P3), `B-NONH-AUDIT.md` section 8, `CONTINUE.md`:
  **read.**
- McGehee, BFM, GMPS, Herman, Pila-Wilkie, Julliard-Tosel, Press-Teukolsky, Heggie: **not read.**
  Nothing here rests on them.

Hand joins no program checks:

- **(J1)** the Jacobi form of the outer acceleration, `V' = -K g(Y) + T`;
- **(J2)** `|D^2 g| <= 12/|x|^4` for `g(x) = x/|x|^3`;
- **(POW)** the power rule of calculus, for the two integrals;
- **(TA)** Theorem A of the stable-manifold leaf: `Sigma = {Delta = 0}` is the graph `v = v*` and
  `sign(Delta) = sign(D - Phi)`;
- **(PAR-2)** the 2-adic parity lemma: `X^2 + 3 Y^2 = 18` has no rational solution (a short
  complete hand proof, section 5);
- **(TA-3SQ)** Legendre's three-square criterion, used only to say which `eps^2` are realizable by
  a rational Laplace vector (section 5);
- **(J-E), (J-PAR), (H-conv), (PASS), (L-exp)** of the first-return leaf, section 7.

## 0. Setting

Positive rational masses `m1, m2` (inner pair) and `m3`, `G = 1`, `m = m1 + m2`, `K = m + m3`,
`mu = m1 m2 / m`. Jacobi coordinates: inner `q, u` with `r = |q|`; outer `Y, V` with `R = |Y|`.
At a section `R = S`, `Y = S e`, `V = v e + b/S` with `e` a unit vector and `b ⟂ e`;
`w = |V|^2 = v^2 + |b|^2/S^2`. The section data are `d = (inner state y, direction e, spin b)`.
Write

    D := S w - 2K,   E := w/2 - K/S = D/(2S),   Phi := the critical value of D at v*.

`D` is p2's `F` and b4-x's `D`. By Theorem A, `Delta := v - v*` has `Sigma := {Delta = 0}` as the
graph `v = v*`, and `sign(Delta) = sign(D - Phi)`; on `Sigma` the outer orbit escapes parabolically.
A **rational section state** has `(Y, V) ∈ Q^6`; then `S = |Y|` and `e = Y/S` are rational when
`S ∈ Q`, and `(S, w)` are rational. The converse is not assumed: Theorem D needs only `S, w ∈ Q`,
but the `d_4` coefficient (section 5) needs `e ∈ Q`, which holds whenever `Y ∈ Q` and `S ∈ Q`.

## 1. Prop W, with the explicit constant (r24)

**Hypothesis H16** on the critical ascent (note 16 sections 2 and 8): `r <= a`, `|h| <= H`,
`R'' < 0` with `R' > 0`, and `R'^2 >= 1/R` throughout.

**Claim (Prop W).** On the critical ascent, for `S >= max(S0, 2a, 1)`,
`|D| <= C_W / S^2` with `C_W = 192 (K mu / m) a^2 (1/3 + 2H/7)`.

The proof is the previous leaf's, verbatim and unweakened: the dipole `m1 beta_1 + m2 beta_2 = 0`
cancels, the leading coefficient is `K`, the tidal remainder is `T = -(1 + m3/m) sum_i m_i (bracket)`
with each bracket `<= 96 beta_i^2 a^2 / R^4`, so `|T| <= 96 (K mu/m) a^2 / R^4`; then
`|E| = |int_S^inf V.T dt| <= int |T| (R' + H/R) dR/R' <= 96 (K mu/m) a^2 [1/(3S^3) + 2H/(7 S^{7/2})]`,
using `|V| <= R' + H/R` and `R' >= R^{-1/2}`, and `|D| = 2S|E|`.

The program checks every scalar step exactly: the cancellation, the leading coefficient `K`, the
second moment `sum_i m_i beta_i^2 = mu`, the constant `96`, the power-rule antiderivatives, and the
doubling `2*96 = 192`. The dynamical joins H16, J1, J2 and the limit `E_out -> 0` stay the named
sorry `W`. **No improvement is claimed in the constant:** the crude factor `1 + H R^{-1/2}` is
already what this method gives, and the `S^{-7/2}` (tangential) term is what carries the `H`
dependence.

## 2. Theorem D, the exact-arithmetic exclusion (r24)

Write `2K = a2/b2`, `S = n/d`, `w = p/q` in lowest terms, and `N := b2 n p - a2 d q`.

1. `D = N/(b2 d q)`, an integer numerator over an integer denominator (program `the_floor_identity`).
2. `N != 0` gives `|D| >= 1/(b2 d q)` (program `a_nonzero_numerator_gives_a_floor`).
3. If `N != 0` and `C_W b2 d q < S^2` then `|D| > C_W/S^2`, contradicting W, so `Delta != 0`
   (program `the_floor_beats_the_work_bound`).
4. For `w = u^2` with `u` rational, `D = 0` at rational speed iff `2 K S` is a rational square
   (both directions are the identity `(S u)^2 = 2 K S`; program `the_criterion_for_D_zero`).

`2 K S` a rational square is the same as every prime having even valuation in it; the 3-adic
parity that `12` is not such a square is the hand join J4 of p2 (program `twelve_is_not_a_rational_square`
checks the parity and a finite sanity search). Theorem D is verified here and unchanged; it gives
the **all-`N != 0` floor**, complementary to b4-x's FR1/D4 which is only on `D = 0`.

## 3. The exceptions are real (r27), now a full statement

The previous leaf gave one example. The full statement is:

**(E1) A full rational curve.** For every rational `S > 0` the state `w = 2K/S` is rational and gives `D = 0`
(program `every_rational_S_has_an_exception`). So the `D = 0` locus among rational `(S, w)` is
exactly the curve `{w = 2K/S}`, one rational point over every rational `S > 0`, not a sporadic
point. At such states `N = 0`
and Theorem D is silent.

**(E2) Rational speed.** The further demand that the speed `|V|` be rational (`w` a perfect square)
restricts to `2 K S` a rational square, i.e. `S = (b2/a2) t^2` for rational `t` (program
`rational_speed_exceptions_are_the_squares`). That subset is dense and unbounded in `[S0, inf)`.

**(E3) Example.** Masses `(1/2, 1/2, 1)`: `K = 2`, `2K = 4`, `S = 4`, `w = 1` give `D = 0`,
`2 K S = 16 = 4^2`, and, with `b = 0`, the radial speed `1` is exactly the critical (parabolic)
speed `sqrt(2K/S) = 1` at `S = 4`. All data rational (program `the_explicit_exception_start`).

So the exceptions are a genuine locus of the problem and, over the rationals, a rich one. What
actually excludes them at `D = 0` is the `S^-2` coefficient, which is section 4.

## 4. N2: the `S^-2` coefficient (r25)

At `D = 0`, `Delta = -Phi`, so `x ∈ Sigma` iff `Phi(x', S) = 0`. With `Phi = d_4 S^-2 + d_6 S^-3 + ...`
(b4-x), the first condition is `d_4 != 0`. For a circular inner pair the phase mean is
`<3(q.e)^2 - q^2> = (|q|^2/2)(1 - 3 (s.e)^2/|s|^2)`, so

    d_4 = (K mu a^2/(2m)) (1 - 3 (s.e)^2/(m a)),      |s|^2 = m a   (circular),

where `s = q × u`. Thus on circular data `d_4 = 0` **iff** `(s.e)^2 = m a/3 = |s|^2/3`. This is the
magic-angle equation.

**(NEW) Theorem C — the circular magic angle has no rational solution.** Let the inner pair be
circular with rational data: `q, u ∈ Q^3`, `q.u = 0`, `|u|^2 = kappa/|q|` with `kappa = m`, and
`s = q × u`. Let `e ∈ Q^3` be a unit vector (the outer direction at a rational section state with
rational radius). Then `d_4 != 0`. Equivalently, `(s.e)^2 = |s|^2/3` has no solution with `q, u, e`
rational.

*Proof.* For a circular orbit `q.s = 0`, `|s|^2 = kappa |q|`, so `|q| = |s|^2/kappa`. Suppose
`(s.e)^2 = |s|^2/3`. Since `s, e ∈ Q^3`, `g := |s.e|` is rational, and `|s|^2 = 3 g^2`. Also
`|q|^2 = |s|^4/kappa^2 = 9 g^4/kappa^2`. Let `G` be the Gram matrix of the rational vectors `q, s, e`:

    G = [[ |q|^2, 0, q.e ], [ 0, |s|^2, s.e ], [ q.e, s.e, 1 ]].

Then `det G = |q|^2(|s|^2 - (s.e)^2) - |s|^2 (q.e)^2 = (9 g^4/kappa^2)(2 g^2) - 3 g^2 (q.e)^2
= 18 g^6/kappa^2 - 3 g^2 (q.e)^2` (program `the_gram_determinant_of_q_s_e`,
`the_gram_determinant_is_18_g6_over_kappa2`). But `G = B B^T` for the rational 3x3 matrix `B` with
rows `q, s, e`, so `det G = (det B)^2` is a rational square `h^2`. Hence
`18 g^6/kappa^2 - 3 g^2 (q.e)^2 = h^2`. Put `H = kappa h/g^3` and `G_0 = kappa (q.e)/g^2`, both
rational. Then `H^2 + 3 G_0^2 = (kappa^2/g^6)(h^2 + 3 g^2 (q.e)^2) = (kappa^2/g^6)(18 g^6/kappa^2) = 18`
(program `the_gram_determinant_forces_18_equals_H2_plus_3G2`). So `H^2 + 3 G_0^2 = 18` with `H, G_0 ∈ Q`.

**(PAR-2)** This has no rational solution. Write `H = a/c`, `G_0 = b/c` with integers `a, b, c`
and, after dividing out common powers of 2, not both `a, b` even; then `a^2 + 3 b^2 = 18 c^2`. The
2-adic valuation of `a^2 + 3 b^2` is even: if exactly one of `a, b` is even it is `0` (the value is
`1` or `3` mod `4`), and if both are odd it is `2` (the value is `4` mod `8`). The valuation of
`18 c^2` is `1 + 2 v_2(c)`, which is odd. Contradiction. (The program checks the mod-`4` and mod-`8`
facts and a finite search; the parity argument for all integers is the hand join PAR-2.)
Therefore no rational circular data have `d_4 = 0`. QED.

**Consequence.** For a rational section state with rational `Y` and a circular inner pair, `d_4 != 0`,
so b4-x's D4 excludes it at `D = 0` whenever `S > C_5/|d_4|`, with the sign `sign(Delta) = -sign(d_4)`
(conditionally on b4-x's `NF_1`). The circular 1:3 binary of the previous leaf is exactly this case.

**The eccentric stratum is genuinely nonempty over the reals, and its rational points are a precise
Diophantine question.** For a general inner ellipse (eccentricity `eps = |A|`, Laplace vector `A`,
direction `e`), b4-x gives

    d_4 = (K mu a^2/(2m)) [ 1 - 6 eps^2 - 3 (s.e)^2/(m a) + 15 (A.e)^2 ].

With the outer direction in the orbit plane (`s.e = 0`, `A.e = eps cos phi`), `d_4 = 0` iff
`cos^2 phi = (6 eps^2 - 1)/(15 eps^2)` (program `the_eccentric_in_plane_magic_angle`). This real
stratum is nonempty: `eps^2 = 1/3` gives `cos^2 phi = 1/5` (program
`the_eccentric_stratum_is_nonempty_over_the_reals`). For **rational** data the two further conditions
are

- a rational `e` in the plane needs a Pythagorean `(cos phi, sin phi)`: `cos^2 phi = c^2` with
  `1 - c^2` a rational square;
- a rational Laplace vector with `|A|^2 = eps^2` needs `eps^2` to be a sum of three rational squares
  (Legendre: not of the form `4^k (8m+7)`).

The first condition is necessary because a rational `e` has rational coordinates `(cos phi, sin phi)`
in a rational orthonormal frame of the orbit plane, and clearing denominators in
`cos^2 phi + sin^2 phi = 1` turns them into an integer Pythagorean triple. The second is necessary
because `A ∈ Q^3` writes `eps^2 = A_1^2 + A_2^2 + A_3^2` directly; by Legendre a positive rational
is such a sum exactly when, after clearing its denominator by a square, the integer is not of the
form `4^k (8m+7)`.

For example `eps^2 = 169/639` (angle `cos phi = 5/13`) has `169 * 639 = 8*13498 + 7`, so it is **not**
a sum of three rational squares: that value fails a necessary condition, hence is not realizable
(program `the_eccentric_rational_conditions`). These two conditions are necessary for the eccentric
stratum and are where its difficulty lies; I did not settle their joint satisfiability (nor the
further realizability of `(q, u)` at such `eps`, which needs the focus offset `eps a` to admit a
rational point). It is the precise open core, and it is where c3-p2-s1-l5's order table (`a_8`,
`a_9`, V-PH) is what decides next. So N2 is **reduced for the eccentric case, resolved (empty) for
the circular case**, and named the sorry `the_second_order_case_at_D_zero`.

## 5. LATER: crossings after the first (r26)

Let `x_0` be a rational start whose `k`-th outward crossing (`k >= 2`) has data `x_k` at radius `S'`.
If H16 holds on that ascent then W holds there and `|D(x_k)| <= C_W/S'^2`. But `x_k` is the image of
`x_0` under the flow: not rational, not known algebraic, and with no known height. The floor
`1/(b2 d q)` needs the denominator of `D(x_k)`, so Theorem D cannot run there. This is reduced to
two statements, neither shown:

- **L1 (analytic).** Some rational start has `Delta = 0` at a later outward crossing. Equivalently
  the pull-back of `W^s_loc` by the return map meets the family.
- **L2 (arithmetic).** An effective upper bound for the height of `D(x_k)` in terms of `k` and `x_0`.

**Precise obstruction (new, made sharp here).** L1's nonemptiness is decided only by the
intermediate-value/both-signs route of the IVT leaf (Theorem N: an open `NICE` plus a `SIGN`
condition on the compact arrival set `Lambda` gives a real start with `Delta(x) < 0` and
`P(x) ∈ Sigma`). That route returns a **real** start selected by an intermediate value; it yields
no rational start, and the leaf `r2-g5-p2-return-both-signs-witness` produces no rational witness and
no validated enclosure (it marks the existence question open, not refuted). So L1's positive direction
is a fresh instance of the existence question (Q1), not a consequence of it. On the arithmetic side, note 132 (quoted as p2 reports it)
shows a later crossing is far from every small-height algebraic tuple, so there is no small-height
exact record there either: **L2 has no rational handle at all, and L1 has only a real handle.** So
LATER is strictly harder than `Z_sec`: even `Z_sec`'s full resolution would not reach it. This is the
named sorry `a_later_crossing_can_satisfy_D_zero`.

## 6. The first-return defect (r90)

Notation of the first-return leaf: `F(x) = v^2 + h^2/S^2 - 2K/S` at a section state, `F*(d)` its
value at the critical speed of the data `d`, and `J(d)` the inner energy at infinity along the
critical shot.

**Proposition 1 (conditional on J-E).** With `x = (d, v*(d) - eps)` a turn, `E` its first inward
crossing and `P` its next outward crossing with data `d2`,

    c [(F(P) - F*(d2)) - (F(x) - F*(d))] = J(d) - J(d2),
    sign Delta(P) = sign( (J(d) - J(d2))/c - 2 v* eps + eps^2 ).

*Proof.* J-E gives `Etot = A (I - W2 + c F)` the same at `x` and `P`; along the critical shot of `d`
it is `J(d) A` at infinity and `A(I(x) - W2(x) + c F*(d))` at its start, and similarly at `P`; the two
expressions of `Etot/A` subtracted and regrouped give the identity (program
`the_exact_energy_identity_regroups_to_the_defect`). QED.

**Proposition 2 (telescoping, exact).** Splitting `J(d) - J(d2)` through `E`, with `Ibar = I - g` and
`Ray(d)` the dressed change over the outgoing ray,

    c Theta_eps = [Ibar(x) - Ibar(E)] + [Ibar(E) - Ibar(P)] + Ray(d) - Ray(d2).

The program checks the telescoping (`the_defect_telescopes_through_the_passage`).

**Proposition 3 (conditional on the m1 leaf, J-PAR).** The leg and ray brackets are `O(S^-9/2)`, so
`c Theta_eps = -[Ibar(P) - Ibar(E)] + O(S^-9/2)`.

**The passage term is a definition, not a consequence of the identity.** Proposition 1 is a
conservation law between the endpoints `x` and `P`; it never mentions the passage `E -> P`. The
bracket `Ibar(E) - Ibar(P)` is introduced when we split through `E`, lies in `R < S` through the
periapse `R_min ~ h^2/(2K)`, where the tidal expansion in `a/R` is not small and H16 does not apply.

**Precise obstruction (new).** The IVT leaf's Lemma DR0 bounds the slow-data **drift** over one
excursion by `O(S^{-3/2})`, while the passage **kick** `Ibar(E) - Ibar(P)` is of order one in `S`
(the tidal work at a periapse with `R_min` comparable to `a` is `O(1)` in the units of `I`). So the
passage term is not small in the same parameter as everything else in this leaf, and no expansion in
`1/S` can show it vanishes: "Theta vanishes to all orders in `1/S`" is equivalent to an exact
statement about the meeting of `W^u` and `W^s` of parabolic infinity, which the repo reaches only
through the `NICE + SIGN` residue of the IVT leaf. The two named open items are **PASS** (the sign
structure of `mu(theta) = (J(d) - J(d2(gamma(theta))))/c` on the inbound phase circle) and **L-exp**
(the leg defect `O(exp(-c S^{3/2}))`, for which the repo has no analytic-strip control). So r90 is
**reduced**: the exact identity is proved conditional on J-E, the leg part is `O(S^-9/2)` conditional
on the m1 leaf, and PASS and L-exp stay open.

## 7. Status, sorries, checks

| residual | claim | status |
| --- | --- | --- |
| r24 | Prop W with explicit `C_W`; Theorem D exact exclusion | W proved-conditional (H16, J1, J2, POW, limit); Theorem D exact |
| r27 | exceptions fill the rational curve `w = 2K/S`; example at the critical speed | **proved** (exact) |
| r25 | circular magic-angle stratum empty on rational data; eccentric stratum reduced to two Diophantine conditions | **NEW: circular case proved** (Gram determinant + PAR-2); eccentric **reduced** |
| r26 | later crossings keep W but lose the height | **reduced** to L1 (real handle only) and L2 (no handle) |
| r90 | exact defect identity; passage term is a definition, order-one in `S` | **reduced** (identity conditional on J-E) |

`uv run chemlean three_bodies/leaves/b4-p-parabolic-b5-exact-arithmetic-exclusion.chem.py`:
**36 theorems; resting 8 on sorry, 6 on assumptions; not finished.** `--sorries` lists exactly:

1. `work_bound_on_the_critical_ascent` (W: H16, J1, J2, the limit);
2. `the_second_order_case_at_D_zero` (N2: the eccentric `d_4 = 0` stratum; the circular case is checked empty);
3. `a_later_crossing_can_satisfy_D_zero` (LATER: L1 analytic, L2 arithmetic);
4. `the_total_energy_has_the_form_A_times_I_minus_W_plus_c_F` (J-E);
5. `the_outgoing_critical_ray_defect_is_small` (J-PAR / J-LEG / J-AV of the m1 leaf);
6. `the_return_state_converges_to_the_inbound_parabolic_family` (H-conv);
7. `the_passage_defect_as_a_function_of_the_inbound_phase` (PASS);
8. `the_leg_defect_beyond_all_orders` (L-exp).

Checked without sorry: the dipole cancellation, the leading coefficient `K`, the second moment `mu`,
the constants `96`, `192`, `C_W`, the power-rule antiderivatives, the floor and threshold, the
criterion `(S u)^2 = 2 K S`, `12` not a rational square, the density of the exception locus, the
circular `d_4` closed form and magic-angle equation, the Gram determinant `18 g^6/kappa^2 - 3 g^2 (q.e)^2`
and the reduction to `H^2 + 3 G^2 = 18`, the mod-`4` and mod-`8` parity facts, the eccentric in-plane
magic-angle equation and its real nonemptiness, `169/639` not a sum of three rational squares, and the
regrouping and telescoping of the defect. No float is used.

Strict closure: **no.** W rests on hand dynamical joins (H16 and J1, J2), the eccentric stratum of N2,
LATER, PASS and L-exp stay open, and no second agent has checked this leaf. The 2-adic parity lemma
PAR-2 is a complete hand proof but is a join (no program checks it for all integers).

## 8. Interfaces and what is left

- **To b4-x-integration-p2-equality.** That leaf proves FR1 and D4 (the `D = 0` descent, linear
  threshold); this leaf supplies the circular case where `d_4 != 0` is now unconditional, so D4 applies
  there without the `NF_1` caveat *for the value of `d_4`* (the threshold still needs b4-x's `C_5`).
- **To the IVT leaf and the both-signs witness.** LATER and PASS both reduce to the `NICE + SIGN`
  residue there; this leaf's contribution is the precise statement that no rational witness can come
  from either route.
- **To c3-p2-s1-l5.** Its order table (`a_8`, the `a_4..a_8` cancelling point, V-PH) is what the
  eccentric stratum of N2 needs next.
- **Most useful next steps.** (1) Settle the eccentric stratum: exhibit or exclude rational
  `(q, u, e)` with a Pythagorean `cos^2 phi = (6 eps^2 - 1)/(15 eps^2)` and `eps^2` a sum of three
  rational squares. (2) Turn the circular theorem into a threshold: write note 16's `a, H` for a
  concrete family so `C_W` and b4-x's `C_5` become numbers. (3) A height bound for later crossings
  (L2), the only route Theorem D has past the first crossing.

Not run, by the task: ruff, pytest, `general_theorem.chem.py --sorries`. This leaf changes no existing
program.
