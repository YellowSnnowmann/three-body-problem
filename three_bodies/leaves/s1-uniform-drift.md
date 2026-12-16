# s1-uniform-drift: DR over one excursion, uniform in launch radius data

Serves S1. Kind: proof audit and self-contained hand proof.

**Status: proved-conditional, not strict.** The crude one-excursion DR bound is proved below for
all launch speeds, all turn radii, and all outer energies, including an unbounded final leg. The
proof needs no averaging and no inner-revolution cap. Its scalar algebra is checked in
`s1-uniform-drift.totum.py`, with no `sorry`. The remaining conditions are exactly the named
analytic joins J1--J5 in section 1. There is no counterexample to the requested `S^(-3/2)` form.
The stronger pointwise spin bound `S^(-5/2)` is not claimed.

## Sources read

All files below were read in this pass; no outside paper was used.

- `M2-PARENT-INVENTORY.md`, S1 section.
- `s1-escape-and-return-endpoint-hypotheses.md` and `.totum.py`.
- `s1-spin-and-energy-drift-whole-excursion.md` and `.totum.py`.
- `s1-averaging-remainder-many-revolutions.md` and `.totum.py`.
- `b4-s1-excursions-parent-assembly.md` and `.totum.py`.
- `r2-g1-drift-bootstrap-nohit.md` and `.totum.py`, `r2-g1-drift-pointwise-from-integrals.md` and
  `.totum.py`, `r2-g1-drift-uniform-S-star.md`, and `r2-g1-drift-scaling-general-range.md` and
  `.totum.py`.
- `b4-s1-excursions-beta-bootstrap.md` and `.totum.py`,
  `b4-s1-excursions-tidal-source-audit.md`, and
  `s1-tidal-force-and-potential-bounds-general.md`.
- `b4-s1-excursions-repair-dr-uniform.md`,
  `b4-s1-excursions-b4-drift-dr-uniform-exponent.md` and `.totum.py`, and
  `b4-s1-excursions-b4-drift-outer-integrals-uniform.md`.
- `r2-g1-drift-true-exponent-sharp.md`, `r2-g1-drift-h-and-outer-bound-uniform.md`,
  `r2-g1-drift-hyperbolic-and-no-return.md`, and `s1-compact-launch-set-interval-validation.md`.
- Notes `87-b-grazing.md`, `89-b-binary-clock.md`, `95-b-forced-pair.md`, and
  `105-b-trip-impulse.md`, in full. Notes 89, 95, and 105 confirm the excursion and torque context;
  no constant in this proof is quoted from them. Note 87 is a comparison, not an input.
- `totum/docs/specs/language.md`, for the program vocabulary.

## 1. The exact analytic conditions

These are conditions on the proof, not hidden dynamical hypotheses on the launch.

- **J1, Newton and vectors.** In Jacobi variables,
  `q'' = -kappa q/r^3 + T` and `Y'' = -mt N/R^2 + U`. Hence
  `eps' = u.T`, `s' = q x T`, `h' = Y x U`, and
  `R'' = |h|^2/R^3 - mt/R^2 + N.U`. The fundamental theorem of calculus applies to these vectors.
- **J2, osculating Kepler facts.** While `eps < 0`,
  `eps = -kappa/(2a)`, `|s|^2 = kappa a(1-e^2)`,
  `a(1-e) <= r <= a(1+e)`, and `|u|^2 = kappa(2/r-1/a)`.
- **J3, tidal estimate.** If `r <= R/2`, then
  `|T| <= 16 m3 r/R^3` and `|U| <= 12 mt r^2/R^4`.
  This is items 1 and 3 at `theta=1/2` of the general tidal leaf, re-derived in the tidal source
  audit from Taylor's theorem and the inverse-square field derivatives.
- **J4, scalar real analysis.** Integration of differential identities, monotonicity of the
  integral, change of variables on a monotone leg, and the two elementary antiderivatives used in
  the Beta bound of section 4. These are proved in place below, but are not totum statements.
