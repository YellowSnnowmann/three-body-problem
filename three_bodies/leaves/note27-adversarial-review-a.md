# Adversarial review A of note 27
## Verdict and scope
**Final verdict: NONFATAL.** I found no wrong step and no fatal gap in the proposed
Sigma_2-completeness argument. In particular, I found no counterexample to the
reduction, no loss of uniformity as the prescribed return radius grows, and no
confusion between permanent escape and unbounded repeated returns. The argument
does establish the stated promise-problem result **if** the hand estimates in
notes 23--26 and the reported flyby interval enclosures are accepted.
This is not an independent certification of the numerical quadrature or of the
Newton-flow enclosure software. I reviewed how their stated outputs are used.
The constants in the dynamical construction are existential and non-effective,
but that is not an obstacle to the recursion-theoretic claim: one fixed successful
rational system and one fixed search algorithm may be hard-coded.
I use **SOUND** for a step whose needed argument is present or follows directly
from the displayed estimates, **GAP** for a missing argument, and **WRONG** for
a false assertion. Every step of the main claim receives a verdict below.
## 1. Note 26: the estimates used at arbitrarily large returns
### 1.1 Domain, turning relation, and value estimates — SOUND
Note 26 takes `0 < d = 1/M <= C epsilon`, freezes `d` for variations, and sets
    nu = d/epsilon,       m = epsilon a/d = K - d h(M)^2/2.
The last equality is exactly the turning equation `p(M)=0`. The collar bounds
from note 25 are absolute integrated bounds on either monotone leg, so they apply
both to an outgoing flight followed forward and to an incoming flight followed
backward. They give
    |a-b| <= C/S^3,       |Z-z| <= C epsilon/S^(3/2)
without any lower bound on `a`. This is important: note 27 uses `a` as small as
a constant times `4^(-n)`, with no positive lower bound independent of `n`.
The value errors need not be small relative to `a`, and note 27 correctly never
assumes that they are.
Since `h` is bounded and `a` is bounded, `m` is uniformly close to `K`, hence to
one in the small-mass limit. Thus `P(m)` and its derivative are evaluated on a
fixed compact interval away from zero.
### 1.2 Preturn first variations — SOUND
The dangerous term is the variation of mean longitude. Note 26 obtains
    |delta ell| <= C (sqrt(R) + epsilon R^(5/2)) D_0(R).
A direct substitution into the other slow rows would leave an `epsilon^2` term
whose integral grows linearly all the way to `R = eta/d`. The integration by
parts with `P_i = F_i/Lambda` is therefore essential, not cosmetic.
The displayed identity for `partial_ell F_i` is the exact chain rule. The stated
bounds give boundary terms
    epsilon R^(-5/2) + epsilon^2 R^(-1/2)
and integrable terms
    epsilon R^(-7/2) + epsilon^2 R^(-3/2),
    epsilon R^(-5/2) + epsilon^2 R^(-3/2).
Their integrals from `y` to the cut are uniformly controlled by the expressions
in note 26 (3). The `b` row similarly has integrable variation bounded by a
constant times
    R^(-4) + R^(-7/2) + epsilon R^(-3/2).
