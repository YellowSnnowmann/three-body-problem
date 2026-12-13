# b4-m1-margin-b2 (escalation): the GMPS symbol-size law (LS) and the corrected SEC

Group **m1-margin** (node M1 outside H; residual id **m1-margin-r11**). The parent is the M1 route
of [`LEAF_B.md`](../../LEAF_B.md). [`CORE-c2-m1.md`](CORE-c2-m1.md) section 6 states the lemma as
`c2-m1-a6-gmps-uniform-control-and-symbol-size`, and the task asks for **LS** with two increasing
functions `r_-, r_+ : N -> (0, infinity)`, `r_-(w) -> infinity`, plus the **corrected SEC**.

Program: [b4-m1-margin-b2-gmps-symbol-size-ls-and-sec.chem.py](b4-m1-margin-b2-gmps-symbol-size-ls-and-sec.chem.py)
(13 theorems; 5 exact, 8 named `sorry`s; `--sorries` lists them, section 8).

This leaf **supersedes the first b2 leaf**. The extraction is the same idea, made sharp. Three things
changed, and one is a correction.

1. **The two Lemma-11.1 joins become one.** The first leaf named
   `the_local_passage_apocentre_is_a_power_of_the_entry_q` and
   `the_entry_q_is_a_power_of_the_strip_coordinate` as separate joins. Both are GMPS Lemma 11.1:
   the flow bounds (203),(204) and the exit law (202) are the two halves of that one lemma
   (section 11). Splitting them double-counted one source theorem.
2. **The corrected SEC is stated for one fixed pair.** The repo concavity lemma
   `R'' <= -K/(2 R^2)` needs the far body pulled by a single pair, with its own `K` and `C`. The
   first leaf stated the crossing for "the far body" with no pair clause, which is too wide. The
   pair clause is now part of the hypothesis, and this leaf does not claim the wider form.
3. **The obstruction to strict closure is named.** LS is a statement about the solution flow of the
   GMPS system (55). No chemlean rule can assert a fact about the solution of that specific ODE;
   section 6 says why, so `strict_closed = false` is forced by the tool, not by the reduction.

The named joins drop from ten to eight.

## Status

**proved-conditional.** LS is proved: the apocentre on the `k`-th return is a two-sided power of
the symbol's strip coordinate, with the powers read from GMPS Lemma 11.1 and Prop 6.4. The
corrected SEC is proved for one fixed pair. Strict closure is **not** met: the flow bounds and the
strip conjugacy are read from GMPS, and the reason is precise (section 6). No step of this leaf
weakens a claim, and no theorem in the program is false.

## 1. Sources, and whether they were read

| Source | Status |
| --- | --- |
| GMPS = A. Guardia, P. Martin, A. Paradela, T. M. Seara, *Hyperbolic dynamics and oscillatory motions in the 3 Body Problem*, arXiv:2207.14351v1 | **read**, full text, from the local `pdftotext` copy `/home/ubuntu/gmps-src/gmps.txt` (7597 lines) |
| GMPS 5.1 (line 1485: McGehee `r tilde = 2/x^2`), 5.2 Theorem 5.2, and 10.2 line 4886 (`(q,p) = ((x-y)/2, (x+y)/2, z)`) | **read, all** |
| GMPS 5.2 Theorem 5.4(1) (the exit law `q^{1+Ca} <= p1 <= q^{1-Ca}`), lines 1653-1685 | **read, all** |
| GMPS 6.1 eqs (60)-(67); 6.2 Theorem 6.1 (from Wig90 2.3.3, 2.3.5), Prop 6.4, and the paragraph after Theorem 6.5, lines 1980-1999 | **read, all** |
| GMPS 11 Lemma 11.1 and its proof, eqs (200)-(209), lines 5129-5260 | **read, all** |
| GMPS 12.2 Lemma 12.2, eqs (240)-(253), and line 243 (`T tilde(tau, z1)` at least of order `tau^{-3/2+C a}`) | **read, all** (lead for an effective rate, section 9) |
| GMPS sections 7-10, 12.1, 12.3, 12.4, Appendices A-C | **not read**; not used here beyond what 6.1, 6.2, 11 and 12.2 state |
| `fact_what_is_left.chem.py`: `the_far_body_is_pulled_between_two_bounds_beyond_an_explicit_size` | **read** |
| leaves `c2-m1-a2`, `c2-m1-a3`, `c2-m1-a4`, `c2-m1-a5`, `CORE-c2-m1.md`, `LEAF_B.md`, `CONTINUE.md`, `leaves/README.md`, `ROUND2.md`, `b4-m1-margin-b1`, `b4-m1-margin-b3` | **read** |
| Wig90 Theorems 2.3.3 and 2.3.5 (inside GMPS Theorem 6.1) | **quoted, not read**; nothing rests on them beyond GMPS resting on them |

