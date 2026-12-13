# h4-k9-uc-kepler-fall-corrected. The first plunge tracks Kepler, with the true energy at pericentre

Leaf `h4-k9-uc-kepler-fall-corrected` (serves k9-uc of [LEAF_B.md](../../LEAF_B.md);
kind new-math). Program: [h4-k9-uc-kepler-fall-corrected.chem.py](h4-k9-uc-kepler-fall-corrected.chem.py)
(33 theorems; `--sorries` lists none). It re-derives and corrects the first-pass leaf
[r3-k9-uc-uc-fall-tracks-kepler](r3-k9-uc-uc-fall-tracks-kepler.md), and keeps its constants.

**Status: proved-conditional, no sorry.** Three things are shown here, all by hand and with
every constant checked in chemlean:

* The corrected upper-bound statement (items 1 to 7 of sec 2): a complete hand proof. This is
  the predecessor's content, re-derived and made self-contained.
* The **falsity clause** (sec 8): for a planar coplanar launch with a circular inner orbit,
  the osculating outer energy B moves by at least `c0 nu P^-3` on the first plunge, so the
  literal claim "B, a and 1-e stay within relative `O(P^-2)`" is **false**. This was the
  predecessor's single `sorry` (LOW-B); it is proved here by the mean-work-plus-integration-
  -by-parts argument (sec 7 and 8). No sorry remains.
* **NOHIT discharged (sec 9).** Join H4 of the predecessor, that the inner pair does not
  collide on `[0,t1]`, was a hypothesis of items 1 to 7 and of (8.1). It is now **proved**
  for every launch whose inner eccentricity is bounded away from one (`1 - e_in(0) >= 1.1e-4`),
  which includes the circular launch of the falsity clause. So (8.1) has **no hypothesis**,
  and items 1 to 7 are unconditional on that launch family.

The only hypothesis left is NOHIT for an inner orbit that starts within `1.1e-4` of parabolic
(`e_in(0) > 1 - 1.1e-4`); whether the tide drives such a pair to collision is genuinely open
(sec 9). The point of the corrected statement is carried in sec 11: the kick must be evaluated
on the **true** energy at the pericentre, not on the osculating apocentre value. No float run
is used as proof. No second agent has checked the argument, so `strict_closed = false` (sec 10).

## Joins made by hand, and sources

Joins shown by hand (not by the program):

* **H1. Units, Jacobi coordinates, the outer equation, the energy law.** Re-derived in sec 1.
  The convention matches note 95 sec 1, which I did **not** read (it is quoted through
  [r2-g6b-low-spin-plunge-Uc](r2-g6b-low-spin-plunge-Uc.md) sec 1). Nothing rests on the note.
* **H2. The Taylor/calculus bounds** `|F| <= 12 K r^2/R^4` and `|Psi| <= 8 gamma r^2/R^3`.
  Proved in sec 1 from the second derivative of `f = y/|y|^3` and of `1/|y|`. Not read. In the
  regime the sharper `|F| <= 2 K r^2/R^4` holds (`r/R <= 20/P <= 1/1500`). The tidal term
  carries the factor `K`; the r3 leaf's convention `F = -K(...)` is correct (sec 1).
* **H3. The bootstrap (continuity) argument** closing (a), (b), (c) up to `t1`. Hand proof,
  sec 3 to 6. The program checks only the numbers.
* **H4. NOHIT on `[0,t1]`.** The solution exists and the inner pair does not collide. **Proved
  in sec 9** for every launch with `1 - e_in(0) >= 1.1*10^-4` (in particular the circular launch
  of the falsity clause), so it is no longer a hypothesis there. It stays a hypothesis only for
  an inner orbit within `1.1*10^-4` of parabolic. The program (Part 7) checks the constants.
* **H5. The exponentially small net kick** `exp(-c P^(3/2))` is quoted from
  [r3-k9-uc-uc-kick-formula-and-sign](r3-k9-uc-uc-kick-formula-and-sign.md) (reduced, not
  proved). Used only in sec 11, never in items 1 to 7, sec 8 or sec 9.
* **H6. The tidal multipole expansion and the averaging facts** of sec 7 (the radial and
  tangential quadrupole components, the vanishing of the tangential and odd-multipole phase
  averages, the integration-by-parts bound). Proved by hand in sec 7 and 8; the program checks
  only the arithmetic. Not read.

Sources. Read: [LEAF_B.md](../../LEAF_B.md) sections H, H6, H7; [H-README.md](H-README.md);
[H-ROUND3.md](H-ROUND3.md) section k9; the two r3-k9 leaves above;
[r3-k9-uc-uc-escape-open-set-and-refutation](r3-k9-uc-uc-escape-open-set-and-refutation.md)
(for the tidal bound (T) of sec 8); [r2-g6b-low-spin-plunge-Uc](r2-g6b-low-spin-plunge-Uc.md)
sec 0 to 3 and its program part 1. Quoted only, **not read**: note 95 sec 1; notes 183 to 187,
89, 100; Heggie 1975, Roy and Haddow 2003, Petrosky and Broucke, Neishtadt. Nothing here rests
on a quoted source. No outside paper was read.

## 0. What the literal statement gets wrong

The task's one-line statement has four claims. Their status:

