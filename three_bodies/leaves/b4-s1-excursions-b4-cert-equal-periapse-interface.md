# b4-s1-excursions-b4-cert-equal-periapse-interface: the equal-periapse final-escape interface

Node S1 of [LEAF_B.md](../../LEAF_B.md). Residual **s1-excursions-r10** of
[B-NONH-AUDIT.md](B-NONH-AUDIT.md) section 3 ("the P2/P3 interface at the limiting pericentre
`d`"). Group `s1-excursions`, Strategy C (finite-order certificates and the excursion boundary
handoff). Kind: **interface** (the first attempt filed it as a reduction).

Program: [b4-s1-excursions-b4-cert-equal-periapse-interface.chem.py](b4-s1-excursions-b4-cert-equal-periapse-interface.chem.py).

## Status: proved-conditional. `strict_closed = false`

The first attempt reduced r10 to the two open nodes P2 and P3 and to two named `sorry`s, and said
S1 "cannot cover" the equal-periapse case because "`Loss` eats an arbitrarily small margin". This
version attacks the lemma itself and changes three things (section 0). Its S1 half is now a
**proved intrinsic obstruction** (section 2): S1's final-leg output is a *uniform* pericentre
margin, and *no* uniform margin survives a zero limiting pericentre gap; the equality
`p_infinity = d` is exactly the boundary of S1's admitted set. The quantitative claim is
corrected: the equality forces the **launch** margin below the tail scale `C_L S^(-3/2)`, it is
not that `Loss` grows. The handoff is typed exactly (section 4).

Left unproved: one named `sorry` (J1, the imported form and value of S1's margin), two reads
(`J-conv`, `J-note16`), one new named join (`J-track`, section 5), and the two open nodes **P2**
and **P3**, which are inputs, not reductions of this leaf. No node closes.

## 0. What changed against the first attempt

1. **The intrinsic reason replaces the surplus bookkeeping.** The first attempt derived
   `Sigma_S1 := j_l - Loss <= J_infinity` and read off `m <= 0` at the equality. This version
   proves the cleaner statement (section 2): any **uniform** lower bound `m` on the pericentre gap
   `p(t) - d` obeys `m <= p_infinity - d` by the elementary limit lemma, *whatever* computes `m`.
   The failure at the equality is therefore a property of the **form** of S1's certificate (a
   launch-derived constant), not of any magnitude of `Loss`. The imported hand-over is used only
   for the *value* of `m`, not to bound it.
2. **The "Loss" claim is corrected and quantified.** At the equality the inequality reads
   `j_l <= Loss`, and `Loss <= C_L S^(-3/2)`, so the equal-periapse final escape can only be
   launched from a state whose S1 margin is below the **tail scale**; for a fixed admission margin
   `j > 0` it is admitted only at sections `S <= (C_L / j)^(2/3)`. `Loss` is *small* (it decays);
   it is the equality that forces the launch margin down to it. The first attempt's phrase "an
   arbitrarily small margin" is kept only in its correct sense (the eps-form, section 3).
3. **A real gap in the first attempt is fixed (section 5).** Its program
   `a_gap_floor_leg_gives_a_nonnegative_limiting_margin` took `p >= d` as a `given` and its prose
   asserted "NOHIT gives `r >= d`, so `p_infinity >= d`". That implication is **not** immediate:
   `r(t)` lies on the osculating ellipse, so `p(t) <= r(t)`, not `p(t) >= d`. The missing step is
   the new join `J-track` (the true separation attains its osculating pericentre each revolution).
4. **The handoff phrase is corrected.** The lemma's "handoff to note 16's critical value"
   conflates two different receivers. The **floor** (E-inner, `p_infinity = d`) is always P3's;
   the **departure** (E-outer, `v = v*`) is P2's only in the *parabolic* sub-case, and node F2's in
   the fast sub-case. The two equalities are conditions on disjoint data and are independent.

## Joins made by reading, and sources

Joins that no program checks:

