# m1-extract-f1: mechanical micro-ledger for child F1

Scope. Child **F1** ("Exact sign and finite tracking") of parent **F** in
[`LEAF_B.md`](../../../LEAF_B.md), as carried by the leaf
[`b4-f-foundations-validated-tracking.md`](b4-f-foundations-validated-tracking.md) and its program
[`b4-f-foundations-validated-tracking.chem.py`](b4-f-foundations-validated-tracking.chem.py).
The leaf states the finite-tracking half **(E)** and, in the same conjunction, the boundary
half **(B)**. Both halves are decomposed here. The exact-sign half of F1 (initial energy sign
via the multiquadratic field, `a1`-`a4`) is not stated or proved in these two files and is not
extracted here; see D19.

Method. Every eligible row is one self-contained implication over scalars, rational functions,
or finite sequences, with an explicit antecedent and a single proof step that a current
chemlean construct checks (`show`, `exact`, `repeats`, `for_each_n`, or the machine-checked
library rule `gronwall`). No cited paper, no A06, no A15, no wave-integral, no read-only join,
no external analysis, and no numerical evidence enters an eligible row. A physical reading that
only *identifies* a checked scalar relation with the flow is in the dropped section, not in the
antecedent of a row. No desired conclusion is placed among a row's hypotheses.

Status words. **CHECKED** = the leaf program already proves the row in this exact form.
**CHECKABLE** = the row is not a separate theorem there but follows by the named current
construct from the stated antecedents. No row closes F1, and no strict closure is claimed.

## 1. Eligible obligations, dependency order

