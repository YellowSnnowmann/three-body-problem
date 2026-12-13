# h6-shared-join-14-h-cauchy-factor-two: the factor-two Cauchy bound on the displaced path

Shared join **h-cauchy-factor-two** (a Cauchy estimate, not a chemlean rule). This file closes,
once, the arithmetic-analytic step that [h4-k3-twist-fixed-tube-majorant]
(h4-k3-twist-fixed-tube-majorant.md) uses at section 8, line 370, and that its reviewer nit (a)
identified: on the `delta`-shrunk tube the honest Cauchy bound for the **displaced path** is
`sup |DX_chi| <= 2||chi||/delta`, not `||chi||/delta`; since `||chi||/delta <= 1/K <= 1/2`, the
reciprocal-Jacobian bound `|(DPhi^chi_s)^{-1}| <= e` still holds. No consumer statement changes.

**Status: proved; not strictly closed, for the tree's own analysis-base reason.** Every step is
shown below. There is no `sorry`, no join made only by reading, no open reduction, and no missing
case. The proof rests on the standard analysis base of section A (holomorphic ODE flow, Cauchy's
derivative estimate, Gronwall), which chemlean cannot check. By [H-CLOSURE](H-CLOSURE.md) that is
the same bar the consumer already records for its section 8; therefore `strict_closed = false` and
the residual is the analysis base. No chemlean rule is missing and no PR to chemlean is proposed.

## The shared statement

Let `N >= 1`, let `T` be an open subset of `C^N`, and let `0 < delta <= 1`. Write

    T_delta = { z in T : dist(z, T^c) > delta }.

Let `chi : T -> C` be holomorphic, with Hamiltonian field `X_chi = J grad chi` (`J` the standard
symplectic matrix), and put

    ||chi|| = max( sup_T |chi| , sup_T |X_chi| ),

assumed finite. Let `K >= 2` be a fixed number with `K ||chi|| <= delta`. Let `Phi_s = Phi^chi_s`
be the flow of `X_chi`.

**SS (factor-two Cauchy on the displaced path).**

1. **(Collar.)** For every `z in T_delta` and every `|s| <= 1`, `Phi_s(z)` is defined,
   `|Phi_s(z) - z| <= ||chi|| <= delta/2`, and `dist(Phi_s(z), T^c) > delta/2`.
2. **(Factor two.)** For every such `z, s`,
   `|DX_chi(Phi_s(z))| <= 2 ||chi|| / delta`.
3. **(Reciprocal Jacobian.)** For every such `z, s`,
   `|(DPhi_s(z))^{-1}| <= e`.

`| |` is the Euclidean norm on `C^N`, and on linear maps the induced operator norm. Any fixed
equivalent norm changes only fixed factors, which the consumer absorbs into `K`; the Euclidean
choice makes the Cauchy factor exactly `2`.

**Why the factor two is the honest one.** On `T_delta` itself the sharper bound
`sup_{T_delta} |DX_chi| <= ||chi||/delta` is true, because `B(z, delta) subset T` there. It does
**not** apply at `Phi_s(z)`: the displaced point need not lie in `T_delta`, and the largest ball
around it that is guaranteed to lie in `T` has radius `delta/2`. The path is a collar path of
width `delta/2`, not a `T_delta` path. Both constants are finite and `p,d`-free; the correction is
by the fixed factor `2`, and section D shows that the exponent it produces is still at most `1`.

## Consumer

Only one consumer is listed in the task.

* **h4-k3-twist-fixed-tube-majorant** (h4-k3-twist-fixed-tube-majorant.md), section 8, Lemma 8.1,
  field part, line 370, and section 11 item (iii). Its instance is checked in section F below: the
  tube is its `T = T_r` from Corollary 5.2, `chi = chi_D`, the `delta` is the one of its statement
  item 3 (`0 < delta <= 1`), the norm `||chi||` is the same combined function/field norm, and `K`
  is its fixed constant, taken `>= 2`. The estimate supplies the two factors
  `2/delta` and `e` in its displayed chain; the consumer's conclusion
  `||P_vG - G|| <= (K/delta) ||chi|| m(G)` is unchanged.

A related occurrence (not a task consumer): the same one-inverse-width lemma appears in
[h4-k3-twist-umean-chg-table](h4-k3-twist-umean-chg-table.md) around lines 418-422. I read only
that excerpt; that file states `K >= 1` and applies `sup_{T_delta}` directly at the displaced
point, so it would need the same enlargement to `K >= 2` and the collar replacement of section C.
This file does not claim to close that occurrence.

