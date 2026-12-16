# P2. Equality at the threshold is the zero of a C^1 function on the section

Serves node P2 of `LEAF_B.md`. Kind: textbook, but see section 0.
Status: **proved-conditional, for the corrected statement (section 0).**
It rests on hypothesis H16 (note 16, a hand proof that needs review) and on the
hand joins J1 to J9 below. Real-analyticity (AN) and the global reading (GL)
are not shown. They are named sorries and the corrected statement does not use
them.
Exact algebra: [the program](p2-equality-is-stable-manifold.totum.py)
(21 theorems, 19 checked, 2 named sorries: AN and GL).

What is new against the previous attempt (which stopped at "reduced"):
the planned route to Sublemma V cannot work (section 5.1). The missing idea is
one step of averaging over the inner Kepler circle action (section 5.2). With it,
V holds. C^1 then follows from a read-out by the outer Kepler energy (section 6).
Note 16 section 9 already gave a Lipschitz bound for v*, which the previous
attempt had missed.

## Joins by reading, and sources

- Note 16, sections 1 to 4, 6 and 9: **read.** A hand proof; its header says it
  needs review. Its conclusions are hypothesis **H16** (section 1). Section 9
  (Lipschitz bound) is H16 (f). Section 3 there already compares shots along the
  inner circle action, the same device as section 5.2 here.
- [r1](r1-parabolic-asymptotics.md) sections 3, 4 and 6, (3.2), (4.1), (6.1),
  (6.2): **read.** Used for convergence to N and for the time law.
- Chazy 1922, Marchal-Saari 1976, McGehee 1974, Robinson, Fenichel,
  Baldoma-Fontich-Martin (parabolic invariant manifolds), Guardia-Martin-Paradela-Seara
  2022 (arXiv 2207.14351): **not read.** Named only as where the classical picture
  and the analytic question live. Nothing here rests on them.
- Hand joins, no program checks them:
  - (J1) topology of the outcome sets (section 2);
  - (J2) r1 (3.2) and (6.2) on the critical shot, with H16 in place of r1's hypotheses;
  - (J3) the slow-fast form of the equations (section 3);
  - (J4) the integrations behind Proposition D (section 7);
  - (J5) the circle action Psi is smooth and free on the family, and (b, theta) are
    smooth local coordinates (section 5.2);
  - (J6) the size bounds of the averaged vector field and its first two derivatives
    (sections 5.2, 6.3), read off the quadrupole expansion;
  - (J7) the bootstrap that closes the weighted first-variation bound (section 5.3);
  - (J8) the implicit-function step and the Cauchy argument for v_T (section 6);
  - (J9) the second-variation bounds by variation of constants (section 6.3).
- The program checks: the blow-up algebra, the averaging identity, the energy
  identity for F, the Green function exponents, and every exponent table used in
  sections 5 and 6. It does not check that these tables list every term (J6).
- No float run is used. All constants are uncomputed; "C" is a constant that
  depends only on the masses and the compact family.

## 0. The statement as posed, and the corrected statement

What is wrong as posed (unchanged from the previous attempt, checked again):

1. **The inner phase is fast.** With dt = R^(3/2) ds the mean anomaly obeys
   dM/ds = nu x^-3, unbounded at x = 0 (program). So "inner Kepler data free" is
   not a set of equilibria of a smooth field. The invariant set N is a family of
   circles (phase free), and the system is slow-fast.
2. **Local, not global.** "Delta = 0 exactly on W^s" holds for the local stable
   set (orbit stays in R >= S). For the global set, see Proposition E: it adds
   preimages of {Delta = 0} under return maps, and whether they are empty is open
   (sorry GL).
3. **The energy level is not the frame.** The energy varies along the graph. At
   fixed other data dE/dv = f v > 0, so a fixed energy level is also a graph.
4. **Analyticity is not supported here.** Not shown, not refuted (sorry AN).
5. **No arithmetic.** A C^1 hypersurface can contain rational points. Nothing here
   says a rational start avoids it (LEAF_B, T3).

