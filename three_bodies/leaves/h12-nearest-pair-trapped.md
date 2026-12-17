# h12. The nearest pair is trapped (serves H1)

Status: **proved, except one named step** (the lower bound for the inner
energy, part (b) of the statement). Everything else is shown below, up to the
joins listed next. Scalar steps are in
[the program](h12-nearest-pair-trapped.totum.py). Since 2026-12-17 part (b)
rests on note 89 (3) as read in leaves h14 and h311 (h311's named sorry J1,
called through h14's `j1_note_89_3_is_read`) and on four checked scalar
steps; see "Part (b)" below. So `--sorries` lists that one shared gap and
none of this program.

## Joins by reading, and sources

Joins that nothing here checks:

* **J1. The Jacobi reduction.** With q, u, Y, V, r, R, s, h, ε, B, Ψ, ρ, K as in
  [note 95](../notes/95-b-forced-pair.md) section 1, the identities
  E = ε + ρB − Ψ and L = s + ρh hold at every time for any configuration,
  whichever pair is called "inner". E is the total energy over G m₁m₂/d,
  L is a fixed positive multiple of the total angular momentum about the centre
  of mass, and p = ρ√K/|L|. Read, not re-derived.
* **J2. Standard facts.** The total potential is
  −Σ μᵢⱼ/dᵢⱼ with μ₁₂ = 1, μ₁₃ = m₃/m₂, μ₂₃ = m₃/m₁. Kinetic energy is
  at least zero. Triangle inequality for lengths and for vectors. A continuous
  function on an interval takes every value between two it has taken.
* **J3. The safe prefix.** I take it to mean: all three gaps are at least one
  at every time of [0,T]. This is the weak floor of note 95, and it is the
  only meaning of "safe" used here. Whether a given orbit has such a prefix
  (that no pair hits) is the hypothesis NOHIT of
  [note 184](../notes/184-b-polar-band.md), not proved here.
* **J4. Part (b) only.** Note 89 (3), in the form quoted by note 95 section 2:
  a(1−|b|) ≥ 1 − O(R⁻³) while the floor holds over a full inner revolution.
  Since 2026-12-17 this is h311's J1, also h14's (note 89 (3) read in full
  there), in the form a(1−e) ≥ 1 − 2512γa⁴/R³ on a window of 7 axis units,
  given hypothesis (1) of note 89 at D = R/(2a).

Sources. I read the notes 95, 101, 183 and 184 (the sections that state
H = √K/p + O(1), I = 1 + O(p²) and "pair 12 remains closest"). **Note 89 was
only quoted** through note 95 and 101; part (b) rests on it and is marked a
sorry for that reason. No outside paper is used. No float run is used.

## What "h11" means here

The task name h11 is not defined in the repository. I use the hypotheses of
the proposed bound in note 184, nothing else:

* masses fixed and positive; units of note 95;
* at t = 0: pair 12 closest, all gaps ≥ 1, 0 < p < p₀,
  |E + 1/2| ≤ η p², −ρB ≥ b₀ p²;
* a safe prefix [0,T] in the sense of J3, with T ≥ τ₁ for a constant τ₁
  (τ₁ = 40 since 2026-12-17, see Part (b)). A shorter prefix is trivial for H, since
  speeds are bounded and the start has R ≤ ρK/(b₀p²).

Only E ≤ −1/4 (and, for (b), |E + 1/2| ≤ ηp²) is used from the energy
hypothesis. The condition −ρB ≥ b₀p² is **not used at all** and is only about
t = 0. In particular nothing is assumed about B at later times. That is the
point: B is allowed to rise through zero afterwards.

Constants C₁, c₁ and the C in the bounds on |s|, |h|, Ψ and ρB depend only on
the masses. The C in ε ≤ −1/2 + Cp² and in (b) also depends on η (it adds η
from |E+1/2| ≤ ηp²). No constant depends on p, T or the orbit. "Small p" means
p < p₀, with p₀ depending on the masses and η (it needs ηp₀² ≤ 1/4 so that
E ≤ −1/4). Also p = ρ√K/|L| is the definition in note 183; note 95 has
p = 1/√P, which agrees to leading order (read, not checked).

## Statement

**Lemma.** Under the hypotheses above there are constants C₁, c₁, C and p₀ such
that for 0 < p < p₀ and every t in [0,T]:

* **(i)** exactly one gap is at most C₁, and it is d₁₂; the other two satisfy
  d₁₃, d₂₃ ≥ c₁/p − C₁ > 3C₁. So pair 12 is the closest pair at every time
  of the prefix, and no other pair has a gap below c₁/p − C₁.
* **(ii)** r = |q| ≤ C₁; |s| ≤ C; |h| = √K/p + O(1); R ≥ c₁/p − 2C₁;
  |Ψ| ≤ C p²; ρB ≥ −C p²; ε ≤ −1/2 + C p², hence I = √a ≤ 1 + C p².
* **(b)** (named step) ε ≥ −1/2 − C p², hence ρB = E − ε + Ψ ≤ C p² and
  I = 1 + O(p²) in both directions.

So (i) and the upper halves of (ii) are proved. The lower half of I is
**reduced** to one precise statement (b).

## Proof of (i)

**Step 1. Speeds are bounded.** At time t the kinetic energy T and potential
U satisfy E = T + U (in the units of J1), with U = −Σ μᵢⱼ/dᵢⱼ ≥ −Σ μᵢⱼ
because every gap is at least one (J3). With E ≤ −1/4 this gives
0 ≤ T ≤ Σ μᵢⱼ =: κ. So every speed in the centre of mass frame is at most
a constant V₀.

**Step 2. The diameter is at least c₁/p.** Let D be the largest gap at time t.
Every body is within D of the centre of mass, so
|L| ≤ C_L D V₀ for a constant C_L. With |L| = ρ√K/p this gives
D ≥ c₁/p, where c₁ = ρ√K/(C_L V₀). This holds at **every** time, including
t = 0. So the case "pair 12 is closest at the start but the diameter is not yet
large" cannot occur. No separate initial diameter is needed, because L is
conserved and bounds the diameter from below at all times. (Consistently,
note 95 says "at all later times the diameter is at least a constant times
√P by the angular momentum bound".)

**Step 3. Some gap is at most C₁.** E ≤ −1/4 and T ≥ 0 give U ≤ −1/4, that is
Σ μᵢⱼ/dᵢⱼ ≥ 1/4. If every term were below 1/12 the sum would be below 1/4
(theorem `some_gap_is_small...`). So some term is at least 1/12, which gives
dᵢⱼ ≤ 12 μᵢⱼ ≤ C₁ := 12 max μᵢⱼ.

**Step 4. The other two gaps are large.** Let d₁ ≤ d₂ ≤ d₃ be the gaps in
order, so d₁ ≤ C₁ by Step 3 and d₃ = D ≥ c₁/p by Step 2. The three bodies make
a triangle, so d₃ ≤ d₁ + d₂, giving d₂ ≥ c₁/p − C₁ (theorem
`second_gap_is_large...`). Take p₀ so small that c₁/p₀ > 4C₁. Then
d₂ ≥ c₁/p − C₁ > 3C₁ ≥ C₁. Hence **at each fixed time** exactly one gap is
at most C₁ (the smallest), and the other two are at least c₁/p − C₁. In the
words of the task: if two gaps were both ≤ C₁, the third body would be within
2C₁ of the pair and the diameter would be at most 2C₁, contradicting
D ≥ c₁/p.

Steps 1 to 4 were done for one time at a time. They use only J1, the floor at
that time, E ≤ −1/4, and the value of |L|.

**Step 5. The identity cannot change (continuity).** Let g(t) = d₁₂(t).
Gaps are continuous in t on the prefix, because the three bodies never
coincide (floor) and the motion is continuous. By Step 4 and since d₁₂ must be
either the smallest gap or not,

    for every t in [0,T]:  g(t) ≤ C₁   or   g(t) ≥ c₁/p − C₁ > 3C₁,

and never both, and never a value in the open interval (C₁, c₁/p − C₁).
At t = 0 pair 12 is closest, so g(0) ≤ C₁. If g(t₁) were ≥ c₁/p − C₁ for some
t₁ in the prefix, the intermediate value theorem would give a time in [0,t₁]
where g takes a value in (C₁, c₁/p − C₁), say 2C₁. That time breaks Step 4.
Therefore g(t) ≤ C₁ on all of [0,T], that is, pair 12 is the closest pair at
every time. This is also the answer to "a swap would need the second gap to
fall from ≥ c₁/p to ≤ C₁": the gap cannot pass through the forbidden band, and
this needs neither a speed estimate nor equal gaps at a swap instant (at an instant of equal
gaps, Step 4 already shows the two smallest gaps cannot both be ≤ C₁, so no tie
occurs).

Remark on the other gaps: d₁₃, d₂₃ ≥ c₁/p − C₁ at all times, by Step 4 with
the closest pair equal to 12. This proves (i).

## Proof of (ii)

* r = d₁₂ ≤ C₁ by (i).
* |s| = |q × u| ≤ r|u| ≤ C₁ · 2V₀ (relative velocity). So |s| ≤ C.
* From L = s + ρh: ρ|h| lies between |L| − |s| and |L| + |s|. With
  |L| = ρ√K/p, ρ|h| = ρ√K/p + O(1), so |h| = √K/p + O(1)
  (theorem `total_spin_fixes...`).
* R = |Y| is the distance of body 3 from the pair centre, which is within r of
  each of bodies 1 and 2. So R ≥ d₁₃ − r ≥ c₁/p − 2C₁. And R ≥ 2r for small p.
* **Tide.** Ψ = λ[α/|Y+βq| + β/|Y−αq| − 1/R]. Each of |Y ± (·)q| lies in
  [R − r, R + r], and |1/x − 1/R| ≤ r/((R−r)R) ≤ 2r/R² (theorem
  `tidal_difference...`). So |Ψ| ≤ 2λ (α+β) r/R² ≤ C p². (The true size is
  p³ since the linear terms cancel, but p² is enough.)
* **Outer energy from below.** For the outer Kepler motion |V|² ≥ |h|²/R²,
  because |h| = |Y × V| ≤ R|V|. So with y = 1/R,
  B ≥ |h|²y²/2 − K y ≥ −K²/(2|h|²), by completing the square
  (theorem `outer_energy_is_at_least...`). With |h| = √K/p + O(1) this gives
  ρB ≥ −ρK p²/2 (1 + O(p)) ≥ −C p². This is an exact bound on B from the
  angular momentum, it needs no bound on |A| and no information on R beyond
  R > 0.
* **Inner energy from above.** ε = E − ρB + Ψ ≤ (−1/2 + ηp²) + Cp² + Cp²
  = −1/2 + C p² (I enlarge C). For small p we have x = Cp² ≤ 1/4 and
  ε < 0, so a = −1/(2ε) ≤ 1 + 4x (theorem `a_is_at_most_one_plus_four_x`).
  Then I = √a ≤ 1 + 2x = 1 + O(p²).

This proves (ii).

## Part (b), the one step not shown

(b) says ε ≥ −1/2 − C p², equivalently a ≥ 1 − O(p²) (and then I ≥ 1 − O(p²),
and also ρB ≤ C p²). It is **not** instantaneous. What I could show:

* From the radial equation, with r̈ = s²/r³ − 1/r² + (radial tide), the
  quantity (ε + 1/(2s²)) is at least zero, so ε ≥ −1/(2s²). This gives
  ε ≥ −1/2 when |s| ≥ 1. For |s| < 1 an orbit with ε < −1/2 can stay at
  r ≥ 1 for a long time if it is not near its periapsis, and so the floor at
  one instant says nothing.
* A window of constant length τ₁ with r ≥ 1 gives, by concavity of r when
  |s| < 1, only |s|² ≥ 1 − c for a constant c, not the O(p²) needed.
* The actual proof is note 89 (3): the tidal force is O(r/R³) = O(p³), and
  it must be followed over the long time on which the inner eccentricity
  can drift, so that the periapsis a(1−|b|) is still at least 1 − O(R⁻³).
  I did not read note 89. I only have its statement as quoted by notes 95
  and 101.

So the exact statement to be shown is:

> **(b′)** In the setting above, for every t in [0,T] with T ≥ τ₁:
> ε(t) ≥ −1/2 − C p².

It was carried in the program by the sorry
`inner_energy_floor_from_the_safe_prefix`. Since 2026-12-17 that theorem
calls h311's J1 through h14 (note 89 (3), read in full in h14 and h311) and
checks the rest. At each time t of a prefix of length T >= tau1 = 40: the window of 7
axis units is at most 7·2^(3/2) < 20 physical units (a ≤ 2 by (ii)), so it
fits on one side of t (h14's `the_window_of_seven_axis_units_fits_on_one_side`).
Hypothesis (1) of note 89 holds at D = R'/2 with R' = R/a ≥ c₁/(4p), c ≤ 1
and |w'| ≤ √2 |V| ≤ 2√2 V₀ (step 1) once p is small (`note_89_condition_1_holds_far_out` gives
the three explicit inequalities). So a(1−e) ≥ 1 − θ with θ = 2512γa⁴/R³,
and θ c₁³ ≤ 321536 γ p³ (`the_tidal_term_is_order_p_cubed`). Then
ε = −1/(2a) ≥ −1/2 − θ (`the_periapsis_floor_gives_the_energy_floor`), so
C = 321536γ/c₁³ for p ≤ 1. R ≥ c₁/p is enough for note 89 (3): its
hypothesis (1) asks only that R/a be large, not R ≥ c/p². The names and
this instantiation are read (program docstring, items 5 to 7). It is smaller than the original
claim. It gives I = 1 + O(p²) as in note 183 (which uses I = 1 + O(p²) in
section 1, with no proof either). It is where
a new proof of the type of note 89 is needed, now with R ≥ c₁/p only (the lemma
gives nothing better), and **not** R ≥ c/p², which holds only after (b′) via
|A| bounded.

Note what I did **not** use. Note 95 section 2 gets R ≥ const·P from a bound on
|A| that itself needs ε ≥ −1/2 − O(R⁻³). In this lemma no bound on |A| is
used for parts (i) and (ii). Only (b) needs the floor over a revolution.

## Consequences for note 184, section 1

* "Two closest pairs cannot tie for small p" is now a proof (Step 4).
* "Pair 12 remains closest" is now a proof (Step 5), using the floor at every
  time and E ≤ −1/4.
* "r and |s| stay bounded, H = √K/p + O(1)" is proved (ii). For
  "I = 1 + O(p²)" the upper half is proved and the lower half is (b′).
* The Hill-type escape in which body 1 or 2 leaves the pair is excluded the same
  way as a swap: it needs d₁₂ to jump from ≤ C₁ to ≥ c₁/p − C₁ (or d₁₃ the other way),
  and a continuous gap cannot cross the forbidden band (C₁, c₁/p − C₁). This uses only the floor on the prefix. It
  does not use that no pair hits after the prefix. A later hit is not
  prevented by this lemma. It only ends the prefix. That hit-or-not question
  is exactly NOHIT, which stays a hypothesis (J3).

## What is open or hand

* J1 to J4 above (read, not checked).
* (b′): since 2026-12-17 reduced to J4, that is h311's J1 (see "Part (b)").
* The existence of long safe prefixes: NOHIT.
* The lemma does not give a bound on R from above. That is H5, not this leaf.

## Checks run

`uv run totum three_bodies/leaves/h12-nearest-pair-trapped.totum.py` reports
"not finished (12 theorems; resting 2 on sorry, 12 on assumptions)" (totum
0.6.0, 2026-12-17). The assumptions are the `with given` blocks. `--sorries`
lists one gap, h311's J1. The full suite was not run, by instruction.