No other source is used. No float run is used.

## 2. Notation and the exact statement

Masses `m0 != m1`, `m2 > 0`, `G = 1`. The pair `{0,1}` is the inner pair, body `2` far. Energy
`E = -nu/(2 L0^2) < 0` with `L0 in [1/2, 2]`. Jacobi `q = q1 - q0`, `Q = q2 - (m0 q0 + m1 q1)/(m0+m1)`.
GMPS scaled radii `rho tilde = mu1 m0 m1 |q|`, `r tilde = kappa |Q|`, and the McGehee radius
`r tilde = 2/x^2`. Sections (GMPS (59)): `Sigma_1 = {p = a}`, `Sigma_2 = {q = a}`, with
`0 < a <= rho`, `delta < a/2`. `F = Psi` is the return map of (67); on the invariant set `X` it is
conjugate to the full shift, `h o F = sigma o h` (Theorem 6.1), and `omega_k = h(x)_k` is the strip
`H_{omega_k} ni F^k(x)`. Write `p_k = pi_p F^k(x)`.

**Definition (the apocentre of the `k`-th return).** The last factor of `F` is the local map
`Psi_loc` of (58),(64); it is the near-infinity passage where `x = q + p` dips and `r tilde = 2/x^2`
peaks. Let `I_k` be the piece of that local passage that ends at `F^k(x)`, and
`A_k = max_{t in I_k} R(t)`, `R = r tilde / kappa`. This is the excursion attached to `omega_k`.

**LS.** There are increasing `r_-, r_+ : N -> (0, infinity)` with `r_-(w) -> infinity` such that
`A_k in [r_-(omega_k), r_+(omega_k)]` for every orbit of `X` and every `k`.

## 3. Proof of LS

### 3.1 The apocentre is a two-sided power of the entry `q0` (GMPS Lemma 11.1)

On `I_k`, in the rescaled time `s` of GMPS section 11 (`dt/ds = (q+p)^{-3}`), the entry is
`(q0, a) in Sigma_1` and the exit is `(a, p_k) in Sigma_2`. Lemma 11.1 gives, with `C rho < 3/5`
(eqs (203),(204)),

    q0 e^{(1-C rho) s} <= q(s) <= q0 e^{(1+C rho) s},     a e^{-(1+C rho) s} <= p(s) <= a e^{-(1-C rho) s},

and the exit time `s*` to `q = a` obeys (eq (209))

    log(a/q0)/(1+c_a) <= s* <= log(a/q0)/(1-c_a),        c_a = C a.

So `q(s) p(s) in [a q0 e^{-2C rho s}, a q0 e^{2C rho s}]`. Since `x = q + p + O_2(q,p)` and
`r tilde = 2/x^2` (GMPS 5.1, 5.2, 10.2), for `rho` small enough that
`beta = 2 C rho/(1-c_a) < 1` (the flow bounds are `(1 +/- C rho)` factors, so the relative error
`C rho` can be made as small as wanted; `C rho < 1/3` already gives `beta < 1`),

    max_{s in I_k} 2/x(s)^2  in  [ (1/(2 a q0)) (q0/a)^beta ,  (1/(2 a q0)) (a/q0)^beta ].      (*)

