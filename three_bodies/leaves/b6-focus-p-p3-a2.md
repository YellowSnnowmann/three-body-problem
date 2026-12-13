# b6-focus-p-p3-a2: the P3 child, the exact threshold, and the precise blockers

Parent P: recognise a final zero-speed escape. Child **p3** of [LEAF_B.md](../../LEAF_B.md):
*given the departure, verify the floor on the whole tail, including equality at the limiting
periapse.* Assigned residuals: the close limit binary, strict tail clearance, effective
limiting-spin estimates, the certified prefix, the degenerate coefficients and drift, the
circular forced eccentricity, and computable separation on the equality face.

**Status: reduced. Not closed.** `strict_closed = false`. This attempt does two things that
the first attempt ([b6-focus-p-p3-a1](b6-focus-p-p3-a1.chem.py), read) did not:

1. **It reduces the whole floor to one scalar comparison.** With `a = a_inf`, `e = e_inf`,
   `S = |s_inf|^2` and `Sstar = m d (2 - d/a)`, the periapse `rho = a(1-e)` is at least `d`
   exactly when `S >= Sstar`, and equals `d` exactly when `S = Sstar`. This one identity
   unifies the strict case and the equality face and turns both into a comparison of one
   computable real with fixed algebraic data. It is proved, with no square root and no
   `sorry`, in `the_spin_threshold_factorisation` and the four threshold theorems.
2. **It runs an adversarial search and reports a refutation of the literal child.** Read as
   "H1 to H5 imply the floor", the child is **false**: a departure with `|s_inf| = sigma` and
   `sigma^2 < m d` has `rho_inf < d`; `d > a_inf` gives `rho_inf < d`; and at exact equality
   `G > 0` gives a hit. Under the parent's ambient `NOHIT` the floor is *true* (so P3 is a
   certificate problem, not a consistency problem), but it is not a consequence of the
   departure data alone.

Program: [b6-focus-p-p3-a2.chem.py](b6-focus-p-p3-a2.chem.py). It proves 21 exact theorems
with **zero `sorry`**, `ok (21 theorems; resting 20 on assumptions)`. It proves no dynamical
statement. The analytic inputs are named as blockers here, not hidden as steps.

## Joins made by reading (no program checks these)

- **J-1 (the close limit binary).** From [p3-limit-binary-exists](p3-limit-binary-exists.md)
  (read): under H1 to H5 the elements `eps, s, A` and `N` converge, `rho(t) = a(t)(1-e(t)) ->
  rho_inf`, `|s_inf| >= sigma/2`, `rho_inf >= sigma^2/(8m)`, with error `C R^(-3/2)`. This is
  a hand proof, conditional on H1 to H5. It is the first blocker, not reproved here.
- **J-2 (passage identity).** From [p3-limit-periapse-equality](p3-limit-periapse-equality.md)
  (read, Lemma 1): at a periapse passage `r(t_k) = rho(t_k)`. So the floor question is about
  the osculating periapse at the apse times.
- **J-3 (the leading drift).** Its section 5: the leading `R^-3` coefficient of `rho'` is
  `G = (15/2) m3 a^(5/2) m^(-1/2) e sqrt(1-e^2) n_x n_y`, `n_x = N_inf . e_hat`,
  `n_y = N_inf . y_hat`. Used here as the model `C e sqrt(1-e^2) n_x n_y` with `C > 0`.
- **J-4 (the next coefficients).** Its section 9: the order-`R^-2` coefficient `D` and the
  order-`R^(-5/2)` octupole are **stated, not derived** for an escape. Not checked here.
- **J-5 (the prefix).** `H_prefix` is [p1-certified-prefix](p1-certified-prefix.md), status
  **gap** (header and sections 0 to 1 read): the finite floor on `[0, T_tail]`.
- **J-6 (H16 / P2).** The critical-shot reading is [b4-x-integration-p-node](b4-x-integration-p-node.md)
  and [b4-a-admission-p2-separation-certificate](b4-a-admission-p2-separation-certificate.md)
  (both read in full). The separation metatheorem (Theorem S) is used for the equality-face
  barrier; it is not reproved.

## Sources, and whether they were read

