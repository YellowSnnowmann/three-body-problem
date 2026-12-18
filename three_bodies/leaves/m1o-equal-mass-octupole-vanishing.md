# Leaf m1o-equal-mass-octupole-vanishing: equal masses and the trip torque

**Status: proved-conditional, and the statement as given is corrected.** Program:
`m1o-equal-mass-octupole-vanishing.totum.py` (17 theorems; 14 pass with no `sorry`; `--sorries`
lists 2 named sorries, and the last theorem rests on them; section 8). Float runs: none. Every
number below is exact.

## 0. Joins by reading, and sources

- `notes/105-b-trip-impulse.md` section 1: read. The torque expansion, `T2`, `T3`, `M2`, `M3`,
  and the error bound `(4/3)(1-3 nu) r^4/(dR)^5`. Section 2 (the averaging error): read, not redone.
- Notes 104 and 49: **not re-read for this leaf.** Nothing here rests on them.
- Hand joins, no program checks them:
  1. `s' = q x (tide)`. The pair's own force is central, so only the outer field twists `s`.
  2. The tide is the outer field at the offset of the second body minus that at the first. The
     offsets from the inner centre of mass are `-alpha q` and `beta q` as in note 105. (Under this
     convention the cubic weight is `-lambda`; the note writes `+lambda`. This depends on whether
     `alpha` is a mass share or an offset share. It does not matter at `lambda = 0`. Not pursued.)
  3. The Legendre expansion `1/|R N - x| = sum_l |x|^l P_l(cos g) / R^(l+1)` for `|x| < R`.
     Textbook, recalled, **not read**. The program checks the coefficients `c_l` from the
     generating function, so only the expansion itself is a join.
  4. Kepler time mean = mean over the eccentric anomaly with weight `1 - e cos E`;
     `u dt = dq`. Wallis averages of `cos^i sin^j` (`(i-1)!!(j-1)!!/(i+j)!!`). Textbook (Murray and
     Dermott, ch. 2), recalled, **not read**. The program uses the closed form.
  5. Covariance: the planar tensor identity of section 3 is a tensor identity, so it holds in
     every frame. The program also checks it on three rational frames.
  6. Bernstein's inequality (section 5). Recalled, not read.
  7. The brackets of `s` and `A` (section 6) are shown for every Kepler state since
     2026-12-17, so they are no longer a join. What stays read: that the program's
     `kepler_bracket` (the canonical bracket in `q` and `u`, with totum's `change` for each
     partial derivative) is the bracket that the averaged rates use, that `a` is the semi-axis
     the vis-viva law gives, and that the rates are `-{s, g}` and `-{A, g}` (Hamilton's
     equations and the chain rule of brackets; checked at samples only). The textbook form
     (Milankovitch, Laplace-Runge-Lenz) was recalled, not read; nothing rests on it now.
  8. Scaling in `a`: the program works at `a = m = 1`. The general case follows by dimensions.
- No outside paper is used for any number.

## 1. What is true, and what the lemma got wrong

Let `alpha = beta = 1/2`, so `lambda = 0` and `nu = 1/4`.

**Shown.**
1. The cubic term `T3` vanishes identically. More: every term of **even field degree** vanishes,
   so the `R^-4` and `R^-6` terms are both zero.
2. The torque has terms at `R^-3`, `R^-5`, `R^-7`, ...
   `s'/(3c) = T2(q,N)/R^3 + (5/24) T4(q,N)/R^5 + err7`, with
   `T4(X,N) = (X.N)(7 (X.N)^2 - 3|X|^2) X x N` and `|err7| <= (7/24) r_+^6 / R^7`
   for `r_+ < R` (hand proof, one sorry for Bernstein; section 5).
3. The Kepler means: `M4 = -9 b^4 + 3 bb.M2 + (3/2) M2.M2` (section 3), exact.
4. The mean hexadecapole torque is `(5/24)(w x N)/R^5` with `w` in section 4.

**Not true as stated.** The lemma says the error after `T2` and `T3` is `<= C r_+^5/(dR)^6`.
That is false. The term after `T3` is the hexadecapole `(5/24) T4/R^5`, of size `r^4/R^5`. It does
not vanish at `alpha = beta`: its weight is `alpha^3 + beta^3 = 1 - 3 nu = 1/4`. The program
computes the exact orbit mean of `q x grad c_4` at samples; for example, in the second frame
with `e = 3/5`, `N = (2,1,2)/3`, the first component is `720929/182250`, not zero. What vanishes
is the weight at field degree 2 (`beta^2 - alpha^2`) and field degree 4 (`beta^4 - alpha^4`).
The "odd multipole moment of the inner pair" argument is right for those. The corrected
statement is item 2 above: after `T2` and the explicit `T4` term the error is `O(r_+^6/R^7)`,
which is smaller than the claimed `r_+^5/R^6`.