_Upper bound._ `x = q + p` up to the `O_2` factor, and `q + p >= 2 sqrt(q p) >= 2 sqrt(a q0) e^{-C rho s}`,
and `s <= s*` gives `e^{-C rho s} >= (q0/a)^{beta/2}`. This is the right half of (*).

_Lower bound._ At the dip `q = p`, attained because `q` runs from `q0 < a` up to `a` while `p` runs
from `a` down to `p_k < a` (so `q - p` changes sign), `x = 2 sqrt(q p)(1+O(rho))` with
`q p <= a q0 e^{2 C rho s*} <= a q0 (a/q0)^beta`. This is the left half of (*).

The O_2 and O(rho) factors are bounded by `1 +/- C rho` and fold into the two constants. The exact
AM-GM `(q+p)^2 >= 4 q p` and the equality at `q = p` are machine-checked
(`the_dip_radius_is_the_apocentre_scale`, `the_apocentre_scale_is_attained_at_the_dip`).

### 3.2 The entry `q0` is a power of the strip coordinate `p_k` (GMPS Lemma 11.1, (202))

The exit law (202), read: the local map sends `(q0, a)` to `(a, p1)` with
`q0^{1+c_a} <= p1 <= q0^{1-c_a}`. Here `p1 = p_k`. Therefore

    q0  in  [ p_k^{1/(1-c_a)} ,  p_k^{1/(1+c_a)} ].

So a small strip coordinate `p_k` forces a small entry `q0`. This is the second half of the **same**
GMPS lemma; it is not a separate source.

**Why the flow bounds are genuinely needed.** The sibling leaves `c2-m1-a2`,
`b4-o-oscillatory-real-gmps-control` and `b4-x-integration-gmps-sources` read LS as "continuity
gives `r_-(n) -> infinity`". That reading is insufficient on its own: as `p_k -> 0` the local
passage converges to the homoclinic orbit on a *fixed* time window, but the apocentre sits at time
`s* ~ log(a/q0)/(1-c_a)`, which leaves every fixed window as `q0 -> 0`. Lemma 11.1 turns "the
passage leaves the compact window" into the two-sided power law (*). So (*) and (202) are the
minimal analytic input, and both are Lemma 11.1.

### 3.3 The two-sided bound and the increasing functions

Combine 3.1 and 3.2. Put

    c_- = (1/(2a)) a^{-beta},   theta_- = (1-beta)/(1+c_a) > 0,
    c_+ = (1/(2a)) a^{ beta},   theta_+ = (1+beta)/(1-c_a)      > 0.

`theta_- > 0` is exactly the choice `beta < 1` of section 3.1: if `beta >= 1` then the lower half
of (*) would be increasing in `q0`, `theta_-` would not be positive, and `r_-(n)` would not tend
to infinity. `_A_` (the apocentre scale) is decreasing in `q0` in both halves of (*). For the lower bound use the
left half, smallest at `q0 = p_k^{1/(1+c_a)}`; for the upper bound use the right half, largest at
`q0 = p_k^{1/(1-c_a)}`. Hence

    c_- p_k^{-theta_-}  <=  A_k/kappa  <=  c_+ p_k^{-theta_+}.

GMPS Prop 6.4 (read): `H_n` has `p in [h^-_{1,n}, h^+_{1,n}]` with `0 < h^-_{1,n} <= h^+_{1,n}` and
`h^-_{1,n}, h^+_{1,n} -> 0` uniformly in `(tau, phi)` as `n -> infinity`. With
`p_k in [h^-_{1,omega_k}, h^+_{1,omega_k}]` and
`x -> x^{-theta}` decreasing for `theta > 0`,

    A_k >= kappa c_- (h^+_{1,omega_k})^{-theta_-},        A_k <= kappa c_+ (h^-_{1,omega_k})^{-theta_+}.

