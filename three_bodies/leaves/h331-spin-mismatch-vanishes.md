# h331. The scaled spin mismatch vanishes (H33)

Status: **proved conditional on three joins made by reading** (J1 to J3
below). The analytic step, including unbounded v and wrapping of the
angle, is shown in full. The statement in note 184 is correct as it
stands, but its window and its use of the lift must be spelled out.
Section 5 says what.

## Joins made by reading (no program checks these)

* J1. The two rate laws of [note 183](../notes/183-b-polar-torque.md) (2):
  `D0 C = O(p^4)` and `D0 phi = C - sigma p + O(p^3)`, with `D0` the
  section increment divided by `Delta = 2 pi a0 p^3`. Both are hand
  arguments in note 183 and are used here as given. They need
  `c = O(p)`, `|b| = O(p^2)`, bounded `|A|` away from zero, and
  bounded `T(u1,u2,X,Y1)`.
* J2. `c = O(p)` and the orientation `c -> 0` ([note 184](../notes/184-b-polar-band.md)
  sec 2, paragraphs 2 and 3). Hand argument there.
* J3. On a window of fixed length (in `s = p^2 tau`, see below) the
  angle `phi` lies within `eps` of `pi Z` at every section, with
  `eps < pi/2` small. This is the alignment part of (1) in note 184
  sec 2: `k` approaches the line of `A`, so `phi -> 0 or pi mod 2 pi`.
  It is taken as the hypothesis, not proved here.

Sources. I read notes 183 sec 1 and 2 and 184 sec 2 in this
repository. No outside paper is used. Nothing here rests on a quoted
source. The wrapping question is my own reading and is settled below
by hand. A float run was not used.

## 1. What is claimed

Fix the band and the diagonal choice of note 184 sec 2. Let
`v = (C - sigma p)/p^2`. Time: section `n` has `tau_n = n Delta`;
put `s = p^2 tau`. A **window** is a set of consecutive sections whose
`s` range has length at least `lambda`, with `lambda > 0` fixed
(note 184 asks for length one). Hypothesis J3 holds on it.

**Claim.** There are constants `M, c1, eps0 > 0` (from J1, J2 only) and
`p0` such that for `eps <= eps0`, `p <= p0` and every section in a
window of `s`-length at least `lambda`,

    v^2  <=  8 M eps + 2 M c1 lambda p        (section 4, lam = lambda/2).

So `v -> 0` uniformly as `eps -> 0` and `p -> 0`. No bound on `v` is
assumed in advance.

## 2. What J1 and J2 give about v, with no a priori bound

Algebra from the definition of C: `|L|^2 = |s|^2 + 2 rho s.h + rho^2 H^2`,
so

    C = (|s|^2 - 1)/(2 rho H) + |s| c.

With `|s| = I sqrt(1-|b|^2) = 1 + O(p^2)` and `H ~ 1/p`, the first
term is `O(p^3)` and so `C = c (1 + O(p^2)) + O(p^3)`. By J2,
`C = O(p)`, hence

    |v| = |C - sigma p| / p^2 = O(1/p).                          (a)

This is all that is known of `v` in advance. It is **not** bounded.
(The phrase "use bounded v" in note 183 sec 2 is not available here.)

The slope of v. From J1, `D0 v = D0 C / p^2 = O(p^2)`: the constant
does not depend on `v`, since J1 needs only `c = O(p)`. Summing over
sections `n .. n+m`, whose `tau` length is `m Delta`:

    |v_{n+m} - v_n| <= M p^2 m Delta = M (s_{n+m} - s_n).        (b)

So `v` is **Lipschitz in s with constant M**.

The slope of phi. By J1, `phi_{n+1} - phi_n = Delta (p^2 v_n + O(p^3))`,
that is, in `s`,

    phi_{n+m} - phi_n = sum Delta p^2 v_j + E,   |E| <= c1 p (s_{n+m} - s_n).   (c)

Indeed `Delta p^3 / p^2 = Delta p` per unit of `p^2 Delta` in `s`.
Here `phi` means the **lift**, defined by summing increments.

## 3. The lift, and why wrapping does not hurt

`phi` is only an argument mod `2 pi`. By (a) and J1 each increment is

    |phi_{n+1} - phi_n| <= Delta (p^2 O(1/p) + O(p^3)) = O(p^4),

far less than `pi - 2 eps`. So reading the increment as the number in
`(-pi, pi]` is unambiguous, and the lift is defined section by section
by adding increments. (This is the lift in which J1 is a statement.)

Two consequences.

1. The neighbourhoods `|phi - j pi| <= eps` for different `j` are at
   distance `pi - 2 eps` from each other. A step of size `O(p^4)`
   cannot jump between them. By J3 (taken mod `2 pi`, then lifted) the
   lifted `phi` stays within `eps` of **one** fixed `j pi` on the
   whole window. Hence the total travel on any sub-window is at most
   `2 eps`.