After taking `S` large and then `epsilon` small, the small multiple of `D_0` can
be absorbed. These estimates are along each reference returning flight; using
each nearby flight as its own reference avoids quietly restricting the estimates
to one fixed orbit. The result is uniform for all sufficiently small `d`.
### 1.3 Mean-longitude clock through the turn — SOUND
The scaled clock `xi = sigma d^(3/2) ell` is strictly increasing because its
rate is `Omega = 1 + O(epsilon+d)`. At fixed `xi`, the oscillating longitude is
the same for the reference and varied solutions. Consequently the slow-row
increment formula in note 26 has no `partial_xi` forcing term. This is the point
that prevents a phase derivative from reintroducing the flight time.
The orders of the radial and slow equations in `tau` are correct. For example,
`dj/dtau = O(epsilon d^2)`, while the rates of `h,c/lambda,theta` are
`O(epsilon d^(3/2))`. After scaling a variation by `nu`, the initial variation
at the cut is bounded:
* `nu d^(3/2) delta ell` is bounded by the preturn estimate;
* `Delta j_cut = delta b_cut`;
* `|Delta e_cut| <= C(nu+sqrt(d))`.
The actual and comparison radial velocities differ by `O(epsilon+d)`, including
their scaled variations. The limiting turn is simple and has uniformly nonzero
radial acceleration. The moving-endpoint formulas therefore give bounded scaled
variations and `o(1)` differences through the turn.
After division by `nu`, the remaining increments are `O(epsilon d^2)` for `b`
and `O(epsilon^2 sqrt(d))` for the other slow rows. Both vanish uniformly as
`d` becomes small in the stated order of limits.
### 1.4 The scaled phase and its derivative — SOUND
The integral before the cut is compared with
    integral_0^(1/m) (2/x-2m)^(-1/2) dx = P(m).
On every fixed interval `x_0 <= x <= eta`,
    j-m = O(epsilon d^2/x_0^3),       Delta(j-m) = o(1).
Near `x=0`, the integrand and its scaled variation are bounded by `C sqrt(x)`;
here `d/x <= 1/S` controls the extra singular-looking contribution. Splitting
at `x_0` and then letting `x_0` tend to zero is a valid uniform-limit argument.
The initial phase and rotating-frame correction vanish after multiplication by
`d^(3/2)`, including their scaled variations. Hence both the value and derivative
formulas in note 26 (2) follow, uniformly in small `d`.
### 1.5 Inverse binding map at zero limiting binding — SOUND
For a fixed graph, `a` is strictly increasing along the returning component,
with derivative between `1/2` and `2` after the small errors are absorbed. At the
left boundary of the component containing `b=2 beta`, the boundary orbit has an
infinite ascent and zero limiting radial speed, so `M` tends to infinity and `a`
tends to zero.
There cannot be a second returning component with a right boundary below
`2 beta`: from inside that component the same boundary argument would force
`a` to zero as `b` increases toward the right boundary, contradicting strict
increase and positivity of `a`. Thus every `0 < a <= beta` is attained on the
original component. This topological step is needed for arbitrarily large
prescribed trips and is present.
The inversion of `z` at fixed `a,phi` is contraction near the identity. The
inverse has bounded `a,Z` derivatives, `b`-derivative in `phi` bounded by
`C/S^2+o(1)`, and `z`-derivative in `phi` of order `epsilon`.
### 1.6 Uniform two-sided phase derivative from flux — SOUND
At the maximum,
    |R_a| is comparable to epsilon/d^2,       |p'| is comparable to d^2.
The normal-speed/endpoint-Jacobian factor is therefore comparable to `epsilon`,
independently of `M`. The implicit energy and angular-momentum equations still
contract: at fixed inner coordinates `Psi_R = O(epsilon d^4)`, and the possible
large `R_a` only makes the corresponding tidal derivative smaller. The `E,L`
density factor and the remaining position-density bounds from note 23 section 5
do not degenerate as `R` grows.
Dividing the full four-dimensional flux determinant by the slow-block determinant
gives
    0 < c_0 <= |partial alpha/partial phi at fixed a,Z| <= C_0,
