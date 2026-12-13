# b4-m1-margin-c3-exact-invariant-attempt

Group `m1-margin`, node M1 of `LEAF_B.md`, outside subtree H. New-math attempt at the
exact-invariant / normalised-action route to a margin common to all trips.

Residuals covered: **m1-margin-r21** (normalised action), **m1-margin-r22** (far-leg normal
form), **m1-margin-r23** (divergent-class realisability), **m1-margin-r25** (sign coupling).

Program: `b4-m1-margin-c3-exact-invariant-attempt.chem.py`. `uv run chemlean FILE` prints
`ok` and `not finished (26 theorems; resting 5 on sorry, 7 on assumptions)`; ruff check and
ruff format check pass. `--sorries` lists exactly the five of section 8. No float is used.

**Status: reduced, with four precise verdicts.** Nothing here closes M1. The four parts of
the lemma settle as follows. (This is the second repair round. It tightened wording, corrected
stale section references and relabelled one program theorem to what it checks; no verdict changed
and no proved claim was weakened. Two previously unproved statements — that the compact phase is
not removable, and that r23 is closed without depending on Hypothesis (T) — are now stated
precisely as undecided and conditional respectively.)

| Residual | Verdict |
|---|---|
| r21 normalised action | **constant to all formal orders on the far leg** (formal; hand, from prior leaf positive-04 Theorem A; no uniform bound, since `C_k` grows with `k`); its **far-leg** change is `O(exp(-c T_out/T_in))` by the analytic adiabatic theorem (proved-conditional, quoted theorem); its **full-trip** change is not exponentially small unless the compact phase is phase-free: the compact phase contributes an `O(1)` phase-dependent term when it is not, so the full-trip bound is **refuted in that regime** and undecided in general; **no new exact first integral** exists (quoted Bruns/Poincaré) |
| r22 far-leg normal form | the exponent `k+1/2` of the first omitted multipole is proved **for every k** (exact exponent arithmetic); a uniform upper bound is conditional on the named analytic-uniformity sorry; sharpness per `k` is checked at `j = 2, 3` only; whether the **compact phase is removable by averaging** is **undecided** in the no-scale-separation regime (the scale argument is proved; the explicit scattering decision is the named sorry) |
| r23 divergent class realisability | **closed in the negative, conditional on a1's hand joins and Hypothesis (T)**: no true far sequence reaches `u_n <= 0`, so no divergent member of the abstract class `A` is realised. This is exactly Corollary E of leaf `b4-m1-margin-a1-turn-sandwich-jacobi-split` (sorry-free sandwich `(275/686) B/R <= u <= (345/343) B/R`, with the pair-change extension); the K6 route at `2325/4802` is the same inequality but rests on three textbook sorries and is superseded. `W(S)` infinite is quoted from note 108 and is moot |
| r25 sign coupling | **ruled out for every `q > 1`** (hand proof for every `q > 1`; mechanised for `q = 2, 3, 4, 5`; one-line limit sorry): the extremal orbit `u_{n+1} = u_n - K u_n^q` stays positive and has no uniform margin, so `\|d_n\| <= K u_n^q` cannot close M1 |

Two corrections of earlier leaves are recorded: (a) the far-leg exponential **is** available
(section 4c), contrary to `b4-m1-margin-positive-04` section 6, whose "abrupt switching"
objection compares the tide with its own rate and not with the inner frequency; (b) the
realisability gap of `m1o-no-summable-shortcut` is closed in the negative by the turn
sandwich, which leaf `b4-m1-margin-a1-turn-sandwich-jacobi-split` proves sorry-free, conditional
on a1's hand joins and Hypothesis (T) (the K6 route to the same statement rests on three
textbook sorries and is superseded here).

## 1. Sources, and the joins made by reading

Read in full for this task: `m1o-trip-net-signed-invariant.md`; `m1o-trip-map-normal-form.md`;
`m1o-no-summable-shortcut.md`; `r2-g4-ledger-K2-sign-coupling-monotone-trip-map.md`;
`r2-g4-ledger-K6-circular-equal-mass-realises-divergent-member.md`;
`b4-m1-margin-positive-04-normalised-action.md`; `b4-m1-margin-positive-02-exact-invariant.md`;
`b4-m1-margin-a1-turn-sandwich-jacobi-split.md`; `CORE-c1-drift.md`; `CORE-c2-m1.md`;
`LEAF_B.md`; `CONTINUE.md`; `B-NONH-AUDIT.md` section 6; `ROUND2.md` (m1o rows). The first
pass did **not** open `CORE-c2-m1.md`; a later check read it and `a1`, which is why r23 now
cites a1's sorry-free sandwich (section 5) instead of K6's three-sorry route.

