# h7-shared-1-h-i-close-to-one-a2: both actions are `1 + O(p^2)` and within `1/20` of one

Shared join **H-I-close-to-one**, independent Sonnet attempt **2 of 3**. Type **J-source
(asymptotic)**. Program: [h7-shared-1-h-i-close-to-one-a2.chem.py](h7-shared-1-h-i-close-to-one-a2.chem.py).

The exact statement under test, verbatim:

    On the near-binary-circle regime I = 1 + O(p^2) and I_inf = 1 + O(p^2);
    in particular |I - 1|, |I_inf - 1| <= 1/20.

The single declared consumer is
[h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md).

**Status: proved-conditional.** The implication from the stated regime (with the named source's
normal-form identity for the changed action) to both `1/20` bounds is proved for every case, with
explicit thresholds, and checked by the companion program: 15 theorems, no `sorry`, no open
reduction, no missing case. Two things keep it from `strict_closed = true`. (1) The changed action
`I` of note 185 (1) is defined by the source's normal-form identity; that identity is the
J-source premise and is not proved in-tree (the nearest leaf, `h21-equivariant-normal-form`, is
itself conditional). (2) [H-CLOSURE](H-CLOSURE.md) asks for an independent second-agent check of
this pass. The **physical** action `I_phys = sqrt(a)` needs neither the normal form nor any
asymptotic: its bound is exact algebra from the note 95 definition, so that half is strict on its
own terms.

## What this attempt changes against attempt 1

The independent review of attempt 1 (`h6-shared-join-23`, verdict `sound-with-fixes`) found the
mathematics correct and four fixable gaps. This file fixes all four.

1. **The consumer's `I`.** Attempt 1 proved the bound for note 183's changed action and bridged
   to note 185's changed action through an unquantified `|I - I_phys| <= c6 p^6`. Here the
   changed-action bound is proved **directly** from the note 185 (1) identity, with `U1` and `F`
   bounded explicitly and absorbed into the constant; no transfer is needed. Section G.
2. **The explicit transfer threshold.** The transfer route is kept only as a cross-check, now
   with the exact slack `1/20 - 1/39 = 19/780` and the explicit threshold
   `p <= (19/(780 c6))^(1/6)`. Section H.
3. **The two `B`'s.** The physical route uses physical `B_phys` throughout; the changed-action
   route uses the normal-form `B` throughout. The two are never identified, and no inequality
   passes from one to the other. Sections C and G.
4. **The physical route as a proof, not a remark.** Section F proves the bound from the exact
   identity `E = -1/(2 I_phys^2) + rho B_phys - Psi` alone, with no normal-form remainder.

## The shared statement

Use the note 95 section 1 units, as in note 183 section 1: floor one, inner gravitational
parameter one, mass fractions `alpha, beta > 0` with `alpha + beta = 1`, third mass `gamma`,
`K = 1 + gamma`, `nu = alpha beta`, `lambda = gamma/nu`, `rho = lambda/K`, and
`p = rho sqrt(K)/|L|` with `L = s + rho h` the conserved total spin. Write `q, u, Y, V` for the
Jacobi positions and velocities, `r = |q|`, `R = |Y|`, and

    eps   = |u|^2/2 - 1/r,                  the physical inner Kepler energy,
    B_phys = |V|^2/2 - K/R,                 the physical outer Kepler energy,
    Psi   = lambda[alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R],
    E     = eps + rho B_phys - Psi,         the conserved total energy.

Let `I_phys = sqrt(a)` be the physical inner action (`eps = -1/(2a)`), and let `I` be the inner
Kepler action of the coordinate system of note 185 section 2, in which

    E = -1/(2 I^2) + rho B + U + F,    U = -<Psi> + U1,    F the exponential remainder,    (NF)

with `B` the outer energy in those coordinates. Finally `I_inf = (-2E)^(-1/2)`.

Fix constants, all free of `p` and of any band width `d`:

    eta > 0,  b1 >= 0,  lambda > 0,  c > 0,  rmax > 0,  X > 0,  cU >= 0,  cF >= 0,  b0 > 0.

Put `Lambda = 16 lambda rmax^2 / c^3`. The **near-binary-circle regime** is the following set of
hypotheses, on every point of the safe prefix.

`(P)` for the physical route:

    |E + 1/2| <= eta p^2,        |B_phys| <= b1 p^2,
    |q| <= rmax,   R p^2 >= c,   |q| <= R/2,   xi := 1/(p^2 R) <= X.

