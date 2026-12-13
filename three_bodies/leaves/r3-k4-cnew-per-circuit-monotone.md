# r3-k4-cnew-per-circuit-monotone

Round 3 leaf, serves k4-cnew. Kind: textbook.
Program: [r3-k4-cnew-per-circuit-monotone.chem.py](r3-k4-cnew-per-circuit-monotone.chem.py).
`uv run chemlean` on it: "ok (8 theorems; resting 7 on assumptions)". `--sorries` lists nothing.
"Resting on assumptions" means the `given` lines (the rows, the signs of constants).

## Verdict

**proved-conditional, with two corrections to the statement as posed.** Conditional on the rows leaf, itself `reduced` (sorries S1, S2, S3, S7a of the ledger).

- Part A (the monotonicity of `v_new`) is **proved** from its hypothesis, the rows. Every step is
  shown. It is conditional only because the rows (leaf `r3-k4-cnew-rows`) are a hypothesis here.
  That leaf is in the tree (status `reduced`, not proved): its size estimates rest on the sorries S1, S2,
  S3, S7a of the ledger and on quoted rows. So Part A is conditional on those too. It was read after
  the first draft of this leaf (adversarial check). Its remainder is `D0 v_new = p^2 [T + O(p)]` on the
  domain `B(d)`, with `T = Lambda X Y1` on the graph, which is the form of (R) once `M_r` covers the
  off-graph deviation.
- Part B (the contrast for `v_old`) is **proved-conditional** on the refutation S7b/R1 of the
  [source ledger](r2-g5-source-ledger.md), which has three hand steps that no program checks.

Corrections to the statement:

1. **The threshold on the phase is `K p / (Lambda |A|^2)`, not `K p / (Lambda |A|)`.**
   `X Y1 = |A|^2 sin(phi) cos(phi)`, so `|X Y1|` near `pi Z` is `|A|^2 |phi - pi Z|` and not `|A| |phi - pi Z|`.
   With `|A|` in place of `|A|^2` the stated bound is too weak when `|A| < 1`
   (program: `with_A_in_place_of_A_squared_the_threshold_is_too_weak`). Note 183 has `|A|` in the slow
   eigenvalue `sqrt(Lambda) |A|`, which is a different thing. With `|A|^2 >= c d` the threshold is
   at most `K p / (Lambda c d)`, uniform in the band, so H4 loses nothing.