### (E) discrete width core

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
|---|---|---|---|---|---|
| F1-01 | none | `A>1`, `b>=0`, `w0>=0`; sequences `w_{k+1}=A w_k+b`, `z_{k+1}=A z_k`, `w_0=w0`, `z_0=1` | `(A-1) w_k <= (A-1) w0 A^k + b (A^k-1)` for every `k>=0` | induction `repeats`: multiply the step by `A>1`, use `b(A(z-1)+(A-1))=b(Az-1)`, keep `z=A^k` | CHECKED (`the_width_recursion_has_the_geometric_closed_form`) |
| F1-02 | none | `a>=0`; `P_{k+1}=P_k(1+a)`, `p_{k+1}=p_k+1`, `P_0=1`, `p_0=0` | `p_k>=0` and `P_k >= 1+p_k a`, i.e. `(1+a)^k >= 1+k a`, every `k>=0` | induction `repeats`: `(1+a)^{k+1}=(1+a)^k(1+a) >= (1+ka)(1+a) >= 1+(k+1)a` | CHECKED (`the_plain_interval_factor_is_never_below_the_linear_growth`) |
| F1-03 | none | `K>=0`, `h>=0`, `0<=w<=rho`, `b>=0` | `(1+K h w) w + b <= (1+K h rho) w + b` | order algebra `show`: `K h w <= K h rho` from `w<=rho`, `Kh>=0`; multiply by `w>=0` and add `b` | CHECKED (`the_guard_makes_the_preconditioned_recursion_geometric`) |
| F1-04 | none | `b>=0`, `w0>=0`, `E>=1`, `QN>=1`, `N>=0`; `w_{k+1}=G_k w_k+b-sl_k`, `Q_{k+1}=E Q_k`, `R_{k+1}=R1_k`, `n_{k+1}=n_k+1`; `w_0=w0`, `Q_0=1`, `R_0=QN`, `n_0=0`; per step `0<=G_k<=E`, `0<=sl_k<=G_k w_k+b`, `n_k+1<=N`, `R1_k>=1`, `E R1_k=R_k` | for every `k<=N`: `w_k>=0`, `Q_k>=1`, `R_k>=1`, `Q_k R_k=QN`, `0<=n_k<=N`, `Q_k<=QN`, `w_k<=Q_k(w0+n_k b)` | induction `repeats`: substitute `w_{k+1}=G_k w_k+b-sl_k <= E w_k+b`, `Q_{k+1}=E Q_k`, and propagate the `each` side conditions | CHECKED (`the_guarded_induction_gives_the_preconditioned_width_bound`) |
| F1-05 | F1-04 | `QN>=1`, `b>=0`, `w0>=0`, `0<=Q<=QN`, `0<=n<=N`, `w<=Q(w0+n b)`, `QN(w0+N b)<=rho` | `w<=rho` | chained order `show`: `w<=Q(w0+n b)<=QN(w0+N b)<=rho` using nonneg factors | CHECKABLE (`show`; the leaf's prose guard, not yet a separate theorem) |

### (E) interval-Newton crossing isolation (scalar algebra)

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
|---|---|---|---|---|---|
| F1-06 | none | `lo>0`, `lo<=s<=hi`, `d=c-t*>0`, `g=s d` (linear boundary through `c`, `g(c)=s(c-t*)`) | `c-g/lo <= t*` and `t* <= c-g/hi` (so `t* in [c-g/lo, c-g/hi]`) | quotient/order: `c-g/lo<=c-d=t*` iff `lo<=s`; `t*<=c-g/hi` iff `s<=hi`, using `d>0` | CHECKED (`the_interval_newton_operator_contains_the_root_right`) |
| F1-07 | none | `lo>0`, `lo<=s<=hi`, `d=c-t*<0`, `g=s d` | `t* <= c-g/lo` and `c-g/hi <= t*` (the ends swap; `t* in N(X)`) | quotient/order with `d<0` reversing both comparisons from `lo<=s<=hi` | CHECKED (`the_interval_newton_operator_contains_the_root_left`) |
| F1-08 | none | `g=s(c-t*)`, `s>0`, `q>0`, `w>=0`, `X=[c-w,c+w]`, `p=c-g/q`, `p in X` | if `g>=0` then `c-w<=p<=c`; if `g<=0` then `c<=p<=c+w` (`N(X) cap X` lies in one half of `X`) | sign/side algebra `show`: divide `g` by `q>0`; `g>=0` gives `p<=c`, `g<=0` gives `p>=c` | CHECKED (`the_interval_newton_intersection_lies_in_one_half`) |
| F1-09 | none | sequences `w_{k+1}=w_k/2`, `cn_{k+1}=2 cn_k`, `w_0=1`, `cn_0=1` | `w_k cn_k <= 1` for every `k>=0` | induction `repeats`: `(w/2)(2cn)=w cn<=1` | CHECKED (`the_interval_newton_width_halves_at_every_step`) |
| F1-10 | F1-09 | `eps>0`, `w>=0`, `w cn<=1`, `cn` with `eps cn-1>=0` (`cn` beyond `1/eps`) | there is `k` with `w<=eps` | `for_each_n` (elementary Archimedean order): pick `cn>=1/eps`, then `w<=1/cn<=eps` | CHECKED (`the_interval_newton_width_tends_to_zero`) |

### (E) close-approach polynomial chart (section 4 identities)

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
|---|---|---|---|---|---|
| F1-11 | none | `x=u^2-v^2`, `y=2uv` | `x^2+y^2=(u^2+v^2)^2` | polynomial expansion `show` | CHECKED (`the_levi_civita_squared_map_preserves_the_radius_squared`) |
| F1-12 | none | rows `r1=(a1,-a2,-a3,a4)`, `r2=(a2,a1,-a4,-a3)`, `r3=(a3,a4,a1,a2)`, `r4=(a4,-a3,a2,-a1)`, `n=a1^2+a2^2+a3^2+a4^2` | `dot(rj,rj)=n` for `j=1,2,3,4` | polynomial expansion `show` | CHECKED (`the_ks_matrix_rows_have_the_same_squared_norm`) |
| F1-13 | none | the four rows of F1-12 | `dot(ri,rj)=0` for all `i<j` | polynomial expansion `show` | CHECKED (`the_ks_matrix_rows_are_pairwise_orthogonal`) |
| F1-14 | F1-12, F1-13 | `x=L(u)u` with rows `r1..r4`, `n=|u|^2` | `dot(x,x)=n^2`, i.e. `|x|^2=|u|^4` | bilinear expansion using `L^T L=n I` | CHECKED (`the_ks_map_preserves_the_squared_length`) |
| F1-15 | none | `z=u+iv`, `w=p+iq`; `LC(u,v)=(u^2-v^2,2uv)`, `LC(p,q)=(p^2-q^2,2pq)` | `|LC(u,v)-LC(p,q)|^2 = ((u-p)^2+(v-q)^2)((u+p)^2+(v+q)^2)` | polynomial expansion `show` (difference of squares) | CHECKED (`the_squared_modulus_of_a_difference_of_squares_factorizes`) |
| F1-16 | none | `u^2+v^2<=R^2`, `p^2+q^2<=R^2`, `R>=0` | `(u+p)^2+(v+q)^2 <= 4R^2` | order algebra `show`: `2(up+vq) <= (u^2+p^2)+(v^2+q^2) <= 2R^2` from `0<=(u-p)^2+(v-q)^2` | CHECKED (`the_sum_of_two_vectors_in_a_ball_stays_in_double_the_ball`) |

### (B) scalar boundary dichotomy and the integral-face comparison

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
|---|---|---|---|---|---|
| F1-17 | none | `s>0`, `tl<0<th` | `s tl<0` and `s th>0` | sign of a product `show` | CHECKED (`a_positive_width_box_around_a_boundary_point_has_both_signs`) |
| F1-18 | none | `lo>t*` | `lo-t*>0` (non-equality decided on one side) | order `show` | CHECKED (`a_box_strictly_on_one_side_decides_non_equality`) |
| F1-19 | none | `lo<t*<hi` | `lo-t*<0` and `hi-t*>0` (a box holding the boundary shows both signs) | order `show` | CHECKED (`a_box_containing_the_boundary_does_not_decide_equality`) |
| F1-20 | none | `delta>0`, `c>=delta`, `dl>=0`, `2 dl<delta` | `c-dl>0` (the box stays on its side) | order `show`: `c-dl>=delta-dl>delta/2>0` | CHECKED (`a_box_at_a_margin_from_the_boundary_keeps_its_side`) |
| F1-21 | none | `L2=(x w-y u)^2`, `x,y,u,w,c` rational | `L2>=0`; and the sign of `L2-c` is decided by exact rational comparison (`L2>c`, `L2=c`, or `L2<c`) | square nonnegativity plus rational order trichotomy (`show` in the two exhaustive branches) | CHECKED (`an_integral_boundary_face_is_decided_at_the_rational_start`) |

### (E) scalar Gronwall core

| id | deps | exact hypotheses | exact conclusion | one proof step | status |
|---|---|---|---|---|---|
| F1-22 | none | linear test field `x'=x`, `y'=y+d`, `g=(x-y)^2`, `g(0)<g0`; hint `(x-y+d)^2>=0` | `g(t) <= g0 E + W` with the `gronwall` rule constants `grows_by=3`, `adds=d^2` | one `gronwall` rule application with the square hint (machine-checked library rule) | CHECKED (`two_trajectories_drift_by_at_most_the_gronwall_factor`) |

## 2. Coverage of the child's claim

- **(E) plain box.** F1-01 gives the exact closed form of any one-step affine width recursion;
  F1-02 gives the lower bound `(1+a)^n>=1+na`. Together they are the whole eligible content of
  the plain-box branch. The reading that the physical interval factor is `(1+Lh)^N` with
  `a=Lh`, `N=T/h`, and hence does not shrink, needs the constant identification H1 and is
  dropped (D09/D18).
- **(E) preconditioned box.** F1-03 (guard domination), F1-04 (guarded induction invariant) and
  F1-05 (guard consequence `w<=rho`) are the full discrete preconditioned argument. The
  arithmetic that the physical constants `A,b,L,D,K,rho` are those of `r2-g10`/`b4-x` K3 is
  H1 and is dropped (D09).
- **(E) crossing isolation.** F1-06 and F1-07 are the two sides of `t* in N(X)`; F1-08 is
  `N(X) cap X` in one half; F1-09 and F1-10 give halving and `width->0`. The MVT join that
  `G(c)=s(c-tau)` and the symmetry of `X` are dropped (D11).
- **(E) close approach.** F1-11 to F1-16 are the exact polynomial identities of the LC/KS chart
  and its Lipschitz factor `2R`. The regularized analyticity (J6) and the physical-time
  transfer are dropped (D06/D12). A triple collision is dropped (D21).
- **(B) boundary.** F1-17 to F1-21 are the scalar enclosure-rule dichotomy and the exact
  integral-face comparison. The undecidability transfer, the separation equivalence, the
  integral/non-integral split, the conservation `I(Phi(y0))=I(y0)`, the transcendence claim, and
  `Z_Q` are dropped (D07, D13-D17, D23).
- **Exact sign.** Not in the two prescribed files; dropped (D19).

## 3. Dropped pieces and why each is ineligible

**D01 — J1 Picard-Lindelöf local existence/uniqueness.** Cited textbook source (Coddington-
Levinson, Hartman), quoted not read, named `sorry`. Eligible rows: none.

**D02 — J2 interval value contains the range.** Cited interval-analysis source (Moore,
Neumaier), quoted not read, named `sorry`. External analysis.

**D03 — J3 Taylor remainder with integral form.** Cited textbook source and an integral term
former; quoted not read, named `sorry`.

**D04 — J4 mean value theorem for a C^1 crossing.** Cited textbook source; named `sorry`.

**D05 — J5 intermediate value theorem for a continuous crossing.** Cited textbook source;
named `sorry`.

**D06 — J6 Levi-Civita / Kustaanheimo-Stiefel regularization.** Cited source (LC 1920, KS 1965,
Stiefel-Scheifele), quoted not read; named `sorry`. Only the polynomial identities F1-11 to
F1-16 survive.

**D07 — J7 no enclosure rule decides a transcendental boundary equality.** Read from `p2`
N1/N3, inherits `p2`'s H16; a read-only join plus a cited recursion-theory source. The
`Pi^0_1`-completeness transfer is not checked anywhere in these files.

**D08 — (E) assembled convergence "width -> 0 for every finite horizon".** Requires J1-J5, the
continuity/uniform-continuity argument on a compact window, and joins H1-H3. External analysis
and read-only joins.

**D09 — H1 constant identification.** That `A,b,L,D,K,rho` and the guard `exp(Lam T) theta<=rho`
are the constants of `r2-g10` Theorem 4 / `b4-x` K3. Unproved read-only join; no program
checks it.

**D10 — H2 physical-field identification.** That the linear test field carries `K=3`, `c=d^2`
with the general step `g'<=2L g+c`. Read-only join. Only the scalar `gronwall` application
F1-22 is eligible.

**D11 — H3 interval-Newton MVT join.** That `G(c)=s(c-tau)` with `s in Ghat'(X)` (from J4), and
that `X` is symmetric about its midpoint. Read-only join with a cited source.

**D12 — H4 LC/KS physical transfer.** The Lipschitz bound `2R`, recovery of physical time from
`t=int r ds`, and the continuity/IVT step. Read-only join and external analysis.

**D13 — H5 definitional and conservation joins.** Identification of the box test with "a sound
enclosure rule"; the split of `bd Omega` into integral and non-integral parts (`a7` U1/U2); the
conservation `I(Phi(y0))=I(y0)`. Unproved read-only joins. Only the start-value comparison
F1-21 is eligible.

**D14 — H6 transcendence of a non-integral image.** "A non-integral boundary gives a
transcendental image (generic analytic flow value)" is external analysis, not a theorem for
every start, and the rational-start existence is the open `Z_Q`.

**D15 — (B) undecidability transfer.** "False as a total decision on unrestricted inputs;
`Pi^0_1`-complete on computable inputs." Cited `p2` source plus read-only joins.

**D16 — CORE-c3-p2 S2 separation equivalence.** Membership decidable iff a computable separation
exists. Cited external result / read-only.

**D17 — `Z_Q` (rational-start existence).** Open statement, not a mechanical step.

**D18 — Plain-box non-convergence interpretation.** That the physical interval factor is
`(1+Lh)^N` with `a=Lh`, `N=T/h` and therefore stays `>=1+LT`. Uses the constant identification
H1. Only the Bernoulli inequality F1-02 is eligible.

**D19 — Exact initial energy sign (F1's other half).** Deciding the sign by clearing squares and
grouping square-free radicals (linear independence by sign characters of the multiquadratic
field, `a1`-`a4`). Not stated or proved in the two prescribed files; requires those leaves and
their field-theoretic input. Not extracted here.

**D20 — Boundary detail r47/r48 / C^1 hypersurface / enclosure-rule obstruction.** Deferred by
the leaf to `b4-f-foundations-threshold-equality-interface`; cited, not derived here.

**D21 — Simultaneous (triple) collision.** Needs McGehee/Sundman, quoted not read; explicitly
reported, not claimed.

**D22 — Numerical evidence.** None is used in these files; every number is exact. No row rests
on a float run, and none is admitted.

## 4. What is claimed

Nothing here closes F1, closes the parent F, or resolves `f-foundations-r7`. The 22 rows are
exactly the eligible mechanical obligations; every analytic input, cited source, read-only
join, undecidability transfer, transcendence claim and open statement is named in section 3
with its reason. `strict_closed` is not claimed. No proof program is written and no existing
file is edited.
