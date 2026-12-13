# G5-P2. Equality at the threshold is an exact value of an infinite-time tidal-work integral

Serves node P2 of `LEAF_B.md`, gap 5 of the round 1 index. Kind: reduction.
Status: **proved-conditional, for a corrected statement (section 0).** Every step is
shown by hand or by program, except the three named sorries. They are Theorem A of
[p2-equality-is-stable-manifold](p2-equality-is-stable-manifold.md) (rests on H16, note 16, a hand
proof that needs review), the tidal bounds of [r1](r1-parabolic-asymptotics.md), and the
calculus of section 3.
Exact algebra: [the program](r2-g5-p2-equality-as-exact-energy-integral.chem.py)
(13 theorems, 10 checked, 3 named sorries).

## Joins by reading, and sources

- `p2-equality-is-stable-manifold.md` sections 0 to 4, 6.1, 7: **read.** H16, Theorem A, the
  one-line proof of Proposition D (here made explicit).
- `r1-parabolic-asymptotics.md` sections 2 to 6: **read.** Bounds (2.1), (2.3), (3.1), (3.2),
  (4.1), (5.1), (5.2). I use them with my own constants, listed in section 1.
- **J1.** H16 and Theorem A (hand proof of note 16, needs review). Not checked.
- **J2.** r1 replaced its hypotheses (NOHIT, nearest pair) by H16 (a): on the exterior R >= S the
  inner pair stays in r <= a and |h| <= H. This is hypothesis (H) below. Same join as J2 of the
  P2 file. Not checked.
- **J3.** The Taylor bounds (2.1) and (2.3) of r1 (join J1 there). Hand. Not checked.
- **J4.** The change of variable `dt = dR/R'` in improper integrals, and the limit of `F` in
  the escape case (section 3). Hand calculus, named sorry.
- **J5.** The plane. The program checks planar components. The three-dimensional identities
  (section 2) are the same computation with dot products. Hand.
- No outside source was read. Chazy, Marchal-Saari, McGehee are not used.
- No float run is used anywhere. Every constant is exact.

## 0. The statement as posed, and what is corrected

As posed: for x on Sigma with E < 0, put `F = R'^2 + |h|^2/R^2 - 2K/R` and let `e_in(t)` be
the inner Kepler energy. (a) `F -> 0` and `e_in(inf)` exists (r1 (6.2)); (b) `Delta = 0` iff
`F(0) = -int_0^inf F'`, with `F' = O(R^-4)`; equivalently `e_in(inf) = E` after bookkeeping;
(c) `F(0)` is rational for a rational start.

What is true, and what changes:

