# b4-r-return-equal-mass-transfer: the equal-inner-mass transfer to note 178

**Status: proved-conditional.** Serves node R of [LEAF_B.md](../../LEAF_B.md) (residual r6,
note-179 FL-eq). Files: this note and `b4-r-return-equal-mass-transfer.chem.py`.
`uv run chemlean` on the program: 25 theorems, resting 7 on `sorry` (six named gaps; the main
theorem rests on three of them). Float runs: none. Every number in the program is exact.

This leaf does three jobs.

1. It states the first-leg interface **FL-eq** for **equal** inner masses, and the transfer
   **Theorem T**, with every constant and hypothesis explicit.
2. It audits the unread source chain behind FL-eq, rather than accepting note 179's final sentence.
   The chain is note 179 sections 3-4, note 128 section 1, note 131 section 1, note 132 section 1,
   note 122 and note 123 section 4.
3. It proves the descent from rational to bounded-degree algebraic input (sub-lemma A), which the
   sibling leaf left as a hand join.

The conclusion of the transfer is an arithmetic non-incidence theorem on the record at every
integer radius of a zero-speed departure: **RETURN or global boundedness is not proved here, and
neither is the arithmetic obstruction turned into an exclusion of the leg.** Theorem T is only the
necessary condition that note 178 states. Nothing in this leaf supplies a near-algebraic record, so
it does not close R or M0. It carries r6 to a smaller, named frontier (section 10).

## 1. Joins by reading, and sources

Joins that no program checks:

* **J1.** Note 127 formula (1) at a point with xi != 0 (the residue source of note 179 sections 3-4),
  plus the reduction at **every** degree-one prime outside a finite set. Note 124 gives only
  "infinitely many". Sibling leaf `r2-g6-r-note179-sec1-2-two-residues`, its J4 and J6.
* **J2.** The excess-one terms at the constant point vanish for every direction: a single shifted
  tide l = p-1, the outer bracket of two static tides, and Z_2 with a tide are all excluded by the
  note 177 section 3 parity and bookkeeping argument. Read.
* **J3.** Hasse, Frobenius on torsion, Chebotarev. Statements read (Sutherland 18.783 thm 8.3,
  18.786 cor 22.2, 18.785 thm 28.9), proofs unread.
* **J4.** Note 179 sections 3-4 (the constant point, equations (3) and (4), the separation of the
  powers). Audited proved-conditional in the sibling `r2-g6-r-note179-sec3-4-constant-point-powers`
  (its J1-J5). I checked its claims against the note; I did not re-derive its proofs.
* **J5.** The constant point is radial (d0 = 0 at zero). Note 179 section 2 and note 128. Audited in
  the sibling `r2-g6-r-note179-sec1-2-two-residues`.
* **J6.** SP: spin slack and margins on a one-sided infinite leg. Note 132 section 1. Read; the
  compactness argument was not re-derived.
* **J7.** G131: a strict clock gap bounds the turn radius. Note 131 section 1. Read; it rests on the
  safety result of note 122 sections 3-4.

Sources and status (all in this worktree):

| Source | Status |
| --- | --- |
| note 179, all sections | read line by line |
| note 178, all | read |
| note 177, all | read |
| note 128, all | read |
| note 125, all | read (sections 4-5 closely for sub-lemma A) |
| note 123, all | read (section 4 closely) |
| note 122, all | read |
| note 131, all | read |
| note 132, all | read |
| notes 41, 126, 124, 127 | read only where quoted here; not audited in this pass |
| Sutherland 18.783 / 18.786 / 18.785 | statements read, proofs unread (J3) |
| `r2-hypotheses-at-later-crossings` | read |
| `r2-g6-r-note179-sec1-2-two-residues` | read |
| `r2-g6-r-note179-sec3-4-constant-point-powers` | read |
| `r2-g6-r-note179-sec5-descent-and-transfer-to-178` | read |