`(N)` for the changed-action route, the same three lines with `B` in place of `B_phys`, together
with the normal-form identity (NF) and the two source remainder bounds

    |U1| <= cU X^3 p^12,          |F| <= cF X^3 exp(-b0/p^3).

These are the J-source's own regime: `|E+1/2| <= eta p^2` is note 183's `E = -1/2 + O(p^2)`;
the band is note 183 section 1's `0 < b0 <= -B/p^2 <= b1 < K/2`; the geometry and `xi <= X` are
note 185 section 2's compact-band bounds (`r = O(1)`, `R >= const p^-2`); (NF) is note 185 (1).

Define the explicit thresholds

    p_phys = min(1, 1/(1 + 80 K_phys)),        K_phys = eta + rho b1 + Lambda,
    p_nf   = min(1, 1/(1 + 80 K_nf), pU, pF),  K_nf   = eta + rho b1 + Lambda + 2,
    p_inf  = min(1, 1/(1 + 80 eta)),
    p_geom = sqrt(c/(2 rmax)),
    pU     = 1 if cU X^3 <= 1 else (cU X^3)^(-1/10),
    pF     = any positive number with cF X^3 exp(-b0/p^3) <= p^2 for 0 < p <= pF,

and `p* = min(p_phys, p_nf, p_geom, p_inf, pF)`. `pF > 0` exists because
`exp(-b0/p^3)/p^2 -> 0` as `p -> 0+` (an exponential beats every power); this is the only
elementary real-analysis fact used, and it supplies no dynamics.

**SJ (both actions close to one).**

1. **(Physical reciprocal bound.)** Under `(P)`: `|1/(2 I_phys^2) - 1/2| <= K_phys p^2`.
2. **(Physical `O(p^2)` and `1/20`.)** Under `(P)`, for `0 < p <= p_phys`:
   `|I_phys - 1| <= 4 K_phys p^2` and `|I_phys - 1| <= 1/39 < 1/20`.
3. **(Changed reciprocal bound.)** Under `(N)`: `|1/(2 I^2) - 1/2| <= K_nf p^2`.
4. **(Changed `O(p^2)` and `1/20`.)** Under `(N)`, for `0 < p <= p_nf`:
   `|I - 1| <= 4 K_nf p^2` and `|I - 1| <= 1/39 < 1/20`.
5. **(`I_inf`.)** Under `|E + 1/2| <= eta p^2`, for `0 < p <= p_inf`:
   `|I_inf - 1| <= 4 eta p^2` and `|I_inf - 1| <= 1/39 < 1/20`; and `E < 0`, so `I_inf` is the
   positive real `(-2E)^(-1/2)`.
6. **(Free of `d`.)** Every threshold above is a positive number depending only on the fixed
   regime constants. No inequality links `p` to a band width `d`, and there is no case split on
   `d`. Hence both `O(p^2)` forms and both `1/20` bounds hold on every safe prefix of the regime,
   for every `0 < p <= p*`.

The task's exact statement is the `O(p^2)` reading of items 2, 4 and 5: an `O(p^2)` bound is a
bound `C p^2` for a constant `C` free of `p`, on a small-`p` range; the `1/20` bounds are its
`p <= p*` consequences. Nothing is weakened and no case is dropped.

## A. The exact identities

For an inner ellipse the Kepler energy is `eps = -1/(2a)` and `I_phys = sqrt(a)`, so
`eps = -1/(2 I_phys^2)` exactly; this is program theorem
`the_inner_energy_is_minus_one_over_two_action_squared`. Substituting into
`E = eps + rho B_phys - Psi` (note 95 section 1, exact) gives

    1/(2 I_phys^2) - 1/2 = -(E + 1/2) + rho B_phys - Psi.                        (A1)

This is exact algebra, checked by `physical_energy_rearranges_to_the_reciprocal_identity`. No
normal form, no remainder, no asymptotic.

Likewise (NF) gives, exactly,

    1/(2 I^2) - 1/2 = -(E + 1/2) + rho B - <Psi> + U1 + F,                       (A2)

checked by `normal_form_rearranges_to_the_reciprocal_identity`.

## B. The tide is at most `Lambda p^6`