**Also corrected:** "zero at `R^-4`" is a statement about the integrand of the averaged
system. The integral over the actual trip does not split by powers of `R` (section 7).

## 2. The tide, degree by degree

Write `u = q.N`, `w = |q|^2`. The field of the outer body at `x` is
`c grad_x sum_l c_l(x.N, |x|^2) / R^(l+1)`, where `c_l` is the coefficient of `t^l` in
`(1 - 2 u t + w t^2)^(-1/2)`. The program checks
`(1 - 2ut + wt^2) F^2 = 1` through `t^4` for

    c2 = (3u^2 - w)/2,  c3 = (5u^3 - 3uw)/2,  c4 = (35u^4 - 30u^2 w + 3w^2)/8.

The field of degree `l` is homogeneous of degree `l-1`, so the tide is
`sum_l kappa_l c grad c_l(q) / R^(l+1)` with `kappa_l = beta^(l-1) - (-alpha)^(l-1)`. Then

    kappa_2 = 1,  kappa_3 = -lambda,  kappa_4 = alpha^3 + beta^3 = 1 - 3 nu.

(`show` proves the three identities for `beta = 1 - alpha`.) At `alpha = beta = 1/2`,
`kappa_l = 0` for all odd `l` (checked to `l = 13`; in general `alpha^(l-1)(1 - (-1)^(l-1))`) and
`kappa_l = 2^(2-l)` for even `l`.

Since `grad c = c_u N + 2 c_w q` and `q x q = 0`, the torque of degree `l` is
`kappa_l c R^-(l+1) (d c_l/d u) q x N`. The program checks `d c_l/du`:
`3u`, `(15u^2 - 3w)/2`, `(5/2) u (7u^2 - 3w)`. Dividing by `3c`:

    l=2: u q x N / R^3 = T2/R^3.   l=3: kappa_3 (5u^2 - w)/2 q x N / R^4 = lambda-term.
    l=4: kappa_4 (5/6) u (7u^2 - 3w) q x N / R^5 = (5/24) T4/R^5 at alpha = beta.

The `l=2,3` pieces match note 105. The `l=4` piece has coefficient `(4/3)(1-3nu)` as a *bound*
in note 105; here it is the exact term, and the bound reproduces: `l |kappa_4| = 4(1-3nu)`, over 3.

## 3. The Kepler mean tensors (exact)

Orbit of semi-axis `a`, eccentricity vector `A` (towards pericentre), `b = a A`, `e = |A|`,
`p` the unit vector along `A`, `y` the in-plane perpendicular. With `x = a(cos E - e)`,
`y = a sqrt(1-e^2) sin E`, weight `1 - e cos E`, the means (program: `mean_moment`, polynomial in
`e`, exact for all `e`; `a = 1`, scale by `a^deg`):

| mean | value |
| --- | --- |
| `<x>` | `-3e/2` |
| `<x^2>`, `<y^2>` | `(1+4e^2)/2`, `(1-e^2)/2` |
| `<x^3>`, `<x y^2>` | `-5e(3+4e^2)/8`, `-5e(1-e^2)/8` |
| `<x^4>` | `3(1 + 12 e^2 + 8 e^4)/8` |
| `<x^2 y^2>` | `(1-e^2)(1+6e^2)/8` |
| `<y^4>` | `3(1-e^2)^2/8` |

All means with an odd power of `y` are zero. Check of `M2` and `M3` against note 105: both
agree (the two theorems on `M2` and `M3`). Symmetric products below have weight one.

    M2 = (1/2)[a^2(1-e^2) Id - (a/m) s s + 5 b b]
    M3 = 5 b^3 - (15/4) b M2
    M4 = -9 b^4 + 3 (b b . M2) + (3/2) (M2 . M2)

In components, `(bb.M2)_xxxx = b_x^2 M_xx`, `(bb.M2)_xxyy = b_x^2 M_yy/6`,
`(M2.M2)_xxxx = M_xx^2`, `(M2.M2)_xxyy = M_xx M_yy/3`, `(M2.M2)_yyyy = M_yy^2`. The program proves
the three planar identities as polynomial identities in `e`, and the full 3D tensor identity
(24-term symmetrisation) on 3 frames x 5 ellipses, exact.

Note `M2` has no `s` component (the `Id - s^ s^` projector), so `M4` lives in the orbit plane.
`M4` has only the three coefficients `-9, 3, 3/2` and no `a^2 Id` terms.