* `Delta h <= 4.5e5 sqrt(K) P^(-3/2)` — proved (item 2, sec 4).
* `r_p = S T/(2K-T) (1+theta)`, `|theta| <= 3e6 P^(-2)` — proved (item 6, sec 6).
* `|A(t1)-A(0)| <= 2.2e6 K P^(-2)` — proved (item 3, sec 5).
* "the osculating outer elements `B`, `a`, `1-e` stay within relative `O(P^(-2))`" — **false**
  (sec 8): on the first plunge `|B(t1)-B0| >= (1/32) nu P^-3`, while `|B0| <= K P^-3`, so the
  relative change is at least `nu/(32K)`, a fixed positive constant. Completing the predecessor.

A second point is the force coefficient. The r3 leaf writes
`F = -K (sum m_i f(Y-x_i) - f(Y))`, and this is **correct**: in Jacobi coordinates the pair centre
accelerates by `gamma sum_i m_i f(Y-x_i)`, not merely the monopole `gamma f(Y)`, so the tidal term
carries the full factor `K` (sec 1; a scratch numeric check of the exact reduction, `K = 2`, gives
`F = -KG` to machine precision). An earlier draft dropped the `K` (treating `gamma f(Y)` as exact);
that is wrong and is reverted here. The r3 coefficient `12 K` in `|F| <= 12 K r^2/R^4` is valid but
loose; the sharper bound is `|F| <= 2 K r^2/R^4`, and every constant below uses `|F| <= 768 K R^-4`.

## 1. Set-up, energy law, and the two Taylor bounds

Jacobi coordinates. `x = x2 - x1` is the inner relative position (`r = |x|`, `u = x'`), `Y` is
the third body relative to the pair centre, `V = Y'`, `R = |Y|`. Masses `m1 + m2 = 1`,
`nu = m1 m2`, `gamma = m3`, `K = 1 + gamma`. The inner positions are `x1 = -m2 x`, `x2 = m1 x`.

**Outer equation.** Take the pair frame (pair centre at the origin, inner positions
`x1 = -m2 x`, `x2 = m1 x`, third body at `x3 = Y`). The third body feels `-sum_i m_i f(Y - x_i)`,
and the pair centre moves under the reaction `C'' = gamma sum_i m_i f(Y - x_i)` (this is exact in
Jacobi coordinates; the monopole `gamma Y/R^3` is only its leading term). Hence, exactly,

    Y'' = -(1+gamma) sum_i m_i f(Y - x_i) = -K Y/R^3 + F,
    F = -K ( sum_i m_i f(Y - x_i) - f(Y) ).                                    (1.1)

The tidal term carries the full factor `K`; an earlier draft that replaced `C''` by its monopole
`gamma Y/R^3` lost it. The first-order Taylor term in `sum_i m_i f(Y-x_i) - f(Y)` vanishes because
`sum_i m_i x_i = m1(-m2 x) + m2(m1 x) = 0`, and `sum_i m_i(x_i ⊗ x_i) = nu x ⊗ x`. So
`F = -K (1/2) nu D^2 f(Y)(x,x) + O(nu r^3/R^5)` (sec 7 is exact).

**Energy law.** With `eps = |u|^2/2 - 1/r`, `B = |V|^2/2 - K/R`, and
`Psi = (gamma/nu)( sum m_i/|Y-x_i| - 1/R )`, the total energy divided by `nu` is

    E = eps + rho B - Psi,   rho = gamma/(K nu).                              (1.2)

This is the same law as note 95 sec 1 (not read). It follows from the Jacobi kinetic energy
`(1/2) nu |u|^2 + (1/2)(gamma/K)|V|^2` and the potential `-nu/r - gamma sum m_i/|Y-x_i|`. `E` is
conserved; `B` is the **osculating** outer energy and is not.

**Derivative bounds.** For `phi(y) = 1/|y|` and `f = -grad phi`, direct differentiation gives

    |D^2 f(y)(a,a)| <= 9 |a|^2/|y|^4,   |D^3 f(y)(a,a,a)| <= 24 |a|^3/|y|^5,
    |a^T D^2 phi(y) a| <= 2 |a|^2/|y|^3,  |D^3 phi(y)(a,a,a)| <= 6 |a|^3/|y|^4.   (1.3)

The first has sharp supremum `6` (at `a` parallel to `y`; the term-by-term bound is `24`, and the
safe bound `9` is the one carried below); the fourth is `|9 mu - 15 mu^3| <= 6`.
Elementary, not read. Taylor at `Y` with `|x_i| <= r` and `R-r >= R/2`, and `|F| = K|G|` with
`G = sum_i m_i f(Y-x_i) - f(Y)`, gives

    |F| <= K[ (1/2) nu * 9 r^2/R^4 + (1/6) sum m_i * 24 r^3 (R-r)^(-5) ] <= 2 K r^2/R^4,   (1.4)

since the bracket is at most `(9/8 + 3/100) r^2/R^4 <= 1.2 r^2/R^4` when `r/R <= 1/1500`. Hence
`|F| <= 2 K r^2/R^4 <= 12 K r^2/R^4`, and `r <= 8` gives `|F| <= 768 K R^-4`, `|h'| = |Y x F| <=
R|F| <= 768 K R^-3`.
Likewise `|Psi| <= gamma r^2/R^3 + (tiny) <= 8 gamma r^2/R^3`.

**Kepler comparison.** With `h0^2 = S T = K P`, `V0` tangential (`Y.V = 0`), `B0 = T/(2S) - K/S`,

    e0 = (K-T)/K,   r_p(Kepler) = h0^2/(K(1+e0)) = S T/(2K-T) = (P/2)/(1 - T/(2K)),
    B0 >= -K/S,   B0 < 0  (for T < 2K).                                       (1.5)