This is the only estimate in the physical route, and it is proved from the definitions. Write
`f(s) = 1/|Y + s q|`. Then `f'(0) = -(N.q)/R^2`, `N = Y/R`, and

    f''(s) = 3((Y + s q).q)^2/|Y + s q|^5 - |q|^2/|Y + s q|^3.

Since `|(Y+sq).q| <= |Y+sq| r`, `|f''(s)| <= 4 r^2/|Y+sq|^3`. For `|s| <= 1` and `r <= R/2`,
`|Y + s q| >= R/2`, so `|f''(s)| <= 32 r^2/R^3`. Taylor's formula at `s = 0` gives

    |f(s) - f(0) - s f'(0)| <= 16 r^2/R^3.

The first-order terms of `Psi` cancel exactly: with `alpha + beta = 1`,

    alpha/|Y+beta q| + beta/|Y-alpha q| - 1/R
      = alpha[f(beta) - f(0) - beta f'(0)] + beta[f(-alpha) - f(0) + alpha f'(0)],

so `|Psi| <= lambda * 16 r^2/R^3`. By `(P)`, `r <= rmax` and `R p^2 >= c` give
`R^-3 <= p^6/c^3`, hence

    |Psi| <= 16 lambda rmax^2 p^6/c^3 = Lambda p^6 <= Lambda p^2     (0 < p <= 1).

Taking the inner mean cannot increase the size. The cancellation and the `p`-power rows are
checked by `the_tide_cancels_at_first_order`, `the_tide_is_at_most_four_alpha_beta_x_squared_over_r_cubed`
and `the_tide_is_at_most_Lambda_p_squared`. The condition `r <= R/2` is part of `(P)`; when it is
not assumed directly it follows from `r <= rmax`, `R p^2 >= c` and `p <= p_geom`, checked by
`the_inner_separation_is_at_most_half_the_outer_radius`.

## C. The five-term triangle bound

Apply the triangle inequality to (A1) or (A2). In the physical case the last two terms are absent
(`U1 = F = 0`, `<Psi> = Psi`); in the changed-action case they are present. The common core is:
given

    Delta = -(E+1/2) + rho B - <Psi> + U1 + F

and the five one-sided bounds `|E+1/2| <= eta p^2`, `|rho B| <= rho b1 p^2`,
`|<Psi>| <= Lambda p^2`, `|U1| <= p^2`, `|F| <= p^2`, one gets

    |Delta| <= (eta + rho b1 + Lambda + 2) p^2 = K_nf p^2.                       (C1)

Dropping the two `p^2` terms gives the physical constant `K_phys`. The one-sided addition is
program theorem `the_five_term_bound_is_K_p_squared`. For the changed action, `|U1| <= p^2`
follows from `cU X^3 p^12 <= p^2`, which holds for `p <= pU` (if `cU X^3 <= 1` it holds for all
`p <= 1`), and `|F| <= p^2` holds for `p <= pF` by the definition of `pF`. Thus SJ(1) and SJ(3).

## D. The scalar step, every case

Let `y > 0` and `eps0 >= 0` with `|1/(2 y^2) - 1/2| <= eps0`. Then
`1 - 2 eps0 <= 1/y^2 <= 1 + 2 eps0`, hence

    1/(1 + 2 eps0) <= y^2 <= 1/(1 - 2 eps0),
    |y^2 - 1| <= 2 eps0/(1 - 2 eps0).

For `y > 0`, `|y - 1| = |y^2 - 1|/(y + 1) <= |y^2 - 1|`. With `eps0 = K p^2` and
`p (1 + 80 K) <= 1`, one has `K p^2 <= 1/80`, so

    2 eps0/(1 - 2 eps0) <= (1/40)/(39/40) = 1/39 < 1/20.

For the `O(p^2)` form, `K p^2 <= 1/4` gives `1 - 2 eps0 >= 1/2`, so `|y^2 - 1| <= 4 eps0` and
`|y - 1| <= 4 K p^2`. The endpoint inequalities are program theorems
`the_action_is_close_to_one` and `the_action_is_one_plus_O_p_squared`; `p_I = 1/(1 + 80 K)` is
positive with `80 K p_I^2 <= 1` by `the_threshold_is_positive`, and it is free of `d` because
`K` is. This gives SJ(2) and SJ(4) from C1.

## E. The action at infinity

`I_inf = (-2E)^(-1/2)` gives `1/(2 I_inf^2) = -E`, so

    1/(2 I_inf^2) - 1/2 = -(E + 1/2),