## 4. The hexadecapole mean torque

`<T4(q,N)> = w x N` with `w = 7 M4(N,N,N,.) - 3 tr M4(N,.)`, where `tr` contracts two slots.
With `bN = b.N`, `NMN = N.M2 N`, `MN = M2 N`, `trM = tr M2 = a^2 + 3|b|^2/2`:

    M4(N,N,N,.) = -9 bN^3 b + (3/2)(bN NMN b + bN^2 MN) + (3/2) NMN MN
    tr M4(N,.)  = -9|b|^2 bN b + (1/2)[|b|^2 MN + bN trM b + 2 bN M2 b + 2 (b.MN) b]
                  + (1/2)[trM MN + 2 M2^2 N]

The program proves `w` (closed) equals `w` from the full symmetrised tensor, as a polynomial
identity in `b`, a generic symmetric `M2` and `N` (12 variables). So the identity does not use
the orbit, only the form of `M4`. The mean spin rate at order `R^-5` is

    <ds/dt>_5 = 3c (5/24) (w x N) / R^5  =  (5 c / (8 R^5)) w x N      (alpha = beta).

The program also checks, by exact orbit averages of `q x grad c_l` at 45 rational samples
(3 frames, 5 ellipses with rational `sqrt(1-e^2)`, 3 unit vectors `N`), that the mean torque
equals `3 (M2 N) x N` for `l=2` and `(5/2) w x N` for `l=4`.

## 5. The remainder at equal masses

Terms of degree `l` have size `|q x grad(|q|^l P_l)| = |q|^l |d P_l(cos g)/dg|`
(since `d/dg` at fixed `|q|` is `-|q| sin g c_u`, and `|q x N| = |q| sin g`). `P_l(cos g)` is a
cosine polynomial of degree `l` bounded by 1, so Bernstein gives `<= l`. Divide by `3c`: the
degree-`l` term is at most `(l/3)|kappa_l||q|^l/R^(l+1) = (4l/(3R)) rho^l`, `rho = |q|/(2R)`,
for even `l`, and zero for odd `l`. For `r <= r_+ < R`, `rho < 1/2` and

    sum over l >= 6 of l rho^l <= rho^6 sum_j (6+j) 2^-j = 14 rho^6,
    so |err7| <= (4/(3R)) 14 rho^6 = (7/24) r^6/R^7.

The arithmetic `(4/3)(14)/64 = 7/24` is checked. Not shown: Bernstein, and term-by-term
differentiation of the Legendre series (inside the radius `R`). Both sorry; both textbook.
The same method at `l = 4` gives exactly the note 105 bound, so it agrees with the note.

## 6. Spin and eccentricity-vector rates

Per mean motion, for fixed outer data `(R, N)`, let
`g(s, A) = <W> = c [ <c_2>/R^3 + kappa_4 <c_4>/R^5 ]` (and `-lambda c <c_3>/R^4` if `lambda != 0`):

    <c_2> = (3 NMN - trM)/2
    <c_4> = (35 M4(N^4) - 30 trM4(N,N) + 3 trtr M4)/8
    M4(N^4)   = -9 bN^4 + 3 bN^2 NMN + (3/2) NMN^2
    trM4(N,N) = -9|b|^2 bN^2 + (1/2)[|b|^2 NMN + bN^2 trM + 4 bN (b.MN)] + (1/2)[trM NMN + 2|MN|^2]
    trtrM4    = -9|b|^4 + (1/2)[2|b|^2 trM + 4 b.M2 b] + (1/2)[trM^2 + 2 tr(M2^2)]

with `M2` and `b = aA` as functions of `(s, A)` by the formula of section 3. Then, with the
brackets `{s_i,s_j} = e_ijk s_k`, `{s_i,A_j} = e_ijk A_k`, `{A_i,A_j} = e_ijk s_k/(m a)`
and `H = H_Kepler - W`:

    <ds/dt> = -(g_s x s + g_A x A),     <dA/dt> = -(g_s x A + g_A x s/(m a)).

Checks, exact, at the 45 samples, for `l = 2` and `l = 4`: both rates equal the direct orbit
averages of `q x f` and of `(f x s + u x (q x f))/m`, `f = grad c_l`. The sign `+` in the last
bracket is fixed by this; the opposite sign **fails** (`the_other_sign_of_the_last_bracket_is_rejected`). The first run of the
program found an error in my own trace term `trtr M4` this way. It is fixed.

At `l = 2` this reproduces note 105's `M2 N x N` torque (the `A` part gives
`15 c a^2 (A.N) A x N/(2R^3)`).