2. Therefore wrapping by multiples of `2 pi` cannot occur on a window
   where J3 holds. If `v` were huge, `phi` would wrap, and that
   contradicts J3 through consequence 1. The argument below makes this
   quantitative, with no appeal to `|v| = O(1)`.

## 4. The argument

Take a section `s0` in the window and put `V = |v(s0)|`. Suppose
`V > 0`. The window has `s`-length `>= lambda`, so one side of `s0` has
length at least `lambda/2`. Let `lam = lambda/2`. Go to that side.
Let `l = min(lam, V/(2M))`.

On `[s0, s0 + l]`, by (b): `|v| >= V - M l >= V/2`, and `v` has the
sign of `v(s0)` (since `M l <= V/2 < V`). By (c) and consequence 1
of section 3:

    2 eps  >=  |travel of phi|  >=  l V/2 - c1 p l  >=  l V/2 - c1 p lam.  (d)

Case A: `V <= 2 M lam`. Then `l = V/(2M)`, and (d) reads
`V^2/(4M) - c1 p lam <= 2 eps`, so

    V^2 <= 8 M eps + 4 M c1 lam p.

Case B: `V > 2 M lam`. Then `l = lam` and (d) reads
`lam V/2 - c1 p lam <= 2 eps`, so

    V <= 4 eps/lam + 2 c1 p.

For `eps` and `p` small enough, `4 eps/lam + 2 c1 p < 2 M lam`, so
Case B is impossible. Only Case A is left. This is the claim. In case `lambda = 1`,
`lam = 1/2`, and (d) is "phi moves by at least `V^2/(4M)` minus
`O(p)`", which is the "at least eps^2/M" of the request, up to the
constant 4 and the `O(p)` error. Then `v -> 0` as `eps, p -> 0`.

The scalar steps of case A and B (`V - Ml = V/2`, travel
`V^2/(4M)`, and the resulting inequalities) are checked in
[chemlean](h331-spin-mismatch-vanishes.chem.py) (6 theorems, no
`sorry`). The first four are the case `lam = 1/2` (`lambda = 1`); the
last two are for any `lam > 0`. They rest on stated assumptions only,
as chemlean reports. The inequality chain (b), (c), (d) is by hand.

Granularity. Sections are `p^2 Delta = O(p^5)` apart in `s`, so the
sums in (c) and (d) lose at most one section: travel is at least
`(V/2)(l - p^2 Delta) - c1 p l`. If `l < p^2 Delta` there is no
section to use, but then `V <= 2M p^2 Delta` and `V^2` is below any
fixed bound. This changes the constants by `O(p^5)` only and does not
alter the claim.

## 5. What was wrong or unclear in note 184

* "Uniform convergence of phi to a fixed alignment implies v -> 0"
  is true. The gap felt in the request is real but closes by the
  lift argument of section 3 plus Case B of section 4. The case of
  large v is not an extra case to exclude by a priori bounds: it is
  excluded by the same slope argument, since Lipschitz `v` that is
  large on a half window moves `phi` by more than `2 eps`.
* "No bounded v is used" is right in effect, but the reason is
  (a), (b): `c = O(p)` gives `v = O(1/p)` and the slope bound on `v`
  does not need `v` bounded.
* The window must be of length one **in `s = p^2 tau`**, that is, of
  secular length `p^-2`. On a window of length one in `tau` the
  travel of `phi` is `O(p^2)` and the argument gives nothing.
  Note 184 says "time p^2 tau over an interval of length one". I
  read that as the `s` window. The traverse is long enough: note 184
  sec 1 gives per-circuit changes `O(p^N)` for every `N`, and sec 2
  discards only polynomial buffers.
* At the two ends of a traverse only the inside half-window exists.
  The argument needs just one side, so it covers every section at
  `s`-distance `>= lambda/2` from the traverse ends on at least one
  side. Sections nearer than that to both ends do not occur if the
  traverse has `s`-length `>= lambda`.
* The definition `v = (C - sigma p)/p^2` and `c = sigma p + p^2 v +
  O(p^3)` of note 183 sec 2 is stated "for bounded v". It is used here
  only in the form `C = c(1+O(p^2)) + O(p^3)`, which holds exactly by
  algebra (section 2), so no bound on `v` enters.

## 6. What remains

Nothing in the analytic step. Remaining are the joins:

* J1: the two rate laws. Hand in note 183 (derivative counts and
  the circuit averages of `T`).
* J2: `c = O(p)`. Hand in note 184 sec 2.
* J3: alignment `phi -> pi Z` uniformly on the window. Hand in note 184
  sec 2 (rotation argument with multipliers `(1-5c^2)/4` and
  `(11-15c^2)/4`).

`--sorries` on the chem file lists no sorry. This leaf does not touch
`general_theorem.chem.py` and was not rerun there. A float run is not
used anywhere in this leaf.
