# Lemma r2-g6-r-circular-sorryC-equal-mass-all-orders

Status: **reduced**. The sharp constant is **proved** (exact). Sorry C is reduced to one
named standard step (finite-order averaging with remainder, `N1`) plus a composition step
(`N2`). No time reversal or extra reflection is needed. The symmetry `q -> -q` alone does not
give the result; a uniqueness argument at `t = infinity` does (section 3).

Program: `r2-g6-r-circular-sorryC-equal-mass-all-orders.chem.py`
(`uv run chemlean FILE` prints "not finished" with 2 sorries; `--sorries` lists `N1`, `N2`).

## Reading and joins

**Read.** `r6-forced-eccentricity.md` in full (sections 3, 4.3, 6.1 are the ones used) and
its `.chem.py` header and sorry C. `LEAF_B.md` and `leaves/README.md` (index only).

**Not read.** No outside paper. Standard averaging theory (Arnold, Neishtadt, Sanders-Verhulst)
is named as the kind of result `N1` is; it was not opened and nothing is cited from it.

**Joins by reading (no program checks them).**

1. J1. Everything r6 joins by reading (J1-J3 there): the tidal force, formula (1.1) for `E'`,
   the Fourier series (3.1). Taken as given.
2. J2. The reformulation of the planar problem in regular variables `(E, a, lambda)` plus the
   outer pair `(R, theta, ...)`. `E` is the eccentricity vector, regular at `E = 0`. Taken
   as standard; not rewritten here.
3. J3. The symmetry action: `q -> -q` is `lambda -> lambda + pi`, `E -> -E`, with `a`, `Y`,
   `Y'` unchanged. Hand check below (section 2).
4. J4. Sorries `N1`, `N2` (section 5).
5. J5. The float scan of r6 for the minimum is now replaced by an exact computation (section 1).
   The float run itself is evidence only and nothing rests on it.

## 0. The statement, and what is true

Setting: planar, `m1 = m2`, inner orbit tends to a circle: `E(t) -> 0`, `a(t) -> a_inf`,
outer orbit tends to the parabolic escape, `R ~ t^(2/3)`, `Omega = theta' = O(R^(-3/2))`.
Write `t` for time. Expansion parameter: `1/(n t) ~ R^(-3/2)` (one integration by parts
against the fast phase gains this factor). The tidal rate itself is `R^-3 ~ t^-2`.

**Claim (conditional on N1, N2).** For every `M`,

    E(t) = E_osc(t) + O(R^-M),   E_osc = mu3 (a/R)^3 g(phi - theta) (1 + O(R^(-3/2))),

with `g` as in section 1. So `e(R) = mu3 (a/R)^3 |g| (1 + O(R^(-3/2))) + O(R^-M)`: the mean
vector is zero beyond every finite order, and `e(R) = O(R^-3)` with the quadrupole
oscillation as dominant term.

**What the claim does not say.** It does not say the mean is exactly zero. A remainder
beyond all orders (exponentially small in `t`, say) is not excluded and not claimed. Also the
statement is for orbits that have `E_inf = 0`. That is the hypothesis, not a result.

## 1. The exact minimum (proved)

`g(u) = -(1/2) e^(iu) + (9/4) e^(-iu) + (1/4) e^(3iu)`, `u = phi - theta`
(the modulus in (3.3) of r6; the common factor `e^(i theta)` drops out).

With `z = e^(iu)`: `|g| = |z^4 - 2 z^2 + 9| / 4` (multiply by `|z| = 1`). Put `w = z^2 = c + i s`,
`c = cos 2u`, `s = sin 2u`. Then `z^4 - 2z^2 + 9 = (w - 1)^2 + 8`, and a direct expansion
(program, theorem 1, in `x, y` with `x^2 + y^2 = 1`) gives

    |g|^2 = (9 c^2 - 10 c + 17)/4 = (9/4)(c - 5/9)^2 + 32/9.      (1.1)

So on `c in [-1, 1]`:

- **minimum** `|g|^2 = 32/9`, at `c = 5/9` (inside the interval), hence `min |g| = 4 sqrt2 / 3 ~ 1.8856`.
  This confirms the float scan of r6. The constant `4 sqrt2/3` is the exact lower constant.
