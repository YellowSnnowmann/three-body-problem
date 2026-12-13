# R2 G1 H21. The induction with p as a holomorphic parameter

Round 2 leaf of G1-H21 in [LEAF_B.md](../../LEAF_B.md), section H.
Kind: reduction. Program:
[r2-g1-h21-induction-and-p-analyticity.chem.py](r2-g1-h21-induction-and-p-analyticity.chem.py).
It replaces joins J4 and J6 of
[h21-equivariant-normal-form.md](h21-equivariant-normal-form.md) and
gives N1 of [h21-return-map-differentiated.md](h21-return-map-differentiated.md)
(read only to the extent named below).

**Status: proved-conditional.** Every step from the data (D1 to D4
below) to the conclusion is shown. The data are not shown here: they are
the subject of two other round 2 leaves. Three textbook facts are used
(section 1) and not looked up. Two corrections to the statement as given
are made (section 2). Nothing else is open.

## 0. Joins by reading, and sources

Joins that no program checks:

* **D1. Weights of the interaction.** `Psi` is holomorphic and bounded in
  `(z, p)` on `T_sigma x P0`, and `Psi = p^6 psi` with `psi` holomorphic
  and bounded there too (so `Psi` is divisible by `p^6` through `p = 0`).
  Here `z` is the whole list of scaled variables: inner Cartesian `(q, u)`
  and scaled outer `(Y', V')`. `T_sigma` is the complex tube of width
  `sigma` round the real region, and does not depend on `p`.
  `P0 = {|p| < p0*}`. This is `r2-g1-h21-data-exact-weights`. That file
  was not in the tree when this leaf was written. In round 2 review it
  was read (sections 1 to 5). Its Steps A to C give D1 and D2 as stated:
  `Psi_p = p^6 psi(q, Y', p^2)` holomorphic and bounded for complex
  `|p| <= p*`, and `rho B = rho p^2 J'`. Its correction 4 says `psi`
  depends on `p` only through `p^2`, so `Psi` has even weights only.
  That is not used here. Two cautions from it. Its tube is round `K_in`
  in `(q, Y')`. Its `Psi_p` at complex `p` is the continuation at fixed
  scaled variables, not the physical `Psi`.
* **D2. The outer term.** `rho B = p^2 rho J'(Y', V')` with `J'` holomorphic
  and bounded in `(Y', V')` only. This is the same lemma. It is the claim
  that `B = V^2/2 - K/|Y|` with `Y = Y'/p^2`, `V = p V'`.
* **D3. The bracket.** For each `p` the Poisson bracket on `z` is
  `{F, G}_p = {F, G}_in + (p/rho) {F, G}_out`, the inner part (bracket of
  `(q, u)`) plus `p/rho` times the outer part (bracket of `(Y', V')`), and
  nothing else. `rho` is a fixed positive constant. So the bracket is
  entire in `p`, and `p` is a parameter, not a function on phase space.
  This is `r2-g1-h21-fixed-parameter-reduction`. It was not seen when
  this leaf was written. In review its section 1 was read: it gives
  `{q, u} = 1` and `{Y', V'}_{p0} = p0/rho`, as used here. Its section 4
  says the glued map `Phi_{p(L)}` is not canonical. This leaf does not
  glue, so that does not touch it.
* **D4. The circle action.** `g_t` is the Kepler flow of `H0 = -1/(2I^2)`
  on the inner variables only, `2 pi`-periodic, holomorphic on `T_sigma`,
  mapping `T_sigma` to itself for real `t`, free of `p`, preserving every
  `{,}_p`, commuting with rotation and with complex conjugation. Its
  frequency `omega = I^-3` is bounded away from zero on the tube. This is
  J3 of the h21 leaf (note 52 section 2, which that leaf read). I did not
  open note 52 here.
  Review caveat, from `r2-g1-h21-circle-action-complex-tube` (read): `g_t`
  is complete only on `{eps < 0, q x u != 0}`. The tube it preserves is
  the saturation `T~_sigma = union_t g_t(T_sigma)`, which lies in
  `T_(C sigma)` of `K_in`, not in `T_sigma`. So "maps `T_sigma` to itself"
  holds for the saturated tube. To use D1 there, take `sigma` with
  `C sigma` below the width on which D1 holds. That the D1 bounds hold on
  the saturation is not checked in either leaf. It is a hand join and
  costs only a constant.

