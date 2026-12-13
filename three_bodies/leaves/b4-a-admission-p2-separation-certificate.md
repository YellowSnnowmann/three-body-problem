# b4-a-admission-p2-separation-certificate

Node A (admission), the P2 interface. Inventory residual: `a-admission-r34` (P2 equality).
Kind: **reduction, refined.** This version does three things the earlier assembly did not.

1. It states the whole recursion-theoretic content of the P2 certificate as one
   **metatheorem (Theorem S)** whose hypothesis is a single word ("computable"), proves it, and
   so isolates the analytic content of the P2 admission question to exactly one input.
2. It proves a **sharpness obstruction (Theorem O)**: the input cannot be replaced by "both
   sign sets are c.e.". The two open searches give only semi-decisions of the two sign sets,
   and semi-decision is strictly weaker than computability, so the equivalence fails without
   the single-threshold structure.
3. It **corrects the headline** and sharpens the "no verifier" clause to the exact
   interior/thin dichotomy: *section* admission is a separation; *global* admission is an
   existence question; a sound semialgebraic P-verifier is impossible only when its accepting
   set is thick.

Status: **proved-conditional.** Theorem S and Theorem O are proved by hand and Theorem S's
arithmetic is checked in chemlean; the specialization to Newton's field rests on one load-bearing
analytic input (computability of `v*`, i.e. H16(a+),(c) with J1, J3, J5) plus three named sibling
results whose own checkers are pending. No node is closed.

Program: [b4-a-admission-p2-separation-certificate.chem.py](b4-a-admission-p2-separation-certificate.chem.py)
(15 theorems; 6 on sorry, 6 on assumptions).

## Joins by reading, and sources

- [CORE-c3-p2.md](CORE-c3-p2.md): **read in full.** Section 1 fixes `W`, `Sigma`, `Z`, `Z_sec`;
  section 3 items 6 and 11 are the corrections carried.
- [c3-p2-s2-l1-decidable-iff-computable-separation.md](c3-p2-s2-l1-decidable-iff-computable-separation.md):
  **read in full.** Its Theorem L1, Corollary C1 and steps A to C are where Theorem S comes from.
  Its sorries (`delta_is_a_computable_real...`, Post) are inherited, and its section 6 is where the
  pointwise/non-uniform remark and the "certificate scheme" reading come from.
- [c3-p2-s2-l6-honest-D-prime.md](c3-p2-s2-l6-honest-D-prime.md): **read in full.** Theorem R
  (its section 4), Proposition E (its section 3b) and Theorem L (its section 5) are the
  "no interior verifier", "existence" and "phi => verifier" parts here.
- [c3-p2-s2-l5-algebraic-certificate-exhaustion.md](c3-p2-s2-l5-algebraic-certificate-exhaustion.md):
  **read** sections 0 to 2 and 6 to 8. Theorems A, B and Corollary C are the algebraic-exhaustion
  part. Its quoted facts J11 to J16 are **quoted, not read** by me.
- [r2-g5-p2-open-searches-halt-off-sigma.md](r2-g5-p2-open-searches-halt-off-sigma.md):
  **read in full.** The partition `T = (0, v*)`, `F = (v*, vmax]`, the `v = 0` correction (its
  section 1a), hypothesis H16(a+) and H16(c) are used as given. H16(c) (a single unresolved speed
  `v*`) is what Theorem O says is load-bearing.
- [r2-g5-p2-equality-as-exact-energy-integral.md](r2-g5-p2-equality-as-exact-energy-integral.md):
  **read** sections 4 and 5. Theorem 1 (`Delta = 0` iff `I = vinf^2 = 0`) is the
  equality-is-a-minimum fact that rules out a uniform certificate (Theorem S, section 1).
- [b4-a-admission-global-p2-separation.md](b4-a-admission-global-p2-separation.md): **read in
  full.** Its Theorem S (k-indexed global equivalence) and Proposition L1 (`Z_Q` is `Sigma^0_2`)
  are the global form; section 4 here corrects the corresponding headline.
- Note 16 (H16): **not read.** Used only as c3-p2-s2-l1 and r2-g5-p2 state it. A hand proof under
  review.