**Corrected statement (proved here, conditional on H16 and J1 to J9).** There is
S0 so that for S >= S0 and data d in the compact family of note 16:

- (i) Delta(d, v) = v - v*(d; S) is negative exactly for turns, positive exactly
  for fast escapes, and zero exactly for the local stable set W^s_loc(N)
  (Theorems A, B).
- (ii) v* is C^1 in (d, S). So {Delta = 0} is a C^1 hypersurface of the section,
  of codimension one, closed, nowhere dense, null (Theorem C1).
- (iii) Along the critical shot the inner first variations grow at most like
  C (1 + t) (Sublemma V), and R ~ (9K/2)^(1/3) t^(2/3) (r1).

## 1. Setting, and the hypothesis H16

Positive masses, G = 1, K = 1 as in note 16 (K kept as a letter below). Jacobi
coordinates: inner y = (q, u), outer Y = R e, V. Data d = (y, e, b): y in a
compact family of Kepler states (energy negative and bounded away from 0, spin
bounded away from 0), e a unit vector, b perpendicular to e and bounded. At R = S,
V = v e + b/S, v in [0, 3/sqrt(S)]. Outer spin h = Y x V, |h| = |b| at the section.

**H16** (note 16; hand proof, needs review). There is S0 so that for S >= S0:

- (a) On an unresolved ascent (R' >= 0, R'^2 <= 4/R) the inner state stays in a
  fixed compact family, r <= a, |h| <= H, and -2/R^2 <= R'' <= -1/(2R^2).
  (Note 16 section 2 states these bounds for the exterior R >= S through note 15,
  not only on ascent. Theorem A uses them on the fast-escape branch and after a
  turn, so that reading is the one assumed. That is part of H16, not shown here.)