Textbook facts used, **not looked up** (each is one standard line):

* T1. Cauchy: a bounded holomorphic `F` on a tube of width `a` has all
  first `z`-derivatives bounded by `sup|F|/d` on the tube of width `a - d`.
  The same in `p` on a disc.
* T2. Holomorphic dependence of an ODE flow on parameters and initial
  data, so `Phi^t_p(z)` is holomorphic in `(z, p)` when the field is.
* T3. Riemann removable singularity (one variable, and several variables
  for a bounded function off the hypersurface `p = 0`), and the maximum
  principle on a disc.

Sources read for this leaf: the h21 leaf
[h21-equivariant-normal-form.md](h21-equivariant-normal-form.md)
(all of it, including its section 3), and the toy program of that leaf.
Note 183 and note 52 were **not** opened for this leaf. The program
here checks the algebra of the counts on a toy (section 8). Nothing rests
on a source that was only quoted, other than D1 to D4.

## 1. The objects

**Weight, by division.** For `w >= 0` let `Hol_w` be the set of functions
`F = p^w F~` on `T x P` with `F~` holomorphic in `(z, p)` and bounded. The
`w`-norm is `sup |F~|`. Note `Hol_w` contains `Hol_(w')` for `w' >= w`
(put `F~ = p^(w'-w) F~'`, bounded as `|p| < p*`). A function is called
**invariant** if it is rotation invariant, **real** if
`F(conj z, conj p) = conj F(z, p)`, and **g-invariant** if `F o g_t = F`.

**Division lemma (S).** Let `F` be holomorphic and bounded on `T x P`.
(a) If `|F| <= C |p|^w` there, then `F in Hol_w` with norm `<= C`.
(b) If, for each `z`, the Taylor series of `p -> F(z, p)` at 0 starts at
order `w`, and `|F| <= M`, then `F in Hol_w` with norm `<= M / p*^w`.
Proof. Fix `z`. In (a) the Taylor coefficient `f_k` obeys, for every small
`r`, `|f_k| <= C r^(w-k)` (Cauchy on `|p| = r`), so `f_k = 0` for `k < w`.
So `p -> F/p^w` extends holomorphically through 0 for each `z`; jointly it
is holomorphic off `{p = 0}` and bounded, hence holomorphic (T3). Its bound
is `C` by the hypothesis. In (b) the same extension holds. On the circle
`|p| = r < p*` we have `|F/p^w| <= M / r^w`, so by the maximum principle
`|F/p^w| <= M / r^w` inside, and `r -> p*` gives `M / p*^w`. QED.

What (S) is for. It turns a bound on a complex disc into divisibility. It
does **not** work for real `p` alone: a real smooth function that is
`O(p^w)` for all `w` need not be divisible by any power in a class that
stays bounded and analytic in the `p`-direction, and the induction needs
that. So the one analytic input the whole leaf rests on is D1 on a complex
disc. See section 2, item (c).

**Calculus of weights** (constants depend on `delta`, the dimension, `rho`,
`p*`, and, through the data, on `n`):

* (W1) `F in Hol_a`, `G in Hol_b` on `T`. Then `{F, G}_p in Hol_(a+b)` on
  `T - delta`, with norm `<= c delta^-2 |F~| |G~|`. Proof: `{F, G}_p =
  p^(a+b) ({F~, G~}_in + (p/rho) {F~, G~}_out)`. The bracket of the
  tilde functions is holomorphic and bounded by T1 (one derivative of each,
  `1/delta` each). The factor `p/rho` is bounded on `P`. No `p`-derivative
  appears anywhere.
* (W2) `G in Hol_b`. Then `{rho B, G}_p in Hol_(b+3)`. Proof: by D2, `rho B`
  does not depend on the inner variables, so only the outer part acts:
  `{rho B, G}_p = (p/rho) p^2 rho p^b {J', G~}_out`. The weight is
  `2 + 1 + b`. The "field of size `p^3`" of the h21 leaf is this
  statement, now an exact divisibility.