whose size is at most `eta p^2` by `|E + 1/2| <= eta p^2` (program theorem
`the_infinity_action_rearranges`). Section D with `y = I_inf`, `eps0 = eta p^2` and
`p <= p_inf` gives `|I_inf - 1| <= 1/39 < 1/20` and `|I_inf - 1| <= 4 eta p^2`. Also
`E <= -1/2 + eta p^2 < 0` for `eta p^2 <= 1/4`, so `-2E > 0` and `I_inf` is a positive real
(`the_total_energy_is_negative`). No band and no `d` enters. This is SJ(5).

## F. The physical-action route (SJ(1)-(2))

Under `(P)`, (A1) and section B give

    |1/(2 I_phys^2) - 1/2| <= |E+1/2| + rho|B_phys| + |Psi|
                           <= (eta + rho b1 + Lambda) p^2 = K_phys p^2,

using `0 < p <= 1` for `Lambda p^6 <= Lambda p^2`. Then section D with `K_phys` gives
`|I_phys - 1| <= 4 K_phys p^2` for `K_phys p^2 <= 1/4`, and `|I_phys - 1| <= 1/39 < 1/20` for
`p <= p_phys`. This route uses no normal-form identity, no `U1`, `F` or `D`, and no transfer:
only the exact note 95 identity, the definitions of `I_phys` and `I_inf`, the geometry, and the
regime bounds. It is strict on its own terms, conditional only on the J-source regime `(P)`.

## G. The changed-action route (SJ(3)-(4))

Under `(N)`, use (A2) and C1 directly:

    |1/(2 I^2) - 1/2| <= K_nf p^2.

Then section D with `K = K_nf` gives `|I - 1| <= 4 K_nf p^2` for `K_nf p^2 <= 1/4`, and
`|I - 1| <= 1/39 < 1/20` for `p <= p_nf`. This is the bound for exactly the action `I` that
appears in note 185 (1) and therefore in the consumer's `Em = -1/(2 I^2)`; no physical-to-changed
transfer and no identification of `B` with `B_phys` is used.

## H. The transfer cross-check, with explicit slack

The two routes also agree through the source's near-identity change. Note 183 section 1 states
that the canonical change is `O(p^6)` in the inner variables, with bounded derivatives on the
compact band; write `|I - I_phys| <= c6 p^6` (`p <= 1`). Since section D gives
`|I_phys - 1| <= 1/39`, the triangle inequality gives

    |I - 1| <= 1/39 + c6 p^6 <= 1/39 + 19/780 = 1/20

whenever `c6 p^6 <= 19/780`, i.e. `p <= p6 := (19/(780 c6))^(1/6)`. The arithmetic
`1/20 - 1/39 = 19/780` and `1/39 + 19/780 = 1/20` is exact, and the triangle inequality is
checked by `the_transfer_slack_is_exact` and `the_transfer_is_within_the_slack`. This is the
explicit combined threshold that attempt 1 left unstated. It is a cross-check only; SJ(4) stands
on section G alone. For the `O(p^2)` form the same transfer gives
`|I - 1| <= (4 K_phys + c6) p^2`.

## I. Adversarial counterexample search, and why no counterexample exists

Before proving the bounds, we tried to break the exact statement. The search is analytic; no
float is used as evidence.

* **Can the third body be close, `R p^2 -> 0`?** Write `H = |h|`, `h = Y x V`. Since
  `|h| <= R |V|`, `B_phys = |V|^2/2 - K/R >= H^2/(2R^2) - K/R`. Note 183 section 1 gives
  `H = sqrt(K)/p + O(1)`, so `H^2 = K/p^2 + O(1/p)`. Put `kappa = R p^2`, so `R = kappa/p^2`.
  Then, dividing by `p^2`,

      B_phys/p^2 >= K/(2 kappa^2) - K/kappa + o(1).

  As `kappa -> 0+` this lower bound is `+infinity`, contradicting `|B_phys| <= b1 p^2`. So the
  band forces `kappa` bounded below: `R p^2 >= c` is not an artificial extra assumption.