These are the program's four Kepler theorems.

## 2. The corrected statement

Let `P0 >= 3*10^4` and `P0^3 >= 2.1*10^7 gamma/nu + 7*10^4 gamma`. Take a three-body orbit with
the masses above, and at `t = 0`: `Y = S N`, `S >= P^3`, `Y . V = 0`, `h0^2 = K P`, `P >= P0`,
`T = K P/S < 2K`; the inner pair has `a_in` in `[1/2, 2]` (so `eps(0) <= -1/4`); and NOHIT: the
solution exists on `[0,t1]` and the inner pair does not collide (join H4). Let `t1` be the first
`t > 0` with `R'(t) = 0`. Then `t1` is finite and:

1. `R(t) >= 0.4P`, and `R` is strictly decreasing on `(0,t1)`.
2. `|h(t)-h0| <= 4.5*10^5 sqrt(K) R(t)^(-3/2)` while `R(t) <= 8P`; at `t1`,
   `<= 4.5*10^5 sqrt(K) P^(-3/2)`.
3. `|A(t1)-A(0)| <= 2.2*10^6 K P^(-2)`, `A = V x h - K Y/R`.
4. `|B(t)-B0| <= 2.55*10^6 K P^(-3)` on `[0,t1]` (an upper bound only).
5. `|eps(t)-eps(0)| <= 1/8` and `a_in(t)` in `[4/9,4]` on `[0,t1]`.
6. `R(t1) = S T/(2K-T)(1+theta)`, `|theta| <= 3*10^6 P^(-2)`.
7. `0.24 S^(3/2)/sqrt(K) <= t1 <= 1.9 S^(3/2)/sqrt(K)`.

The true `t1` is not claimed equal to the Kepler half-period beyond the order. The **falsity
clause** is sec 8.

## 3. The bootstrap

Let `tau*` be the largest `tau <= t1` on which (a) `|h - h0| <= h0/50` (so `h^2` in
`[0.96,1.05] K P`); (b) `|B - B0| <= K/(40 R)`; (c) `eps <= -1/8` (so `r <= 8`, from
`eps >= -1/r + u^2/2 >= -1/r`). At `t=0` all hold with room. By continuity `tau* > 0`; sec 4
to 6 show the three hold with strict slack on `[0,tau*]`, so `tau* = t1`. Since `r <= 8` and
`R >= 0.4P >= 12000`, `r <= R/2`, so (1.1) to (1.4) apply.

## 4. Consequences of (a), (b), (c); the zones; the time integrals

**Step 1 (radius floor).** `R'^2 >= 0` gives `h^2 <= 2KR + 2BR^2 <= 2.05 K R`, and with
`h^2 >= 0.96KP`, `R >= 0.468P >= 0.4P`. So `|F| <= 768 K R^-4`, `|h'| <= 768 K R^-3`.

**Step 2 (speed).** `|V|^2 = 2B + 2K/R <= 2.05 K/R`, so `|V| <= 1.432 sqrt(K/R)`.

**Step 3 (apocentre zone `R` in `[S/4,S]`).** `R'' = (|h|^2/R - K)/R^2 + F.Y/R <=
(1.05P/R + 768/R^2 - 1) K/R^2 <= -K/(2R^2)`. With `R'(0) = 0`, `R' <= -Kt/(2S^2)`,
`R <= S - Kt^2/(4S^2)`; the zone is left by `t_a = sqrt(3) S^(3/2)/sqrt(K)` and contributes at
most `111 S^(-3/2) K^(-1/2)` to `int R^-3 dt`.

**Step 4 (middle zone `R` in `[8P,S/4]`).** `2B >= -2K/S - K/(20R) >= -(0.5+0.05)K/R` and
`h^2/R^2 <= (105/800)K/R` give `R'^2 >= K/R`. Then `dt <= sqrt(R/K)dR`, and the contributions
to `int R^-3, R^(-9/2), R^-4, R^(-7/2)` are below `K^{-1/2}(2/3)(8P)^(-3/2)`,
`K^{-1/2}(1/3)(8P)^-3`, `K^{-1/2}(2/5)(8P)^(-5/2)`, `K^{-1/2}(1/2)(8P)^-2`, negligible below.

**Step 5 (zone A, `R` in `[0.7P,8P]`, `S >= 1000P`).** `R'^2 >= 0.434 K/R`; the time in A is
at most `(2/3)(8P)^(3/2)/sqrt(0.434K) <= 34.4 P^(3/2)/sqrt(K)`.

**Step 6 (zone B, `R` in `[0.4P,0.7P]`, the turning point).** `R'' >= (0.96P/R - 1)K/R^2 -
768K/R^4 >= 0.3 K/R^2 >= 0.612 K/P^2`. The entry speed is `|R'| <= 1.72 sqrt(K/P)`, so `R'`
reaches zero within `2.82 P^(3/2)/sqrt(K)` while `R >= 0.4P`. Thus `t1` exists, is finite, and
`R` is strictly decreasing on `(0,t1)`. The time in `R` in `[0.4P,8P]` is at most
`37.3 P^(3/2)/sqrt(K)`.