* (W3) `A F = (1/2 pi) int_0^(2 pi) F o g_t dt`, the circle mean. If
  `F in Hol_a` then `A F in Hol_a` with `(A F)~ = A F~`, same norm, no
  loss of width, because `g_t` does not involve `p` (D4). `A` is linear,
  `A A = A`, and commutes with multiplication by functions of `p`. Let
  `chi` solve `{H0, chi F} = -F` and `A chi F = 0` for `A F = 0`
  (the primitive along `g`, divided by `omega`). `chi` is given by a
  formula in `g_t` and `omega` that has no `p` in it. So
  `chi: Hol_a -> Hol_a`, norm `<= M_chi`, no loss of width, and `chi F` is
  invariant (resp. real) if `F` is, by D4.
* (W4) `A {rho B, G} = {rho B, A G}`. Proof: `g_t` preserves `rho B`
  (`rho B` has no inner variable and `g_t` acts on the inner variables
  only, D4) and preserves the bracket (D4, D3). So
  `{G, rho B} o g_t = {G o g_t, rho B o g_t} = {G o g_t, rho B}`.
  Average over `t`: `A{G, rho B} = {AG, rho B}`. For `A G = 0` this is 0.
* (W5) Composition. If `F in Hol_a` on `T_s` and `Phi_p` is a holomorphic
  family of maps `T_(s+1) -> T_s` in `z`, then `F o Phi in Hol_a` on
  `T_(s+1)`, with `(F o Phi)~ = F~ o Phi`, same bound. (The factor `p^a`
  does not see the map.) Likewise an integral `int_0^1 k(t) (F o Phi^t) dt`
  with bounded `k`.

## 2. The statement, corrected

The statement as given: for `6 <= s <= n-1`, `(I_s) => (I_(s+1))`, with
the same disc `P` and tube `T_(sigma-(s-5)delta)`. Three points.

**(a) The disc shrinks, finitely often.** The time-one map of `G_s =
p^s G~` has to exist from one tube to the next. That needs
`|p|^s * c |G~| / delta <= delta / 2`, and `|G~|` is a constant fixed by
the bounds of step `s-1`. So the radius of `P` at step `s+1` is chosen
after `|G~_s|` is known and must be smaller than `p*_s` in general. The
claim "same `P`" is not implied by the argument and is not true in
general: for large `p*` the map need not exist. The correct claim:

> **(I_s) => (I_(s+1)) with `p*_(s+1) <= p*_s`.** There are `n - 6` steps,
> so the final disc `P_n` is a fixed positive disc depending on `n`,
> `sigma`, the data constants. It tends to a smaller disc as `n` grows;
> nothing here says a disc independent of `n` exists. N1 is stated for
> each fixed `n`, so this is harmless there.

Bounds that hold on `P_s` hold on the smaller disc, so earlier
constants are not hurt.

**(b) Sharper than the invariant.** The invariant says `Z_(s+1)` has
weight `s+1`. The proof gives weight `s+3`. Both are fine.

**(c) What must be known on complex `p`.** The data must be holomorphic
in `p` on the disc (D1, D2). Real-`p` bounds alone are not enough
(section 1, after S). Everything below is derived from D1 to D4.

The invariant, so there is no doubt (on `T_s x P_s` with
`T_s = T_(sigma - (s-5) delta)`, all functions holomorphic, invariant,
real; `delta = sigma / (2n)` is one choice):

    (I_s)   E_s = H0 + rho B - Psibar + M_s + Z_s,
            Psibar = A Psi in Hol_6,
            M_s in Hol_12 with A M_s = M_s,
            Z_s in Hol_s  with A Z_s = 0.

`Psibar in Hol_6` by D1 and (W3). `E_s` is the energy in the coordinates
after `s - 6` changes. The `s = 6` case is `M_6 = 0`,
`Z_6 = -(Psi - Psibar)`: that is `Hol_6` by D1 and W3, and
`A Z_6 = -(A Psi - A A Psi) = 0`. The loss `delta` at `s = 6` is not
needed but is harmless.