- **J5, ODE continuation.** A maximal three-body solution extends while every gap has a positive
  lower bound and positions and velocities remain bounded. The connectedness/first-failure argument
  of section 6 is ordinary real analysis.

No averaging remainder, quartic approximation, compact Kepler primitive, or launch-phase hypothesis
is used. Thus the open H3 and Corollary C obligations are not dependencies of this DR proof.

## 2. What the consumers actually ask for

The endpoint leaf asks for nonnegative `da(S), ds(S)` such that, for every time of one excursion,

    |a(t)-a(t0)| <= da(S),       | |s(t)|-|s(t0)| | <= ds(S),

with both at most `C S^(-gamma)`, `gamma>0`, and `C` independent of the turn radius. It then uses
`a0` in a shrunk axis interval and the launch margin `J(t0)>=j_l`. NOHIT was originally assumed so
that the elements existed; the bootstrap below proves a positive inner gap instead. Its separate
margin argument, not DR alone, proves the stronger floor `r>d`.

The parent assembly additionally launches with `e0 <= 1-eta`, `|h0|<=h_max`, and needs

- `a` to remain in `[a_lo,a_hi]`;
- `e <= 1-eta/2` and `|h| <= 2 h_max`;
- the same bounds on every prefix, at re-entry, and on a no-return leg;
- the pair to remain nearest;
- no dependence on apogee, launch radial speed, outer-energy sign, duration, or trip index.

The averaging leaf is not needed for any of these conclusions. Its `S^(-5/2)` statement concerns the
error after subtracting an averaged torque, not the total spin change. The consumer's loss is

    Loss = 2 s_max ds + kappa d^2 da/a_lo^2,       s_max = sqrt(kappa a_hi),

so `gamma=3/2` suffices. A fresh launch margin on every trip is a separate S2/M1 obligation.

### Consumer interface requirements

Theorem DR is not a drop-in replacement for the assembly's (A1). A consumer that cites it must
supply the following four interface conditions; each is separate from DR's own mathematics.

1. **Axis shrink `alpha = 2 da`, or a restated theorem.** DR admits a launch only in
   `[a_lo+alpha, a_hi-alpha]` and concludes drift `<= alpha/2`. The assembly's (A1) shrinks by
   `da` and claims drift `<= da`. To invoke DR one fixes `alpha = 2 da` (the larger shrink is
   absorbed into `S*` and the admitted set) or restates DR with conclusion `<= alpha`. A launch
   admitted with only `da` of shrink may sit in `[a_lo+da, a_lo+alpha)`, outside DR's hypothesis.
   DR itself is consistent; the factor of two must be matched on the consumer side.
2. **Re-admission with `eta' = eta/2`.** DR returns `e <= 1-eta/2`, which is weaker than the
   launch condition `e0 <= 1-eta`. A re-launch on the next trip therefore needs a fresh
   eccentricity budget `eta' = eta/2`, or the S2 fresh-launch data that section 7 leaves open. It
   does not re-admit with the same `eta`.
3. **This leaf's own `S*` in `S_0`.** The assembly's `S_0` uses the older `C_L = 320 s_max+1`
   from `r2-g1-drift-pointwise-from-integrals` and does not contain this leaf's
   `S* = max(S_geo,(D*)^(2/3))`. Any consumer citing this proof must put *this* `S*`, which also
   enforces `S >= 14 a_hi` and `mt S >= 16 h_max^2` (nearest pair and `Lambda >= 1/2`), into
   `S_0`. The assembly's `max(S*,4a_hi,2a_hi+d,...)` must not be read as already covering it.
4. **`r >= d` is the separate J-margin, not DR.** DR proves only the positive inner gap
   `r >= a(1-e) >= eta a_lo/2 = 2 r_min`; it does not prove `r >= d`. The floor `r >= d` comes
   from the consumer's separate launch-margin `J(t0) >= j_l` argument and the Loss bound above,
   not from DR itself.