2. **The sign statement needs `Lambda > 0`.** The rows give `sign(Lambda X Y1)`. The lemma says
   `sign(X Y1)`. They agree because `Lambda > 0` (note 183 (5); leaf
   [lambda-positive-both-signs](r2-g5-lambda-positive-both-signs.md): `Lambda >= 100/512` on `0 < nu <= 1/4`,
   conditional on h24's three means). Also `eps <= pi/4` is needed in "within eps of `pi Z`".

## Sources and joins made by reading

Sources, with read status:

- [r3-k4-cnew-rows](r3-k4-cnew-rows.md). **Read (statement, sections 1 and 2) in the adversarial check.** Status `reduced`; its content is the hypothesis (R) below. `Lambda >= 25/128` is also shown there from note 183 (5), with no use of h24.
- [r2-g5-source-ledger](r2-g5-source-ledger.md), sections 1, 4 to 6. **Read.** Gives `D0` as
  increment divided by `Delta = 2 pi a0 p^3`, `C_new`, `C_old`, and (6.1), (6.2).
- [Note 183](../notes/183-b-polar-torque.md), sections 1 to 3. **Read.** Gives `A = X f + Y1 g`,
  `phi = arg(X + i Y1)`, `v = (C - sigma p)/p^2`, and (5).
- [lambda-positive-both-signs](r2-g5-lambda-positive-both-signs.md). **Read.** `Lambda > 0`.
- Jordan's inequality `sin x >= 2x/pi` on `[0, pi/2]`. Textbook. **Proved here** in section 3 (concavity).
- No outside paper.

Joins that no program checks:

1. **(R), the rows.** `|D0 v_new - p^2 Lambda X Y1| <= M_r p^3` at the sections of the true flow,
   in the band, with `X, Y1` read at the **current** section. I assume the constant `M_r` already covers
   the off-graph deviation of `u` (that is `O(p)` in `T`, so `O(p^3)` in `D0 v`; ledger S5) and the
   change of `X, Y1` over one circuit (note 183 (3): `O(p^4)`).
2. **`D0 v = D0 C / p^2`.** `sigma p` is a constant, so `v_new(next) - v_new(current)` is the
   increment of `C_new` divided by `p^2`, and it is `Delta` times `D0 v_new`. `Delta > 0`, so signs agree.
3. **Section 4 (the sign claim for `v_old` and `J`).** It uses R1 of the ledger: (i) the
   other parts of `delta` at the section are `O(p^5)` in `D0`; (ii) `P0` read off note 183 (3);
   (iii) the phase advance can be a quarter turn mod `pi`. Also that `lam_0` can be chosen freely
   at fixed `(phi, v, u, X, Y1)`. The sign `+-` of `J` is not fixed by the ledger, and it is not needed here.
4. **`v_old - v_new = O(p^5)` at sections** (ledger: `C_old - C_new = O(p^7)`). Quoted from the ledger.

## 1. The statement, corrected

Notation. `s := X Y1` at the current section, `r2 := |A|^2 = X^2 + Y1^2`, `delta := phi - pi n` with
the integer `n` that makes `|delta| <= pi/2`. `Delta v := v_new(next) - v_new(current) = Delta * D0 v_new`.

**(R)** `|D0 v_new - p^2 Lambda s| <= M_r p^3`, with `Lambda > 0`, `M_r >= 0`, `0 < p`.

**Part A.** (i) If `Lambda |s| >= 2 M_r p`, then `sign(Delta v) = sign(s)` and
`|D0 v_new| >= p^2 Lambda |s| / 2`. (ii) If `|delta| <= pi/4` and

    |delta| >= 4 M_r p / (Lambda r2),                          (T)

then `Lambda |s| >= 2 M_r p`, so (i) applies; moreover `sign(s) = sign(delta)`. (iii) Hence on any run of
consecutive sections where `|delta| <= pi/4` and (T) hold, and `delta` has one sign, `v_new` is strictly
monotone: increasing if `delta > 0`, decreasing if `delta < 0`. On a region with `r2 >= c d`,
(T) is implied by `|delta| >= K p`, `K = 4 M_r / (Lambda c d)`.

**Part B.** For the physical `v_old`, `D0 v_old = D0 v_new + p^2 J + O(p^3)` (ledger (6.2), divided by `p^2`),
with `|J| <= J0 := (nu K/(2 pi gamma)) (1+X)^3`, and `J` of both signs. Then at every section with
`Lambda |s| + M p < J0` (`M` the sum of the `O(p^3)` constants), both signs of `Delta v_old` occur
for suitable phase data. In particular there is no sign statement for `v_old` per circuit on the region
`|s| < J0/Lambda`, which is of size one in `s`, and so contains every `p`-neighbourhood of `s = 0`.

## 2. Proof of Part A

(i). Write `t = Lambda s`. By (R), `D0 v_new >= p^2 t - M_r p^3` and `D0 v_new <= p^2 t + M_r p^3`.

Case `t >= 2 M_r p`. Then `t/2 - M_r p >= 0`, and `p^2 > 0`, so `p^2 (t/2 - M_r p) >= 0`, i.e.
`M_r p^3 <= p^2 t/2`. So `D0 v_new >= p^2 t - p^2 t/2 = p^2 t/2 > 0`
(program: `increment_has_the_sign_of_Lambda_s_above_the_threshold`; its one nonlinear step is
`product_of_nonnegatives_is_nonnegative`).

Case `t <= -2 M_r p`. The same with signs reversed: `D0 v_new <= p^2 t/2 < 0`
(program: `..._below_minus_threshold`).

Since `Lambda > 0`, `sign(t) = sign(s)`, and `|t| = Lambda |s|`. This is (i). The size claim
`|D0 v_new| >= p^2 Lambda |s|/2` is the same inequality. A case split on `s` is fine: the two cases
`t >= 2 M_r p` and `t <= -2 M_r p` are exactly `Lambda |s| >= 2 M_r p`. The excluded band
`|s| < 2 M_r p / Lambda` is the p-neighbourhood of `s = 0`.

(ii). Algebra: with `X = |A| cos phi`, `Y1 = |A| sin phi`, the product is
`s = r2 sin(phi) cos(phi) = (r2/2) sin(2 phi)` (program: `X_Y1_is_A_squared_sin_cos`).
Put `phi = pi n + delta`. Then `sin(2 phi) = sin(2 delta)`, for any integer `n`. So
`s = (r2/2) sin(2 delta)`, and `sign(s) = sign(delta)` for `|delta| < pi/2`, in every
alignment `n`, even and odd.

Jordan: `sin x >= 2x/pi` on `[0, pi/2]`. Proof: `sin` is concave on `[0, pi]`, so on `[0, pi/2]` it lies
above the chord from `(0, 0)` to `(pi/2, 1)`, which is `2x/pi`. For `|delta| <= pi/4`, `x = 2|delta| <= pi/2`, so
`|sin 2 delta| >= 4|delta|/pi`, and

    |s| >= (r2/2)(4 |delta|/pi) = 2 r2 |delta| / pi  >=  r2 |delta| / 2     (2/pi > 1/2).

If (T) holds, `Lambda |s| >= Lambda r2 |delta|/2 >= 2 M_r p` (program:
`threshold_on_phase_distance_gives_threshold_on_X_Y1`). That is the premise of (i).

(iii). `Delta v` has the sign of `s`, i.e. of `delta`, at each section of the run. If `delta`
keeps one sign along the run, `Delta v` has the same strict sign each time: `v_new` is strictly monotone.
Nothing here says the run is long. By `D0 phi = p^2 v + O(p^3)`, `delta` moves by `O(p^2)` per circuit,
so a run in `|delta| >= K p` lasts about `K/(p |v|)` circuits when `v` has the right sign and `v` is not
small. This remark is not used above. Whether a barrier argument can use such runs is for H4.

## 3. The contrast, Part B

By ledger (6.1), (6.2): `D0 C_old - D0 C_new = p^4 J + O(p^5)`, with
`J = +- (nu K/(4 pi gamma))(1+X)^3 [cos 2 lam_1 - cos 2 lam_0]`. Divide by `p^2`: `D0 v_old = D0 v_new + p^2 J + O(p^3)`.
With (R), `D0 v_old = p^2 (Lambda s + J) + e`, `|e| <= M p^3`.

The bracket is `-2` when `lam_0 = 0` and the advance `lam_1 - lam_0` is a quarter turn mod `pi`, and `+2` when
`lam_0 = pi/2` at the same advance. So `J = +J0` and `J = -J0` both occur at fixed `(phi, v, u, X, Y1)`, with
`J0 = (nu K/(2 pi gamma))(1+X)^3 > 0` for `|X| < 1` (join 3). The size `J0` has no `p` in it, so it is
of the order `p^2` in `D0 v_old` exactly like `p^2 Lambda s`.

If `J0 > Lambda |s| + M p` then `p^2 (J0 +- Lambda s - M p) > 0`, so `D0 v_old > 0` for `J = +J0` and
`D0 v_old < 0` for `J = -J0` (program: `the_old_variable_takes_both_signs_when_J_beats_Lambda_s`).
Whatever the sign of `s`, one of the two has the sign opposite to `s`. So on `|s| < J0/Lambda - M p/Lambda`
the sign of the per-circuit increment of `v_old` is **not** the sign of `s`, for suitable phase data.
This covers `|s| <= 2 M_r p/Lambda`, and indeed all of `|s| = O(1)` small enough, which is wider than the
region (T) of Part A. Where `Lambda |s| > J0 + M p` the sign of `s` wins for `v_old` too, but that is the
region of order-one `|s|` and not a `p`-neighbourhood, so it does not serve H4 near `phi in pi Z`.

**Sums are fine.** `sum_{j<N} p^2 J_j` telescopes, because `J_j` is `delta(end_j) - delta(start_j)` up to `O(p^5)` per
circuit, and `end_j = start_{j+1}` (ledger, section 6; program: `sum_of_circuits_of_the_J_terms_telescopes`).
So over `N` circuits `v_old - v_new` changes by the end values only, `O(p^5)` each (join 4). Hence
`v_old(N) - v_old(0) = [v_new(N) - v_new(0)] + O(p^5)` (the `O(p^3)` per-circuit errors in `e` do add up,
as they do in `v_new`, and are part of its `M_r p^3`). The usable statement: a barrier on `v_new`, then pass to
`v_old` at section times with a cost `O(p^5)` in `v`.

## 4. What this leaves for H4

1. Use `C_new`, and the region `|phi - pi Z| >= 4 M_r p/(Lambda |A|^2)` (this is (T)) with `eps <= pi/4`. Not `|A|`.
   (The sharper `pi M_r p/(Lambda |A|^2)` also works, from `|s| >= 2 r2 |delta|/pi` in section 2, but (T) is what is proved.)
   The sign claim needs `s != 0`; if `M_r = 0` and `s = 0` the increment is `0`, not strict.
2. Do not use per-circuit monotonicity near `phi in pi Z`, where `|s| < 2 M_r p/Lambda`. There the
   rows only give `|D0 v_new| <= 3 M_r p^3`, no sign.
3. (R) with a stated `M_r` is the content of `r3-k4-cnew-rows`. This leaf proves nothing about it.
   If that leaf's remainder is `O(p^3)` only on the graph, then `M_r` must be enlarged by the
   `O(p)` slow-manifold deviation (ledger S5): still `O(p^3)`, but a different constant.

## Checks

`uv run chemlean three_bodies/leaves/r3-k4-cnew-per-circuit-monotone.chem.py`: ok, 8 theorems.
`--sorries`: none. Ruff and the test suite were not run, as instructed. `general_theorem.chem.py` was not
touched, so its `--sorries` was not run.