| Source | Status |
|---|---|
| `b4-m1-margin-a1-turn-sandwich-jacobi-split.md` / `.chem.py` | **read.** Proves the sandwich `(275/686) B/R <= u <= (345/343) B/R` sorry-free, and its corollary `u_n > 0` at every far apocentre (with the pair-change extension). r23 cites it |
| `CORE-c2-m1.md` | **read** (later check). The node judge; it records a1's constant `275/686` and that K6's `2325/4802` "still rests on its own sorries" |
| Neishtadt, analytic adiabatic theorem (exponentially small invariant) | **quoted, not read.** Used only for section 4c; held as a named sorry, so nothing rests on it by reading alone |
| Bruns' theorem (only algebraic first integrals are `E`, angular momentum, centre of mass); Poincaré non-integrability | **quoted, not read.** Used only to say no new exact integral exists; named sorry |
| K6 textbook calculus (Jacobi split, tide bound `T1`, third derivative of `1/\|x\|`) | **quoted** from K6 section 2, which proves them by hand and holds them as sorries. Superseded for the sandwich by a1 |
| Notes 105 to 109 | **not opened this task.** All claims about them come through the four leaves above |

Joins that no program checks:

- **J-tide.** The quadrupole tide is `U = -(c a^2/(4 R^3))(1 + 3 cos 2g)`; taken from note 105
  through `m1o-trip-net-signed-invariant`. Not re-derived.
- **J-eq.** `eps' = -u . grad U` (textbook).
- **J-split.** The trip splits as `T = C o F`, `F` the far leg (`R >= S`), `C` the compact phase
  (from `m1o-trip-map-normal-form` section 3).
- **J-def.** A "turn" is an outer apocentre (`R' = 0`, `R'' <= 0`); the margin is
  `u_n = E_pair - E` at the turn (K6 J-def, `m2-turn-margin-formula`).
- **J-a1.** The turn sandwich `(275/686) B/R <= u <= (345/343) B/R` at a far apocentre with
  `R >= 8 r` is leaf a1's Theorem (sandwich), proved there sorry-free by elementary algebra (its
  hand joins J-geom, J-tri, J-rad, J-eq). a1 also gives the pair-change form
  `(275/686) B_min/R <= u <= (345/343) B_max/R`. This supersedes K6's Theorem S at the larger
  constant `2325/4802`, which rests on K6's three textbook sorries. The constants are re-checked
  here; the estimate is not.
- **J-all.** That the sandwich holds at *every* turn of an orbit with `R_n -> infinity` is a1's
  Hypothesis (T) / K6 section 9's sketch, used here as a hypothesis (same pair, `R_n >= 8 r_n`
  at every turn).

## 2. The setting, in one paragraph

`G = 1`. Inner pair `{i,j}`, reduced mass `mu`, relative vector `q`, `r = |q|`, pair energy
`eps`, pair action `I = mu/sqrt(-2 eps)`, `a = I^2/mu`. Outer body `k` at `Y`, `R = |Y|`,
direction `N`. One **trip** is launch (outward crossing `R = S`) to the next launch, split
`T = C o F`. The fast phase is the inner mean anomaly `M`, frequency `n ~ a^{-3/2}`; the slow
time is the outer leg, duration `T_out ~ S^{3/2}`. The adiabatic parameter is
`eps = T_in/T_out = (a/S)^{3/2}`. The **normalised action** `J_K` is the osculating `I` plus the
near-identity correction that removes the non-secular (`k != 0`) harmonics of `M`; it is the
adiabatic invariant of the inner motion.

## 3. r22: the far-leg normal form `N_k`, for every k

**Statement (N_k).** On the open far leg `F` (`R >= S`), for each `k >= 2` there are an analytic
near-identity `Psi_k` with `Psi_k - id = O(S^-3)`, `C^k` in the launch data, and a phase-free
averaged map `F0_k`, with

    |Psi_k F Psi_k^{-1} - F0_k|  <=  C_k S^{-(k+1/2)} = C_k (a/S)^{k+1/2}   on the launch set.