1. **J1 (the imported hand-over; the one `sorry`).** On the final leg S1's output is the uniform
   pericentre margin `p(t) - d >= (j_l - Loss(t0))/(2 kappa)` for every `t >= t0`, with
   `Loss(t0) = 2 s_max T_s(t0) + kappa d^2 T_a(t0)/a_lo^2 >= 0`. This is the sibling leaf
   [b4-s1-excursions-final-tail-p-interface](b4-s1-excursions-final-tail-p-interface.md) sections 3
   to 5, itself conditional on its two analytic sorries `true_outer_arc_tail_join` and
   `final_leg_exists_with_the_P_asymptotic`. Imported here as the **form** (`m` is a constant) and
   the **value** of S1's output. Sections 2 and 3 use only the form; the value is used in section 3.
2. **J-conv.** The inner osculating elements `(a, e, s)` on the final leg converge as
   `t -> infinity` at rate `R^(-3/2)`, so `p_infinity` and `J_infinity` exist. This is r1 part (b),
   **read** (through the sibling and `s1-escape` section 5); not re-derived here.
3. **J-track (new).** On the final leg the inner period is bounded (`a in [a_lo, a_hi]`) and the
   tidal acceleration is `O(R^(-3)) -> 0`, so the true inner separation attains values within
   `o(1)` of the osculating pericentre once per revolution; with NOHIT (`r(t) >= d`) this gives
   `p_infinity >= d`. Used only for the coverage dichotomy of section 5. Stated, not proved.
4. **J-note16.** The outer radial speed tends to zero, `R'(t) -> 0`, iff the crossing is at note
   16's critical value `v*`, equivalently `Delta = S F(0) = 0`. This is note 16 section 1 **read**
   ("exactly one speed `v*` for which `R` tends to infinity with speed tending to zero"), via
   [`notes/16-b-radial-graph.md`](../notes/16-b-radial-graph.md); a crossing with `R' > v*` escapes
   with speed to spare (node F2). Note 16 is a hand proof under review, so this is a join by
   reading, not a proved step.
5. **J-factor.** The identification `J = |s|^2 - kappa d(2 - d/a)` with `|s|^2 = kappa a(1-e^2)`
   (the osculating-ellipse spin), and `r(t) >= p(t) = a(t)(1-e(t))` (the position lies on its
   osculating ellipse). Textbook Kepler, read from
   [s1-far-gaps-and-pair-identity](s1-far-gaps-and-pair-identity.md) section (b); the program checks
   the algebra `J a = kappa (p-d)(P-d)`.
6. **J-P.** `P_infinity > d` is needed to read `J_infinity = 0 <=> p_infinity = d`. It holds if
   `a_infinity > d` or `e_infinity > 0` (the admission has `a >= a_lo >= d`). The program checks
   the piecewise statement with `d < P` as a hypothesis.
7. **J-typing.** The P2/P3 identification is a reading of the P2 and P3 rows of `LEAF_B.md`,
   `CORE-c3-p2.md` section 1, and
   [b4-p-parabolic-a10](b4-p-parabolic-a10-ledgers-and-h16-interface.md) sections 2, 4, 5.
8. **J-vector.** The program works with scalars; the step from vectors to these scalars is hand.

