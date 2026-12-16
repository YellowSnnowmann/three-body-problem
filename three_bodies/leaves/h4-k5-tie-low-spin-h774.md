# h4-k5-tie-low-spin-h774. The tie sign, the repair of note 187, and the low-spin launch U_c

Leaf `h4-k5-tie-low-spin-h774` (serves H77/H774 of [LEAF_B.md](../../LEAF_B.md);
kind reduction). Program: [h4-k5-tie-low-spin-h774.totum.py](h4-k5-tie-low-spin-h774.totum.py)
(19 theorems; `--sorries` lists 4, section 9).

**Status: reduced.** This is an honest reduction, not a proof. It does three things.

1. It states the tie sign in **one** convention and shows the two independent structural
   derivations of it agree (both give *doubling* on Sigma), with the exact joins each needs.
2. It carries the two round-2 refutations of note 187 to their consequences, and states the
   repair of note 187 that the k5/k9 rounds ask for. It does **not** discard the degenerate
   launches (U_a, U_b, U_c); they are named as the open cases they are.
3. It reduces the low-spin launch U_c to three named open statements — the Kepler-map
   decision problem KM, the kick remainder Rem, and a certified threshold P0 — and gives the
   H774 assembly, listing the note-185 barrier inputs as external H6 dependencies.

Nothing here proves the orbit claims. The U_c all-time dichotomy of H774 (hit, certified
positive-speed escape, or compact future, excluding the oscillatory alternative) is **not
proved**: it is the open KM. No float run is used as proof; the P0 numbers are evidence only.

## Joins made by reading (no program checks them; the program lists them as J1 to J5)

* **J1. The signed-term form and the merging on Sigma.** A signed term is
  `kappa_s (s i)^e D^m Phi_s(0)`, `e` divisions by the inner frequency `s p`, `m` real-time
  derivatives. On the symmetric set Sigma, `Phi_-(T) = Phi_+(-T)` for rows carrying `G_sigma`
  and `Phi_- = Phi_+` for rows that are functions of `R` only. Read from notes 129 (3), (4),
  130 sec 2, 181 sec 2, and leaf
  [r2-g6b-sigma-symmetric-set-classification](r2-g6b-sigma-symmetric-set-classification.md)
  sec 5 to 6 (its Theorem 1 is proved there). The row sums of note 127 that fix `e` are
  **only quoted** through note 181; that is the join J3 of
  [r3-k5-tie-single-convention-derivation](r3-k5-tie-single-convention-derivation.md).
* **J2. The fixed order-six term.** `T = [A p^2 + C m^2]/R^5` with `A = (N1 - i N2)/2`,
  `C = (N1 + i N2)/2`, `p = n(1-u^2)+2lu`, `m = n(1-u^2)-2lu`, `R = 1+u^2`. Read from note
  187 sec 4 and leaf [h77](h77-degenerate-apsidal-cases.md) join 3.
* **J3. The order-ten single tide.** `Q10+- = -4 n^4 N1` on `U_b`. Read from
  [r3-k9-uc-ub-order-ten-row-J5](r3-k9-uc-ub-order-ten-row-J5.md) and
  [r3-k5-tie-ub-excluded-by-hypothesis-and-order-ten](r3-k5-tie-ub-excluded-by-hypothesis-and-order-ten.md).
* **J4. The point-mass outer identities.** Note 95 sec 1: `G(m1+m2) = 1`, `K = 1+gamma`,
  `B = |V|^2/2 - K/R`, `P = S T/K`, `|Y x V|^2 = S T`. Read in
  [r2-g6b-low-spin-plunge-Uc](r2-g6b-low-spin-plunge-Uc.md) sec 1, not re-derived.
* **J5. The apsidal A identity and the note 100 input.** `Y = S N`, `V = z/r`, `r^2 = S`
  give `A = s N` exactly with `s = T/K - 1`; the alignment conclusion `k x A -> 0` in note
  100 sec 3 is the input. Read from [h774-apsidal-angle-contradiction](h774-apsidal-angle-contradiction.md).

## Sources and read status