- **maximum** `|g|^2 = 9`, at `c = -1`, since `36 - (9c^2 - 10c + 17) = (1 + c)(19 - 9c) >= 0`.
  So `max |g| = 3`, as r6 had.

Program theorems 2 to 4 check these. The old `3/2` satisfies `(3/2)^2 = 9/4 < 32/9`: valid, not sharp.

Reading of the minimiser: `cos 2(phi - theta) = 5/9`. The new range is `[4 sqrt2/3, 3]`.

## 2. The symmetry and what it does and does not give

At `m1 = m2`, `d = 0`: `f(q, Y) = G m3 [F(Y - q/2) - F(Y + q/2)]` is odd in `q`. So
`(q, Y) -> (-q, Y)` maps solutions of the full planar three-body problem to solutions
(the force on the pair is odd; the force on `Y` from the pair is even in `q`, because it
depends on `q` through `F(Y +- q/2)` summed with equal weights). Under it `E -> -E`
(`v x h` is odd in `v`, `q/r` is odd), `a`, `R`, `theta` are fixed, `lambda -> lambda + pi`.

**Why this is not enough.** The map sends an orbit `O` to another orbit `O'` with `E' = -E`.
It is not a symmetry of `O` itself. "Mean `E` of `O` is zero" would follow if `O = O'` up to
the time shift, which is false in general. In the circular limit it is false for every orbit
with a nonzero oscillation, since `phi` differs by `pi`. So the symmetry does not say what
the mean is. It says something about the equations, which is the next item.

**Equivariance of the averaged equations.** Let the near-identity changes of variable be built
by the usual recursion (solve the homological equation on the non-zero harmonics in `lambda`).
The averaging operator (mean over `lambda in [0, 2 pi)`) commutes with the shift
`lambda -> lambda + pi`, so every change of variable and every normal-form term is
equivariant. Write a term of the E-equation as `z^k E^alpha conj(E)^beta` (hand, `z = e^(i lambda)`).
Equivariance for the `E` component needs sign `(-1)^(k + alpha + beta) = -1`. The averaged
normal form has `k = 0`. At `E = 0` (`alpha = beta = 0`) the sign is `+1`: forbidden. Hence

    normal form:   E~' = F_N(E~, slow),   F_N(0, slow) = 0,   F_N odd in E~,         (2.1)

at every order. This is the formal "all orders" statement of r6 6.1 (hand, parity counting).
The same parity argument shows `d = 0` kills the octupole constant source and every
even-degree one; r6 4.3 had the odd degrees.

## 3. The closing argument: backward Gronwall (no reflection needed)

(2.1) says `E~ = 0` is a formal invariant set. A given orbit need not lie on it. What puts it
there is the boundary condition at infinity.

Let `u = E~` along the orbit, `t >= T0`. By N1,

    u' = F_N(u, slow) + r_N,   |F_N(u)| <= L(t) |u|,  L <= C t^-2,  |r_N| <= C_N t^-(2+N),

`L` from `|dF_N/dE~| <= C R^-3` (every term carries the tidal factor, at least `R^-3`; the cubic
and higher terms in `u` are bounded by the linear one when `u` is small). The hypothesis
`E_inf = 0` gives `u(t) -> 0` (the change of variable differs from the identity by terms that
tend to zero; part of N2). Then for `t >= T0`,

    |u(t)| = |int_t^inf u' ds| <= int_t^inf L |u| ds + int_t^inf |r_N| ds.

Let `M(t) = sup_{s >= t} |u(s)|` (finite, since `u -> 0`). Then

    M(t) <= (C / t) M(t) + (C_N / (1 + N)) t^-(1+N).

For `t` with `C/t <= 1/2` the closure step (program theorem 5: `M <= theta M + b`,
`theta <= 1/2` gives `M <= 2b`) yields

    |E~(t)| <= M(t) <= 2 C_N t^-(1+N) / (1 + N).                                   (3.1)

This holds for every `N`. So the mean vector is `O(t^-M)` for all `M`, i.e. `O(R^-M)` for
all `M` (`R ~ t^(2/3)`). This is the "all orders" content of sorry C.

