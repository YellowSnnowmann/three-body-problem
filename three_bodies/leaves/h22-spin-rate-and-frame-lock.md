# H22. The spin rate and the orientation lock

Leaf of H22 in [LEAF_B.md](../../LEAF_B.md). Kind: computation.
Program: [h22-spin-rate-and-frame-lock.totum.py](h22-spin-rate-and-frame-lock.totum.py).

**Status: proved-conditional.** Every algebraic and kinematic step is
shown, and the polynomial identities are checked by totum. The size
estimates (which terms are relatively O(p^2) or smaller) are hand
arguments, listed as J1 to J6 below. Two corrections to the text of
note 183 come out of the proof (section 8). Since 2026-12-17 J2 is
checked by program, with explicit constants (section 9).

## Joins by reading and sources

Nothing below is checked by a program except what section 9 names.

* J1. The normal form (1) of note 183 section 1 (H21): coordinates in
  which the inner mean longitude is gone, `I` is fixed, `L = s + rho h`
  is exactly conserved, and the outer force is the gradient of the
  inner mean of Psi divided by rho, up to a term of relative size p^6.
  Taken as given from note 183. Read, not rederived. Since 2026-12-18
  it is not a sorry of its own: `j1_the_normal_form_of_note_183_is_h21`
  calls the four theorems of the two H21 leaves, which state it (the
  order counts, the kept spin, N1 and N2) and rest on their named
  sorries. Read: below weight 12 the truncated form is
  `-1/(2 I^2) + rho B - <Psi>`; it has no lambda, so `I` is its first
  integral; and the outer equations of `eps + rho B - Psi` (note 95)
  for the pair `(Y, rho V)` give the force `grad <Psi>/rho`.
* J2. The relative O(p^2) scale errors: `a^2 = I^4 = 1 + O(p^2)`,
  `p H / sqrt(K) = 1 + O(p^2)` and `p^2 Q = 1 + O(p^2)`. The middle one
  uses `c = O(p)` (section 5). Checked since 2026-12-17: with
  `|I - 1| <= ci p^2`, `|c| <= cc p` and `|s| <= I <= 3/2 = m`, the
  identity of section 5 gives `|pH/sqrt K - 1| <= eta` with
  `eta = (2 cc m/(rho sqrt K) + m^2/(rho^2 K)) p^2`, and then
  `|a^2 - 1| <= 9 ci p^2`, `|(pH/sqrt K)^4 - 1| <= 9 eta`,
  `|1/(p^2 Q) - 1| <= 10 eta`, for p with `ci p^2 <= 1/2`, `eta <= 1/2`.
  Read: the names, the band's `I = 1 + O(p^2)` (note 183; shown in
  leaves h12 and h16), and `c = O(p)`, which is J5.
* J3. The inner mean of the quadrupole is the circular value up to
  relative O(|b|^2) = O(p^4). The octupole mean vanishes on a circle and
  is O(|b| p^2) = O(p^4) relative otherwise. The hexadecapole is O(p^4)
  relative. Read from notes 100 section 5, 101 and 105.
* J4. Freezing `X, Y1, c, Q` over one circuit costs O(p^6) in the circuit
  increment of phi (section 7).
* J6. Uniformity in `A`. Every `O(.)` above has a constant that depends on
  a compact range `eps <= |A| <= 1 - eps`, as in the band of note 183
  (`0 < |A| < 1`). `phi = arg(X + i Y1)` divides by `|A|^2`, so an
  `O(p^6)` error in `A'` gives `O(p^6/|A|)` in `phi'`. Near `A = 0` or
  `|A| = 1` (`W` near 0, so `R` large) the constants blow up. Read
  "for all `|A| < 1`" below as "for each such compact range". The exact
  circle means do hold for every `X, Y1`.
* J5. `v` bounded, that is `c = sigma p + O(p^2)`. This is a hypothesis
  of the band in note 183 section 2, not a result of this lemma.