## 2. The two statements, exact

### 2.1 FL-eq (the first-leg interface for equal inner masses)

Fix positive rationals `m1 = m2 = mu` and `c`. Write `m = 2 mu`, `K = m + c`, `f = m c / K`,
`n = mu` (the reduced mass of the inner pair). Use the normalized units of note 122 section 3
(`lambda = 1`, energy `-n/2`). Fix `B > 0`, an integer `D' >= 1`, `eta > 0`, a comparison floor,
and a spin slack.

An **admissible state at normalized radius R** is a point `(q,u,e,z)` with:

* all coordinates in one real number field of degree at most `D'`, with all conjugates and one
  clearing denominator at most `R^B`;
* `e.e = 1`, `r = |q|` at least the comparison floor, spin slack `n |q ^ u| >= sqrt(2 n^2 m d) + eta`
  for the smaller rational comparison floor `d`;
* the velocity box `sqrt K <= w = e.z <= sqrt(3K)` and `|e ^ z|^2 <= K/8`;
* the eccentricity floor `(r - A)^2 + D^2 >= eta`, `A = r(u.u + 1)/2`, `D = q.u`;
* the exact normalized energy identity `n(A - m) + r s^2 (f z.z/2 - c sum m_i v_i) = 0`, with
  `s = R^(-1/2)` and `v_i = (1 + 2 s^2 b_i e.q + s^4 b_i^2 r^2)^(-1/2)`, `b_1 = m_2/m`,
  `b_2 = -m_1/m`.

**FL-eq.** There are an order `p` and a threshold `R0` such that every admissible state at
normalized radius `R >= R0` has `|F_<(p+1)| > 2 error_p`, the clock inequality of note 125 section 1
and note 131 section 2, with `error_p` the bound (4) of note 122. Here `F = sum s^j J_j` is the
formal clock of note 122 and `F_<k` its truncation below `k`. The same `p` and `R0` work for every
state of the family. Neither is effective.

### 2.2 Theorem T (the transfer to note 178)

Assume FL-eq, SP (section 4) and G131 (section 5). Let the start be exact with:

* `E < 0` algebraic (in a real multiquadratic field of degree at most 8), `L` rational in the plane
  and a rational vector in space;
* positive rational masses whose limiting inner pair has **equal** mass;
* NOHIT: no two bodies ever come within the hit size `d` (a positive floor for all time);
* a zero-speed departure: `R' > 0` for all later time, `R -> infinity`, `R' -> 0`, and `e_inf > 0`.

Then for all `H > 0` and `D >= 1` there are `C > 1` and `R0` such that at **every** integer radius
`R >= R0` the record `X(R)` of note 178 (six components; four in the plane) has maximum-norm
distance **greater** than `R^(-C)` from every real algebraic tuple of entry degrees at most `D` and
heights at most `R^H`. The same holds for real algebraic `R` of degree at most `D` and height at
most `R^H`. The constant `C` depends on `(e_inf, H, D, masses, E, L, d)` and not on `R`. It is
`C > p + 4` in space and `C > p + 3` in the plane.

## 3. FL-eq: the analytic layer, equal masses, any direction

This section audits notes 179 sections 2-4 and the notes they use. It is the source chain behind
J4. The sibling sec3-4 leaf reached the same verdict; I re-checked the claims against the note.

### 3.1 The constant point and equation (3)

At the radial point the velocity is `W X e`, `W^2 = 2K`. In equation (1) of note 179 the rows
`j = 1, 2` separate the two signs, because `[X^2]_j` is nonzero. Writing `xi` for the constant
`xi_sigma = a_sigma . e` and `c_sigma = h_sigma (3K xi^2 - m S(xi))`, rows 1 and 2 express
`5 W^3 c_+` and `5 W^3 c_-`; for `p != 5` and `W` a unit this forces `c_sigma = 0`, hence

    m S(xi) = 3K xi^2.                                                   (3)

