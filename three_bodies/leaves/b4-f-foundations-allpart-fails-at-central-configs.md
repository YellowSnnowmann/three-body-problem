# b4-f-foundations-allpart-fails-at-central-configs

Node F3 (D-to-Q interface), kind new-math.  Covers residual IDs `f-foundations-r20`
(`f3-lagrange-test-gap`) and `f-foundations-r21` (`f3-allpart-fails-at-any-central-config`).
This leaf supersedes the **status headers** of those two leaves.

**Status: proved-conditional.**  The mathematical content is unchanged: at `E = 0` the `all_part`
test fails at the Lagrange homothetic orbit for every mass ratio, fails at every central
configuration by a factor `1/2`, and fails on a neighbourhood of a CP orbit.  What is new is
*which steps a program now shows* rather than a reader joining them:

- **J2 (Euler's identity) is mechanized.**  The virial identity `sum_i m_i x_i . a_i =
  -G sum_{i<j} m_i m_j / r_ij` is proved as a polynomial identity (`virial_identity`), and its
  consequence at a central configuration, `L0 I = U0`, is proved (`cp_virial_gives_L0_I`).  The
  earlier leaves **read** this.  No calculus is used: the identity is expansion and the
  triangle-free algebra of the centre of mass.
- **The mathematical content of J3 (the vector pull bound) is mechanized.**  The planar triangle
  inequality for two and three vectors (`triangle_inequality_two_vectors`,
  `triangle_inequality_three_vectors`), its engine Cauchy-Schwarz (`cauchy_schwarz_squared`), and
  the norm of a pull vector (`pull_vector_norm`) are theorems.  The earlier leaves **read** the
  triangle inequality.
- **J5a's engine is mechanized** (Cauchy-Schwarz), as above.

Three steps are **not** closed, each stated exactly:

- **J3'.  The concrete instantiation of the triangle inequality.**  chemlean proves the triangle
  inequality abstractly and each norm identity, but does **not** close the concrete instance in
  reasonable time: substituting the three pull vectors (rational functions of the coordinates
  with `sqrt` denominators) leaves the prover's search intractable.  Every tested form exceeded
  two minutes (section 3).  This is a limit of the search, not a gap in the reasoning; the
  instance is written out by hand (section 3) and a sample state is checked at the end of the
  program (`concrete_pull_bound_sample`).
- **J1.  The homothetic reduction.**  That a CP with radial velocity keeps its shape, and the
  size obeys `rho'' = -L0/rho^2`, is a differentiation step.  It is the one irreducible analytic
  join: it lifts the *instantaneous* refutation to the whole orbit.
- **J5b.  Continuity** of the state-to-pair-data map `x |-> (r_k, s_k)`.  Standard; not a
  polynomial-arithmetic step.

Strict closure is not met: J3', J1 and J5b stand.

## What `all_part` computes (read from the code)

`three_bodies/for_ever_parting.chem.py`, lines 92 to 118.  For each pair `k = (i,j)` with third
body `l`, `size = r_k`, `growing = (x_i-x_j).(v_i-v_j)/r_k = s_k`, `slow = s_k/2 = w_k`; if
`growing.least <= 0` it returns `None`.  With `share = 1/(w r)` for each pair, the loss of pair
`k` is `strength*((m_i+m_j) share[k] + m_l (others))`, `others` the two partner shares, and it
returns `None` unless `slow[k] - lost > 0`, i.e. unless, for every pair,

    s_k > w_k + G (m_i+m_j)/(w_k r_k) + G m_l/(w_a r_a) + G m_l/(w_b r_b).                  (A)

Multiplying (A) by `w_k r_k > 0` gives the equivalent pair test

    w_k^2 r_k  >  G [ (m_i+m_j) + m_l (w_k r_k)/(w_a r_a) + m_l (w_k r_k)/(w_b r_b) ]  =: G A_k.   (T)

The returned value is `None` iff (T) fails for some pair (or some `s_k <= 0`).

## The statements

**(1) Lagrange, every mass ratio.**  On the Lagrange homothetic `E = 0` orbit (all sides `r`,
speed `s > 0`), every pair fails (T).  The pair ratio `LHS/RHS` is `M/(2(M+m_k)) < 1/2`, and the
whole test's ratio (the binding pair, `m_k = m_max`) is `M/(2(M+m_max)) <= 3/8`, sharp at equal
masses.  The ratio tends to `1/2` as `m_k/M -> 0` and never reaches `1`: **no mass choice
passes**, however small the mass ratio.

**(2) Every central configuration, factor 1/2.**  At every CP `y` at `E = 0` with radial
(homothetic) outward motion, for every pair, `w_k^2 r_k <= G A_k/2 < G A_k`, so every pair fails
(T) by at least a factor two.  The factor `1/2` is sharp: the outer pair of a collinear (Euler)
configuration attains it.

**(3) Near a central configuration the failure persists.**  For each pair, a speed and a pair
distance within a relative `1/16` of their homothetic CP values give pair data that fail (T).  A
state within `eps = d_min min(rho, rho')/128` in positions and velocities of the CP homothetic
state has every pair's speed and distance within a relative `1/16`, so `all_part` returns `None`
on an open neighbourhood of every CP homothetic state.

## Sources and read status

| Source | Status |
| --- | --- |
| `three_bodies/for_ever_parting.chem.py` (`all_part`) | **Read** (code and docstring), lines 92 to 118. |
| `three_bodies/leaves/f3-lagrange-test-gap.md` | **Read.**  Its Lagrange derivation is re-done here. |
| `three_bodies/leaves/f3-allpart-fails-at-any-central-config.md` | **Read.**  Its factor-1/2 argument is re-done here. |
| `three_bodies/leaves/ROUND2.md`, `B-NONH-AUDIT.md` | **Read** (node F3, residuals r20 to r38). |
| Lagrange (1772), Euler; Marchal and Saari (1976); Saari and Hulkower (1981) | **Not read, not used.**  Every fact needed is derived below; the Euler quintic is not needed. |

## 1. The Lagrange orbit, every mass ratio (mechanized)

Take all sides `r`, centre `c`.  The pull on body `i` is `(G M/r^3)(c - x_i)`, so the motion is
homothetic (J1) with `r'' = -GM/r^2`.  The Lagrange inertia identity
`M sum m_i |x_i-c|^2 = sum_{i<j} m_i m_j |x_i-x_j|^2` (`lagrange_inertia_identity`) gives kinetic
`= (sigma/2M) s^2` and potential `= -G sigma/r`.  At `E = 0`, `s^2 r = 2 G M`
(`lagrange_zero_energy_gives_s_squared_r_equals_2GM`).  With `w = s/2`,
`w^2 r = G M/2` (`lagrange_w2r_is_GM_over_2`).  For pair `k` every ratio `(w_k r_k)/(w_a r_a)`
is `1`, so `A_k = M + m_k`, and the ratio is `M/(2(M+m_k))`.  This is `< 1/2` for every `m_k > 0`
(`every_pair_ratio_is_below_one_half`); the whole test binds on `m_max >= M/3`, giving at most
`3/8` (`whole_test_ratio_is_at_most_three_eighths`), attained only at equal masses
(`equal_masses_attain_three_eighths`).  The ratio is constant in time (`r` cancels), so waiting
does not help.  Only J1 (the homothetic reduction) enters; no triangle inequality is used.

## 2. The central-configuration machinery (mechanized)

Fix a CP `y` with centre `c`, `a_i(y) = -L0 (y_i - c)`, `L0 > 0`, and `I = sum_i m_i |y_i-c|^2`.

**Virial identity** (`virial_identity`).  With `a_i = sum_{j != i} G m_j (x_j-x_i)/r_ij^3`,

    sum_i m_i x_i . a_i = -G sum_{i<j} m_i m_j / r_ij =: -U0.

This is a polynomial identity: write the sum over ordered pairs and use
`(x_i-x_j) . (x_i-x_j) = r_ij^2`.  No calculus.

**CP consequence** (`cp_virial_gives_L0_I`).  At a CP `a_i = -L0(x_i-c)`, and with
`sum_i m_i (x_i - c) = 0` (the centre of mass),

    sum_i m_i x_i . a_i = -L0 sum_i m_i x_i . (x_i - c) = -L0 I,

so `L0 I = U0`.  This is J2, now a theorem.

**Energy** (`homothetic_energy_zero`).  On the radial motion `v_i = rho'(y_i-c)`, so
`E = I rho'^2/2 - U0/rho = I(rho'^2/2 - L0/rho)`.  At `E = 0`, `rho'^2 rho = 2 L0`.  With
`r_k = rho a_k` this gives `w_k^2 r_k = (1/2) r_k^2 (-r_k'')` and
`w_k^2 r_k = L0 a_k^3/2` (`w2r_equals_half_L0_a_cubed`).

## 3. The pull bound (J3 mechanized, J3' by hand)

Let the pair be `k = (i,j)`, third body `l`, the other pairs `a = (i,l)`, `b = (j,l)`.  Newton:

    a_i - a_j = u + v + w,
    u = -G(m_i+m_j)(y_i-y_j)/r_k^3,   v = G m_l (y_l-y_i)/r_a^3,   w = -G m_l (y_l-y_j)/r_b^3.

By `pull_vector_norm`, `|u| = G(m_i+m_j)/r_k^2`, `|v| = G m_l/r_a^2`, `|w| = G m_l/r_b^2`.  By the
triangle inequality (`triangle_inequality_three_vectors`, mechanized):

    |a_i - a_j| <= |u| + |v| + |w| = G A_k / r_k^2.                                        (2)

At a CP the motion is homothetic (J1), so `a_i - a_j = rho''(y_i-y_j)` and
`|a_i - a_j| = -r_k'' = L0 a_k` (sections 1, 2).  Hence `L0 a_k^3 <= G A_k` and, with section 2,

    w_k^2 r_k = (1/2) r_k^2 (-r_k'') = L0 a_k^3/2 <= G A_k/2 < G A_k,                       (3)

so (T) fails for every pair by a factor two (`pull_bound_gives_the_factor_two`).

**Sharpness** (`euler_collinear_outer_pair_is_exactly_one_half`).  For collinear bodies at
`x_1 < x_2 < x_3`, the three vectors in (2) are parallel, so the inequality is an equality:
`|a_1-a_3| = G A/(x_3-x_1)^2`.  The outer pair of every Euler CP therefore gives `w^2 r = G A/2`
exactly.  (An exact symmetric instance for all masses is also in the earlier leaf; the collinear
identity here is the general statement.)

**What is not mechanized (J3').**  The step "substitute the concrete
`u, v, w` above into `triangle_inequality_three_vectors`" is not closed by the prover.  The
ingredients are each theorems, and the general triangle inequality is a theorem, but the concrete
instance is a search over the rational functions `u, v, w` with `sqrt` denominators, and the
prover does not terminate.  Tested forms (scratch programs, not kept: the squared and unsquared
bound in 1 to 6 coordinate unknowns with the pair distances as further unknowns; the same routed
through the abstract lemma `pull_bound_abstract`; the squared bound with the three
Cauchy-Schwarz instances supplied as hints) all exceeded two minutes without closing.  The
instantiation is mechanical substitution
once the identification `a_i - a_j = u + v + w` (Newton's law) and the three norms are fixed, so
the gap is the search, not the mathematics.  A concrete sample state (the `3-4-5` triangle,
`concrete_pull_bound_sample`) closes in under a second and shows the bound is non-vacuous.  A
second round retried the instance directly (the prover stops on a large unsquared goal) and as
three norm identities composed through `pull_bound_abstract` (no closure within two minutes),
with the same outcome; the obstruction stands.

## 4. Near a CP (the rational core, mechanized; J5a and J5b stated)

Write `a = r_k`, `b = r_a`, `c = r_b` at the CP, `A0 = (m_i+m_j) + m_l a^2/b^2 + m_l a^2/c^2`,
`T0 = L0 a^3/2`, `R0 = G A0`.  The pull bound is `T0 <= R0/2` (`the_cp_margin_is_half_the_loss`).
Suppose each pair speed `s, s_a, s_b` is within a relative `1/16` of its CP value
(`rho' a, rho' b, rho' c`) and so is each pair distance `a, b, c`.  Then the products
`P = s a`, `Q = s_a b`, `Re = s_b c` lie within a factor `(17/16)^2` above and `(15/16)^2` below
their CP values (these are the mechanized hypotheses of the box; a state reduction delivering
every speed and distance within `1/16` gives exactly this).  With
`H = (17/16)^3`, `g = (15/16)^2/(17/16)^2 = 225/289`:

1. left `= s P/4 <= T0 H` (`perturbed_left_is_at_most_T0_times_H`);
2. right `>= R0 g` (`each_ratio_is_at_least_its_cp_value_times_GG`,
   `perturbed_right_is_at_least_R0_times_GG`);
3. `T0 <= R0/2` and `H/2 < g`, exact `4913/8192 < 225/289` (`the_relative_constants_leave_room`);
4. so left `<` right (`near_cp_pair_data_fails_the_test`).

**From a state to pair data (J5a, J5b).**  For `|x_i - rho y_i| <= eps` and
`|v_i - rho' y_i| <= eps`, with `A = (x_i - rho y_i) - (x_j - rho y_j)`,
`B = (v_i - rho' y_i) - (v_j - rho' y_j)`, `|A|,|B| <= 2 eps`, and `R_k = rho(y_i-y_j)+A`,
`P_k = rho'(y_i-y_j)+B`:

    |r_k - rho a| <= |A| <= 2 eps,                                                          (D1)
    |s_k - rho' a| (rho a - 2 eps) <= 2 a eps (rho + 2 rho') + 4 eps^2.                     (D2)

(D1) is the reverse triangle inequality; (D2) is Cauchy-Schwarz and `(a-b)(a+b) = a^2-b^2` on
`R_k.P_k - rho' a r_k`.  These are J5a.  With `eps = d_min min(rho,rho')/128`, `d_min = min(a,b,c)`,
both relative errors are at most `1/16` in either ordering of `rho` and `rho'`
(`state_radius_gives_the_relative_distance_bound`,
`state_radius_gives_the_relative_speed_bound_when_rho_is_the_smaller`,
`state_radius_gives_the_relative_speed_bound_when_rhop_is_the_smaller`).  The three arithmetic
steps are mechanized; the two Lipschitz bounds (D1), (D2) are the join J5a, whose engine
(Cauchy-Schwarz) is mechanized but whose concrete instance shares the obstruction J3'.  J5b —
that `x |-> (r_k, s_k)` is continuous on the open set of positive distances, so a pair-data
neighbourhood pulls back to a state neighbourhood — is standard; it is implied by the Lipschitz
bounds (D1), (D2) and so adds no separate gap.  The ball of radius `eps` itself is the open
neighbourhood the statement needs.

## 5. Program results (exact)

```
uv run chemlean three_bodies/leaves/b4-f-foundations-allpart-fails-at-central-configs.chem.py
  -> ok (27 theorems; resting 20 on assumptions)
uv run chemlean --sorries <same>   -> ok (27 theorems; resting 20 on assumptions), no sorry
uv run ruff check <same>           -> All checks passed!
uv run ruff format --check <same>  -> 1 file already formatted
```

The 20 "on assumptions" are the `given`-conditional algebraic implications (each stated in its
theorem); they are conditional theorems, not gaps.  Every number is exact
(`H = 4913/4096`, `g = 225/289`, `LO = 225/256`, `HI = 289/256`, `3/8`, `4913/8192`); no float is
used.  Time to check: about six seconds.

## 6. The joins, counted

1. **J1** — homothetic motion and `rho'' = -L0/rho^2` (differentiation).  **Hand**; the one
   irreducible analytic input.
2. **J2** — Euler's identity.  **Mechanized** (`virial_identity`, `cp_virial_gives_L0_I`).
3. **J3** — triangle inequality.  **Content mechanized**; the **concrete instance (J3')**
   is the obstruction of section 3.
4. **J4** — that `all_part` computes (A)/(T): **read** from the code, quoted above.
5. **J5a** — the Lipschitz bounds (D1), (D2): **engine mechanized**, concrete instance shares J3'.
6. **J5b** — continuity of the state-to-pair-data map.  **Implied by J5a**, so not a separate gap.

There is no `sorry` and no open reduction.  Strict closure is not met because J1, J3' (with the
concrete J5a instance) and the code read J4 are not shown by a program.

## 7. What this settles, and what it does not

**Settled for F3.**

- Residual `f-foundations-r20`: the Lagrange refutation re-proved for all masses, per-pair
  `< 1/2`, whole-test `<= 3/8`; no mass ratio passes.
- Residual `f-foundations-r21`: the factor-1/2 bound at every CP, sharp at the Euler outer pair,
  for all masses; J2 and the content of J3 are now theorems, not reads.
- `near_cp_fails_all_part` is a checked rational core plus a mechanized arithmetic reduction to a
  state neighbourhood of radius `d_min min(rho,rho')/128`; the two Lipschitz bounds are J5a.

**Not settled.**

- J3' (the concrete triangle-inequality instance) is a provable obstruction of chemlean's search,
  not of the mathematics.  A new rule would not be needed to *state* the step; the step is
  substitution.  A tractable reduction of the search, or a coordinate-free norm primitive in
  chemlean, would close it; both are outside this leaf.
- J1 needs a differentiation rule, which chemlean does not have.  It is needed only for the
  orbit-wide statement, not for the instantaneous refutation at the CP homothetic E = 0 state.
- No new certifiable family is produced: `all_part` fails at every CP for every mass choice, so
  the strict test cannot be weakened "for free" into an F3 certificate.  This does not say every
  completely parabolic orbit tends to a CP (`f3-cp-structure`, not this leaf).  The general
  `all_part` verdict remains "not the E = 0 verdict".
