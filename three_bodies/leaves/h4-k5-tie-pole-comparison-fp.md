# h4-k5: transfer of the pole comparison (Lemma K5(i)) to F_p, one quadratic G = F

Leaf `h4-k5-tie-pole-comparison-fp` (core k5-tie; parent H7/H77/H773, note 187 sections 3 and 4).
Program: [h4-k5-tie-pole-comparison-fp.chem.py](h4-k5-tie-pole-comparison-fp.chem.py). Kind:
computation with a hand proof.

**Status: proved-conditional.** The transfer of Lemma K5(i) to `F_p` — for **every odd prime**
outside an explicit finite bad set `B(A)` — is a hand proof in pure field algebra, resting on two
elementary unshown steps (`K`, clearing denominators; `J2`, one square root), and it is
**sharper than the previous attempt**: the pole comparison needs only `char k ≠ 2`, not `p > 12`.
The proof is by **polynomial evaluation** at an explicit root of `G`, so it needs no Laurent
read-off and no prime bound. Every polynomial identity, the explicit root and its values, the
three unit products, the degree-12 clearing and a concrete nonzero minor are machine-checked. What
is **conditional** is the interface: the `(Q-fixed)` quantifier (read from two dedicated leaves,
both themselves conditional), the `Sigma`/tie/nonzero-scalar readings, the two elementary field
facts `K`, `J2`, and the **derivative-list rephrasing** `J3` (the descent's `(E_p)`), which is the
only place `p > 12` is needed. Under the repo's strict rule this is **not closure**.

Program: `uv run chemlean three_bodies/leaves/h4-k5-tie-pole-comparison-fp.chem.py` prints
`not finished (26 theorems; resting 4 on sorry, 17 on assumptions)`; `uv run chemlean --sorries`
lists exactly `K`, `J2`, `J3`, `J4 (Q-fixed)`. `uv run ruff check` and `uv run ruff format --check`
pass. I did not run the full tests, repo-wide ruff, or `--sorries` on `general_theorem.chem.py`.

This extends [r3-k5-tie-pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md)
(characteristic `0` only, sorries S1, S2). It is the exact form of the loose sentence of note 181
section 2, "a finite set of derivative rows has full rank and keeps it after reduction at
sufficiently large selected primes".

## What is new here, relative to the previous attempt on this leaf

The previous attempt read the pole coefficients off a Laurent expansion and carried sorries `J1`
(Laurent read-off), `J2` (a zero exists), `J3` (Taylor recovery) and `J4` (Q-fixed), and stated
the transfer for `char 0` or `p > 12`. This pass changes the method:

1. **Polynomial evaluation replaces the Laurent read-off.** The identity is cleared to a
   polynomial `P` of degree ≤ 12, and the pole comparison is read off the **values and formal
   derivative** of `P` at a root `z` of `G` and at `u = 0, 1`. No series is taken. `J1` is gone.
2. **The root is explicit.** `z = (J + tau)/A` with `tau^2 = A^2 + J^2`; the three identities
   `G(z) = 0`, `G'(z) = -2 tau`, `A^2 R(z) = 2 tau (tau + J)` are machine-checked. Old `J2` (a
   zero exists) shrinks to "adjoin one square root", join `J2` here.
3. **The statement is sharp: `char k ≠ 2`, not `p > 12`.** The proof divides only by `2` and by
   `a, A, R(z), G'(z)`, all units at an odd prime outside `B(A)`. `p > 12` is confined to the
   **derivative-list** rephrasing `J3` (section 5), where the `m`-th Taylor row is `m!` times the
   `m`-th coefficient and `m! ≡ 0` for `m ≥ p`. The two are different forms of the same
   independence; the pole comparison the task names is the sharp one.
4. The fourth exceptional quantity is the **rank**, not a fixed minor: the `(1,2,3)` minor vanishes
   on a nonempty admissible hypersurface and every `3×3` minor has a nonconstant factor (exact
   computation, evidence), so the honest object is "some `3×3` minor is a unit".

## Joins made by reading, and sources

Joins that no program checks:

1. **K, the vanishing principle.** A rational function `h ∈ k(u)` that is identically zero has the
   cleared numerator `P = R^3 G^3 h` identically zero; hence `P`, and its formal derivative `dP`,
   vanish at **every** point of every extension field. This is the one non-polynomial step (a
   polynomial of degree ≤ 12 with 13 vanishing Taylor coefficients is zero, and a polynomial
   vanishing at a point of `k` vanishes there in any extension). It replaces the previous leaf's
   Laurent read-off `J1`; it is elementary and is the only place a "for all extensions" quantifier
   enters. Named `sorry` in the program.
2. **J2, one square root.** `tau^2 = A^2 + J^2` is adjoined in an extension `k' = k(tau)`; then
   `z = (J+tau)/A` is a root of `G` with `R(z) ≠ 0` and `G'(z) = -2 tau ≠ 0`. The three identities
   are shown; only the existence of `tau` in an extension is a join, and it is one quadratic
   adjunction. Named `sorry` in the program.
3. **J3, the finite derivative list.** The `12 × 3` Taylor matrix at `u = 0` has rank 3 over
   `char 0` or `p > 12` (needs `12!` a unit). This is the descent's `(E_p)` rephrasing, **not** the
   pole comparison. Named `sorry` in the program.
4. **J4, quantifier order (`Q-fixed`).** The arc and its finite derivative list are fixed
   **before** the selected prime. This is the descent interface, read from
   [h4-k5-tie-arc-before-prime](h4-k5-tie-arc-before-prime.md) (statements 1 to 3) and
   [h4-k5-tie-qfixed-quantifier](h4-k5-tie-qfixed-quantifier.md) (and note 181 section 2). Both
   leaves are themselves conditional (`J4a`, `J4b`, `J4c` read in the first; the apsidal-descent
   residual `J4ap` open in the second), so the interface is a read, not a proof. It is not part of
   the transfer; the transfer holds for any fixed datum. Named `sorry` in the program.
5. **Sigma data.** `A = C`, `D = -J`, `F = G`, `A = N1/2`, `J = (P1 - iP2)/2`, `4(A^2+J^2) = -n^2`
   or `l^2`. Read from the Sigma leaf section 5, note 187 section 2, and the determinantal leaf
   section 7; not re-derived.
6. **Tie sign.** `J_{-p} = J_p` on `Sigma`; rows one, two and radial **double** (`e1=e2=e3=2`).
   Read from [r3-k5-tie-reality-parity-principle](r3-k5-tie-reality-parity-principle.md) and
   [r3-k5-tie-single-convention-derivation](r3-k5-tie-single-convention-derivation.md). The
   transfer does not depend on it.
7. **Nonzero row and `B_1` scalars.** That at least one of `c1, c2` is nonzero (so `al` or `be` is
   a unit when a row survives), and that the H773 `B_1` scalar is a fixed nonzero algebraic number,
   is read from [h4-k5-tie-nonzero-scalars-outside-ba](h4-k5-tie-nonzero-scalars-outside-ba.md)
   (its `(A)`, `(A′)`), which itself carries two named `sorry`. It is the input that turns the
   rank-3 transfer into a contradiction when a row survives; the transfer does not depend on it.
8. **Reduction of the identity mod `p`.** The Sigma identity `al f3 + be f1 + ga f0 = c0` is first
   an identity in `K(u)` over the number field `K` of the arc; passing to the residue field `k` at
   a prime over `p` reduces its coefficients (`a, A, J, al, be, ga, c0`), and `R^3 G^3` reduces to a
   nonzero polynomial because `A` and `2` are units there. The reduced identity in `k(u)` is what
   sections 2 to 4 use. This is elementary (a ring homomorphism `O_K → k` extending to `k[u]` and
   `k(u)`), but no program checks it; it is the joining step between the descent's `K`-identity and
   the `F_p` lemma. It overlaps the `(Q-fixed)`/selected-prime interface (join 4, section 4).

Sources, with read / quoted status.

| Source | Status |
| --- | --- |
| Note 187 sections 1 to 4 | **read** |
| Note 181 sections 2, 5 | **read in part** (through the leaves below) |
| Leaf `r3-k5-tie-pole-comparison-on-G-eq-F` (md + chem) | **read** |
| Leaf `h4-k5-tie-determinantal-prime-certificate` (md) | **read** |
| Leaf `h4-k5-tie-arc-before-prime`, `h4-k5-tie-qfixed-quantifier` (md) | **read** |
| Leaf `h4-k5-tie-radial-column-dichotomy`, `r3-k5-tie-wieferich-per-prime-audit` (md) | **read** |
| Leaf `h4-k5-tie-universal-outcome-assembly` (md) | **read** |
| Leaf `r3-k5-tie-single-convention-derivation`, `r3-k5-tie-reality-parity-principle` (md) | **read** |
| Leaf `h4-k5-tie-nonzero-scalars-outside-ba`, `h4-k5-tie-degenerate-launches-cover` (md) | **read** |
| H-ROUND3.md k5 section | **read** |
| Notes 125, 126 (the descent that would give J4) | **not read**; the transfer does not rest on them |
| Dirichlet, Chebotarev, Silverman (1988); Wieferich finiteness | **not used** |

## 1. Setting and statement

Let `k` be a field of **characteristic `≠ 2`**. Put

    R = 1 + u^2,  G = A(1 - u^2) + 2 J u,  W = 2 J u^2 + 4 A u - 2 J,
    f3 = R^2/G^3,  f1 = (a/R)(R/G)' = a W/(R G^2),  f0 = -2 a u/R^3.

**Hypotheses.** (H1) `a ≠ 0`; (H2) `A ≠ 0`; (H3) `A^2 + J^2 ≠ 0`.

**Lemma K5(i)_k (transfer, sharp form).** Under (H1) to (H3), if `al f3 + be f1 + ga f0 = c0` in
`k(u)` with `al, be, ga, c0 ∈ k`, then `al = be = ga = c0 = 0`. In particular, if `al ≠ 0` or
`be ≠ 0` (or `ga ≠ 0`), the identity is impossible. **No factorial and no prime bound enter:** the
proof divides only by `2` and by `a, A, R(z), G'(z)`.

**Derivative form (J3).** Separately, `d^m/du^m[al f3 + be f1 + ga f0](0) = 0` for `m = 1, ..., 12`
forces `al = be = ga = 0`, i.e. the `12 × 3` matrix `M[m, j] = f_j^{(m)}(0)` has rank 3. This form
uses `m!` a unit and so needs `p > 12`; it is the descent's rephrasing, not the comparison.

## 2. Proof (any field of characteristic `≠ 2`)

Work in an extension `k' = k(tau)` with `tau^2 = A^2 + J^2` (join J2); the scalars `al, be, ga, c0
∈ k` vanish in `k'`, hence in `k`.

**Step 0, the root.** By (H2), `G` has degree 2 and root `z = (J+tau)/A`. The identity
`G'^2 + 4 A G = 4(A^2+J^2)` (program, `the_discriminant_identity`) gives `G'(z)^2 = 4(A^2+J^2) ≠ 0`
by (H3), so `z` is simple; and `G'(z) = -2 tau` (program, `explicit_root_derivative`). The identity
`G(u) G(-u) + R(u)(A^2(3-u^2)+4J^2) = 4(A^2+J^2)` (program, `no_zero_of_G_is_at_the_critical_points`)
read at `u = i` where `R = 0` gives `G(i) G(-i) = 4(A^2+J^2) ≠ 0`; so `G(±i) ≠ 0`, hence `z ≠ ±i`
and `R(z) ≠ 0`. Program: `explicit_root_satisfies_G` (`G(z) = 0`),
`explicit_root_value_of_R` (`A^2 R(z) = 2 tau (tau + J) ≠ 0`).

**Step 1, clear the denominators.** Multiply `al f3 + be f1 + ga f0 - c0 = 0` by `R^3 G^3` (degree
12). The program checks the identity `P = al R^5 + G·Q0` (`cleared_identity_splits`) for

    P(u) = al R^5 + be a W R^2 G - 2 ga a u G^3 - c0 R^3 G^3,
    Q0(u) = be a W R^2 - 2 ga a u G^2 - c0 R^3 G^2.

By join K, `P` is the zero polynomial.

**Step 2, `al = 0`.** At a root `z` of `G` every term of `P` but `al R(z)^5` carries a factor
`G(z) = 0`, so `P(z) = al R(z)^5` (program, `evaluating_P_at_a_zero_gives_al`). Since `P ≡ 0`,
`P(z) = 0`; `R(z) ≠ 0` (Step 0) and `k'` is a field, so `al = 0`
(program, `nonzero_factor_cancellation`). Equivalently, `P = G·Q0` after `al = 0`.

**Step 3, `be = 0`.** Differentiate `P = G·Q0`: `dP = G'·Q0 + G·Q0'`, so at the root `z`,
`dP(z) = G'(z)·Q0(z)`. The program checks `Q0(z) = -be a R(z)^3 G'(z)`
(`evaluating_Q0_at_a_zero_gives_be`, via `W(z) = -R(z) G'(z)`, program
`W_at_a_zero_is_minus_R_G_prime`) and `dP(z) = 5 R(z)^4 (2z) al + a W(z) R(z)^2 G'(z) be`
(`derivative_of_P_at_a_zero_gives_be`). Since `P ≡ 0` and `char k ≠ 2`, `dP ≡ 0`, so `dP(z) = 0`.
With `al = 0`, `0 = dP(z) = a W(z) R(z)^2 G'(z) be`, and `W(z) = -R(z) G'(z)`, so
`0 = -a R(z)^3 G'(z)^2 be`. The factors `a` ((H1)), `R(z)` (Step 0), `G'(z)` (Step 0) are nonzero,
so `be = 0`.

**Step 4, `c0 = ga = 0`.** Now `al = be = 0`, so the identity reads `ga f0 = c0`. The program
checks the clearing `R^3(ga f0 - c0) = -2 ga a u - c0 R^3` (`radial_clearing`) and the exact identity
`-2 a u = (a/4)(2u)^3 - 2 a u R(u)` (`radial_function_has_an_exact_cubic_pole_at_i`). So
`P = G^3(-2 ga a u - c0 R^3)` (program, `cofactor_after_be_zero`). Since `G ≠ 0` and `k[u]` is a
domain, `-2 ga a u - c0 R(u)^3 ≡ 0`:
at `u = 0`, `R(0) = 1`, giving `-c0 = 0`, so `c0 = 0`;
then at `u = 1`, `R(1) = 2`, giving `-2 ga a = 0`, and `a ≠ 0`, `2 ≠ 0`, so `ga = 0`. QED.

Every division in Steps 0 to 4 is by `2` or by `a, A, R(z), G'(z)`, all units in an odd
characteristic outside `B(A)`; no step divides by `3` or a higher factorial. **This is why the
comparison transfers as soon as `p` is odd.**

## 3. The four exceptional quantities, explicitly

The task names four quantities whose reduction must be a unit mod `p`:

* **(U1) the cubic coefficient** `c3 = R(z)^2/G'(z)^3`. `R(z) ≠ 0` (Step 0) and
  `G'(z)^2 = 4(A^2+J^2) ≠ 0` (Step 0, (H3)), so `c3 ≠ 0`. Program:
  `the_pole_factors_are_units`, `r^2/g^3 ≠ 0`.
* **(U2) the double coefficient** `c2 = -a/G'(z)`. `a ≠ 0` ((H1)) and `G'(z) ≠ 0` (Step 0), so
  `c2 ≠ 0`. Program: same theorem, `-a/g ≠ 0`.
* **(U3) the critical-pole coefficient** `a/4` at `u = ±i`. `a ≠ 0` and `4 ≠ 0` (`p ≠ 2`), so
  `a/4 ≠ 0`. Program: same theorem, `a/4 ≠ 0`; the exact `(u-i)^-3` coefficient is the identity
  `radial_function_has_an_exact_cubic_pole_at_i`.
* **(U4) the "minor of the derivative list".** By the derivative form (J3) `M` has rank 3 over
  `k`; therefore the `3×3` minors of `M` do not all vanish, and **some** `3×3` minor is a unit.
  Which one depends on the datum: no single *formula* is a unit for every admissible datum. The
  lowest-order minor, on orders `(1,2,3)`, is
  `Δ_{123} = -384 a^2 (5 A^6 - 5 A^4 J^2 - 21 A^2 J^4 - 24 J^6)/A^{10}` (an exact sympy run,
  evidence only); it vanishes whenever `5 - 5s - 21s^2 - 24s^3 = 0` with `s = (J/A)^2`. That cubic
  has its only real root `s ≈ 0.3374206553 ∈ (0,1)`, so with `A = 1`, `J = √s`, `a ≠ 0` the datum
  is admissible (`a, A, A^2+J^2 ≠ 0`) and `Δ_{123} = 0`. A finite check of all 220 `3×3` minors
  (evidence, not a proof) finds that each carries a nonconstant factor vanishing somewhere on the
  admissible locus, so no fixed minor is universally nonzero; the honest object is the whole ideal
  of `3×3` minors, whose common zero set is empty on the admissible locus by the derivative form.
  For a fixed datum the conclusion "some `3×3` minor is a unit" is exactly the `F_p` rank-3
  statement of section 5. The program checks the concrete specialisation to `-1920 a^2/A^4` at
  `J = 0` (`one_derivative_minor_is_a_unit_at_J_zero`). At the exact `Sigma_l` launch of the core
  (`A = 3/10`, `J = -i/2`, `i^2 = -1`, `a ≠ 0`) the same `(1,2,3)` minor is
  `-115475200000 a^2/6561 ≠ 0` (exact Gaussian-rational computation, evidence: the bracket
  `5A^6-5A^4J^2-21A^2J^4-24J^6 = 54129/200000` is nonzero there, so the formula above gives a
  nonzero minor). So at the physical launch the chosen minor is a unit at every odd prime outside
  its own finite bad set.

## 4. The bad set `B(A)`

Let `K` be the number field of the arc, with data `a, A ∈ K^{×}`, `J ∈ K`, `A^2+J^2 ≠ 0`. A rational
prime `p` is in the **geometric** bad set `B_geom(A)` iff any of: `p = 2`; `p` divides one of the
norms `N_{K/Q}(a)`, `N_{K/Q}(A)`, `N_{K/Q}(A^2+J^2)`; `p` ramifies in `K/Q`; or `p` is not a
selected prime for the arc (some denominator of the arc data is not a unit at the prime over `p`).
Each condition is a fixed algebraic datum of the arc, so `B_geom(A)` is finite and depends only on
the arc and its derivative list, not on any index `j`. For `p ∉ B_geom(A)`: `a, A, A^2+J^2` reduce
to nonzero and `p` is odd, so **Lemma K5(i)_{F_p} holds by section 2** — no rank condition on
minors needs to enter `B(A)`, because section 2 proves the comparison directly. The two remaining
factors of U1, `G'(z)` and `R(z)`, reduce to units as well: `G'(z)^2 = 4(A^2+J^2)` is a unit, and
`R(z) = 2(A+Jz)/A` with `(A+Jz)(A+Jz') = A^2+J^2` at the two roots `z, z'` of `G` (`z + z' = 2J/A`,
`z z' = -1`; program, `R_at_a_root_is_two_A_plus_Ju_over_A` and
`conjugate_roots_product_is_A_squared_plus_J_squared`), so a prime dividing the norm of `R(z)`
divides `N(A)`, `N(A^2+J^2)` or `2`, all excluded. This closes the reduction gap: `R(z) ≠ 0` in `K`
alone does not make it a unit mod `p`, and this norm identity is what does.

**Theorem (F_p form, sharp).** For every **odd** prime `p ∉ B_geom(A)`, over the residue field `k`
of `K` at a prime over `p` (a field of characteristic `p ≥ 3`), the identity `al f3 + be f1 + ga f0
= c0` forces `al = be = ga = c0 = 0`. The lemma is proved directly over such a field — section 2
uses only (H1) to (H3) and `char ≠ 2` — so this is the F_p contradiction the descent uses: with `al`
or `be` a unit, `Sigma` is not an exception.

## 5. The derivative-list form and the precise `p > 12` obstruction

The derivative form (J3) uses `m!` a unit for `m ≤ 12`, so it needs `p > 12`. This is **not a loose
bound**: at `p = 5` the inference "12 derivative conditions imply constancy" **fails**. Concretely,
with `a = A = J = 1` the kernel of the `12 × 3` matrix `M` mod 5 is spanned by
`(al, be, ga) = (0, 1, 1)` (an exact computation, evidence: a mod-5 rank computation, not a rank
over `Q`), so `M` mod 5 has rank **2**, not 3; `h = f1 + f0` has all derivatives of orders `1` to
`12` zero mod 5 yet is not constant. (The datum has `A^2 ≡ J^2 (mod 5)`, admissible since
`A^2+J^2 ≡ 2 ≠ 0`.)

The general reason a small prime can fail: in characteristic `p` the monomial `u^p` has all
derivatives of order `< p` zero, which a degree-≤12 clearing cannot see, and the `m`-th Taylor row
is `m!` times the `m`-th coefficient, so **no Taylor list at any length** can see a coefficient of
order `≥ p`. So the honest hypothesis for the derivative-list method is `p > 12`, and the finite
list `1..12` is the sharp length for this datum (degree-12 clearing). **The comparison itself does
not have this obstruction**: section 2 proves the four active functions independent modulo
constants at **every** prime `p ≥ 3` (exact mod-p evidence: the `13 × 4` coefficient matrix of the
four active terms `al R^5`, `be aWR^2G`, `-2 ga a u G^3`, `-c0 R^3G^3` has rank 4 at
`p = 3, 5, 7, 11, 13, 17`). For the actual descent `p ≤ 12` costs nothing, since the selected
primes are arbitrarily large.

**Corrected bad set for the derivative form.** The rank-3 form additionally excludes the primes
dividing the norm of a fixed nonzero `3×3` minor `delta` of `M`: `B_der(A) = B_geom(A) ∪ {p ≤ 12} ∪
{p : p | N(delta)}`. The rank is a polynomial function of the entries, `delta ≠ 0` over `K`, and `p
∤ N(delta)` keeps it nonzero. This is the descent's `(E_p)` set, not the comparison's set.

## 6. Interface: the quantifier (J4), the Sigma reduction, the tie sign, the nonzero scalars

The descent of notes 125/126 produces, for a sequence of members `S_j`, finite row equations
`(E_p): M_p s_p = 0` whose columns are finite derivative lists of the present functions and whose
scalar vector contains `al, be, ga`. Section 5 gives the rank-3 conclusion for `f3, f1, f0` at
every prime outside `B_der(A)`.

* **(Q-fixed).** The arc is fixed *before* the selected prime. This is supplied by
  [h4-k5-tie-arc-before-prime](h4-k5-tie-arc-before-prime.md) (its statements 1 to 3: one algebraic
  arc `A` over one number field `K`, one finite derivative list, a fixed finite `B(A)`, and a
  selected prime `p* ∉ B(A)` from the infinitude of selected primes) and argued independently by
  [h4-k5-tie-qfixed-quantifier](h4-k5-tie-qfixed-quantifier.md), which shows the descent's
  construction is prime-free and that the `p`-dependent degree `b(2p+2+3j)+μ` of note 181 section 2
  is the **read-off** index, not the truncation. **Both leaves are themselves conditional and
  neither is closed**: `arc-before-prime` carries read joins `J4a`, `J4b`, `J4c`; `qfixed-quantifier`
  carries `J4a`, `J4c` and the open apsidal-descent residual `J4ap` (note 187's family is apsidal,
  `w = 0`, while note 125 (1) assumes `w ≥ √K > 0`, so the note-125/126 descent does not literally
  produce the arc and an adapted apsidal descent is unwritten). So `(Q-fixed)` is an **interface
  read**, not a step of this leaf. The only number theory it needs is that a fixed finite `B(A)` is
  finite and the selected primes are infinite; no fact about Wieferich primes is used. **This
  leaf's transfer is independent of this step**: it gives rank 3 for any fixed field and datum, and
  `(Q-fixed)` is the separate assertion that the descent hands it one.
* **(Q-circular), the alternative this leaf does not rest on and does not claim.** If the arc
  depended on `p_j`, `B(A_j)` would move, and one would need the `(Q-bound)` alternative 2 of
  [h4-k5-tie-qfixed-quantifier](h4-k5-tie-qfixed-quantifier.md): `B(A_j) ⊆ {p ≤ P(S_j)}` with `P`
  polynomial in the launch data. That leaf states `(Q-bound)` exactly and **refutes it as a no-go**:
  in the only reading in which the arc depends on `q_j`, the moving bad set `B(A_{q_j})` contains
  `q_j` itself (its §5), so no polynomial `P` can suffice. This leaf proves neither `(Q-fixed)` nor
  `(Q-bound)` and does not need either; its transfer holds for any fixed datum.
* **Nonzero row and `B_1` scalars (join 7).** That at least one of the row-one/row-two scalars
  `c1, c2` is nonzero, so that `al` or `be` is a unit when a row survives, and that the H773 `B_1`
  scalar is a fixed nonzero algebraic number, is read from
  [h4-k5-tie-nonzero-scalars-outside-ba](h4-k5-tie-nonzero-scalars-outside-ba.md) (its `(A)`, `(A′)`),
  which itself carries two named `sorry` and read joins. It is the input that turns the rank-3
  transfer into a contradiction when a row survives; the transfer itself does not depend on it.
* **Sigma reduction (join 5).** On `Sigma`, `C = A`, `D = -J`, so `F = G`; the five active
  functions collapse to the three `f3, f1, f0` (determinantal leaf section 7). This leaf works
  directly in that collapsed (one-quadratic) form, the setting the task names. The reduction itself
  is read.
* **Tie sign (join 6).** `J_{-p} = J_p` on `Sigma`, rows one, two and radial **double**
  (`e1=e2=e3=2`), from the reality-parity and single-convention leaves. The transfer does not depend
  on it.

## 7. Radial column, `N1 = 0`, Wieferich; and the two refutations

* **Radial column, present-at-5-or-absent.** The scalar of `f0` mod `p` is `κ_p e_1(t^p)`
  ([h4-k5-tie-radial-column-dichotomy](h4-k5-tie-radial-column-dichotomy.md),
  [r3-k5-tie-wieferich-per-prime-audit](r3-k5-tie-wieferich-per-prime-audit.md), read): present at
  difference exactly 5 with a nonzero scalar, or absent below `5 + p/l`, per prime. The transfer
  holds in **both** cases: when `f0` is present it is an extra column that helps (Steps 2 and 4
  already show a nonzero radial scalar alone is impossible), and when it is absent the remaining two
  functions `f3, f1` are still independent (Step 2 on `al`, Step 3 on `be`). No step needs `f0`
  nonzero.
* **`N1 = 0` and Wieferich.** `N1 = 0` makes the radial scalar vanish at every prime (the absent
  case); the Wieferich primes are exactly some primes where it vanishes for `N1 ≠ 0`. Both are the
  absent case. **No statement about infinitude of non-Wieferich primes is used.**
* **Refutation 1.** "The radial scalar `c_+ - c_-` is nonzero at all large primes" is **false**;
  mod `p` it is `κ_p e_1(t^p)`, present at difference 5 or absent below `5+p/l`. **Consequence:**
  the transfer must be stated so the radial column is optional; sections 2 and 7 do, and the rank-3
  statement is `f3, f1`-driven.
* **Refutation 2.** "Order seven on `U_b` is empty" is **false** (`O7` exists at `Δ = 7`, pole 5),
  and the order-ten row is **not** the leading obstruction. **Consequence:** the transfer is a
  statement about the leading three functions on `Sigma`; it does not reach the `O7`/`Q10` rows,
  which need the next jet. `U_b` stays open; this leaf does not close it.

## 8. Degenerate launches (`U_a`, `U_b`, `U_c`) — addressed, not discarded

The transfer is stated for the nondegenerate one-quadratic data: (H1) `a ≠ 0`, (H2) `A ≠ 0`, (H3)
`A^2+J^2 ≠ 0`, and `p ∉ B_geom(A)`. The three degenerate launch families are **not** covered and
are kept open, not dropped:

* **`U_a` (`nl → 0`, with the `A'` and `c_- = -c_+(1+O(nl))` residues).** Note 187's hypotheses
  bound `|nl|` below, so `U_a` is outside them. The transfer's own hypotheses can still hold on the
  merged `Sigma` quadratic, but it is silent about the launch geometry and supplies no uniformity.
  Open.
* **`U_b` (`n^2 = l^2`, `N2 = 0`).** Outside note 187's hypotheses; the order-six determinant
  `8 i nl (n^2-l^2)` is a different quantity from the four of section 3. The first surviving row is
  `O7`. Open.
* **`U_c` (low-spin plunge, `nl → 0`).** The quadratic rows lose their separating poles; the fate
  (CLEAR/HIT) is the open decision problem KM. Open.

The transfer does not implicitly assume `nl`, `n^2-l^2` nonzero (it works on `G = F`), but it also
does not supply the launch-uniformity these families need. The case work is
[h4-k5-tie-degenerate-launches-cover](h4-k5-tie-degenerate-launches-cover.md) (read; status
**reduced**): it shows `U_a` stops at `Sigma` (the quadratics merge, the rows add, the pole
comparison has nothing to compare — a hard boundary of the method), that the first surviving `U_b`
row is the difference-nine logarithm resting on the unwritten `K4`/`K5`, and that the `U_c` fate is
the open decision problem KM. None of the three is closed. Each is named with its pointer.

## 9. What is proved, and what is not

**Proved here (hand proof + program).**

* Lemma K5(i)_k over any field of characteristic `≠ 2` (Steps 0 to 4): complete, with `K` and `J2`
  the only unshown steps and every polynomial identity machine-checked.
* The sharpening: the pole comparison needs only `char ≠ 2`, and the F_p form holds at **every odd
  prime** outside `B_geom(A)` — no `p > 12`, no factorial.
* The four quantities: `c3, c2, a/4` are units outside `B(A)` as explicit products of nonzero
  factors; the fourth is the rank-3 property, equivalent to "some `3×3` minor is a unit", supplied
  at every admissible datum (and, as an exact computation, no fixed minor is universally nonzero).
* The hypothesis `p > 12` is necessary for the **derivative-list** method, with a concrete failure
  at `p = 5`; the comparison avoids it.
* The explicit bad sets `B_geom(A)` (section 4) and `B_der(A)` (section 5).
* The radial column is optional (covering `N1 = 0` and the Wieferich cases, section 7).
* Both refutations carried through to the shape of the statement.

**Not shown (named sorries / joins / open).**

* `K` — the vanishing principle (section 2, join 1); elementary but not machine-checkable (no
  series/limits in chemlean); named `sorry`.
* `J2` — one square root `tau` adjoined (section 2, join 2); named `sorry`.
* `J3` — the `12 × 3` Taylor matrix rank 3 over `K`, and rank 3 mod `p` outside `B_der` (section 5,
  i.e. `p > 12` **and** `p ∤ N(delta)` for a fixed nonzero minor); the descent's `(E_p)`, not the
  comparison; named `sorry`.
* `J4` — `(Q-fixed)`, the descent interface, read from the two dedicated leaves; both are
  themselves conditional (`J4a`, `J4b`, `J4c` read; the apsidal descent `J4ap` open). Named
  `sorry`. The `(Q-circular)` alternative is refuted as a no-go by the same leaf, and this leaf
  needs neither alternative.
* Joins 5, 6, 7 — the `Sigma` reduction, the tie sign, and the nonzero row/`B_1` scalars, all read.
* Join 8 — reduction of the `K(u)` identity to the residue field `k(u)` mod `p` (elementary, not
  machine-checked; overlaps the selected-prime interface).
* Degenerate launches `U_a, U_b, U_c` (section 8): open.

Under the strict rule this leaf is **not closed**: `J4` and the `Sigma`/tie/nonzero-scalar readings
remain, and `J3` is an open rephrasing. The characteristic-`p` transfer itself — the object the task
names — is supplied in full and is **sharper** than the previous attempt (every odd prime, not
`p > 12`).

## 10. Program and checks

`uv run chemlean three_bodies/leaves/h4-k5-tie-pole-comparison-fp.chem.py` →
`not finished (26 theorems; resting 4 on sorry, 17 on assumptions)`.
`uv run chemlean --sorries ...` lists exactly `K`, `J2`, `J3`, `J4 (Q-fixed)`.
`uv run ruff check ...` → `All checks passed!`; `uv run ruff format --check ...` → `1 file already
formatted`. The prover checks every polynomial identity (discriminant, no-zero-at-`±i`, local form,
the `W` identities, the explicit root and its values `G(z) = 0`, `G'(z) = -2 tau`,
`A^2 R(z) = 2 tau (tau + J)`, the root form `R(z) = 2(A+Jz)/A` and the conjugate product
`(A+Ju)(A+Ju') = A^2+J^2`), the two evaluation identities at `z`, the cofactor at `be = 0`, the
radial clearing and the exact cubic pole at `i`, the three unit products, the degree-12 clearing,
that every prime factor of `12!` is ≤ 12, and the concrete minor `-1920 a^2/A^4` at `J = 0`. The
`Δ_{123}` identity, the real root `s ≈ 0.3374`, the `p = 5` kernel `(0,1,1)`, and the rank-4
evidence at `p = 3, 5, 7, 11, 13, 17` are exact sympy computations kept out of the repo and marked
**evidence only**. I did not run the full test suite, repo-wide ruff, or `--sorries` on
`general_theorem.chem.py`. No other file was edited.
