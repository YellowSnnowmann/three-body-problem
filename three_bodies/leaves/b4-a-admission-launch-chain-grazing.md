# b4-a-admission-launch-chain-grazing: L2 admission, the L3 chain, and the S1 grazing band

Integration leaf for node A. Carries the residuals **a-admission-r11** (L2 one-step launch
admission), **a-admission-r12** (L3 finite chain) and **a-admission-r13** (compact launch / one S1
excursion) of [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 2. It joins the three leaves
[r2-g4-ledger-L2](r2-g4-ledger-L2-launch-admission-from-enclosure.md),
[r2-g4-ledger-L3](r2-g4-ledger-L3-p1-launch-finite-chain.md) and
[s1-compact-launch-set](s1-compact-launch-set-interval-validation.md) into one procedure, corrects L2
to the point-enclosure radius `r = w + F (|rho(c)| + w) / tau`, proves **exact conditions for `A_u`
to be nonempty**, and types the three outcomes of one S1 excursion.

Program: [b4-a-admission-launch-chain-grazing.chem.py](b4-a-admission-launch-chain-grazing.chem.py).

## Status

**proved-conditional, with the grazing band reduced.** The exact parts are shown in the program
(33 theorems, 7 rest on named `sorry`). In particular the nonemptiness of `A_u` is proved exactly
(section 2), and the corrected L2 radius, the chain bookkeeping and the strict-excursion tests are
proved modulo the named `sorry`s of section 7. The **grazing band itself is not decided**: it is
reduced (section 5) to an exact, non-open equality predicate plus two named open statements. Nothing
here closes node A, decides a rational start, proves an infinite chain, or reaches T3.
**`strict_closed = false`.**

## Joins made by reading, and sources

No program checks these. The program checks scalar statements about the named quantities; that the
quantities are the flow quantities is read.

* **J-A.** `A_u` is **defined** here (section 2) as `{rho = 0, mu >= u}`. The repo defines no `A(x)`
  (same H-A join as L2). The five slots `j_0, j_ij, j_ik, j_jk, j_R` and the threshold `theta_R` are
  those of [s2-exit-margin-lipschitz](s2-exit-margin-lipschitz.md) as read in L2.
* **J-radius.** `w` is the L1 enclosure radius; `tau` is H-trans (`Y.V/|Y| >= tau > 0`); `F` is H-F
  (`|f| <= F`, L2 section 5); `r = w + F(|rho(c)|+w)/tau`. The scalar inflation identity and the
  radius bound are the program's section 1; that they describe the true crossing is L2 section 4.
* **J-label.** H-label (the far-body label is constant on the window) is what makes `rho = |Y| - S`
  `C^1` and the crossing time unique. Read from [s2-transversal-exit-section](s2-transversal-exit-section.md)
  Part C, as in L2.
* **J-chain.** "Entire past since launch" is the orbit on `[0, t_k]`; the chain induction is L3's
  hand proof (section 3). L1(c) is "no outward crossing of S strictly between consecutive witness
  times".
* **J-test.** `s0, Delta_s, eps_bar, g(d)` are the launch-test quantities of s1-compact; the strict
  admission "every gap stays `> d`" is s1-compact's corrected theorem.
* **J-scale.** The flow scaling `s_lam(q,v) = (lam q, lam^(-1/2) v)` and `mu(s_lam x) = lam mu(x)` are
  [c1-a4](c1-a4-tangency-class-has-no-open-certificate.md), quoted not re-derived.

| Source | Status |
| --- | --- |
| `LEAF_B.md` (A, S1, S2, R, M, P rows), `B-NONH-AUDIT.md` section 2, `leaves/README.md`, `ROUND2.md`, `CONTINUE.md` | read |
| `r2-g4-ledger-L2-launch-admission-from-enclosure.md` and `.chem.py` | read in full |
| `r2-g4-ledger-L3-p1-launch-finite-chain.md` and `.chem.py` | read in full |
| `s1-compact-launch-set-interval-validation.md` and `.chem.py` | read in full |
| `c1-a4-tangency-class-has-no-open-certificate.md` | read (the scaling law and the empty-interior claim) |
| `s1-far-gaps-and-pair-identity.md` | read (the corrected branch `d <= a`) |
| `a1-sqrt-independence.md`, `a2-radical-sign-sound.md` | read (equality of radicals) |
| `s2-exit-margin-lipschitz.md`, `s2-transversal-exit-section.md` | read via L2's joins, not reopened |
| `CORE-c1-drift.md` section 4 | read (the band is H's domain) |
| GMPS, Herman, KAM, McGehee, Chazy | quoted by the sources, **not read**; nothing rests on them |
| Textbook ODE continuation, IVT, mean value inequality | **not read**; named `sorry`s |

No float run is used. The program is exact.

## 1. The statement

Fix `G = 1`, exact rational masses, a rational start, `E < 0`, hit distance `d > 0`. A **launch** is
an outward crossing of a section `S` with `R = |Y|`. The lemma asks for one procedure that, on a
launch,
1. completes **L2**: from an enclosure of the orbit at a nearby time, admitted with the corrected
   radius, and gives the exact condition for the admitted set `A_u` to be nonempty;
2. completes **L3**: a finite chain of L1 and L2 that verifies the past up to the last listed
   crossing, **using** L1(c), and does not confuse the chain length with the dynamical trip count;
3. for **one S1 excursion** returns one of: strict admission, strict rejection, or a precisely typed
   band obligation — never an all-time or infinite-chain claim.

## 2. Exact nonemptiness of `A_u` (new math)

Write `Sigma = {rho = 0} = {|Y| = S}` and, on `Sigma`, `j_R(z) = dist(|Y(z)|, {S}) - theta_R = -theta_R`
(the far body sits exactly at `S`). Let

    m4(z) = min(j_0(z), j_ij(z), j_ik(z), j_jk(z)),   m4* = max_{Sigma_K} m4(z),

where `Sigma_K = Sigma cap K` is the compact admitted slice (`K` a closed ball on which H-box and
H-vel hold; `m4*` is attained, section 7). Recall `mu = min(m4, j_R)`.

**Theorem 1 (nonemptiness).** For `u > 0`,

    A_u = {z in Sigma : mu(z) >= u}  is nonempty   iff   0 < u <= -theta_R   and   u <= m4*.

*Proof.* (⇒) Let `z in A_u`. Then `u <= mu(z) <= j_R(z) = -theta_R` and `u <= mu(z) <= m4(z) <= m4*`.
(⇐) If `u <= m4*`, pick `z* in Sigma_K` with `m4(z*) = m4*`. Then `m4(z*) >= u` and
`j_R(z*) = -theta_R >= u`, so `mu(z*) = min(m4(z*), -theta_R) >= u` and `z* in A_u`. ∎

The program shows the two halves as `a_launch_in_A_u_forces_u_at_most_minus_theta_R_and_at_most_m4_max`
and `a_pair_margin_reaching_u_makes_A_u_nonempty`, the constant-slot identity
`on_the_section_the_R_slot_equals_minus_theta_R`, and the emptiness half
`A_u_is_empty_when_u_exceeds_minus_theta_R`.

**Corollary 2 (the R-threshold must be negative).** The admission test of L2 asserts
`mu(c) - L_j r >= u' > 0`, i.e. a point of `A_{u'}` with `u' > 0`. By Theorem 1 this forces
`theta_R < 0` (program: `the_admission_test_can_only_succeed_for_a_negative_R_threshold`). If
`theta_R >= 0` then `A_u = {}` for every `u > 0` and the test is vacuous. This is the exact form of
L2's "adversarial check"; the sign of `theta_R` is a **hand join** on the repo's certificate (J-A).

**What Theorem 1 is not.** It is a statement about the *set* `A_u`, not about any orbit. It does not
say a true crossing state lies in `A_u` (that is L2's completeness, still open), only when `A_u` is
empty.

## 3. L2 completed: the corrected radius

The corrected one-step statement, proved modulo section 7:

> Let `c` be rational, `w >= 0`, `tau > 0`, `F >= 0`, `r = w + F(|rho(c)| + w)/tau`, `K = B(c,r)`.
> Assume H-box (gaps in `[d, Delta]`), H-vel (`|v_ab| <= V_ab`), H-label (label `k` fixed on the
> window), H-trans (`Y != 0` and `Y.V/|Y| >= tau` on `K`), H-F (`|f| <= F` on `K`), and H-enc (the
> orbit passes through `z'` with `|z' - c| <= w` at time `t'`). Then:
> **(i)** there is exactly one `t*` with `|t* - t'| <= theta := (|rho(c)| + w)/tau` and `rho(z(t*)) = 0`,
> and it is outward;
> **(ii)** `|z* - c| <= w + F |t* - t'| <= r`;
> **(iii)** if `mu(c) - L_j r >= u' > 0` then `z* in A_{u'}`.

The program shows the scalar content: the inflation identity `tau(w + F theta) = tau w + F(gc + w)`
(`the_corrected_radius_...`), the time bound `|t* - t'| <= theta` (`the_crossing_time_...`), the
radius bound `w + F s <= r` (`the_crossing_state_...`), the admission `jz >= u1 > 0`
(`a_centre_margin_...`), the outwardness `rho' >= tau > 0`
(`a_positive_transversality_...`), and the velocity/gap/F bounds
(`the_velocity_block_...`, `the_field_bound_F_squared_...`). The ODE continuation, the intermediate
value theorem and H-label are the named `sorry`
`the_orbit_stays_in_the_compact_ball_and_the_crossing_time_is_unique`; the Lipschitz constant is
`the_lipschitz_bound_on_the_ball`. Both are inherited from L2 unchanged. **No step of L2 is weakened;
the radius is the corrected one of L2 Theorem 2.**

The three strict compact-launch inequalities (`eps_bar < 0`, `2|eps_bar| d <= kappa`,
`(|s0| - Delta_s)^2 > g(d)`) are **not allowed to reject a grazing start**: a launch that fails them
falls into the band of section 5, not into "rejected".

## 4. L3 completed: the chain, with L1(c)

Fix the witness `w = (k, T_1..T_k, B_0..B_k)` of L3. With L1 **including (c)** ("no outward crossing
of S in `(t_{i-1}, t_i)`") and L2 as the one-step admission, the induction of L3 section 3 gives:

    Q(k): X on [0, t_k] is enclosed, X(t_i) in B_i, B_0..B_k are admitted, and the outward crossings
          of S on [0, t_k] are exactly t_1, ..., t_k.

The program shows the bookkeeping: one admitted launch per step and forward time,
`a_chain_lists_one_admitted_launch_per_step_and_moves_time_forward`; the equality "chain length =
crossing count" **given (c)**, `with_the_next_crossing_property_the_chain_length_equals_the_crossing_count`;
and that **without (c)** the chain undercounts, `without_the_next_crossing_property_the_chain_undercounts_the_crossings`.

**Chain length is not the trip count.** The chain index counts outward crossings of `S`; the M/S trip
index counts inner turns (pericentre/apocentre passages of the inner pair). Two `S`-crossings bracket
many inner turns, so the two counts differ in general
(`the_chain_index_is_not_the_dynamical_trip_count`: 7 turns to 2 crossings). Even with (c) the chain
length is the number of `S`-crossings only, not the number of M/S trips. The induction `Q(k)` is
L3's hand join (J-chain); the flow and the admitted set are not modelled in chemlean.

`k` is part of the witness, not a function of the orbit: with shrinking trip times a chain of any
length fits in bounded time (`the_length_of_a_finite_chain_is_not_bounded_by_the_time_it_reaches`).
So no bound on `k` follows, and a finite witness never licenses an infinite chain.

## 5. One S1 excursion: admission, rejection, and the grazing band

Let `s0 = s` be the pair spin at launch, `Delta_s` the s1-compact spin drift bound, `eps_bar = eps0 +
Delta_eps` the drifted pair energy, and `g(x) = 2 kappa x + 2 eps_bar x^2`. The launch test of
s1-compact is: `eps_bar < 0`, `2|eps_bar| d <= kappa`, and `(|s0| - Delta_s)^2 > g(d)`.

**Complementarity.** Exactly one of *strict admission* (`eps_bar < 0` and `(|s0|-Delta_s)^2 > g(d)`) or
the *closed band* (`eps_bar >= 0` or `(|s0|-Delta_s)^2 <= g(d)`) holds
(`the_launch_test_is_strict_or_band`). The band is the whole complement of the admitted set.

**FIN-SUCCESS (strict admission).** If the test holds, then `|s(t)|^2 >= (|s0|-Delta_s)^2 > g(d)` and
`eps(t) <= eps_bar < 0` at every time of the excursion, so `r(t) > d` for the **whole** excursion
(any apogee, any duration, the final leg with no return). This is s1-compact's corrected theorem,
checked here as the scalar implication `a_strictly_admitted_launch_keeps_every_gap_above_d_over_its_whole_excursion`.

**FIN-FAIL (strict rejection).** A validated integration that finds a time `t_hit` with a gap `< d`
is a finite witness of failure. That it is finite-checkable is the named `sorry` `a_hit_is_a_finite_witness`
(t2). Rejection is not a claim that no other method could admit the start.

**The exact periapse / turn equality certificate (the band).** At a turn of the pair (pericentre or
apocentre) the pericentre is `q`, the apocentre `Q`, and the specific spin `s` satisfies
`s^2 = 2 kappa q + 2 eps q^2 = g(q)` (`the_periapse_identity_holds_at_every_turn`). For a bound pair
(`eps < 0`), `s^2 = -2 eps q Q` and `kappa = -eps(q+Q)`, so

    g(x) - s^2 = 2 eps (x - q)(x - Q)      for every x        (the_turn_quadratic_factors_through_the_two_apsides),

and with `d < Q`, `g(d) - s^2 = 0` **iff** `d = q`: the pericentre equals the hit distance exactly
when the spin invariant equals `g(d)`
(`the_pericentre_is_the_hit_distance_iff_the_exact_invariant_vanishes`). The strict side matches: `d > q`
iff `g(d) - s^2 > 0` iff `|s|^2 < g(d)`
(`the_admitted_side_and_the_pericentre_side_agree_in_sign`). An exact example
(`the_periapse_identity_on_an_exact_example`): `kappa = 2`, `eps = -1/2` gives `q = 1`, `Q = 3`,
`s^2 = 3`, and `g(1) = g(3) = 3`, `g(2) = 4`; so `d = 1` is a graze and `d = 2` is not.

So the band carries a **closed, exact** condition (`|s|^2 = g(d)`, a codimension-1 equality), not an
interval test. Two facts type the band, both named `sorry`:

* `no_open_test_decides_the_grazing_band` — the flow scaling `mu(s_lam x) = lam mu(x)` (c1-a4) makes
  `lam < 1` hit and `lam > 1` admitted at a graze, so no open/interval test is sound there and the
  band has empty interior;
* `the_grazing_equality_is_decidable_exactly` — `|s|^2 - g(d)` is a rational combination of square-free
  radicals, decidable exactly by the multiquadratic sign characters (a1, a2); no bracket separates
  equality from a near miss.

**The typed outcome (section 4 of the program).** One S1 excursion therefore returns exactly one of:

    FIN-SUCCESS   the strict launch test holds            -> every gap > d for the whole excursion;
    BAND          the launch is in the closed band        -> the exact equality |s|^2 = g(d) decides it,
                                                             by the multiquadratic sign, not by a bracket;
    FIN-FAIL      validated integration finds a hit       -> a finite witness (t_hit, box).

`the_three_certificate_outcomes_cover_every_launch_of_one_excursion` shows the first two are
exhaustive and exclusive. **No outcome is an all-time, infinite-chain, last-leg or T3 claim**; the
band obligation is passed on, not discharged.

## 6. Interface to subtree H (stated, not used)

Two pieces of the above touch the polar band, so they are **H's** to close:

* the flow scaling `mu(s_lam x) = lam mu(x)` at a graze is [c1-a4](c1-a4-tangency-class-has-no-open-certificate.md),
  a c1-drift result; `CORE-c1-drift.md` section 4.3 places the isosceles positive results inside
  `Z_delta` (subtree H's domain). For a general asymmetric launch the scaling law is unconditional,
  but the *identification* of the band with a tangency class of the M1 problem is H's;
* if the launch is on the polar band, the whole excursion is H's `H3/H4` problem.

Outside the band, nothing here depends on H. This leaf states the interface and leaves the H
dependency to the separate H fleet, as required.

## 7. Sorries and joins

`--sorries` lists exactly seven named steps:

1. `the_lipschitz_bound_on_the_ball` — L_j on `B(c,r)` (s2-exit-margin-lipschitz; its MVT step is a
   `sorry` there).
2. `the_orbit_stays_in_the_compact_ball_and_the_crossing_time_is_unique` — ODE continuation, IVT,
   H-label (L2 section 4).
3. `the_pair_min_max_is_attained_on_the_compact_admitted_slice` — continuity + compactness, so `m4*`
   is attained (textbook).
4. `no_open_test_decides_the_grazing_band` — c1-a4 scaling (read, not re-derived).
5. `the_grazing_equality_is_decidable_exactly` — a1/a2 multiquadratic equality.
6. `a_hit_is_a_finite_witness` — t2 finite checkability.
7. `a_finite_witness_gives_no_infinite_chain_or_T3_conclusion` — method (the infinite tail, the last
   leg and T3 are separate).

Hand joins (no program checks them): J-A (the definition of `A_u` and the sign of `theta_R`),
J-radius, J-label, J-chain (the L3 induction), J-test and J-scale.

## 8. Checks

```sh
uv run chemlean three_bodies/leaves/b4-a-admission-launch-chain-grazing.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-a-admission-launch-chain-grazing.chem.py
```

Result, recorded exactly:

* `uv run chemlean`: `not finished (33 theorems; resting 7 on sorry, 21 on assumptions)`, no false
  claim.
* `--sorries`: lists the 7 sorries above; no other step rests on one. No float run.

`ruff check` and `ruff format` were run on this file (`ruff format` applied). The general-theorem
check `--sorries three_bodies/general_theorem.chem.py` was not run: no file there was changed. No
node closes; **`strict_closed = false`**.

## 9. What this leaf does not do

* It does not decide the grazing band — it types it. No rational launch is decided hit-or-safe.
* It does not prove an infinite chain, a last outward leg, or T3 coverage.
* It does not add a rule to chemlean and does not make the checker laxer.
* It edits only its two owned files.