The three brackets hold at every state, not only at the samples
(`the_poisson_brackets_hold_for_every_kepler_state_not_only_at_the_samples`, 2026-12-17). With
unknowns `q != 0`, `u`, `m > 0`, `s = q x u`, `A = u x s/m - q/|q|` and the bracket written out in
`q` and `u`, the program shows all nine `(i, j)` of `{s_i,s_j}` and `{s_i,A_j}`, and
`{A_i,A_j} = -(2E/m^2) e_ijk s_k` with `E = |u|^2/2 - m/|q|`, for every state. On the orbit of
semi-axis `a` through the state (vis-viva: `m |q| = a (2m - |q| |u|^2)`) that is
`e_ijk s_k/(m a)`, shown for `a > 0` and for `a < 0`. totum 0.6.0 and main accept it.

## 7. Per-trip net change (conditional)

Let `Delta` mean final minus initial over one trip, `kappa_3 = 0`. Conditional on section 8:

    Delta s = int [ 3c (M2 N) x N / R^3 + (5c/(8 R^5)) w x N ] dt + E_s
    Delta A = int [ -(g_s x A + g_A x s/(m a)) ] dt + E_A

with `M2, w, g` taken at the instantaneous elements, `R(t), N(t)` the actual path, and `E_s, E_A`
the averaging errors. There is **no `R^-4` term in the integrand**, and the next is `R^-7`.

What is **not** claimed:
1. A per-power statement for the integral. The integral runs over the actual trip. The quadrupole
   also bends the outer path at relative order `(a/R)^2`, which feeds the `R^-3` term at order
   `R^-5`. Writing `R(t), N(t)` as the true path keeps this inside the integrand, but expanding
   the integral in powers of `R` would need the outer perturbation, which is not done here.
2. That the averaging error has no `R^-4` part. Note 105 section 2 shows the boundary terms of
   the `T2` average are `~ a^2 tau S^-3`, not a pure power. The `lambda` term was a separate
   `W3 ~ S^-4` piece; at `lambda = 0` that piece is simply absent from the error budget of note
   105 section 2. For `T4` the analogue (`W4 ~ S^-5`) is the missing sorry.
3. A bound on `E_s`, `E_A`.

## 8. What leaves 3 and 4 may use

- For `alpha = beta`: integrand terms `R^-3` (`T2`, quadrupole) and `R^-5` (`T4`), nothing at
  `R^-4`, nothing at `R^-6`, remainder `(7/24) r_+^6 / R^7` (modulo Bernstein).
- Quadrupole data: `M2`, section 3. Hexadecapole data: `M4` and `w`, sections 3 and 4.
- The averaged system at `R^-3` is the quadrupole system; the first correction is `R^-5`, and it
  is the full tensor `T4`, not a rescaling of `T2`.
- For `lambda != 0`, `lambda` enters only through `kappa_3 = -lambda`; this leaf does not treat
  that case (the octupole mean `M3` is in note 105).

Named sorries (`--sorries`), all in the program:
1. `the_tail_after_the_hexadecapole_...`: Bernstein and term-by-term gradient.
2. `the_orbit_average_replaces_the_instantaneous_degree_four_torque_...`: the primitive of the
   oscillating degree-4 tensor of `q`, its norm bounds, and the derivative error.
3. The final theorem `the_net_change_over_one_trip_...` rests on 1 and 2. It also calls
   `the_poisson_brackets_hold_for_every_kepler_state_...`, which was the third sorry and is shown
   since 2026-12-17 (section 6).

Not tried: bounds on `E_s`, `E_A`; the outer-path correction; the case `lambda != 0`; the
dependence of the `c/R^(l+1)` weights on `d`.

Tried on 2026-12-17 (totum 0.6.0), and still open: sorry 2. Its degree-2 and degree-3 models,
the bounds 6.3, 13, 810 and 2300 of note 49 and the sum of note 105 section 2, are by hand; no
program has them. In the eccentric anomaly `w`, `N4 = tau <(s - pi) q^4>` is a wave integral
that totum can take, once the kernel's `pi` is kept out of the antiderivative (with it, totum
says "a wave integral antiderivative has to be a polynomial in unknowns and sin(t), cos(t) of
its parameter t"). The norm bound then needs pointwise bounds in `w`, and the prover does not
find even the first, `(x0 cos w + z0 sin w - b)^2 <= 4` from `x0^2 + z0^2 <= 1`, `b^2 <= 1`
("cannot show ... for every case"). The time-derivative error needs the element rates of note 49
section 4, and the boundary terms need the kernel along the actual trip. The degree-4 constants
of note 49's method would be `(pi/2) 2^4 < 25.2` and about 3920 (not checked).