with `c_0,C_0` independent of the turn radius. This is exactly the uniformity
note 27 needs for `Q_psi`.
## 2. Note 24: the two passages and steering
### 2.1 The exterior half-passage and matching — SOUND
For bounded binding, note 23 supplies the outgoing and backward incoming maps to
a common maximum. Equality of `(a,Z)` and equality of the lifted phase modulo
`2 pi` imply equality of the full state up to rotation. Newton's equations are
rotation invariant, so the two halves join to one trajectory. The sign convention
is consistent: the backward incoming half contributes the opposite sign of
`P(a)`, so the phase difference has main term `2P(a)`, not zero.
The bounded-flight inverse maps and the arbitrarily long-flight inverse maps have
the same roles. Note 27 correctly replaces note 23's fixed-positive-`a` estimates
by note 26 before using them with `a` tending to zero.
### 2.2 The close passage at either phase — SOUND, conditional on the reported enclosures
Note 24's close-passage limit is on a bounded time interval, from incoming `R=S`
through periapsis to outgoing `R=S`. It does not require small-mass convergence
over an unbounded exterior flight. Its `C^1` form is sufficient because note 27
needs both values and slopes.
At each of `psi=0` and `psi=pi`, the reported enclosure gives strictly positive
`M'`, and the endpoint values of `M` can be separated from zero by choosing a
small phase window and then a sufficiently small `beta`. Continuity in `C^1`,
including the exponentially small integral tails, supplies the same strict signs
throughout each window. I did not independently rerun the enclosure producing
the numerical table.
The limit is taken with bounded `b` of either sign. Thus enlarging the compact
section to `|b| <= 4 beta`, as note 27 requires, does not change the argument.
Both signs of `b` have the same parabolic outer limit at fixed `S`.
### 2.3 The two steering fields — SOUND
For `i=0,pi`, the leading step is
    z_new = z + epsilon (-C_i Jz + d_i(0,1) + error).
The phase rule chooses the field with negative radial work away from the switching
line. In the annulus, the angular term in `L_0` handles points where the radial
derivative vanishes. The displayed estimates give a strict negative directional
derivative with room for a fixed small field error and for the field selected at
a nearby reference point. Inside `r<5.5`, there is instead room for either step.
Thus the allowed region is invariant with strict slack, for both phase choices.
The further condition `400 beta` smaller than the steering neighbourhood radius
in note 27 ensures that the field selected at a graph midpoint remains valid over
the whole graph, including its slope-100 variation in `z`.
### 2.4 Recovery of the next outgoing graph — SOUND
On a close-passage arc, the work term changes `b` in opposite directions at the
two phase-window endpoints. The lower bound on `M'` and the small `b_1` slope
give a one-signed nonvanishing derivative of the new `b` with respect to `psi`.
The close-passage `C^1` estimate gives bounded new phase slope and `O(epsilon)`
new `z` slope. Restricting to a fixed `b` band therefore recovers the slope
bounds required of a graph. The steering step keeps `z` strictly allowed.
This argument uses only the finite close passage, not an unbounded-time `C^1`
limit. That distinction is essential and is handled correctly.
## 3. Note 25: crossing from return to escape
### 3.1 The boundary orbit — SOUND
On an outgoing arc from `b=2 beta` to `b=-2 beta`, the positive endpoint turns
and the negative endpoint escapes with positive limiting speed. Both a strict
turn and strict positive-speed escape are open outcomes. At the right boundary
of the returning component containing the positive endpoint, neither can hold.
The continuation estimates exclude collision or collar exit, so the boundary
orbit must ascend forever with radial-speed limit zero.
Nearby returning orbits then have maxima and outward durations tending to
infinity: every finite prefix of the limiting outward orbit has strictly positive
radial speed, and finite-time continuity makes nearby orbits follow that prefix
before turning. This supplies arbitrarily large returns, not a permanent escape,
on the returning side.
### 3.2 Phase divergence without monotonicity — SOUND
The inner mean-longitude rate is bounded below and the outer apsis rotates only
slightly. Since the outward duration tends to infinity, a continuous lift of the
incoming phase tends to infinity at the boundary. No monotone phase map is needed.
On a compact prefix, the first attainment of an upper phase edge and the last
prior attainment of a lower edge delimit an arc wholly inside the window. This
selection is valid even if the phase reverses elsewhere.
### 3.3 Iterating large returns — SOUND
The close passage sends this arc across the work threshold, and a new subarc is
selected with the required positive and negative endpoint bindings. Nesting such
arcs with increasing lower bounds on maxima gives a recurrent orbit whose radius
has infinite limsup. Every excursion returns. Note 27 strengthens this by using
note 26 to prescribe the size rather than merely making it large.
## 4. Note 27: one prescribed excursion
### 4.1 Setup graph and rational constants — SOUND
One bounded-flight step of note 24 gives a graph over the longer band
`-2 beta <= b <= 2 beta`, with strict extension room. The fixed setup parameter
change has derivative bounded above and away from zero. Rational
`beta,S,lambda,epsilon` give rational `R_0=K/(epsilon beta)`.
### 4.2 Hitting the requested radius band — SOUND
For `D=4^n`, `u=beta/D`, and `a=us` with `3/5 <= s <= 4/5`, note 26 section 4
supplies the whole `a` band on the graph. At the turn,
    M/(D R_0) = m/(K s) = (1-dh(M)^2/(2K))/s.