**Exponent, for every k (proved, exact).** A multipole of order `j` weighs `R^{-(j+1)}`. On the
far leg `R >= S` and the leg time is `O(S^{3/2})`, so its effect is
`S^{3/2-(j+1)} = S^{-(j-1/2)}`; the program checks `3/2 - (j+1) = -(j-1/2)` for a **symbol**
`j`. The first omitted multipole after keeping `j <= k` is `j = k+1`, of order
`S^{-(k+1/2)}` (program: `3/2 - ((k+1)+1) = -(k+1/2)` in the symbol `k`). The true remainder is
**larger** than the claimed `(a/S)^{k+1}` by `S^{1/2}` (`-(k+1/2) > -(k+1)`, exact). The
near-identity size `S^-3 < S^{-5/2}` cannot hide the `k = 2` octupole (`-3 < -5/2`). So the
exponent of the statement is wrong for every `k`, and the corrected exponent `k+1/2` is the order
of the first omitted multipole for every `k`. That `(a/S)^{k+1/2}` is an upper bound with an
explicit uniform constant `C_k` is the analytic-uniformity sorry below, not an exponent fact.

**Uniformity.** The leg integral of `R^{-(j+1)}` is `<= C' S^{3/2-(j+1)}` uniformly: on the
radial Kepler family the time element is `dt ~ R^{1/2} dR` and the integrand `R^{1/2-(j+1)}`
has exponent `< -1`, so it is maximised at `R = S`. Hence the bound is uniform in the launch,
given the outer elements. The **analytic uniformity** — an explicit `C_k` that may grow with
`k`, and `C^k` regularity of `Psi_k`, `F0_k` in the launch data — is the named sorry
`far_leg_normal_form_uniform_remainder`. That is the only part of `N_k` not shown here.

**Sharpness.** The bound is sharp at each `k` where the multipole `k+1` has a nonzero secular
part. At `j = 2, 3` this is checked in `m1o-trip-map-normal-form` (quadrupole mean `54/125`,
octupole mean `-498/625` at one orbit). For `j >= 4` it is a computation not done here; the
bound does not need it.

**Compact phase. Removability undecided (scale statement proved; explicit scattering is a named sorry).**
`C` runs at the outer pericentre `p_o`, which does not grow with `S` (`m1o-trip-map-normal-form`
section 3). On `C` the tide is of relative size `(a/p_o)^3`. If `p_o` is not much larger than
`a`, then `(a/p_o)^3 >= 1` and the fast/slow ratio `(a/p_o)^{3/2} >= 1`: the program proves
`w >= 1 => w^3 >= 1` with `w = a/p_o`. So there is **no small parameter for averaging** during
`C`, and the `S`-scaling remainder of `N_k` cannot control it. This scale statement does **not**
by itself decide whether `C` is phase-free. The decisive statement would be that
the pair's parabolic scattering map (`S -> infinity` limit of `C`) carries the inner phase at
order one; that is the named sorry `compact_phase_is_not_removable_by_averaging`, a single
scattering computation not done. In the opposite regime `p_o >> a`, averaging does work with
remainder `(a/p_o)^{k+1}` (the `N_k^C` of `m1o-trip-map-normal-form`), but `p_o >> a` is not in
M1's hypotheses.

Verdict r22: the exponent `(a/S)^{k+1/2}` is proved for every `k` (exact exponent arithmetic); the
uniform upper bound is conditional on the analytic-uniformity sorry. Whether the compact phase is
removable is undecided: the scale statement is proved and the explicit scattering decision is the
named sorry.

## 4. r21: the normalised action, and the absence of an exact invariant

**(a) Constant to all formal orders on the far leg (formal, shown).** The averaged normal form
`Hbar = mean_M(H)` is independent of `M`, so `{J, Hbar} = -dHbar/dM = 0` at every truncated
order; this is `b4-m1-margin-positive-04` Theorem A, and it is the same `a' = 0` of the
quadrupole secular system. It is a statement about the **averaged** flow: "constant to all
formal orders" does not by itself give a uniform bound, because the truncation constant `C_k`
grows with `k`.

**(b) The finite-section defect is a coboundary (shown).** At `R = S` the normalisation still
leaves the exact identity (program, `coboundary_identity_at_the_section`, a polynomial identity
in `rho, R', psi', n, sin 2g, cos 2g`):

    n rho^3 sin 2g = -(1/2) d/dt(rho^3 cos 2g) - (3/2) rho^4 R' cos 2g + psi' rho^3 sin 2g.

