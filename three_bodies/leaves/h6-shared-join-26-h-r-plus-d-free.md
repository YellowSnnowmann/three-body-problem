# h6-shared-join-26-h-r-plus-d-free: the inner radius `r` on the safe prefix is at most 4

Shared join **26** (type **J-source**, a citation of a uniform bound). It closes, once, the read
join that [h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md) carries as **r-plus** in its
sections 7 and 9, and that its program takes as the hypothesis `r <= rplus`. The shared fact is:

> On the safe prefix the physical inner separation `r` obeys `r <= r_+ = 4`, and `r_+` depends
> neither on the band width `d` nor on `p` (for `0 < p <= p_0`).

This file gives the exact source, the explicit constant, and the machine-checked algebra that turns
the citation into `r_+ = 4`. It does **not** re-derive the cited estimate and does not claim strict
closure.

**Status: proved-conditional; `strict_closed = false`.** The radius `r <= 4` is proved, and the
constants are explicit, **conditional on one scalar source bound**: the note 185 section 2 sentence
that the physical inner energy is at most `-1/2 + O(p)`. That scalar bound is a **read join**, not a
chemlean fact. It is the single residual of this leaf. No `sorry`, no open reduction, no missing
case in the passage from it to `r_+ = 4` and to the consumer's substitution. This leaf adds no
read join beyond the one it centralizes.

---

## 1. The shared statement

Use the units and notation of note 95 section 1, in particular

```
r = |q|,          u = q-dot,          u2 = |u|^2,
eps = u2/2 - 1/r                      (the physical inner energy, note 95 section 1).
```

Here `q` is the inner relative position and `u` its velocity, both physical (not the exterior-chart
coordinates of note 185 section 2).

**SJ (inner radius bound).** There is `r_+ = 4`, independent of `d` and of `p`, such that at every
point of a safe prefix with `0 < p <= p_0` (for a fixed small `p_0`) the physical inner separation
satisfies

```
r <= r_+ = 4.                                                              (SJ)
```

The constant `4` is not sharp; any fixed number above the supremum of `r` works. What matters for
the consumer is only that the constant exists, is finite, and is free of `d`.

**The cited scalar bound (E).** Note 185 section 2 states, on the safe prefix, that the physical
inner energy lies between `-1` and `-1/2 + O(p)`:

```
-1 <= eps <= -1/2 + O(p).                                                 (E)
```

For `p <= p_0` with the `O(p)` constant times `p_0` at most `1/4`, (E) gives

```
eps <= -1/4.                                                              (E')
```

(E) is read from note 185 section 2; `(E')` is `(E)` with the threshold made explicit. The rest of
this file is exact algebra from `(E')`.

## 2. From the cited energy bound to `r_+ = 4`

This is the whole content of the join, and it is machine-checked.

`eps = u2/2 - 1/r` and `u2 = |u|^2 >= 0` give `eps >= -1/r`, i.e. `1/r >= -eps`. With `(E')`,
`-eps >= 1/4`, hence

```
1/r >= 1/4,          so          r <= 4.                                  (SJ)
```

Equivalently, multiplying `eps = u2/2 - 1/r` by `r > 0`:

```
r * eps = r * u2 / 2 - 1  >= -1,       so       r * (-eps) <= 1.
```

With `-eps >= 1/4` this is `r/4 <= 1`, i.e. `r <= 4`. Both forms are checked by the companion
program (`the_radius_is_at_most_minus_one_over_the_inner_energy` proves `r * (-eps) <= 1`;
`eps_at_most_minus_a_quarter_gives_radius_at_most_four` proves `r <= 4`). The derivation uses no
differential equation: it is the observation that kinetic energy cannot be negative, so the inner
energy cannot be smaller than `-1/r`.

**Why `r_+` is free of `d`.** `(E)` is a bound on one physical state at one point of a safe prefix.
Its right side is `-1/2 + O(p)`: the fixed mass data and `p` enter, the band width `d` does not. The
safe-prefix restriction is the weak floor, not an interval of width `d`. Hence `(E')`, and therefore
`r_+ = 4`, are independent of `d`. Changing `d` alone changes no term in the derivation. Section 2's
program records this formally by adjoining an arbitrary `d > 0` to the substitution
(`the_substitution_does_not_use_d`).