## 3. Theorem (one step)

Let `6 <= s <= n-1` and assume `(I_s)` on `T_s x P_s`. Then there are
`p*_(s+1) <= p*_s` and a map `Phi_s(z, p) = (Phi^1_p(z), p)`, holomorphic,
real, rotation-equivariant, canonical for every `{,}_p`, from
`T_(s+1) x P_(s+1)` into `T_s x P_s`, such that `E_(s+1) = E_s o Phi_s`
satisfies `(I_(s+1))`, with

    M_(s+1) = M_s + A(rest),
    Z_(s+1) = {rho B, G_s}_p + (rest - A rest),
    G_s = chi(Z_s) in Hol_s,   {rho B, G_s}_p in Hol_(s+3),
    rest in Hol_(s+6).

Moreover `Phi_s` is the identity up to `O(|p|^s)` in the inner
coordinates and `O(|p|^(s+1))` in the scaled outer ones.

### Proof

**Step 1. The generator.** `G_s = chi(Z_s)` is in `Hol_s`, invariant, real,
holomorphic on `T_s x P_s`, with `A G_s = 0` and `{H0, G_s} = -Z_s` (W3).
The sign of `chi` is chosen for this; D4 gives it (omega bounded away
from zero).

**Step 2. The flow exists.** The field of `G_s` is `X = J(p) grad G_s` with
`J(p) = diag(1, p/rho)` in inner/outer blocks (D3), so `|J| <= c0`. By T1
on `T_s`, on `T_s - delta/2` it is bounded by `c0 (2/delta) |p|^s |G~_s|`.
Choose

    p*_(s+1) = min( p*_s, ( delta^2 / (4 c0 |G~_s|) )^(1/s) ).

Then for `|p| < p*_(s+1)` the time-one flow `Phi^t_p`, `0 <= t <= 1`,
starting in `T_(s+1) = T_s - delta`, moves each point by at most `delta/2`,
so stays in `T_s - delta/2`. By T2, `Phi^t_p(z)` is holomorphic in
`(z, p)`. It is canonical for `{,}_p` for every `p` including `p = 0`, where
the outer part of the bracket is zero (the bracket is degenerate there but
the identity `d/dt (F o Phi^t) = {F, G} o Phi^t` holds for every `p`). It
is real and equivariant. The displacement of an inner coordinate is at
most `2 c0 |p|^s |G~_s| / delta`; of a scaled outer one it carries the
extra factor `p/rho`. That is the stated `O(|p|^s)` and `O(|p|^(s+1))`.

**Step 3. Taylor with exact bookkeeping.** For `F` holomorphic on `T_s x P`,
with `ad F = {F, G_s}_p`,

    F o Phi = F + ad F + int_0^1 (1 - t) (ad^2 F) o Phi^t dt.

All brackets are evaluated on `T_s - delta/4` and `T_s - delta/2`
(two Cauchy losses of `delta/4`), so that `Phi^t` of `T_(s+1)` lands where
`ad^2 F` is defined. Apply it to each piece of `E_s`:

| Piece `F` | `ad F` | weight | `ad^2 F` | weight |
|---|---|---|---|---|
| `H0` | `-Z_s` (exactly) | `s` | `-{Z_s, G_s}` | `2s` |
| `rho B` | `{rho B, G_s}` | `s+3` (W2) | `{{rho B, G_s}, G_s}` | `2s+3` (W1) |
| `-Psibar` | `-{Psibar, G_s}` | `6+s` | `-{{Psibar, G_s}, G_s}` | `6+2s` |
| `M_s` | `{M_s, G_s}` | `12+s` | next bracket | `12+2s` |
| `Z_s` | `{Z_s, G_s}` | `2s` | next bracket | `3s` |

(W1 for every row except `rho B` first order, which is W2.) Only
`H0` has no weight of its own: its first bracket is the generator
equation and its second is in the table. Write `rest` for the sum of all
the entries of the table that are not the pair
`{ -Z_s [from H0], Z_s [itself] }` and not `{rho B, G_s}`, together with
the integrals. Then, by (W5), every entry of `rest` is in `Hol_w` with
`w` at least

    2s,   6+s,   12+s,   2s+3,   (the second-order entries, larger).