The first term is the **coboundary** the normalisation removes, of size `O(S^-3)`; it
telescopes over any number of trips (`a_coboundary_telescopes_but_a_constant_remainder_does_not`).
This is exactly the `S^-3` boundary term of the **osculating** action. The osculating action is
what has the power defect; the normalised action has removed it.

**(c) The far-leg change is exponentially small (proved-conditional).** The normalised action is
the adiabatic invariant. On the far leg the perturbation is a degree-2 trigonometric polynomial
in `M` and analytic in the slow variables for `R >= S > 0`, and it varies slowly: the change per
inner period is `O(eps)` with `eps = (a/S)^{3/2}`. The analytic adiabatic theorem then gives
`|ΔJ_K| <= C exp(-c/eps) = C exp(-c (S/a)^{3/2}) = C exp(-c T_out/T_in)` over the leg, off the
inner-outer resonance set (where it can be `O(1)`). The theorem is quoted and held as the named
sorry `analytic_adiabatic_theorem_on_the_far_leg`.

**Correction of `positive-04` section 6.** That leaf argued the exponential is unavailable
because "at `R = S` the tide is `O(S^-3)`, an `O(1)` fraction of its own rate, so the switching
is not slow." That compares the tide with its rate and omits the inner frequency. The adiabatic
criterion is the change of the slow data *per inner period*: `(dU/dt)/(nU) ~ (a/S)^{3/2} = eps`,
which is small on the far leg. So the far-leg exponential is available; the section defects are
(a) the power `S^-3` of the *osculating* action, which the normalisation removes, and (b) the
compact phase below. This correction is a hand argument and rests on the quoted theorem.

**(d) The full-trip change is not exponentially small unless the compact phase is phase-free.**
Through `C` the
perturbation is `(a/p_o)^3`, which is `O(1)` when `p_o` is not `>> a` (section 3). So the
per-trip change is

    d_n = (bounded coboundary part, O(S^-3)) + (compact-phase part, O(1) unless C is phase-free)
          + (far-leg remainder, exp small).

If `C` is not phase-free, the compact-phase part is a per-trip phase-dependent term that the
far-leg normal form does not control; in that regime the statement "`|ΔJ_K| <= C exp(-c T_out/T_in)`
for the full trip" is **false**. Whether `C` is phase-free is undecided (section 3), so whether the
full-trip bound holds in general is undecided. The closure condition is exactly:

> **(H-free).** The parabolic scattering map of the pair is independent of the inner phase.

Deciding (H-free) is the same named sorry as in section 3.

**(e) No new exact invariant (quoted).** "Or find another exact invariant" fails: the only exact
first integrals of the three-body problem are the energy, the angular momentum and the centre of
mass (Bruns), and there is no smooth independent first integral (Poincaré). Both are quoted, not
read, and held as the named sorry `no_new_exact_first_integral`. The normalised action is only
formal; it is not an exact invariant. So route M-i of `r2-g4-ledger` is not reached.

Verdict r21: formal invariance to all orders — proved; far-leg exponential — proved-conditional;
full-trip exponential — false where the compact phase is not phase-free, undecided in general
(compact phase); exact invariant — none (quoted).

## 5. r23: no true far sequence realises the divergent class (conditional)

The abstract class `A` of `m1o-no-summable-shortcut` treats `u_n` and `R_n` as independent, so
it contains members with `u_n -> -infinity` (its sections 2 and 4). The tie `u ~ B/R` at a turn
removes them. This is exactly Corollary E of leaf `b4-m1-margin-a1-turn-sandwich-jacobi-split`
(read; the node judge `CORE-c2-m1.md` records it as "margin iff bounded apocentres").

**Theorem (realisability, negative; conditional on J-a1 and J-all).** Let `(u_n, R_n)` be a **true far
sequence**: the margins and turn radii at the far apocentre turns of one kept pair, with
`R_n >= 8 r_n`. Then at every `n`

    (275/686) B / R_n  <=  u_n  <=  (345/343) B / R_n,    B = G m_3 M_p.

*Proof.* Leaf a1's sandwich (J-a1), proved there sorry-free. The lower side uses `R'' <= 0`
(apocentre). Program checks: `275/686 > 0`, `345/343 > 0`, `275/686 < 345/343`; from the lower
bound with `B, R > 0`, `u > 0`; given `u <= 0`, the lower bound fails (`u < (275/686) B/R`). []

Consequences.

