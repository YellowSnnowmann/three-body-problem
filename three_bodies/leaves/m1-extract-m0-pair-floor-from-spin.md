# m1-extract-m0-pair-floor-from-spin: mechanical micro-ledger for child m0-pair-floor-from-spin under parent M0

Date: 2026-12-14. Read-only extraction. This file writes no proof program and edits no existing
file. It splits the exact remaining claim of child `m0-pair-floor-from-spin` under parent **M0**
(`LEAF_B.md` row `M0`: "No subsequent passage beyond S₁. Prove confinement for all later times and
still prove S2.") into elementary obligations with one proof step each, and names every piece that
is not eligible and why. It claims no strict closure and does not close `M0`.

## Sources read

- [`m0-pair-floor-from-spin.md`](m0-pair-floor-from-spin.md) and
  [`m0-pair-floor-from-spin.chem.py`](m0-pair-floor-from-spin.chem.py), the whole child.
- [`notes/41-b-matched-limits.md`](../notes/41-b-matched-limits.md) sections 1 and 2, the source the
  child names for the tide step J2. The note derives `|U| <= 16a/R^3` by hand integration and
  `|e'| <= H/R^2`; it is a cited hand source, not a chemlean program.
- [`m1-micro-inventory.md`](m1-micro-inventory.md), which records the child's status:
  "M0 leaf; non-strict".
- `LEAF_B.md` row `M0`.
- The child's two `not read` sources (Goldstein/Whittaker, note 89) were not opened; nothing rests
  on them.

No other leaf was opened. The child is `proved-conditional`: the algebra is in chemlean (6
theorems checked, resting 4 on assumptions), and the tide bound, the caller's bound `M`, and the
hypothesis `eps <= 0` sit outside the proof.

## The exact remaining claim

The child gives a false-as-written strict claim and a corrected lemma. The claim to split is the
corrected lemma plus the two downstream uses it feeds:

> With relative position `q`, velocity `u`, `r = |q| > 0`, `kappa > 0`, spin `s = q x u`,
> `eps = |u|^2/2 - kappa/r`, and the Lagrange bound `s^2 <= r^2 |u|^2`:
> (a) `eps <= 0` gives `r >= s^2/(2 kappa)`, i.e. `2 kappa r >= s^2`;
> (b) `eps < 0` gives `r > s^2/(2 kappa)`;
> (c) equality in (a) holds iff `eps = 0` and `q.u = 0`.
> If a spin floor `sn >= s0 - M T = a` with `a > 0` holds and the Lagrange and energy bounds hold,
> then `r >= a^2/(2 kappa)`. The rational test `d < a^2/(2 kappa)` contradicts the floor, so no
> state with distance `d` exists.

The coverage map at the end shows every case. Eligible rows are self-contained real-algebra, order,
substitution, and exact-rational steps that the current chemlean already proves or reproduces by the
same one-step rule. The vector Lagrange identity and its equality case, the tide bound, the
integration over the excursion, the caller-supplied `M`, the dynamical hypothesis `eps <= 0`, and
the strict claim as originally written are DROPPED.

## Eligibility rule used

A piece is eligible only if it is a single self-contained implication whose antecedents are
explicit scalar hypotheses and whose one step is finite algebra, order, substitution, or
quotient/remainder, with no cited source, no read-only join, no external analysis, no numerical
evidence, and no use of `A06`, `A15` or wave-integral composition. A desired conclusion is never
written as a hypothesis. The Lagrange bound `s2 <= r^2*u2` and the spin floor `sn >= a` are the
exact scalar antecedents of genuine implications (the floor and the distance-floor conclusions are
different statements); they are not conclusions of the rows that consume them. `A06`/`A15`/wave do
not occur in this child and are named in DROPPED for completeness.

## Notation

`r > 0` distance, `kappa > 0` pair parameter, `u2 = |u|^2 >= 0`, `s2 = |s|^2 >= 0`, `w = kappa/r`,
`eps = u2/2 - w`. For the excursion: `s0 = |s(t0)| >= 0`, `M >= 0` a tide rate, `T >= 0` elapsed
time, `a = s0 - M*T`, `sn = |s(T)| >= 0`, `sigma = a`. Dijkstra note: `r^2*u2` is written `r**2*u2`.

## Eligible ledger (M0F-01 to M0F-32, dependency order)

| id | exact hypotheses | exact conclusion | one proof step |
| --- | --- | --- | --- |
| M0F-01 | `r>0`, `kappa>0`, `w=kappa/r` | `w>0` | quotient of two positives |
| M0F-02 | `r>0`, `kappa>0`, `w=kappa/r` | `w*r = kappa` | multiply by `r != 0`; `(kappa/r)*r = kappa` (chem `energy_sign_times_r`, given `w*r==kappa`) |
| M0F-03 | `u2>=0`, `r>0`, `kappa>0`, `w=kappa/r`, `eps=u2/2-w`, `eps<=0` | `u2/2 <= w` | add `w` to both sides of `u2/2-w<=0` |
| M0F-04 | `r>0`, `u2/2<=w`, `w*r=kappa` | `u2*r <= 2*kappa` | multiply by `2r>0`: `(u2/2-w)*r<=0` gives `u2*r<=2*w*r=2*kappa` (chem `energy_sign_times_r`) |
| M0F-05 | `r>0`, `u2*r<=2*kappa` | `r**2*u2 <= 2*kappa*r` | multiply by `r>0`; rearrange `r*(r*u2)` |
| M0F-06 | `s2<=r**2*u2`, `r**2*u2<=2*kappa*r` | `s2 <= 2*kappa*r` | transitivity of `<=` |
| M0F-07 | `kappa>0`, `r>0`, `s2>=0`, `2*kappa*r>=s2` | `r >= s2/(2*kappa)` | divide by `2*kappa>0` (chem `floor_non_strict`) |
| M0F-08 | `s2=0`, `kappa>0`, `r>0` | `2*kappa*r >= s2` | `2*kappa*r>0=s2`; the `s=0` boundary case |
| M0F-09 | `u2>=0`, `r>0`, `kappa>0`, `w=kappa/r`, `eps=u2/2-w`, `eps<0` | `u2/2 < w` | add `w` to both sides |
| M0F-10 | `r>0`, `u2/2<w`, `w*r=kappa` | `u2*r < 2*kappa` | multiply by `2r>0` (strict form of M0F-04) |
| M0F-11 | `r>0`, `u2*r<2*kappa` | `r**2*u2 < 2*kappa*r` | multiply by `r>0` (strict form of M0F-05) |
| M0F-12 | `s2<=r**2*u2`, `r**2*u2<2*kappa*r` | `s2 < 2*kappa*r` | `<=` followed by `<` is `<` (strict form of M0F-06) |
| M0F-13 | `kappa>0`, `r>0`, `2*kappa*r>s2` | `r > s2/(2*kappa)` | divide by `2*kappa>0` (chem `floor_strict_when_bound`) |
| M0F-14 | `s2=2*kappa*r`, `s2<=r**2*u2` | `2*kappa*r <= r**2*u2` | substitute `s2` on the left |
| M0F-15 | `r>0`, `u2*r<=2*kappa` | `r**2*u2 <= 2*kappa*r` | M0F-05 |
| M0F-16 | `2*kappa*r<=r**2*u2`, `r**2*u2<=2*kappa*r` | `r**2*u2 = 2*kappa*r` | antisymmetry of `<=` |
| M0F-17 | `r>0`, `r**2*u2=2*kappa*r` | `u2*r = 2*kappa` | divide by `r>0` |
| M0F-18 | `r>0`, `w=kappa/r`, `u2*r=2*kappa` | `w = u2/2` | from `u2*r=2*kappa` divide by `2r`: `u2/2 = kappa/r = w` |
| M0F-19 | `eps=u2/2-w`, `w=u2/2` | `eps=0` | substitute `w`; `u2/2-u2/2=0` |
| M0F-20 | `r>0`, `u2/2=w`, `w*r=kappa` | `u2*r = 2*kappa` | multiply by `2r`: `u2*r = 2*w*r = 2*kappa` |
| M0F-21 | `r>0`, `u2*r=2*kappa` | `r**2*u2 = 2*kappa*r` | multiply by `r` |
| M0F-22 | `s2=r**2*u2`, `r**2*u2=2*kappa*r` | `s2 = 2*kappa*r` | substitute equal terms |
| M0F-23 | `r>0`, `kappa>0`, `w=kappa/r`, `u2=2*kappa/r` | `u2/2 - w = 0` | `u2/2 = kappa/r = w`; this is `eps=0` (chem `equality_attained_at_parabolic_pericentre`) |
| M0F-24 | `r>0`, `u2=2*kappa/r`, `s2=r**2*u2` | `s2 = 2*kappa*r` | substitute; `r**2*(2*kappa/r)=2*kappa*r` (chem `equality_attained_at_parabolic_pericentre`) |
| M0F-25 | `s0>=0`, `M>=0`, `T>=0`, `a=s0-M*T`, `s0>M*T` | `a>0` | substitute; strict positive difference |
| M0F-26 | `a>=0`, `sn>=a` | `sn**2 >= a**2` | `sn**2-a**2=(sn-a)(sn+a)`; `sn-a>=0`, `sn+a>=0` (chem `spin_lower_bound_gives_distance_floor`, step `sq`) |
| M0F-27 | `a>=0`, `sn**2>=a**2`, `sn**2<=r**2*u2` | `a**2 <= r**2*u2` | transitivity of `<=` |
| M0F-28 | `a^2<=r**2*u2`, `r**2*u2<=2*kappa*r` | `a**2 <= 2*kappa*r` | transitivity of `<=`; same product step as M0F-06 |
| M0F-29 | `kappa>0`, `r>0`, `a>=0`, `2*kappa*r>=a**2` | `r >= a**2/(2*kappa)` | divide by `2*kappa>0` (chem `spin_lower_bound_gives_distance_floor`) |
| M0F-30 | `r=d`, `r>=q` | `d>=q` | substitute `r=d` |
| M0F-31 | `d>=q`, `d<q` | contradiction (no such state) | order is irreflexive: `q<=d<q` |
| M0F-32 | `d=1/10`, `k=1`, `sigma=1/5` | `sigma**2/(2*k) = 1/50` and `d > sigma**2/(2*k)` | exact rational arithmetic; `1/25/2=1/50`, `1/10>1/50` (chem `exact_test_example`) |

Rows M0F-30 and M0F-31 are the exact rational test: with `q = sigma^2/(2 kappa)`, the floor
`r >= q`, the state distance `r = d`, and the test `d < q` give a contradiction, so the pair cannot
hold distance `d`. M0F-32 is a worked instance in exact rationals, not a float run. The strict
claim as written (`eps <= 0` implies `r > s^2/(2 kappa)`) is not a row: M0F-23/M0F-24 give its
counterexample at `eps = 0`.

## Coverage of every case of the child's claim

| Case of the child's claim | Covered by | Status |
| --- | --- | --- |
| (a) `eps <= 0` gives `2 kappa r >= s^2` | M0F-01..M0F-07 | complete scalar chain from the sign of `eps` and the Lagrange bound |
| (a) `s = 0` boundary (`r >= 0`) | M0F-08 | `s2=0` makes the bound trivial |
| (b) `eps < 0` gives strict `r > s^2/(2 kappa)` | M0F-09..M0F-13 | complete strict chain |
| (c) equality forces `eps = 0` | M0F-14..M0F-19 | complete: equality plus `s2<=r^2u2` and `u2r<=2kappa` force `u2r=2kappa`, hence `eps=0` |
| (c) equality forces `q.u = 0` | none | `D-LAG2` (Lagrange identity equality case, vector join) |
| (c) `eps = 0` and `s^2 = r^2 u^2` give equality | M0F-20..M0F-22 | complete scalar direction |
| (c) `q.u = 0` gives `s^2 = r^2 u^2` | none | `D-LAG2` (vector join) |
| strict form as originally written (`eps<=0 => r > ...`) | M0F-23, M0F-24 | false at `eps=0`; the rows exhibit the counterexample and are not a proof of the strict claim |
| spin floor `sn >= s0 - M T = a > 0` | M0F-25 | `a>0` from `s0>MT`; the input `sn>=a` is `D-TIDE`/`D-INTEGRAL` |
| distance floor `r >= a^2/(2 kappa)` on the excursion | M0F-26..M0F-29 | complete scalar chain; consumes `sn>=a` as an antecedent |
| exact rational test `d < a^2/(2 kappa)` rules out `r=d` | M0F-30, M0F-31 | pure order |
| worked rational instance `d=1/10, k=1, sigma=1/5` | M0F-32 | exact rationals |
| `eps <= 0` holds, or holds over the interval | none | `D-DYN-EPS`: hypothesis, not derived |
| tide bound `|s'| <= M` on the excursion | none | `D-TIDE`, `D-INTEGRAL`, `D-CALLER`: cited / external analysis |
| Lagrange bound `s^2 <= r^2 |u|^2` | none (antecedent of M0F-06, M0F-12, M0F-14, M0F-27) | `D-LAG1`: unproved read-only join |

No case of the child's claim is omitted: each case either has eligible rows or its non-mechanical
part is named in DROPPED with a reason. The rows do **not** prove that `eps <= 0` holds, that the
tide rate `M` exists, or that `s^2 <= r^2|u|^2`; they reorganise the algebra between those
antecedents and the floor.

## DROPPED (ineligible), with the exact reason

| id | piece dropped | why ineligible |
| --- | --- | --- |
| D-LAG1 | the Lagrange identity `|q x u|^2 + (q.u)^2 = r^2 |u|^2` and its scalar shadow `s^2 <= r^2 |u|^2` | unproved read-only join: chemlean has no vectors or cross product here. The rows take `s2<=r^2*u2` as an explicit antecedent, never derive it |
| D-LAG2 | the equality case `s^2 = r^2|u|^2` iff `q.u = 0`, needed for the `q.u=0` half of (c) both ways | unproved read-only join to the same vector identity (`s^2 = r^2 u^2 - (q.u)^2`). Only the scalar direction M0F-20..M0F-22 survives |
| D-TIDE | the tide step `|s'| <= r|U|` and `|U| <= 16a/R^3` (J2) | cited source plus read join plus external analysis: `|U|` is a hand integral of the third-body field in note 41 section 1, and `|s'|` is a cross-product derivative inequality. Nothing here is a chemlean step |
| D-INTEGRAL | the passage from `|s'| <= M` to the pointwise floor `|s(t)| >= |s0| - M T` (J3): integration of `s'` over the excursion and the reverse triangle inequality | external analysis (a definite integral and a supremum bound over a time interval); the reverse triangle over an interval is not a one-step finite algebra obligation. M0F-25/M0F-26 take `sn>=a` as an explicit antecedent |
| D-CALLER | the bound `M` on `16a^2/R^3` (or on its integral) "supplied by the caller", with note 41's `R>S` giving `M=16a^2/S^3` | structural caller input and a cited reading of note 41; no finite algebra implication produces `M` |
| D-DYN-EPS | that `eps <= 0` holds, and its persistence over the excursion | the child states this is a hypothesis, not derived; it is the pair's two-body energy and drifts in the three-body orbit. Dynamical/external analysis, and a separate statement if needed over time |
| D-STRICT | the strict claim as originally written: `eps<=0` implies `r > s^2/(2 kappa)` | false at `eps=0` (parabolic at pericentre). Not a theorem to prove; M0F-23/M0F-24 record the corrected boundary as an exact counterexample, and only the corrected (a)/(b) are kept |
| D-S0 | the direction note "the tide cannot create a spin floor from `s0=0`; a radial plunge has `s=0` and no floor" | a scope remark, not an implication; when `s0<=MT` the antecedent `a>0` of M0F-25 fails and no floor is claimed. Nothing to prove |
| D-SOURCE | the textbook Kepler problem (Goldstein; Whittaker) and note 89 (binary clock), both marked `not read` | cited sources, not read; nothing rests on them |
| D-A06 | `A06` (FTC2 / definite integrals) | ineligible by the round rule; this child's eligible rows use no integral atom (the integral is in D-INTEGRAL) |
| D-A15 | `A15` (symbolic trigonometry / `pi`) | ineligible by the round rule; this child uses no trigonometric atom |
| D-WAVE | wave-integral composition or phase averaging | ineligible by the round rule; not used anywhere in this child |

## What this does and does not do

This is a mechanical decomposition of `m0-pair-floor-from-spin`, not a proof of it and not a proof
of `M0`. It isolates 32 eligible algebra, order, substitution and exact-rational obligations. The
corrected floor (a) and its strict form (b) are fully covered by scalar rows given the Lagrange
bound; the equality condition (c) is covered only on its `eps=0` side, the `q.u=0` side being the
vector join D-LAG2. The spin floor's distance conclusion is covered given the pointwise spin floor,
which the tide supplies only through D-TIDE and D-INTEGRAL. The hypothesis `eps<=0`, the tide rate
`M`, and the Lagrange bound remain open, unweakened. No existing file was edited and no chemlean
program was written for this extraction. `--sorries` on `general_theorem.chem.py` is unchanged; the
child's own file reports `ok (6 theorems; resting 4 on assumptions)` with no `sorry`.