Sources, all in this repo and **read** (not only quoted): note 183
sections 1 to 3, note 100 section 5 (the apsidal rate and the
circular quadrupole force), note 104 section 4 (the mean of the angular
integrand), note 95 section 1 (notation and `Psi`). No outside source
is used. The circular quadrupole potential is re-derived in section 2
from the first multipole of `Psi`; that is a short check, not a
new source.

## 1. Notation and two exact identities

Units and symbols are those of note 183: `K = 1 + gamma`,
`nu = alpha beta`, `rho = gamma/(K nu)`, `a0 = 3 gamma/(4 sqrt K)`,
`sigma = nu sqrt K/(2 gamma)`, `H = |h|`, `Q = H^2/K`, `m = h/H`,
`k = s/|s|`, `c = k.m`, `l = sqrt(1-c^2)`, `f = (k - c m)/l`,
`g = m x f`. So `(f, g, m)` is a right-handed frame, `k = c m + l f`,
and `N`, the outer eccentricity vector `A` and the outer velocity `V`
all lie in the plane of `f, g` (because `Y x V = h` is along `m`).
Write `N = x f + y g`, `A = X f + Y1 g`, `W = 1 + X x + Y1 y`.
Let `' ` be `d/dchi`, where `dchi = (H/R^2) dt`.

**(E1) `R = Q/W` exactly.** From `A = V x h/K - N`, dot with `N`:
`N.(V x h) = h.(N x V) = R h.(N x N') = H^2/R`, so `K(1 + A.N) = H^2/R`.

**(E2) `V = (K/H) m x (A + N)` exactly.** From `V x h = K(A + N)`
and `V.h = 0`: `h x (V x h) = H^2 V`.

**(E3) `dtheta/dchi = 1 - Omega` exactly,** with `Omega = g.f'`.
Here `theta` is the angle of `N` in the frame, `N = cos(theta) f +
sin(theta) g`. Let `n = m x N = -sin(theta) f + cos(theta) g`. Then
`n.N' = theta' + cos(theta) (n.f') + sin(theta)(n.g')`. Since
`f.f' = 0` we get `n.f' = cos(theta) g.f' = cos(theta) Omega`, and
`g.f = 0` gives `f.g' = -Omega`, so `n.g' = sin(theta) Omega`. Hence
`n.N' = theta' + Omega`. On the other side `h = R^2 N x N'`, so
`n.N' = m.(N x N') = H/R^2`, which is `1` in `chi`. So
`theta' = 1 - Omega` with no remainder. Note 183 says "up to errors from
the final two terms of (1)". Those errors do not arise: the identity is
kinematic in the coordinates of (1).

## 2. The force and the torque (J1, J3)

The first multipole of `Psi = lambda [alpha/|Y+beta q| + beta/|Y-alpha q|
- 1/R]` is, with `lambda nu = gamma`,
`gamma r^2 (3 (N.qhat)^2 - 1)/(2 R^3)`
(the coefficient is `alpha beta^2 + beta alpha^2 = nu`). On a circle
of radius `a` in the plane normal to `k`, `<(N.qhat)^2> = (1 - (k.N)^2)/2`,
so the mean is

    Psi_bar = gamma a^2 (1 - 3 (k.N)^2)/(4 R^3).

Its gradient in `Y`, divided by `rho` (since `gamma/rho = K nu`), is

    F_o = (K nu a^2 / (4 R^4)) [ (15 (k.N)^2 - 3) N - 6 (k.N) k ],

which is the field quoted in note 100 section 5 (with `a = 1`).
The outer equation is `V' = -K Y/R^3 + F_o` (J1). The central part
has no torque, so `dh/dt = Y x F_o`. Only the term in `k` survives:

    dh/dt = (3 K nu a^2 (k.N) / (2 R^3)) k x N.

Conservation of `L = s + rho h` gives `ds/dt = -rho dh/dt`, and
`rho K nu = gamma`, so

    ds/dt = -(3 gamma a^2/(2 R^3)) (k.N) k x N.                      (S)