**Step 7 (the four integrals).** With `R >= 0.4P` in A and B, and the tails of steps 3 and 4
(below 1 percent, since `S >= P^3 >= 1000P`),

    I3 = int_0^t1 R^-3 dt <= 583 P^(-3/2) K^(-1/2),   J  = int R^(-9/2) dt <= 2310 P^-3 K^(-1/2),
    I4 = int R^-4 dt <= 1460 P^(-5/2) K^(-1/2),       I7 = int R^(-7/2) dt <= 922 P^-2 K^(-1/2).

## 5. Closing (a), (b), (c); items 1, 2, 4, 5

**(a).** `|h(t)-h0| <= 768 K I3 <= 4.48*10^5 sqrt(K) P^(-3/2) <= h0/50`, because
`P^2 >= 768*583*50 = 2.24*10^7` (true at `P >= 3*10^4`). For item 2, at a time with `R(t) = R`
only radii `>= R` contribute; there `dt <= (0.434)^(-1/2) sqrt(r/K) dr`, giving
`|h(t)-h0| <= 784 sqrt(K) R^(-3/2)`, stronger than the stated `4.5*10^5`.

**(b).** `|B(t)-B0| <= 768 K * 1.432 sqrt(K) J <= 2.55*10^6 K P^-3`. Where `R <= 8P` this is at
most `K/(40R)` since `R <= 8P` and `P^2 >= 320*2.55*10^6` (`P >= 3*10^4`). Where `R >= 8P` only
radii `>= R` enter: middle zone `<= 367 K R^-3`, apocentre zone `<= 10^6 K S^-3 <= 1.6*10^4 K R^-3`,
so `<= 10^6 K R^-3 <= K/(40R)` since `R >= 8P >= 2.4*10^5`. This is item 4.

**(c).** By (1.2), `eps(t)-eps(0) = -rho (B(t)-B0) + Psi(t)-Psi(0)`. Hence
`|Delta eps| <= rho * 2.55*10^6 K P^-3 + 8 gamma * 64/(0.4P)^3 + (tiny) <=
(2.55*10^6 gamma/nu + 8001 gamma) P^-3 <= 1/8` by the mass condition on `P0`. So `eps <= -1/8`,
and `a_in = 1/(2|eps|)` lies in `[4/9,4]`: item 5. All three closures are strict, so
`tau* = t1` and item 1 holds.

## 6. Items 3, 6, 7

**Item 3.** `A' = F x h + V x h'`. With `|F| <= 768 K R^-4`, `|h| <= 1.02 sqrt(KP)`,
`|V| <= 1.432 sqrt(K/R)`, `|h'| <= 768 K R^-3`,

    |A'| <= 768*1.02 sqrt(KP) K R^-4 + 1.432 sqrt(K/R)*768 K R^-3,

and with `I4` and `I7`, `|A(t1)-A(0)| <= 1.144*10^6 K P^-2 + 1.014*10^6 K P^-2 <= 2.2*10^6 K P^-2`.
At `t=0`, `A(0) = -(K-T)N`, of length `K e0` with `e0 > 0.999`, so the pericentre line is within
`2.3*10^-6 P^-2` radians of the Kepler one.

**Item 6.** At `t1`, `R' = 0` gives `R(t1) = h1^2/(K(1+sqrt(1+x)))`, `x = 2 B1 h1^2/K^2`. Writing
`x = x0 + x1`, `x0 = 2B0 h1^2/K^2`, `x1 = 2(B1-B0)h1^2/K^2`: `|x0| <= 2.1 P/S <= 2.1 P^-2`, and
item 4 gives `|x1| <= 5.36*10^6 P^-2`, so `|x| <= 5.5*10^6 P^-2 <= 0.01`. Then
`1+sqrt(1+x) = 2(1+theta1)`, `|theta1| <= 0.26|x| <= 1.44*10^6 P^-2`, and `h1^2 = h0^2(1+theta2)`,
`|theta2| <= 9.0*10^5 P^-2`. Hence `R(t1) = (P/2)(1+theta3)`, `|theta3| <= 2.4*10^6 P^-2`, and
`ST/(2K-T) = (P/2)/(1-T/(2K))` adds at most `10^5 P^-2`. Item 6.

**Item 7.** On `R` in `[S/2,S]`, `|R'| <= |V| <= 2.03 sqrt(K/S)`, so the fall to `S/2` takes at
least `0.24 S^(3/2)/sqrt(K)`; the upper bound is `t_a` + middle + `37.3 P^(3/2)/sqrt(K) <=
1.9 S^(3/2)/sqrt(K)` since `P^(3/2) <= S^(1/2)`.

## 7. The tide: exact multipole split and phase averages

This section and sec 8 are new. Write the inner direction `x = r(cos theta, sin theta)`, the outer
`Y = R(cos Theta, sin Theta)`, `Delta = theta - Theta`, `c = cos Delta`, `s = sin Delta`,
`e_R = Y/R`, `e_T` the in-plane unit vector at `Theta + pi/2`. The exact `F` of (1.1) has the
expansion (proved by Taylor with the first-order term cancelling as in sec 1)

    F = -K(1/2) nu D^2 f(Y)(x,x) + K(1/6) nu (m1-m2) D^3 f(Y)(x,x,x) + O(nu r^4/R^6).   (7.1)

Contracting the explicit Hessian of `f(y) = y/|y|^3` (sec 1) gives the two components

    e_R . D^2 f(Y)(x,x) = 3 r^2 R^-4 (3 c^2 - 1),   e_T . D^2 f(Y)(x,x) = -3 r^2 R^-4 sin 2Delta.  (7.2)

