# h4-k5-tie-nonzero-scalars-outside-ba (note 187 sec.3/4, notes 181 sec.2/5, 130 sec.2)

Discharges k5 obligation (5): "prove `S2` and `B_1`, and verify the cancelled a-a-b1 check". Serves
the repair of note 187 section 3 (H772) and section 4 (H773). Kind: computation.

**Status: proved-conditional.** The row multipliers (row one, row two in both normalisations) are
proved units by the program, and `S2` is proved as an explicit functional by a real remainder
computation. Four steps are named `sorry`: the structure of the `B_1` scalar, the identification of
row two with `B_1`, the absence of `A_a`, and the finite-Taylor expression of the functional. The
program [h4-k5-tie-nonzero-scalars-outside-ba.chem.py](h4-k5-tie-nonzero-scalars-outside-ba.chem.py)
passes 24 theorems; `--sorries` lists exactly four steps. `strict_closed` is false: the four reads,
one hand join (the disjunction of the remainder lemmas, section 4), and the read order-six assembly
(note 187 section 4) are not shown here.

## Result

Fix the apsidal family of note 187 section 1: `N, P` real orthonormal in the binary frame at launch,
`k` the unit normal, `n = k.N`, `l = k.P`, with `nl != 0` and `n^2 != l^2`. Put
`A = N.g_+ = (N1 - i N2)/2`, `C = N.g_- = (N1 + i N2)/2 = conj A`, both nonzero (`A != 0` because
`l != 0`). Let the descent produce an algebraic arc over a number field `K`, with the selected-prime
reduction of note 124 section 4. Write `delta_sigma = lambda + v_sigma > 0`, `0 < v_sigma <= infinity`.

**(A) The `B_1` leading scalar is `(multiplier 1/2) * (e.g_sigma)(0) * E_sigma-leading`, a fixed
nonzero algebraic number not containing `M_p/p`.** This is the note-130 (near-circular) reading.
Let `sigma` be a sign with finite `v_sigma`. The leading scalar of the row-two function
`B_0(R/G_sigma) = B_1` on the arc is the product of four pieces (J2): a unit `kappa` (the common
factors of note 129 (4)), `(e.g_sigma)^p` with constant term `(e.g_sigma)(0) = N.g_sigma = A_sigma`,
`E_sigma` with leading coefficient `rho_sigma`, and the multiplier `mult`. The multiplier is

    mult = M_(p-1) * [binom(2p-2, p-1)/p] * 2^(-(p-1)) * (p-1)/2 = 1 * (-1) * 1 * (-1/2) = 1/2 mod p,

because `M_(p-1) = 1` (Fermat), `binom(2p-2, p-1)/p = -1 mod p`, and `2^(p-1) = 1` (section 1). So

    c_{B,sigma} = kappa * (1/2) * A_sigma * rho_sigma,

a fixed nonzero algebraic number. It carries the Legendre moment `M_(p-1) = 1 mod p` and **not** the
mass quotient `M_p/p`. Hence there is a finite set `B(A)` of primes, depending only on the arc and
the derivative list, with `c_{B,sigma} != 0` in `F_p` for every selected prime `p` outside `B(A)`.
The remaining three pieces are nonzero: `kappa` is a unit for all large `p`; `A_sigma = N.g_sigma`
is a fixed nonzero algebraic number by the hand argument before (A); `rho_sigma != 0` because
`v_sigma` is finite.