* **Can `R p^2 -> infinity`?** The same computation with the sign gives
  `B_phys/p^2 = K(1 - 2 kappa)/(2 kappa^2) + o(1)`, which tends to `0-` as `kappa -> infinity`.
  The band's lower end `-B_phys/p^2 >= b0 > 0` then forces `kappa` bounded above. So the compact
  band is exactly a bounded `kappa = R p^2`; both ends of the band are needed, and both are in the
  regime. This uses the source's `H = sqrt(K)/p + O(1)`; it is a consistency check, not part of
  the proof of SJ.
* **Can `E` be away from `-1/2`?** Then `(P)/(N)` fail; the statement is not asserted there. From
  `|E+1/2| <= eta p^2` and `|B| <= b1 p^2`, the inner energy satisfies
  `eps = E - rho B + Psi <= -1/2 + (eta + rho b1 + Lambda) p^2 < 0` for `p` small, so the inner
  ellipse is elliptic and `I_phys` is real. No hyperbolic case is missed.
* **Can the tidal denominator vanish?** The Taylor bound needs `r <= R/2`. If `r` were comparable
  to `R`, `Psi` could be `O(1)`; but `|q| <= rmax`, `R p^2 >= c` and `p <= p_geom` give
  `r/R <= rmax p^2/c <= 1/2`, so this is outside the regime for small `p`.
* **Can `U1` or `F` be large?** `|U1| <= cU X^3 p^12 <= p^2` for `p <= pU`; and
  `|F| <= cF X^3 exp(-b0/p^3) <= p^2` for `p <= pF`, because the exponential decays faster than
  `p^2`. Outside those thresholds they are not asserted to be `o(p^2)`.
* **Can the scalar step fail?** The map `eps0 -> 2 eps0/(1-2 eps0)` is increasing, so the worst
  case is `eps0 = K p^2 = 1/80`, giving `1/39 < 1/20`. An exact-rational scan over
  `K in {1,10,100,1000}` and `p in {1/1000,...,1/10}` with `K p^2 <= 1/80` gave the extreme
  values `I^2 - 1 = 1/49` and `1 - I^2 = 1/51`, both below `1/39`; this is evidence only, the
  proof is the increasing-function argument above.

Conclusion of the search: every way to make `|I - 1|` large violates one of the regime bounds or
the small-`p` thresholds; there is no counterexample inside the regime, and the statement makes
no claim outside it.

## J. The consumer, checked

The consumer was read in full, with its program. Its section 1 writes: "For
`|I - 1|, |I_inf - 1| <= 1/20`, `g` lies in `[3/4, 5/4]` (`the_factor_is_within_a_quarter_of_one`)
... `I = 1 + O(p^2)` by note 183 (read)." Its program `centred_D_is_t_times_g` uses
`t = (I - I_inf)/P`, `Em = -1/(2 I^2)`, `E = -1/(2 I_inf^2)`; its `energy_identity_is_exact`
states (NF) with `P = p^2`.

The consumer's `I` therefore has two readings, and this file supplies both:

* as **note 183's `I = sqrt(a)`**, the physical inner action: SJ(1)-(2) give the bound, with no
  normal-form input;
* as **note 185's changed action**, the `I` of (NF): SJ(3)-(4) give the bound directly, with no
  transfer and no `B_phys` identification.

`I_inf` is the same object in both readings, `(-2E)^(-1/2)`, and SJ(5) bounds it. Thus whichever
action the consumer's program means, its hypotheses `|I-1| <= 1/20` and `|I_inf-1| <= 1/20` are
exactly SJ(2)/(4) and SJ(5); its quoted `I = 1+O(p^2)` is SJ(2)/(4) in the `O(p^2)` form. No
consumer statement is weakened, no hypothesis is added, and no case is dropped. The consumer's
own `E-identity`, `J-far`, `J-traverse` and `J-conj` sorries are separate and are not touched.

## K. Sources actually read

* [Note 95](../notes/95-b-forced-pair.md) section 1. **Read.** The definitions `eps`, `B`, `E`,
  `Psi`, `lambda`, `rho`, and the units. These are definitions, not theorems.
* [Note 183](../notes/183-b-polar-torque.md) sections 1 and 2. **Read in full.** Section 1: the
  units, `L = s + rho h`, `E = -1/(2I^2) + rho B - Psi`, `I = sqrt(a)`, `p = rho sqrt(K)/|L|`,
  `H = sqrt(K)/p + O(1)`, `I = 1 + O(p^2)`, the band `0 < b0 <= -B/p^2 <= b1 < K/2`, the
  normal form (1) with `p^12 D` and `O(p^n)`, and "a rotation equivariant canonical change,
  `O(p^6)` in the inner variables and `O(p^7)` in the scaled outer variables". Section 2 was read
  and is not used.
