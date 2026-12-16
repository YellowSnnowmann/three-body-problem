# c3-p2-s1-l4. The exceptional variety of the gap ladder

Serves core problem c3-p2, strategy S1 (gap ladder on the final leg), lemma l4.

Status: **reduced, with the statement corrected and half of it refuted.** This is the second
pass. It keeps the first pass's corrections and adds three things:

- the PARI sorry is gone (an exact 2-descent in the program);
- one gap in the first pass's apsidal case is closed (the case `s.N = 0`, `e^2 = 1/6`);
- a **uniform order** is found. No reduced datum has `Q2 = Q4 = Q6 = Q8 = 0` (exact, for every
  mass vector). For unequal masses none has `Q2 = Q3 = Q4 = Q6 = 0`. So no symmetric subfamily
  stalls the ladder. If the ladder coefficients are these means (an unshown join, J-AV-high),
  the ladder ends by order S^-8, and by S^-6 for unequal masses.

Program: [the checks](c3-p2-s1-l4-exceptional-variety-codimension.totum.py), 17 theorems, 4
resting on two named sorries (section 9).

## 0. Joins by reading, and sources

Read in the repo:

- `p2-rational-start-diophantine.md`, sections 1 to 4: **read.** Section 4 says the second-order
  term at F = 0 is `c2(d)/S^2`, the orbit-averaged quadrupole, and that it "can vanish on a
  codimension one subfamily". This leaf makes that exact. Section 1 gives the section data: inner
  `(q, q')`, outer `Y` with `|Y| = S`, and `V`.
- `r2-g5-p2-first-return-defect-all-orders.md`, sections 0 to 5: **read** in the first pass, not
  re-read. Proposition 1 (exact energy identity) and Proposition 3 (dressed inner energy kept on a
  leg, residual S^-9/2) are used by statement only.
- `m1o-equal-mass-octupole-vanishing.md`: **read** in the first pass. Weights `kappa_l`.
- `m1o-quadrupole-secular-classification.md`: **read** to its Theorem (A), (B), first pass.

Literature (recalled, **not re-read** in this session; standard textbook results):

- Silverman, *The Arithmetic of Elliptic Curves*, Prop. X.1.4 (complete 2-descent when all
  2-torsion is rational) and Prop. VII.3.1 (torsion injects into `E(F_p)` at good `p`, for `p`
  odd and unramified). Used in section 6.
- Kozai, Lidov, Neishtadt, Pila and Wilkie: **not read.** Nothing rests on them.

Hand joins, no program checks them:

- **J-AV.** At the section, `F_p2 = S F(0) = C sum_l kappa_l a^l Q_l(d) S^-l + O(S^-7/2)`, with `C`
  a nonzero constant that depends only on the masses. Reason (first pass): total energy is
  conserved, and the dressed inner energy `I - g` changes by at most S^-9/2 on the leg. So only the
  mean of the tide survives at the section. Read from the first-return leaf, not redone.
- **J-AV3.** That leaf's dressing removes the quadrupole boundary term. The octupole one (`~S^-4`
  in energy) must be removed the same way. Not in that leaf.
- **J-AV-high.** For `l <= 8`: on the set where all lower coefficients vanish, the coefficient of
  `S^-l` is `C kappa_l a^l Q_l(d)`, and the half-integer orders vanish there. **Not shown, and
  doubtful as stated:** non-adiabatic terms (inner period over outer time, `~S^-3/2`) enter at
  `S^-7/2` in `F_p2` and depend on the inner phase. Used only for the corollary in section 8.
- **J-L.** Legendre expansion and `kappa_l = beta^(l-1) - (-alpha)^(l-1)` (from the m1o leaf).
- **J-RED.** Section data to reduced coordinates. Hand proof in section 5.
- **J-DESC.** The two textbook results above, recalled.

Floats: one float run in section 7 (sympy `nroots`), marked there. Everything else is exact.