- Guardia-Martin-Paradela-Seara 2022, Baldoma-Fontich-Martin 2020, Chazy 1922, McGehee 1973,
  Pila-Wilkie, van der Hoeven: **quoted, not read.** Nothing here rests on them.

**Hand joins no program checks.** (J-S) Theorem S: the equivalence of the four conditions, a
recursion-theory argument proved below, not chemlean-checked. (J-O) Theorem O: the abstract
witness and its verification, proved below by hand. (J-a) Post's theorem. (J-b) Theorem R's
geometric step "moving `v` at fixed `d0` at a no-hit crossing". (J-c) the quoted GMPS facts of
c3-p2-s2-l5. (J-e) the k-indexed steps B and C over the promise, from
b4-a-admission-global-p2-separation. No float run. No new source was read.

## 0. Setting, and the exact hypothesis

Fix positive rational masses, `G = 1`, `E < 0`, NOHIT, any far body, as in
`general_theorem.chem.py`. Fix `S >= S0` and the compact family `K` of note 16. On the section
`R = S` let `x = (d, v)` be a section state with `d` in `K` (rational coordinates) and `v`
rational in `(0, vmax]`, and

    D_sec    = { (d, v) : d in K, v rational in (0, vmax] },
    Delta(x) = v - v*(d; S),   Z_sec = { x in D_sec : Delta(x) = 0 }.

`v = 0` is excluded: `Delta(0) < 0` but no certificate exists there (r2-g5-p2, 1a). `D_sec` is a
decidable set of rational tuples, on the node-A assumption that membership in the compact family
`K` is decided by the a1-a7 arithmetic (that stack is itself `proved-conditional`; the point here
only needs that `K`-membership of a rational point be a decidable condition, which it is for a
semialgebraic `K` with rational data) and that `0 < v <= vmax` is exact rational comparison.

**The single analytic hypothesis (H-Comp).** `Delta` is a computable real on `D_sec`: a machine
that, on input `x in D_sec`, runs forever-free and prints a rational `A_n(x)` with
`|Delta(x) - A_n(x)| <= 2^-n`, uniformly in `n` and `x`. Equivalently, `v*` is a computable real
on the rational `d`, uniformly. (This is the sorry `h16_open_searches_and_delta_computable`:
H16(a+), H16(c), J1, J3, J5.)

Everything below rests on H-Comp or on the named sibling results. Theorem S is *conditional on
H-Comp*; Theorem O is unconditional and shows that what the searches give in place of H-Comp,
the two semi-decisions of the sign sets, is strictly weaker.

## 1. Theorem S: the separation metatheorem (proved)

**Theorem S.** Let `D` be a decidable set of finite rational tuples and `f : D -> R` satisfy
H-Comp (a computable real function on `D`). Put `Z_f = { x in D : f(x) = 0 }`. This is a
`Pi^0_1` set: `Z_f = intersect_n { x in D : |A_n(x)| <= 2^-n }`, and each
`{ |A_n(x)| <= 2^-n }` is decidable (compute `A_n(x)` exactly and compare). Hence the
complement `{ f != 0 } = union_n { |A_n(x)| > 2^-n }` is c.e. (`Sigma^0_1`). Then TFAE:

1. `Z_f` is decidable (a machine halts on every `x in D` and answers correctly);
2. `Z_f` is c.e.;
3. a sound-and-complete computable certificate scheme exists: a decidable `Cert(x, c)` with
   `Cert(x, c) => x in Z_f`, and every `x in Z_f` has a `c`;
4. there is a computable **separation** `phi : D -> Q_{>0}`, rational-valued, with
   `f(x) != 0 => |f(x)| >= phi(x)`.

*Proof.* (4 => 1) is step B. Given `x`, compute `phi(x) in Q_{>0}`, pick `n` with
`2^-n <= phi(x)/3`, compute `A = A_n(x)`, and answer "in `Z_f`" iff `|A| < phi(x)/2`. If `f = 0`
then `|A| <= phi/3 < phi/2`; if `f != 0` then `|f| >= phi` and `|A| >= |f| - phi/3 >= 2phi/3 >
phi/2`. Both cases are correct, and the machine halts on every `x`. The arithmetic is checked
(thm `the_threshold_half_phi_separates_zero_from_phi_when_error_is_a_third`, and
`the_threshold_scheme_works_when_the_error_bound_is_below_half_phi`: the constant `1/3` is one
safe choice and every `c < 1/2` works; `the_threshold_scheme_can_fail_when_the_error_bound_reaches_half_phi`
shows `c >= 1/2` is unsafe).