| Source | Read status | Used for |
| --- | --- | --- |
| `LEAF_B.md`; `CONTINUE.md` | **read in full** | the node, the residual, the status words, the P2/P3 rows |
| [B-NONH-AUDIT.md](B-NONH-AUDIT.md) sections 1 to 5 and the `s1-excursions` group | **read** | residual `s1-excursions-r10` |
| [leaves/README.md](README.md) index and section "S1. Exterior launch"; [ROUND2.md](ROUND2.md) sections g4-ledger, g5-p2 | **read** | the round-1/2 S1 leaves, the P2 equality, the ledger `K1` loss rate |
| [CORE-c3-p2.md](CORE-c3-p2.md) | **read in full** | `Sigma = {Delta = 0}`, "no open test certifies equality", `Sigma` null |
| [b4-p-parabolic-a10](b4-p-parabolic-a10-ledgers-and-h16-interface.md) | **read in full** | the P2/P3 typing, the finite-data obstruction (section 6) |
| [b4-s1-excursions-final-tail-p-interface](b4-s1-excursions-final-tail-p-interface.md) and its `.chem.py` | **read in full** | the imported hand-over (J1) |
| [s1-escape-and-return-endpoint-hypotheses](s1-escape-and-return-endpoint-hypotheses.md) | **read in full** | the hand-over's origin, DR, the `J = 0` note (its section 5) |
| [s1-far-gaps-and-pair-identity](s1-far-gaps-and-pair-identity.md) | **read in full** | the factorisation, the `d <= a` correction |
| [b4-s1-excursions-b4-cert-grazing-band](b4-s1-excursions-b4-cert-grazing-band.md) | **read in full** | the graze as the closed equality, the drift collar `Delta_s = C_s S^(-3/2)` |
| [b4-s1-excursions-b4-compact-tangency-no-open-test](b4-s1-excursions-b4-compact-tangency-no-open-test.md) | **read in full** | the scaling law `mu(s_lam x) = lam mu(x)`, `int T_d = empty` |
| [`notes/16-b-radial-graph.md`](../notes/16-b-radial-graph.md) | **read in full** | the critical value `v*`, section 1 |
| chemlean `docs/specs/language.md` and the division rule in `prover.py` | **read** | the language; the program is written division-free |
| the first attempt at this file | **read in full** | the reduction this version replaces |
| notes 15, 41, 87, 89, 108, 183, 184; Chazy, McGehee, BFM, GMPS, Herman, Pila-Wilkie, Julliard-Tosel | **not read here** | named only; nothing below rests on them |

## 1. Setting

`G = 1`. The inner pair is `(i, j)`, the far body `k`; `q = x_j - x_i`, `r = |q|`,
`Y = x_k - (pair centre)`, `R = |Y|`, `kappa = m_i + m_j`, `d > 0` the hit distance. The inner
osculating elements at `t`: semimajor axis `a`, eccentricity `e`, pericentre `p = a(1-e)`,
apocentre `P = a(1+e)`, spin `|s|^2 = kappa a(1-e^2)`, and the inner margin

    J(t) = |s(t)|^2 - kappa d(2 - d/a(t)) = kappa (p(t) - d)(P(t) - d)/a(t).      (F)

**The final leg.** On `[t0, infinity)` the pair stays nearest, `a in [a_lo, a_hi]`, `0 <= e < 1`,
NOHIT holds (`r >= d`), and the far body leaves (`R -> infinity`, `R' -> v_infinity >= 0`). This
is the setting of `s1-escape` section 5 and of the sibling
[final-tail-p-interface](b4-s1-excursions-final-tail-p-interface.md).

## 2. The uniform-margin limit obstruction (the intrinsic half)

**Lemma (uniform-margin limit).** Let `phi : [t0, infinity) -> R`, `m in R`, `phi_inf in R`. If
`phi(t) >= m` for every `t >= t0` and `phi(t) -> phi_inf` as `t -> infinity`, then `m <= phi_inf`.

*Proof.* Suppose `m > phi_inf`, and put `eps = m - phi_inf > 0`. By convergence there is `T >= t0`
with `|phi(t) - phi_inf| < eps` for every `t >= T`; in particular `phi(T) < phi_inf + eps = m`.
But `phi(T) >= m`. Contradiction. Hence `m <= phi_inf`. QED

**Corollary A (pericentre form).** On the final leg, `p(t) -> p_infinity` (J-conv). If S1's
certificate gives `p(t) - d >= m` for every `t >= t0`, with `m` a constant, then
`m <= p_infinity - d`. In particular `p_infinity = d` gives `m <= 0`.

*Proof.* Apply the lemma to `phi(t) = p(t) - d`, `phi_inf = p_infinity - d`. QED

**Why the obstruction is intrinsic.** On the final leg S1's certificate is a *universal* statement
over `[t0, infinity)`, computed from the launch state at `t0` — a fixed datum. Its witness cannot
depend on `t` (nothing at `t0` knows the future orbit), so it is a constant `m`. Every S1
certificate of this kind is thus a **uniform** margin, and Corollary A refutes any positive `m` at
`p_infinity = d`. The failure is a property of the **form** of the certificate, not of the size of
`Loss`: the equality `p_infinity = d` is exactly the boundary of the admitted set
`{p_infinity > d} = {J_infinity > 0}` on which alone a uniform margin can be positive.

