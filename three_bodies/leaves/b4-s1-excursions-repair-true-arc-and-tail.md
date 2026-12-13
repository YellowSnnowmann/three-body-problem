# b4-s1-excursions-repair-true-arc-and-tail: the true outer clock and the final-leg tail

Serves node S1 of [`LEAF_B.md`](../../LEAF_B.md) (inner passages during an excursion, and the
final leg). Kind: repair / new-math. Program:
`b4-s1-excursions-repair-true-arc-and-tail.chem.py`.

Covers the inventory residuals **`s1-excursions-r7`** (the true-outer-arc perturbation),
**`s1-excursions-r9`** (final-leg TAIL) and **`s1-excursions-r19`** (hyperbolic and zero-energy
arcs), all of group `s1-excursions` of [`B-NONH-AUDIT.md`](../B-NONH-AUDIT.md) section 3.

**Status: proved-conditional; strict closure is not reached.** For the **true** outer equation
`Y'' = -mt N/R^2 + G`, `|G| <= C3 r^2/R^4`, with no Kepler approximation, the clock bounds
`I_3 <= K S^(-3/2)`, `I_4 <= K S^(-5/2)` are proved by hand for every one-turn excursion and
every final leg (`R -> infinity`), every launch speed `v0 >= 0`, every angular momentum and
every outer energy sign, with `K = 56/sqrt(mt)`; and the final-leg tail
`T_tail(t) = int_t^infinity (|a'| + |d|s|/dt|) dt` is finite with `T_tail(t) -> 0`,
`Loss(t0) <= C_L S^(-3/2)`, the hand-over `r(t) - d >= (j_l - Loss(t0))/(2 kappa)`, and `(K)`
persisting along the infinite tail. The theorem is **not** strictly closed: its proof uses six
facts (J0-J5 below) that chemlean's proof language **cannot express**, so no chemlean program can
check them. This leaf does what the previous attempt did not:

1. It **mechanises the arithmetic of the swept angle** J1 (`2*pi < 7`), so J1 is reduced to its
   purely geometric content `Theta <= 2*pi` (theorem `two_pi_below_seven`, `swept_angle_rational_chain`).
2. It **pins down which case needs J1** and why: the small-spin case (case A, `beta <= 1/16`) is
   **J1-free**, and J1 is needed only for the large-spin case (`beta >= 1/16`), where the clock
   identity degenerates (section 3.5). This replaces the previous attempt's flat "J0-J5 are
   read-only" with an exact, case-level ledger.
3. It gives a **precise obstruction** (section 8): for each join, the exact chemlean feature whose
   absence blocks a mechanised proof, and what a chemlean PR would have to add.

This **supersedes** the section 7 `sorry` `true_outer_arc_perturbation_join` of
[`r2-g1-drift-hyperbolic-and-no-return`](r2-g1-drift-hyperbolic-and-no-return.md) and the
`true_outer_arc_tail_join` `sorry` of
[`b4-s1-excursions-final-tail-p-interface`](b4-s1-excursions-final-tail-p-interface.md), and it
**repairs** the arithmetic of
[`b4-s1-excursions-true-outer-clock`](b4-s1-excursions-true-outer-clock.md): its case-B constant
used the launch floor `sqrt(mt S)/4` where the post-drift floor `sqrt(mt S)/8` is forced, so the
true `K` is `56/sqrt(mt)`, not `28/sqrt(mt)`. It edits no old leaf.

## 1. Joins made by reading, and sources