## 3. DR with explicit constants

Absorb `G` into the masses. Fix positive masses, `a_hi>a_lo>0`, an axis slack
`0<alpha <= (a_hi-a_lo)/2`, `0<eta<1`, and `h_max>0`. Put

    kappa = m1+m2,       mt = m1+m2+m3,
    r_min = eta a_lo/4,  c3 = 18/sqrt(mt),
    K_eps = 32 m3 a_hi sqrt(2 kappa/r_min),
    K_s = 64 m3 a_hi^2,  K_h = 48 mt a_hi^2,
    C_a = 2 a_hi^2 K_eps c3/kappa,    C_s = K_s c3,
    S_geo = max(14 a_hi, 16 h_max^2/mt),
    D* = c3 max( C_a*max(2/alpha,9/a_lo)/c3,
                 20 K_s/sqrt(kappa a_lo eta), 2 K_h/h_max ),
    S* = max(S_geo,(D*)^(2/3)).

The first term in `D*` is written so that every factor is explicit; equivalently it is
`(2 a_hi^2 K_eps/kappa) max(2/alpha,9/a_lo)`.

**Theorem DR.** Let `S>=S*`. At launch suppose `R=S`, `R'(0)>=0`, the pair is nearest,
`a0` is in `[a_lo+alpha,a_hi-alpha]`, `e0<=1-eta`, and `|h0|<=h_max`. Follow the maximal solution
until the first inward return to `R=S`, or forever if there is no return. If `R'(0)=0`, radial
concavity makes the excursion empty. Then the solution exists throughout and, for every time,

1. `R>=S`;
2. `|a-a0| <= C_a S^(-3/2) <= alpha/2`, hence `a` is in
   `[a_lo+alpha/2,a_hi-alpha/2]`;
3. `| |s|-|s0| | <= C_s S^(-3/2)`;
4. `e <= 1-eta/2`, so `r >= a(1-e) >= eta a_lo/2 = 2 r_min`;
5. `| |h|-|h0| | <= K_h c3 S^(-3/2) <= h_max/2`, hence `|h| <= 3h_max/2`;
6. the other gaps exceed `R-2a_hi`, while `r<2a_hi`, so the pair stays strictly nearest.

`C_a,C_s,K_h` depend only on the fixed launch data above. They do not depend on the turn radius,
`R'(0)`, the outer energy, duration, or trip number. In particular DR holds with `gamma=3/2`.
The same positive-integrand estimates hold on an unbounded final leg.

## 4. The uniform radial clock

Work on an interval on which the weak box

    a in [a_lo,a_hi],  1-e >= eta/4,  |h| <= 2h_max,  R>=S

holds. J2 gives `r_min<=r<2a_hi` and `|u|<=sqrt(2kappa/r_min)`. Since `R>=14a_hi`, J3 applies.
The rates therefore satisfy

    |eps'| <= K_eps/R^3,   |s'| <= K_s/R^3,   | |h|' | <= K_h/R^3.

Also `R''=-mt Lambda/R^2`, where

    Lambda = 1-|h|^2/(mt R)-R^2 N.U/mt >= 1/2.

The last inequality follows from `S>=S_geo`. Thus `v=R'` strictly decreases and there is at most
one turn. Let `B` be the radius at that turn, or `B=infinity` on an unending outward leg. On a
monotone leg, integration of `d(v^2/2)=R'' dR` gives

    v^2 >= mt(1/R-1/B),

with `1/B=0` when `B=infinity`. A prefix of a leg that ends before the turn is bounded by the
whole-leg integral computed with the true turn radius `B`, never by substituting the prefix's
final radius for `B`: since `v` is not zero at the prefix end, `B=R_f` is not the same
inequality, but the integrand `R^(-3)|R'|^(-1)` is nonnegative and the prefix interval lies in
the full leg, so the prefix integral is at most the full-leg integral. Consequently, on each leg,

    int R^(-3) dt
      <= mt^(-1/2) int_S^B R^(-3)(RB/(B-R))^(1/2) dR
       = mt^(-1/2) B^(-3/2) int_{S/B}^1 x^(-5/2)(1-x)^(-1/2) dx.

