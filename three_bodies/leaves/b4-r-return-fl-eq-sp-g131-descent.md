# b4-r-return-fl-eq-sp-g131-descent: the FL-eq / SP / G131 descent interface

Node R (also M0), residual `r-return-r6`. Kind: source audit, with the one hand extension
(the descent from rational to bounded-degree algebraic input) written out.
Files: this note and `b4-r-return-fl-eq-sp-g131-descent.chem.py`
(`uv run chemlean`: `not finished (32 theorems; resting 5 on sorry, 21 on assumptions)`;
`--sorries` lists the five named gaps of section 8). Float runs: none. Every number is exact.

**Status: proved-conditional (reduced).** The lemma splits into four claims. FL-eq is the
first-leg interface for equal inner masses; SP is the spin slack on a one-sided infinite leg;
G131 is the clock gap bound; the descent extension carries FL-eq from rational to
bounded-degree algebraic input. This pass does four things beyond the previous version of this
leaf:

1. It **discharges the one-sided-leg tail facts F1-F3 by import**: they are theorems of
   [b4-r-return-spin-slack-sorries](b4-r-return-spin-slack-sorries.md), whose program runs `ok`
   with no `sorry`. The program here uses them by name
   (`the_spin_floor_inputs_are_the_sibling_tail_facts`), so they are no longer a gap in this
   leaf. The `sorry` count fell from six to five.
2. It **records the residue source's true frontier**. The sibling
   [b4-r-return-j6-residue-join](b4-r-return-j6-residue-join.md) (revision 3) shows that the
   "reduction at every degree-one prime" (`J6`) is proved-conditional on exactly two read inputs:
   the note 127 formula (1) at a point (its `S5`, this leaf's `J1`) and bounded denominators (its
   `J6a`, note 74 section 6). So the cofinite assembly and this leaf's formula gap share their
   core; the sibling adds the machine-checked order count and the trace reduction.
3. It **corrects FL-eq's eccentricity floor**. The previous version used a *fixed* floor
   `(r-A)^2+D^2 >= eta`. Note 179 section 5 proves the test using only the *subpower* floor
   `>= R^(-alpha)`. The subpower floor is what the source gives, and it covers the circular limit
   `e_inf = 0` at the level of the first-leg test. The fixed floor is a special case.
4. It **adds machine checks** of two load-bearing finite facts: the note 177 section 3 Legendre
   reductions `P_(p-1) = 1` and `P_p = x^p (mod p)` (the excess-one half), and the note 122
   section 4 to note 131 section 1 domain step `A <= 3m`.

`strict_closed = false`. No step decides a rational start, and none closes node R or M0.

**Joins that no program checks**, each a named `sorry` or a cited sibling:

* **J1.** Note 127 formula (1) at a point with `xi != 0` (residue source of note 179 sections
  3-4). Read; the polynomial identities it rests on are re-checked. Its cofinite reduction is J6.