1. **No divergent member is realised.** `u_n > 0` at every `n`; a member with `u_n <= 0` at some
   `n` (the divergent member, and the oscillating member with `liminf u_n = -infinity`) is not a
   true far sequence. This closes the realisability join of `m1o-no-summable-shortcut` section 6
   (`a_real_orbit_realises_a_divergent_member`) **in the negative** for far apocentres.
2. **A common margin iff bounded radii.** If `R_n <= S` at every turn then
   `u_n >= (275/686) B/S > 0` (program: given the lower bound and `R <= S`, show
   `u >= (275/686) B/S`). If `u_n >= u_* > 0` then `R_n <= (345/343) B/u_*` (program: given
   the upper bound and `u >= u_*`, show `R <= (345/343) B/u_*`). So `inf_n u_n = 0` iff
   `sup_n R_n = infinity`: the margin is lost exactly by unbounded returns (fate O), not by a
   sign pattern of `d_n`.
3. **`W(S)` infinite is moot.** `m1o-no-summable-shortcut` section 3 quotes note 108 section 5
   (`W(S)` infinite on unbounded returns). I did not recheck it. It does not matter for the
   divergent class: no true far sequence goes below zero at all; if the absolute work diverges,
   it does so with cancellation of sign, leaving `u_n` positive.

Conditions: a1's hand joins (J-geom, J-tri, J-rad, J-eq; no sorry), and the hypothesis that the
pair is kept with `R_n >= 8 r_n` at every turn (a1 Hypothesis (T) / K6 section 9 sketch). When
the pair changes, a1's extreme-pair-constant form gives
`(275/686) B_min/R <= u <= (345/343) B_max/R`, so the conclusion holds there too. The exact
instance of `m1o-no-summable-shortcut` section 2 (`R_n^3 = n + n_0`) fails the sandwich from a
finite trip; that was already checked in K6.

Verdict r23: closed in the negative, conditional on a1's hand joins (no sorry in a1) and on
Hypothesis (T) (pair kept with `R_n >= 8 r_n` at every turn, a1 section 1). This is
the main content of this leaf relative to `positive-04`, which did not address realisability;
relative to leaf a1 it is a restatement of a1's Corollary E, recorded here for the r23 slot.
Strict closure is not claimed: the residue is a1's hand joins plus Hypothesis (T).

## 6. r25: sign coupling, ruled out for every exponent

`r2-g4-ledger-K2` proves that for `|d_n| <= K u_n^3` no uniform margin follows (Theorem Q) and
sketches `q > 3`. I complete it for **every `q > 1`**.

**Theorem.** Fix `q > 1`, `K > 0`, and `0 < u_0 < K^{-1/(q-1)}`. Let `u_{n+1} = u_n - K u_n^q`
and `d_n = u_{n+1} - u_n = -K u_n^q`. Then

1. `0 < u_{n+1} < u_n` for every `n` (so the orbit is strictly decreasing and positive);
2. `u_n -> 0`;
3. `|d_n| = K u_n^q`, so the orbit lies in the class `{|d_n| <= K u_n^q}` with equality, and
   has **no uniform margin**.

*Proof.* (1) `g(u) = u - K u^q = u(1 - K u^{q-1})`; for `0 < u < K^{-1/(q-1)}` the factor
`1 - K u^{q-1}` lies in `(0, 1)`, so `0 < g(u) < u`. Since `u_{n+1} < u_n` keeps
`u_{n+1} < u_0 < K^{-1/(q-1)}`, the induction runs for every `n`. The program checks the one-step
inequality `0 < g(u) < u` symbolically for `q = 2,3,4,5` (given `u > 0`, `K u^{q-1} < 1`), and
mechanises the induction by `repeats` for `q = 2,3,4,5` from `u_0 = 1/2`: `u_n > 0` and
`u_n <= 1/2` for **every number of steps**. (2) A decreasing positive sequence has a limit
`L >= 0`. If `L > 0`, then `u_{n+1} = g(u_n) -> g(L)` by continuity and also `-> L`, so
`g(L) = L`, i.e. `K L^q = 0`, i.e. `L = 0`, a contradiction. Hence `L = 0`. This one-line limit
step is the named sorry `monotone_positive_power_orbit_converges_to_zero`. (3) `|d_n| = K u_n^q`
is equality in the class bound; `u_n -> 0` means for every `u_* > 0` some `n` has `u_n < u_*`,
so no `u_* > 0` bounds `u_n` from below. []