**This is why the note says `r, |s| = O(1)`.** The note 185 section 2 line is exactly `(E)`; the
note also records the semimajor-axis form "between `1/2` and `1 + O(p)`", which is the same statement
through `eps = -1/(2 a_inner)`. `SJ` is the elementary consequence the consumer needs.

## 3. Consumer

Only one consumer is listed in the task.

* **[h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md)**. Read in full this pass (the
  file is beside this one; 11 sections plus the program).

  * **Section 7**, "Where `r_+` comes from (join r-plus)", is this join verbatim: "`r <= r_+` on the
    safe prefix with `r_+ = O(1)` appears in note 185, section 2 (read) ... `r_+` is free of `d`.
    Read only; nothing here re-derives it."
  * **Section 9** lists **r-plus** among the joins: "`r <= r_+`, `r_+` free of `d` (section 7).
    Read, not a sorry."
  * **Section 5** uses it in `the_tidal_potential_bound`: `3 G m3 mu r^2/R^3 <= G m3 M r_+^2 p^6
    xi^3`, from `r <= r_+`, `xi p^2 R = 1` (so `1/R^3 = p^6 xi^3`) and `3 mu <= M`. The constant
    `C_Psi = G m3 M r_+^2` is "free of the band width `d`".
  * **Section 11** records that strict closure of the consumer still needs "the read fact r-plus"
    discharged. This file supplies the exact statement and the explicit constant, but it remains a
    read at the source, so it does not by itself discharge that strict-closure item.
  * **Its program** (`h4-k4-cnew-mean-tide-bound.chem.py`): header lines 1-30 and the theorem
    `the_tidal_potential_bound` at line 526 were read. The theorem takes `r <= rplus` as a
    hypothesis together with `xi * p * p * R == 1`, and derives
    `3*G*m3*mu*r*r/R**3 <= G*m3*M*rplus**2*p**6*xi**3`. The `rplus` symbol is exactly `r_+`; the
    program does not derive the bound on `r`, only the substitution. Section 4 here checks that
    substitution with the same algebra.

  **The instance.** The consumer's `r_+` is any finite constant with `r <= r_+` uniformly on the
  prefix. This file supplies `r_+ = 4`, so the consumer's hypothesis `r <= rplus` is met with
  `rplus = 4`, and its `C_Psi = 16 G m3 M` is free of `d`. Nothing in the consumer's statement is
  weakened: it asked for a uniform finite constant free of `d`, which `SJ` provides.

**Related uses in the same consumer (not the listed join).** Section 2 uses `r <= R/2` and section
4 uses `w = r/R <= 1/2`, i.e. `r <= R/2`. The same note 185 section 2 sentence also states
`R >= const p^{-2}`. With `r <= 4` and `R >= c p^{-2}`, one gets `r/R <= (4/c) p^2 <= 1/2` for
`p <= p_0`. So the same citation, read together with the same sentence's `R` bound, supplies those
too. They are carried in the consumer as part of **G-geom**, not as r-plus, and this file does not
claim to close G-geom. It records only that the r-plus citation is consistent with them.

## 4. The consumer's substitution, checked

The companion program reproduces the algebra the consumer performs after its mass step:

* `the_tide_factor_substitution`: for `G, m3, M, R, p, xi > 0`, `r >= 0`, `r_+ >= 0`, `r <= r_+`
  and `xi p^2 R = 1`, it proves
  `r^2/R^3 <= r_+^2 p^6 xi^3` and `G m3 M r^2/R^3 <= G m3 M r_+^2 p^6 xi^3`.
* `the_substitution_does_not_use_d`: the same conclusion with an additional `d > 0` in the
  hypotheses. Since `d` occurs in no other hypothesis and in no side of the conclusion, the bound
  does not depend on it.

With `r_+ = 4` these read `G m3 M r^2/R^3 <= 16 G m3 M p^6 xi^3`. This matches
`the_tidal_potential_bound` up to the consumer's own `3 mu <= M` step, which that program already
checks.