**(A') The two row scalars of note 187 section 3 (the note-181, eccentric reading) are units times
`(e.g_sigma)^p`.** This is a *different scalar structure* from (A): the note-181 rows carry no
`E_sigma` factor and no `v_sigma` enters. The two readings therefore give different multipliers for
row two (`1/2` in (A), `-1` here); they are used in the disjoint eccentricity ranges of note 187
sections 3 and 4, so they are not two evaluations of one number. Either way the scalar is nonzero,
which is all the parent claim needs.

Row one is `R^2/G_sigma^3` and row two is
`B_0(R/G_sigma)`; by note 181 section 2 (J1) each row's scalar is its multiplier times
`G_sigma^p = (e.g_sigma)^p` and the common units of note 129 (4). The multipliers are units
(section 1): row one it is

    c m^2 d (1-rho)^2 (-2 rho)^(d-1) binom(2d, d)/2^d,   d = (p-1)/2, rho = -m_2/m_1,

and row two it is `M_(p-1) [binom(2p-2,p-1)/p] 2^(-(p-1)) = -1` (`kappa = 1`, no `E_sigma`), times
the fixed unit from note 181's one extra derivative. `(e.g_sigma)^p` reduces by Frobenius
to `(e.g_sigma)(t^p)`, whose constant term is `A_sigma = N.g_sigma != 0`; its remaining terms sit at
t-degree `>= p`, beyond the fixed difference. Therefore, at every selected prime outside `B(A)`,

* if row one occurs, its scalar `c1` is nonzero;
* if row two occurs, its scalar `c2` is nonzero;

and neither `c1` nor `c2` contains `E_sigma` or `M_p/p`. Note 181 section 5 (J1) says **at least one
of the first two rows must occur, with nonzero coefficient**; hence `c1, c2` are not both zero.

**(B) The pair `(c1, c2)` and the degenerate launches.** In the note-181/eccentric range of note 187
section 3, (A') gives `c1, c2` not both zero directly; no `v_sigma` and no `E_sigma` enters, so
`v_sigma = infinity` is not a case there. In the note-130/near-circular range of note 187 section 4
the quadratic rows are absent from the below-six list (note 187 section 4: only the radial
derivative, `A_a`, and `B_1`), so `c1` is not available. There the decisive nonzero input is the
`B_1` scalar (A) when `v_sigma` is finite. When `v_sigma = infinity` the `B_1` scalar vanishes
(`rho_sigma = 0`) and `B_1` is absent below six. **That case is still covered, by (D):** at order
six the unperturbed part of note 129 (4) contributes an unknown multiple of `1/R^3` plus the fixed
nonzero scalar `D` times the fixed function `T` (note 187 section 4, read; equivalently Lemma ORD of
[h4-k5-tie-nonzero-or-counterarc](h4-k5-tie-nonzero-or-counterarc.md)). The functional `L` of (D)
annihilates every lower function (radial, row one, row two, `1/R^3`, `A_a`, constants) and does not
annihilate `T`, so applying `L` to the tie gives `D * L(T) = 0` with `D != 0`, `L(T) != 0`, a
contradiction. Thus `v_sigma = infinity` is not discarded: it is decided by `S2`, not by a nonzero
row scalar. What this lemma does not do is supply a nonzero `c1, c2` in the near-circular range,
where those rows do not occur.

**Degenerate launches covered.** `N1 = 0`: `A_sigma = (N1 - sigma i N2)/2 = -sigma i N2/2` with
`N2^2 = 1 - n^2 >= l^2 > 0`, so `A_sigma != 0` still, and the multipliers involve neither `N1` nor
the Wieferich condition. Wieferich primes: both row multipliers use the multipole `p-1` and the
moment `M_(p-1)`, not the static tide `M_p`; section 1 checks at `p = 1093` (`alpha = 1/3`) that
`M_p/p = 0` while the row-two multiplier is still `1/2`, so a Wieferich prime does not zero either
row scalar. In the note-181 reading (A') there is no `E_sigma` and hence no `v_sigma`; in the
note-130 reading (A) the case `v_sigma = infinity` makes `rho_sigma = 0` and `B_1` absent, and is
decided at order six by `S2` (Result (B), section 4). The launch degeneracies `nl -> 0` (`U_a`) and
`n^2 = l^2` (`U_b`) are outside the hypotheses used here (`nl != 0`, `n^2 != l^2`) exactly as they
are outside note 187's family; they are treated by their own leaves and are not silently included.

**(C) No `A_a` below difference six.** The `A_a` scalar is `0 mod p` for every `a >= 1`, so the
`A_a` row has loss 1 and costs at least `2*2 + lambda*a + 3 = 7 + lambda*a > 6` above `2p + 3j`
[leaf [r3-k5-tie-a-a-b1](r3-k5-tie-a-a-b1-leading-scalars.md), cited; its program was re-run in this
pass and passes]. Hence no `A_a` occurs below difference six; below six the candidates are the
radial term and `B_1^+`, `B_1^-` (note 187 section 4, and (iii) of that leaf).

**(D) `S2`.** There is a functional `L`, a finite combination of Taylor derivatives at `u = 0` with
algebraic coefficients, that annihilates the whole lower pole span (the radial column, row one
`R^2/G_sigma^3`, row two `aW/(R G_sigma^2) = B_1`, `1/R^3`, every `A_a`, and the constants) and does
not annihilate the fixed order-six function `T = (A p(u)^2 + C m(u)^2)/R^5` (`p = n(1-u^2)+2lu`,
`m = n(1-u^2)-2lu`). It persists at every selected prime outside `B(A)` (section 4). This is what
decides the near-circular `v_sigma = infinity` case (Result (B)): applying `L` to the order-six tie
leaves `D * L(T) = 0`.

## Joins made by reading or by hand (no program checks these)

* **J1. The note 181 row table.** The functions and multipliers of note 181 section 2
  (`R^2/G_sigma^3`, `B_0(R/G_sigma)`, `B_0(1/R)`), and its section 5 ("at least one of the first two
  rows must occur, with nonzero coefficient"). Note 181 is **read**, not rederived.
* **J2. The structure of the `B_1` scalar.** The four pieces of note 130 section 2: the common unit
  factors of note 129 (4), `(e.g_sigma)^p`, `E_sigma`, and the multiplier. Note 130 section 2 is
  **read**. Sorry `b_one_scalar_structure_is_the_four_pieces`. The multiplier alone is rederived here
  (section 1).
* **J3. Row two is the `B_0(R/G_sigma)` function.** Row two of note 187 section 3 is
  `(a/R)(R/G_sigma)' = B_0(R/G_sigma)`, the same **function** as `B_1`; its **scalar** in the
  note-181 range is the (A') one, without `E_sigma`, and in the note-130 range is the (A) one, with
  `E_sigma`. Read. Sorry `row_two_is_the_b_one_row`.
* **J4. No `A_a`.** The `A_a` scalar is `0 mod p` for every `a >= 1` at every large selected prime
  [leaf r3-k5-tie-a-a-b1]. Sorry `no_a_a_contributes_below_six`.
* **J5. Geometric hypotheses and the quantifier.** That `A, C` are nonzero (`|A|^2 = (1-n^2)/4 > 0`
  since `l^2 <= 1-n^2`, `l != 0`); that `nl != 0` and `n^2 != l^2` hold; that the descent arc is
  algebraic over a number field with the note 124 section 4 reduction. The **quantifier** is
  `(Q-fixed)` of [r3-k5-tie-wieferich-per-prime-audit](r3-k5-tie-wieferich-per-prime-audit.md): the
  arc and the finite derivative list are fixed **before** the prime, so `B(A)` does not move with
  `p`. That leaf states `(Q-fixed)` is not proved from the descent; I use it as a hypothesis.
* **J6. `S2`'s finite-Taylor step.** Lemma 1 of leaf
  [h4-k5-tie-finite-laurent-cover](h4-k5-tie-finite-laurent-cover.md): the order-five functional at
  `u = +-i` is a finite combination `d0 + d1 D + d2 D^2` of Taylor derivatives at `u = 0`. Proved
  there; sorry `the_finite_taylor_step_for_L`.
* **J7. The disjunction of the remainder lemmas (hand).** Section 4 proves three separate lemmas:
  `E = 0 => A + C = 0`, `O = 0 => A - C = 0`, and `(A+C) + (A-C) = 2A != 0`. The prover does not
  chain these into the single statement "not `(E = 0 and O = 0)`"; that joining is by hand.
* **J8. The order-six assembly (read).** At difference six the tie is an unknown multiple of
  `1/R^3` plus the fixed nonzero scalar `D` times `T`, plus lower functions and constants
  (note 187 section 4; Lemma ORD of
  [h4-k5-tie-nonzero-or-counterarc](h4-k5-tie-nonzero-or-counterarc.md)). This is the list to which
  `S2` is applied. Read, not rederived here; it is used only to decide `v_sigma = infinity`.

## Sources

| Source | Status |
| --- | --- |
| Note 181 sections 2 and 5 (row table, independence) | read |
| Note 130 sections 1 to 3 (order table, loss count, `B_1` structure) | read; structure not rederived |
| Note 187 sections 1 to 4 | read |
| Note 129 sections 3 to 5 (formulas (3), (4); `M_l`, `M_p/p`) | read through the r2 leaf |
| Leaf [r2-g6b-cplus-minus-nonzero-A-a-B1](r2-g6b-cplus-minus-nonzero-A-a-B1.md) | read; multiplier `1/2`, formula (star) reused |
| Leaf [r2-g6b-phase-convention-N1-N2](r2-g6b-phase-convention-N1-N2.md) | read; `A = (N1-iN2)/2`, the pole pair |
| Leaf [r2-g6b-h772-disjoint-zero-pole-comparison](r2-g6b-h772-disjoint-zero-pole-comparison.md) | read; the degree-bound / jet method |
| Leaf [r3-k5-tie-a-a-b1-leading-scalars](r3-k5-tie-a-a-b1-leading-scalars.md) | read; re-run this pass, passes |
| Leaf [r3-k5-tie-pole-comparison-on-G-eq-F](r3-k5-tie-pole-comparison-on-G-eq-F.md) | read; the pole orders, `S1`/`S2` |
| Leaf [r3-k5-tie-wieferich-per-prime-audit](r3-k5-tie-wieferich-per-prime-audit.md) | read; the finite set `B(A)`, `(Q-fixed)` |
| Leaf [h4-k5-tie-finite-laurent-cover](h4-k5-tie-finite-laurent-cover.md) | read; Lemma 1 (J6) |
| Leaf [h4-k5-tie-nonzero-or-counterarc](h4-k5-tie-nonzero-or-counterarc.md) | read; the order-six assembly (J8), Lemma ORD |
| Note 124 section 4 (reduction to a prime field) | not read; used through note 129 |
| Kepler equation, Legendre polynomials, Poincare variables, Fermat, Lucas, `(x+y)^p = x^p+y^p` | textbook; used in place |
| Silverman (1988), infinitude of Wieferich or non-Wieferich primes | **quoted only; nothing rests on it** |

## 1. The two row multipliers (proved by the program)

**Row two (multiplier `1/2`).** By J2 the `B_1` scalar is a product of four pieces; the multiplier is

    mult = M_(p-1) * [binom(2p-2, p-1)/p] * 2^(-(p-1)) * kappa,     kappa = (p-1)/2.

* `M_(p-1) = alpha (-gamma)^(p-1) + gamma alpha^(p-1)`. By Fermat each power is `1`, so
  `M_(p-1) = alpha + gamma = 1 mod p` (`fermat_makes_the_legendre_moment_one`).
* `p` divides `binom(2p-2, p-1)` exactly once, cofactor `-1 mod p`
  (`top_legendre_coefficient_is_divisible_by_p_once`): write `(2p-2)! = (p-1)! p prod_(k=1)^(p-2)
  (p+k)` and `prod (p+k) = (p-2)! mod p`, then use Wilson on `(p-1)!` and `(p-2)!`.
* `2^(p-1) = 1` and `kappa = (p-1)/2 = -1/2 mod p`.

So `mult = 1 * (-1) * 1 * (-1/2) = 1/2 mod p` (`row_two_multiplier_is_a_unit_in_both_normalisations`,
checked at `p = 13, 101, 1009, 1093, 10007`, `alpha = 1/3`). With the eccentricity factor **absent**
(`kappa = 1`, the note 181 reading) the same product is `-1 mod p`. Both are units, so `mult != 0`.

**Row one.** Note 181 section 2's row-one multiplier (the cubic contribution from `U_2`) is

    c m^2 d (1-rho)^2 (-2 rho)^(d-1) binom(2d, d)/2^d,     d = (p-1)/2,  rho = -m_2/m_1.

With note 129's normalisation `m_1 = 1/3`, `m_2 = 2/3`, `c = m = 1` (`rho = -2`) every factor is a
unit: `d = -1/2`, `(1-rho)^2 = 9`, `(-2 rho)^(d-1) = 4^((p-3)/2) = +-1/4` (Euler), and
`binom(2d, d)/2^d = +-1` (Lucas). So the row-one multiplier is nonzero mod `p`
(`row_one_multiplier_is_a_unit_at_named_primes`).

**No `M_p/p` in either row.** The multipliers use the multipole `p-1`, whose Legendre moment is
`M_(p-1)`, not the static tide's `M_p`. The program checks that at the Wieferich prime `1093`
(`alpha = 1/3`) the mass quotient `M_p/p` is `0 mod p` while the row-two multiplier is still `1/2`,
i.e. the two are separate (`multiplier_separates_from_the_mass_quotient`). The `M_p/p` factor occurs
only in the **radial** scalar (formula (star) of the r2 leaf), not in either row.

**Nonvanishing (A).** The remaining three pieces of the `B_1` scalar are a unit `kappa` (nonzero for
all large `p`); `(e.g_sigma)^p` with constant term `A_sigma = N.g_sigma`, a fixed nonzero algebraic
number; and `E_sigma` with leading coefficient `rho_sigma`, nonzero when `v_sigma` is finite. Hence
`c_{B,sigma} = kappa (1/2) A_sigma rho_sigma` is a fixed nonzero algebraic number, nonzero in `F_p`
outside the finite set of primes dividing the denominators of `kappa, A_sigma, rho_sigma, 2`
(`a_fixed_nonzero_factor_times_a_unit_is_nonzero`).

**Degenerate launches.** `N1 = 0` gives `A_sigma = -sigma i N2/2` with `N2^2 = 1-n^2 >= l^2 > 0`, so
`A_sigma != 0` still. The multiplier formula involves neither `N1` nor the Wieferich condition. In
the note-181 reading (A') there is no `E_sigma` and hence no `v_sigma`; in the note-130 reading (A)
the case `v_sigma = infinity` makes `rho_sigma = 0` and `B_1` absent, and is decided at order six
by `S2` (Result (B), section 4), not by a nonzero row scalar. So the `N1 = 0` launches and the
Wieferich primes are covered, and the `v_sigma = infinity` launch is not discarded.

**Consequence (B).** In the note-181/eccentric range, by (A') at least one of `c1, c2` is nonzero
once a row occurs, and note 181 section 5 guarantees a row occurs; hence `c1, c2` are not both zero
at every selected prime outside `B(A)` (`c_one_c_two_not_both_zero`,
`the_second_row_scalar_alone_gives_the_pair_nonzero`, `the_first_row_scalar_alone_gives_the_pair_nonzero`).
In the note-130/near-circular range, `c2 = c_{B,sigma} != 0` at finite `v_sigma`; at
`v_sigma = infinity` the row is absent and the order-six `T` argument takes over (Result (B)).

What this does **not** settle. The pole comparison of note 187 section 3 is decisive only with the
parity verdict `(e1, e2) != (0, 0)`
([r2-g6b-sigma-symmetric-set-classification](r2-g6b-sigma-symmetric-set-classification.md)). This
leaf supplies the `c1, c2` input only.

## 2. Pole orders of the two quadratics (hand algebra, checked piecewise)

Work in `K(u)`. `R = 1+u^2`, `G = A(1-u^2) + 2Ju`, `W = R'G - RG' = 2uG - RG'`. Let `z` be a zero
of `G`.

* `G'(z)^2 = 4(A^2+J^2) != 0` (`a_zero_of_G_is_simple`); `G(u) = (u-z)(G'(z) - A(u-z))` at the zero
  (`local_form_at_a_zero_of_G`).
* `W = 2uG - RG' = 2Ju^2 + 4Au - 2J`, so at a zero of `G`, `W = -R G'`
  (`the_second_row_numerator_is_a_quadratic`). So `(a/R)(R/G)' = aW/(RG^2)` has pole order exactly 2
  at `z`, coefficient `-a/G'(z) != 0`.
* `-2 a u = (a/4)(2u)^3 - 2 a u R`, so the radial function `-2 a u/R^3` has, at `u = i`, coefficient
  `a/4 != 0` of `(u-i)^-3` (`the_radial_function_has_a_cubic_pole_at_i`).
* `p^2 - m^2 = 8 n l u (1-u^2)`, `p + m = 2 n (1-u^2)`, `p - m = 4 l u`
  (`the_fixed_term_numerator_separates`).

Reading the pole orders of `R^2/G^3`, the `B_1` rows, and `T` from these is a hand step (the pole
orders are those of note 187 section 3; S1 of the pole-comparison leaf).

## 3. No `A_a` below difference six (cited)

The `A_a` scalar is `0 mod p` for every `a >= 1` at every large selected prime [leaf
r3-k5-tie-a-a-b1]. That leaf shows the `r = 2` initial component is a sum of brackets, each
divisible by `p` for `a >= 1`, so the row has loss 1; count (2) of note 130 gives at least
`2*2 + lambda*a + 3 = 7 + lambda*a > 6` for `a >= 1`, `lambda > 0`. The `B_1` row is at difference
`5 + delta_sigma`; the radial at `5` or absent below `5 + p/l`. So below six only the radial term and
`B_1^+-` can occur (`no_a_a_contributes_below_six`). Those two never tie within one sign, so they are
independent modulo constants (pole orders 3 at `+-i` for the radial, 2 at the quadratic zeros for
`B_1`, disjoint zero sets).

**Verification of the cancelled check.** The a-a-b1 program was re-run in this pass:

    uv run chemlean three_bodies/leaves/r3-k5-tie-a-a-b1-leading-scalars.chem.py
    -> A_a scalar: K0 * (p/N) * [x^a y^p] W^N, divisible by p for a >= 1
       not finished (14 theorems; resting 2 on sorry, 9 on assumptions); EXIT=0

So the check passes; the claim remains conditional only through that leaf's own two read joins.

## 4. `S2`: the explicit functional `L`

The functional is the order-five Laurent coefficient at `u = +-i`:

    L_+-(f) = [coefficient of (u -+ i)^-5 in f] = [R^5 f](+-i) / (+-32 i).

**It kills the lower span.** Each lower-pole row has `R^5 f = R * h` (section 2 plus the factorisations
below), and `R(i) = R(-i) = 0`, so `[R^5 f](+-i) = 0` and `L_+-(f) = 0`:

    radial -2au/R^3 : R^5 f = -2 a u R^2           = R * (-2 a u R);
    row one R^2/G^3 : R^5 f = R^7 / G^3             = R * (R^6 / G^3);
    row two aW/(R G^2) : R^5 f = a W R^4 / G^2      = R * (a W R^3 / G^2);
    1/R^3           : R^5 f = R^2                   = R * R;
    1               : R^5 f = R^5                   = R * R^4;
    A_a R^(2a-2)/G^a: R^5 f = R^(2a+3)/G^a          = R * (R^(2a+2)/G^a).

Every factor `h` on the right is regular at `u = +-i`, because `G(+-i) != 0` (section 2, the tilt
argument). Checked as the polynomial factorisations `order_five_functional_kills_every_lower_row`
(numerator form, clearing `G^2` and `G^3`). A constant is killed because `L_+-(1)` is the
coefficient of `(u -+ i)^-5` in `1`, which is zero.

**It does not kill `T`.** Write `N = A p^2 + C m^2`, so `R^5 T = N`. Reducing `N` modulo `R = 1+u^2`:

    N = R * Q + (E + u O),
    Q = -(A+C)(3n^2-4l^2) - 4 n l (A-C) u + (A+C) n^2 u^2,
    E = 4 (A+C) (n^2 - l^2),    O = 8 n l (A-C).

(`the_numerator_remainder_modulo_R`, a polynomial identity.) The remainder `E + u O` has degree
`<= 1 < 2 = deg R`, so `R` divides `N` exactly when `E = O = 0`. Now

* `E = 0` with `n^2 != l^2` gives `A + C = 0`
  (`vanishing_first_remainder_coefficient_forces_the_sum_zero`);
* `O = 0` with `n l != 0` gives `A - C = 0`
  (`vanishing_second_remainder_coefficient_forces_the_difference_zero`);
* `(A+C) + (A-C) = 2 A != 0` when `A != 0`
  (`the_sum_and_difference_cannot_both_vanish_when_A_is_nonzero`).

So `E` and `O` are not both zero (J7, the hand join), and `R` does not divide `N`. Hence at least one
of `N(i)`, `N(-i)` is nonzero, and `T` is separated from the lower span by `span{L_+, L_-}` — a
functional in this two-dimensional span kills the whole lower span and is nonzero on `T`. Only the
**conjunction** is excluded: one of `N(i)`, `N(-i)` can vanish on its own. For instance
`n = 4/5`, `l = 12/25`, `N1 = 15`, `N2 = -8` gives `A = 15/2 + 4 i`, `C = 15/2 - 4 i`,
`N(i) = 0` and `N(-i) = 6144/125 != 0` (exact `Q(i)` arithmetic). So the claim is not that `T` has an
order-five pole at **both** critical points, only that it is not in the lower span at **one** of them,
which is all `S2` needs.

**Finite Taylor form and persistence.** By J6 (Lemma 1 of the finite-Laurent leaf), `L_+-` is a finite
combination of Taylor derivatives at `u = 0`. The coefficients of the jet map and the value `L(T)` are
fixed algebraic data of the arc, so they reduce to the same nonzero value at every selected prime
outside the finite set of primes dividing the relevant minors and `L(T)`. I did not enumerate which
minors appear, so the printed set `B(A)` is enlarged accordingly.

## 5. Program and checks

`uv run chemlean three_bodies/leaves/h4-k5-tie-nonzero-scalars-outside-ba.chem.py` passes 24
theorems: 4 rest on a named `sorry`, 10 on assumptions (the nonzero denominators they are given). It
reports "not finished" because of the sorries. `--sorries` lists exactly four:

* `row_two_is_the_b_one_row` (J3, read from notes 187 and 181);
* `b_one_scalar_structure_is_the_four_pieces` (J2, read from note 130 section 2);
* `no_a_a_contributes_below_six` (J4, leaf r3-k5-tie-a-a-b1);
* `the_finite_taylor_step_for_L` (J6, Lemma 1 of the finite-Laurent leaf).

`ruff check` on the program reports one `E741` (the name `l`, unavoidable in the notation, as in the
sibling leaves).

The two multipliers (`1/2` and `-1`), the binomial one-`p` divisibility, the separation from `M_p/p`
at the Wieferich prime, the simple zeros and pole orders of `G`, the order-five remainder of `N`, and
the non-vanishing of the remainder coefficients are proved by the prover, at named primes or over the
algebraic symbols. Those checks are the proof; the hand arguments above cover the general prime and
the reads. No float run is used.

## 6. Status table

| Claim | Verdict |
| --- | --- |
| `B_1` multiplier `= 1/2 mod p` (note-130 `kappa`), and `-1` (note-181 `kappa`) | **proved** (program at named primes; hand argument general) |
| `B_1` scalar `= kappa (1/2) A_sigma rho_sigma`, nonzero outside `B(A)` | **proved**, given J2, J5 |
| `B_1` scalar carries no `M_p/p` | **proved**, given J2 |
| note-181 rows one/two: unit multiplier times `(e.g_sigma)^p`, `A_sigma != 0`, so an occurring row has nonzero scalar | **proved**, given J1, J5 |
| `c2 != 0`, and `c1 != 0` whenever the row occurs; with note 181 sec.5, `c1, c2` not both zero outside `B(A)` | **proved**, given J1, J3, J5 |
| `v_sigma = infinity` near-circular case: `B_1` absent; decided by `S2` at order six | **proved**, given J6, J7 and the order-six assembly (read) |
| no `A_a` below difference six | **conditional** (leaf r3-k5-tie-a-a-b1, re-run and passing) |
| `S2` explicit, kills the whole lower span (incl. row one) and not `T`, persists mod `p` | **proved**, given J6, J7 |

## 7. What is open

* J2, J4, J6 are reads or named sorries. J4 is itself conditional on that leaf's two joins.
* J7 (the disjunction of the three remainder lemmas) is a hand join the prover does not make.
* The `(Q-fixed)` quantifier (J5) is a hypothesis; the Wieferich leaf shows the descent does not
  supply it.
* The parity verdict `(e1, e2)` that makes the pole comparison decisive is not decided here.
* The order-six assembly used for `v_sigma = infinity` (note 187 section 4) is read, not rederived.
* The exact minors whose nonvanishing defines `B(A)` are not enumerated.

I changed no other file.