- (b) Strict turn and fast escape (R'^2 > 4/R on ascent) are open in v. Speed 0
  turns; speed 3/sqrt(S) escapes fast.
- (c) Two distinct speeds are never both unresolved forever.
- (d) An unresolved-forever shot has R to infinity, R' to 0, R'^2 >= 1/R.
- (e) The unique such speed v*(d; S) is continuous in (d, S).
- (f) (Section 9 of note 16.) v* is Lipschitz in d after aligning directions:
  |Delta v*| <= N d0 + 10 p0.

## 2. The graph and the sign (Theorem A)

**Theorem A.** Assume H16. For S >= S0 and each d: the turn set is [0, v*), the
fast-escape set is (v*, vmax], and v* is the only speed with R to infinity and
R' to 0 that stays in R >= S. So Delta < 0 means return, Delta > 0 means escape
with speed to spare, Delta = 0 means W^s_loc.

*Proof* (J1). Turn set T and escape set F are open, disjoint, 0 in T and vmax in
F (H16 (b)). By (c) the rest C has at most one point; by connectedness of
[0, vmax] it has exactly one, v*. Each of the two pieces of [0, vmax] minus {v*} is
connected and covered by the disjoint open T and F, so T = [0, v*), F = (v*, vmax].
By (d), 1/sqrt(S) <= v* < 3/sqrt(S). After a strict turn R'' <= -1/(2R^2) keeps
R' < 0 and R falls back to S in finite time. In F, R'^2 - 4/R is nondecreasing on
ascent (lower bound in (a)), so R' has a positive limit. An orbit that stays in
R >= S with R' to 0 is neither, so v = v*. QED

## 3. The stable manifold of N (Theorem B)

Put x = R^(-1/2), y = R^(1/2) R' and ds = dt / R^(3/2). The program checks

    x' = -x y / 2,     y' = y^2/2 - K + h^2 x^2 + c x^4,     e' = O(|h| x).

**Slow-fast form (J3).** The inner state is (b, theta): b are slow Kepler elements
(spin s and Laplace vector A), theta the phase (section 5.2). In s-time the slow
variables (b, h) move at rate x^3, the phase at rate nu x^-3. The set

    N = { x = 0, y = sqrt(2K) },  (e, h, b) free, theta free,

is invariant, foliated by phase circles. The saddle part has rates -sqrt(K/2)
in x and +sqrt(2K) in y (program). W^s_loc(N): orbits with R >= S for all t >= 0
and x to 0, y to sqrt(2K).

**Theorem B.** Assume H16. On the section family W^s_loc(N) = {Delta = 0}. Along
such an orbit (e, h, b) converge, x ~ t^(-1/3), and theta does not converge.

*Proof.* If x to 0 and y to sqrt(2K) then R to infinity and R' = x y to 0, so
v = v* by Theorem A. Conversely at v = v*, H16 (a), (d) give the inputs of r1
(J2): |R R'^2 - 2K| <= c2/R, so y to sqrt(2K). By r1 (6.2) s and A converge at
rate R^(-3/2); e turns at rate |h|/R^2, integrable since R^2 ~ t^(4/3); the phase
runs at rate nu bounded below. QED

## 4. What Theorems A and B give P2

The set {Delta = 0} is the graph of v* over the data. By H16 (e) it is closed,
nowhere dense and null. By Theorem C1 below it is a C^1 hypersurface. A crossing
with R' = v* is the final parabolic departure. A narrow bracket on v* still cannot
certify equality; that is node P2's real problem and is arithmetic (T3).

## 5. Sublemma V: first variations grow at most linearly

### 5.1 Why the previous route fails

The plan was: Duhamel over the linearised Kepler flow (norm <= C (1 + t - s)),
tidal coupling |B| ~ R^-3, Gronwall on m = |dy| / (1 + t). This gives

    m(t) <= C0 + C int_0^t (1 + s) |B(s)| m(s) ds.

Let tau = t + t0 with R^(3/2) ~ A0 tau, A0 = (3/2) sqrt(2K), t0 = S^(3/2)/A0
(r1 (4.1)). Then (1 + s) |B(s)| ~ s tau^-2, exponent -1 (program). The integral
is a logarithm, and Gronwall gives m <= C0 (tau/t0)^kappa with kappa a fixed
multiple of the tidal and shear constants. Kappa does not shrink as S grows. So the
route proves only |dy| <= C t^(1 + kappa). It cannot give C (1 + t).

The log is not an artefact of a crude bound on the size of B. It comes from the
term (d/dtheta of the slow rate) times dtheta, with dtheta ~ t from the Kepler shear.
That term has zero mean over the phase. The fix is to use that.

### 5.2 The missing idea: one averaging step over the Kepler circle action

**Circle action (J5).** On negative-energy noncollision Kepler states the flow
Phi^t is periodic with frequency nu(H), smooth in H. Put Psi^theta(y) =
Phi^(theta / nu(H(y)))(y). This is a smooth action of the circle (period 2 pi), and
it is free where the spin s is nonzero (each orbit is an ellipse with exact period).
So the quotient B of the family is a smooth 5-manifold, with global coordinates
b = (s, A), s.A = 0. Over any small piece of B pick a smooth section sigma and write
y = Psi^theta(sigma(b)). In (b, theta) the Kepler flow is exactly

    b' = 0,      theta' = nu(b).

No Delaunay variables are used, so circular orbits (A = 0) are not singular.
Changing sigma shifts theta by a smooth function of b; bounds change by constants.

**Equations.** Add the slow outer spin h to b. The tidal potential is
R^-3 Q(q, e) + O(R^-4) for r <= a, R >= S. So

    b' = R^-3 f(b, theta, e) + r4,      theta' = nu(b) + T,
    R'' = -K/R^2 + |h|^2/R^3 + W,       e' = O(|h| / R^2),

with r4, W = O(R^-4) and T = O(R^-3), all smooth with derivatives of the same
orders (J6). Each derivative in R costs a factor 1/R.

**Averaging.** Let fbar(b, e) be the phase mean of f, and g the zero-mean phase
antiderivative of f - fbar. Put G = g / nu and

    bbar = b - R^-3 G(b, theta, e).

Then (program, exact identity)

    bbar' = R^-3 fbar(b, e) + r4 - (R^-3)' G - R^-3 G_b b' - R^-3 (f - fbar) T/nu - R^-3 G_e e'.

The terms after R^-3 fbar are of sizes R^-4, R^-4 R', R^-6, R^-6, R^-5: all
O(R^-4) (J6). So in bbar' **the phase enters only at order R^-4.** The averaging
change itself is small: R^-3 times dtheta is tau^-2 t <= tau^-1 (program).

Cross-checks by conservation laws (not needed): the total energy fixes the inner
energy up to outer and tidal terms, and the total angular momentum fixes s up to h.
Neither controls the Laplace vector A. Averaging does.

### 5.3 The bootstrap (J7)

Take any first variation (in the data d, the speed v, or S) along a shot that, on
[0, T], stays in the family of H16 (a) and has R >= c tau^(2/3). Use the weights

    |dbbar|, |dh| : 1      |dtheta| : 1 + t      |de| : (tau/t0)^(1/3)
    |dR| : tau^(4/3) t0^(-1/3)        |dR'| : (tau/t0)^(1/3)

and let n(t) be the largest weighted size up to t. Then:

- **Slow block.** Every coefficient in dbbar' times the weight it meets has tau-
  exponent below -1 (program: -2, -5/3, -4/3, -5/3, -2, -7/3). So
  |dbbar(t)| <= |dbbar(0)| + C t0^(-1/3) n(t). The phase term is -5/3 only because
  averaging pushed the phase to order R^-4; before averaging it was -1.
- **Phase.** dtheta' = nu'(b) db + O(R^-3)(...). So |dtheta| <= |dtheta(0)| +
  C t sup|db| + C n log(tau/t0). This is within the weight 1 + t with a constant
  that does not feed back (the phase feeds the slow block only with small gain).
- **Radius.** The radial variation obeys u'' = (4/9) tau^-2 u (1 + O(tau^(-2/3)))
  + forcing. Its solutions are tau^(4/3) and tau^(-1/3) (program), with Green
  function at most (3/5) tau^(4/3) sigma^(-1/3). The forcing from the phase is
  R^-4 dtheta ~ sigma^(-5/3); the Green integrand is sigma^-2 (program). So dR stays
  within its weight, with gain O(t0^(-2/3)) from the inner block.
- **Direction.** de' = O(R^-2)(dh + de) + O(R^-3) dR; the last is tau^(-2/3), so de
  grows like tau^(1/3), its weight (program).

All loops between blocks carry a gain O(t0^(-1/3)) = O(S^(-1/2)), except
slow-to-phase, which is one-way. For S >= S0 this closes: n(t) <= C n(0) for all
t <= T, with C independent of T and S.

**Sublemma V (shown, conditional on H16 and J5 to J7).** Along such a shot,
|dy(t)| <= C (|db| + |dtheta|) <= C (1 + t) |d(data, v, S)|.

It applies to the critical shot for all t >= 0, and to every shot used in
section 6.

## 6. Theorem C1: v* is C^1

### 6.1 The read-out

Let F = R'^2 + |h|^2/R^2 - 2K/R, twice the outer Kepler energy per reduced mass.
With R'' = -K/R^2 + h^2/R^3 + w (program):

    F' = 2 R' w + 2 h h' / R^2 = O(|V| R^-4) = O(tau^-3).

By total energy conservation this is the tidal power only. On the critical shot
F tends to 0. Also Q = R R'^2 - 2K = R F - h^2/R (program). So if F(T) = 0 then
|Q(t)| <= h^2/R(t) + R(t) int_t^T |F'| <= C / R(t) on [0, T]: the shot is near
parabolic on all of [0, T], hence unresolved, in the family by H16 (a), and
R >= c tau^(2/3) there (r1 (4.1)). This is the hypothesis of section 5.3.

### 6.2 The shooting roots v_T (J8)

Fix large T. Let J_T(d) = [v* - delta_T, v* + delta_T] with delta_T = C' S^(1/2)
tau_T^(-2). By V, every shot with v in J_T stays within o(1) of the critical shot
on [0, T] in the weighted norms, so section 5.3 applies to it.

- **Lower bound.** dF/dv at time T equals 2v (at time 0) plus integrals of
  first variations against F'. With v ~ S^(-1/2) ~ t0^(-1/3) and the corrections
  of order t0^(-5/3) (program), dF(T)/dv >= S^(-1/2) on J_T, uniformly in T.
- **Root.** F(T; d, v*) = -int_T^infinity F' = O(tau_T^-2). So F(T; d, .) has a
  unique zero v_T(d) in J_T, with |v_T - v*| <= C S^(1/2) tau_T^-2.
- **Continuation (not written out).** That the shots with v in J_T satisfy the
  hypotheses of 5.3 on [0, T] is a continuation argument in v from the critical
  shot (the bounds are open conditions, and V improves them). It is part of J8.
  The bound |F(t) - F(T)| <= C R(t)^-3 needs only R' >= 0 and the family, since
  int |F'| dt <= C int R^-4 dR. It does not use the time law, so 6.1 is not circular.
- **Derivative.** F(T) is a finite-time function of an analytic flow away from
  collisions, so v_T is C^1 (indeed analytic) by the implicit function theorem:
  dv_T/dd = -(dF(T)/dd) / (dF(T)/dv). The numerator is dF(0)/dd (= 2b/S^2 in the
  b-direction, 0 otherwise) plus integrals of |V| R^-4 times first variations:
  integrand tau^-2 (program), bounded uniformly in T. So |dv_T/dd| <= C S^(1/2),
  which recovers the Lipschitz bound H16 (f) by a second route.

### 6.3 Second variations (J9)

Write the second variation by variation of constants with the first-variation
propagator of section 5.3 (started at sigma, it obeys the same weighted bounds
with t0 replaced by tau(sigma)). The forcing is the second derivative of the
averaged field on two first variations. The largest forcing exponents, and the
growth they give (program):

| block | worst forcing | growth of second variation |
| --- | --- | --- |
| slow bbar, h | phase-phase of the R^-4 remainder: tau^(-2/3) | tau^(1/3) |
| phase | nu' times the slow second variation | tau^(4/3) |
| radius R | Kepler R-R term R^-4 dR^2: tau^0 | tau^2 (particular solution 9c/14 tau^2) |
| R' | | tau |
| direction e | R^-4 dR^2: tau^0 | tau |

Then d2 F(T) = d2 F(0) + int_0^T d2(F'). Against F' ~ |V| R^-4 these give
integrand exponents all below -1 except phase-phase, which is exactly -1
(program). So |d2 F(T)| <= C log T on J_T.

### 6.4 Cauchy in C^1

For T < T', F(T; d, v_T'(d)) = -I(d, v_T'(d)) with I = int_T^T' F'. Differentiate:

    dv_T'/dd = -(dF(T)/dd + dI/dd) / (dF(T)/dv + dI/dv)    at v_T',
    dv_T/dd  = -(dF(T)/dd) / (dF(T)/dv)                     at v_T.

The I terms are tails of first-variation integrals: O(T^-1). Moving the point
from v_T to v_T' costs |v_T - v_T'| sup|d2 F(T)| <= C T^-2 log T. The denominators
are >= S^(-1/2)/2. So |dv_T'/dd - dv_T/dd| <= C (T^-1 + T^-2 log T), uniformly in
d and T' > T.

**Theorem C1.** Assume H16 and J5 to J9. For S >= S0, v* is C^1 in (d, S) on the
family, with dv*/dd = lim dv_T/dd. The S-direction is one more first variation
(dR(0) = 1, db scaled by 1/S) and is treated the same way.

*Proof.* v_T to v* uniformly (section 6.2). The derivatives are uniformly Cauchy
(section 6.4) and continuous. A uniform limit of C^1 functions whose derivatives
converge uniformly is C^1. QED

So {Delta = 0} is a C^1 hypersurface of the section, the graph of v*.

**Where this stops.** The same bookkeeping for C^k needs (k+1)-st derivatives of
F(T) to be o(T^2). The phase-to-the-(k+1) term gives tau^(-3 + k + 1), whose
integral is T^(k - 1). This is o(T^2) for k <= 2 and fails from k = 3. So the
method plausibly gives C^2, not more, and is silent on analyticity. This is a limit
of the read-out (it ignores averaging of F'), not evidence that v* is less smooth.

## 7. A byproduct: the size of v* (Proposition D)

Assume H16. Then v*^2 = 2K/S - |b|^2/S^2 + O(S^-3).

*Proof* (J2, J4). On the critical shot F tends to 0 and |F(0) - F(infinity)| <=
int |F'| = O(S^-3) (section 6.1, int tau^-3 dt ~ t0^-2 ~ S^-3). And F(0) = v^2 +
|b|^2/S^2 - 2K/S. QED

This sharpens the previous attempt's proof (which used r1 (3.2) and the drift of h):
the energy identity gives it in one line.

## 8. The global stable set (Proposition E)

Let P be the map from an outward crossing of R = S with Delta < 0 to the next
outward crossing of R = S, where that exists. A parabolic escape has a last
outward crossing of R = S. If that crossing lies in the family, Theorem A applies
there, so Delta = 0 at it. Hence:

**Proposition E.** Within the set of orbits whose outward crossings of R = S all
lie in the family, the global stable set meets the section exactly in

    {Delta = 0}  union  P^-1({Delta = 0})  union  P^-2({Delta = 0})  union ...

and never meets {Delta > 0}. P is a local C^1 diffeomorphism where defined (flow
time to a transverse section), so each piece is a C^1 hypersurface or empty, and
the union is null.

So the statement "Delta vanishes exactly on W^s" is true for W^s_loc and is false
for the global W^s as soon as some P^-k({Delta = 0}), k >= 1, is non-empty. That
would be an orbit that turns, comes back, and later leaves parabolically. Physically
this is expected, but it is not shown here (sorry GL). Crossings that leave the
family (an exchange, a close approach that breaks the pair) are outside H16 and
outside this proposition.

## 9. Verdict on the statement

| Claim as given | Verdict |
| --- | --- |
| The set with R to infinity, R' to 0 is the stable manifold of N | True for W^s_loc, with N a family of phase circles (Theorem B). Global: Proposition E, open (GL). |
| N is "inner Kepler data free" as equilibria in the blow-up | Ill-posed: the phase is fast. |
| On the energy level E < 0 | Wrong frame: energy varies along the graph. |
| A graph R' = v* over the section for large S | Shown from H16 (Theorem A). |
| v* at least C^1 | **Shown**, conditional on H16 and J5 to J9 (Theorem C1). |
| v* real-analytic | Not shown, not refuted (AN). |
| Delta defined and zero exactly on W^s | Shown for W^s_loc (Theorem B). |
| R ~ (9K/2)^(1/3) t^(2/3) for P3 | In r1 (a); program checks A0^2 = 9K/2. |

## 10. What the program checks, and the sorries

`uv run totum three_bodies/leaves/p2-equality-is-stable-manifold.totum.py`:
21 theorems, 19 checked (9 under `given` assumptions), 2 resting on sorry.
`--sorries` lists exactly:

- `the_critical_speed_is_real_analytic_in_all_data` (AN);
- `a_returning_crossing_can_later_escape_parabolically` (GL).

The previous sorries V and C1 are replaced by the hand proofs of sections 5 and 6
and their exponent checks. They are hand joins (J5 to J9), not checked analysis.
All exponent arithmetic in the program is in exact fractions, through `must`, which
raises when a claim is false. An earlier version used Python floats inside `show`.
`show` returns a False bool without failing, and several of those checks were false
in floating point (for example -4 (2/3) + 1 == -5/3), so they proved nothing. They
are now real checks, and all pass.
Not run: ruff, pytest, `general_theorem.totum.py --sorries` (deferred by the task
and by the user).

## 11. What is left

1. Review of note 16 (H16). Everything rests on it.
2. Review of J5 to J9, above all J6: that the averaged field has no further term
   with the phase at order R^-3, and the listed derivative orders.
3. AN: analyticity, or a counterexample. Not needed for (i) to (iii).
4. GL: whether a returning crossing can later escape parabolically.
5. Arithmetic (T3, not this file): whether a rational start can lie on the C^1
   hypersurface Delta = 0.