## 5. Sources actually read

* **[Note 185](../notes/185-b-shrinking-band.md) section 2, `H61`.**
  **Read** the section in full (lines 53 to 112), plus section 1's statement (lines 23 to 51) and
  section 6 `H65` (lines 380 to 410) for the "bounded binary diameter" wording. The quoted lines:

  - "On such prefixes note 95 section 2 gives uniformly `r, |s| = O(1)`, `H = sqrt(K)/p + O(1)`,
    `R >= const p^{-2}`, `|V| = O(p)`, `|b| = O(p^2)`."
  - "Since `B >= -K/R` and `r >= 1` the physical inner energy lies between `-1` and `-1/2 + O(p)`.
    Hence its semimajor axis lies between `1/2` and `1 + O(p)`."

  Section 6 also says "Absorb the bounded binary diameter by increasing `C`", i.e. it treats the
  boundedness of `r` as an input, not something it reproves. Nothing in this file rests on a part
  of note 185 not listed here.

* **[Note 95](../notes/95-b-forced-pair.md) sections 1 and 2.** **Read** lines 33 to 176.
  Section 1 defines `r = |q|`, `u`, `eps = |u|^2/2 - 1/r`, `R = |Y|`, `B = |V|^2/2 - K/R`, and says
  `L` and `E` are conserved. Section 2 is the source of the note 185 sentence: "Under the weak
  floor velocities in the centre frame are bounded by energy, and the closest gap is bounded above
  by `(1+lambda)/(-E)` ... At all later times the diameter is at least a constant times `sqrt(P)` by
  the angular momentum bound. Two different closest pairs cannot tie. Thus `r` and `s` stay
  bounded." This is the dynamical argument behind `(E)`; this file cites it only through note 185.

* **[h4-k4-cnew-mean-tide-bound](h4-k4-cnew-mean-tide-bound.md).** **Read in full**, all eleven
  sections, including section 7 (r-plus), section 9 (the joins), section 5
  (`the_tidal_potential_bound`) and section 11 (what still blocks the parent).

* **[h4-k4-cnew-mean-tide-bound.chem.py](h4-k4-cnew-mean-tide-bound.chem.py).** **Partly read**:
  the header (lines 1 to 30) and `the_tidal_potential_bound` (lines 526 to 586). The unread parts are
  the geometry and multipole sections, which are not premises of the radius substitution.