The numerator tends uniformly to one. It is bounded below by a constant greater
than `1/(4/5)=5/4` after small parameters are fixed, and bounded above by
`1/(3/5)=5/3`. Thus
    D R_0 < M < 2 D R_0
with relative slack independent of `n`. The strict inequalities are not an
endpoint accident.
### 4.3 Scaling of the matching equation — SOUND
Write
    Q = (epsilon u)^(3/2)(alpha_out-alpha_in).
Since `m=epsilon us/d`, one has `epsilon u/d=m/s`. Homogeneity of `P` gives
    (m/s)^(3/2) P(m) = P(s).
The two half-flights have opposite signs, so `Q=2P(s)+o(1)`.
For an `s` tangent, the section tangent has norm `O(u)` and `Da=u`. Multiplication
of note 26's derivative formula by the scale therefore contributes `u/nu=m/s`;
another application of homogeneity gives `Q_s=2P'(s)+o(1)`. Most importantly,
the absolute error in note 26 is scaled by bounded factors involving `u/nu` and
`epsilon u/d`, so it remains `o(1)` uniformly in `n`.
For the incoming phase derivative, `a,Z` are fixed and note 26 (4) applies
directly. Hence
    c (epsilon u)^(3/2) <= |Q_psi| <= C (epsilon u)^(3/2).
### 4.4 Integer choices, disjointness, and gaps — SOUND
A fixed interval interior to the range of `2P(s)` supplies a solution `s_k(psi)`
for every suitable integer `k`, across the entire phase window. Their number is
at least `c (epsilon u)^(-3/2)`.
Implicit differentiation gives
    |db_parent/dpsi| between constant multiples of
    epsilon^(3/2) u^(5/2).
At the window centre, distinct retained solutions are separated by a fixed
multiple of this amount after every `J`-th integer is kept. Their total variation
across the window is only `C (epsilon u)^(3/2)` in `s`, so a fixed large `J`
makes the closed parent intervals disjoint with gaps of the same order. This
uses centre separation plus variation, not an unjustified lower bound on every
pair of integers. For `n=0`, taking `epsilon` small leaves at least two children;
for larger `n`, the number only grows.
## 5. Note 27: graph recovery, exit, and infinite words
### 5.1 Incoming derivatives after a huge flight — SOUND
The target variation satisfies
    da/dpsi, dZ/dpsi = O(epsilon^(3/2) u^(5/2)).