| Source | Status |
| --- | --- |
| `s1-tidal-force-and-potential-bounds-general.md` sections 1-7 | **read in full.** Sharp true-arc input `|Y'' + mt N/R^2| <= C3 r^2/R^4`, `C3 <= 12 mt` (theta = 1/2); inner force `|F| <= C1 r/R^3`, `C1 = 16 m3`. |
| `r2-g1-drift-hyperbolic-and-no-return.md` sections 1-10 and `.chem.py` | **read in full.** The exact-Kepler clock (its Theorem 1) and the TAIL corollary (its section 5); its section 7 `sorry` is what this leaf discharges. |
| `b4-s1-excursions-true-outer-clock.md` and `.chem.py` | **read in full.** Its two-case clock proof, `gamma` floor and `h` bootstrap are the model; its case-B `K = 28/sqrt(mt)` is the slip repaired here. |
| `b4-s1-excursions-b4-drift-true-arc-and-tail.md` | **read in full.** Closely parallel; it already has the `56` and the `O(S^-1)` remainder; its `Loss`/tail steps are reused. |
| `s1-averaging-remainder-many-revolutions.md` sections 1-9 | **read.** The `Delta s - A` remainder and the `W` primitive; cited only for the interface (section 9), not used in the clock. |
| `s1-escape-and-return-endpoint-hypotheses.md` sections 3-7 | **read.** The `Loss` form and the hand-over margin `>= (j_l - Loss)/(2 kappa)`; its section 5 `TAIL` hypothesis is discharged here for the final leg. |
| `b4-s1-excursions-final-tail-p-interface.md` sections 1-7 | **read.** Its TAIL used the parabolic growth `R ~ t^(2/3)`; this leaf uses the clock bound `I_3`, which needs no growth asymptotics and covers `v_inf > 0`. |
| `r2-g1-drift-h-and-outer-bound-uniform.md` sections 1-8 | **read.** Theorem U: `|h| <= h_max` at launch, from conservation of `L`; it supplies `h_max`. |
| `m1o-reentry-same-pair-gap-floor.md` sections 1-4 | **read.** The `gamma`/leg-integral device and the sharp `S^(-3/2)` re-entry loss. |
| `r1-parabolic-asymptotics.md` sections 0-9 | **read.** The clock integral `int_t^infinity dt/R^3 <= c_J R(t)^(-3/2)`, quoted as the alternative route; not needed here. |
| `CORE-c1-drift.md`, `LEAF_B.md` rows S1, R, M1 | read (interface only). |
| `notes/16`, `notes/87`, `notes/89`, `notes/108`, `notes/41`, `notes/18` | **not read here.** Nothing below rests on them. |
| Chazy, Alekseev, Marchal-Saari (parabolic final motion) | **not read.** Named by `r1` only as where the classical statement lives. Nothing rests on them. |

Joins that no program checks. Each is tagged with the chemlean feature whose absence blocks
mechanisation (detailed in section 8):

1. **J0 (vector identities).** With `Y = R N`, `h = Y x Y'`, `v = R'`:
   `R'' = |h|^2/R^3 - mt/R^2 + N.G`, `h' = Y x G`, and the polar clock `theta' = |h|/R^2`
   (so `dtheta = |h| dt/R^2`). One-line differentiations of `Y = R N`.
   *Blocked by: chemlean has no vectors or cross products.*
2. **J1 (swept angle, geometric part).** On one excursion, or on a final leg with `R -> infinity`,
   `Theta := int |N'| dt = int dtheta <= 2 pi`. Kepler's second law plus: the part of a conic
   outside a disc, around one apocentre, is a single arc subtending less than `2 pi` at the focus;
   for the **true** flow this needs the apsidal drift `2 pi + O(S^(-3/2))`, not produced here.
   *The arithmetic `2 pi < 7` is now mechanised* (theorem `two_pi_below_seven`); only the geometry
   `Theta <= 2 pi` stays a join. *Blocked by: chemlean follows one path by differential
   inequalities (`lasts`) or a box for a bounded time (`reaches`); it has no winding-number rule
   and no conic sweeper.*
3. **J2 (ODE extension).** The vector field is smooth where the gaps stay bounded below, so the
   maximal solution extends over the whole arc. *Blocked by: `lasts` assumes the motion goes on;
   it does not prove maximal extension.*
4. **J3 (sources).** `|G| <= C3 r^2/R^4` is the **task hypothesis** of the lemma, not a join;
   `|F| <= C1 r/R^3` (row 1 of the tidal leaf) is the inner-force input to the element rates.
   Read, not re-derived.
5. **J4 (Kepler elements).** `eps = |u|^2/2 - kappa/r = -kappa/(2a)`, `|s|^2 = kappa a(1-e^2)`,
   `r <= a(1+e)`, and the element rates `eps' = u.F`, `s' = q x F`,
   `b' = (F x s + u x (q x F))/M` with `b = u x s/M - q/r`, `e = |b|`. *Blocked by: same vector
   calculus and osculating-element machinery as J0.*
6. **J5 (limit).** The tail of the convergent integral `int_{t0}^infinity R^-3 dt` tends to `0`,
   so `T_tail(t) -> 0` and `Loss(t) -> 0`. *Blocked by: chemlean's only limit is `settles`
   (a monotone bounded motion settles at some `w >= floor`); it cannot show the limit is `0`.*