Both are verified by hand from `D^2 f_i = -3 delta_ij y_k` ... (the contraction of
`d_j d_k f_i x_j x_k` with `e_R` and `e_T`; a direct finite-difference check of (7.2) was run). Put
`F_2 = -K(1/2) nu D^2 f(Y)(x,x)`. Then

    F_{2,R} = -K(3 nu/2) r^2 R^-4 ( 1/2 + (3/2) cos 2Delta ),   F_{2,T} = K(3 nu/2) r^2 R^-4 sin 2Delta.  (7.3)

**Phase averages.** Averaging over one inner orbit at fixed slow data, `theta` runs once around,
so `<cos 2Delta> = <sin 2Delta> = 0`, and `<3c^2 - 1> = 3/2 - 1 = 1/2`. Hence
`<F_{2,T}> = 0` and `<F_{2,R}> = -K(3 nu/4) r^2 R^-4`. More generally every even multipole
`l = 2,4,...` contributes a radial mean `O(r^l/R^{l+2})`, and every odd multipole `l = 3,5,...`
has **zero** phase mean (it is odd in the inner direction). So, with `a` the (slow) semi-major
axis and `e` the inner eccentricity,

    <F_R> = -K(3 nu/4) a^2 R^-4 (1 + O(e^2)),   <F_T> = 0,   <F_odd> = 0.       (7.4)

The correction is quadratic and small. An exact quadrature of the Kepler orbit (checked here)
gives `<r^2> = a^2 (1 + 3 e^2/2)` and `<r^2 cos 2 Delta> = (5/2) e^2 a^2 cos(2 varpi - 2 Theta)`
(`varpi` the inner pericentre angle), so the bracket in `<F_R>` is
`(a^2/2)(1 + e^2(3/2 + (15/2) cos(2 varpi - 2 Theta)))`, which lies between `(a^2/2)(1 - 6 e^2)`
and `(a^2/2)(1 + 9 e^2)`. Hence `<F_R> < 0` whenever `e < 1/sqrt(6) ~ 0.41`. The launch below is
circular and (sec 8 (ii)) `e <= 1.1*10^-3`, so `<F_R> = -K(3 nu/4) a^2 R^-4 (1 + O(10^-5)) < 0`
and the mean work `(v)` is positive (the sign of `<F_R>` and of `K` is the same).

## 8. The falsity clause, proved (LOW-B)

**Theorem.** Planar coplanar launch: masses as above; the inner pair on a circular Kepler orbit
of semi-major axis `a_0 = 1` at `t = 0`; outer launch `Y = SN`, `Y.V = 0`, `h0^2 = KP`,
`S >= P^3`, and `P >= P0ref := max(3*10^4, 5*10^6 K^(1/3))`. Then (NOHIT holds for this
circular launch by sec 9, so it is not a hypothesis),

    B(t1) - B0 >= c0 nu P^-3,   c0 = 1/32.                                     (8.1)

Consequently the relative change `|B(t1)-B0|/|B0| >= c0 nu/K` is a fixed positive constant, and
the literal claim "B, a, 1-e stay within relative O(P^-2)" is false.

**Proof.**

*(i) The pieces from items 1 to 7.* By sec 3 to 6 the launch satisfies items 1 to 7. In particular
`R >= 0.4P`, `a_in <= 4`, `|Delta eps| <= 1/8` (so `a` stays in `[4/9,4]`), and the launch takes
`t1` of order `S^(3/2)`.

*(ii) The inner eccentricity stays `O(P^{-3/2})`.* The escape leaf's bound (T),
`|r'' + r/|r|^3| <= 16 gamma |r|/R^3` (valid for `R >= 2 rbar >= 16`), applied to the eccentricity
vector `A_in = u x s - x/|x|` of the inner pair (`s = x x u`), gives (the Kepler terms cancel)
`|dA_in/dt| = |a_tide x s + u x (x x a_tide)| <= |a_tide|(|s| + |u||x|) <= 32 gamma r^2 |u|/R^3`,
and since `eps <= 0` gives `|u|^2 <= 2/r`, whence `r^2 |u| <= sqrt(2) r^(3/2) <= 4` for `r <= 2`
(the two bounds `r <= 2`, `|u| <= 2` hold at `t=0` with room and are preserved by the estimate
below, so they hold on the whole of `[0,t1]`),

    |Delta A_in| <= 128 gamma I3 <= 128 gamma * 583 P^(-3/2)/sqrt(K) <= 10^5 gamma P^(-3/2)/sqrt(K).

Since `gamma <= K` and `P >= P0ref`, this is `10^5 sqrt(K) P^{-3/2} <= 1.1*10^-3`, so
`e <= 1.1*10^-3` on `[0,t1]` (a fortiori `e <= 1/2`). The launch has `a_0 = 1` and (item 5c)
`|Delta eps| <= 1/8`, so `a` stays in `[4/5, 4/3]`; with `e <= 1/2` the inner radius obeys
`r >= a(1-e) >= 2/5` and `r <= a(1+e) <= 2` (program:
`inner_eccentricity_stays_below_a_half`). The true smallness of `e` (`<= 1.1*10^-3`, not merely
`1/2`) is what keeps the `O(e^2)` correction of (7.4) below `10^-5` and fixes the sign of `<F_R>`.