## Sources actually read

* [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md): **read in full**, all
  sections 1 to 12, including the statement of NF-MAJORANT, Lemma 8.1 and its field part at line
  370, the standard-analysis list of section 10 (T-Cauchy), and the fifth-pass review in section
  11. This file proves exactly the Cauchy/reciprocal step used there.
* [h4-k3-twist-fixed-tube-majorant.chem.py](h4-k3-twist-fixed-tube-majorant.chem.py): **read in
  full**, including `the_cauchy_radius_fits_the_displacement` and
  `the_pullback_field_is_the_inverse_jacobian`.
* [h6-shared-join-real-slice-identity](h6-shared-join-real-slice-identity.md): **read in full**,
  as the format precedent for a shared join proved once; it is not a premise.
* [H-CLOSURE](H-CLOSURE.md): **read**, sections 1, 2 and 5, for the strict-closure rule and the
  analysis-base bar.
* chemlean's `docs/specs/language.md` (the editable checkout): **read in full**, before writing the
  companion program.
* [h4-k3-twist-umean-chg-table](h4-k3-twist-umean-chg-table.md): lines 395-430 only (the related
  occurrence above); **not** used as a premise.
* Note 52 and the downstream mixed-flow leaf are named by the consumer; this file does not use
  them and I did not read them for this step.

No external paper or textbook is quoted. The standard analysis of section A is recalled and
stated, not looked up.

## Joins made by reading (none)

No assertion of another leaf or note is a premise. The only inputs are the standard analysis
facts A1-A4 below, all textbook statements, each stated precisely. In particular, the consumer's
Lemma 3.1 (Picard) and Lemma 4.1 (uniform flow) are not imported as black boxes: the local flow
facts we need are the standard ODE theorem A3, and the continuation argument of section B uses
only A1 and A3.

A parallel shared-join file `h6-shared-join-5-h-cauchy-estimate.md` states the polydisc estimate
itself; I read its head and consumer list only. It is not a premise here: A2 is restated below
with its one-line proof from the one-variable Cauchy formula, so this file does not depend on that
leaf. Its item 3 (the sharper direct bound `sup_{T_delta}|DX_chi| <= ||chi||/delta`) is the bound
of Remark C.2 that does not transport to the displaced point.

## A. Standard analysis base (stated, not read)

**A1 (distance is 1-Lipschitz).** For a set `A` and points `x, y`,
`|dist(x,A) - dist(y,A)| <= |x - y|`. Proof: for `a in A`, `|x-a| >= |y-a| - |x-y|`; take the
infimum over `a`, then exchange `x` and `y`. This is elementary.

**A2 (Cauchy's derivative estimate).** Let `F : B(w,r) -> C^N` be holomorphic and
`sup_{B(w,r)} |F| <= M`. Then `|DF(w)| <= M/r` for the operator norm. Proof: for unit vectors
`u, v in C^N`, the scalar function `g(t) = <F(w + t u), v>` is holomorphic on `|t| < r` with
`|g| <= M`; Cauchy's integral formula in one variable gives `|g'(0)| <= M/r`. Since
`g'(0) = <DF(w) u, v>`, taking the supremum over unit `u, v` gives `|DF(w)| <= M/r`. (For a
matrix this is the operator norm, not a coordinatewise bound; it carries no dimension factor.)

**A3 (flow of a holomorphic vector field).** Let `X` be a holomorphic vector field on the open set
`T`.

* (a) For each `w in T` there is a local holomorphic flow `Phi_s(w)`, jointly holomorphic in
  `(w,s)`, with `Phi_0(w) = w` and `d/ds Phi_s(w) = X(Phi_s(w))`.
* (b) It obeys the integral equation
  `Phi_s(w) = w + int_0^s X(Phi_u(w)) du`.
* (c) It is differentiable in `w`, and `DPhi_s(w)` obeys the variational equation
  `d/ds DPhi_s(w) = DX(Phi_s(w)) DPhi_s(w)`, `DPhi_0(w) = I`.
* (d) Group law: `Phi_{s+t} = Phi_s o Phi_t`, and
  `(DPhi_s(w))^{-1} = DPhi_{-s}(Phi_s(w))`.
* (e) Continuation: if a trajectory stays at positive distance from `T^c` on a closed parameter
  interval, the flow extends over that interval.