| Source | Status |
| --- | --- |
| `b4-x-integration-p-node.md`, `b4-x-integration-fix-poq-assembly.md` | read in full |
| `b4-a-admission-p2-separation-certificate.md`, `b4-a-admission-p3-limit-clearance-total.md` | read in full |
| `p3-limit-binary-exists.md`, `p3-strict-limit-clearance.md`, `p3-limit-periapse-equality.md` | read in full |
| `b6-focus-p-p3-a1.chem.py`, `b6-focus-p-p2-a1.md` | read |
| `p1-certified-prefix.md` | header, status and sections 0 to 1 read |
| `LEAF_B.md` (P and P3 rows), `CONTINUE.md` | read |
| chemlean `docs/specs/language.md`, `every-case.md` | read |
| notes 15, 16, 101, 108, 132 | **not read**; enter only as the named hypotheses |
| McGehee, BFM, GMPS, Pila-Wilkie, Post | **quoted, not read**; nothing rests on them |

No external paper is leaned on. No float is used.

## 0. The child, and the two readings that matter

Fix rational positive masses, `G = 1`, a rational floor `d > 0`, a far body `k`, and the
inner pair `p`. Let `a = a_inf`, `e = e_inf`, `S = |s_inf|^2` be the limit binary of J-1, and
let `rho_inf = a(1-e)` be its periapse.

- **(U) universal reading.** *H1 to H5 imply that every gap on the tail is at least `d`.*
  This is what the child literally says. Section 2 shows it is **false**.
- **(C) certificate reading.** *The parent's ambient `Q` hypothesis `NOHIT` already gives every
  gap `>= d`; P3 must certify the floor on the tail from finite departure data.* This is the
  reading used by node P, and it is a *decision* problem. Section 1 reduces it to one scalar
  comparison; Section 3 says which cases are effective and which need a separation.

The two readings must not be mixed. A proof of (U) would be a proof of the parent from the
departure alone, which is not true. A proof of (C) is a finite certificate, which is blocked
at the equality face.

## 1. The exact reduction: one scalar threshold

The floor is `a(1-e) >= d`. The algebra is elementary but it is the whole content of the
strict case and the equality face, so it is worth stating exactly. All of the following are
checked.

**Lemma T (threshold).** Let `a > 0`, `d > 0`, `e >= 0`, and `S = m a (1 - e^2)`,
`Sstar = m d (2 - d/a)`. Then:

- `a(1-e) >= d` `<=>` `S >= Sstar` (with `d <= a`);
- `a(1-e) <= d` `<=>` `S <= Sstar` (with `d <= a`);
- `a(1-e) = d` `<=>` `S = Sstar`.

*Proof.* `S - Sstar = (m/a) (a(1-e)-d) (a(1+e)-d)`, and the second factor is nonnegative when
`d <= a`, with equality only in the degenerate case `d = a, e = 0` where the first factor is
also zero. Each implication follows. Program: `the_spin_threshold_factorisation`,
`the_floor_holds_above_the_spin_threshold`, `the_floor_fails_below_the_spin_threshold`,
`the_spin_threshold_follows_from_the_floor`, `the_equality_face_is_the_spin_threshold`, `the_spin_threshold_below_follows_from_the_floor`,
`the_spin_threshold_from_periapse_equality`.

**Corollary (the case split).**

- `d > a_inf`: `rho_inf <= a_inf < d`, so the floor fails. This is a hit. Checked
  (`the_floor_fails_when_the_floor_exceeds_the_semi_major_axis`).
- `d <= a_inf` and `S > Sstar`: `rho_inf > d`, strict clearance.
- `d <= a_inf` and `S = Sstar`: `rho_inf = d`, the equality face.
- `d <= a_inf` and `S < Sstar`: `rho_inf < d`, a hit.

So "strict tail clearance" and "the equality face" are the two sides of one comparison
`S` vs `Sstar`. `S = |s_inf|^2` is a computable real (J-1 gives an enclosure from a large
enough `t`), and `Sstar = m d (2 - d/a_inf)` is fixed by the algebraic data (I.3 of
`b4-a-admission-p3-limit-clearance-total`). The equality face is exactly `S = Sstar`.

## 2. The adversarial search: the literal child is refuted

There is **no counterexample to the floor under the parent's ambient `NOHIT`**: `NOHIT` *is*
the statement that every gap is `>= d`, so the floor holds on any kind-P orbit. The search
therefore tests (U), and finds three exact families where the departure data do not force the
floor. None is a construction of a real three-body orbit; each is a statement that the listed
hypotheses are consistent with the negation, so the conclusion is not a consequence.

**C1. A small limit spin gives a hit (hypotheses insufficient).** H4 gives only
`|s_inf| >= sigma`. Take `|s_inf| = sigma` and `sigma^2 < m d`. Then
`rho_inf = sigma^2/(m(1+e)) <= sigma^2/m < d`. The inner pair reaches `d` at a periapse: a
hit. So the floor is an **extra scalar condition**, not a corollary of H1 to H5. Checked
(`the_departure_bounds_do_not_force_the_floor`). This is the cleanest refutation of (U).