## 3. The spin rate in chi

Use `dt = (R^2/H) dchi` and `1/R = K W/H^2` (E1):

    ds/dchi = -(3 gamma a^2 K W/(2 H^3)) (k.N) k x N.

Now `H = sqrt(K)/p` times `1 + O(p^2)` (J2, section 5), so
`K/H^3 = p^3/sqrt K` times `1 + O(p^2)`. And `3 gamma/(2 sqrt K) =
2 a0`. Therefore

    ds/dchi = -2 a0 p^3 W (k.N) k x N (1 + O(p^2)),

which is the first claim, with absolute error `O(p^5)` because
`W` is bounded (`|A| < 1`) and `|k.N| <= 1`. The error terms in J3
(eccentricity, higher multipoles) and the remainder in (1) are of
relative size `p^4` or smaller and sit inside this `O(p^5)`.
The scalar `2 a0 = 3 gamma/(2 sqrt K)` is checked in the program.

## 4. Components, `dm/dchi`, and `Omega`

With `k = c m + l f` and `N = x f + y g`, in the right-handed frame
`(f, g, m)`:

    k.N = l x,      k x N = (-c y) f + (c x) g + (l y) m.

(checked in the program). So the part of `s'` perpendicular to `m` is
`-2 a0 p^3 W l x c (-y f + x g)(1 + O(p^2))`, of size `O(c p^3)`.

**`dm/dchi`.** `h' = -s'/rho`, and `m' = (h' - (m.h') m)/H`. The
perpendicular part of `h'` is `O(c p^3)/rho`, and `1/H = O(p)`, so
`m' = O(c p^4) = O(p^5)`, using `c = O(p)`.

**`Omega`.** Since `f.g = f.m = 0`, `g.f' = (g.k' - c g.m')/l` (differentiate
`f = (k - c m)/l`, use `g.f = 0` and `g.m = 0`). Also
`k' = (s' - k (k.s'))/|s|`, so `g.k' = g.s'/|s|` and by section 4,

    g.s' = -2 a0 p^3 W (l x)(c x)(1 + O(p^2)) = -2 a0 p^3 c l W x^2 (1 + O(p^2)).

The factor `l` cancels against the `1/l`, and `|s| = 1 + O(p^2)`. The
term `c g.m'/l = O(p^6)`. So

    Omega = -2 a0 p^3 c W x^2 (1 + O(p^2)) + O(p^6) = -2 a0 p^3 c W x^2 + O(p^6),

because `c = O(p)` makes the relative `p^2` error an `O(p^6)` term.
With `c = sigma p + O(p^2)` and `2 a0 sigma = 3 nu/4` (checked in the program),

    Omega = nu p^4 O0 + O(p^5),     O0 = -3 W x^2/4,

which is the second claim. Likewise `dtheta/dchi = 1 - Omega` is (E3).
The sharper form that section 7 uses is

    Omega = -2 a0 p^3 c W x^2 + O(p^6).                              (Om)

## 5. The facts `c = sigma p + p^2 v + O(p^3)` and `H = sqrt K/p + O(p)`

Let `|s|^2 = I^2 (1 - |b|^2)` with `b = O(p^2)` and `I = 1 + O(p^2)`
(note 183 section 2). From `L = s + rho h`:
`|L|^2 = |s|^2 + 2 rho H c |s| + rho^2 H^2`. With the definition
`C = (|L|^2 - 1 - rho^2 H^2)/(2 rho H)`:

    C = c |s| + (|s|^2 - 1)/(2 rho H) = c + O(p^3),

because `|s| = 1 + O(p^2)` and `1/H = O(p)`. With `v = (C - sigma p)/p^2`
this is `c = sigma p + p^2 v + O(p^3)`. It is an identity once `v` is
bounded (J5). It also gives the size of `H`: `|L| = rho H + c|s| + O(p)`,
so `H = |L|/rho - c|s|/rho + O(p) = sqrt K/p + O(p)`,
and `p H/sqrt K = 1 + O(p^2)`. This is the use of `c = O(p)` in J2.
Note the honest order of things: `c = O(p)` is not a result here. It is
what the band assumes. The lemma only turns the assumption into the
rates; note 184 section 2 must keep the assumption itself.

