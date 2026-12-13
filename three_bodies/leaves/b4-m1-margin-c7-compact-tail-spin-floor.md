# b4-m1-margin-c7-compact-tail-spin-floor: a computable regime where the compact-tail spin floor is proved

Group `m1-margin`, residual **m1-margin-r40** ("compact-tail spin floor") of
`B-NONH-AUDIT.md` section 6, rows r40-r49. Serves node M1 outside H and the S2/M0
compact-tail reading of `LEAF_B.md`; parent `what_is_left_is_open` through node D. Kind:
new math. Program
[b4-m1-margin-c7-compact-tail-spin-floor.chem.py](b4-m1-margin-c7-compact-tail-spin-floor.chem.py)
(8 theorems; `--sorries` lists one step, the residual).

**Status: reduced, with one new proved theorem and a sharp threshold.** The true-flow
lemma — a uniform specific-spin floor `|s(t)| >= sigma_0 > 0` for the kept pair on the
infinite compact tail, outside the polar band, equivalently NOHIT on that tail — is **not
proved and not refuted** in general. This leaf proves it **exactly and without any
averaging** in the regime

> **`|L|^2 d  >  2 S1^2 mu_out mu_s`**,

where `L` is the total angular momentum, `d` the hit distance, `S1` the tail radius, and
`mu_out`, `mu_s` are mass constants of the fixed pair (defined in section 1). There the
floor is `|s| >= (|L| - Hc)/mu_in`, with the explicit rational-arithmetic threshold
`Hc = S1 sqrt(2 mu_out mu_s / d)` (Theorem 2). The theorem is a **state-wise** bound: at
every state of the compact region the pair spin is floored, so it holds along every compact
tail and is free of the polar band and of every averaging question.

The complementary regime `|L|^2 d <= 2 S1^2 mu_out mu_s` is where the failure set
of the sibling leaves must lie: a zero pair-spin state forces `|L| = mu_out|h| <= Hc`
(Theorem 3), so `Hc` is a proved ceiling on the failure set `{ell_P = 0}`. In that
complement the floor is the open core T of `CORE-c5-s2tail` (Statement P / N2); it is not
made smaller here, and the single named `sorry` is that residual.

This file **supersedes the earlier draft of the same name in place** (no other leaf is
edited). The earlier draft proved the floor only in the *averaged quadrupole model* and
left the true flow to a uniform-in-time averaging; the present draft adds an unconditional
true-flow theorem in a computable regime, which the averaged route did not supply.

## 0. Sources, and whether they were read