| Source | Status |
| --- | --- |
| Notes 186 (sec 1, 4, 5, 8), 187 (sec 1 to 5) | read |
| [h77](h77-degenerate-apsidal-cases.md), [h774](h774-apsidal-angle-contradiction.md) | read |
| r3-k5 leaves: single-convention, reality-parity, n1-zero, wieferich, radial-scalar, pole-comparison, ub-excluded, cancel-branch, a-a-b1 | read |
| r3-k9 leaves: uc-near-exact-test, uc-kick-formula-and-sign | read |
| [r2-g6b-low-spin-plunge-Uc](r2-g6b-low-spin-plunge-Uc.md), [r2-g6b-sigma-symmetric-set-classification](r2-g6b-sigma-symmetric-set-classification.md) | read |
| Notes 129, 130, 181, 185, 100, 95 | read in part (through the leaves above) |
| Note 127 row sums, notes 124, 126 | **only quoted** through note 181/129; the tie sign does not rest on 127 |
| Murray and Dermott ch. 2; Arnold-Kozlov-Neishtadt; Heggie 1975; Roy and Haddow 2003 | **not read**; nothing rests on them |
| Wieferich primes (finiteness/infinitude), abc | open or quoted; **not used** |

## 1. The tie sign in one convention

Both round-3 derivations of the tie sign are conditional, and they agree. I state them in one
convention and say exactly what each needs.

**The convention.** Each signed term is `kappa_s Phi_s^(k)(0)`, `s = +-1` the sign of the
inner frequency, every derivative real time `d/dT`, and `kappa_s` the product of the division
factor `(-1/(s i))^e` with the row scalar. The chain-rule sign of "time replaced by `s` times
time" is not a second sign: it cancels the division sign when the term is written with
`Psi_s(T) = phi_s(s T)` (single-convention leaf sec 2 to 3, its program no sorry).

**The pair factor.** With `a = (-1)^e` and `b = (-1)^k`, the two signed terms sum to
`K X (1 + q a b)`, `q = S_-/S_+` the scalar ratio, `a b = (-1)^(e-k)`. On Sigma `q = 1`
(real scalars) and `e = k` (join J1), so `a b = 1` and the sum is `2 K X` — doubling, never
zero. Program: `sigma_pair_doubles_when_divisions_equal_derivatives`.

**The two derivations.**

* *Single convention (count).* With the count `n = k` read from note 129 (3), (4) and note
  181 sec 2, the ratio of the `s = -1` division factor to the `s = +1` one is `(-1)^n`, the
  derivative sign from `Phi_-(T) = Phi_+(-T)` is `(-1)^k`, and `n = k` makes the product `+1`.
  The one join is the count `n = k`. If `n = k + 1` (the naive "integral of a force" count),
  the rows would cancel. So the sign rests on the count, and the leaf says where it would flip.
* *Reality and parity.* Time reversal `T: (q,u,Y,V) -> (q,-u,Y,-V)` swaps the two Kepler
  frequencies. The clock `J` is `T`-even and `O(3)`-invariant (Lemma R, hand proof from joins
  T and K). Hence `J_{-p} = J_p o T` at every state (Theorem A). At a symmetric launch
  `T x0 = g x0`, so `J_{-p}(x0) = J_p(x0)`; reality makes `J_p(x0)` real; the pair sums to
  `2 J_p(x0)`. This needs **no** count and no reading of how `s` enters the multipliers. The
  parity is the `T`-parity `q_J = +1` of the quantity, not a function of `m` and the mode.
  Program: `even_rows_lose_nothing_that_was_nonzero` (the even-function cases) and
  `sigma_pair_doubles_when_divisions_equal_derivatives`.

**Verdict.** Rows 1, 2, radial, `A_a`, `B_1` and the order-six row all double on Sigma. The
two derivations are independent structural indications of the same fact, and they agree. This
is conditional: derivation 1 needs join J1 (the count `n = k`); derivation 2 needs joins T, K,
Id, I (row independence) and, for complex arcs, Witt. Neither is a program check.

## 2. The N1 = 0 case

With `N1 = 0` (so `N = (0, N2, n)`, `N2^2 = 1 - n^2`), join J2 gives `A = -i N2/2`,
`C = i N2/2 = -A`, and `|A|^2 = (1-n^2)/4 > 0`. Program:
`N1_zero_makes_C_minus_A_and_A_nonzero`.