The program checks the scalar consequences of the lemma (`no_strict_margin_at_the_equal_pericentre`,
`a_strict_margin_forces_a_positive_limiting_pericentre_gap`,
`the_margin_squeezes_with_the_limiting_gap`); the limit step itself is the lemma above (chemlean has
no limits, so it is a hand step, not a program step).

## 3. S1's margin at the equality (claims i and ii, corrected)

Write `m = (j_l - Loss(t0))/(2 kappa)` for the value of S1's margin (J1) and `g_inf = p_infinity - d`
for the limiting pericentre gap. Corollary A gives `m <= g_inf`, i.e.

    j_l - Loss(t0) <= 2 kappa (p_infinity - d).                                     (S)

* **Claim (i): no strict margin at the equality.** At `g_inf = 0` (the equal-periapse final
  escape), `m <= 0`: S1's uniform margin is non-positive, so its certificate supplies only the
  **weak** floor `r >= d` (`no_strict_margin_at_the_equal_pericentre`).
* **A strict margin forces a positive limit.**
  `m > 0` implies `g_inf > 0` (`a_strict_margin_forces_a_positive_limiting_pericentre_gap`), so
  `p_infinity = d` is exactly a case S1 cannot reach with a strict certificate.
* **Claim (ii): the "Loss" claim, corrected.** At `g_inf = 0`, (S) reads `j_l <= Loss(t0)`
  (`the_equal_periapse_launch_margin_lies_below_the_tail_loss`). With the sibling's tail loss
  `Loss(t0) <= C_L S^(-3/2)` (its section 4), the launch margin obeys

      j_l <= Loss(t0) <= C_L S^(-3/2).                                              (L)

  So the equal-periapse final escape can only be **launched** from a state whose S1 margin is at
  most the tail scale; `j_l -> 0` as `S -> infinity`, and for a fixed admission margin `j > 0` it
  is admitted only at sections `S <= (C_L / j)^(2/3)`
  (`the_launch_margin_is_below_the_tail_scale`,
  `the_launch_margin_is_below_a_fixed_threshold_at_a_large_section`,
  `the_tail_scale_falls_with_the_section`). This is the exact sense of "the margin is eaten": it is
  not that `Loss` grows (it decays), but that the equality **forces the launch margin down to it**.
* **The eps-form.** `g_inf <= eps` gives `m <= eps`
  (`the_margin_squeezes_with_the_limiting_gap`): on a family of final legs with `g_inf -> 0` the S1
  margin is squeezed to 0. This is the correct reading of "an arbitrarily small margin".

**Comparison with the first attempt (honest).** The first attempt's bound
`m <= J_infinity/(2 kappa)` is *sharper* than Corollary A's `m <= g_inf` when `e_infinity > 0`,
since `J_infinity/(2 kappa) = (p_infinity - d)(P_infinity - d)/(2 a_infinity) <= p_infinity - d`
(`the_factored_limiting_margin_bound`). Both are `0` at the equality, so the headline conclusion is
the same; the difference is the **proof**: Corollary A is intrinsic (no factorisation and no limit
passage of `J` needed), whereas `m <= J_infinity/(2 kappa)` needs both. Both belong in the record;
Corollary A is the reason, the factored bound is the sharper estimate.

## 4. The two equalities and the handoff (claim iii)

By (F) and `P_infinity > d` (J-P), the equal-periapse final escape is the **inner** closed equality

    J_infinity = 0   <=>   p_infinity = d,                                          (E-inner)

the boundary of S1's admitted set. At the final outward crossing let `v = R'(t0)`. By J-note16 the
outer departure is parabolic (`R'(t) -> 0`) exactly on the **outer** closed equality

    v = v*   <=>   Delta = S F(0) = 0   <=>   v_infinity = 0.                       (E-outer)