* **J6.** The residue computation holds at *every* degree-one prime outside a finite set.
  Proved-conditional in [b4-r-return-j6-residue-join](b4-r-return-j6-residue-join.md)
  (revision 3) on the same note 127 formula at a point (its `S5` = this leaf's `J1`) and on
  bounded denominators (its `J6a`, note 74 section 6, read).
* **J2.** The excess-one terms at order `2p+3` vanish for every direction (note 177 section 3).
  Read; its Legendre core is re-checked here.
* **J3.** Hasse, Frobenius on torsion, Chebotarev. Statements read (Sutherland 18.783 thm 8.3,
  18.786 cor 22.2, 18.785 thm 28.9); proofs unread.
* **J4.** Note 128 sections 4-5 (the hypergeometric monodromy has no invariant line; the
  uncancelled `X^4` pole). Read; not machine-checked.
* **J5.** Note 122 sections 3-4 safety (no hit on the ascent domain, the domain bounds). Hand
  proof, read.
* **J7.** SP: the tail facts F1-F3 and the geometry of the one-sided leg. F1-F3 are the
  sibling's theorems (imported); the geometry is
  [r2-g6-r-spin-slack-one-sided-leg](r2-g6-r-spin-slack-one-sided-leg.md).

## 1. What the lemma claims, and what it delivers

The lemma is the exact interface that turns note 178's arithmetic obstruction into a statement
about every integer crossing of a zero-speed departure with equal tail masses. It has four parts.

* **FL-eq.** Fix positive rationals `m1 = m2 = mu` and `c`; `m = 2mu`, `K = m + c`, `f = mc/K`,
  `n = mu`. Use the normalized units of note 122 section 3 (`lambda = 1`, energy `-n/2`). Fix
  `B > 0`, an integer `D' >= 1`, `alpha > 0`, a comparison floor and a spin slack. An
  **admissible state at normalized radius R** is `(q,u,e,z)` with: all coordinates in one real
  number field of degree at most `D'`, all conjugates and one clearing denominator at most `R^B`;
  `e.e = 1`, `r = |q|` at least the comparison floor, spin slack
  `n |q ^ u| >= sqrt(2 n^2 m d) + eta`; the velocity box `sqrt K <= w = e.z <= sqrt(3K)` and
  `|e ^ z|^2 <= K/8`; the **subpower eccentricity floor** `(r - A)^2 + D^2 >= R^(-alpha)`,
  `A = r(u.u + 1)/2`, `D = q.u`; and the exact normalized energy identity
  `n(A - m) + r s^2 (f z.z/2 - c sum_i m_i v_i) = 0`, `s = R^(-1/2)`,
  `v_i = (1 + 2 s^2 b_i e.q + s^4 b_i^2 r^2)^(-1/2)`, `b_1 = m_2/m`, `b_2 = -m_1/m`.
  **FL-eq says:** there are an order `p` and a threshold `R0` such that every admissible state at
  every `R >= R0` has `|F_<(p+1)| > 2 error_p` (the clock inequality of note 125 section 1 and
  note 131 section 2), with `error_p` the bound (4) of note 122. `F = sum s^j J_j` is the formal
  clock of note 122. Neither `p` nor `R0` is effective.
* **SP.** On a zero-speed departure (`R' > 0` eventually, `R -> infinity`, `R' -> 0`) with NOHIT,
  the inner spin `|q ^ u|` stays bounded away from zero for all sufficiently large `R`, the
  comparison floor and margins (1) of note 125 hold, and a smaller fixed rational comparison floor
  works.
* **G131.** On the ascent through the turn or fast-escape test, with a strictly positive gap
  `g = max(low, -high) - error`, one has `g <= |J_p| <= 6K/R`, hence `R <= M = 6K/g`; the ascent
  time is at most `4 s0 M^2/sqrt K`, and a descent from a turn re-enters within `2 M^(3/2)/sqrt K`.
* **The descent extension.** FL-eq for admissible states with bounded-degree algebraic
  coordinates follows from the same descent as for rational states.

What it delivers to node R: with FL-eq, SP and G131, the transfer **Theorem T** of
[b4-r-return-equal-mass-transfer](b4-r-return-equal-mass-transfer.md) section 7 holds: for all
`H > 0`, `D >= 1` there are `C > 1`, `R0` such that at every integer radius `R >= R0` the record
`X(R)` of note 178 is at distance `> R^(-C)` from every real algebraic tuple of entry degree at
most `D` and height at most `R^H` (`C > p + 4` in space, `C > p + 3` in the plane). This is a
necessary condition only. It does not force a near-algebraic record, so it proves neither RETURN
nor a global radius bound. It does not touch subtree H.

## 2. Sources and read status

All read in this worktree, by me, unless said. "Read" means the argument was followed, not that
it was re-derived or machine-checked.

| Source | Status |
| --- | --- |
| note 179 (all sections) | read line by line |
| note 178, note 177 | read in full |
| note 131, note 125, note 123 | read in full (123 section 4 and 125 sections 4-5 closely) |
| note 122, note 128, note 132 | read in full (122 section 4, 128 sections 4-5 closely) |
| note 127, note 126 | read in full (the residue and order-count sources) |
| note 124 | read only where quoted (the prime reduction); not audited here |
| note 41 | used only as quoted in 132/178; not read here |
| Sutherland 18.783 thm 8.3, 18.786 cor 22.2, 18.785 thm 28.9 | **not read by me.** Statements taken from the sibling leaves and note 179; proofs unread |
| `b4-r-return-spin-slack-sorries` | read; its program is `ok` (no `sorry`); F1-F3 are imported from it |
| `b4-r-return-j6-residue-join` (revision 3) | read; J6 is its checked finite assembly, proved-conditional on its `S5` (this leaf's J1) and its `J6a` |
| `r2-g6-r-note179-sec1-2-two-residues`, `-sec3-4-constant-point-powers`, `-sec5-descent-and-transfer-to-178` | read |
| `r2-g6-r-spin-slack-one-sided-leg` | read in full |
| `b4-r-return-residue-arithmetic`, `b4-r-return-equal-mass-transfer`, `r2-hypotheses-at-later-crossings` | read |
| `r1-parabolic-asymptotics` | used as quoted by the spin-slack leaf and by its discharge sibling; not read here |
| `b4-r-return-circular-limit-sorries` (r-return-r4) | read the header; corroborates the circular case (note 182's eccentricity floor `R^(-1/2-delta)` fails at the circular crossing, where the osculating eccentricity is of order `R^(-p)`, `p >= 5/2`) |

I re-checked two finite claims independently with a throwaway script (not a proof): the six-germ
determinant `276406566912000 = 2^18 3^7 5^3 7 19 29`, and the congruences `P_(p-1) = 1`,
`P_p = x^p (mod p)` at `p = 5,7,11,13,17,19,23,29,31,37`. Both pass. The program re-checks them.

## 3. FL-eq: the source chain, audited

### 3.1 The analytic layer (note 179 sections 2-4, equal masses, any direction)

At the radial constant point the velocity is `W X e`, `W^2 = 2K`. In equation (1) of note 179 the
rows `j = 1, 2` separate the two signs because `[X^2]_j` is nonzero; with `c_sigma = h_sigma
(3K xi^2 - m S(xi))` they force `c_sigma = 0`, and since `h_sigma` is a unit,

    m S(xi) = 3K xi^2.                                                   (3)

This excludes `xi = 0` (`S(0) = 1/2`) and `xi^2 = 1` (`F(1) = binom(2d,d) ≡ 1 (mod p)`,
`F'(1) = -F(1)/4`, so `S(+-1) = 3/4`, giving `m = 4K`, impossible since `4K - m = 3m + 4c > 0`).
The program checks `4K - m = 3m + 4c > 0` and that `(3/4) m = 3K` is impossible.

To first degree in `(B_sigma, rho)`, `B_sigma = a_sigma.d0`, `rho = d0.d0`, `x = R^(-1/2)`, the
expansions of section 3 give `Q_sigma` as a polynomial in `x` with powers two through four; its
`x^3` and `x^4` coefficients are

    x^3:  B (2 m S'(xi)/W - 3 W xi) + rho (-4 m xi S'(xi)/W^2 + 6 xi^2),
    x^4:  rho (2 m xi S'(xi)/W^2 - 3 xi^2/2).                           (4)

The program checks the `x^4` factoring `rho xi (4 m S' - 3 W^2 xi)/(2 W^2)` and the `x^3`
substitution. The six germs `X(sigma T)^k`, `sigma = +-1`, `k = 2,3,4`, are independent modulo
constants; the program recomputes the determinant `276406566912000 = 2^18 3^7 5^3 7 19 29`,
nonzero for every `p > 29`. So the `x^3` and `x^4` coefficients vanish separately. The induction
on the degree `nu` (least order among `B_+, B_-, rho`) then gives `rho, B_+, B_- = O(s)`; at
degree `b` the log term (2) adds `-A W/(4 sigma i)` to the `x^3` coefficient only, and the `x^3`
line reads `B_(sigma,b)(2 m S'/W - 3 W xi) = A W/(4 sigma i)`, whose right side is nonzero, so
`B_(sigma,b) != 0` prescribes a forbidden derivative. The arc is excluded.

The equal-mass degeneracy enters through the parity count at order `2p+3`: the odd total multipole
degree requires an odd tide, and the excess-one half has exactly two classes `(d0 = 1, O = 0)` and
`(d0 = 0, O = 1)` (J2). `P_(p-1) = 1 (mod p)` makes the shifted `l = p-1` tide direction
independent; the program checks this and `P_p = x^p (mod p)` for ten primes. No term of sections
3 or 4 is divided by `m1 - m2`. This layer is audited proved-conditional in the sibling
`r2-g6-r-note179-sec3-4-constant-point-powers`; I re-checked its claims against the note.

### 3.2 The residue source (note 127, note 179 sections 1-2)

FL-eq's contradiction needs the residue at order `2p+2+3j` to be the exact expression (1) of note
127, and the reduction to hold at **every** degree-one prime outside a finite set. Note 127
sections 1-5 derive (1) by a normal-form computation (the Legendre identities, the three
contributions, the sums `S_0 + S_2 = (1+3x^2)/2`). I read it; I did not re-derive it. The program
re-checks the Legendre identity at five primes; the top reductions `P_(p-1) = 1`, `P_(p-2) = x`
are re-checked in [b4-r-return-residue-arithmetic](b4-r-return-residue-arithmetic.md).

**The cofinite reduction (J6) shares this leaf's gap.** Note 124 gives only "infinitely many"
primes. The sibling [b4-r-return-j6-residue-join](b4-r-return-j6-residue-join.md) (revision 3)
restructures the step to every degree-one prime outside a finite set and finds that it is *not*
an independent identity: its content is exactly two read inputs — the note 127 formula (1) at a
point (its `S5`, this leaf's `J1`) and bounded denominators (its `J6a`, note 74 section 6). At a
degree-one prime the reduction `O_k[1/M] -> F_p` is automatic and the exceptional set is finite
(so of Dirichlet density one); that finite assembly is what the sibling machine-checks, together
with the order count. The same leaf carries the trace argument of note 179 section 1 (the
identity `a_p = (-1)^d F_p(lambda)`, the count, the Frobenius-square step), reducing the
arithmetic non-incidence to Hasse, Frobenius-on-torsion and Chebotarev (J3). So the frontier of
this leaf is the note 127 formula (1) at a point, which is the common core of J1 and J6.

### 3.3 The case `2K - w^2 != 0` (note 128)

When `rho != 0` at zero, the constant point satisfies the conditions of note 128 section 1
(`h_+ h_- != 0`, `det Gram != 0`, `w(K + w^2)(3K - w^2)(2K - w^2) != 0`). Note 128 covers **all**
mass ratios, so equal masses are allowed; its section 1 counts `Delta_b = 0` as no obstruction.
The program checks the two scalar consequences: the identity `h_+ h_- = ((r-A)^2 + D^2)/4`, hence
`h_+ h_- >= R^(-alpha)/4 > 0` under the subpower floor (the `h_+ h_- != 0` condition), and
`3K - w^2 >= K/2` from the limiting energy `z^2 -> 2K` (so `z^2 <= 5K/2` eventually) with
`w^2 <= z^2`. The two remaining cases at zero are `rho = 0` with `d0 != 0` isotropic (only in
space; note 179 section 2's exact central solution, handled by the loop-lifting of note 128
section 4, J4) and `rho = 0` with `d0 = 0` (radial; section 3.1). So FL-eq covers every direction
and both dimensions.

### 3.4 The descent (note 125 sections 4-5, note 126 section 4)

Note 125 section 1 builds the diagonal sequence of failures; sections 2-3 pass to the
least-dimensional `Q`-closed set and the local completion; section 4 specializes the coefficients
to one finitely generated `Q`-subalgebra and then to a number field; section 5 removes a fixed
power of `s` and counts the linear conditions. Note 126 section 4 allows the three reciprocals
(`m1 - m2`, the eccentricity quantity, the projection) to grow by a subpower; for equal masses the
first drops, and note 177 deletes the third. The program checks the section 5 dimension count
`C l^(d0-1) < l^d0` for `l > C` and the section 4 linear-increment bookkeeping. The descent uses
the input arithmetic only through the lower bound (4) of note 125 section 1, which is the piece
section 6 extends.

### 3.5 The eccentricity floor: fixed eta was stronger than the source

Note 179 section 5 proves the descent with "only the eccentricity reciprocal allowed to grow by a
subpower", and note 179's opening sentence says "one can allow `(r-A)^2+D^2 >= R^(-alpha)` for
some unknown `alpha > 0`". Note 126 section 4 and note 128 section 1/6 likewise use `R^(-alpha)`,
not a fixed `eta`. The previous version of this leaf imported a **fixed** floor `>= eta`, which is
the note 125 section 1 compact-family version. The fixed floor is a *stronger hypothesis* than the
source supports, and it is exactly what excludes the circular limit `e_inf = 0` (where
`(r-A)^2 + D^2 -> 0`). The corrected FL-eq above uses the subpower floor; it is what note 179
proves, and it covers the circular limit at the level of the first-leg test. See section 7.

### 3.6 Verdict on FL-eq

Given the residue formula (J1), the excess-one half (J2), the three quoted theorems (J3), note 128
sections 4-5 (J4), and the descent, FL-eq holds for equal inner masses, in the plane and in space,
for any direction, with the subpower eccentricity floor. The program reduces FL-eq to the named
`sorry` `residue_source_127_at_a_point` together with `excess_one_half_note_177`,
`hasse_torsion_chebotarev`, and `note_128_sections_4_and_5` (the cofinite reduction J6 is the
sibling's, and it shares this same formula gap).

## 4. SP: spin slack on a one-sided infinite leg

The claim is proved **directly and effectively** in
[r2-g6-r-spin-slack-one-sided-leg](r2-g6-r-spin-slack-one-sided-leg.md), which replaces the
compactness argument of note 132 section 1 by an argument with no limit of orbits. Its statement:
with `kd = kappa d` and an explicit `R0`, for every `t >= t_*` with `R(t) >= R0` one has
`sigma(t) > (4/5) sqrt(kd)`, so `sigma^2 > (16/25) kappa d`; the limit satisfies
`sigma_inf^2 >= kappa d`; `|h| <= H`; all gaps are `>= d`; and, given `e_inf > 0`, `e(t) >= e_inf/2`
for `R >= R_e`. The one-sided leg needs no time reversal: the forward windows exist.

The two `sorry` steps it rested on are the one-sided-leg tail facts F1-F3 (the tidal bound
`|U| <= 16 m3 a/R^3`, the monotone clock `3K/(2R) <= R'^2 <= 5K/(2R)`, the tail integral
`<= c_J R^(-3/2)`) and the ODE contradiction. Both are **proved** in
[b4-r-return-spin-slack-sorries](b4-r-return-spin-slack-sorries.md) section 8 (its program ran
`ok`, no `sorry`), from the equations of motion and the standard theorems of calculus stated and
proved there. The program here imports the tail-fact constants (`the_inner_tide_constant_is_sixteen`,
`the_speed_squared_window_is_three_to_five_halves`, `the_tail_integral_constant_is_two_thirds`)
and re-checks the spin-deficit sign lemma, the tide budget, the `4/5` floor, and the inner-energy
step.

**Verdict.** SP is proved-conditional on (i) the sibling's F1-F3, which are proved, and (ii) the
one-sided-leg geometry (`J-3d`, `J-note126`, `J-leg`) of the spin-slack leaf. It no longer carries
its own tail-fact gap.

## 5. G131: the clock gap bound

Note 131 section 1. On the ascent `r <= 4m`, `r u^2 <= 2m`, `z^2 <= 5K`, `d <= 4m`, so
`A = r(1+u^2)/2 <= 3m` (checked in the program from `a = 4m`, `r <= a`, `r u^2 <= 2m`), the scaled
outer kinetic-minus-`K` has magnitude at most `3K/2`, and the tail beyond the leading term in
`J_p` is bounded by `T_4/R^2 < dK/(4mR) <= K/R`. Hence `|J_p| <= 6K/R`. With a strictly positive
gap `g <= |J_p|` this gives `R <= M = 6K/g`. The radial concavity `R'' <= -K/(2M^2)` throughout
gives the ascent time bound from the initial outward speed `<= 2 sqrt K s0`, and the descent bound
`2 M^(3/2)/sqrt K <= 2 s0 M^2/sqrt K` since `M >= S = s0^(-2)`.

The program checks each inequality: `g <= |J_p| <= 6K/R` gives `R <= 6K/g`; `0 <= z^2 <= 5K` gives
`-3K/2 <= z^2/2 - K <= 3K/2`; `d <= 4m` gives `dK/(4mR) <= K/R`; `v0 <= 2 sqrt(K) s0` gives
`v0/a <= 4 s0 M^2/sqrt K`; `s0 sqrt(M) >= 1` gives `2 M^(3/2)/sqrt K <= 2 s0 M^2/sqrt K`; and the
domain step `A <= 3m`.

**Verdict.** G131 is proved-conditional on the safety result of note 122 sections 3-4 (no hit on
the ascent domain, the domain bounds, the endpoint sign strict after the tail term), a hand proof
read here and named `note_122_section_4_safety`. Note 122 section 4 itself rests on note 15's
excursion bounds; that chain is read, not re-derived.

## 6. The descent extension (rational to bounded-degree algebraic input)

Claim (sub-lemma A). FL-eq for admissible states with bounded-degree algebraic coordinates follows
from the same descent as for rational states.

Proof by hand. The descent of note 125 uses the input arithmetic **only** through its bound (4):
for every fixed nonzero rational polynomial `P` of degree `l` in the coordinates, `P = 0` or
`|P| >= s^(C0 l)` for all late terms, with `C0` independent of the index. Everything else (note
125 sections 2-5: the least-dimensional `Q`-closed set, the local algebra, the arcs, the
specialization, the contradiction with note 124 and 179) is about the points as points of
`Qbar^N`, not their arithmetic.

**(a) The Zariski closure.** The `Q`-closure of a set of points of `Qbar^N` is a `Q`-variety, and
"every nonzero element of `A0` vanishes at only finitely many retained points" still holds by
minimality. So note 125 sections 2 and 3 go through.

**(b) The bound (4) for algebraic points.** Let `alpha` be admissible, with all coordinates in one
field `F`, `[F : Q] <= D'`, conjugates and one clearing denominator `a <= R^B`. For `P` of degree
`l` with integer coefficients, `beta = a^l P(alpha)` is an algebraic integer of `F` (each
`(a alpha_i)` is an algebraic integer and the extra factor `a^(l-i)` is an integer). If
`P(alpha) != 0` then `|N(beta)| >= 1`, so
`|beta| >= prod_(sigma != id) |sigma(beta)|^(-1)`. Each conjugate is at most
`a^l |P|_1 (1 + R^B)^l <= (2 R^(2B))^l |P|_1` for `R >= 1`. Hence

    |P(alpha)| = |beta| / a^l >= (2 |P|_1)^(-l(D'-1)) R^(-B l) R^(-2B l (D'-1)) >= R^(-C0 l),

with `C0 = B(2D' - 1) + 1 <= 2 B D'`, uniform in the fixed polynomial `P` once `R` is large (the
`(2|P|_1)^(-l(D'-1))` factor is absorbed by enlarging `C0` by a fixed amount for the fixed `P`).
The constant `C0` does not depend on `P`; the index after which (4) holds does, exactly as note
125 section 1 says. The program checks the exponent bookkeeping `(D'-1)(B+B) + B <= 2 B D'`.

**(c) Extra operations.** The normalization (scaling by `lambda`, the square roots for `s` and
`v_i`) adds a fixed number of conjugate-bounded operations. For `lambda = -2E/n` with `E`
algebraic in a field of degree at most 8, `lambda` lies in a bounded-degree field, and
`sqrt(lambda)` doubles the degree at most. So the normalized coordinates satisfy (4) with
`C0 = C0(B, D', masses, E, L)`.

**(d) Consistency with note 125.** The diagonal sequence of note 125 section 1 is built from
points of this kind, so the sequence argument and the contradiction with note 124 and 179 are
unchanged. This is the same claim as note 132 section 2. The program proves the exponent
bookkeeping in `the_norm_bound_exponent_is_linear_in_degree`.

**Verdict.** Sub-lemma A is proved by hand, resting on note 123 section 4's norm/conjugate bound
(read; the exponent is machine-checked). The one join is the common bound on degree and conjugates,
which is exactly what note 132 section 2 insists on.

## 7. The precise obstruction: why strict closure is unreachable, and the interface correction

This section states what the residual's remaining gaps *are*, and why no amount of source reading
in this repository can close them.

### 7.1 The external-theory obstruction

FL-eq is a statement about the trace of Frobenius on an elliptic curve over a number field. Its
proof in note 179 section 1 uses three published theorems (J3): Hasse's bound `|a_p| <= 2 sqrt p`,
the Frobenius action on `E[l]`, and Chebotarev's density theorem. These are true, they are not
obligations of this repository, and they are outside what chemlean can express: chemlean has no
number fields, no ideal arithmetic, and no elliptic-curve objects, and its proof search is a
linear-programming search over sign facts, not a number-theory kernel. Therefore **no program in
this repository can discharge J3**, and FL-eq cannot reach `status = proved`. The truthful maximum
is proved-conditional with J3 named as external axioms. This is a precise structural obstruction,
not a promise that a bigger effort would close it: it separates the parts of FL-eq that are hand
arguments in this repo (J1, J2, J4, the descent) from the part that is imported mathematics (J3).

### 7.2 The interface correction (the circular case is covered by the test, not by eta)

The previous version of this leaf stated FL-eq with a fixed eccentricity floor `(r-A)^2+D^2 >= eta`
and then recorded that the circular limit `e_inf = 0` is "not covered". The correction is
twofold.

* The fixed floor is not what note 179 section 5 proves. The source uses the subpower floor
  `>= R^(-alpha)` (section 3.5). The corrected FL-eq (section 1) therefore covers the circular
  limit at the level of the **first-leg test**: a circular admissible state satisfies the subpower
  floor, and the descent of notes 125/126/179 applies to it (note 128 section 6 handles the
  `R^(-alpha)` transverse condition). So the test itself is not the obstruction.
* What is genuinely open at `e_inf = 0` is a **membership** question, not the test: whether the
  true zero-speed departure has eccentricity bounded below by a subpower `R^(-alpha)`. The
  circular branch of the `r-return` group (residual `r-return-r4`,
  [b4-r-return-circular-limit-sorries](b4-r-return-circular-limit-sorries.md)) shows that at the
  circular crossing the osculating eccentricity is of order `R^(-p)` with `p >= 5/2`, which breaks
  note 182's eccentricity floor `R^(-1/2-delta)` (`delta < 1/2`). So the membership can fail note
  182's route, and it is routed there, not settled here.

The consequence for Theorem T: the relabelling (Rel2) must show the true departure state is
admissible — for `e_inf > 0` the eccentricity is a positive constant and this is automatic; for
`e_inf = 0` it is the membership question above. This leaf supplies the interface, not the
membership.

## 8. Verdict by statement, and the open residuals

| Statement | Result |
| --- | --- |
| six-germ determinant `276406566912000`, nonzero for `p > 29` | proved (program) |
| `P_(p-1) = 1`, `P_p = x^p (mod p)`, ten primes | proved (program) |
| equation (3) `m S(xi) = 3K xi^2`, `xi^2 != 0, 1` | proved given the residue source (J1) |
| expansion (4), `x^3`/`x^4` factoring and substitution | proved (program) |
| `S_0 + S_2 = (1+3x^2)/2 mod p` (note 127) | checked at `p = 5,13,17,29,37` (program) |
| `h_+ h_- = ((r-A)^2+D^2)/4`; `3K - w^2 >= K/2` | proved (program) |
| `A <= 3m` from the note 122 section 4 domain bounds | proved (program) |
| FL-eq for equal masses, every direction, subpower floor | proved given J1-J4 |
| SP, one-sided infinite leg, `4/5` floor | proved given the sibling F1-F3 and the leg geometry |
| G131 radius and time bounds | proved given note 122 section 4 safety (J5) |
| note 123 section 4, note 125 sections 4-5 | read; arithmetic machine-checked |
| sub-lemma A: rational -> algebraic descent | proved (section 6, program) |
| Theorem T (the transfer to note 178) | proved given FL-eq, SP, G131 (sibling leaf) |
| the cofinite reduction at every prime (J6) | proved-conditional in the sibling on this leaf's J1 and on note 74 section 6 (read) |
| RETURN / global boundedness, or exclusion of the leg | **not proved here** |
| circular membership (`e_inf = 0`) | **not proved here**; routed to r-return-r4 |

The five named gaps of the program, and their status:

1. `residue_source_127_at_a_point` (J1). Note 127 formula (1) at a point with `xi != 0`. Read;
   the Legendre identities are re-checked; the normal-form derivation is not. This is the common
   core of J1 and the sibling's J6 (its `S5`).
2. `excess_one_half_note_177` (J2). The excess-one half at the constant point. Read; the
   Legendre core is machine-checked; the reflection/sign count is by hand.
3. `hasse_torsion_chebotarev` (J3). Three quoted theorems; statements read, proofs unread.
   Section 7.1.
4. `note_128_sections_4_and_5` (J4). The hypergeometric monodromy and the `X^4` pole. Read; not
   machine-checked.
5. `note_122_section_4_safety` (J5). No hit on the ascent domain. Hand proof, read.

The two genuinely open statements of the `r-return` strategy (the AP/height alternative, and the
completeness/a5 and equivalence interfaces) are **not** attacked here; this leaf is their source
support. The circular membership question `e_inf = 0` is section 7.2. Nothing here decides a
rational start.

## 9. Checks run

```sh
uv run chemlean three_bodies/leaves/b4-r-return-fl-eq-sp-g131-descent.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-r-return-fl-eq-sp-g131-descent.chem.py
```

Recorded exactly:

    b4-r-return-fl-eq-sp-g131-descent.chem.py: not finished
      (32 theorems; resting 5 on sorry, 21 on assumptions)

`--sorries` lists the five named gaps of section 8. The 21 "assumptions" are the `given(...)`
hypotheses of the inequality theorems, together with the sibling's hypotheses on the imported
tail facts. The import `use("b4-r-return-spin-slack-sorries")` was checked: that program runs
`ok` with no `sorry` (it is now marked strictly closed, re-derived by a second agent), so
`the_spin_floor_inputs_are_the_sibling_tail_facts` carries no gap. The general-theorem check
`--sorries three_bodies/general_theorem.chem.py` was not run: no file there was changed.

`status = proved-conditional`; `strict_closed = false` (three quoted theorems, four
read-but-not-machine-checked analytic steps, and the circular membership question remain).