## 6. The rate of the outer eccentricity vector in the frame

`A' = [F_o x h + V x (Y x F_o)]/K` in physical time, from
`V' = -K N/R^2 + F_o`. Split `F_o` along `(f, g)` and `m`. The part along
`m` is `-6 (K nu a^2/(4R^4)) l x c m`. It gives `F x h = 0` (both along `m`)
and `V x (Y x F)` along `m` (`V` and `Y x F` are in the plane
or along `m`). So the vertical part of `F_o` changes `A` only in the
direction `m`, and not at all in the plane of `f, g`. The in-plane part is

    (K nu a^2/(4R^4)) [ (15 l^2 x^2 - 3) N - 6 l^2 x f ],

and it depends on `k` only through `l^2 = 1 - c^2`.

With (E1), (E2) and `dt = (R^2/H) dchi`, the in-plane components are
`nu a^2/Q^2` times `(F_I, G_I)` when `l = 1`, where (checked in the
program, as a polynomial identity valid for all `x, y, X, Y1`)

    F_I = (W^2 T2 + 6 W x y (X + x))/4,
    G_I = (-W^2 T1 + 6 W x y (Y1 + y))/4,
    T1 = (15 x^2 - 9) x,     T2 = (15 x^2 - 3) y.

The dependence on `l^2` is linear (also checked), so for general `c`

    (A'.f, A'.g) = (nu a^2/Q^2) [ (F_I, G_I) + (l^2 - 1) (E_f, E_g) ],

with `(E_f, E_g)` a fixed bounded polynomial vector and `l^2 - 1 = -c^2 =
O(p^2)`. Since `a^2/Q^2 = p^4 (1 + O(p^2))`, this is

    (A'.f, A'.g) = nu p^4 (F_I, G_I) + O(p^6).

Here `A'` is the inertial derivative. The components of `A = X f + Y1 g`
in the moving frame are, because `A` is perpendicular to `m`,

    X' = A'.f + Omega Y1,     Y1' = A'.g - Omega X.