(1 => 4) is step C. Let `M` decide `Z_f`. Define `phi(x) = 1` if `M(x)` says "in `Z_f`" (the
premise `f != 0` is then false), else search `n = 0, 1, 2, ...` for the first `n` with
`|A_n(x)| > 2^-n` and set `phi(x) = |A_n(x)| - 2^-n`. Since `f != 0`, for large `n`
`|A_n| >= |f| - 2^-n > 2^-n`, so the search halts; then `phi(x) > 0` and `phi(x) <= |f(x)|`
(thm `the_separation_value_taken_from_a_search_is_positive_and_below_delta`). So `phi` is
computable, positive, valid.

(1 => 2) trivial. (2 => 1) Post's theorem, applicable because the complement is c.e. by the
`Pi^0_1`/`Sigma^0_1` computation above. (1 => 3) take `Cert(x, c) = M(x)` (c unused), sound and
complete. (3 => 2) `x in Z_f iff exists c, Cert(x, c)`, a c.e. set (enumerate `c`). This closes
the cycle. QED

**Specialization (the boxed claim).** With `f = Delta`, H-Comp, `D = D_sec`:

    Z_sec is decidable <=> a computable separation phi exists.

This is the exact shape of a P2 certificate. It is an equivalence of **existence**: neither side
is asserted to hold.

**What Theorem S does not contain.** Nothing in the proof uses the dynamics. It is the standard
statement "a `Pi^0_1` set with c.e. complement is decidable iff it is c.e." specialized to
`Z_f = f^{-1}(0)`. So all the mathematical content of the P2 admission question is the single
hypothesis H-Comp. Theorem O shows this is not an accident of the proof.

**Two precision points the earlier statements left implicit.** (i) In (4) `phi` must be
*rational-valued*: if `phi` were only a computable real, the comparison `|A| < phi(x)/2` would
not be a decision and (4 => 1) would fail. (ii) `phi` is pointwise and may tend to 0 along a
sequence of states; a *uniform* positive lower bound `phi` is impossible when `f = Delta`
vanishes on the closure of the region and is continuous
(thm `a_uniform_positive_separation_across_a_transverse_zero_is_impossible`).

## 2. Theorem O: sign-set semi-decision does not replace computability (a precise obstruction)

Theorem S needs `f` computable. The P2 searches supply less than that, and this is exactly where
the residual lives.

**Theorem O.** (a) If `f` is computable, `Z_f` is `Pi^0_1` and `{ f != 0 }` is `Sigma^0_1`
(Theorem S). So Theorem S is Post's theorem for these two sets, and no three-body fact enters it.
(b) The hypothesis "computable" cannot be replaced by "both sign sets are c.e.". There is a
decidable domain `D` and a function `f : D -> {0, 1}` such that `{ f > 0 }` and `{ f < 0 }` are
c.e., a computable separation `phi` exists, and yet `Z_f` is not decidable.