Each is `>= s+6`: `2s >= s+6` iff `s >= 6`. This is the only place where
`s >= 6` is used, and it is sharp (the program checks it fails at
`s = 5`). The others are `s+6 = s+6`, `s+12 > s+6`, `2s+3 >= s+6` for
`s >= 3`. So `rest in Hol_(s+6)` with norm bounded by `c(delta, n)` times
products of earlier norms.

**Step 4. The new energy.** Summing,

    E_s o Phi = H0 - Z_s + rho B + {rho B, G_s} - Psibar + M_s + Z_s + rest
              = H0 + rho B - Psibar + M_s + {rho B, G_s} + rest.

Put `M_(s+1) = M_s + A(rest)` and `Z_(s+1) = {rho B, G_s} + rest - A rest`.

* `A rest in Hol_(s+6) subset Hol_12` since `s >= 6` (W3). So
  `M_(s+1) in Hol_12`, and `A M_(s+1) = A M_s + A A rest = M_(s+1)`.
* `{rho B, G_s} in Hol_(s+3)` and `rest - A rest in Hol_(s+6)`, so
  `Z_(s+1) in Hol_(s+3) subset Hol_(s+1)`.
* `A Z_(s+1) = A{rho B, G_s} + A rest - A A rest = 0 + 0` by W4 and
  `A A = A`.
* `Psibar` is unchanged as a function of the new coordinates. Its change
  under `Phi` is inside `rest`.
* Reality, rotation invariance: each operation (bracket, `A`, `chi`, the
  flow, composition) preserves both, section 1.

All norms are sup norms of tilde functions on `T_(s+1) x P_(s+1)`: they
are bounded by `c(delta, n)` times the previous ones. This is `(I_(s+1))`.
QED.

**Where the key point is used.** The proof never divides a function by a
power of `p` after the fact. Divisibility is carried along by (W1) to
(W5). The division lemma (S) enters only to read the data: it lets D1 be
stated as "`|Psi| <= C |p|^6` on the complex disc" and be turned into
`Psi in Hol_6`. The entry of `p = 0` in the disc is what makes the
`p`-parameter harmless: there is no `1/p` anywhere, and no derivative in
`p`. The old route needed `dG_s / dp = O(p^(s-1))` from Cauchy on a disc of
radius `p/2` round a real `p`. That is not needed (but see section 6).

## 4. The final statement

**Theorem (the n steps).** Fix `n >= 7` and `m`. Assume D1 to D4. There
are `p*_n > 0`, `0 < sigma_n < sigma`, and `Phi = Phi_(n-1) o ... o Phi_6`
(holomorphic in `(z, p)`, real, equivariant, canonical for each `{,}_p`,
with the displacements of Step 2 at each step, so `O(|p|^6)` inner and
`O(|p|^7)` scaled outer) such that on `T_(sigma_n) x P_n`

    E o Phi = H0 + rho B - Psibar + p^12 D + R,   Psibar = p^6 psibar,

with `psibar`, `D`, `R~ = R / p^n` holomorphic and bounded in `(z, p)`,
all invariant, real, `A psibar = psibar`, `A D = D`.
Here `D = M_n / p^12` and `R = Z_n`. If `n <= 12` read `p^12 D` as part of
`R`.

Proof. Run (I_6) to (I_n) by the one-step theorem, with `n - 6` shrinkings
of the disc (section 2 (a)). Put `D = M~_n` (that is, `M_n = p^12 D`) and
`R = Z_n in Hol_n`. QED.

## 5. N1: the truncated Hamiltonian is smooth in p through 0

**Corollary N1.** In the setting of section 4 put
`f = -Psibar + p^12 D`. On `T_(sigma_n) x P_n`, `f` is holomorphic and
bounded, so it has a convergent Taylor series in `p`,

    f(z, p) = sum_(w >= 6) p^w f_w(z),