**The two equalities are independent.** E-inner constrains the inner osculating elements
(`p_infinity = d`); E-outer constrains the outer crossing speed (`v = v*`). Neither implies the
other (disjoint data), so the equal-periapse final escape **splits** by E-outer:

| Sub-case | Departure certified by | Floor kept by |
| --- | --- | --- |
| `p_infinity = d` and `v_infinity = 0` (parabolic, E-outer) | **P2** (the critical departure `Delta = 0`) | **P3** (E-inner) |
| `p_infinity = d` and `v_infinity > 0` (fast escape) | **F2** (speed to spare) | **P3** (E-inner) |

So the **floor** goes to P3 in both sub-cases, and the **departure** goes to P2 only in the
parabolic sub-case. The lemma's compressed phrase "handoff to note 16's critical value" is correct
only for the departure of the parabolic sub-case; it is not the receiver of the floor, and it is
not reached by the fast sub-case (section 0, item 4). S1 supplies **neither**: at `J_infinity = 0`
its output is `<= d` (section 3). This is r10.

| Equality | Side | Receiver | Conclusion consumed |
| --- | --- | --- | --- |
| `p_infinity = d` (E-inner) | inner margin | **P3** | the weak floor `r(t) >= d` on the whole tail, incl. `rho_infinity = d` |
| `v = v*` (E-outer) | outer departure | **P2** | the exact critical departure `Delta = 0`, note 16's `v*` |

**Why the handoff is forced, not a convenience.** Both (E-inner) and (E-outer) are closed
equalities. No open (interval) test certifies a closed equality: along the scaling curve
`mu(s_lam x) = lam mu(x)` of
[b4-compact-tangency-no-open-test](b4-s1-excursions-b4-compact-tangency-no-open-test.md) (and
[c1-a4](c1-a4-tangency-class-has-no-open-certificate.md)) every neighbourhood of an equality point
holds starts of both kinds, so `int T_d = empty`; at the graze
[b4-grazing-band](b4-s1-excursions-b4-cert-grazing-band.md) section 5 makes the same point for the
launch test; and [b4-p-parabolic-a10](b4-p-parabolic-a10-ledgers-and-h16-interface.md) section 6
(Theorem 6.2, citing `c3-p2-s2-l6` Theorem R) shows the equality rows `P2.EQUALITY`,
`P2.EXACT_STATE`, `P3.FLOOR_TAIL` are **not** typed by any producer *of that assembly* (each of
its sound finite producers returns a verdict from finitely many exact rational operations); the
stronger reading — no finite Boolean combination of open or closed inequality conditions on the
exact data at all — is the open transcendence question, not proved there. Section 2 adds the
matching statement for S1's own certificate: it is a uniform margin, and a uniform margin cannot
be positive at the equality. So the handoff to the exact closed conditions (note 16's `Sigma = {Delta = 0}`, and
the limiting-pericentre floor) is the only route. This is the "decidability-and-handoff" content of
Strategy C.

## 5. Coverage, and the fix to the first attempt

Two exhaustive dichotomies, both checked in the program.

* **Inner.** With J-track, NOHIT gives `p_infinity >= d`, so `g_inf >= 0`
  (`the_pericentre_gap_splits_at_zero`): the equal-periapse case (`g_inf = 0`, section 4 → P3) or a
  strict case (`g_inf > 0`, where S1 *may* certify if `j_l > Loss`). The split is covered: the
  equality is handed off, not dropped.
* **Outer.** `v_infinity >= 0` splits at `v_infinity = 0`
  (`the_outer_speed_gap_splits_at_zero`): the parabolic kind-P departure (`= 0` → P2) or the fast
  escape (`> 0` → node F2).

**The fix.** The first attempt's scalar theorem
`a_gap_floor_leg_gives_a_nonnegative_limiting_margin` took `p >= d` as a `given` and its prose
asserted that NOHIT supplies it. It does not: `r(t) >= d` and `p(t) <= r(t)` give nothing about
`p(t)` from below, because the osculating pericentre need not be attained at the time considered.
The implication NOHIT `=> p_infinity >= d` needs the **tracking** fact (J-track): the inner period
is bounded and the tidal perturbation is `O(R^(-3)) -> 0`, so the true separation does attain
values near the osculating pericentre once per revolution; if `p(t) < d` for large `t`, the orbit
would dip below `d`, against NOHIT. J-track is now a named join, not an asserted `given`.