The mechanism is: the linear flow `u' = A u` with integrable `A` cannot have a solution that tends
to zero without being zero, apart from the small forcing `r_N`. So any orbit with `E_inf = 0`
shadows the formal invariant set. No time reversal and no second reflection are used. The
role of `q -> -q` is only to remove the constant term in (2.1).

**Compare the unequal-mass case.** With `d != 0` the constant term `-(15 i/16) w` does not
vanish at `E = 0`, so (2.1) fails and the same argument gives `E~ = O(R^(-5/2))` (the tail
integral of the forcing), as r6 section 5, not smaller. The argument above is therefore
the exact place where `d = 0` is used. This is a check that it does not prove too much.

## 4. The dominant term

N1 also gives the first-order change of variable. Its oscillating part at `E~ = 0` is the
antiderivative of (3.1) of r6, namely (3.3), with relative corrections
`O(Omega/n + Rdot/(R n)) = O(R^(-3/2))`. Terms of order `R^-4` and below: the octupole has
`d = 0`; degree 3 is of size `R^-5`; second-order quadrupole is `R^-6`. Hence

    e(R) = |E| = mu3 (a/R)^3 |g(phi - theta)| (1 + O(R^(-3/2))),   4 sqrt2/3 <= |g| <= 3,

and with (1.1), the **dominant** order is `R^-3` and it is sharp: `e(R) >= (4 sqrt2/3) mu3 (a/R)^3 (1 - O(R^(-3/2)))`
at every `R`. (The lower bound needs that `g` never vanishes, which is `|g| >= 4 sqrt2/3 > 0`.)
Note `phi` is the inner phase and is not constant, so `e(R)` oscillates between the two constants.

## 5. What is shown and what is not

**Shown exactly (program):** the identity (1.1); the minimum `32/9` and maximum `9` of `|g|^2`;
that `3/2` is not sharp; the closure step `M <= 2 b`.

**Shown by hand here:** the symmetry action (section 2), equivariance of the normal form and the
parity count, the backward argument (3.1), the comparison with `d != 0`.

**Sorries (named):**

- **N1.** For every `N`, an equivariant change of variables (near identity, on `(E, lambda, a)`
  and the outer variables) and a normal form as in (2.1), with `|dF_N/dE~| <= C R^-3` and the
  remainder `|r_N| <= C_N t^-(2+N)` along the circular-limit orbit. This is non-resonant
  averaging of an analytic system whose phase frequencies `n`, `n - 2 Omega`, `3n - 2 Omega`
  stay `>= n/2` away from zero, and whose slow data `R, theta, a` have `k`-th derivatives
  `O(t^-k)` relative (they are asymptotic series in `t^(-1/3)`; this is sorry B of
  `r2-g6-r-circular-sorryB-parabolic-outer-orbit.md`). It is the all-order form of sorry A of
  r6. The outer back-reaction enters through even-in-`q` terms, so it keeps the equivariance.
- **N2.** The composition: `u -> 0` from `E_inf = 0`, and `E = E~ + (oscillating part)` with the
  first-order part equal to (3.3) up to relative `O(R^(-3/2))`.

Neither is a new idea; both are bookkeeping of standard type, but no line of N1 is written
here and **the claim is not proved until it is**. If N1 fails at some order (for instance
because of a resonance when `Omega` is not small), the section 3 argument stops at that order
and the result is only `E~ = O(t^-(1+N0))` for that `N0`.

## 6. Corrected statements for r6

1. Sorry C of r6 is **reduced** to A at all orders, as N1 and N2 above. The r6 sentence
   "the formal symmetry argument is shown above, but control of the remainder is not" is right,
   but the symmetry only gives (2.1). The remainder control comes from section 3, and the
   hypothesis `E_inf = 0` is essential.
2. The lower constant in r6 6.1 and section 3 becomes `4 sqrt2/3` (exact), the upper stays `3`.
3. The r6 phrase "`q -> -q` ... then the mean of `E` stays 0" should read: the averaged
   equations have `E = 0` as an invariant set; an orbit with `E_inf = 0` stays within
   `O(R^-M)` of it for every `M`.
4. Spatial case: not covered here (the plane moves by `O(R^(-3/2))`, r6 section 6).