with `f_w` holomorphic in `z`, **independent of `p`**, `|f_w| <= sup|f| /
p*_n^w`, and `f_w = 0` for `w < 6` (since `f in Hol_6`). Each `f_w` is
invariant, real on the real tube, and g-invariant (`A f_w = f_w`, since
`A` is a bounded linear operator free of `p`, so it commutes with taking
Taylor coefficients). Put `e_w = -f_w`. Then

    H0 + rho B - Psibar + M_n
      = -1/(2 I^2) + rho B - sum_(w=6)^(n-1) p^w e_w(zeta) + R_T,

where `R_T = f - sum_(w<n) p^w f_w` is in `Hol_n` with
`|R~_T| <= (n+1) sup|f| / p*_n^n`. Hence

    E o Phi = -1/(2 I^2) + rho B - sum_(w=6)^(n-1) p^w e_w(zeta) + R',
    R' = R + R_T in Hol_n.

Proof. The Taylor series converges on the disc (one variable, for each
`z`). The coefficient bound is Cauchy on `|p| = r < p*`. Each partial sum
is bounded by `sum_(w<n) sup|f| (|p|/p*)^w <= n sup|f|`, so `f - T_(n-1) f`
is bounded by `(n+1) sup|f|`. Its Taylor series starts at order `n`, so (S b)
gives the stated bound. Invariance and reality of the coefficients: `f`
is real for real `(z, p)`, so its `p`-derivatives at 0 are real. Rotation
invariance holds for each fixed `p`, hence for the coefficients. QED.

Remarks on the wording of N1 in my task.

* In the form `-sum p^w E_w(zeta; p)` with `E_w` still allowed to depend
  on `p`, the statement is true but empty: take `E_6 = psibar`, `E_12 =
  -D`, the others 0. The content is the form above, where the `e_w` do
  not depend on `p`, and the leftover goes into `R'`. Both are shown.
* `rho B = p^2 rho J'` is kept as it is. It is analytic in `p` and has
  its own weight 2. Nothing is expanded.
* The terms `e_w` for `w = 6` to `11` are those of `Psibar` only.
  `D` first enters at `w = 12`. If `Psi` is even in `p`, as the
  multipole series suggests, only even `w` occur. That is not claimed:
  it is not in D1.

**Smoothness in p through 0 (the part of N1 and N2 that is analysis).**
`psibar`, `D`, `R~`, and `R~_T` are bounded and holomorphic on
`T_(sigma_n) x P_n`. By T1, in all variables at once, every mixed
derivative of order `<= m` is bounded on the smaller set
`T_(sigma_n - d) x {|p| < p*_n / 2}` by `m! c^m d^-m sup`. So these are
`C^m` (indeed real analytic) in `(zeta, p)` for real `p` in
`(-p*_n/2, p*_n/2)`, through `p = 0`, with bounds depending on `n, m`.
For `R = p^n R~`: `partial_zeta^alpha R = p^n partial_zeta^alpha R~`, so each
`zeta`-derivative of order `<= m` of `R` is `O(|p|^n)`, uniformly. This is
the `C^m` claim of the h21 leaf in a form that also holds in the
`p`-direction. (The physical range is `p > 0`; the extension to `p <= 0`
is a device of the proof only. The `zeta` derivative bounds of N2 follow
the same way, with the usual finite loss of width.)

## 6. J6 of the h21 leaf, as a corollary

J6 asked for `d G_s / dp = O(|p|^(s-1))` so the rotation correction from
`p = p(L)` is `O(p^(s+1))` (using `d p / d|L| = -p/|L| = O(p^2)`, which is
J1 of that leaf, not re-derived). With `G_s = p^s G~_s` and `G~_s`
holomorphic and bounded on the full disc, T1 in `p` on `|p| <= p*_n / 2`
gives `|d G~_s / dp| <= 2 sup|G~_s| / p*_n`, so

    |d G_s / dp| <= s |p|^(s-1) sup|G~_s| + |p|^s 2 sup|G~_s| / p*_n
                 <= (s + 1) |p|^(s-1) sup|G~_s|     for |p| <= p*_n / 2,