**C2. A floor above the semi-major axis gives a hit.** If `d > a_inf` then
`rho_inf <= a_inf < d` for every `0 <= e < 1`. Checked
(`the_floor_fails_when_the_floor_exceeds_the_semi_major_axis`). The clearance branch therefore
requires `d <= a_inf`, which is a test on the data.

**C3. At exact equality the limit binary does not decide the verdict.** On the equality face
`rho_inf = d`, the gap at the `k`-th passage is `-G x_k + err`, `x_k = R_k^(-3/2) > 0`,
`|err| <= eta x_k`, `eta < |G|` (J-3). If `G > 0` the gap is negative: the periapse passes
below `d`, a **hit**. If `G < 0` every later gap is positive and tends to `d`: **grazing
clearance**. Both are checked (`a_positive_leading_drift_at_equality_is_a_hit`,
`a_negative_leading_drift_at_equality_is_a_grazing_floor`). The coefficient is
`G = C e sqrt(1-e^2) n_x n_y`; reflecting `n_x` flips `G` while fixing `(a, e, S)` and hence
the whole limit binary (`the_leading_drift_is_odd_in_the_transverse_direction`). So
**`rho_inf = d` does not imply clearance**: the sign of `n_x n_y` is orientation data that the
limit binary does not carry. This is the sharpest correction: the equality face is two
conditions, `S = Sstar` *and* `G <= 0`, not one.

**C4. The circular limit kills the leading drift.** If `e = 0` then `G = 0` identically, and
the equality face is `d = a_inf` (`the_circular_limit_kills_the_leading_drift`,
`the_circular_equality_face_is_the_semi_major_axis_equality`). The verdict is then carried by
the competition of `a - a_inf = O(R^-3)` and the forced eccentricity `e ~ R^(-5/2)` (r6, cited
but not worked in the leaves read). It is not decided by the leading coefficient, and it is
not derived here. This is the circular forced-eccentricity residual.

**C5. A degenerate leading drift does not end the ladder.** `G = 0` holds when `n_x = 0` or
`n_y = 0` (or `e = 0`). With `n_x = 0`, the next coefficient `D = (w.e) n_y + n_x (w.y)`
reduces to `(w.e) n_y`, which is **not** forced to vanish; the concrete witness `n_y = 1`,
`w.e = 1` gives `D = 1` (`a_degenerate_leading_drift_reduces_the_next_coefficient`,
`the_next_coefficient_can_be_nonzero_when_the_leading_one_vanishes`). So `G = 0` needs `D`,
and if `D = 0` the octupole at `R^(-5/2)`, neither derived for an escape (J-4). This is the
degenerate-coefficients residual.

**C6. The prefix and the limit are not finite objects yet.** The floor on `[0, T_tail]` is
`H_prefix` (J-5, status gap), and the limit binary itself is the hand proof J-1 with constants
that are computable but not written out. A float run would be a guess, not a proof; none is
used.

**Verdict of the search.** No counterexample to (C): under `NOHIT` the floor is true, and the
case split of Section 1 covers every input. But (U) is false, and (C) is a decision, not a
theorem. The child cannot be "proved" without the decision, and the decision is blocked at
the equality face.

## 3. The alternative exact route: the threshold certificate

The positive content is the strongest true statement, and it is finite except at the face.

**Strict case (`S != Sstar`).** A rational enclosure `[S_lo, S_hi]` of `S` with `S_lo > Sstar`
proves `rho_inf > d`, hence strict clearance; an enclosure with `S_hi < Sstar` proves
`rho_inf < d`, hence a hit. The enclosure is effective: J-1 gives `|S - S_at_t| <= C_S
R(t)^(-3/2)`, and `S/(2m) <= rho_inf <= S/m` converts it to a periapse enclosure with
explicit rational factors (`the_limit_periapse_is_bracketed_by_the_limit_spin`,
`an_enclosure_of_the_spin_above_the_threshold_decides_clearance`). This closes the strict
branch of P3 whenever `rho_inf != d`, with no separation and no open reduction beyond J-1.
The wall time is `T_tail = max(T0, 2K/delta)` with `delta = rho_lo - d`, as in
[p3-strict-limit-clearance](p3-strict-limit-clearance.md) (read).

**Equality face (`S = Sstar`).** Two independent conditions remain:

1. **Being on the face is a zero test.** `S = Sstar` is equality of a computable real with
   fixed data. Its decision is `Pi^0_1`; by Theorem S of
   `b4-a-admission-p2-separation-certificate` it is decidable iff a computable separation
   `phi` exists with `S != Sstar => |S - Sstar| >= phi`. No uniform `phi` can work: the
   nonzero gaps accumulate at zero (`no_uniform_separation_exists_at_the_equality_face`,
   model `1/n`). This is the same barrier as P2, inherited through the scalar `S` (III.5 of
   `b4-a-admission-p3-limit-clearance-total`).
2. **Given the face, the verdict is the drift sign.** `G < 0` clears (grazing), `G > 0` hits
   (C3). `G != 0` is decidable from an enclosure of `n_x n_y` that misses `0`; `G = 0` needs
   `D`, then the octupole, then the circular forced eccentricity (C4, C5), none derived.

So the equality face is **not finitely closed**. The certificate is sound; its completeness
is exactly (1) plus (2). This matches the residual list one for one.

## 4. The precise blockers, one per assigned residual

| Residual | Status in this attempt |
| --- | --- |
| close limit binary | J-1, a hand proof (H1-H5 => convergence); not formalized |
| strict tail clearance | reduced to `S_lo > Sstar`; effective given J-1 and the enclosure, checked |
| effective limiting-spin estimates | `S/(2m) <= rho_inf <= S/m` and the `S` enclosure, checked; the J-1 constants are computable but unwritten |
| certified prefix | `H_prefix`, status gap (p1-certified-prefix) |
| degenerate coefficients / drift | `G = 0` needs `D`, then the octupole; `D` and octupole not derived for an escape (J-4) |
| circular forced eccentricity | `e = 0` kills `G`; the `R^(-5/2)` competition is not worked |
| computable separation on the equality face | no uniform `phi`; zero test is `Pi^0_1`; open (same as P2) |

Five of the seven are reduced to named analytic inputs of other leaves. The last two are the
genuine open content at the face.

## 5. Checks run

```sh
uv run chemlean three_bodies/leaves/b6-focus-p-p3-a2.chem.py
uv run chemlean --sorries three_bodies/leaves/b6-focus-p-p3-a2.chem.py
uv run ruff check three_bodies/leaves/b6-focus-p-p3-a2.chem.py
uv run ruff format --check three_bodies/leaves/b6-focus-p-p3-a2.chem.py
```

Results on 2026-12-13:

```text
three_bodies/leaves/b6-focus-p-p3-a2.chem.py: ok (21 theorems; resting 20 on assumptions)
--sorries: no sorry
ruff check: All checks passed!
ruff format --check: 1 file already formatted
```

The 20 "on assumptions" are the `given` hypotheses of the scalar theorems. One theorem
(`the_next_coefficient_can_be_nonzero_when_the_leading_one_vanishes`) rests on nothing. Every
checked number is an exact fraction; no float is used. No existing proof, no chemlean source
and no `general_theorem.chem.py` was edited. `general_theorem.chem.py --sorries` was not run:
it was not changed, and its sole `sorry` `what_is_left_is_open` is untouched.

## 6. What is shown, and what is not

**Shown, and exact (machine-checked):** the threshold
`a(1-e) >= d <=> |s_inf|^2 >= m d (2 - d/a)`, in both directions and at equality; the
`eta < |G|` sign table for the drift; the oddness of `G` in `n_x`; the small-spin, `d > a`,
and circular refutations of the naive reading; the algebraic reduction of the next
coefficient; the `S/(2m) <= rho_inf <= S/m` enclosure; the `1/n` no-separation model.

**Shown by hand (J-1, J-2, J-3):** convergence of the limit binary and the passage identity;
the leading rho drift and its integration to `R^(-3/2)`.

**Not shown, and not claimed:** that H1 to H5 imply the floor (they do not; Section 2); that a
kind-P start with `rho_inf = d` and `G = 0` exists, or that its verdict is any given value;
the order-`R^-2` coefficient `D`, the octupole, or the circular forced eccentricity for an
escape; a computable separation `phi`; the prefix certificate; an explicit effective `S0`.
No rational start is decided in either direction. Node P is **not** closed.

**What would close P3.** One of: (i) a computable separation `phi` for `S` against `Sstar` on
the whole family (then the face is decidable, and `G != 0` finishes the verdict); (ii) the
derived `D` and octupole for an escape plus the circular forced eccentricity (then the
degenerate face is decided at a finite order); or (iii) a proof that no kind-P start reaches
`S = Sstar` with the unresolved degeneracy (an existence statement, not a search). None is
established in the corpus read here.