Because `h_sigma` is a unit, (3) holds at every sufficiently large degree-one prime. It excludes
`xi = 0` (`S(0) = 1/2`) and `xi^2 = 1` (`F(1) = binom(2d,d) = 1`, `F'(1) = -F(1)/4`, so
`S(+-1) = 3/4`; then `m = 4K`, impossible since `4K - m = 3m + 4c > 0`). Both exclusions are
checked in the program (`S_at_plus_minus_one_cannot_meet_the_radial_equation`,
`four_K_minus_m_is_a_positive_constant`, `three_K_minus_w_squared_is_at_least_K_over_two`).
So note 179 section 1 applies to each sign with `xi^2 != 0, 1`.

### 3.2 The expansion (4)

Write `B_sigma = a_sigma . d0`, `rho = d0 . d0`, `x = R^(-1/2)`. The outer motion is parabolic up
to `O(s^2)`, and the radial rate is `x sqrt(W^2 - rho x^2)`, so `W`, not `w`, enters every formula.
To first degree in `(B, rho)`,

    a_sigma . Y/R = xi + 2B(1 - x)/W - 2 xi rho (1 - x)^2 / W^2,
    a_sigma . V   = W xi x + B(2x - x^2) - xi rho (2x - 2x^2 + x^3/2)/W.