*(iii) The phase rate is bounded below.* For the circular inner orbit `theta' = a^{-3/2} >= 4^{-3/2}
= 1/8`, and `Theta' = h_out/R^2` obeys `|Theta'| <= sqrt(1.05K)/(0.16 P^{3/2}) <= 1/100` for
`P >= P0ref`. So `|omega| := |theta' - Theta'| >= 1/8 - 1/100 >= 1/10 =: omega0` (program:
`inner_phase_rate_and_outer_term`).

*(iv) The outer energy change splits.* `B' = V.F = R' F_R + (h/R) F_T`. Using (7.4),

    B' = M + O,   M := K(3 nu/4) a^2 |R'| R^-4,   <O> = 0,                       (8.2)

the mean part using `R' = -|R'| < 0` on the inbound leg `(0,t1)` (item 1). The oscillatory part `O`
is a finite sum of terms `c_k(t) cos(k Delta)` and `c_k'(t) sin(k Delta)`, `k >= 1`, whose
amplitudes are bounded, at radius `R`, by

    |c_2| <= K[ (9 nu/4) r^2 |R'| R^-4 + (3 nu/2) r^2 |h| R^-5 ]   (quadrupole),   (8.3)
    |c_k| <= K(1/6) nu |m1-m2| * 24 r^3 R^-4 * |V| = O(nu r^3 K^{3/2} R^{-9/2})   (octupole, k = 1,3),

plus `O(nu r^4 K^{3/2} R^{-13/2})` from `l = 4`. The factor `|V| <= 1.432 sqrt(K/R)` is item 2's
speed bound. The eccentricity-induced part of `r(t)` (`r^2 = a^2(1 + O(e cos ...))`) contributes an
extra amplitude `K O(e * nu a^2 |R'| R^-4)` whose derivative carries a factor `omega`, so it enters
the budget below as `e P^{3/2} <= 10^5 K <= C`.

*(v) The mean work.* `int M dt = K(3 nu/4) int a^2 |R'| R^-4 dt >= K(3 nu/4)(2/5)^2 int_{R(t1)}^{S}
R^-4 dR` since `a >= 2/5` and `|R'| dt = -dR`. Item 6 gives `R(t1) <= 0.51 P`, so
`int_{R(t1)}^{S} R^-4 dR >= (1/3) R(t1)^-3 >= (1/3)(0.51 P)^-3` (the `S^-3` term is dropped).
Hence

    int M dt >= K(3 nu/4)(4/25)(1/3)(100/51)^3 P^-3 >= (1/16) K nu P^-3.        (8.4)

(program: `mean_tide_work_is_above_a_sixteenth_nu_over_P_cubed`).

*(vi) The oscillatory work.* For `g in C^1` and phase `phi` with `phi' >= k omega0 > 0`,

    | int g cos phi dt | <= (|g(0)| + |g(t1)|)/(k omega0) + (1/(k omega0)) int |g'| dt.      (8.5)

For each piece of `O`, `g` carries the amplitude of (8.3) and `int |g'| dt` is bounded by
`int |c'| dt`, which is at most a constant times `nu (r^2 + r^3) K^{3/2} P^{-9/2}` (each of
`int |R''| R^-4 dt`, `int |R'|^2 R^-5 dt`, `int R^-5 dt`, `int |h'| R^-5 dt` is of this order at
`R ~ 0.4P`; the `|c| |phi''| phi'^-2` term is higher order in `P`). The boundary terms at `t = 0`
vanish for `c_2` (with `|R'| -> 0`) and at `t1` are at most `nu (r^2+r^3) K^{3/2} P^{-9/2}/omega0`.
Collecting all pieces with `omega0 = 1/10` and the eccentricity term of (iv),

    |int O dt| <= C nu (r^2 + r^3) K^{3/2} P^(-9/2),   C = 10^6,  r <= 2.        (8.6)

With `P^3 >= 10^20 K` (which holds for `P >= P0ref`), `C^2 (r^2+r^3)^2 K <= (1/64)^2 P^3`, so
`|int O dt| <= (1/64) K nu P^-3` (program: `oscillatory_work_is_below_a_sixtyfourth_nu_over_P_cubed`).

*(vii) Conclusion.* `B(t1) - B0 = int M dt + int O dt >= K(1/16) nu P^-3 - (1/64) K nu P^-3 =
(3/64) K nu P^-3 >= (1/32) nu P^-3` since `K >= 1` (program:
`first_plunge_drift_is_at_least_a_thirtysecond_nu_over_P_cubed`). This
is (8.1). Finally `|B0| = (2K-T)/(2S) <= K/S <= K P^-3`, so the relative change is at least
`(1/32) nu P^-3/(K P^-3) = nu/(32K)`, a positive constant; for every `C` it exceeds `C P^-2` once
`P^2 nu >= 32 C K` (program: `drift_lower_bound_refutes_the_literal_relative_bound`). So the literal
claim is false.

**Which launch.** The refutation is an existence statement: take `P >= P0ref` with `P <=
C0(ln S)^{2/3}/K`, a launch point `S >= P^3`, `Y = (S,0)`, `V` rational tangent, and the pair
circular coplanar; such `P` exist in `U_c` for `S` large. The launch is in `U_c`, and (8.1) applies
(NOHIT holds by sec 9). A float run (evidence only) of the restricted flow matches the mean-law sign
and magnitude (inbound `B`-drift `+2.85*10^-6, +3.69*10^-7` at `P = 50, 100`, prediction
`+3.00*10^-6, +3.75*10^-7`).

## 9. Discharging NOHIT (join H4)

Join H4 said the inner pair does not collide on `[0,t1]`, so the solution exists there; it was a
hypothesis of items 1 to 7 and of (8.1). It is discharged here for every launch whose inner
eccentricity is bounded away from one. The estimate is the eccentricity-vector bound already
used in sec 8 (ii); the new point is to run it as a bootstrap on the **maximal existence
interval**, which removes the apparent circularity (item 5c needs existence, and existence
needs item 5c).

**Small inner-eccentricity drift.** Take the launch family of sec 2 (`a_in(0)` in `[1/2,2]`),
fix `e0 = e_in(0) < 1`, and work on any interval where (a), (b), (c) hold and `R >= 0.4P`. Then
`eps` lies in `[-9/8,-1/8]` (item 5), so `a = -1/(2 eps)` is in `[4/9,4]` and `e <= 1` (from
`e^2 = 1 + 2 eps s^2 <= 1`), giving `r <= a(1+e) <= 8 <= R/2`; the tide bound (T) of the escape
leaf applies. With `|u|^2 = 2 eps + 2/r <= 2/r` (from `eps <= 0`), so `r^2 |u| <= sqrt(2) r^{3/2}`,
exactly as in sec 8 (ii),

    |dA_in/dt| <= 32 gamma r^2 |u| / R^3 <= 32 sqrt(2) gamma r^{3/2} / R^3,
    |A_in(t) - A_in(0)| <= 32 sqrt(2) gamma (sup r^{3/2}) I3.                  (9.1)

Here `I3 = int_0^{t1} R^-3 dt <= 583 P^{-3/2} K^{-1/2}` (sec 4 step 7), `sup r <= 8`, and
`32 sqrt(2) 8^{3/2} = 32*32 = 1024`; with `gamma <= K`,

    |Delta e_in| := |A_in(t) - A_in(0)| <= C_e sqrt(K) P^{-3/2},   C_e = 6*10^5.   (9.2)

(program: `inner_eccentricity_drift_constant`). This is the bound of sec 8 (ii), with the
constants collected.

**The no-collision bootstrap.** Put `P0N := max(P0, (2 C_e/(1-e0))^{2/3} K^{1/3})`, with `P0`
and the mass condition of sec 2, and take `P >= P0N`, `S >= P^3`. Let `T_max` be the maximal
forward existence time and `t1 := inf{t>0 : R'(t) = 0}` (`+infinity` if the set is empty).
Consider the invariant, on an interval,

    (A) |h-h0| <= h0/50,   (B) |B-B0| <= K/(40R),   (C) eps <= -1/8,
    (E) e_in <= 1 - (1-e0)/2.

At `t=0` all hold. Let `sigma` be the supremum of `s <= min(t1, T_max)` with the invariants
holding on `[0,s]`. On `[0, min(t1,T_max))`, `R' < 0` (definition of `t1`), so `R` decreases
from `S`, `R` in `[0.4P,S]`, and sec 4 to 7 apply: each of (A), (B), (C) closes with strict
slack on `[0,sigma]` (sec 5). And (E) closes with strict slack: by (9.2) and the choice of
`P0N`,

    1 - e_in(t) >= 1 - e0 - C_e sqrt(K) P^{-3/2} >= 1 - e0 - (1-e0)/2 = 1 - (1-e0)/2.

So all four invariants hold at `sigma` with room; by continuity they hold on `[0,sigma+delta]`,
contradicting the definition of `sigma` unless `sigma = min(t1, T_max)`.

**`T_max > t1` and `t1 < infinity`.** The total energy `E` is conserved, and at `t=0`,
`E(0) = eps(0) + rho B0 - Psi(0)` with `eps(0) = -1/(2a0) <= -1/4`, `|rho B0| <= gamma/(nu S)
<= gamma/(nu P^3)` and `|Psi(0)| <= 512 gamma P^{-9}` (`r <= 8`, `S >= P^3`). The mass condition
gives `gamma/(nu P^3) <= 1/(2.1*10^7)`, so `E = E(0) <= -1/4 + 1/(2.1*10^7) + 512 gamma P^{-9} < 0`
(program: `total_energy_is_negative_at_launch`). So escape to infinity (a noncollision
singularity) is impossible, and the only way for the solution to stop at a finite time is a
collision. If `T_max <= t1`, then on `[0,T_max)` the invariants hold with
slack, so `R >= 0.468P` and `r >= a(1-e_in) >= (4/9)(1-e0)/2 > 0`, and every pair distance is at
least `min(R/2, (4/9)(1-e0)/2) > 0`; the solution extends past `T_max`, a contradiction. So
`T_max > t1`. If `t1 = infinity` then `R' < 0` on all of `[0,infinity)` and `R` decreases; but
sec 4 step 3 makes `R'' < 0` in the apocentre zone, so `R'` becomes negative, and sec 4 steps 5
and 6 then force `R' = 0` within a finite time `<= t_a + 37.3 P^{3/2}/sqrt(K)`, a contradiction.
So `t1 < infinity`. With `T_max > t1`, the inner pair does not collide on `[0,t1]`: **NOHIT
holds on `[0,t1]`.**

**What this gives.**

* The **falsity clause** launch is circular, `e0 = 0`, so `P0N = max(P0, 1.2*10^4 K^{1/3})`
  (program: `nohit_threshold_from_the_drift_bound`, `nohit_threshold_constants`), and
  `P0ref = max(3*10^4, 5*10^6 K^{1/3})` is at least `P0N`: (8.1) holds with **no hypothesis** for
  `P >= P0ref`.
* Items 1 to 7 hold unconditionally for every launch with `1-e0 >= 1.1*10^-4` and `P >= P0ref`.
* The one remaining case is `1-e0 < 1.1*10^-4`: an inner orbit that starts within `1.1*10^-4`
  of parabolic. There (9.2) cannot keep `e_in < 1`, and whether the tide drives such a pair to
  collision is genuinely open; NOHIT stays a hypothesis. This is a precise boundary, not a
  sorry. Sec 1 to 8 are unaffected.

## 10. What is not shown, and the checks

* **NOHIT (H4)** is now discharged (sec 9) for every launch with `1 - e_in(0) >= 1.1*10^-4`,
  including the circular launch of the falsity clause. The single case left is an inner orbit
  that starts within `1.1*10^-4` of parabolic (`e_in(0) > 1 - 1.1*10^-4`); there the drift bound
  (9.2) cannot keep `e_in < 1`, and whether the tide drives such a pair to collision is genuinely
  open. Items 1 to 7 are stated conditional on NOHIT only for that case; (8.1) is unconditional.
* The falsity clause is proved only for the circular coplanar launch of sec 8 (the refutation needs
  one launch). For inner eccentricity of order `1` the radial-velocity term `2 r r' |R'| R^-4` is
  of the mean order `nu P^-3`, and the same lower bound is **not** established. This is a precise
  boundary of the result, not a sorry: the statement proved is exactly (8.1) for `e = 0` at launch.
* The quoted exponential size of the net kick is from the r3 kick leaf, itself reduced (join H5).
* **Float evidence, not proof.** A full planar RK4 integration (`K=2`, `nu=1/4`, `gamma=1`,
  `S = P^3`) gives, for the circular inner pair at `P=6,8,10`, inner minimum distance `0.97, 0.98,
  `0.99`, and the outer relative change `|B(t1)-B0|/|B0| = 2.4, 1.2, 0.71`, an `O(1)` change (not
  `O(P^-2)`), with `B(t1) > B0` each time. These `P` are far below `P0ref`; the run is evidence, not
  proof.
* No second agent has checked the hand proof; `strict_closed = false`.

Checks (exact output):

    uv run chemlean    three_bodies/leaves/h4-k9-uc-kepler-fall-corrected.chem.py
      -> h4-k9-uc-kepler-fall-corrected.chem.py: ok (33 theorems; resting 11 on assumptions)
    uv run chemlean --sorries three_bodies/leaves/h4-k9-uc-kepler-fall-corrected.chem.py
      -> ok (33 theorems; resting 11 on assumptions)   [no sorry listed]
    uv run ruff check  ...    -> All checks passed!
    uv run ruff format --check ... -> 1 file already formatted

The 11 "on assumptions" are the `given` hypotheses of the conditional identities (the `unknown`
algebra); they are not unreported steps. No float run is used as proof; the sec 8 float run is
labelled evidence. I did not run the full test suite, repo-wide ruff, or `general_theorem.chem.py`;
those belong to the final judge.

## 11. What this gives downstream

For the `U_c` escape certificate: the orbit reaches the first pericentre at `t1` of order
`S^(3/2)`, with pericentre `(P/2)(1+O(P^-2))`, apsidal line and angular momentum within relative
`O(P^-2)`, and the inner pair intact with `a_in` in `[4/9,4]`. The osculating outer energy at the
pericentre is **not** the launch binding: sec 8 gives `B(t1) - B0 >= c0 nu P^-3`, above the binding
`|B0| <= K P^-3` and above the exponentially small net kick `exp(-c P^(3/2))` (H5). The energy that
enters the kick is the true energy at the pericentre, `B1_true = (E - eps(t1) + Psi(t1))/rho` with
`E` conserved; using `B0` would misplace the launch binding by `O(P^-3)`, larger than the kick. So
the corrected statement is a necessary input to the `U_c` escape certificate, not a restatement of
the old one. The `U_c` fate remains open on the kick lower bound and the decision problem KM; this
leaf supplies the corrected fall and the refutation of the literal osculating-element claim.

## 12. What would close this leaf

1. Extend the sec 8 mean-work lower bound to inner eccentricity above `1/sqrt(6) ~ 0.41`: there
   the radial quadrupole's phase average can change sign and the argument above does not apply.
   This is **not** needed for the refutation, which uses the circular launch; it would only widen
   the set of launches known to violate the literal claim.
2. Discharge NOHIT for the last launch case `1 - e_in(0) < 1.1*10^-4` (inner orbit within
   `1.1*10^-4` of parabolic), or refute it by showing the tide drives such a pair to collision.
3. Have a second agent check the hand proof (items 1 to 7; sec 7, 8 and 9), with no read-only join
   and no open reduction.
4. Optionally sharpen the r3 force coefficient from `12K` to `2K` (sec 1) and the odd-multipole and
   `omega0` constants; the claimed constants already follow from the loose bounds.

Until then: status `proved-conditional`, no sorry. The only hypothesis is NOHIT for inner
eccentricity within `1.1*10^-4` of parabolic (item 2); the falsity clause (8.1) is unconditional.
`strict_closed = false`.