since `|p|^s 2 / p*_n <= |p|^(s-1)` there. So `d G_s / dp = O(|p|^(s-1))`
with no disc of radius `p/2` round a moving real point. Derivatives of all
orders in `p` are similar. **Whether** the correction is needed at all, and
how the maps for different `p` glue into one map of phase space that
conserves `L`, is the job of `r2-g1-h21-fixed-parameter-reduction`, which I
did not see. Here only the bound on `d G_s / dp` is supplied.

## 7. Hand joins left, stated exactly

* D1 to D4 (section 0), taken from other leaves that were not in the
  tree when I read it.
* T1 to T3 and the Taylor formula with an integral remainder along a
  flow: textbook, not looked up. The Cauchy estimates of Step 2 and
  Step 3 are written in outline with named constants `c0, c(delta, n)`;
  no constant is tracked beyond that the number of steps is `n - 6`, so
  constants depend on `n` and `m` only, as in the h21 leaf.
* That the circle action of D4 maps `T_sigma` into itself for real `t`
  and that `omega^-1` is bounded on `T_sigma` near `e = 0`: J3 of the
  h21 leaf, read there from note 52, not re-checked here.
* That the real system has the form `E = H0 + rho B - Psi` with `Psi`
  as in D1: J1 and J2 of the h21 leaf.

## 8. What the program checks

The program has no analysis. It runs the scheme of Step 1 to Step 4 on a
toy, in exact Gaussian rationals, where a function is a polynomial in `p`
(so "weight" is a power of `p` and holomorphy through `p = 0` is
automatic). Differences from the toy of the h21 leaf:

* the outer bracket carries one extra power of `p` (the factor `p/rho`
  with `rho = 1`), the outer term is `p^2 (eta^2/2 + y^2)`, the
  interaction has weights 6, 7, 9;
* the generator is the primitive of the **whole** oscillatory part, as in
  the lemma, not weight by weight.

Checked, at every step `s = 6 .. 17` (log printed in the session; Z
weight runs 6, 9, 12, 15, then empty up to weight 18):

* oscillatory part before step `s` has no term of weight `< s`;
* the generator has weight `>= s` and zero mean;
* the mean of `{rho B, G_s}` is zero;
* oscillatory part after step `s` has no term below `s + 3` (so `Z_(s+1)`
  has weight `s + 3`, as proved, not just `s + 1`);
* the mean part has terms only at weights 0, 2, 6, 7, 9 and from 12 up;
* the five exponent inequalities of Step 3 for all `s` in 6 to 300, and
  the first fails at `s = 5`.

`uv run chemlean` on the file reports seven theorems, one resting on
three named `sorry`. `--sorries` lists exactly:

1. Cauchy estimates with the shrinking disc, and the pointwise bound of
   each Lie remainder on the complex disc (Step 2, Step 3);
2. the Schwarz division as a theorem of analysis (lemma S);
3. D1 to D4.

The toy checks the formal power series in `p` only. That is the algebra
of the claim; the toy cannot see the disc.

## 9. Summary

* **Statement:** true with two changes. The disc `P` shrinks at each of
  the `n - 6` steps (section 2 (a)); the invariant's `Z_(s+1)` has weight
  `s + 3`, better than `s + 1`.
* **N1:** proved (section 5), in the p-independent form
  `-1/(2I^2) + rho B - sum_(w=6)^(n-1) p^w e_w(zeta) + R'`, with `e_w`
  holomorphic, real, invariant, g-invariant, and independent of `p`.
* **J6:** reduced to the same data; `dG_s/dp = O(p^(s-1))` follows from
  Cauchy in `p` on the half disc (section 6).
* **What carries the weight:** D1. If `Psi` is only known smooth in real
  `p`, nothing here applies. The proof of D1 is a convergent multipole
  series for complex small `p` (the ratio `|q|/|Y|` is `p^2 |q|/|Y'|` and
  `Y'` stays off the cone `Y' . Y' = 0`). That is for the data lemma.
* **Sorries (named in the program):** Cauchy estimates and the shrinking
  disc, the division lemma as analysis, the data D1 to D4. The `sorry` for
  the rotation `{G, L} = 0` of the h21 leaf is not part of this leaf: it
  belongs to the fixed-parameter reduction.