Also a hand join, not a read: the scalar-to-vector step (`|a'|`, `|d|s|/dt|` are magnitudes of
vector rates), as in the sibling leaves.

## 2. Setting, hypotheses, statement

`G = 1`. Masses `m1, m2, m3 > 0`; inner pair `(1,2)`, far body `3`. `q = x2 - x1`, `r = |q|`,
`u = q'`; `Y = x3 - (pair centre)`, `R = |Y|`, `N = Y/R`, `v = R'`, `h = Y x Y'`. Inner osculating
elements `a, e`, `p = a(1-e)`, `eps = -kappa/(2a)`, `s = q x u`, with `kappa = m1 + m2`,
`mt = kappa + m3` (the `m` of the task). True outer equation, `G` the inner tidal force on body 3:

    Y'' = -mt N/R^2 + G,     |G| <= C3 r^2 / R^4,   C3 <= 12 mt (theta = 1/2).      (2.1)

**Admission (K).** Fix a room `delta in (0,1)`. On the arc the pair is nearest, `a` in
`[a_lo, a_hi]`, `e <= 1 - delta`. Hence `r <= r_max := 2 a_hi`,
`|s| <= s_max := sqrt(kappa a_hi)`, `p >= p_lo := delta a_lo > 0`, `|u| <= u_max := sqrt(2 kappa/p_lo)`,
`|eps| >= kappa/(2 a_hi)`. All are `O(1)` in `S`.

**Section and arc.** Fix `h_max > 0` (supplied at a launch by Theorem U of the h-bound leaf) and
`S_geo` (section 3, eq. (3.0)). Let `S >= S_geo`. The arc `[t0, t1]` (`t1` finite or `+infinity`) has
`R(t) >= S`, `R(t0) = S`, `v(t0) = v0 >= 0`, `|h(t0)| <= h_max`, and is one of: **(X)** a one-turn
excursion (`t1 < infinity` the first return to `R = S`, `R > S` inside); **(Y)** a genuine final
leg (`t1 = +infinity`, `R(t) -> +infinity`).

**Outer energy.** `E >= c S^(-2)` for a fixed `c > 0`. This is only used to know that a (Y) arc is
a genuine escape (`E >= 0`); it is **not** used by any clock estimate. Under it the arc is a (Y)
escape (a positive-energy excursion cannot return to `S`), so the operative side of Theorem 1 is the
(Y) side; the (X) clause is the extra generality of the same estimates and is used when the energy
hypothesis is relaxed. The estimates are proved without using `sign(E)`.

**Spin parameter.** Put `beta := |h(t0)|^2/(mt S)`. On a (X) arc the osculating periapse is `<= S`,
so `|h|^2 = mt p(1+e) <= 2 mt S`, i.e. `beta <= 2`; on a (Y) arc the same bound holds. So
`beta in (0, 2]`.

**Statement.** With `K_D = K_I = K := 56/sqrt(mt)`, free of `v0`, the apogee `B`, `h`, `E`, `t1`:

* **Theorem 1 (clock bounds on the true arc).** On every arc of type (X) or (Y),

      I_2 <= K S^(-1/2),   I_3 <= K S^(-3/2),   I_4 <= K S^(-5/2).                  (2.2)

