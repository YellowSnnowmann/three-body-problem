# r2-g5-source-ledger

Round 2 leaf, G5-p4-terms. Kind: reduction. Second attempt.
Program: [r2-g5-source-ledger.chem.py](r2-g5-source-ledger.chem.py). `uv run chemlean` on it says
"not finished (24 theorems; resting 5 on sorry)". `--sorries` lists S1, S2, S3, S7a and R1, and nothing else.

## Verdict

**reduced, with one part refuted.** The exhaustion theorem is true for `C` read in the coordinates
of note 183 (1), and it is reduced there to four cited, conditional statements (S1, S2, S3, S7a).
It is **false for the physical `C`**, and now by a term of the **same order `p^4`** as the
signal, with an explicit leading form (section 6). The first attempt and the leaf
[second-order-averaging](r2-g5-second-order-averaging.md) gave only an upper bound `O(p^3)` for
that error. The sharper count uses that the section `theta = 0` is where `y = 0`.

What is new in this attempt:

1. **S2 is now cited, not open.** The leaf second-order-averaging exists now (it did not when the
   first attempt ran). It gives the share of the whole weight 12 part in `D0 C` as at most
   `Gamma p^6 + O(p^9)`, conditional on its Q1 to Q7, J-rate and J-shift.
2. **K1 is checked by the program,** from the eccentric anomaly (Kepler's equation). It was taken
   from memory before.
3. **S7 is split.** S7a (the coordinates of (1)) is cited. S7b (physical `C`) is refuted, with
   the algebra checked and three hand joins named R1.

Nothing is weakened. The bound `C p^5` is the claim of h24 (its `sorry`) restated, for the
variable that note 183 itself says it uses ("All coordinates henceforth refer to (1)").

## Joins made by reading, and sources

Sources and whether they were read:

- [Note 183](../notes/183-b-polar-torque.md), sections 1 to 4. **Read in full this attempt.**
  Equations (1) to (5), and the frame definitions of section 2 (`x = cos theta`, `y = sin theta`,
  `i = (m - c k)/l`, the section `theta = 0`).
- [h24 slow-row correction terms](h24-slow-row-correction-terms.md), sections 1 to 6. **Read** (first attempt).
- [h23 outer eccentricity drift](h23-outer-eccentricity-drift.md), sections 1 to 3 and 5. **Read**
  (first attempt). Not re-derived.
- [second-order-averaging](r2-g5-second-order-averaging.md). **Read in full.** Its sections 4 to 6
  carry S2 and S7a. Its proofs were read, not re-checked line by line.
- Round 2 leaves, **read for their verdict, joins and corrected statements, not line by line**:
  [multipole-parity-table](r2-g5-multipole-parity-table.md), [multipole-tail-bound](r2-g5-multipole-tail-bound.md),
  [torque-weight-rule](r2-g5-torque-weight-rule.md), [scale-factors-frozen](r2-g5-scale-factors-frozen.md),
  [xy-drift-remainder](r2-g5-xy-drift-remainder.md), [label-covariance](r2-g5-label-covariance.md).
- Kepler's equation `dt` proportional to `(1 - e cos E) dE`. Textbook, **from memory**. The second
  moment K1 is checked from it in the program.
- Linear-in-b part of `<q^3 P3>` as `f(S)(b.N)` by covariance. **Derived here**, in section 4.
- No outside paper is used.

Joins that no program checks:

1. **K2.** That the u-dependence of the p^4 terms of D0 C comes only through the potential terms
   listed (n = 2 quadratic in b, n = 3 linear in b). Everything else is in S1 to S3.
2. **N1.** The normal-form change of note 183 section 1 is as stated there, made explicit for two
   generators in second-order-averaging section 4.
3. **S1, S2, S3, S7a**: named `sorry`, each cited to a conditional leaf. See the table in section 3.
4. **R1** (i) to (iii): the hand steps of the refutation S7b, section 6.
5. **Order bookkeeping.** `D0 C = p^4 [T + O(p)]` means a relative `p^4` term in `dC/dtheta` (leading
   size `p^3`). A relative `p^5` term in `dC/dtheta` is an `O(p^5)` in `D0 C`.

## 1. The statement, precisely

Setting: note 183. Let `T_circ = 5 nu X Y1/16`, `T_mult = (w^2/32 + 15(1-3 nu)/32) X Y1`, and
`Lambda = (15 - 35 nu + w^2)/32`. The program shows the sum is `Lambda X Y1`.

**Claim as posed.** `Delta := D0 C - p^4 [T_circ + T_mult]` satisfies `|Delta| <= C p^5` on the
band, at points of the graph `u1 = 0, u2 = z = -w Y1/8`.

Four precisions.

- **P1. It is a statement in the coordinates of (1).** `C`, `H`, `u`, `theta`, the section and
  `D0` are read after the canonical change of note 183 section 1, along the **true** flow. In
  those variables `L` is exactly conserved and `dC = -(rho + C/H) dH` is exact for the averaged
  energy; the remainder `N` is S2. For the physical `C` the claim is false (S7b, section 6).
- **P2. The "other terms" bracket.** `Delta` is the sum of the true `p^5` terms and below. The
  `p^5` term is **not** empty: it comes from the second term of `c = sigma p + p^2 v` in the frame rate
  `Omega` ([xy-drift-remainder](r2-g5-xy-drift-remainder.md), finding 2). So `C p^5` is sharp
  in the power of `p`, as a bound on `Delta`. The multipoles alone have orders `0, 4, 8, ...` only
  ([parity table](r2-g5-multipole-parity-table.md), P3).
- **P3. Where on the graph.** `Delta` is evaluated at a point of the nominal graph, over one circuit
  starting there. If an orbit instead lies on the true slow manifold, its `u` is on the nominal
  graph up to `O(p)` and `T` changes by `O(p)` (S5). Both cases give `C p^5`.
- **P4. `C` depends on the band only.** The constants carry the band `b0 <= -B/p^2 <= b1`,
  `0 < |A| < 1`, `p <= p0(band)`. They are not uniform near `|A| = 1`.

The statement is **not ill-posed and not false** once P1 is read in. It is the content of the
`sorry` of h24.

## 2. The exhaustion argument

The torque on the normal-form flow is exact:

    dH/dt = d_theta Psi / rho,      dC = -(rho + C/H) dH           (E1, E2)

(E1: rotation of `N` about `m` with `k`, `b` held. `m . (N x grad_N Psi) = d_theta Psi` is an identity
for any `Psi`. E2: `L = s + rho h` is exactly conserved by equivariance, and
`C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)` is a function of `H` at fixed `L`.) So every source of
`D0 C` is a source of `d_theta Psi_eff` or of the weight `dt/dtheta` that turns it into a rate in
`theta`. `Psi_eff` is the averaged potential plus the remainder.

The ingredients of the construction, each a row below:

| Ingredient | Row |
|---|---|
| The potential: multipoles `n >= 2`, `b`-degree `j` | S1 |
| The normal form: first-order average, remainder | S2 |
| The weight `dt/dtheta`: `R`, `Omega`, scale factors `H, C, l` | S3 |
| The tilt `c` | S4 |
| The state `u` along the circuit | S5 |
| The reflection symmetry in `u1` | S6 |
| The section and the frame | S7a, S7b |
| The conservation law | S8 |

An ingredient not in this list would be a source not in the ledger. I looked for one and found
none beyond those below (section 6), but "found none" is the join K2.

## 3. The table

Status words: **shown** (a proof here or in a cited leaf, up to joins that leaf lists), **cited**
(shown only in a leaf whose own status is conditional), **open** (a `sorry`).

| Row | Statement | Status | Where |
|---|---|---|---|
| S1 | Terms `(n, j)` have size `p^(2(n+j-2))` relative to `nu/R^3`; the sum over `n >= M` is bounded; the weight `W^(n-1)` keeps the order | **cited, open in the tail derivative** | parity table (proved, joins H1 all n by hand, H2); tail bound (proved-conditional, J1, J2 Bernstein, correction `M^j`); weight rule (proved-conditional, J1 to J3). `sorry S1` |
| S2 | Remainder after two generators: share in `D0 C` at most `Gamma p^6 + O(p^9)` | **cited** | second-order-averaging (proved-conditional: Q1 to Q7, J-rate, J-shift). `sorry S2` |
| S3 | Scale factors and `Omega` enter only through term (4); `(F,G)` complete at `p^4` | **cited** | scale-factors-frozen (A1 to A5, H1 to H3); xy-drift-remainder (S1 to S3 of that leaf). `sorry S3` |
| S4 | Tilt: `c` enters all `p^4` terms as relative `1 + O(p)` | **shown, section 4** | here, K1 checked, K2 |
| S5 | Deviation of `u` is `O(p)`; `T` has bounded `u`-slope | **shown, section 4** | program, `T_is_a_polynomial...` |
| S6 | `T` even in `u1` at `c = 0` | **shown, section 5** | program (mirror theorems) |
| S7a | Section and frame, in the coordinates of (1) | **cited** | second-order-averaging sec 5 steps 3, 4. `sorry S7a` |
| S7b | Same claim for the physical `C` | **false**: error `p^4 J`, `J` of order one | section 6, program, `sorry R1` |
| S8 | `dC = -(rho + C/H) dH` exact | **shown for the normal form** (E2) | section 2, plus N1 |

Hand joins that remain after all the cited leaves: S1 tail derivative (Cauchy), S2's Q1 to Q7,
S3's estimates A1 to A5 and the xy-S1 to xy-S3, S7a's J-shift and J-D0, K2, N1.

## 4. S4 and S5: tilt and the state `u`

**Geometry.** Basis `(f, g, m)`. `k = l f + c m`, `g = m x f`, `l^2 + c^2 = 1`. The program shows

    i := k x g = (-c, 0, l),   i.k = 0,  i.g = 0,  i.f = -c,
    m = l i + c k,   f = l k - c i                    (both up to d = l^2 + c^2 - 1 = 0).

So `i` is the unit vector of the frame in the text of note 183, and `b = p^2 (u1 i + u2 g)`.
The outer direction is `N = x f + y g`, and

    k.N = l x,     b.N / p^2 = u2 y - c u1 x,     |b|^2 / p^4 = u1^2 + u2^2.      (4.1)

**n = 2 (K1).** The orbit plane is perpendicular to `k`. The Kepler second moment (K1, checked in the program) gives, up to a
constant factor and constants, the angle part

    -(1 - e^2) l^2 x^2 + 5 (b.N)^2.

Its angle dependence lies in the span of `x^2, y^2, x y`, with coefficients polynomial in `u1, u2, c`.
The program shows: **for any coefficients, `mean[-W d_theta(A x^2 + B y^2 + C x y)] = 0`**
(theorem `quadratic_term_has_zero_torque_mean...`). The reason is the one h24 gives, and it holds
for the weight `W^1` exactly. So the whole n = 2 term has zero mean at order `p^4`, for every `u1, u2, c`.
Not only on the graph.

**n = 3.** Linear in `b`. By covariance the linear part of `<q^3 P3>` is `f(S)(b.N)`, with
`S = |N_par|^2 = 1 - (k.N)^2` (a vector-valued function of `N` that is linear in `b` and invariant under
the rotation of the orbit plane about `k`: it is `(b.N_par) f(S)`; `b` in the plane gives `b.N_par = b.N`).
The `c = 0` formula of h24 fixes `f`: `(15/16)(4 - 5 S) = (15/16)(5 (k.N)^2 - 1)`. So the angle part is

    w (5 l^2 x^2 - 1)(u2 y - c u1 x).

- The `u2` part is the h24 term with `x^2 -> l^2 x^2`: relative `O(c^2) = O(p^2)`. Its mean on the
  graph is `-w z X/4` for general `z`, and `w^2 X Y1/32` at `z = -w Y1/8` (program, both).
- The `u1` part is new: `mean[-w W^2 d_theta((5x^2-1)(-c u1 x))] = -11 c u1 w Y1/4` (program, `l` set to 1,
  the rest is relative `O(c^2)`). It is **odd in `u1` and linear in `c`**. It is zero at `u1 = 0`.

**n = 4.** `m4` has no `u` dependence at this order and none from `c` at relative `O(p)`. Its
`b` terms are `p^8` ([parity table](r2-g5-multipole-parity-table.md)).

**Conclusion S4.** The tilt `c` enters the p^4 terms only through `l^2 = 1 - c^2` (relative `p^2`) and
the additive term `-11 c u1 w Y1/4`. The first is relative `O(p^2)`, the second is `O(p)` for `u1`
bounded. Both are inside `p^4 [T + O(p)]`. In the leaf's words: "relative factor `1 + O(p)`" is true,
and the extra term is *additive*, not a factor. The circular quadrupole carries only `l^2`: the
exact `m`-torque has `(k.N)^2 = l^2 x^2`, no linear `c` term. The xy-drift leaf finds the same
(O(c^2) in the in-plane field).

**S5.** From the program, at `c = 0`:

    T(u) = 5 nu X Y1/16 + 15 (1 - 3 nu) X Y1/32 - w X u2/4.

It is affine in `u2` and has no `u1`. So `|T(u) - T(graph)| <= |w X|/4 |u2 - z|`. A deviation of `u2`
of size `O(p)` changes `T` by `O(p)` and `D0 C` by `O(p^5)`. This is the "bounded `dT/du`" of the
task, and here it is an exact slope, not an assumption. Two sizes of deviation occur:

- Within one circuit, starting on the graph: `u` moves by `Delta tau * D0 u = O(p^3 * p)` (the rows
  (2) are `O(p)` on the graph). Negligible.
- A point of the true slow manifold: `u = graph + O(p)` by the `O(p)` of (2). This is S5 proper, and it
  is the only place where "O(p)" comes from. Its size is read from (2), not proved.

## 5. S6: the mirror

**Claim of the task.** `T` is even in `u1` by the mirror through the `(k, g)` plane, so a deviation
`u1 = O(p)` enters at `O(p^2)`.

**What is true.** The plane `(k, g)` has normal `i = k x g`. Reflection `R v = v - 2 (v.i) i` fixes `k`
and `g`, negates `i`, and sends `f` to `f + 2 c i` (program). Hence `R N = N + 2 c x i`.

- At `c = 0`: `i = m`, `R` fixes `k, f, g`, so it fixes `N`, and negates `b`'s `m` component, i.e. `u1`.
  `Psi` is a function of `(N, k, b)` invariant under improper rotations, so `Psi` is even in `u1`.
  This is the statement. Section 4 shows it concretely: the n = 2 and n = 3 terms of `T` have no `u1` at `c = 0`.
- For `c != 0`: `R` moves `N` by `2 c x i`. So the odd part of `Psi` in `u1` is `c` times a
  derivative of `Psi` in the `i` component of `N`. The size is `O(c) = O(p)`. Section 4 gives it
  exactly at the order needed: `-11 c u1 w Y1/4`.

So **T is even in `u1` only at `c = 0`**. With `c = sigma p`, `T = T_even + p T_odd`, and
`T_odd = -11 sigma u1 w Y1/4 + (o(1))`. A deviation `u1 = O(p)` enters at `O(p) * O(p) = O(p^2)`
from `T_odd` and `O(u1^2) = O(p^2)` from the even part, which has no `u1^2` term at this order
(program). So the task's refinement is correct: **`u1` enters at `O(p^2)`, hence `O(p^6)` in `D0 C`**.

**It is not needed.** The bound `C p^5` already follows from S5. S6 only improves the `u1` part from
`O(p^5)` to `O(p^6)`. Do not cite S6 as a source of completeness. It is a refinement.

The "no `u1^2` term" uses K1, the Kepler second moment. The program now checks K1 from Kepler's equation.

## 6. S7: the section, and the physical C

**S7a. In the coordinates of (1).** The frame part is as in the task: the frame rotation enters
through `Omega` (term (4), S3), and `dm/dchi = O(p^5)` enters `g.df` as a relative `O(p^2)`
correction (note 183 section 2, read). The section `theta = 0` of the true flow in the
coordinates of (1) moves by `O(p^10)` against that of the averaged flow, and the trajectory
term is `O(p^9)` (second-order-averaging section 5, steps 2 and 4). So `D0 C = p^4 [T + O(p)]`
holds for `C_new`, the function `C` in those coordinates. Cited, not re-derived: `sorry S7a`.

**S7b. The physical `C`.** Let `Phi` be the two-generator map, `C_old` the function `C` in the
original coordinates, and `delta = C_old o Phi - C_new = {C, G} + O(p^12)`, with `G` the zero-mean
primitive of `Psi_osc` in the inner longitude `lam`. Then, with sections of the true flow,

    D0 C_old = D0 C_new + [delta(end) - delta(start)] / (2 pi a0 p^3).                (6.1)

The sections in the two coordinates differ by `O(p^7)` in `theta`, and `dC/dtheta = O(p^5)` at
`y = 0`, so the crossing shift costs `O(p^12)` in `C`. Only `delta` at the section matters.

*The leading `delta`.* Take the inner orbit circular, in the plane `(i, g)` perpendicular to `k`,
longitude `lam` from `i`. Then `N.i = -c x` and `N.g = y` (section 4). The program checks

    (q.N)^2 = S/2 + [A0 cos 2lam + B0 sin 2lam]/2,   A0 = c^2 x^2 - y^2,  B0 = -2 c x y,

so `Psi_osc = (3/4) P0 (A0 cos 2lam + B0 sin 2lam)` for the quadrupole `P0 P2(q.N)`. Its zero-mean
primitive is `(3/4) P0 (A0 sin 2lam - B0 cos 2lam)/2` (program). Then `delta = -(rho + C/H) {H, G}`
and `{H, F} = -d_theta F / rho` (from `dH/dt = d_theta <Psi>/rho` with energy `... - Psi`), so
`delta = (1 + C/(rho H)) d_theta G` up to the sign of the generator. The program checks

    d_theta A0 = -2 (1 + c^2) x y,     d_theta B0 = 2 c (y^2 - x^2),

so **at the section `x = 1, y = 0` the cosine coefficient is fixed and only `B0` moves, by `-2 c`.**
Hence at the section

    delta = (3/4) P0 c cos 2lam (1 + O(p)).

Off the section `d_theta A0` is `O(1)` and `delta = O(p^6)`: that is the bound of the first attempt
and of second-order-averaging section 6. At the section it is one power smaller, `O(p^7)`.

*The scale.* Matching the mean part `-(3/4) P0 (k.N)^2` to note 183's `dC/dtheta = -2 a0 p^3 W x y`
gives `P0 = (4/3) a0 p^3 W thetadot` with `thetadot = H W^2/Q^2 = sqrt(K) p^3 W^2`. So (program)

    delta(section) = a0 sqrt(K) p^6 W^3 c cos 2lam,   W = 1 + X at the section,

and with `c = sigma p`, `sigma sqrt(K) = nu K/(2 gamma)`, (6.1) gives

    D0 C_old - D0 C_new = p^4 J + O(p^5),
    J = +- (nu K / (4 pi gamma)) (1 + X)^3 [cos 2 lam_1 - cos 2 lam_0].               (6.2)

*Why `J` is not zero.* `lam_0` is free initial data, and `lam_1 - lam_0` is the circuit time, of size
`p^-3`, which varies continuously with `B` over the band. So there are band points where the
advance is a quarter turn modulo `pi`, and with `lam_0 = 0` the bracket is `-2` (program). There
`|J| = (nu K/(2 pi gamma)) (1 + X)^3 > 0` (`|X| < 1`), so

    |D0 C_old - p^4 Lambda X Y1| >= p^4 |J| - C' p^5,

which is not `<= C p^5` for small `p`. **The claim fails for the physical `C`.** The hand steps are R1:
(i) all other parts of `delta` at the section (octupole `p^8`, eccentricity `p^8`, `G'` `p^9`, second
order `p^12`) are `O(p^8)`, i.e. `O(p^5)` in `D0`; (ii) `P0` is read off note 183 (3); (iii) the phase
advance argument. The sign of `J` is not fixed here.

**Corrected statement.** For `C_new = C_old o Phi - delta`, an explicit function on phase space,

    D0 C_new = p^4 [Lambda X Y1 + O(p)]  on the graph (cited, S1 to S3, S7a),
    C_old - C_new = O(p^7) at the sections, O(p^6) between them (shown here up to R1).

`J` telescopes: the sum of (6.2) over `n` circuits is `delta(end) - delta(start)`, bounded by
`O(p^7)` in `C`, i.e. `O(p^5)` in `v = (C - sigma p)/p^2`. A barrier argument (H3, H4) must use `C_new`.
It may then pass to `C_old` at a cost of `O(p^5)` in `v`, but **not** per circuit: the physical
`v` is not monotone from one section to the next.

## 7. What remains (strictly smaller statements)

1. **S1.** The tail derivative by Bernstein on the circle (J2) and the shape J1 (tail-bound leaf).
2. **S2.** Q1 to Q7 of second-order-averaging for the real system (its J-Q), and J-rate.
3. **S3.** A1 to A5 (scale-factors-frozen), xy-S1 to xy-S3 (xy-drift-remainder).
4. **S7a.** J-shift and J-D0 of second-order-averaging.
5. **R1** (i) to (iii), for the refutation of the physical version only. Nothing in the corrected
   statement rests on R1.
6. **K2, N1.** That no source is outside the table; the form of the normal form.

## 8. Does the ledger close the h24 `sorry`?

No. It splits it into the cited items S1, S2, S3, S7a, each conditional on named hand estimates
in its own leaf, and it adds a correction: the h24 statement holds for `C_new` only, and for the
physical `C` it is wrong at the same order `p^4` (6.2). Any H3 or H4 leaf that reads `D0 C` per
circuit must say it means `C_new`.

`--sorries` on `general_theorem.chem.py` was **not run**: this leaf edits no file it imports.

## Checks

`uv run chemlean three_bodies/leaves/r2-g5-source-ledger.chem.py`: 24 theorems, 5 `sorry`
(S1, S2, S3, S7a, R1). Ruff and the test suite were not run, as instructed.