The `m`-components of `f'` and `g'` do not enter, since `A.m = 0`.
Therefore the angle `phi = arg(X + i Y1)` obeys

    phi' = (X (A'.g) - Y1 (A'.f))/|A|^2 - Omega.

## 7. The circuit increment of phi

Over one revolution `theta` runs through `2 pi`, and `chi` through
`2 pi (1 + O(p^4))`, by (E3). Integrate `phi'` with `X, Y1, c, Q` frozen
at the section. We need the two means over `theta`:

* **mean(W x^2) = 1/2** for all `X, Y1` (odd moments vanish; `<x^2> = 1/2`).
* **mean(F_I) = (3/8) Y1,  mean(G_I) = -(3/8) X** for all `X, Y1`.
  Equivalently `mean(F_I + O0 Y1) = mean(G_I - O0 X) = 0`.

Both are exact polynomial circle means, checked in the program for
unknown `X, Y1`. They say: the inertial rotation of `A` by `F_I, G_I`
is a rotation of `A` at mean angular rate `-(3/8) nu p^4` per unit `chi`,
for **every** `A` with the same coefficient. So, from section 6,

    mean of  (X(A'.g) - Y1(A'.f))/|A|^2  =  -(3 nu/8) p^4 (1 + O(p^2)),

and from (Om) and `mean(W x^2) = 1/2`,

    mean of  Omega  =  -a0 p^3 c + O(p^6).

Subtract, using `3 nu/8 = a0 sigma`:

    mean of phi'  =  a0 p^3 (c - sigma p) + O(p^6)  =  a0 p^5 v + O(p^6),

because the relative `O(p^2)` errors multiply two terms of size `p^4`
(recall `c = O(p)`). Freezing (J4): within one circuit `X, Y1, Q` change
by `O(p^4)` relatively (their rates are `O(p^4)`), so the integrand
changes by `O(p^8)`; `c` changes by `O(p^3)` (since
`c' = k'.m + k.m'`, `k'.m = s'.m/|s| = O(p^3)`, `k.m' = O(p^5)`), so
`Omega` changes by `O(p^6)`. Hence

    Delta phi  =  2 pi a0 p^5 v + O(p^6)

over one circuit, and dividing by `Delta = 2 pi a0 p^3`,

    D0 phi = p^2 v + O(p^3).                                         (L)

## 8. What this says, and two corrections to note 183

The frame rotates at mean rate `-c` and the pericentre at `-sigma p` in
secular units `tau = a0 p^3 chi`, both up to `O(p^3)`. That is the lock.
By section 5, `c = sigma p + p^2 v + O(p^3)`. The third row of (2)
and `phi' = v` of (5) follow from (L). The fact `c = O(p)` of
note 184 section 2 is the hypothesis `v` bounded, not a consequence.

1. **Error size in note 183 section 3.** The text says
   `d(X, Y1)/dtheta = nu p^4 (F, G) + O(p^5)`. An `O(p^5)` error gives only
   `D0 (X, Y1) = O(p^2)`, which is the size of the signal `p^2 v`. For (L)
   one needs the stronger `O(p^6)` for the **in-plane** part, and it
   holds (section 6): the in-plane rate depends on `k` only through `l^2`,
   and `Omega` carries `p^6`. The `p^2 v` is then exactly the
   `(c - sigma p)` part of `Omega`. Where `F, G` use `O0`, they use
   `c` replaced by `sigma p`; the difference is the signal. The note's
   (F, G) are right at leading order; its error term `O(p^5)` should read
   `-2 a0 p^5 v W x^2 (Y1, -X) + O(p^6)`.
2. **No error term in `dtheta/dchi`.** (E3) is exact. The note's phrase
   about the last two terms of (1) is not needed.

The note's remark that the pericentre rotates at `-sigma p + O(p^3)` rests on
note 100 (4), which is stated there with an `o(p)` error. Sections 6
and 7 prove it with `O(p^3)` for all `|A| < 1` and `l = sqrt(1-c^2)`, given J1 to J4.
Note 100 itself needs only `|A| = 1` and its own error.

## 9. What is checked by program

`uv run totum h22-spin-rate-and-frame-lock.totum.py` checks:

* the in-plane rate `W^3 (F_I, G_I)` and zero vertical part, from
  `[F x h + V x (Y x F)]/K` with `V` from (E2) and `Y = N/W`;
* linearity in `l^2` of that rate, with no vertical part;
* `mean(W x^2) = 1/2`; `mean(F_I) = 3Y1/8`, `mean(G_I) = -3X/8`;
  `mean(F_I + O0 Y1) = mean(G_I - O0 X) = 0`, for unknown `X, Y1`;
* `2 a0 sigma = 3 nu/4`; `3 gamma/(2 sqrt K) = 2 a0`;
* `k.N`, and the three components of `k x N`, in the frame;
* since 2026-12-17, J2: `j2_the_scale_errors_are_relative_order_p_squared`
  (the spin identity in `ratio = pH/sqrt K`, `|ratio - 1| <= 2|e1| + e2`,
  the sizes of `e1`, `e2`, and the powers of a number near one).

`--sorries` lists three named sorries of this program, J3 to J5 above
(J3 and J5 are theorems of their own since 2026-12-18, with the same
texts), and the five sorries of the two H21 leaves that J1 calls (five
before 2026-12-17, when J2 was one; four before 2026-12-18, when J1 was
one).
These stand for the dynamical size estimates and the band hypothesis.
They are hand joins (J6 is a uniformity note and has no sorry). A float run
is not used. The program uses exact rationals (`Fraction`) for the circle
means.