The fixed-target inverse contributes `C/S^2+o(1)` to `db_1/dpsi` and `O(epsilon)`
to `dz_1/dpsi`; the target variation is smaller still. The absolute estimate
`|b_1-a| <= C/S^3` remains valid even when `a` is far smaller than `S^(-3)`.
Note 27 explicitly uses this absolute estimate and does not infer `b_1>0`.
### 5.2 The next graph and uniform contraction — SOUND
Taking `S` large makes `|b_1|<beta` and its phase slope less than `1/32`.
The close-passage errors can be made less than `beta/4` in `C^1`. The endpoint
work signs then make the new `b` range from above `3 beta` to below `-3 beta`.
Restriction to `[-2 beta,2 beta]` recovers the graph with strict slope and
steering margins.
The inverse change from new `b` to parent `b` has derivative bounded by constant
multiples of `epsilon^(3/2)u^(5/2)`. Its upper bound is at most `1/2` uniformly
in `n`. Thus arbitrary nested children have lengths tending to zero, including
when the symbols are unbounded.
### 5.3 Optional permanent escape — SOUND
Restricting instead to `-3 beta < b_new < -5 beta/2` gives an open parent
interval of length at least `c epsilon^(3/2)u^(5/2)`. Note 23 section 6 then
gives permanent escape with positive limiting radial speed. This alternative is
kept separate from the infinite-return construction; it is not used in the
Sigma_2 reduction.
### 5.4 Bounded versus unbounded codes — SOUND
Each trip lasts at least one time unit after the fixed constants are chosen with
sufficient room, so there is no finite accumulation of passages. During trip `k`
and its close passage, all distances are at most `4D R_0`; the post-return close
passage is in the fixed compact family near `S`, which is negligible compared
with that bound.
At the maximum, at least one distance from the far body to an inner body is at
least `M`, because the pair centre is a convex combination of the two inner
positions. Therefore bounded symbols imply a global bound on the trajectory.
Unbounded symbols imply infinite limsup of diameter, while repeated passages
through `R=S` give a finite liminf and arbitrarily late returns to a bounded
region. Every coded orbit returns after every trip and stays above the common
collision floor. This is oscillation, not permanent escape.
## 6. Effective approximation programs
### 6.1 Finite-time search — SOUND
The search conditions are strict finite-time conditions on compact rational
parameter intervals: event transversality, first maximum in the requested band,
re-entry, next outward crossing, graph slopes, safe distances, and elapsed time.
Away from event brackets, strict signs can be certified by finite subdivision;
inside the brackets, implicit differentiation controls the event maps. A compact
family needs finitely many such boxes.
The first-maximum test is correctly stronger than merely finding some `p=0`:
`p` must have one sign before the bracket and the opposite sign afterward, with
`p'<0` at the event. Similar sign tests isolate the first `R=S` crossings.
These tests prevent an accepted orbit from satisfying the code only after an
unwanted earlier excursion.
Every accepted parent contains the full graph needed by sections 2 and 3. At
least two disjoint children exist for the requested symbol, so one has at most
half the parent's parameter length. Strict slack permits a slight extension and
rational endpoints while retaining length below `3/4` of the parent. Dovetailing
all rational candidates therefore terminates at every stage without knowing a
modulus for the asymptotic `o(1)` estimates.
### 6.2 Computing the velocities — SOUND
The setup interval and the geometric shrinkage give arbitrarily small rational
intervals containing the limiting launch parameter. On the fixed setup interval,
the denominators in note 24's rational launch formulas are bounded away from
zero. Interval evaluation consequently gives arbitrarily accurate launch
velocities. Masses, positions, energy, angular momentum, and all system constants
are fixed rational data.
No evaluation of an infinite-time section map is required. The proof is
classically nonconstructive about which rational constants succeed, but once they
are fixed, the sequence-to-approximation-program map is computable.
## 7. The Sigma_2 reduction
### 7.1 Computability of the stage sequence — SOUND
For decidable `R`, define the stage-`j` symbol as the least `n <= j` satisfying
all tests `t <= j`, or `j+1` if there is none. Each symbol is computed by finitely
many decidable tests. A program for `R` and the integer `i` therefore gives a
program for the entire symbol sequence and, by section 6, for the launch
velocities.
### 7.2 If a witness exists — SOUND
If some `n_0` satisfies `forall t R(i,n_0,t)`, then from every stage onward there
is a passing candidate at most `n_0`. The least such candidate is at most `n_0`.
The stage symbols are bounded, even though they need not converge. By section
5.4, the coded trajectory is bounded.
### 7.3 If no witness exists — SOUND
For every finite `N`, each candidate `n <= N` has a first failing test. Beyond
the maximum of those finitely many failure times, no candidate at most `N` can
pass all current tests. The selected symbol is then greater than `N`, whether it
is a larger provisional candidate or the fallback `j+1`. Hence the symbol
sequence is unbounded, and the coded orbit oscillates and is unbounded.
This proves the exact equivalence between `exists n forall t R(i,n,t)` and STAY.
There is no diagonalization gap: this is a direct many-one reduction from the
standard Sigma_2 form, not an attempted self-reference argument.
### 7.4 Hardness of oscillation — SOUND
Complementing the predicate swaps bounded codes and unbounded codes while
preserving computability of the approximation program and the promise of safe
repeated returns. Thus oscillation is Pi_2-hard on the same promised class.
## 8. Upper bounds and promise
### 8.1 Semidecision of an exceedance — SOUND
For a computable collision-free initial state and a fixed compact time interval,
adaptive finite-time enclosures compute the flow: absence of collisions on that
compact interval gives positive separation and a finite enclosure refinement.
For each integer `N`, one can enumerate rational times and rational enclosure
certificates proving that some distance strictly exceeds `N`. Continuity ensures
that every actual strict exceedance has such a rational-time witness.
### 8.2 Sigma_2 membership of STAY — SOUND
STAY is equivalent to: there exists an integer `N` such that no finite certificate
of an exceedance beyond `N` is ever found. The latter universal quantifier is
over a decidable enumeration of certificates. This is Sigma_2. No decision about
malformed programs is needed on the promised input class.
### 8.3 Pi_2 membership of oscillation — SOUND
On the further promise of arbitrarily late returns to a fixed bounded region,
oscillation is exactly the complement of boundedness. It is therefore Pi_2.
Together with sections 7.1--7.4, this gives completeness for promise problems,
as note 27 explicitly states.
The promise is genuinely met by every reduced instance: no hits occur, every
trip returns, and there are infinitely many returns. Bounded-code instances do
not secretly escape, and unbounded-code instances are not merely permanent
escapes.
## 9. Encoding and exact-sign extension
### 9.1 Ordinary approximation-program encoding — SOUND
The reduction fixes all data except a one-dimensional launch parameter. Uniform
construction of the deterministic search program from `i` is enough; there is no
need to encode an infinite real explicitly. The result applies to a fixed
rational physical system and hence to the general approximation-program decision
problem by restriction.
### 9.2 Exact polynomial signs — SOUND, but not needed for the main verdict
The block construction leaves more than `m+1` disjoint descendants when avoiding
a degree-`m` nonzero polynomial. At most `m` can contain roots, and at most one
can be longer than half the parent. Strict sign tests persist on a slight
extension. Every nonzero polynomial in the launch parameter is eventually given
a constant strict sign on the selected interval; identically zero substituted
polynomials are detected algebraically. Thus the limit parameter is
transcendental and all exact signs are computable. Recovering
    t = P/(rho(v_0+v))