| Source | Status |
| --- | --- |
| [m0-tail-spin-floor.md](m0-tail-spin-floor.md) (all) | **read in full.** Theorems A, B, E; Lemma S/S'; the open core item 5; hypothesis (W). |
| [r2-g3-s2-tail-floor-invariant.md](r2-g3-s2-tail-floor-invariant.md) (all) | **read in full.** Lemma 2, Corollary 3, Proposition 5, N1, Q1/Q2. |
| [m0-pair-floor-from-spin.md](m0-pair-floor-from-spin.md) (all) | **read in full.** The corrected floor `r >= s^2/(2 kappa)` for `eps <= 0`. |
| [b4-r-return-spin-floor-nb.md](b4-r-return-spin-floor-nb.md) (all) | **read in full.** The reduction spin floor `=>` gap floor with explicit constants (Fact 2 there; proved in the earlier all-time-encounter-floor pass), the osculating relation, the isolated-pair radial criterion. |
| [b4-m2-transfers-b5-spin-floor.md](b4-m2-transfers-b5-spin-floor.md) (sections 1-6) | **read.** The exact failure state W1 (parabolic, zero spin, `L != 0`), and the characterisation "the floor fails iff the orbit closure meets `{ell_P = 0, I_P >= 0}`". Used in section 4. |
| [b4-s2-tail-spin-floor-all-time.md](b4-s2-tail-spin-floor-all-time.md) (all) | **read in full.** The reduction, the correction of "equivalently", the invariant-region/KAM structure, Statement P. Not repeated here. |
| [b4-m1-margin-positive-03-tail-pivot.md](b4-m1-margin-positive-03-tail-pivot.md) (all) | **read in full.** The per-start pivot P and the homographic certificate. |
| [CORE-c5-s2tail.md](CORE-c5-s2tail.md) (all) | **read in full.** The core statement, Statement P, "the core did not move toward a proof". |
| [m1o-quadrupole-secular-classification.md](m1o-quadrupole-secular-classification.md) (all) | **read in full.** Items A, F, G of the averaged quadrupole model. |
| [m1o-trip-net-signed-invariant.md](m1o-trip-net-signed-invariant.md) (all) | **read in full.** The first-order net change has zero mean and both signs. |
| [b4-m1-margin-c1-drift-uniform-in-b.md](b4-m1-margin-c1-drift-uniform-in-b.md) (section 3) | **read.** Its `h_max = (|L| + mu_in sqrt(kappa a_hi))/mu_out` is the *reverse* bound (it bounds `h` using the pair); the present leaf bounds the far body from the energy, a different direction. |
| [LEAF_B.md](../../LEAF_B.md), [CONTINUE.md](../../CONTINUE.md), [README.md](README.md), [B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 6, [ROUND2.md](ROUND2.md) | **read** (LEAF_B, CONTINUE, README, ROUND2 as the tree/index; the audit row r40). |
| GMPS (arXiv:2207.14351), Zhao (CPAM 2015), Fejoz (JDE 2002), Herman (ICM 1998), Kozai 1962, Lidov 1962, Nekhoroshev, KAM, Bruns, Sundman, Painleve, Liouville | **quoted, not read.** Named where used; nothing proved here rests on them. |
| notes 41, 89, 100, 105, 108, 130, 180, 181, 183, 184 | **not read here.** They enter only through the leaves above. |

No float is used in any claim. No source was opened that this file does not mark read.

## 1. Setting, and the statement

`G = 1`; masses `m_1, m_2, m_3 > 0`; centre of mass at rest at `0`; energy `E = -W < 0`;
total angular momentum `L` with `ell = |L|`. Fix a pair `P = {i, j}` with third body `k`,
`M = m_1 + m_2 + m_3`, and the Jacobi data

    mu_in = m_i m_j / (m_i + m_j),   mu_out = m_k (m_i + m_j) / M,
    mu_s  = m_i m_j + m_i m_k + m_j m_k.

With `q = x_j - x_i`, `u = q'`, `r = |q|`, the pair specific spin is `s = q x u` (a scalar
in the plane, a vector in space); with `Y = x_k - (m_i x_i + m_j x_j)/(m_i+m_j)`, `V = Y'`,
`R = |Y|`, the far specific angular momentum is `h = Y x V`. `gmin` is the least gap; a
**hit** is a gap `< d`; the **compact tail** satisfies `R(t) <= S1` for all large `t`, and
after finitely many pair switches the kept pair is fixed; shifting time, the case statement
is

    NB(d, S1):   gmin(t) >= d  and  R(t) <= S1   for all t >= 0.

**Lemma (r40).** On the infinite compact tail, outside the polar band, there is `sigma_0 > 0`
with `|s(t)| >= sigma_0` for every `t`, equivalently every gap is `>= d` for all `t`
(NOHIT); or there is a continuous lower-bound function `f <= gmin` positive on the tail.

The word "equivalently" is corrected by the sibling leaves (a zero-spin state with positive
gaps exists; see section 4). What this leaf supplies is a **regime** where the floor is a
theorem of state-wise algebra, and a proof that the failure set lies in the complement of
that regime.

## 2. Theorem 1: the far-body angular momentum is capped by the tail data

The cap is the one genuinely new algebraic input. It uses only `E < 0`, `gmin >= d` and
`R <= S1`; no dynamics and no averaging.

**Theorem 1.** On the compact tail, at every state,

    (mu_out |h|)^2  <=  2 mu_out mu_s S1^2 / d   =:   Hc^2.

*Proof.* The kinetic energy splits as `T = (1/2) mu_in |u|^2 + (1/2) mu_out |V|^2`, so the
outer part `K_out = (1/2) mu_out |V|^2` satisfies `K_out <= T`. Energy conservation gives
`T = E + U`; with `E = -W < 0` this is `T < U`. Each gap is `>= d`, so

    U = m_i m_j/r_ij + m_i m_k/r_ik + m_j m_k/r_jk <= mu_s / d.

Hence `K_out <= mu_s / d`. The Lagrange identity in the plane gives
`h^2 <= |Y|^2 |V|^2 = R^2 |V|^2`, and `R <= S1`. Therefore

    (mu_out h)^2 = mu_out^2 R^2 |V|^2 = 2 mu_out R^2 K_out <= 2 mu_out S1^2 (mu_s/d) = Hc^2.

The chain is checked exactly in the program (`the_outer_angular_momentum_is_capped_by_the_tail_data`).
`[]`

**Remark 2.1 (the cap is a state bound, not an orbit bound).** Every inequality above is
evaluated at a single state, so the cap holds at every state of the compact region
`{E, gmin >= d, R <= S1}` for the fixed pair, regardless of how the orbit got there and of
whether it later hits. It needs no turn, no launch, no trip index and no hierarchy `a << R`.

**Remark 2.2 (robustness of the constant).** Only `R <= S1` and `gmin >= d` enter, beside
`E`. If instead of `R <= S1` one has the diameter bound `diam <= D` of
`m0-confinement-bound`, the same proof gives the cap with `S1` replaced by `D` (since
`R <= diam <= D`). So the theorem does not depend on the exact section convention.

## 3. Theorem 2: a large total angular momentum floors the pair spin

**Theorem 2 (the large-`L` spin floor).** Let `Hc = S1 sqrt(2 mu_out mu_s / d)` be as in
Theorem 1. On the compact tail:

(a) *(exact)* `mu_in |s| >= |L| - Hc` at every state;
(b) *(the floor)* if `ell = |L| > Hc`, i.e. `ell^2 d > 2 S1^2 mu_out mu_s`, then at every
state

    |s|  >=  (ell - Hc) / mu_in  >  0.

*Proof.* (a) The Jacobi split `L = mu_in s + mu_out h` (join J1, checked at exact rational
planar data) gives `mu_in s = L - mu_out h`. The reverse triangle inequality (join J-tri) and
Theorem 1 give `mu_in |s| >= |L| - mu_out |h| >= ell - Hc`. (b) is (a) with `ell > Hc`, using
`mu_in > 0`. Program: `the_cap_floors_the_pair_spin_momentum`,
`the_cap_floors_the_pair_spin`. `[]`

**Corollary 3 (the gap floor, via the proved sibling reduction).** If the kept pair keeps
`|s(t)| >= sigma_0` for all `t >= 0`, then by the reduction (Fact 2) of
[b4-r-return-spin-floor-nb](b4-r-return-spin-floor-nb.md) (read; proved in
[b4-r-return-all-time-encounter-floor](b4-r-return-all-time-encounter-floor.md), not re-derived
here) the gap obeys `gmin(t) >= sigma_0^2/C` for an explicit `C`, and with `R <= S1` and
`sigma_0^2/C >= d` this is `NB(d, S1)`. With `sigma_0 = (ell - Hc)/mu_in`, the compact tail
with `ell > Hc` has the positive gap floor `sigma_0^2/C` (hence is `NB(d, S1)` whenever that
floor is at least `d`). The reduction is one-directional and is the sibling's; this leaf
supplies the floor `sigma_0 > 0` in the stated regime. `[]`

**Exact instance A.** Masses `(1, 1, 1)`, pair `{1,2}`, far body `3`: `mu_in = 1/2`,
`mu_out = 2/3`, `mu_s = 3`. With `d = S1 = 1`, `Hc^2 = 4`, so `Hc = 2` exactly, and
`ell = 5/2 > 2` gives `|s| >= (5/2 - 2)/(1/2) = 1`. Program:
`the_floor_at_exact_data_masses_one_one_one` (`Hc^2 == 4`, `ell^2 == 25/4 > 4`,
floor `== 1`). `[]`

**Remark 3.1 (why this is not a restatement of Corollary 1.1 of the earlier draft).** The
earlier draft's Corollary 1.1 says that *conservation of `L` alone* cannot force a floor: the
extremal state `mu_out h = L` has `s = 0`. That extremal state requires
`ell = mu_out |h|`, which by Theorem 1 is only possible when `ell <= Hc`. Theorem 2 uses `L`
*and* the energy *and* the confinement, so it does not contradict Corollary 1.1: it operates
strictly in the complement of the extremal family, and there it does force a floor.

**Remark 3.2 (no conflict with the polar-band analysis).** Theorem 2 is a state-wise
inequality, so it holds even in the polar band. The averaged polar-band failure of the
earlier draft needs the pair eccentricity to reach `1`, which drives `s -> 0` and hence
`mu_out |h| -> ell`, so it lives at `ell <= Hc`. The two statements are about disjoint
regimes and do not conflict.

## 4. Theorem 3: the failure set lies in the complement, so `Hc` bounds it

**Theorem 3.** At a state of the compact region with zero pair spin `s = 0`, one has
`L = mu_out h`, hence `ell = mu_out |h| <= Hc` by Theorem 1. Contrapositive: `ell > Hc`
excludes every zero-spin state of the region.

*Proof.* `s = 0` in `L = mu_in s + mu_out h` gives `L = mu_out h`, so `ell = mu_out |h|`, and
Theorem 1 caps `mu_out |h| <= Hc`. Program: `a_zero_spin_state_obeys_the_cap`. `[]`

**Consequence (the threshold bounds the failure set).** The sibling
[b4-m2-transfers-b5-spin-floor](b4-m2-transfers-b5-spin-floor.md) proves that the all-time
spin floor fails **iff** the orbit closure meets the set `{ell_P = 0, I_P >= 0}` (the
zero-spin, unbound osculating pair; parabolic at `I_P = 0`). Theorem 3 shows every such state
has `ell <= Hc`. So `Hc` is an upper bound on the total angular momentum of every zero-spin
state of the region: above `Hc` no such state exists (Theorem 2), and the failure set is
contained in the complementary side `ell <= Hc`. Theorem 3 is the contrapositive of
Theorem 2's non-strict part, so it adds no separate algebraic content; what it fixes is the
**side** on which a zero-spin state can live. This leaf does **not** prove the converse — that
zero-spin states approach `ell = Hc` from below — so `Hc` is a proved *ceiling* of the failure
set, not a proved *exact* boundary; the sibling's `W1` sits at `ell = 15/16`, far below
`Hc = sqrt(10)`. Whether the ceiling is attained is open, together with the complement itself.

**Exact instance B (the sibling's failure state lies in the complement).** The sibling's
state W1 has masses `(1, 1, 2)`, pair `{1,2}`, `|L| = 15/16`, zero pair spin, and is
parabolic. Here `mu_in = 1/2`, `mu_out = 1`, `mu_s = 5`, so `Hc^2 = 10` and
`ell^2 = 225/256 < 10`. So W1 lies in the complement `ell^2 d <= 2 S1^2 mu_out mu_s`, where
Theorem 2 is silent and there is no contradiction; the cap itself still holds at W1, since
`(mu_out |h|)^2 = 225/256 <= 10`. Program:
`the_known_failure_state_lies_in_the_complement` (it checks `Hc^2 == 10`,
`ell^2 == 225/256 < 10`, the split `mu_in*0 + mu_out*(15/16) == 15/16`, and the cap at W1).

**Remark 4.1 (the cap is attained, not slack).** At W1 the cap is tight in the sense
`mu_out |h| = ell` (zero spin), i.e. the extremal configuration of Corollary 1.1 is realised
as a genuine state of the region. That is why the complement cannot be closed by any
refinement of the cap alone.

## 5. The complement `ell <= Hc`: the open core, and the precise obstruction

The complement is not made smaller by this leaf. It is the open core T of
[CORE-c5-s2tail](CORE-c5-s2tail.md), the same object as `the_open_core` of
[m0-tail-spin-floor](m0-tail-spin-floor.md) and `spin_floor_for_all_time` of
[r2-g3-s2-tail-floor-invariant](r2-g3-s2-tail-floor-invariant.md), and it is Statement P
("is every rational start with an all-time floor homographic?"). The siblings
[b4-r-return-spin-floor-nb](b4-r-return-spin-floor-nb.md) and
[b4-s2-tail-spin-floor-all-time](b4-s2-tail-spin-floor-all-time.md) already give:

* the reduction `spin floor => NB` (proved, with constants) — the sound direction;
* the correction of "equivalently" (a zero-spin state exists);
* the characterisation `inf_t |s_P| > 0  <=>  A ∩ {s_P = 0} = empty` for the orbit closure
  `A`, so a failure is an accumulation of the pair on radial passages;
* the invariant-region / KAM structure, which reduces the certificate half to Statement P.

This leaf adds only the sharp statement of *where the complement begins*: the threshold
`ell = Hc` of Theorem 3. The precise obstruction in the complement is unchanged and is named
here so that nothing is hidden:

> **Residual (the single `sorry`).** In the regime `ell^2 d <= 2 S1^2 mu_out mu_s`, the
> compact-tail spin floor is open. By the sibling characterisation it is the dynamical
> statement that the orbit closure does not meet the zero-spin unbound set
> `{ell_P = 0, I_P >= 0}`; equivalently N2 / Statement P. Not proved and not refuted; over
> the reals likely false (Zhao, Fejoz, quoted); no rational start is decided here.

**What the cap cannot do, stated exactly.** Theorem 2's floor vanishes as `ell -> Hc+`, and
for `ell <= Hc` the algebra gives nothing: the extremal configuration `mu_out h = L` (pair
radial, `s = 0`) is consistent with the state data (Corollary 1.1 of the earlier draft; the
W1 state realises it). So no bound of `(masses, E, L, d, S1)` alone floors the pair spin
there; the missing content is dynamical and arithmetic, exactly as the siblings record.

**Interface to H.** Where the start lies in the polar band, the proposed mechanism for the
floor is the invariant-circle construction of subtree H (H41-H44, Herman's invariant circle).
This leaf leaves that dependency entirely to the H fleet and assumes nothing from it; every
theorem above is independent of H. The present theorem also covers polar-band starts with
`ell > Hc`, where it does not need H at all.

## 6. What is proved, conditional, and open

| Piece | Status |
| --- | --- |
| Theorem 1: `(mu_out |h|)^2 <= 2 mu_out mu_s S1^2 / d` (state-wise) | **proved** (join J1, J-tri, J-energy) |
| Theorem 2: `ell > Hc` gives `|s| >= (ell - Hc)/mu_in > 0` | **proved** (join J-tri) |
| Corollary 3: spin floor `=>` gap floor `=> NB` (via the sibling) | proved in the sibling; cited |
| Exact instance A (`(1,1,1)`, floor `1`) | **proved**, exact |
| Theorem 3: a zero-spin state has `ell <= Hc`; `Hc` is a proved ceiling on the failure set | **proved** (contrapositive of Theorem 2) |
| Exact instance B (W1 in the complement; cap holds at W1) | **proved**, exact |
| The compact-tail spin floor for `ell^2 d <= 2 S1^2 mu_out mu_s` (the complement) | **open** (the single `sorry`; core T / Statement P) |
| The gap floor `NB(d, S1)` for `ell <= Hc` | **open** (follows from the above) |

`status = reduced`, `strict_closed = false`. The general lemma is not closed; one regime is
proved unconditionally and the threshold is shown to be a ceiling of the failure set.
There is no second-agent sound check.

## 7. Joins made by reading, and the named sorry

Joins that no program checks (each is a standard fact or a quoted input):

| Join | Statement |
| --- | --- |
| **J1** | Jacobi split `L = mu_in s + mu_out h` with the Jacobi reduced masses; checked exactly at one rational planar datum, standard for all data. |
| **J-Lag** | Lagrange identity in the plane: `h^2 <= |Y|^2 |V|^2`. Elementary. |
| **J-energy** | `T = E + U` with `U = sum m_a m_b/r_ab > 0` and `E < 0`, so `T < U <= mu_s/d`; and the kinetic split `T = (1/2) mu_in |u|^2 + (1/2) mu_out |V|^2`. Standard. |
| **J-tri** | Reverse triangle inequality `|L - mu_out h| >= |L| - mu_out |h|`. Elementary. |
| **J-conf** | The compact tail supplies `R <= S1`; this is the M0 / R-node case hypothesis, not proved here (`m0-confinement-bound` gives the diameter bound as an alternative). |
| **J-red** | The reduction spin floor `=>` gap floor (Fact 2 of [b4-r-return-spin-floor-nb](b4-r-return-spin-floor-nb.md), proved in [b4-r-return-all-time-encounter-floor](b4-r-return-all-time-encounter-floor.md)). Read; not re-derived. |
| **J-fail** | The sibling characterisation "floor fails iff `A` meets `{ell_P = 0, I_P >= 0}`" of [b4-m2-transfers-b5-spin-floor](b4-m2-transfers-b5-spin-floor.md). Read; used only to name the boundary. |

Named `sorry` (one; `--sorries` lists exactly this):

1. `the_spin_floor_in_the_complement_regime` — the compact-tail spin floor for
   `|L|^2 d <= 2 S1^2 mu_out mu_s`. The open core T / Statement P; not proved and not
   refuted. (Section 5.)

## 8. Checks

```sh
cd -- /home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves
uv run chemlean three_bodies/leaves/b4-m1-margin-c7-compact-tail-spin-floor.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-c7-compact-tail-spin-floor.chem.py
```

Exact result of the first: prints
`compact-tail spin floor: the large-L regime is proved, the complement is the open core`
then
`not finished (8 theorems; resting 1 on sorry, 4 on assumptions)`; exit 0. The second prints
the same and lists exactly the one named step above. No float literal appears; every numeric
check is exact rational arithmetic. `ruff check` and `ruff format --check` pass on the
program. Full repo checks (`ruff` over the tree, `pytest`, `--sorries` on
`general_theorem.chem.py`) belong to the final judge and were not run: no file there changed.
Only the two assigned files were written; no old leaf was edited; nothing was committed.