For `0<x0<=1`, the elementary split at `x=1/2` gives

    int_{x0}^1 x^(-5/2)(1-x)^(-1/2) dx <= 9 x0^(-3/2).

If `x0<=1/2`, the two pieces are at most
`(2 sqrt2/3)x0^(-3/2)-8/3` and `8`; if `x0>1/2`, the integral is at most
`2 sqrt2 x0^(-3/2)`. Both are below `9x0^(-3/2)`. For `B=infinity`, directly
`int_S^infinity R^(-5/2)dR=(2/3)S^(-3/2)`.

Thus each leg contributes at most `9 S^(-3/2)/sqrt(mt)`, and two legs give

    I3 := int R^(-3) dt <= c3 S^(-3/2),    c3=18/sqrt(mt).              (1)

This is the exact uniformity step: `B^(-3/2)` cancels `(S/B)^(-3/2)`. No duration or number of
inner revolutions enters. Partial legs and the infinite leg satisfy the same bound.

## 5. Drift and eccentricity closure

Put `delta=c3 S^(-3/2)`. Integration and (1) give

    |eps-eps0| <= K_eps delta,
    | |s|-|s0| | <= K_s delta,
    | |h|-|h0| | <= K_h delta.

Exactly,

    kappa(a-a0) = 2 a a0 (eps-eps0).

On the weak box `a,a0<=a_hi`, so `|a-a0|<=C_a S^(-3/2)`. The definition of `D*` makes this at
most `min(alpha/2,a_lo/9)`. It also makes the spin change at most
`sqrt(kappa a_lo eta)/20` and the `h` change at most `h_max/2`.

At launch `|s0|^2>=kappa a_lo(2eta-eta^2)>=kappa a_lo eta`, so the spin loss is at most
`|s0|/20`. Also `a <= (1+1/9)a0`. Therefore

    |s|^2/(kappa a)
      >= ((19/20)^2/(10/9)) (1-e0^2)
      >= (3/4)(2eta-eta^2)
      >= eta-eta^2/4.

This is `1-e^2>=eta-eta^2/4`, equivalent to `e<=1-eta/2`. The new box is strictly stronger than
the weak box in `a,e,h`.

## 6. First failure and every outer case

At launch the weak box holds strictly in `a,e,h`. Let `T_good` be the supremum of times before the
earlier of the maximal-solution endpoint and the section return on which it holds. It is closed by
continuity. Section 5 makes it open: at a good time the estimates return strictly stronger element
bounds. Hence there is no first element failure.

While good, all gaps have positive lower bounds, and J2 plus the fixed total energy bounds the
velocities. J5 therefore prevents the maximal solution from ending early. If there is no turn,
strict radial concavity and `v>=0` make `R` unbounded; this is the parabolic or hyperbolic final
leg. If there is a turn, the now negative and strictly decreasing radial speed returns `R` to `S`
in finite time. Continuity gives the closed estimates at re-entry. The case `v0=0` is empty, as
stated. This covers every launch speed and outer energy, with no extra case left for large `B`.

## 7. Exact result for S1

The mathematical DR bottleneck is closed at exponent `3/2`, uniformly in turn radius and launch
speed, by sections 3--6. It is **conditional** on J1--J5 and is not a strict totum leaf. The
program checks only scalar consequences and contains no `sorry` and no theorem claiming the vector
or integral joins.

This does not close S1. Still separate are the strict analytic joins above, the grazing launch
band, the corrected compact-launch interval statement, degenerate torque/high eccentricity, the
P2/P3 equality interface, and S2's fresh uniform launch data on every trip. DR also does not sum
losses over trips.