*Proof of (b).* Let `D = {0, 1}^*` and fix a standard effective enumeration `phi_0, phi_1, ...`
of the partial computable functions. Define `f(x) = 1` if `phi_x(x)` halts, else `f(x) = 0`. Then
`{ f > 0 } = { x : phi_x(x) halts } = K` is c.e. (Turing's halting set is `Sigma^0_1`), and
`{ f < 0 } = empty` is c.e. But `Z_f = { x : phi_x(x) diverges }`, the complement of `K`, is
`Pi^0_1` and not c.e., hence not decidable (its complement `K` is c.e., and a c.e. undecidable set
has no c.e. complement). Meanwhile `phi := 1/2` is a computable rational-valued separation: for
`f(x) != 0` we have `f(x) = 1 >= 1/2`. So condition 4 of Theorem S holds while condition 1 fails.
QED

**Consequence for node A.** The two open searches give `{ Delta < 0 }` and `{ Delta > 0 }` as
c.e. sets (TURN_s and FAST_s halt on them, r2-g5-p2). Theorem O(b) shows that this much is
*consistent with* `Z_sec` being undecidable, so the searches cannot by themselves yield Theorem
S's condition 4. What upgrades the two semi-decisions to a computable `Delta` is exactly the
single-threshold structure: `Delta = v - v*(d)` for one function `v*`, so that a rational speed
`p` is below `v*` (TURN_s halts) or above it (FAST_s halts) and the dovetailed bisection of
Theorem S's H-Comp brackets `v*` at rational speeds, with `T` nonempty (J5). Equivalently:

> The P2 admission residual `a-admission-r34` **is** the computability of `v*` (H-Comp). It is
> not an artifact of the certificate machinery and no refinement of the searches removes it:
> every search that only semi-decides the two signs leaves the same gap.

This is why the earlier statement that "the admission question is one separation statement" is
slightly too strong read as a statement about searches: the searches decide nothing at `Sigma`;
their only contribution to admission is via the threshold structure, and that is an analytic
fact (H16(c)), not a search fact.

## 3. The rest of the certificate shape, sharpened

**(R') No interior verifier accepts a P start.** The earlier statement used *robust* verifiers.
The sharp condition is an interior of the accepting set. Call a verifier `V` with answer `P`
*interior* if the set of rational starts it accepts contains a neighbourhood in `Q^n` of some
accepted rational start `p`, i.e. an open `U` with `U ∩ Q^n` contained in the accepting set.

**Theorem R'.** Assume (J-Z) (`Z = P`), (J-R) (continuous dependence of the finite-time flow and
openness of strict finite-time inequalities) and H16. If `V` is sound and interior, then `V`
accepts no start of `P`. Proof: identical to Theorem R of c3-p2-s2-l6; "robust" there is used
only to obtain the open `U` of accepted rational starts, which is exactly the interior
hypothesis. QED.

**Corollary (semialgebraic verifiers, the exact dichotomy).** Under the hypotheses of R' (so on
(J-Z), (J-R) and H16), let `V` be a sound verifier whose accepting set is `A ∩ Q^n` for a
semialgebraic `A`.

- If `A` has nonempty interior at a point of `P`, then `A` contains a Euclidean ball there, hence
  an open `U` as in R', so R' gives a contradiction. **Impossible.**
- If `A` has empty interior (a thin set: a curve, a surface of lower dimension, a point), R' does
  not apply. A sound thin verifier accepting a P start exists iff `Z` contains a rational start
  (Proposition E: the point verifier). **This is the existence question.**

So the task's phrase "no robust/semialgebraic verifier accepts a P start" is exact for *thick*
(interior) verifiers and too coarse otherwise: a single-point verifier is semialgebraic, sound,
and not robust
(thm `a_point_verifier_is_sound_but_not_robust`), so it is not excluded. The line is interior,
not dimension and not "robust": a positive-dimensional semialgebraic set of empty interior is
still not excluded.

**(A) Algebraic-invariant certificates fail on the GMPS channel region.** From c3-p2-s2-l5: a
real algebraic invariant `V` with `V ∩ U ⊂ W = Sigma` and `V ∩ U != empty` would force
`W^s(gamma_c) ⊂ V` for a `(d-2)`-family of labels (Theorem A, fibre saturation), and a
transversal homoclinic channel forbids it (Theorem B); the conclusion holds on the GMPS channel
region (Corollary C), on the quoted GMPS facts J11 to J16. It is **false in the decoupled model**
(the parabolic set is then a branch of a polynomial hypersurface), so any proof must use the
coupling. Open outside the GMPS regime (`HC`, `NI-axial`). This is a method limit, not closure
(thm `algebraic_invariant_certificates_fail_on_the_gmps_channel`); the fibre-dimension window
`12 - 6 = 6` with `dim V_x in {2, 3, 4}` is checked
(`the_planar_fibre_has_dimension_six_and_the_window_is_two_to_four`).