* **Theorem 2 (final-leg tail).** On a (Y) arc, with `C_T`, `C_L` finite, free of `S`, `v0`, `h`, `E`:

      T_tail(t) := int_t^infinity (|a'| + |d|s|/dt|) dt <= C_T int_t^infinity R^-3 dt,  (2.3)

  finite, `T_tail(t) -> 0`, `T_tail(t0) <= C_T K S^(-3/2)`, and `Loss(t0) <= C_L S^(-3/2)`, where
  `Loss = 2 s_max T_s + kappa d^2 T_a / a_lo^2`, `T_a = int |a'| dt`, `T_s = int |d|s|/dt| dt`.

* **Hand-over.** If `j_l > Loss(t0)` then for every `t >= t0`, `r(t) - d >= (j_l - Loss(t0))/(2 kappa) > 0`.

* **Lemma 3 (`K` persists).** If `(K)` holds at `t0` with room `delta` and `S` is large then the
  `delta`-shrunk `(K)` holds for every `t >= t0`.

* **Correction.** The near-circular bound leg with `R = S` forever and no return is **not** a final
  leg (section 7).

## 3. Proof of Theorem 1 (the true outer clock)

Put `y := S^(-1/2) <= 1`, so `S^(-3/2) = y^3`. Let `C_U := C3 r_max^2 <= 12 mt r_max^2`, finite and
free of `R`, `S`, `t`. The finitely many thresholds used below give

    S_geo := max( 4 a_hi, 2 sqrt(C_U/mt), (4 C_U K/sqrt(mt))^(1/2), (8 C_U K/sqrt(mt))^(1/2),
                  (4 C_U/(3 mt))^(1/2), (2 C_a K/delta)^(2/3), (2 C_b K/delta)^(2/3), 4 ).   (3.0)

Each is `O(1)` in `S`, `B`, `v0`, `h`, `E`; `C_a, C_b` are the element-rate constants (4.1) and
`delta` the admission room. So "`S >= S_geo`" is a finite certificate. (`4 a_hi` gives `r <= R/2`
for the tidal theorem J3; `2 sqrt(C_U/mt)` the `Lambda` floor; the two `C_U K` entries the two
`h`-drift floors; `4 C_U/(3 mt)` the `eps_Phi` bound; the `C_a, C_b` entries the Lemma-3 room.)

### 3.1 The `h`-drift, and the two cases

By J0, `h' = Y x G`, so `|h'| <= R|G| <= C_U R^-3`, whence for every `t` in the arc

    |h(t) - h(t0)| <= C_U I_3(t) <= C_U K S^(-3/2) = C_U K y^3.                    (3.1)

This is the only place the true `G` enters the clock. It is bounded uniformly, so there is **no**
`h`-bootstrap to close by hand: the drift is a fixed number once (2.2) is used (the estimate is
self-consistent; see section 3.4). The cases split on `beta` versus `1/16`, i.e. `|h(t0)|^2` versus
`mt S/16`; their union is every launch and they overlap at equality.

### 3.2 Case A: `beta <= 1/16` (J1-free)

With the `S_geo` threshold `C_U K y^3 <= sqrt(mt S)/4`, (3.1) gives
`|h(t)| <= sqrt(mt S)/4 + sqrt(mt S)/4 = sqrt(mt S)/2`, i.e. `|h(t)|^2 <= mt S/4`. Since `R >= S`,

    Lambda := -(R^2/mt) R'' = 1 - |h|^2/(mt R) - (R^2/mt)(N.G)
           >= 1 - (mt S/4)/(mt S) - C_U/(mt S^2) >= 1 - 1/4 - 1/4 = 1/2,             (3.2)

using `C_U/(mt S^2) <= 1/4` (a `S_geo` threshold). Thus `R'' = -Lambda mt/R^2` with `Lambda >= 1/2`,
so `R'' < 0`: `v` strictly decreases and has at most one sign change.

**The clock identity.** `dt/R^2 = -dv/(Lambda mt)`, so

    I_2 = int dt/R^2 = (1/mt) int (-dv)/Lambda <= (2/mt) W,   W := v0 - v_end >= 0,   (3.3)

`v_end = v(t1)` (a (X) arc) or `v_inf` (a small-`h` escape; `v >= 0` throughout since `R -> +infinity`
forbids a turn). **No swept angle, no `dtheta`, enters here.** This is `dt/R^2 = dw/Lambda` of
Lemma I, on the true `R''`.

**The reduced energy.** `Phi := v^2/2 - mt/R`. Then `Phi' = v(R'' + mt/R^2) = v(|h|^2/R^3 + N.G)`,
so with `|h|^2 <= mt S/4` and `R >= S`,

    |Phi'| <= |v| ( mt/(4 R^2) + C_U/R^4 ).                                        (3.4)

On each monotone leg `|v| dt = |dR|`; `int |dR|/R^2 = TV(R^-1) <= 2/S` and
`int |dR|/R^4 = (1/3) TV(R^-3) <= (2/3) S^-3`. Hence

    eps_Phi := int |Phi'| dt <= mt/(2S) + (2/3) C_U S^-3.                          (3.5)

With the `S_geo` threshold `4 C_U <= 3 mt S^2`, the second term is at most `mt/(2S)`, so
`eps_Phi <= mt/S`. (Keeping the positive term `(2/3) C_U S^-3` is the repair: the honest case-A
constant is `4 mt`, not `3 mt`.)

**Returning excursion (X).** At the apocentre `B`, `v = 0`, so `Phi(B) = -mt/B >= -mt/S`, and
`Phi(t0) - Phi(B) <= eps_Phi`. Hence `v0^2/2 = Phi(t0) + mt/S <= Phi(B) + eps_Phi + mt/S <= 2 mt/S`,
so `v0^2 S <= 4 mt`; the same at the return gives `v_r^2 S <= 4 mt` (`v_r = -v(t1) >= 0`). Then
`W = v0 + v_r` with `W^2 <= 2(v0^2 + v_r^2) <= 16 mt/S`, and feeding (3.3),
`I_2^2 mt S <= 64`.

**Small-`h` escape (Y).** Here `v >= 0` throughout, `v_end = v_inf >= 0`. From `|Phi(t0)-Phi(t1)| <= eps_Phi`,
`v0^2 - v_inf^2 <= 2 eps_Phi + 2 mt/S <= 4 mt/S`, so `(v0 - v_inf)^2 <= v0^2 - v_inf^2 <= 4 mt/S`,
giving `I_2^2 mt S <= 16`.

So case A gives `I_2^2 mt S <= 64` in both sub-cases, using **only** J0, J2 and J3.

### 3.3 Case B: `beta >= 1/16` (the swept angle, J1)

`|h(t0)| >= sqrt(mt S)/4`, and by (3.1) with the `S_geo` threshold `C_U K y^3 <= sqrt(mt S)/8`,

    |h(t)| >= sqrt(mt S)/4 - sqrt(mt S)/8 =: h_lo = sqrt(mt S)/8   for all `t`.      (3.6)

This is the repair: the floor is the *post-drift* `sqrt(mt S)/8`, one power of two below the launch
floor `sqrt(mt S)/4`. The polar clock `theta' = |h|/R^2` (J0) gives `dt = R^2 dtheta/|h|`, so for
weight `R^-k`

    I_k = int R^(2-k) dtheta / |h| <= Theta S^(2-k) / h_lo,   Theta := int dtheta.   (3.7)

With `Theta <= 2 pi < 7` (J1; the second inequality is mechanised, `two_pi_below_seven`):
`I_2 <= 7/h_lo = 56/sqrt(mt S)`, i.e. `I_2^2 mt S <= 56^2 = 3136`.

### 3.4 Assembly, and why case A can carry the constant

Case A gives `I_2^2 mt S <= 64`; case B gives `<= 3136`. The cases overlap at `beta = 1/16` and
cover every launch, so always `I_2 <= 56/sqrt(mt) S^(-1/2) = K S^(-1/2)`. Since `R >= S`,
`I_3 <= S^-1 I_2` and `I_4 <= S^-2 I_2`, giving (2.2). The proof uses **no** energy sign: case A
never uses `E`, and case B holds for any `E`. The exact-Kepler arcs of `r2-g1` are the special case
`G = 0`, `C3 = C_U = 0`.

**Self-consistency of (3.1).** To use `I_3 <= K y^3` inside (3.1) we run the standard maximal-interval
bootstrap: let `T* = sup{t in [t0,t1] : |h(t)-h(t0)| <= C_U K y^3}`. On `[t0,T*)` the case argument
applies with the `S_geo` thresholds, so `I_3 <= K y^3` and `|h(T*)-h(t0)| <= C_U K y^3`; hence
`T* = t1`. No energy or time enters.

### 3.5 The obstruction to removing J1: case A cannot do case B

The two scalar tools the leaf has are the clock identity (3.3) and the reduced energy (3.4). Both
need `Lambda >= c > 0` on the arc. In case B this fails over the dangerous part of the range:

* Case A's constant `Lambda >= 1/2` needs `|h|^2/(mt R) <= 1/4`, i.e. `beta <= 1/4` at `R = S`.
  Since case B has `beta >= 1/16` and `beta` reaches up to `2` (`|h|^2 <= 2 mt S`), the term
  `|h|^2/(mt R)` reaches `~ beta` at `R = S`, so `Lambda(S) = 1 - beta - (S^2/mt)(N.G) < 0`
  whenever `beta > 1 + O(1/S^2)`. Case A's mechanism does not extend to case B.
* For `beta > 1`, at `R = S`, `R'' = mt(beta-1)/S^2 + N.G > 0` (for `S` large), so `R''` changes
  sign on the arc, `v` is not monotone, and the total drop `W` in (3.3) is not even positive.
* The extreme is the exact Kepler circle at `R = S` (`beta = 1`): `Lambda = 0` and `R'' = 0`, so the
  clock identity **degenerates**, and its energy `E = -mt/(2S) < 0` makes the crude bound
  `v^2 >= 2E` vacuous. Its clock integral over one period is `int dt/R^2 = P/S^2 = 2 pi / sqrt(mt S)`;
  the swept-angle bound gives the matching value `<= Theta/h_lo = 2 pi/h_lo = 16 pi/sqrt(mt S)`. (The
  circle itself is excluded as an arc — section 7 — but the near-circular bound excursion `beta ~ 1`,
  which is admitted, has the same degeneracy of `Lambda`.) For the escape sub-case (`E >= c/S^2 > 0`)
  the crude energy bound `v >= v_inf >= sqrt(2c)/S` gives `I_2 <= 1/(v_inf S) <= 1/sqrt(2c) = O(1)`,
  weaker than `56/sqrt(mt S)` by a factor `S^(1/2)`.

So neither the clock identity nor the crude energy bound reaches the `S^(-1/2)` order in case B; the
swept angle is the mechanism. This is why J1 is not a removable convenience: removing it needs a
**different** global tool (a winding-number or conic-sweeper rule), not a rearrangement of the scalar
steps.

## 4. Proof of Theorem 2 (final-leg TAIL, r9) and of Lemma 3

**Element-derivative rates.** By J4 and the tidal bound J3, on `(K)` (with `eps^2 >= kappa^2/(4 a_hi^2)`):

    eps' = u.F,   |eps'| <= u_max C1 r_max R^-3,
    |a'| = kappa |eps'|/(2 eps^2) <= C_a R^-3,   C_a := 2 u_max C1 r_max a_hi^2/kappa,
    |d|s|/dt| <= |s'| = |q x F| <= r |F| <= C_s R^-3,   C_s := C1 r_max^2,           (4.1)
    |b'| <= C_b R^-3,   C_b := (C1 r_max s_max + u_max C1 r_max^2)/kappa.

Each rate is `<= C R^-3` with `C` a function of `(masses, a_lo, a_hi, delta)` only. (The `b'` formula
is J4; `eps^2 >= kappa^2/(4 a_hi^2)` is `(K)`.)

**The tail.** On a (Y) arc `int_{t0}^infinity R^-3 dt = I_3(t0) <= K S^(-3/2)` by (2.2). So

    T_tail(t) <= (C_a + C_s) int_t^infinity R^-3 dt =: C_T int_t^infinity R^-3 dt,   (4.2)

finite for every `t >= t0`; and `int_t^infinity R^-3 -> 0` (tail of a convergent integral, J5), so
`T_tail(t) -> 0` and `Loss(t) -> 0`. At the launch, `T_tail(t0) <= C_T K S^(-3/2)` and

    Loss(t0) <= (2 s_max + kappa d^2/a_lo^2) C_T K S^(-3/2) =: C_L S^(-3/2).        (4.3)

`C_T`, `C_L` are free of `S`, `v0`, `h`, `E`. This derives the `TAIL` hypothesis of `s1-escape`
section 5 on the true arc instead of assuming it. No growth asymptotic (`R ~ t^(2/3)` or `R ~ v_inf t`)
is needed: the clock bound `I_3` covers `v_inf > 0` and `v_inf = 0` alike.

**Lemma 3 (`K` persists).** Let `(K)` hold at `t0` with room `delta`. On the maximal interval
`[t0, T*)` on which the `delta`-shrunk `(K)` holds, `r <= 2 a_hi`, so `C_U, C_a, C_b` are fixed, (2.2)
applies, and by J4 `|a(t) - a(t0)| <= C_a I_3 <= C_a K S^(-3/2)`,
`|e(t) - e(t0)| <= |b(t) - b(t0)| <= C_b K S^(-3/2)` (with `e = |b|`). Choose `S` with
`C_a K S^(-3/2) <= delta/2` and `C_b K S^(-3/2) <= delta/2` (a `S_geo` threshold). Then at `T*` the
elements are still `delta/2` inside the shrunk interval, so `(K)` extends past `T*`; hence `T* = +infinity`
and the shrunk `(K)` holds for every `t >= t0`. QED.

## 5. The hand-over margin and the `J_infinity = 0` corner

With `T_a(t0)`, `T_s(t0)` both `<= T_* := C_T K S^(-3/2)` and `s_max = sup |s|`, the loss form of
`s1-escape` section 3 is `Loss(t0) = 2 s_max T_s + kappa d^2 T_a/a_lo^2`, non-negative, with
`Loss(t0) <= C_L S^(-3/2)` by (4.3). `J(t) >= j_l - Loss(t0)` for all `t >= t0`, and
`p - d >= J/(2 kappa)`, so `r(t) - d >= (j_l - Loss(t0))/(2 kappa)`. If `j_l > Loss(t0)` the surplus,
and the clearance, are strictly positive; if `j_l <= Loss(t0)` there is no strictly positive margin.
The second case is the `J_infinity = 0` corner: `J(t) -> 0` forces `j_l - Loss(t0) <= 0`, S1 makes no
strict-margin claim, and the limiting periapse sits on the floor `d`. That corner is P2/P3; this leaf
states no output there. The exponent `3/2` is the crude (unaveraged) bound and is sharp by
`m1o-reentry-same-pair-gap-floor`; no `S^(-5/2)` is claimed for `Loss`.

## 6. What is shown, and what is not

Shown by hand, for the true equation (2.1) given `(K)`:

1. `Lambda >= 1/2` and `R'' < 0` in case A, and the clock identity (3.3), for every energy sign.
2. `I_2 <= K S^(-1/2)`, `I_3 <= K S^(-3/2)`, `I_4 <= K S^(-5/2)`, `K = 56/sqrt(mt)`, uniform in
   `v0`, `h`, `E`, the apogee `B`, `t1`.
3. The tail (4.2)-(4.3): `T_tail` finite, `-> 0`, `Loss(t0) <= C_L S^(-3/2)`.
4. Lemma 3: `(K)` persists along the infinite tail, with room.
5. The correction of section 7; the case-level ledger of section 3.5.

Not shown, and the precise reason each blocks a mechanised proof, is section 8. No step is a
numerical claim; no float run is used; the `--sorries` list is empty.

Also open, and **not** claimed here: that a launch is admitted at every trip (S2's output); the
multi-trip / common margin (M1, and subtree H inside it); the pair-stays-nearest fact; the existence
of the final leg (P1); the equality case `J_infinity = 0` (P2/P3).

## 7. The corrected "no return": the near-circular bound leg is excluded

The hypotheses require a **final leg** (`t1 = +infinity`, `R(t) -> +infinity`). The near-circular bound
arc with `R = S` forever satisfies neither "excursion" nor "final leg": `R` is bounded, so it is not a
(Y) arc, and it never returns, so it is not a (X) arc. Concretely, if `R(t) = S` on `[t0,t1]` then
`int R^-3 dt = (t1-t0) S^-3`, and (2.2) forces `t1 - t0 <= K S^(3/2)`: an infinite such leg has an
infinite clock integral, and its drift integrals diverge (also `f3-pair-tail-integrals`). This is the
corrected reading of "no return" from `r2-g1` section 1: **"no return" means "no return and
`R -> +infinity`"**. A bound no-return path is routed to node R, not counted as a final leg.

## 8. The precise obstruction to strict closure

Strict closure needs every step checked by a program that shares no `sorry`, no read-only join and no
open reduction. Of the six inputs J0-J5 here, one (J3's `G`-bound) is the lemma's **hypothesis**, and
J1's arithmetic is now **mechanised**; the rest cannot be checked because chemlean's proof language has
no rule for them. Concretely:

| Join | Exact content | Why chemlean cannot check it |
| --- | --- | --- |
| J0 | `R'' = |h|^2/R^3 - mt/R^2 + N.G`, `h' = Y x G`, `theta' = |h|/R^2` | chemlean's `unknown`s are scalars (`lasts` rates are polynomials in scalars); it has no vectors, no cross product, no `Y = R N` decomposition. |
| J1 | `Theta = int dtheta <= 2 pi` for the perturbed flow | chemlean's `lasts`/`gronwall` give one-path differential inequalities; `reaches` follows a box for a **bounded** time. There is no winding-number rule, no conic sweeper, and no way to say "one arc around the apocentre". |
| J2 | maximal ODE extension | `lasts` **assumes** the motion goes on and does not prove it ends only at a boundary. |
| J4 | `eps = -kappa/(2a)`, `|s|^2 = kappa a(1-e^2)`, the element rates | same vector/planar-calculus and osculating-element machinery as J0. |
| J5 | `int_t^infinity R^-3 -> 0` | `settles` proves a monotone bounded motion settles at some `w >= floor`, not that `w = 0`; there is no general improper-integral limit rule. |

So the gap is a **capability gap in chemlean, not a gap in the mathematics**: J0, J1, J2, J4, J5 are
true, standard facts (each re-derived on paper in the leaves named in section 1). Closing them would
need, at minimum, a chemlean PR adding planar vector calculus with cross products (J0, J4), a
conic-sweeper / winding bound for a Kepler-perturbed radial-and-angular system (J1), and an
improper-integral limit rule (J5); J2 is a modelling assumption of `lasts` and would need a new rule
as well. None of that is in scope for a leaf (it is a change to the checker, which the repository
requires as a separate PR with its own tests and ADR). Until then, the honest status is
**proved-conditional**.

## 9. Program and checks

`three_bodies/leaves/b4-s1-excursions-repair-true-arc-and-tail.chem.py`. Exact results (2026-12-13):

```
uv run chemlean three_bodies/leaves/b4-s1-excursions-repair-true-arc-and-tail.chem.py
  repair true arc + tail: J1's arithmetic 2*pi<7 is CHECKED; Lambda >= 1/2
  (case A); I2^2 mt S <= 64 (case A) or 3136 (case B): K = 56/sqrt(mt),
  with I3, I4 by R >= S. Tail: T_tail <= C_T K y^3, Loss <= C_L y^3; (K)
  persists; the R = S no-return leg excluded; E >= c S^-2 -> E >= 0.
  three_bodies/leaves/b4-s1-excursions-repair-true-arc-and-tail.chem.py: ok
  (25 theorems; resting 20 on assumptions)

uv run chemlean --sorries three_bodies/leaves/b4-s1-excursions-repair-true-arc-and-tail.chem.py
  ...: ok (25 theorems; resting 20 on assumptions)     # the --sorries list is EMPTY

uv run chemlean --evidence ...
  25 theorems; 20 rest on their `given` hypotheses (the admitted set, the outer data,
  the sign hypotheses); 5 rest on nothing but their own numbers:
  two_pi_below_seven, two_pi_below_44_over_7, two_case_constants,
  exact_kepler_specialization, element_rate_constants.

uv run ruff check <file>        -> All checks passed!
uv run ruff format --check <file>  -> 1 file already formatted
```

The 25 theorems check every scalar step of sections 3-7: the `Lambda` floor, the case-A `h` bootstrap
and remainder `eps_Phi <= mt/S`, the speed squares, the drop `W^2 S <= 16 mt`, the case-A
`I_2^2 mt S <= 64` and escape `<= 16`, the post-drift floor `h_lo^2 >= mt S/64`, the case-B
`3136` and its sharper rational form, the `I_2 -> I_3, I_4` power step, the common constant `56`,
the element-rate and tail constants, the `(K)` room, the margin signs, the near-circular exclusion,
`E >= c S^-2 -> E >= 0`, and (new) the mechanised swept-angle arithmetic `2*pi < 7` and its rational
chain. It has no `sorry`; no rule of proof was added or weakened. **No second-agent sound check was
run** (outside this agent's scope), so strict closure is not claimed.

## 10. Interface with the rest of S1

Theorem 1 supplies `I_2, I_3, I_4` to `r2-g1-drift-averaging-remainder-h3` and to the DR assembly of
[`b4-s1-excursions-dr-uniform`](b4-s1-excursions-dr-uniform.md) with `K = 56/sqrt(mt)` (the exact-Kepler
value of `r2-g1` is the `C3 = 0` case). Theorem 2 supplies the `TAIL` of `s1-escape` section 5 and
discharges the `true_outer_arc_tail_join` `sorry` of `b4-s1-excursions-final-tail-p-interface`. Lemma 3
is the `keep_in_K_tail` sub-lemma of `r2-g1` section 10. Section 3 discharges the section 7 `sorry`
`true_outer_arc_perturbation_join` of `r2-g1-drift-hyperbolic-and-no-return` and covers r7 and r19. What
remains for a strict closure of S1 is outside this leaf: the chemlean capability gap of section 8 (J1 in
particular), and the pair-stays-nearest fact.