These use only `B = a.d` and `rho = d.d`, so they hold for **any** direction of `d` and for complex
entries (power series in `cos theta` and `sin theta / sqrt(rho)`). Then `Q_sigma` is a polynomial in
`x` with powers two through four; its `x^3` and `x^4` coefficients are

    x^3:  B (2 m S'(xi)/W - 3 W xi) + rho (-4 m xi S'(xi)/W^2 + 6 xi^2),
    x^4:  rho (2 m xi S'(xi)/W^2 - 3 xi^2/2).                           (4)

The `x^2` coefficient may vary freely. The sibling sec3-4 leaf proved the ODE identity
`a.Y/R` solves; the program checks the two scalar first-order statements (i) `u'' + K x^6 u = 0`
and (ii) the matching initial data, and the exact Laurent identity for (4).

### 3.3 Separation of the powers, all degrees

The six germs `X(sigma T)^k`, `sigma = +-1`, `k = 2, 3, 4`, are independent modulo constants.
The program checks the determinant for rows `j = 1..6`,

    276406566912000 = 2^18 3^7 5^3 7 19 29,

nonzero modulo every prime `p > 29`. So the six germs are independent for the finite rows used,
with no appeal to the singularity argument (which is also correct: the leading power at a branch
point cannot be cancelled by the regular other branch). The rows used by note 179 need only
`p > 29` and "p large for `j <= 6`". After dividing row `j` by `(W/2)^j i^(-j)` the entries are
integers `(-1)^j prod_(l<j)(k + 3l)`, independent of the prime.

Induction on the degree. Let `nu` be the least order among `B_+`, `B_-`, `rho`.

* Degrees `k < nu`: only `x^2` terms, vanishing separately for the two signs by rows 1, 2; the
  `t`-dependence of `X, W, xi` multiplies these zeros.
* Degree `nu`: the `x^3` and `x^4` coefficients vanish separately. If `rho_nu != 0` the `x^4` line
  gives `S'(xi) = 3K xi/(2m)`; if `rho_nu = 0` and some `B_(sigma,nu) != 0` the `x^3` line gives
  `S'(xi) = 3K xi/m`. Either contradicts (3) with section 1 (J1). Hence `rho, B_+, B_-` are `O(s)`.
* Degree `b`: the log term (2) adds `-A W/(4 sigma i)` to the `x^3` coefficient only. The `x^4`
  line still forces `rho_b = 0`. The `x^3` line reads
  `B_(sigma,b)(2 m S'/W - 3 W xi) = A W/(4 sigma i)`; its right side is nonzero (`A = m`, `W`,
  `sigma`, `i` units), so `B_(sigma,b) != 0` and `S'` is a fixed forbidden element of `k`. The arc
  is excluded.

The equal-mass degeneracy is used in the parity count: at order `2p+3` the odd total multipole
degree requires an odd tide (moment zero, for **every** direction), and the excess-one half has
exactly two classes `(d0 = 1, O = 0)` and `(d0 = 0, O = 1)`, the two cases of note 177 section 3
(J2). The program checks that the odd moments `M_l` vanish for equal masses and that the even
moments are `m 2^-l` (`odd_moments_vanish_for_equal_masses`, `M_p_minus_2_is_odd_hence_zero`,
`moment_at_p_minus_one_is_m`); the general odd-moment factor `m1 - m2` is the identity
`even_moment_generic_mass_factor`. **No term of sections 3 or 4 is divided by `m1 - m2`.**

### 3.4 The two cases at the constant point, and any direction

At `t = 0` there are three mutually exclusive cases.

* `rho != 0` (`2K - w^2 != 0`): the constant point satisfies the conditions of note 128 section 1
  (`h_+ h_- != 0`, `det Gram != 0`, `w(K + w^2)(3K - w^2)(2K - w^2) != 0`). Note 128 covers **all**
  mass ratios, so equal masses are allowed; its section 1 counts `Delta_b = 0` as no obstruction.
  The program checks `h_+ h_- = ((r-A)^2 + D^2)/4 >= eta/4` and `3K - w^2 >= K/2`
  (`h_plus_h_minus_is_a_quarter_of_the_eccentricity_square`,
  `three_K_minus_w_squared_is_at_least_K_over_two`).
* `rho = 0` with `d0 != 0` isotropic (only in space): note 179 section 2's central solution
  `R = X^(-2)`, `Y = R e + (2/W)(R - sqrt R) d0`, `V = W X e + (2X - X^2) d0` is exact, and
  `span(a_+, a_-)` is the inner plane, so at least one `B_sigma != 0`. The nonconstant arguments are
  handled by the loop-lifting of note 128 section 4 (read). Audited in the sibling sec1-2 leaf.
* `rho = 0` with `d0 = 0` (radial): this is section 3.3.

So FL-eq covers every direction and both dimensions. The outer plane is spanned by `e` and `d0`;
`a_sigma` may leave it, but only its two components in that plane enter `a_sigma.Y` and
`a_sigma.V`. There is no direction restriction.

### 3.5 Verdict on FL-eq

Given J1-J5, FL-eq holds for equal inner masses, in the plane and in space, for any direction. The
proof is a hand argument in notes 179, 128, 125, 126 and 177. The program reduces FL-eq to a single
named `sorry` (`first_leg_interface_for_equal_inner_masses`), resting on J1-J5.

## 4. SP: spin slack on a one-sided infinite leg

Claim. On a zero-speed departure (`R' > 0` eventually, `R -> infinity`, `R' -> 0`) with NOHIT, the
inner spin `|q ^ u|` stays bounded away from zero for all sufficiently large `R`, the comparison
floor and margins (1) of note 125 hold, and a smaller fixed rational comparison floor works.

Proof (note 132 section 1, read, J6). Suppose not: take a sequence of crossings with `R -> infinity`
and spin `-> 0`; take limits of the compact inner data. On each bounded time window the tidal
acceleration tends uniformly to zero because all velocities are bounded and the outer position
starts arbitrarily far away. The limiting Kepler solution respects the floor and stays bounded for
all future time by continuous dependence (note 108). Zero spin forces `d^2/dt^2 |q| = -m/|q|^2` to
be bounded above by a negative constant, contradicting the floor. So the spin has positive slack.
The outer angular momentum `|Y x V|` is bounded (note 41 section 1), and the normalized `A` tends to
`m` by the energy relation. A smaller fixed rational floor has strict slack because `lambda = -2E/n`
is fixed and positive. The one-sided leg needs no time reversal: the forward windows exist.

This is a hand argument of note 132, resting on the tail estimates of note 41. It is the named
`sorry` `spin_slack_and_margins_persist_on_a_one_sided_infinite_leg`.

## 5. G131: the clock certificate and its note-122 safety input

Claim. On the ascent through the turn or fast-escape test, with a strictly positive gap
`g = max(low, -high) - error`, we have `g <= |J_p| <= 6K/R`, hence `R <= M = 6K/g`. Time on the
ascent is at most `4 s0 M^2 / sqrt K`, and a descent from a turn re-enters within `2 M^(3/2)/sqrt K`.

Proof (note 131 section 1, read, J7). On the ascent `r <= 4m`, `r u^2 <= 2m`, `z^2 <= 5K`, `d <= 4m`,
so the scaled outer kinetic-minus-K has magnitude at most `3K/2` and the tail beyond the leading term
in `J_p` is bounded by `T_4/R^2 < d K/(4mR) <= K/R` (the domain test of note 122). The radial
concavity `R'' <= -K/(2R^2)` gives `R'' <= -K/(2M^2)` throughout, the ascent time bound from the
initial outward speed `<= 2 sqrt K s0`, and the descent bound. **The whole argument uses the safety
result of note 122 section 4**: no hit until return or forever on escape, on the stated domain. Note
122 section 4 is a hand proof; G131 is a join resting on it, named
`clock_gap_bounds_the_turn_radius`.

## 6. Sub-lemma A: descent from rational to bounded-degree algebraic input

Claim. FL-eq for admissible states with bounded-degree algebraic coordinates follows from the same
descent as for rational states.

Proof by hand. The descent of note 125 uses the input arithmetic **only** through its bound (4): for
every fixed nonzero rational polynomial `P` of degree `l` in the coordinates, `P = 0` or
`|P| >= s^(C0 l)` for all late terms, with `C0` independent of the index. Everything else (note 125
sections 2-5: the least-dimensional `Q`-closed set, local algebra, arcs, specialization, the
contradiction with note 124 and 179) is about the points as points of `Qbar^N`, not their
arithmetic.

**(a) The Zariski closure.** The `Q`-closure of a set of points of `Qbar^N` is a `Q`-variety, and
"every nonzero element of `A0` vanishes at only finitely many retained points" still holds by
minimality. So note 125 sections 2 and 3 go through.

**(b) The bound (4) for algebraic points.** Let `alpha` be admissible, with all coordinates in one
field `F`, `[F : Q] <= D'`, conjugates and one clearing denominator `a <= R^B`. For `P` of degree
`l` with integer coefficients, `beta = a^l P(alpha)` is an algebraic integer of `F`. If
`P(alpha) != 0` then `|N(beta)| >= 1`, so `|beta| >= prod_(sigma != id) |sigma(beta)|^(-1)`. Each
conjugate is at most `a^l |P|_1 (1 + R^B)^l <= (2 R^(2B))^l |P|_1` for `R >= 1` (the program checks
`1 + X <= 2X` for `X = R^B >= 1`). Hence

    |P(alpha)| = |beta| / a^l >= (2 |P|_1)^(-l(D'-1)) R^(-B l) R^(-2B l (D'-1)) >= R^(-C0 l),

with `C0 = B(2D' - 1) + 1`, uniform in the fixed polynomial `P` once `R` is large (the program
checks `(D'-1)(B + B) + B <= 2 B D'`; the `|P|_1` term is absorbed for large `R`). The constant
`C0` does not depend on `P`; the index after which (4) holds does, exactly as note 125 section 1
says.

**(c) Extra operations.** The normalization (scaling by `lambda`, the square roots for `s` and
`v_i`) adds a fixed number of conjugate-bounded operations. For `lambda = -2E/n` with `E` algebraic
in a field of degree at most 8, `lambda` lies in a bounded-degree field, and `sqrt(lambda)` doubles
the degree at most. So the normalized coordinates satisfy (4) with `C0 = C0(B, D', masses, E, L)`.

**(d) Consistency with note 125.** The diagonal sequence of note 125 section 1 is built from points
of this kind, so the sequence argument and the contradiction with note 124 and 179 are unchanged.
This is the same claim as note 132 section 2 ("the proof of note 125 uses exactly this lower bound,
so applies to all the reconstructed data"). The program proves the exponent bookkeeping in
`descent_from_rational_to_bounded_degree_algebraic_input`.

## 7. Assembly: Theorem T, planar and spatial

Assume FL-eq, SP and G131. Let the start be as in section 2.2. The relabelling and the six steps are
those of note 178 and the sibling sec5 leaf; I restate them with the equal-mass replacement and the
constants.

**The relabelling.** For an integer `R >= R0`, let `t_R` be the time at which `R(t) = R`. The state
at `t_R` is a *first leg* in the sense of note 125:

* (Rel1) It is outward forever: by SP and the zero-speed departure, `R' > 0` on `[t_R, infinity)`,
  so the new orbit has no turn and no positive-speed escape. The first-leg test's two alternatives
  are contradicted by the true future.
* (Rel2) It lies in the admissible family: spin slack, velocity box, floor, eccentricity and exact
  normalized energy by SP.
* (Rel3) The integrals are the original ones: `E` and `L` are conserved, so note 178 reconstructs
  from the same `E, L` at every crossing.
* (Rel4) The future is the true future: the flow is autonomous and the test concerns only the
  forward orbit of the state it is given, so "later crossing" costs nothing beyond (Rel2).

**The steps.**

* **T1. Reconstruct the algebraic state.** Given an algebraic six-tuple `X'` of degree `<= D` and
  height `<= R^H`, note 178 solves `V` from `L` and `E` (with clipping in `a`), frame `e = third
  axis`. Pure algebra; masses enter through `n, f, m, c, b_i`, never through `1/(m1 - m2)`.
  **Unchanged for equal masses.**
* **T2. Margins persist.** If `|X' - X| <= R^(-C)` with `C >= 3`, the true radicand is at least
  `K/R` (note 132 section 3) and the reconstruction has `O(R sqrt(eps))` error in `sqrt(R) V`.
  **Unchanged.** Uses SP.
* **T3. Arithmetic lower bound (4).** For each fixed nonzero rational polynomial `P` of degree `l`,
  `P = 0` or `|P| >= s^(C0 l)`, `C0` from section 6. **Unchanged**, and this is the piece Section 6
  extends.
* **T4. First-leg test.** Note 178 applies note 177 (`|m1 - m2| >= R^(-alpha)`). Here FL-eq applies
  instead, with `B = B(H, D)`, giving `p` and `R0` with `|J_p(X')| > 2 error_p`. **This is the only
  step that touches the mass hypothesis.**
* **T5. Compare.** `J_p` is polynomial in the bounded normalized variables. Its value on `X` differs
  from that on `X'` by `O_p(R^(1-C))`; `error_p` is the same for both states because `p`, masses,
  energy, comparison floor and radius agree. The program checks `1 - C < -(p-2)/2` for
  `C > p + 3` (planar) and the scaled-velocity exponent for `C > p + 4` (spatial;
  `comparison_exponents_planar_and_spatial`). Since `error_p >= c0 R^(-(p-2)/2)`, the true gap
  exceeds `error_p/2 > 0`.
* **T6. Dichotomy.** G131: a positive gap `g` gives a permanent fast escape, or a turn at normalized
  radius at most `6K/g = O(R^((p-2)/2))`. Both contradict (Rel1).

So on `R0 <= R <= M^(1/C)` at every integer `R`, `X(R)` is at distance `> R^(-C)` from every real
algebraic tuple of degree `<= D` and height `<= R^H`, with `C > p + 4` (space) or `C > p + 3`
(plane). This is Theorem T. The order is `p` first, then `C`: `p` depends on `(e_inf, H, D, masses,
d, E, L)` through `B`, `C0` likewise, and `C` is chosen after both. There is no circularity because
the reconstruction's heights come from `X'`, not from `C`.

## 8. The circular limit (e_inf = 0): what fails, and where it is routed

Theorem T needs `e_inf > 0`. FL-eq needs `(r - A)^2 + D^2 >= eta` for a **fixed** `eta > 0`. When
the limiting binary is circular, `e_inf = 0` and `(r - A)^2 + D^2 -> 0`; note 128 needs only
`(r - A)^2 + D^2 >= R^(-alpha)` and `|e ^ z|^2 >= R^(-alpha)`, and note 179 likewise allows
`R^(-alpha)` for the eccentricity. So the circular limit is **not** covered by FL-eq as stated
(fixed `eta`); it needs the subpower version of note 126 section 4 and the other leaf on the
circular record. The first-leg test itself is valid whenever its checked hypotheses hold, but FL-eq
does not supply them at `e_inf = 0`. This is where the "radial-circular first-leg alternative" is
routed, and it is open here. Nothing in this leaf decides it.

## 9. Verdict by statement

| Statement | Result |
| --- | --- |
| equal-mass odd moments vanish; even moments `m 2^-l` | proved (program) |
| every odd moment carries `m1 - m2` | proved (program, exact identity) |
| `binom(d,j)` reduces as `(-1)^j binom(2j,j)/4^j` | proved (program, 12 primes) |
| `F` satisfies the ODE mod p | proved (program, primes up to 149) |
| six germs independent for `p > 29` | proved (program, determinant) |
| `xi != 0, 1`; `4K - m > 0`; `z^2 - w^2 = |e ^ z|^2 >= 0` | proved (program) |
| equation (3) `m S(xi) = 3K xi^2` | proved given J1, J4 (sibling sec3-4) |
| expansion (4) and the induction on degree | proved given J1, J2, J4 |
| FL-eq covers every direction, plane and space | proved given J1-J5 |
| SP on a one-sided infinite leg | hand join J6 (note 132 section 1) |
| G131 with note-122 safety | hand join J7 (note 131 section 1, note 122 section 4) |
| sub-lemma A: rational -> algebraic descent | proved here (section 6, program) |
| Theorem T for every direction, planar and spatial | proved given FL-eq, SP, G131 |
| RETURN / global boundedness, or exclusion of the leg | **not proved here** |
| circular limit `e_inf = 0` | **not covered**; routed (section 8) |

## 10. What is open, and the next step

The frontier of r6 is now the named `sorry` list:

1. **J1, J4 (residue source and notes 179 sections 3-4).** Machine-check the residue computation
   and the separation of the powers. The scalar parts are in the program; the residue source (note
   127 formula (1) at a point) is not.
2. **J2 (excess-one terms).** Prove the two classes `(d0 = 1, O = 0)`, `(d0 = 0, O = 1)` without the
   pole reflection of note 177.
3. **J3 (Hasse, torsion, Chebotarev).** Quoted; nothing rests on their proofs except these.
4. **J6 (SP).** Machine-check note 132 section 1 on a one-sided leg; it is a compactness argument.
5. **J7 (G131).** Machine-check note 131 section 1 and its note-122 safety input.
6. **The circular limit** (section 8): the first-leg alternative at `e_inf = 0`, resting on note 126
   section 4 and the circular record leaf.
7. **The exclusion itself.** Theorem T is only a necessary condition on exact algebraic records;
   `r4` must supply a source of approximate low-height records at some integer `R`. This leaf
   provides none, and it does not prove M0 (no more distant excursions).

Nothing here is a strict closure: every listed step is a hand join or a named `sorry`, so
`strict_closed = false`.