* [Note 185](../notes/185-b-shrinking-band.md) sections 1 and 2. **Read.** `I_inf = (-2E)^(-1/2)`
  and `t = (I - I_inf)/p^2` (section 1); the identity (1) `E = -1/(2I^2) + rho B + U + F`,
  `U = -<Psi> + O(p^12 xi^3)`, `F = O(exp(-b0/p^3) xi^3)` (section 2); the compact-band bounds
  `r, |s| = O(1)`, `R >= const p^-2`, `xi = 1/(p^2R)`.
* [h4-k4-cnew-traverse-end-energy-tests](h4-k4-cnew-traverse-end-energy-tests.md) and its
  program `h4-k4-cnew-traverse-end-energy-tests.chem.py`. **Read in full.** See section J.
* [H-CLOSURE](H-CLOSURE.md). **Read**, for the strict-closure and second-agent rules.
* Chemlean's `docs/specs/language.md` and `docs/specs/every-case.md`. **Read**, before writing
  the program.
* [Note 52](../notes/52-b-averaging.md). **Not read.** Note 183 cites it for the averaging
  recursion behind (1); nothing here rests on it, and it is marked unread.
* No outside paper or textbook. No float run is used as proof; the exact-rational scan of
  section I is evidence only.

## L. What is joined by reading, and the exact residual

* **The note 185 (1) normal-form identity and its two remainder sizes**, including the
  `O(p^6)` inner change of note 183. These are the J-source premise. They are read from the named
  source and not re-proved in-tree; `h21-equivariant-normal-form` is itself conditional. They are
  needed only for the **changed-action** half, SJ(3)-(4). The physical-action half, SJ(1)-(2),
  does not use them.
* **The regime bounds `(P)`/`(N)`.** These are the J-source's own hypotheses, not claims of
  another leaf. The band, the energy scale and the compact geometry are what a J-source
  introduces; the consumer's counterexample supplies `E + 1/2 = o(p^2)` and the band.
* **`H = sqrt(K)/p + O(1)`** is used only in the consistency search of section I, not in SJ.
* **No claim of another leaf is used.** In particular the sibling leaves on `xi`, the tide, the
  band and the action are not premises; the tide bound of section B is proved from the note 95
  definitions.
* **No `sorry`, no open reduction, no missing case.**
* **The exact blockers to `strict_closed = true`.** (1) The source normal-form identity for the
  changed action is not proved in-tree. (2) H-CLOSURE's independent second-agent check of this
  pass. Making the source asymptotic strict would require re-proving note 183's averaging
  recursion and its error estimates inside the tree, which is the source's own content, not this
  leaf's obligation. The physical-action bound is already strict on its own terms.

## M. Checks and run results

Commands in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

    uv run chemlean three_bodies/leaves/h7-shared-1-h-i-close-to-one-a2.chem.py
    uv run chemlean --sorries three_bodies/leaves/h7-shared-1-h-i-close-to-one-a2.chem.py
    uv run ruff check three_bodies/leaves/h7-shared-1-h-i-close-to-one-a2.chem.py
    uv run ruff format --check three_bodies/leaves/h7-shared-1-h-i-close-to-one-a2.chem.py

Exact outputs:

    both actions are 1 + O(p^2) and within 1/20 of one for small p
    three_bodies/leaves/h7-shared-1-h-i-close-to-one-a2.chem.py: ok (15 theorems; resting 14 on assumptions)
    All checks passed!
    1 file already formatted

The first two lines are `chemlean` and `chemlean --sorries`; both exit `0`, and `--sorries` lists
no sorry. The 14 "resting on assumptions" are the `with given(...)` antecedents: the five
one-sided bounds, the reciprocal identities, the scalar hypotheses, and the example anchors. No
theorem is vacuous and none checks an `0 == 0` identity. The program uses exact rationals only;
no float literal appears. Markdown is under 500 lines.

`--sorries` on `general_theorem.chem.py` was **not** run: this leaf edits no file that program
imports, and the full-repo check belongs to the final judge. Only `h7-shared-1-h-i-close-to-one-a2.md`
and its `.chem.py` were written; no other file was edited, no commit was made, and chemlean was
not touched.