**(E) The existence clause is the existence question.** Proposition E (c3-p2-s2-l6): some sound
`D'` halts on a start of `Z` iff `Z` contains a rational start. (=>) a halt exhibits a rational
point of `Z`; (<=) the point verifier at a rational `z in Z` is computable and sound. Hence "every
sound `D'` diverges on `Z`" is not a fact about procedures; it is "`Z` has no rational start".
With R', any halting sound verifier on `Z` is necessarily non-interior (thin). This is recorded as
the residual, not claimed (thm `some_sound_decider_halts_on_z_iff_z_has_a_rational_point`).

**(L) phi => complete indexed P-verifier: not shown, with a located obstruction.** Theorem L (<=)
of c3-p2-s2-l6 lists four steps: (i) the global `phi` (needs J6); (ii) uniform computability of
the crossing state (a7); (iii) the crossing lies in `K`, **and this is decided**; (iv) no hit
before or after the crossing. Step (iii) is the sharper obstruction: for a rational start the
`k`-th crossing is a computable *real*, and membership of a computable real in a closed compact
set `K` is in general only **co-c.e.** (`x in K` is `Pi^0_1` when `K` is closed; `x not in K` is
c.e.), not decidable. So (iii) needs the crossing to lie in the *interior* of `K` with a
computable margin, which the promise `D_glob` (`x_j in K`) does not supply. That and the other
three steps are open (thm `a_separation_gives_a_complete_indexed_p_verifier`).

## 4. Correction: section admission and global admission are different problems

The earlier assembly wrote, and the task repeats, "the P2 admission question is one exact
separation statement". Read as a statement about the *section* this is exact (Theorem S). Read as
a statement about *admission to P* it overreaches, because the global sets differ:

- `Z_sec = Delta^{-1}(0) ∩ D_sec` is the first-section problem; Theorem S is exactly about it.
- `Z` (admission to `P`) is, by (J-Z), the set of rational starts escaping parabolically. By
  b4-a-admission-global-p2-separation, `Z ∩ Q^n = union_k (P^{-k}(Sigma) ∩ Q^n)`, so
  `Z_sec != empty  =>  Z != empty`, and the converse can fail: a rational start reaches `Sigma`
  only at its *last* outward crossing, which may be a later crossing with an irrational state.
- `Z_sec` decidable (a separation for the first section) does **not** decide `Z`; and `Z != empty`
  is *not* a separation statement but the existence question Proposition E settles to itself.

So the correct decomposition of the residual `a-admission-r34` is two obligations:

- **r34a (section).** `Z_sec` decidable <=> a computable separation exists. *Reduced by Theorem S
  to the single input H-Comp; proved conditional on H-Comp and the sibling results.*
- **r34b (global).** `Z != empty`? Equivalently, does a sound (necessarily thin) verifier halt on
  `Z`? **Open.** It is not a separation statement; establishing it would establish `Z_sec != empty`
  but not conversely.

The phrase in the task "the parent consequence (Z non-empty iff no robust verifier)" is read as
the precise statement of (E) plus R': `Z != empty` iff some sound verifier halts on `Z`, and any
such verifier is non-interior (non-robust). It is not a claim about a search that could be built.

## 5. Status table

| Claim | Status |
| --- | --- |
| Theorem S: `Z_f` decidable <=> c.e. <=> certificate scheme <=> computable separation (f computable) | **Proved** (hand), arithmetic checked |
| Theorem S specialized to `Delta`: `Z_sec` decidable <=> separation | Proved conditional on H-Comp (section 1) |
| The threshold scheme needs the error bound < phi/2; every c < 1/2 works | Checked exactly (three theorems) |
| Theorem O: "f computable" is not replaceable by "both sign sets c.e." | **Proved** (hand; abstract witness) |
| Theorem R': no interior sound verifier accepts a P start | Proved by hand on (J-Z), (J-R), H16 (sorry) |
| Semialgebraic: thick impossible, thin = existence question | Corollary of R' (conditional on (J-Z), (J-R), H16; sorry) |
| Algebraic invariant certificates fail on the GMPS region | Shown on quoted GMPS J11-J16 (sorry) |
| Prop. E: "every sound D' diverges on Z" <=> "Z has no rational start" | Proved by hand (sorry in program) |
| `phi` => complete indexed P-verifier | **Not shown**; step (iii) needs a margin (section 3, L) |
| `Z` nonempty from a rational start (`a-admission-r34b`) | **Not shown and not excluded** |
| Uniform positive separation over a region meeting `Sigma` | **False** (section 1, ii) |