## 1. What is wrong with the statement as posed

The lemma says: `a_4, a_5, a_6` are not identically zero, and
`V = {F(0) = 0, a_4 = a_5 = a_6 = 0}` has codimension at least 3.

1. **Two different F.** The task's `F(0) = R'^2 + |h|^2/R^2 - 2K/R` is `2E`, of size S^-3 on the
   critical shot. The p2 leaf's `F = S w - 2K = S F(0)` is of size S^-2, and its "F = 0" is the
   arithmetic condition "2K S is a square". The ladder only makes sense for the second. Below
   `a_k` is the coefficient of `S^(-k/2)` in `F_p2 = S F(0)`. So `a_4` is the quadrupole (S^-2),
   `a_6` the octupole (S^-3), and `a_{2l}` the `2^l`-pole.
2. **`a_5` is zero, identically** (under J-AV). The defect is a series in whole powers of `1/S`,
   one per multipole. The `S^(-7/2)` in the p2 leaf is a size bound, not a term. So "`a_5` is not
   identically zero" is **false**.
3. **Codimension.** `a_4 = a_5 = a_6 = 0` is two conditions, not three. With F(0) = 0:
   codimension **3** for unequal inner masses, **2** for equal inner masses (then `a_6 = 0` too).
4. `a_7` is the size of the leg residual. It is not decided by what is proved here.

## 2. Setting and notation

Inner orbit, semi-axis `a = 1` after scaling. Orbital frame `(p, y, n)`: `p` along the
eccentricity vector `A`, `n` along the angular momentum `s`. `e = |A|`, `x = e^2`. The outer
direction at the section is the unit vector `N = (Np, Ny, Nn)` in that frame. Put

    P = Np^2,   Y = Ny^2,   Z = Nn^2 = 1 - P - Y = cos^2 i.

Domain: `0 <= x < 1`, `P, Y >= 0`, `P + Y <= 1`. Orbit means (time weight `1 - e cos E`,
`q = (cos E - e, eta sin E)`, `eta^2 = 1 - x`):

    Q_l(e, N) = < |q|^l P_l(q.N / |q|) >.

The program builds them for any `l` from the Legendre coefficients and the Wallis means, from
the orbit, not from tensor formulas. Under J-AV, J-L:

    a_4 = C a^2 Q_2,   a_5 = 0,   a_6 = C kappa_3 a^3 Q_3,   kappa_3 = -lambda,

with `lambda = alpha - beta` zero iff the inner masses are equal. For even `l`,
`kappa_l = beta^(l-1) + alpha^(l-1) > 0`; `kappa_4 = 1 - 3 nu >= 1/4` (program).

## 3. The means in closed form (shown)

Exact polynomial identities (program):

    Q_2 = (1/4) [ 12 P x - 3 Y x - 3 x + 3 P + 3 Y - 2 ] = (1/4) [ 15 P x + 3 Z x - 3 Z - 6 x + 1 ]
    Q_3 = e Np G,    G = -(5/16) [ 35 P x + 15 Z x - 15 Z - 24 x + 3 ]
    Q_4 = (3/64) [ 280 P^2 x^2 + 420 P^2 x + 35 P^2 - 420 P Y x^2 + 350 P Y x + 70 P Y
                   - 180 P x^2 - 410 P x - 40 P + 35 Y^2 x^2 - 70 Y^2 x + 35 Y^2
                   + 30 Y x^2 + 10 Y x - 40 Y + 15 x^2 + 40 x + 8 ]

`Q_6` and `Q_8` are built in the program and not printed. Each even `Q_l` is a polynomial in
`(x, P, Y)` of degree `l/2` in `x` (checked). Facts used below:

- At `e = 0`: `Q_2 = (1 - 3Z)/4`, zero at `cos^2 i = 1/3`, the magic angle.
- `Q_3 = 0` iff `e = 0` (any masses) or `Np = 0` (N perpendicular to A) or `G = 0`.
- So `a_4` and `a_6` are **not identically zero**: `Q_2 = 1/4` at `x = P = Z = 0`, and `Q_3 != 0` at
  `e = 1/2, Np = 1/2, Ny = 0`. The lemma's first half holds for `a_4`, and for `a_6` when
  `lambda != 0`. It fails for `a_5` always and for `a_6` at equal masses.

## 4. No common zero of Q_2 and G (shown, exact; first pass)

**Proposition.** No `(x, P, Z)` in the domain has `x > 0`, `P > 0`, `Q_2 = 0`, `G = 0`.

*Proof.* Both are linear in x: `x (15P + 3Z - 6) = 3Z - 1` and `x (35P + 15Z - 24) = 15Z - 3`.
Eliminating x: `R = 60 P Z - 5 P - 6 Z - 3 = 0`. Two identities (program):
`15P + 3Z - 6 = (3Z-1)(3-20P) + R` and `6(10P-1)(1-P-Z) = -(60P^2 - 61P + 9) - R`.

- `Z != 1/3`: `x = 1/(3 - 20P) > 0` forces `P < 3/20`. `R = 0` gives `6(10P-1) Z = 5P + 3 > 0`, so
  `P > 1/10`. Then `Y = 1 - P - Z >= 0` needs `60P^2 - 61P + 9 <= 0`. On `[1/10, 3/20]` this
  quadratic decreases (slope `120P - 61 < 0`) to `6/5 > 0` at `3/20`. Contradiction.
- `Z = 1/3`: `R = 15P - 5`, so `P = 1/3`, and `G = 0` gives `x = -3/11 < 0`. QED

## 5. The corrected statement through a_6 (conditional on J-AV, J-AV3)

**Theorem.** In the reduced coordinates `(e, N)`, a 3-dimensional space:

1. `a_5 = 0` identically.
2. Equal inner masses: `{a_4 = a_5 = a_6 = 0} = {Q_2 = 0}`, a surface. Codimension 1; **2** with
   `F(0) = 0`.
3. Unequal masses: `{a_4 = a_5 = a_6 = 0} = C_circ u C_ap`, where
   - `C_circ`: `e = 0`, `cos^2 i = 1/3`;
   - `C_ap`: `Np = 0`, `x = (1 - 3Z)/(6 - 3Z)`, `0 <= Z <= 1/3` (so `e^2 <= 1/6`, `Ny^2 = 1 - Z`).

   Both are curves in the reduced space.

*Proof.* Section 3 (`Q_3 = e Np G`), section 4 (the `G` piece is empty), and `Q_2` at `P = 0`. QED

**J-RED (hand proof): the count in the section data.** The section data contain the inner
state `(q, q')`, and so `(s, A)` with `s . A = 0`, and the outer direction `N`. These move
independently (p2 leaf section 1; Kepler elements are local coordinates off collision). Also
`Q_l(d) = a^l Q_l(e, N_frame)` with `a = |s|^2/(m (1 - e^2)) > 0`. So the zero sets of the `Q_l(d)`
are preimages of the reduced zero sets.

- Where `e > 0` the map `(s, A, N) -> (e, N_frame)` is a submersion. Fix `s` and the direction of
  `A`. Scaling `A` moves `e` alone. For fixed `(s, A)`, `N -> N_frame` is a fixed rotation, so a
  diffeomorphism of the sphere. The differential is onto. A submersion keeps codimension. So
  `C_ap` and `{Q_2 = 0}` keep their reduced codimensions, 2 and 1.
- At `e = 0` the frame is not defined. Here `C_circ` pulls back to `{A = 0, 3 (s.N)^2 = |s|^2}`.
  `A` ranges over the plane `s^perp`, so `A = 0` is two conditions, and the cone is a third.
  Codimension **3** in the section data, one more than in the reduced count.

So with `F(0) = 0` added: unequal masses give codimension **3** (from `C_ap`; `C_circ` gives 4),
and equal masses give **2**. **"Codimension at least 3" holds for `lambda != 0` and fails for
equal masses.**

## 6. Rational points of the set through a_6

"Rational" means `s, A, N` are rational vectors. That holds for a rational start whose inner
distance `|q|` is rational (`A = q' x s/m - q/|q|`). Otherwise `A` is not rational and this
section says nothing.

**Circular branch `C_circ`: infinitely many** (first pass, program). Point: `m = 3`, `a = 1`,
`s = (1,1,1)`, `N = (1,0,0)`; `|s|^2 = m a`, `3 (s.N)^2 = |s|^2`. Family: `N = (1,0,0)`,
`s = sigma (1, X, Y)`, `X = (t^2-2t-1)/(t^2+1)`, `Y = (t^2+2t-1)/(t^2+1)`, `X^2 + Y^2 = 2`.

**Apsidal branch `C_ap`: no rational point with `e > 0`.** Shown exactly, given J-DESC. `s`
is perpendicular to `A` and `N` is too, so `s = sigma N + t (A x N)`, with `sigma = s.N` and `t`
rational, and `|s|^2 = sigma^2 + X t^2` where `X = |A|^2 = e^2`. On `Np = 0`, `Q_2 = 0` reads
`X (1 - 6X) t^2 = (2 + 3X) sigma^2` (program identity). Two cases.

- *`sigma != 0`.* Then `t != 0`, and `X (1 - 6X)(2 + 3X)` is a nonzero rational square. With
  `X = -x/18` this is a point of `E: Y^2 = x (x + 3)(x - 12)` with `-3 < x < 0` and `Y != 0`.
  **E(Q) has only the four 2-torsion points** (program, exact):
  - Complete 2-descent with roots `0, -3, 12`. For each of the 256 pairs `(b1, b2)` of squarefree
    divisors of `+-30`, the quartic `b1 z1^2 - b2 z2^2 = -3 w^2`, `b1 z1^2 - b1 b2 z3^2 = 12 w^2`
    is tested over R (signs on the four intervals) and for primitive solutions mod `2^6`, `3^3`,
    `5^2` (exhaustive search: "none" is an exact proof of no local point). Exactly four pairs pass:
    `(1,1), (-1,3), (-3,5), (3,15)`, the images of `O, (0,0), (-3,0), (12,0)`. Bad primes are
    2, 3, 5 (`Delta = 2^8 3^6 5^2`). So `|E(Q)/2E(Q)| = 4 = |E(Q)[2]|`, rank 0.
  - Torsion: `#E(F_7) = 4`, `#E(F_11) = 8`. Torsion injects into both, so it has order 4.

  The 2-torsion points have `Y = 0`. None.
- *`sigma = 0`.* The first pass said this was impossible. **That was wrong:** it is possible over
  R, at `X = 1/6`, `N` along `A x s` (here `P = Z = 0`, `Q_2 = (1 - 6x)/4 = 0`). It is the end
  point of `C_ap`, and the 2-torsion point `x = -3`. Over Q it is excluded another way. `N` is a
  rational unit vector. The reflection `H = I - 2 v v^T/(v.v)`, `v = e_1 - N`, is rational and
  orthogonal and sends `e_1` to `N` (program check on an example; the identity is general). So
  `H e_2, H e_3` are a rational orthonormal basis of `N^perp`, which holds `A`. Then
  `1/6 = |A|^2` is a sum of two rational squares: `6 r^2 = p^2 + q^2` with integers, `r != 0`.
  Squares mod 3 are 0 and 1, so `3 | p, q`, then `9 | 6 r^2`, so `3 | r`. Infinite descent. None.

**So the rational points of `{a_4 = a_5 = a_6 = 0}` with `lambda != 0` are exactly the circular
ones.** For equal masses the set is `{Q_2 = 0}`, with rational points for many `e`. They are not
listed here, but they do not survive the next orders (section 7).

## 7. The ladder does not stall: a uniform order (shown, exact)

**Theorem E (equal masses, and all masses).** No point `(x, P, Y)` of R^3, physical or not, has
`Q_2 = Q_4 = Q_6 = Q_8 = 0`.

*Proof* (every step a checked identity). Write `Q_2 = 0` as `x DEN = NUM`, with
`DEN = 12P - 3Y - 3` and `NUM = 2 - 3P - 3Y`.

- *Case `DEN != 0`.* Then `x = NUM/DEN`, and `H_l = DEN^(l/2) Q_l(NUM/DEN, P, Y)`, a polynomial in
  `(P, Y)` of degree `l` (and `2, 3, 4` in `Y`), vanishes for `l = 4, 6, 8`. The program builds
  the Sylvester cofactors in `Y` and checks `U H_4 + V H_6 = h46(P)` and `U' H_4 + V' H_8 = h48(P)`,
  both nonzero (degrees 12 and 16). Extended Euclid gives `s h46 + t h48 = (P - 1/3)^6`
  (checked). So `P = 1/3`. But `H_4(1/3, Y) = c (3Y - 1)^2` with `c != 0` (checked), so `Y = 1/3`,
  and then `DEN = 4 - 1 - 3 = 0`. Contradiction.
- *Case `DEN = 0`.* Then `NUM = 0`, so `12P - 3Y = 3` and `3P + 3Y = 2`, so `P = Y = 1/3` (`Z = 1/3`).
  There `Q_2 = 0` for every `x`, and `Q_4 = -(7/48)(15 x^2 + 5 x + 1)`, whose discriminant
  `25 - 60` is negative. So `Q_4 != 0`. QED

**Theorem U (unequal masses).** No reduced datum with `0 <= e < 1` has `Q_2 = Q_3 = Q_4 = Q_6 = 0`.

*Proof.* By sections 3 and 4, `e = 0` or `Np = 0`.

- `e = 0`: `Q_2 = 0` is `Z = 1/3`, and there `Q_4 = P_4(0) P_4(cos i) = -7/48` (program).
- `Np = 0`, `e > 0`: on `Q_2 = 0`, `x = (1 - 3Z)/(6 - 3Z)`, `6 - 3Z > 0`. Clearing the
  denominators, `Q_4` and `Q_6` become multiples of `f4 = 98Z^2 - 142Z + 17` and
  `f6 = 372Z^3 - 657Z^2 + 264Z - 1` (checked). Euclid gives `gcd(f4, f6) = 1` with a Bezout
  identity (checked). No common root. QED

What happens on the way (all exact unless marked):

- Unequal masses: surface (`a_4`), two curves (`a_6`). At `a_8` the circular curve dies
  (`Q_4 = -7/48`). The apsidal curve keeps one value of `Z` (a few points, by the signs of `Ny`, `Nn`): `f4` changes sign on `[0, 1/3]`
  (`f4(0) = 17`, `f4(1/3) = -175/9`), at an irrational `Z` (discriminant 13500, not a square).
  On `C_ap` all odd `Q_l` vanish (they are odd in `Np`). At `a_12` (`Q_6`) that point dies.
- Equal masses: odd orders vanish. Surface through `a_6`, curve at `a_8`, then at `a_12` a set
  over the finitely many roots of `h46` (finite unless `H_4(P, .)` vanishes identically at one of
  them; not checked), empty at `a_16`. **Float run, evidence only:** the one physical point of
  `Q_2 = Q_4 = Q_6 = 0` is near `x = 0.1775`, `P = 0.0997`, `Y = 0.8191`, with `Q_8 = -0.0418`.
  It is algebraic, not rational. Whether it is rational is not needed: Theorem E kills it anyway.
- So **no symmetric subfamily kills every order.** The circular orbit kills all odd orders for
  every mass vector; equal masses kill them for every orbit. Neither survives `Q_4` and `Q_8`.

**Lower bound, for the Liouville step.** The closed domain `0 <= x <= 1`, `P, Y >= 0`,
`P + Y <= 1` is compact, and Theorem E holds on all of R^3. So
`m8 = min over the domain of max(|Q_2|, |Q_4|, |Q_6|, |Q_8|) > 0`. With the `kappa_l > 0`
(even `l`) and `a^l`, this bounds the ladder below at a uniform order, for every mass vector.
`m8` is not computed here (existence only).

The first pass sketched an all-order argument (analytic continuation of the averaged potential
along the ray to a log singularity). Theorem E makes it unnecessary, and nothing rests on it.

## 8. Corollary for S1 (conditional on J-AV-high)

**Corollary.** Assume J-AV-high. Then for every mass vector no section datum (with `e < 1`)
has all ladder coefficients through order `S^-8` equal to zero. For unequal masses, through
`S^-6`. With section 7's lower bound, the coefficient of the first nonzero order is at least
`|C| a^l m8 min(kappa_2, kappa_4, kappa_6, kappa_8)` in size for some even `l <= 8`.

This is the uniform order that a Liouville step needs. It is not yet the gap: that also needs
a height bound for `Q_l` at a rational start (each `Q_l` is a polynomial with rational
coefficients in `(s, A, N)`, so it is rational there, but the denominators are not tracked here),
and J-AV-high itself.

**Why J-AV-high is doubtful as stated.** Non-adiabatic terms enter at relative order
`S^-3/2`, that is `S^-7/2` in `F_p2`, and depend on the inner phase. If such a term survives on
`C_circ u C_ap` (or on `{Q_2 = 0}`), then `a_7 != 0` there. That would cut the exceptional set
further, since the phase is one more coordinate and `a_7` one more equation. But then the ladder
from `a_7` on is not the list of means, and sections 7 and 8 describe only the averaged part.
Theorems E and U are statements about the means and stand either way.

## 9. What is shown, what is not

Shown (exact, in the program):

- the closed forms of `Q_2, Q_3, Q_4` from the orbit, and `Q_6, Q_8` built the same way;
- `Q_3 = e Np G`; the empty `G` piece; `kappa_4 >= 1/4`;
- the rational circular points; the reduction of `C_ap` to `E`; `E(Q)` is the 2-torsion (exact
  descent and point counts; the two textbook theorems are J-DESC); the case `sigma = 0`;
- Theorem E and Theorem U, by Bezout and Euclid certificates checked in exact arithmetic.

Shown by hand: J-RED (section 5), the Householder and descent step (section 6).

Not shown (`--sorries` lists two):

1. `the_ladder_coefficients_are_the_averaged_multipole_means_and_a5_vanishes`: J-AV, J-AV3.
   Without it nothing here is about the true F(0). The theorem of section 5 waits on it.
2. `the_ladder_coefficient_at_S_to_the_minus_l_is_the_mean_Q_l_on_the_earlier_exceptional_set`:
   J-AV-high. The corollary of section 8 waits on it.

Not claimed: `a_7`; a height bound; the value of `m8`; any start whose last outward leg comes
after a return (that is GL, the open core).

## 10. Smaller statements left

- **L4a (J-AV, J-AV3).** Through `S^-3`, `S F(0)` on the critical shot equals
  `C (a^2 Q_2 S^-2 - lambda a^3 Q_3 S^-3) + O(S^-7/2)`, with no phase-dependent term.
- **L4b (J-AV-high, or its failure).** Compute the `S^-7/2` term of `S F(0)` on the critical
  shot. Either it vanishes on `{Q_2 = 0}` (then go on to `S^-4`), or it gives a phase-dependent
  equation (then redo section 7 with the phase as a fourth coordinate).
- **L4c (heights).** For a rational start with rational `|q|`, bound the denominator of
  `Q_l(d)` by a power of the heights of `(s, A, N)`. Then compute or bound `m8`.