**Consequence for M1.** No bound of the form `|d_n| <= K u_n^q`, for any `q > 1`, closes M1 by
sign coupling: each such class contains the extremal member with no uniform margin. This is
consistent with r23: the extremal member has `u_n -> 0`, i.e. `R_n -> infinity` by the tie,
which is fate O; no true far sequence realises it. The only route to a common margin is the
**radius bound** (nodes R and O), which is M-iii and the original goal. The `K2` conclusion is
thus sharpened from `q = 3` (and a sketch for `q > 3`) to every `q > 1` by hand, with positivity
mechanised for `q = 2, 3, 4, 5`.

Verdict r25: ruled out for every `q > 1`; proved-conditional on the one-line limit sorry.

## 7. Why the exact-invariant route cannot close M1

The three routes of `r2-g4-ledger` section 6 against this leaf:

- **M-i (a new exact `J` with `u >= g(J)`) — not available.** No exact first integral beyond
  `E`, angular momentum, centre of mass (Bruns/Poincaré, quoted). The normalised action is
  formal, not exact.
- **M-ii (exact adiabatic invariance to all orders, summable remainder `< u_0`) — reached on the
  far leg, blocked at the compact phase.** Far leg: formal invariance (section 4a), bounded
  `S^-3` coboundary (4b), exponential change (4c, conditional on the quoted theorem). Compact
  phase: `O(1)` unless (H-free) (4d). So M-ii holds if (H-free) holds, so that the compact phase
  is phase-free, and the quoted far-leg theorem applies; without (H-free) the compact phase
  defeats it.
- **M-iii (an a priori `R_n` bound) — not reached.** By r23 this is equivalent to a common
  margin (r23 consequence 2), so it is the original goal.

So the exact-invariant attempt is not a shortcut: it reduces M1 to (H-free) plus the radius
bound, and the radius bound is M1 itself. The single sharpest next step is the explicit
parabolic-scattering computation deciding (H-free).

## 8. What is not shown (named sorries)

All in the program; hand proofs in the sections named. Five sorries.

1. `far_leg_normal_form_uniform_remainder` — analytic uniform remainder `C_k` (growing with `k`)
   and `C^k` regularity of `N_k` (section 3).
2. `analytic_adiabatic_theorem_on_the_far_leg` — the far-leg change of `J_K` is
   `O(exp(-c T_out/T_in))` off the resonance set (section 4c). Quoted Neishtadt.
3. `compact_phase_is_not_removable_by_averaging` — the parabolic scattering map carries the
   inner phase at order one; the single blocking step (section 3, 4d).
4. `no_new_exact_first_integral` — Bruns / Poincaré (section 4e). Quoted.
5. `monotone_positive_power_orbit_converges_to_zero` — the one-line limit step of section 6.

The turn sandwich is no longer a sorry here: it is leaf a1's sorry-free sandwich, cited as the
read-only join J-a1 (section 5). K6's `tide_sandwich_textbook_steps` (three textbook sorries) is
superseded.

Non-program joins: J-tide, J-eq, J-split, J-def, J-a1, J-all (section 1); and the correction to
`positive-04` section 6, a hand argument.

## 9. Interface to H, stated but not used

Nothing here uses subtree H; the polar band is excluded. The compact-phase hypothesis (H-free)
could be supplied inside the polar band by an invariant circle (H4 / H21 / the twist error),
but the sign and constants of that twist are H's to fix, and this leaf does not edit any
`h-*`, `r3-*`, `h4-*` or `CORE-H-*` file. The only signed dependency handed to H is: if an
exterior M1 orbit's phase-free compact phase is certified by an invariant circle in the band,
then (H-free) is met on that band. Left open.

## 10. Checks run

```sh
uv run ruff check three_bodies/leaves/b4-m1-margin-c3-exact-invariant-attempt.chem.py
uv run ruff format --check three_bodies/leaves/b4-m1-margin-c3-exact-invariant-attempt.chem.py
uv run chemlean three_bodies/leaves/b4-m1-margin-c3-exact-invariant-attempt.chem.py
uv run chemlean --sorries three_bodies/leaves/b4-m1-margin-c3-exact-invariant-attempt.chem.py
```

The first two pass. The third prints `ok` and `not finished (26 theorems; resting 5 on sorry,
7 on assumptions)`. The fourth lists the five sorries of section 8. No float is used. The full
checks (`ruff`, `pytest`, `--sorries` on `general_theorem.chem.py`) belong to the final judge and
were not run here.