**The fixed order-six term.** `A p^2 + C m^2 = A(p^2 - m^2) = 8 n l A u (1-u^2)`, a
polynomial identity. At `u = e i` (`e = +-1`), `1-u^2 = 2`, so the numerator is `16 e i n l A
= 8 n l N2 e`, real, and `R^5 = (u-i)^5 (u+i)^5` contributes `(2 e i)^5 = 32 i e`. The
coefficient of `(u - e i)^-5` is therefore `n l N2/(4 i)`, the **same at both critical
points**, and nonzero under the 187 hypotheses (`n l != 0`, `N2 != 0`). Program:
`fixed_term_factors_and_its_fifth_pole_coefficient`.

**Consequence.** The pole that kills the tie at order six is the order-five pole of the fixed
term. It does not use the radial scalar, so `c_+ - c_- = 0` (all primes when `N1 = 0`,
Wieferich primes otherwise) is harmless. This closes the `N1 = 0` half of the gap. One point
remains outside this case: for `N1 != 0` the tie-sign question of the sigma set is not touched
by the `N1 = 0` argument (r3-k5-tie-n1-zero-order-six-audit sec 9).

## 3. Wieferich and the per-prime dichotomy

The radial column's scalar mod the selected prime `p` is `kappa_p e_1(t^p)`, whose `t`-degrees
are multiples of `p` (r3-k5-tie-radial-scalar-frobenius-join, given its joins NF, OR, ID, AR,
W0). Writing `t`-degree 0 as difference 5, exactly one of two cases holds at the one prime `p`:

* **(a)** `kappa_p N_1 != 0`. The radial term is present at difference exactly 5.
* **(b)** `kappa_p N_1 = 0`. The series has no term below `t^p`, i.e. below difference
  `5 + p/l`, which is above 6 when `p > l` (program: `wieferich_dichotomy_first_difference`).

Case (b) contains `N1 = 0` at every prime and the Wieferich primes of the mass ratio when
`N1 != 0` (for `alpha = 1/3`, `p = 1093`). So the claim "`c_+ - c_-` is nonzero at all large
primes" is **false**, and note 187 survives because it works **one prime at a time**. No fact
about the infinitude of Wieferich or non-Wieferich primes is needed. The genuine open step is
J4, the order of choosing the arc and the prime (Q-fixed versus Q-circular): if the arc is
chosen after `p`, "`p` not in the bad set `B(A_j)`" does not follow from the infinitude of
primes (r3-k5-tie-wieferich-per-prime-audit sec 5). Nothing here proves J4.

**The radial term is a possibly zero multiple of `phi = a(1/R)'/R`.** Program:
`radial_term_is_a_possibly_zero_multiple_of_phi` (its content is only that dropping a column
shrinks an admissible span). Note 187 section 4 must be reworded to say "a multiple, possibly
zero, of `phi`" (r3-k5-tie-n1-zero-order-six-audit sec 9).

## 4. Pole comparison on `G = F`

On Sigma the two quadratics coincide (`F = G`), and the identity of note 187 sec 3 becomes
`e1 c1 f3 + e2 c2 f1 + e3 c3 f0 = const` with `f3 = R^2/G^3`, `f1 = (a/R)(R/G)'`,
`f0 = a(1/R)'/R`. The complete characteristic-0 hand proof (r3-k5-tie-pole-comparison-on-G-eq-F
part (i), the programs shows every polynomial step) is:

* `G` has two simple zeros, none at `u = +-i` (from `G(i)G(-i) = 4(A^2+J^2) != 0`).
* At a zero `z` of `G`, `f3` has a cubic pole with coefficient `R(z)^2/G'(z)^3 != 0`, forcing
  `e1 c1 = 0`; then `f1` has a double pole with coefficient `-a/G'(z) != 0`, forcing `e2 c2 =
  0`; and at `u = i`, `f0` has a cubic pole with coefficient `a/4 != 0`, forcing `e3 c3 = 0`.
* Hence `al = be = ga = 0` and `const = 0`. If `e1 c1 != 0` or `e2 c2 != 0`, the identity is
  impossible: **Sigma is not an exception to note 187.**