These are the standard local existence, uniqueness and differentiability theorems for a
holomorphic ODE, plus the group law. They are already the analysis the consumer's section 10 uses
(T-uniqueness, Picard iteration); no problem-specific claim is hidden here.

**A4 (Gronwall, proved inline).** Let `y : [0,T] -> [0,inf)` be continuous and `a >= 0`. If
`y(s) <= y(0) + a int_0^s y(u) du` for `0 <= s <= T`, then `y(s) <= y(0) e^{a s}`. Proof: put
`Y(s) = y(0) + a int_0^s y(u) du`. Then `Y' = a y <= a Y` and `Y(0) = y(0)`; hence
`(e^{-a s} Y)' = e^{-a s}(Y' - aY) <= 0`, so `e^{-a s} Y(s) <= y(0)`, giving
`Y(s) <= y(0) e^{a s}`; and `y(s) <= Y(s)`. For `s < 0` apply the same argument to the reversed
parameter. This is proved, not assumed.

## B. The flow stays in the `delta/2` collar

**Lemma B.1 (collar).** Let `z in T_delta` and `|s| <= 1`. Then `Phi_s(z)` is defined,
`|Phi_s(z) - z| <= ||chi|| <= delta/2`, and `dist(Phi_s(z), T^c) > delta/2`.

*Proof.* Put `r_0 = dist(z, T^c) > delta`. Consider first `s in [0,1]`. Let `b` be the supremum of
those `b' in [0,1]` for which the flow exists on `[0,b']` and
`dist(Phi_u(z), T^c) > delta/2` for every `u in [0,b']`. The set is nonempty (`b' = 0`), because
`r_0 > delta > delta/2`.

For `u in [0,b]` the path is in `T`, so by A3(b) and A1,

    |Phi_u(z) - z| <= int_0^u |X_chi(Phi_t(z))| dt <= u ||chi|| <= ||chi||,
    dist(Phi_u(z), T^c) >= r_0 - |Phi_u(z) - z| >= r_0 - ||chi|| >= r_0 - delta/2 > delta/2.

The last inequality is strict with margin `r_0 - delta > 0`. The points `Phi_u(z)`, `u in [0,b]`,
therefore lie in a fixed compact subset of `T` (at distance at least
`delta/2 + (r_0-delta)/2`, say, from `T^c`). By A3(e) the flow extends past `b`; by continuity of
`u |-> dist(Phi_u(z), T^c)` the inequality `dist > delta/2` persists on a slightly larger interval.
This contradicts the maximality of `b` unless `b = 1`. Hence the flow exists on `[0,1]`, and the
displayed bounds hold there; in particular `|Phi_u(z)-z| <= ||chi|| <= delta/K <= delta/2` and
`dist(Phi_u(z), T^c) > delta/2`.

The same argument on `[s,0]` (equivalently, applied to the time-reversed field `-X_chi` and
parameter `-s`) gives the result for `|s| <= 1`. ∎

## C. The factor-two Cauchy estimate

**Lemma C.1.** For `z in T_delta` and `|s| <= 1`, put `w = Phi_s(z)`. Then

    |DX_chi(w)| <= 2 ||chi|| / delta.

*Proof.* By Lemma B.1, `dist(w, T^c) > delta/2`; hence the open ball `B(w, delta/2)` lies in `T`.
On that ball `|X_chi| <= sup_T |X_chi| <= ||chi||`. Apply A2 to `F = X_chi`, `r = delta/2`,
`M = ||chi||`:

    |DX_chi(w)| <= M/r = ||chi|| / (delta/2) = 2 ||chi|| / delta.  ∎

**Remark C.2.** The direct estimate on `T_delta` is `|DX_chi(z)| <= ||chi||/delta`, using the ball
`B(z, delta)`. It cannot be transported to `w`: if `dist(z, T^c) = delta + epsilon` and the
displacement is `delta/2`, then `dist(w, T^c) = delta/2 + epsilon`, and a ball of radius `delta`
around `w` meets `T^c`. The factor `2` is exactly the ratio `delta / (delta/2)`.

## D. The constant check

**Lemma D.1.** Let `K >= 2` and `K ||chi|| <= delta`. Then, with `q = ||chi||/delta`,

    q <= 1/K <= 1/2,      2 q <= 2/K <= 1,      ||chi|| <= delta/K <= delta/2.