* **[H-CLOSURE](H-CLOSURE.md).** **Read** in full, for the strict-closure rule ("no join made only
  by reading") and the list of read joins (notes 183 to 187, note 95, note 89). Used to set the
  status, not as a mathematical premise.

* **[Note 184](../notes/184-b-polar-band.md) sections 1, and [note 101](../notes/101-b-cubic-clearance.md)
  sections 1 and 2.** **Read** for confirmation that the same argument is used elsewhere: note 184
  section 1 ("The weak floor bounds all speeds and energy bounds the nearest gap ... Consequently `r`
  and `|s|` stay bounded") and note 101 section 2 ("On a safe future the nearest pair stays fixed,
  `|h - h_0|` is bounded, `R >= const P` ... This argument used energy and the floor only"). They
  confirm `(E)` is a hand/dynamical input, not an algebraic one. They are context, not premises.

No outside paper or textbook was used. No float run.

## 6. The joins made by reading

* **J-source r-plus.** The single premise not checked by a program is `(E)`: on a safe prefix the
  physical inner energy is at most `-1/2 + O(p)`. It is read from note 185 section 2, which reads it
  from note 95 section 2 and note 89 (3), together with the exterior chart of note 52. This is the
  read join this file centralizes. Everything this file adds (`r * (-eps) <= 1`, `r <= 4`, the tide
  substitution, the `d`-independence of the algebra) is machine-checked.

* **No other join.** The definition `eps = |u|^2/2 - 1/r` is note 95 section 1's definition, not an
  assertion. `u2 = |u|^2 >= 0` is a square. The chart relation `xi p^2 R = 1` is the definition of
  `xi`. None of these is a read.

## 7. The exact blocker to strict closure

`strict_closed = false`, and the blocker is precise.

1. **`(E)` is a dynamical estimate, not algebra.** It is not derivable from the definitions in
   chemlean. It rests on note 95 section 2's uniform control (energy bounds the closest gap;
   angular momentum bounds the diameter from below; the closest pair cannot tie) and on note 89
   (3) (`a_inner (1 - |b|) >= 1 - O(R^{-3})`) and on note 52's exterior chart. Reading any of those
   is a **new read join**, which this task forbids. So a self-contained proof inside this leaf is
   not available: the only route to `r <= 4` inside the tree's own framework is exactly the source
   read this leaf records.

2. **No new chemlean rule is needed.** The missing step is a bound in real dynamics, not a rule of
   proof. chemlean has no ODE, limit or real-analysis base, so a new `certificates.py` rule would
   not turn `(E)` into a checked statement. For that reason this file does **not** propose a
   chemlean PR, certificates change, test or ADR: none is essential, and adding one would not close
   the gap.

3. **No second-agent check.** As [H-CLOSURE](H-CLOSURE.md) requires, the join would also need an
   independent reader; this single-agent pass cannot supply that.

**What would close it.** Either a genuinely checked derivation of `(E)` (which would be a new
dynamical proof, likely itself a large leaf, and would replace this citation rather than extend it),
or accepting note 185 section 2 as a named input of the tree. Until then `SJ` is
`proved-conditional` on `(E)`, and `strict_closed = false`. This is a citation of a uniform bound;
it is not a proof of one, and it is not called strict.

## 8. What is machine-checked

Program `h6-shared-join-26-h-r-plus-d-free.chem.py`, 4 theorems, all resting only on their
`with given(...)` hypotheses:

* `the_radius_is_at_most_minus_one_over_the_inner_energy`: `u2 >= 0`, `r > 0`,
  `eps * r == u2 * r / 2 - 1` imply `r * (-eps) <= 1`.
* `eps_at_most_minus_a_quarter_gives_radius_at_most_four`: the same relation plus
  `eps <= -1/4` implies `r <= 4`. This is `SJ`.
* `the_tide_factor_substitution`: `r <= r_+` and `xi p^2 R = 1` imply
  `r^2/R^3 <= r_+^2 p^6 xi^3` and `G m3 M r^2/R^3 <= G m3 M r_+^2 p^6 xi^3`.
* `the_substitution_does_not_use_d`: the same conclusion with `d > 0` adjoined.

The theorem `eps_at_most_minus_a_quarter_gives_radius_at_most_four` takes `(E')` as its `given`; it
does not prove `(E')`. That is the honest boundary of the machine check.

## 9. Checks and run results

Commands in `/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`:

```
uv run chemlean           three_bodies/leaves/h6-shared-join-26-h-r-plus-d-free.chem.py
uv run chemlean --sorries three_bodies/leaves/h6-shared-join-26-h-r-plus-d-free.chem.py
uv run ruff check         three_bodies/leaves/h6-shared-join-26-h-r-plus-d-free.chem.py
uv run ruff format --check three_bodies/leaves/h6-shared-join-26-h-r-plus-d-free.chem.py
```

Exact outputs:

```
h6-shared-join-26-h-r-plus-d-free.chem.py: ok (4 theorems; resting 4 on assumptions)
h6-shared-join-26-h-r-plus-d-free.chem.py: ok (4 theorems; resting 4 on assumptions)
All checks passed!
1 file already formatted
```

The first two lines are `chemlean` and `chemlean --sorries`; both exit `0`, and `--sorries` lists
no sorry. The "resting on assumptions" are the `with given(...)` hypotheses: `(E')` in the radius
theorem, the definition relation in the first, and the chart relation plus `r <= r_+` in the two
substitution theorems. No theorem is vacuous. No float is used; every example is an exact rational.

`--sorries` on `general_theorem.chem.py` was not run: this leaf edits no file that program imports.
No other file was edited, no commit was made, and chemlean was not touched.