The tie patterns are `(e1,e2)` in `{0,2}^2`. `(2,2)` is decisive because `c1, c2` are not both
zero (note 181, only quoted here). `(0,0)` — both rows cancel — is the only pattern in which
rows 1 and 2 give nothing whatever the scalars are; then only the radial row remains.

**The order-six pole is not independent of the tie (refutation).** If the true count has `e-m`
odd for the notes' list, rows 1, 2, radial, `A_a`, `B_a` and the order-six row cancel
**together**; a partial cancel needs a different parity for the order-six row, which the notes
do not give. In the cancel reading the order-six coefficient is `16 i A n l = 0` on Sigma
(since `nl = 0`), not `8 A (n^2-l^2)`. So the value `8 A (n^2-l^2)` holds only in the doubling
convention. Program: `the_cancel_branch_kills_every_listed_row_together`,
`order_six_pole_sum_and_difference`.

## 5. The two refutations of note 187, carried to their consequences

**Refutation R1 (round 2).** "`c_+ - c_-` is nonzero at all sufficiently large selected
primes" is false; the radial scalar vanishes at Wieferich primes and, when `N1 = 0`, at every
prime. **Consequence.** Note 187 must be read as a **per-prime** dichotomy (section 3). The
replacement text is written out in r3-k5-tie-wieferich-per-prime-audit sec 6. The one open
quantifier step is J4.

**Refutation R2 (round 2).** The quantitative `U_b` bound `max(|P+|,|P-|) >= c(mu)` on a
region reaching `U_b` is false, at the witness `n = l = 3/5`, `N = (4/5,0,3/5)`.
**Consequences.** (i) `U_b = {n^2 = l^2, N2 = 0}` is **outside** note 187's hypotheses (it has
`x = n^2-l^2 = 0`), so the order-seven emptiness claim is irrelevant to 187; on 187's family
`max(|P+|,|P-|) >= min(m_x, 2 m_y)^2/2`. (ii) "Order seven is empty on `U_b`" is itself
**stale**: the third pass finds `O7 = (r=2, L=p-1, loss=0, x=0, d=0)` at difference 7 with pole
5 (H-ROUND3 sec k9). (iii) The order-ten single tide is correct algebra (`Q10+- = -4 n^4 N1`
on `U_b`, program: `order_ten_single_tide_on_U_b`) but is **not** the leading obstruction: at
its `t`-degree the order-seven equation for `j+1` comes first, so the parent `U_b` case stays
**open**. These are recorded, not discarded.