## 6. The exact rational instance

`kappa = 2`, `a = 2`, `e = 1/2` give `p = a(1-e) = 1`, `P = a(1+e) = 3`, and (F) is

    J(d) = kappa a(1-e^2) - kappa d(2 - d/a) = 3 - 4 d + d^2.

`J(1) = 0` at `p = d = 1`: the equal-periapse instance (`kappa (p-d)(P-d) = 2 * 0 * 2 = 0`).
`J(1/2) = 5/4 > 0`: a strict margin. The other root `d = 3` is the apocentre branch (`P = d`,
excluded by `P > d`). All checked exactly (`assert`s in the program), together with the tail-scale
inequality `(1/4)^3 <= (1/2)^3`.

## 7. What is shown, what is left

**Shown** (program, exact; J1 the only `sorry`):

1. The uniform-margin limit lemma and its corollaries, with the scalar forms checked
   (sections 2 and 3).
2. The corrected quantitative form `j_l <= Loss <= C_L S^(-3/2)` and the fixed-threshold form
   (section 3).
3. The factorisation (F), `J_infinity = 0 <=> p_infinity = d`, the strict-case positivity, the
   factored bound, and the two exhaustive dichotomies (sections 3 to 5).
4. The exact rational instance (section 6).

**Left, as the one named `sorry`** (the program's `--sorries` lists exactly it):

1. `s1_final_leg_margin_form` — the form and value of S1's final-leg margin (J1), conditional in
   the sibling on `true_outer_arc_tail_join` and `final_leg_exists_with_the_P_asymptotic`.

**Left, as reads** (joins, not sorries): J-conv (r1 part (b)), J-note16 (note 16 section 1,
a hand proof under review), and J-track (the tracking fact of section 5).

**Left, as inputs from other nodes** (not sorries of this leaf, not proved here):

* **P2** — the exact critical departure `Delta = 0` at note 16's `v*` (`CORE-c3-p2.md`;
  `r2-g5-p2-*`; `b4-p-parabolic-a10`).
* **P3** — the floor on the whole tail including `rho_infinity = d` (`a8`/`a9` of
  `b4-p-parabolic-a10`, rows I12/I13; `p3-limit-periapse-equality` has its `G = 0` sub-case open).
* **Existence.** Whether a rational start of kind P exists is **not** decided here; that is
  `CORE-c3-p2.md` (no rational start is decided either way there). Later legs (`GL`) are not
  reached.

Nothing here closes node S1, node P, or D. No rule of proof was added; the checker was not made
laxer. Nothing depends on subtree H.

## 8. Checks

```sh
cd -- "/home/ubuntu/work/three-body-problem/worktrees/leaf-b-leaves"
uv run chemlean three_bodies/leaves/b4-s1-excursions-b4-cert-equal-periapse-interface.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-b4-cert-equal-periapse-interface.chem.py
uv run ruff check three_bodies/leaves/b4-s1-excursions-b4-cert-equal-periapse-interface.chem.py
uv run ruff format --check three_bodies/leaves/b4-s1-excursions-b4-cert-equal-periapse-interface.chem.py
```

Results, recorded exactly:

* `uv run chemlean`: **`not finished (7 assertions, 16 theorems; resting 2 on sorry, 15 on
  assumptions)`**, exit 0, no false claim. The 15 on assumptions rest only on their `given`
  hypotheses; the 7 assertions are the exact rational instance.
* `uv run chemlean --sorries`: lists exactly **one** named step, `s1_final_leg_margin_form`
  (section 7), waiting only for `the_equal_periapse_interface`. (The first attempt listed two; the
  note-16 identification is now a read, J-note16, not a program `sorry`.)
* `uv run ruff check` and `uv run ruff format --check`: clean.
* No float run. `--sorries` on `general_theorem.chem.py` was **not** run: no file there changed, and
  the full suite belongs to the final judge. No node closes; **`strict_closed = false`**.