*Proof.* Divide `K ||chi|| <= delta` by `K delta > 0`: `q <= 1/K`. Since `K >= 2`, `1/K <= 1/2`.
Multiply `q <= 1/K` by `2`: `2q <= 2/K`; and `K >= 2` gives `2/K <= 1`. The last line is the same
division multiplied by `delta`. ∎

## E. The reciprocal-Jacobian bound

**Lemma E.1.** For `z in T_delta` and `|s| <= 1`,

    |(DPhi_s(z))^{-1}| <= e.

*Proof.* By Lemma D.1, `a := 2 ||chi|| / delta <= 1`.

*Direct derivative.* Let `u` run over the interval between `0` and `s`. By Lemma B.1 the path
`Phi_u(z)` is defined and lies at distance `> delta/2` from `T^c`; by Lemma C.1,
`|DX_chi(Phi_u(z))| <= a` for every such `u`. Put `y(u) = |DPhi_u(z)|`. The variational equation
A3(c) gives

    y(u) <= 1 + a int_0^{|u|} y(v) dv.

Gronwall A4 gives `y(u) <= e^{a |u|}`. Since `a <= 1` and `|u| <= 1`, this is at most `e`. Hence
`|DPhi_s(z)| <= e` as well.

*Reciprocal.* By A3(d), `(DPhi_s(z))^{-1} = DPhi_{-s}(Phi_s(z))`. The point `Phi_s(z)` lies at
distance `> delta/2` from `T^c` (Lemma B.1), and the reversed path
`Phi_{-u}(Phi_s(z)) = Phi_{s-u}(z)`, `0 <= u <= |s|`, is the same path segment, hence again at
distance `> delta/2`. The direct argument just given, applied to this starting point and parameter
`-s` (whose absolute value is `<= 1`), yields
`|DPhi_{-s}(Phi_s(z))| <= e`. Therefore `|(DPhi_s(z))^{-1}| <= e`. ∎

## F. The consumer's instance, checked

Take the setting of [h4-k3-twist-fixed-tube-majorant](h4-k3-twist-fixed-tube-majorant.md).

1. **The tube and `delta`.** `T = T_r` is open in `C^{2n}` and `g_s(T) = T` (Lemma 5.1 and
   Corollary 5.2). The statement item 3 works with `0 < delta <= 1`, and
   `T_delta = {z in T : dist(z, T^c) > delta}` is exactly the set used there.
2. **`chi` and its norm.** `chi = chi_D` is holomorphic on `T` and `X_chi` is holomorphic
   (Lemma 7.2). The consumer uses `||chi||` for the combined norm
   `max(||chi||_inf, m(chi))` with `m(chi) = ||X_chi||_inf`; hence
   `sup_T |X_chi| <= ||chi||` and `sup_T |chi| <= ||chi||`, which are the only norm properties
   the shared statement needs.
3. **`K`.** The consumer's Lemma 8.1 asserts a fixed `K >= 1`; the proof enlarges it to `K >= 2`
   (the fifth-pass repair). Take the fixed constant `K >= 2` asserted by the repaired lemma. The
   hypothesis is `K ||chi|| <= delta`, and `K` remains fixed and `p,d`-free.
4. **The flow and displacement.** Lemma 8.1's first step, which is Lemma B.1 here, gives the flow
   on `T_delta x {|s| <= 1}` with displacement at most `||chi|| <= delta/K <= delta/2`. This is
   the collar of the shared statement.
5. **The two factors used by the consumer.** At line 370 the consumer writes
   `|(DPhi^chi_s)^{-1}| <= e` next to `sup |DX_chi| <= ||chi||/delta`. The correct intermediate is
   our Lemma C.1: `sup` over the displaced path is `<= 2||chi||/delta`; and Lemma E.1 supplies
   the same `e`. Its field chain
   `|X_{P_vG-G}| <= |v| e (2/delta) sup_T |{G,chi}|` then has the fixed factors `e, 2` (and the
   fixed `C_J` of the bracket bound) absorbed into the fixed `K`, exactly as section 8 says.
   `|v| <= 1` and `delta <= 1` absorb the function part.
6. **No statement changes.** The conclusion of Lemma 8.1 and NF-MAJORANT item 3 is unchanged. The
   only change is the intermediate Cauchy display: `||chi||/delta` becomes `2||chi||/delta`, and
   the reciprocal factor remains `e` because `2||chi||/delta <= 1`.