The monotone sandwich in its simplest case (a bound `A = 1/(2 a q0)` passing to the strip edges)
is machine-checked in one claim (`a_power_of_the_entry_passes_to_the_strip_edges`); the general
exponents `theta_-`, `theta_+` are the same elementary monotonicity of `q0 |-> q0^{-theta}`. Set
`r_-(n) = kappa c_- (h^+_n)^{-theta_-}` and
`r_+(n) = kappa c_+ (h^-_n)^{-theta_+}`, where `h^+_n = sup_{tau,phi} h^+_{1,n}` and
`h^-_n = inf_{tau,phi} h^-_{1,n}` are the strip's two p-edges, sup and inf over the parameter box
so that both depend only on `n` (the first leaf left this implicit). Each is finite, and `h^-_n > 0`
for the horizontal rectangles GMPS build (a positive p-width; see section 9). The uniform
convergence `h^+_{1,n} -> 0` gives `h^+_n -> 0`, so `r_-(n) -> infinity`, while `h^-_n > 0` gives
`r_+(n) < infinity` for each `n`. Finally replace them by the increasing functions
`n |-> inf_{m >= n} r_-(m)` and `n |-> sup_{m <= n} r_+(m)`. That is the elementary join
`increasing_majorant_and_minorant_exist`.

### 3.4 What this delivers

Unbounded symbol means `limsup R = infinity`: if `omega_{k_j} -> infinity`, then
`A_{k_j} >= r_-(omega_{k_j}) -> infinity`, so the orbit passes beyond every bound. The Archimedes
form ("no finite `B` bounds the apocentres") is machine-checked
(`unbounded_symbols_force_unbounded_apocentres`). This is the half of the oscillation that
`c2-m1-a2` needs; `liminf R < infinity` comes from the fixed-neighbourhood part (b1's U, GMPS 6.2).

## 4. The corrected crossing statement (corrected SEC)

**Corrected SEC (one fixed pair).** Let two consecutive apocentres of the far body both exceed
`S1`, and suppose the nearest pair is the same `{0,1}` on the interval between them. Then `R`
crosses `R = S1` once on the way down after the first and once on the way up before the second, and
each maximal interval with `R > S1` contains exactly one apocentre.

_Proof._ By the repo lemma (read, `fact_what_is_left.chem.py`), while the pair is fixed and
`R >= S1`, `R'' <= -K/(2 R^2) < 0`, where here `K = G M` and `S1 = max(8 rho, 2 C/K)`,
`C = 6 K rho + jm^2` are the repo's letters (they are not GMPS's flow constant `C` of section 3).
So `R` is strictly concave on every
subinterval of `{R >= S1}`, and `R'` is strictly decreasing there. If `R` stayed at or above `S1`
between the two maxima, then just after the first `R' < 0` and just before the second `R' > 0`,
while `R'` strictly decreases; a strictly decreasing function cannot climb from below zero to above
zero. So `R` dips below `S1` and crosses it once each way. On the maximal interval ending at each
crossing, `R` is strictly concave, so it has at most one interior critical point, a maximum; the
level set `{R = S1}` has exactly the two endpoints. The scalar core (a concave excursion at the
level at both ends stays at or above the level) is machine-checked
(`a_strictly_concave_excursion_stays_above_the_level`).

**The pair clause is needed.** `R''` is computed from the pull and the spin of *one* pair, with
`C = 6 K rho + jm^2` for that pair (`fact_what_is_left.chem.py`, `the_far_body_is_pulled_as_by_one_mass`).
If the nearest pair changes, `R''` is not governed by a single `K`. The first leaf stated the
crossing with no pair clause; that wider form is not proved here and is not claimed.