## 6. Sorries, joins and checks

`uv run chemlean --sorries` lists exactly six named sorries (the program reports
`15 theorems; resting 6 on sorry, 6 on assumptions`):

- `h16_open_searches_and_delta_computable` — H-Comp: H16(a+), H16(c), J1, J3, J5, so that
  `Delta = v - v*(d)` is a computable real on the rational section states. **The one load-bearing
  analytic input; by Theorem O, not replaceable by the two semi-decisions.**
- `post_theorem_c_e_and_co_c_e_is_decidable` — textbook (Post).
- `no_interior_sound_verifier_accepts_a_start_of_P` — Theorem R', on (J-Z), (J-R), H16.
- `algebraic_invariant_certificates_fail_on_the_gmps_channel` — c3-p2-s2-l5 Theorems A, B,
  Corollary C, on quoted J11 to J16.
- `some_sound_decider_halts_on_z_iff_z_has_a_rational_point` — Proposition E (metatheorem).
- `a_separation_gives_a_complete_indexed_p_verifier` — Theorem L (<=), four steps.

Checked exactly (no sorry): both halves of the threshold test of step B and its sharpness in the
error constant (four theorems: the `f = 0` bound, the `f >= phi` bound, every `c < 1/2` works,
`c >= 1/2` can fail); the search value of step C; the impossibility of a uniform positive
separation across a transverse zero; the non-robustness of a point verifier; the speed shift off
the threshold; the fibre dimension `12 - 6 = 6` with window `{2, 3, 4}`. The six "on assumptions"
are the `given` hypotheses of those `given`/`show` theorems.

Checks run on 2026-12-13:

    uv run chemlean three_bodies/leaves/b4-a-admission-p2-separation-certificate.chem.py
    -> not finished (15 theorems; resting 6 on sorry, 6 on assumptions), exit 0
    uv run chemlean --sorries <same file>
    -> lists exactly the six named sorries above, exit 0
    uv run ruff check <same file>          -> All checks passed
    uv run ruff format --check <same file> -> 1 file already formatted

The whole-tree `ruff check .` and `ruff format --check .` do **not** pass in this worktree: they
report 10033 errors and 438 files that would be reformatted, all in files outside this leaf (for
example `scratch-hj/check.py`); the two owned files above pass at file level and this leaf adds no
whole-tree violation. `general_theorem.chem.py --sorries` was run: exit 0, one sorry
(`what_is_left_is_open`). `uv run pytest -q` was run: exit 0, 852 passed in 685.74 s. None of
these change the content of this leaf; it adds no test.

## 7. What is left, and what would close the parent

- **r34a.** Close Theorem S's specialization by proving H-Comp: H16(c) (a single unresolved
  speed) plus J5 (a small `v > 0` is a TURN start) makes `v*` a computable real. This is an H16
  obligation, not a search obligation (Theorem O).
- **r34b.** Decide `Z != empty`, or exclude it. By Proposition E this is the existence question,
  and by Theorem R' any positive certificate must be non-interior.
- **Generic case `D != 0`.** `{ Delta != 0, S^2 <= C_F g }`: is `w*(x', S)` ever rational? A
  transcendence question about one analytic function; almost all rational section states live
  here. Neither reached nor excluded.
- **All later legs (GL).** A rational start whose last leg follows a return has an irrational
  crossing state with no known height; r34a would decide `Z_sec`, not `Z`.
- **Theorem L (<=).** Step (iii) needs a margin inside `K`; steps (i), (ii), (iv) are open.
- **H16.** A hand proof under review; every statement above is conditional on it.
- The single most promising next step remains c3-p2's `c3-p2-s1-l6` (explicit first-rung
  remainder), which decides the non-generic `D = 0` case.