## G. What is proved, and the exact blocker to strict closure

* **Proved, every step shown modulo A1-A4:** the collar Lemma B.1, the factor-two estimate Lemma
  C.1, the constant check Lemma D.1, and the reciprocal-Jacobian bound Lemma E.1. No case is
  dropped: `delta in (0,1]` is covered, both signs of `s` are covered, and the proof works for
  any `N` without a dimension factor.
* **No `sorry`.** The companion program lists none.
* **No join made by reading.** No leaf or note is a premise. A1-A4 are standard analysis, stated.
* **No open reduction.** The proof is not reduced to another open obligation.
* **The exact blocker to `strict_closed`:** A2 (Cauchy's derivative estimate) and A3 (the
  holomorphic ODE flow, including differentiability in the initial condition and continuation),
  together with A4 (Gronwall), are analytic facts chemlean cannot check. This is the same bar
  [H-CLOSURE](H-CLOSURE.md) applies to the consumer's own hand proof and to the k7 clock family.
  No chemlean rule is needed: the statement is about holomorphic maps, operator norms, an ODE
  flow and an exponential, none of which is a new rule of proof. The companion program checks
  only the finite scalar arithmetic. The right status is `proved` with `strict_closed = false`,
  and the residual is A2-A3 (A4 is proved inline in the file).

## H. Checks

The companion program [h6-shared-join-14-h-cauchy-factor-two.chem.py]
(h6-shared-join-14-h-cauchy-factor-two.chem.py) checks only finite exact scalar algebra:

* the collar arithmetic (`dist > delta`, displacement `<= delta/2`, remaining distance
  `= delta/2`, and `delta/2 < delta`);
* the Cauchy factor `1/(delta/2) = 2/delta` and the numerical identity `2||chi||/delta = 1` at
  `delta = 1/2`, `||chi|| = 1/4`;
* the symbolic implication `q <= 1/K` and `K >= 2` imply `2q <= 1`;
* the Gronwall exponent `a|s| <= 1` and `e^{1/2} <= e`;
* the shear group law `(DPhi_s)^{-1} = DPhi_{-s}(Phi_s .)`.

It does not check the analytic inequality of A2, the existence and differentiability of the flow
in A3, or the Gronwall comparison A4; those are the hand proof above.

Exact runs in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h6-shared-join-14-h-cauchy-factor-two.chem.py
    uv run chemlean --sorries three_bodies/leaves/h6-shared-join-14-h-cauchy-factor-two.chem.py
    uv run ruff check three_bodies/leaves/h6-shared-join-14-h-cauchy-factor-two.chem.py
    uv run ruff format --check three_bodies/leaves/h6-shared-join-14-h-cauchy-factor-two.chem.py

## I. Run results

Exact outputs of the four commands above, in this worktree:

    three_bodies/leaves/h6-shared-join-14-h-cauchy-factor-two.chem.py: ok (6 theorems; resting 1 on assumptions)
    three_bodies/leaves/h6-shared-join-14-h-cauchy-factor-two.chem.py: ok (6 theorems; resting 1 on assumptions)
    All checks passed!
    1 file already formatted

The first two lines are `chemlean` and `chemlean --sorries`; both exit `0`, and `--sorries` lists
no `sorry`. The one theorem "resting on assumptions" is
`the_factor_two_is_absorbed_by_k_at_least_two`, whose `given` are the genuine hypotheses
`q <= 1/K` and `K >= 2`, not an unproven step. The program checks scalar arithmetic and one
symbolic group-law identity; it does not check A2-A4, which are the hand proof. `ruff check` and
`ruff format --check` both pass on the program. No float run and no full-repo test run is made
here; those belong to the final judge, and no other file was edited.

## J. Relation to the consumer's line, in one paragraph

The consumer's section 8, line 370, currently reads `|(DPhi^chi_s)^{-1}| <= e` with the
parenthetical `sup|DX_chi| <= ||chi||/delta`. This file supplies the corrected parenthetical,
`sup |DX_chi| <= 2||chi||/delta` on the displaced path, and proves the `e` bound from it. The
consumer's statement, its Lemma 8.1 conclusion, and NF-MAJORANT item 3 are untouched: only the
intermediate constant is corrected, by the fixed factor `2`, which the constant check
`2||chi||/delta <= 2/K <= 1` absorbs. That is exactly the reviewer nit (a) and the task's
"no statement changes".