**Refutation R3 (this leaf, from section 4).** The order-six pole coefficient is **not**
independent of the tie. **Consequence.** A split ("rows 1 and 2 cancel but the order-six term
survives") is not available; the cancel branch empties the notes' list through difference 6,
and the repair would need the first survivor at difference at least 7
(r3-k5-tie-cancel-branch-next-order, whose S_count and S_next are open).

**Refutation R4 (round 3, k9).** The unconditional "`R <= S^c` under NOHIT" is false on
`U_c`-mid, conditional on the kick lemma H and Rem (section 6). **Consequence.** H774 cannot
claim an all-time diameter bound on `U_c`; the correct statement is the return-map dichotomy
KM (section 6).

## 6. The low-spin launch U_c, at the level H77 requires

**The regime.** `U_c = {Y.V = 0, S T <= C0 (ln S)^(2/3)}`. The third body starts at rest-like
speed at apocentre `S` and has pericentre `r_p = S T/(2K-T) = O((ln S)^(2/3))`; it returns
after `t1 ~ S^(3/2)`. The tidal barrier needs `p -> 0` and a hierarchy at pericentre, neither
of which holds, so notes 185 to 187 do not reach `U_c`. Program:
`low_spin_plunge_point_mass_identities` (the point-mass identities `B = -K/(2a)`,
`r_p = ST/(2K-T)`, semilatus `= ST/K`, flyby time `= O(P^(3/2))`) and
`low_spin_total_spin_is_bounded_by_the_inner_semi_major_axis` (`L = s0 + rho h`, so `L` is
`O(1)` up to `(ln S)^(1/3)`, not `rho H` with `p -> 0`).

**What is available (the exact test).** By r3-k9-uc-uc-near-exact-test-and-statement, for a
rational launch in its class `Lambda` and the rational horizon `N = O(S^(3/2))`:

* `HIT(N) = HIT1` is decided **off the exceptional set** `X = {min d_ij = 1}` by two certified
  searches (a rounded Euler polygon with a proved Gronwall error bound, plus a bootstrap). The
  textbook Taylor cost bound is used only for the cost claim.
* The same run finds the first return to the apocentre section Sigma with its exit state `z_1`
  enclosed to any precision (off a second exceptional set `X'` where `Y.V` has a double zero).

**The open core (this is what stops H774).** The claim of H774 — that iterating the apocentre
return map `Phi` gives a hit, or a certified positive-speed escape, or a compact future,
**excluding the oscillatory fourth alternative** — is the decision problem KM
(`kepler_map_decision_is_open`). KM is open. The near-exact-test leaf shows (b) "no hit in the
window gives S1 or S2" is **false as worded**: (1) a finite window says nothing about later
times; (2) the dichotomy is not exhaustive — orbits with `limsup R = infinity`, `liminf R`
finite are neither compact nor escaping; (3) the state at time `N` need not be at an
apocentre. So `U_c` is **not** closed, and the oscillatory alternative is **not** excluded.

**The kick route (the other handle) is open too.** If `f` (the inner-phase dependence of the
kick) changes sign, the intermediate value theorem gives launches with `B' in (-S^(-c), 0)` for
any fixed `c`, and the third body reaches `R >= S^c`. This needs (i) a **lower** bound on the
kick amplitude with the **exact** exponent `exp(-n P^(3/2)/(3 sqrt K))` and a remainder smaller
than the first term by a relative `o(1)` — this is (Rem)
(`kick_remainder_has_the_same_exponent`) — and (ii) the sign change. First-order asymptotics
alone do not suffice: every algebraic term of the expansion is larger than the answer. The
**induced-eccentricity circular case** (`Y_1 = 0` at first order) has the same exponent through
the tide-induced eccentricity and is part of (Rem). The float runs of
[r2-g6b-low-spin-plunge-Uc](r2-g6b-low-spin-plunge-Uc.md) sec 8 are evidence only.

**The threshold P0 is not certified.** `U_c` splits at `P0`, which is a function
`P0(mu, S, sense)` of the inner floor margin `mu` and of the prograde/retrograde sense, **not** a
fixed constant; the only numbers are float evidence (about 11.9 to 12.3 prograde, at most 5
retrograde). No certified `P0` with error bounds exists (`certified_P0_threshold_is_open`).

**The degenerate launches are kept, not discarded.**

* *Grazing* (least distance exactly one) and *tangent section returns* (`Y.V` a double zero):
  on `X` and `X'` neither search ends. This is the usual open/closed line; whether a rational
  launch grazes is open (and may be false).
* *Circular inner pair*: the first-order `k = 1` Hansen coefficient vanishes; the kick survives
  through the induced eccentricity (part of Rem).
* *Prograde/retrograde thresholds*: the dominant harmonic `k = +1` and `k = -1` swap; `P0`
  depends on the sense.
* `U_a` (`nl -> 0`), `U_b` order ten, `Sigma`, and the near-coincident quadratics remain open;
  the missing inputs (`A'`, the quantifiers J4/ID) are named where they occur.

## 7. H774: the assembly, and the two signs

Assuming the open inputs of section 6 (the HIT/CLEAR test; KM decides the returns; positive
sign; Rem), the assembly is:

* **Exact `A = s N`.** For an apsidal launch `w = 0`, `A = s N` exactly with `s = T/K - 1`, and
  `A.N = T/K - 1` from `|N x z|^2 = |z|^2 - (N.z)^2`. Program:
  `lagrange_identity_for_the_outer_spin`. The launch bound `|B_physical| <= eta p^2` alone gives
  `|s-1| <= 8 eta/mu`, so `s -> +1` (h774-apsidal-angle-contradiction sec 2).
* **Alignment defect.** With `k = (n, l, c)` in `(N, P, N x P)` and `A = s N`,
  `|k x A|^2 = s^2 (1-n^2)`. From `|nl| >= c0` and `|n| <= 1`, `l^2 >= c0^2`, so
  `|k x A|^2 >= c0^2/4`, contradicting `k x A -> 0` (note 100 input). Program:
  `alignment_defect_has_a_fixed_lower_bound`.
* **Two signs.** Negative sign: `t_launch` below `-h_*` gives a positive limiting outer speed
  (permanent departure). Positive sign: `t_launch >= S^(-m)` exceeds the exponential cutoff
  and the barrier gives `R <= C' S^(m+1)`. Program:
  `launch_binding_is_positive_and_factors_at_the_endpoints` (`K D = rho T (K-T/2) + ...,`
  zero only at the degenerate endpoints `T = 0` and `T = 2K`), and
  `power_margin_carries_to_a_diameter_bound` (exponent arithmetic `a S^(3/2) >> m ln S`).
* **Search termination unpromised.** With the extra launch bound `|B_physical| <= eta p^2`, note
  187 sec 5 argues that at least one of the hit and positive-speed searches terminates on the
  stated family (the threshold `S` is ineffective). That argument is by hand and rests on the
  note 100 input; it is stated here, not re-proved.
* **Exact spin tracking and the distance floor** on the surviving bounded set are open
  (`exact_spin_tracking_and_distance_floor_are_open`).

## 8. External H6 dependencies (the note 185 barrier inputs)

The H774 positive-sign step uses the barrier of note 185 as an **external dependency**. These
inputs are **not proved here** and belong to H6:

* the corrected binding coordinate `t` and the drift estimate keeping `|t|` small on a
  polynomial angular window (`∫ H/R^2 dt` of order `p^-4`);
* the interval `[-h_*, 5 h_*]`, `h_* = exp(-a/p^3)`, whose crossing is forbidden;
* `t > 2d` giving `R <= C/(p^2 d)` (note 185 sec 6, note 186 sec 8);
* the angular drift confining the motion to less than `4 pi` in the changed clock for the
  negative sign (note 185 sec 7, note 186 sec 5).

H6 is itself open (H-ROUND3: none of k1 to k9 is closed; S4(EXCL) is unproved). So any H774
claim that uses the barrier is conditional on H6.

## 9. Checks

```sh
uv run totum three_bodies/leaves/h4-k5-tie-low-spin-h774.totum.py
uv run totum --sorries three_bodies/leaves/h4-k5-tie-low-spin-h774.totum.py
uv run ruff check three_bodies/leaves/h4-k5-tie-low-spin-h774.totum.py
uv run ruff format --check three_bodies/leaves/h4-k5-tie-low-spin-h774.totum.py
```

Results: `not finished (19 theorems; resting 4 on sorry, 15 on assumptions)`.
`--sorries` lists exactly four named steps: `kepler_map_decision_is_open`,
`kick_remainder_has_the_same_exponent`, `certified_P0_threshold_is_open`,
`exact_spin_tracking_and_distance_floor_are_open`. The 15 "on assumptions" are the `given`
identities, which carry the joins J1 to J5 above. `ruff check` and
`ruff format --check` both pass. I did not run the full test suite, `general_theorem.totum.py`,
or the repo-wide ruff, as instructed; those belong to the final judge. No float run was used
as proof.

## 10. What would close this leaf

A second agent, for strict closure, would need to:

1. Prove join J1 (the count `n = k`) from the note 127 sums, or prove the row-independence
   sorry I behind `J_-p = J_p`; then the tie sign is unconditional.
2. Prove J4 (arc fixed before prime, Q-fixed) and the mean-quadrupole ideal ID.
3. Prove (Rem), the real-orbit remainder with the exact exponent and a smaller prefactor,
   including the induced-eccentricity circular case.
4. Prove KM (or rule out the oscillatory alternative on `U_c`) and a certified `P0(mu,S,sense)`;
   then the U_c dichotomy of H774 follows.
5. Prove exact spin tracking and the distance floor on the surviving bounded set.
6. Discharge the H6 barrier inputs of section 8.

No `sorry` and no join made only by reading may remain. On that rule **this leaf is reduced,
not closed**: status `reduced`, `strict_closed = false`.