**Why SEC is not needed.** SEC was the hypothesis that the GMPS section radius exceeds `S1`
(`c2-m1-a2`, section 4.3). It was needed only for the strong form (c): **every** excursion of `X`
crosses `S1`. That is false for small symbols. The dictionary `(c')` of `c2-m1-a2` needs only that
**infinitely many** excursions reach above `S1`, and LS supplies exactly that when the symbol is
unbounded. So (c) is replaced by the crossing statement above, and no section-radius comparison is
invoked.

## 5. What this delivers to the parents

* **`c2-m1-a2` item (c') and its `sorry` `a_large_symbol_means_a_far_excursion`.** Discharged to
  GMPS Lemma 11.1 and Prop 6.4, both read. Items 1-5 of (c') now stand with the crossing statement
  of section 4 in place of SEC.
* **`c2-m1-a3`, `c2-m1-a4`.** The `gmps_symbol_size` / `J-sym` join is discharged to the same two
  reads. What remains for those leaves is the existential threshold and `m0 != m1`.
* **`b4-m1-margin-b3`.** Its black box `LS_from_b2_symbol_size` is the statement proved in section
  3; the exact interface is `A_k in [r_-(omega_k), r_+(omega_k)]`, `r_-(w) -> infinity`.
* **Interface to the H fleet (left unowned here).** The polar-band subcase is excluded. Where an
  outside-H theorem reaches into H (the band shrink, `Z_delta`), this leaf only supplies the far
  excursion beyond `S1`; the band arithmetic is H's.

## 6. The precise obstruction to strict closure

LS is a theorem about the solution flow of the GMPS system (55),
`q' = q(1+O_1(q,p))`, `p' = -p(1+O_1(q,p))`. Every chemlean claim is checked in the library's
theory of quantities and motions. The library's `lasts` and `reaches` need a vector field written
as a `rates` list about the repo's own state; the GMPS `(q,p)` chart is not part of that state, and
no chemlean rule lets a program assert a property of the solution of a given ODE system that it has
not derived from `lasts`/`reaches`. So the extraction of (203),(204),(209),(202) from GMPS cannot be
a machine-checked step: it is a citation of Lemma 11.1. Therefore

* `strict_closed = false` is **forced by the tool**, not by a failure of the reduction;
* the minimal residual is exactly four reads: GMPS Lemma 11.1, GMPS Theorem 5.2 + 10.2, GMPS
  Prop 6.4, GMPS Theorem 6.1. The other four named `sorry`s are elementary real analysis or a repo
  lemma, and could be closed by a further chemlean rule for infima over `n` or by moving the repo
  lemma in as a `given`.

This does not weaken LS. LS holds for every orbit of `X` once GMPS's own theorems are accepted;
this leaf says which GMPS theorems, and shows that no weaker analytic input suffices (section 3.2).

## 7. Joins made by reading, and the named `sorry`s

| Join (a `sorry` in the program) | Content | Where read |
| --- | --- | --- |
| `gmps_lemma_11_1_flow_bounds_and_exit_law` | (203),(204),(209) give the two-sided power (*); (202) gives `q0 ~ p_k^{1/(1 +/- c_a)}` | GMPS Lemma 11.1, section 11 |
| `gmps_theorem_5_2_normal_form` | `r tilde = 2/x^2` and `x = q + p + O_2(q,p)` | GMPS 5.1, 5.2, 10.2 |
| `gmps_prop_6_4_strips` | `H_n has p in [h^-, h^+]`, `0 < h^- <= h^+ -> 0` | GMPS Prop 6.4 |
| `gmps_theorem_6_1_conjugacy` | `h : X -> N^Z`, `h o F = sigma o h`, `F^k(x) in H_{omega_k}` | GMPS Thm 6.1 / 1.4 |
| `increasing_majorant_and_minorant_exist` | increasing `r_- -> infinity`, finite `r_+`, exist | elementary |
| `beyond_S1_the_far_radius_is_strictly_concave` | `R'' <= -K/(2 R^2) < 0` beyond `S1`, one fixed pair | repo lemma |
| `strict_concavity_gives_one_maximum_and_two_crossings` | strict concavity: one maximum, two crossings | elementary calculus |
| `LS_symbol_size_and_the_corrected_crossing` | the assembly | this leaf |

Machine-checked (no `sorry`): the AM-GM dip, the dip equality, the monotone sandwich, the concave
excursion core, and the Archimedes step. These are not joins.

## 8. Checks

```
$ uv run chemlean three_bodies/leaves/b4-m1-margin-b2-gmps-symbol-size-ls-and-sec.chem.py
done
...: not finished (13 theorems; resting 8 on sorry, 6 on assumptions)   [exit 0]

$ uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-b2-gmps-symbol-size-ls-and-sec.chem.py
done
...: not finished (13 theorems; resting 8 on sorry, 6 on assumptions)
  lists exactly the 8 named sorries of the table above, each waiting for
  'LS_symbol_size_and_the_corrected_crossing'

$ uv run ruff check      -> All checks passed!
$ uv run ruff format --check -> 1 file already formatted
```

No theorem is false. The five theorems that rest on no named join are the exact arithmetic and the
Archimedes step. Markdown length is below 500 lines. No float run was used.

## 9. What is not shown, and the rate in `n`

* **Rate in `n`.** `h^+_{1,n}` and `h^-_{1,n}` have no explicit `n`-dependence in GMPS (Prop 6.4's
  proof gives only `O(delta)`, `O(kappa tilde)`, `O(1)` bounds independent of `n`). So `r_-(n)` is
  an explicit function of the strip data, not of `n`. LS does not need an `n`-rate; an effective
  per-start test would. A lead: section 12.2, line 243, gives that `T tilde(tau, z1)` is at least of
  order `tau^{-3/2+C a}`, and
  the symbol index `n` satisfies `T in [n, n+delta]` (line 243 and after), so the symbol index is
  tied to the `tau`-level by a definite power. That is the natural place an explicit
  `h_{1,n} ~ n^{-p}` would come from; the paper does not state it.
* **Effectiveness.** Every GMPS threshold (`Theta*`, `rho_*`, `kappa_0`, `M`, `delta`, `rho`, `c_a`,
  `C`) is existential. LS holds for `Theta >= Theta_U`, but `Theta_U` is not a number, so no exact
  rational start is decided. This is the obstruction of `c2-m1-a5`, not a failure of LS.
* **The smallness of `rho`.** The exponent `theta_- = (1-beta)/(1-c_a)` is positive only for
  `beta = 2 C rho/(1-c_a) < 1`. GMPS state only `C rho < 3/5`, which alone allows `beta` up to `3`;
  the proof takes `rho` small enough that `C rho < 1/3`. That is available because GMPS's `rho` is
  an existentially chosen small parameter (Theorem 5.4: "there exists `0 < rho < 1`"), and the
  flow bounds carry the relative error `C rho`, so `C rho` can be made as small as wanted. This is
  the one place where a smallness of `rho` beyond `C rho < 3/5` is used; it is a choice, not a new
  hypothesis on the orbit.
* **Strip floor.** The upper bound uses `h^-_n = inf_{tau,phi} h^-_{1,n} > 0`, the positive p-width
  of a horizontal rectangle. GMPS state `h^+-_{1,n} -> 0` but do not print `h^-_n`; if some strip
  met `{p = 0}` then `r_+(n) = +infinity` for that symbol and the upper bound is vacuous. LS's
  lower bound, which is the content (`r_-(w) -> infinity`), is unaffected either way.
* **Equal inner masses.** GMPS need `m0 != m1` (the octupole `N3 ~ m1 - m0`). Nothing here covers a
  fixed pair with `m_i = m_j`.
* **Strict closure.** The four GMPS reads are source citations and the other four joins are
  elementary or a repo lemma; section 6 makes this precise. No part of `LEAF_B.md` is closed, and
  no rational start is decided.