correctly explains why this stronger representation intentionally contains no
fractional launch. This section does not create a hidden diagonalization or
rational-input claim.
## 10. Final assessment
There is **no fatal defect** in the chain from notes 23--26 to note 27. The
critical new uniformity is the combination of
1. absolute slow-coordinate errors with no relative error in `a`;
2. scaled phase errors that remain `o(1)` after multiplication by
   `(epsilon u)^(3/2)` and differentiation in `s`;
3. a turn-radius-independent two-sided `alpha_phi` bound; and
4. a returning-component inverse that survives as `a` approaches zero.
Those four points rule out the most direct attempted counterexamples based on
arbitrarily large `n`. The effective search uses only strict finite-time facts,
and the Sigma_2 stage construction correctly distinguishes bounded from
unbounded codes without requiring convergence of the codes.
The result remains a hand proof conditional on the cited analytical and interval
enclosures, not a machine-certified theorem. That limitation is nonfatal and is
already disclosed by the notes.
## Sources actually read
Read in full for this review:
* `three_bodies/notes/23-b-long-flight.md`
* `three_bodies/notes/24-b-steering.md`
* `three_bodies/notes/25-b-unbounded-returns.md`
* `three_bodies/notes/26-b-uniform-twist.md`
* `three_bodies/notes/27-b-return-codes.md`
No external paper was read. Note 5 and the programs `b_flyby.py`,
`b_return_code.py`, and the chemlean scalar-check files were not read or run;
their reported outputs were used only as explicitly stated dependencies.