1. **(a) is a consequence of Delta = 0, not a fact about all of Sigma.** `F -> 0` holds on the
   critical shot (R to infinity, R' to 0, h bounded). It is nearly free there. The citation for
   the inner energy limit is r1 **(5.2)**, not (6.2). (6.2) is about the spin `s` and the Laplace
   vector `A`. The limit of `e_in` needs only (5.2).
2. **(b) needs "the orbit stays in R >= S" on the right side.** The integral `int_0^inf` is
   defined only if the orbit stays in the exterior, where `F'` is bounded. With that clause
   the equivalence is true (Theorem 1). Without it, Delta < 0 orbits return to R = S in finite
   time (Theorem A) and what happens later is the global question GL, not settled.
3. **The rate `O(R^-4)` is true but not the best bound proved here.** On the critical shot
   `F' = O(R^-9/2) = O(t^-3)`, and `F(t) = O(R^-3)`. Explicit constants in Theorem 2. No lower
   bound is shown, so the exponents are bounds and not shown to be the true rates.
4. **On the other side of the equality there is a number, not a mystery.** For Delta >= 0 the
   quantity `I(x) = F(0) + int_0^inf F'` equals `vinf^2 >= 0`, where `vinf = lim R'`. So Delta = 0
   is the vanishing of a nonnegative quantity. Equality is a minimum, never a crossing. That is
   why a sign test cannot reach it (section 5).
5. **(c) holds with one proviso.** `F(0)` is rational if the start is rational and `R = S` is
   rational. If `S` is irrational (rational start, `S^2` rational) then `F(0)` lies in `Q + Q S`.

## 1. Setting, hypothesis (H), constants

Positive masses, G = 1, `m = m1 + m2`, `K = m + m3`, `n = m1 m2/m`, `f = m m3/K`,
`P = m1 m2 + m1 m3 + m2 m3`, `kappa = m`. Jacobi coordinates `q, u = q'` (inner),
`Y, V = Y'` (outer), `R = |Y|`, `h = Y x V`, `r = |q|`. The section is `R = S`, with
`V = v e + b/S` (`b` perpendicular to `e = Y/R`), so `|h| = |b|` there.

**(H)** (this is H16 (a) in the form r1 needs; join J2). Along the orbit, as long as `R >= S`:
`r <= a` for a constant `a`, and `|h| <= H`. Put

    C_W = 48 K a^2,    c2 = H^2 + C_W,
    S >= S* = max(1, 2a, 2 c2 / K).

Then (r1 (2.1), (3.1)): with `W := Y'' + K Y/R^3`,

    |W| <= C_W R^-4,      R'' <= -K/(2R^2) < 0      for R >= S.        (1.1)

Theorem A (J1): for Delta < 0 the orbit returns to R = S in finite time; for Delta > 0, R'
decreases to a limit `vinf > 0`; for Delta = 0 the orbit stays in R >= S, R to infinity,
R' to 0. Write `tau(x)` for the first return time to R = S (`tau = inf` for Delta >= 0).
On the critical shot r1 (3.2) gives, for R >= S,

    3K/(2R) <= R'^2 <= 5K/(2R),      R' > 0.                         (1.2)

## 2. Two exact identities

**Identity 1 (outer energy).** `F = |V|^2 - 2K/R = R'^2 + |h|^2/R^2 - 2K/R` (in the plane
`|V|^2 = R'^2 + h^2/R^2`; in space `|V|^2 = R'^2 + |h|^2/R^2` as well, for `h = Y x V`).
It is twice the outer Kepler energy `eps` per reduced mass. With `Y'' = -K Y/R^3 + W` and
`R' = Y.V/R`:

    F' = 2 V.Y'' + 2K R'/R^2 = 2 V.W.                               (2.1)

The Kepler part cancels exactly. So `F` changes only by the tidal power `2 V.W` on the outer
orbit. (Program: `the_outer_energy_changes_only_by_tidal_power`.) This also shows that the
form `F' = 2R'w + 2hh'/R^2` of the P2 file is the same quantity written in polar parts.

**Identity 2 (inner energy).** With `q'' = -kappa q/r^3 + U` and `n kappa = m1 m2`,
`E_in = n|u|^2/2 - m1 m2/r` has `E_in' = n u.U`. (Program.) The Kepler part cancels.

**Bookkeeping.** r1 (2.4): `E = E_in + f eps - Phi` at every time, where `Phi` is the tidal
potential `m3 (m1/rho13 + m2/rho23) - m3 m/R`. With `eps = F/2`:

    E_in(t) = E - (f/2) F(t) + Phi(t),     |Phi| <= 8 m m3 a^2 R^-3.     (2.2)

(Program: the identity for `E_in(inf) - E_in(0)` and for the defect.) Differentiating (2.2):
`n u.U = -(f/2) F' + Phi'`. This is the same fact as Identity 1, seen from the inner side. The two
integrals are not independent: the inner work `n int u.U` equals `-(f/2) int F' - Phi(0)` when
`Phi(inf) = 0`. Section 5 uses this.

## 3. The integrand and its tail, with constants

**Theorem 2** (conditional on H16, (H), J1 to J4). Let x be on the section, `S >= S*`, with
Delta = 0. Then for all `t >= 0`, `R = R(t)`:

- (i) `|F'(t)| = 2|V.W| <= 2 sqrt(3K) C_W R^(-9/2)`.
- (ii) `|F'(t)| <= 2 sqrt(3K/S) C_W R^-4` (the stated `O(R^-4)`, weaker, uses only R >= S).
- (iii) With `R(t) >= ((9/8) sqrt(2K) t)^(2/3)` (r1 section 4, `t1 = 0`):
  `|F'(t)| <= 2 sqrt(3K) C_W min( S^(-9/2), ((9/8) sqrt(2K) t)^-3 )`. So `F'` is absolutely
  integrable, with `F' = O(t^-3)`. The stated `O(t^(-8/3))` follows and is not sharp.
- (iv) `|F(t)| = |int_t^inf F'| <= (2 sqrt 2/3) C_W R(t)^-3 = 32 sqrt(2) K a^2 R(t)^-3`.
- (v) In particular `|F(0)| <= 32 sqrt(2) K a^2 S^-3`.

*Proof.* (i) By (2.1), `|F'| <= 2|V||W|`. On the critical shot `|V|^2 = R'^2 + |h|^2/R^2`.
By (1.2) `R'^2 <= 5K/(2R)`. By `S >= 2c2/K >= 2H^2/K`, `H^2/R^2 <= K/(2R)`. So
`|V|^2 <= 3K/R` (program: `the_velocity_squared...`). With `|W| <= C_W R^-4` this is (i).
(ii) `|V|^2 <= 3K/R <= 3K/S`. (iii) Insert the time law. For R: `g = R^(3/2)` has
`g' >= (3/4) A0`, `A0 = (3/2) sqrt(2K)` (r1 (4.1) and the "loses a quarter" step, checked in r1's
program), so `R^(9/2) >= ((3/4)A0 t)^3`, and `(3/4) A0 = (9/8) sqrt(2K)`.
(iv) `F` has a limit 0 at infinity: `F = R'^2 + |h|^2/R^2 - 2K/R` with `R' -> 0`, `|h| <= H`,
`R -> infinity`. So `F(t) = -int_t^inf F'` (the integral converges by (i)). Change variable
`dt = dR/R'` (J4) and use `1/R' <= sqrt(2R/(3K))` from (1.2):

    int_t^inf |F'| dt <= int_R^inf 2 sqrt(3K) C_W rho^(-9/2) sqrt(2 rho/(3K)) d rho
                       = 2 sqrt 2 C_W int_R^inf rho^-4 d rho = (2 sqrt 2/3) C_W R^-3.

The constants multiply as in the program (`the_constants_in_the_integrand_bound...`,
`two_root_two_over_three_times_48...`). (v) is (iv) at `t = 0`, where `R = S`. QED

**What this adds to r1 and to the P2 file.** r1 (5.1) gives `|F| <= (c2 + H^2)/R^2`. The bound
(iv) is better by one power of R: the leading `h^2/R^2` pieces of `theta` and of `h^2/R^2` in
`F = theta + h^2/R^2` cancel. It also gives Proposition D with a constant (corollary below).

**Corollary D (explicit).** With `F(0) = v^2 + |b|^2/S^2 - 2K/S` (program,
`f_at_the_section...`), on Sigma:

    | v*^2 - (2K/S - |b|^2/S^2) | <= 32 sqrt(2) K a^2 S^-3.

This is the P2 file's `v*^2 = 2K/S - |b|^2/S^2 + O(S^-3)` with the constant written out.

**Theorem 3 (escape side).** Assume H16, (H) and Delta > 0, `S >= S*`. Then `R'` decreases to
`vinf > 0`, `R(t) >= S + vinf t`, `|V|^2 <= v^2 + H^2/S^2`, and

    int_0^inf |F'| dt <= 2 sqrt(v^2 + H^2/S^2) C_W int_0^inf (S + vinf t)^-4 dt
                       = 2 sqrt(v^2 + H^2/S^2) C_W / (3 vinf S^3) < infinity.

The bound `R' <= v` is monotonicity from `R'' < 0` (1.1). `F(inf) = vinf^2` since
`|h|^2/R^2 -> 0`, `2K/R -> 0`. (J1, J4.) The constant blows up as `vinf -> 0`, as it must.

## 4. The equivalence

**Theorem 1.** Assume H16, (H), J1 to J4, `S >= S*`. For x on the section define

    I(x) := F(0) + int_0^tau F'(t) dt     (tau = tau(x) in (0, inf]).

(a) If Delta(x) >= 0 then `tau = inf`, the integral converges absolutely, `F(t)` has a limit,
and `I(x) = vinf(x)^2 >= 0`, with `vinf = 0` iff Delta = 0.
(b) **Delta = 0 iff [tau = inf and I(x) = 0].** I.e. iff the orbit stays in R >= S and
`F(0) = -int_0^inf F'`.
(c) For Delta >= 0 the inner energy limit exists and `E - E_in(inf) = (f/2) vinf^2 = (f/2) I(x)`.
So Delta = 0 iff [tau = inf and `E_in(inf) = E`]. For Delta = 0 the equation `E_in(inf) = E`
holds automatically.
(d) For Delta < 0, `tau < inf`, and `F(0) + int_0^tau F' = F(tau)`, the outer energy at return.

*Proof.* (a) Delta >= 0 gives `tau = inf` by Theorem A. Delta = 0: Theorem 2 shows
absolute integrability and `F(inf) = 0`, so `I = 0 = vinf^2`. Delta > 0: Theorem 3.
In both, `I = F(0) + (F(inf) - F(0)) = F(inf)`, using `F' = 2V.W` is the derivative of F and
that the improper integral equals the limit. `F(inf) = vinf^2`.
(b) Forward: (a). Backward: `tau = inf` rules out Delta < 0 by Theorem A. Then (a) gives
`I = vinf^2`, so `I = 0` forces `vinf = 0`. Theorem A says Delta > 0 has `vinf > 0`. So Delta = 0.
(c) By (2.2), `E_in(t) = E - (f/2)F(t) + Phi(t)`. As `t -> inf`, `F -> vinf^2` and
`Phi -> 0` (`|Phi| <= 8 m m3 a^2 R^-3`). So the limit exists and the defect is `(f/2) vinf^2`.
(Program: `the_limit_inner_energy_defect...`.) The reverse implication is (b) with the defect.
(d) `F(tau) - F(0) = int_0^tau F'` exactly (finite interval, F is C^1). QED

Notes. (c) is why "after the bookkeeping of the outer term and the tidal potential" is the
right phrase: `E_in(inf) - E_in(0) = (f/2) F(0) - Phi(0)` on Delta = 0 (program). The inner
integral `n int u.U` has the same value `(f/2) F(0) - Phi(0)`. So the condition is the same
whether it is read on the outer or the inner side.

The clause `tau = inf` cannot be dropped in (b). If it is, a Delta < 0 orbit with
`F(tau) = 0` (outer Kepler energy zero at the return, heading inward) satisfies the integral
equation on `[0, tau]` with no connection to Delta = 0. That is a point of the section, not
excluded here.

## 5. Rationality, and what this says about certificates

**(c) of the statement.** On the section `Y = S e`, `V = v e + (beta/S) e_perp`, `|beta| = |b|`:

    F(0) = v^2 + |b|^2/S^2 - 2K/S.

(Program: `f_at_the_section...`.) If the start has rational positions and velocities and
rational masses, then `|V|^2` and `K` are rational and `F(0)` is rational iff `S = R` is. If
`S^2` is rational and `S` is not, `F(0)` lies in the field `Q(S)`, of degree at most 2.
So for a rational start with `S` rational, the equality `Delta = 0` reads

    - int_0^inf 2 V.W dt = a given rational number,                 (5.1)

with the integrand an explicit algebraic function of the orbit, and the orbit not in closed form.

**Consequences, each stated with what it uses.**

1. **Equality is a minimum.** On `{tau = inf}`, `I = vinf^2 >= 0`. A bracket `|I(x) - r| <= eps`
   proves `vinf^2 <= eps + r` at best. It cannot prove `I = 0`. This repeats, from the energy side,
   the topological reason of [r2-g5-p2-no-open-certificate-for-equality]
   (r2-g5-p2-no-open-certificate-for-equality.md). It gives no new impossibility. It says what
   a certificate would have to be: an exact value of the infinite-time integral (5.1).

2. **A finite-time necessary test, from (iv).** If Delta = 0 then for every
   `T` with the orbit in `R >= S` up to T: `|F(T)| <= (2 sqrt 2/3) C_W R(T)^-3`. Its
   contrapositive refutes Delta = 0 at a finite time, by an open condition. Its soundness
   rests on H16 and (H) for the whole future of a Delta = 0 orbit (a hypothesis on the data
   family, J1 and J2), not on anything checked on [0, T]; it also needs `S >= S*`, which uses `H`. For Delta > 0, `F(T) -> vinf^2 > 0` while the bound tends to 0, so the test fires
   in finite time on every escaping orbit. For Delta < 0 the orbit returns. So every
   Delta != 0 orbit has a finite-time open certificate of `Delta != 0`. Equality has none.
   (Same shape as the no-open-certificate leaf. Here with explicit constants.)

3. **Structure is needed, and the energy identity says where not to look.** Identity 1 plus
   (2.2) show that the outer integral (5.1) and the inner work `n int u.U` are the same number up
   to the factor `-f/2` and the term `Phi(0)`: `n int u.U = -(f/2) int F' - Phi(0)`. An "extra" energy-type integral (conserved total energy) gives no new equation:
   it has already been used to rewrite one as the other. A proof of (5.1) from structure would
   need an additional invariant of the orbit (a symmetry, a second first integral, an
   exact reduction of the tidal term) that makes `int V.W` computable. In the generic
   three-body flow none is known here. That is a statement about the tools in this repo, not a
   theorem that none exists.

## 6. What is not claimed

- That Delta = 0 occurs at any rational start (T3 of `LEAF_B.md`). Nothing here says it does not.
- Anything for Delta < 0 after the return. GL is open.
- Sharpness of the constants. They come from crude Taylor bounds (r1 J1). `32 sqrt 2` is an
  upper bound of the method, not a computed value.
- Space. The identities (2.1) and `E_in' = n u.U` are dot-product identities and hold in R^3
  as well. The program checks the plane. This is join J5, by hand.
- H16 itself. If note 16 fails, Theorems 2 and 3 and part (a) of Theorem 1 fall. The identities
  of section 2 do not depend on it.

## 7. What the program checks, and the sorries

Checked (10): `F' = 2V.W`; `E_in' = n u.U`; the bookkeeping identity for `E_in(inf) - E_in(0)`;
the defect `E - E_in(inf) = (f/2) F(inf)` and both directions of the iff; `F(0)` on the
section; `|V|^2 <= 3K/R`; the constant product `8 C^2/R^8`; `32 sqrt 2` squared; an
antiderivative identity for `rho^-4`; the rational-`F(0)` algebra.

Named sorries (3): `the_sign_dichotomy_for_the_exterior_flow` (Theorem A, H16, J1);
`the_tidal_remainder_bounds_on_the_exterior` ((1.1), (1.2), (2.2): r1, J2, J3);
`the_limits_and_the_tail_integral_of_the_power_bound` (J4).

`uv run chemlean --sorries three_bodies/leaves/r2-g5-p2-equality-as-exact-energy-integral.chem.py`
lists exactly these three. The repo-wide `--sorries` on `general_theorem.chem.py` is not run
here, and nothing in this file changes it.

## 8. Verdict

| Piece | Verdict |
| --- | --- |
| (a) `F -> 0`, `e_in(inf)` exists | True on Delta = 0, free there. Citation is r1 (5.2). |
| (b) equality iff `F(0) = -int F'` | True with the clause "stays in R >= S" (Theorem 1). |
| `F' = O(R^-4)` | True. The bound proved is `R^(-9/2) = t^-3`, constants in Theorem 2. That it is the true rate is not shown. |
| `e_in(inf) = E` equivalent | True given `tau = inf`; `E - E_in(inf) = (f/2) I`. |
| (c) rational `F(0)` | True for rational `S`; else in `Q(S)`. |
| Why only structure certifies | `I = vinf^2` is a minimum, and no open test reaches a minimum. |
