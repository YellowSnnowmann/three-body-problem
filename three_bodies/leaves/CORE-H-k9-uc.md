# CORE-H-k9-uc — strict judge verdict

Judge pass on the original core **k9-uc** (node H / H7, leaves H771–H774, note 187; consumed by
note 129's apsidal identity `J = 0`). Branch `h-polar-leaves`, worktree
`/home/ubuntu/work/three-body-problem/worktrees/h-polar-leaves`. I read the h4 leaves and their
r3/r2/note dependencies directly and reran the chemlean programs; I did not trust the JSON packet.

**Verdict: CLOSED = false.** No complete proof of the original core exists, and no whole route has
had a second-agent check. Both routes to `U_b` converge on **one unproved statement** (the
second-digit census/assembly, below), and `U_c` is reduced to three open exclusions. The only
sub-result leaning toward "proved" is the Legendre/Lucas drop, and even it carries a program `sorry`
for the all-`p` step.

---

## 1. The original statement (what "closes k9-uc" means)

**U_b** = `{ n² = l², N2 = 0, |nl| ≥ μ }`, the exact outer apsidal launches (`Y·V = 0`, `N = Y/|Y|`,
`P = V/|V|`) whose inner angular-momentum projections `n = k·N`, `l = k·P` have equal magnitude.
On note 187's hypotheses, `|Y| = R = 1+u²`, `aT = u+u³/3`, and the quadratics
`G = A(1−u²)+2Ju` (plus time sign), `F = C(1−u²)−2Du` (minus sign).

**U_c** = `{ Y·V = 0, S T ≤ C0 (ln S)^(2/3) }` — near-parabolic, low-spin outer launches
(note 95 units, `K = 1+γ`, `P = ST/K`, `|Y×V|² = ST`).

Required for the core: (i) rule **V4** (`b = 0, x = 0, d > 0` ⟹ the row is zero); (ii) the
**order-seven/eight/nine/ten rows** and the **order-ten pole non-span**; (iii) the **Legendre/Lucas
drop** `P_l = P_(p−1−l) mod p`; (iv) the **U_c near/mid split** together with the **kick formula**,
the **Kepler fall**, the **exact HIT1 test**, and the **escape open-set/refutation**. Intended end:
**no non-escaping/returning orbit can launch at exact U_b** (so the H772/H773 pole comparison
applies to the real apsidal family), and **the fate of every U_c launch is settled**.

**Strict closure** additionally requires every degenerate case (`n²→1/2`, `nl→0` i.e. `U_a`,
`N2 ≠ 0`, grazing/tangential section, circular inner pair `e=0`, `P0(μ)→∞`, `a>0` rows, arc
variations) to be proved or precisely refuted — **no `sorry`, no join made only by reading, no open
reduction, second-agent checked**. Zero of the ten r3-k9-uc obligations is strictly closed today.

---

## 2. Strategies and their outcomes

Three strategies were run in parallel; each produced named `sorry`/read joins and none closed.

### 2.1 U_b by complex monodromy (characteristic zero) — the leading line
- `h4-k9-uc-leading-log-monodromy-nonzero` (27 theorems): the **local lemma is proved
  unconditionally** — at a zero `u0` of `G` the plus logarithm
  `L_+ = κ_+(log G − log G(0))H_+`, `H_+ = C_+ R^{-3} + D̄ Y3² R^{-5}`, has unipotent local monodromy
  with **nonzero** nilpotent part `2πi κ_+ H_+(u)`, for **every n with nl ≠ 0**, no `n²=1/2`
  boundary. `rho = ell_i` kills every `a>0` shape; `rho(H_+) = D̄ nl/4 ≠ 0`.
  **Status proved-conditional**: `U_b` exclusion rests on three read joins J2 (row identification),
  J3 (term classification), J4 (the lift K5 / single-valuedness). `strict_closed = false`.
- `h4-k9-uc-second-digit-logarithm-obstruction` (25 theorems): weakens the classification to
  (C-min) "every non-leading second-digit term has **constant** monodromy at `u0`", proves the Bell
  and Leibniz identities for all `m,n`, and shows the log coefficient `A^p W_+` is nonzero and
  nonconstant for **every** value of the unknown scalar. **Status proved-conditional**: named
  `sorry`s `class_C_closure_induction` (the bookkeeping induction over the Neumann recursion),
  `row_census_from_note_129` (read), and `a_positive_rows_carry_a_function_valued_log` (open).
- `h4-k9-uc-degree-one-obstruction` (21 theorems): proves the hinge `(P1) ∧ (P2) ⟹ J=0 fails` and
  **proves `(P1)` is necessary and sufficient** — no finite order obstructs, the obstruction is
  exactly the assembly/census. **Status reduced**: `(P1)` = the assembly (amplitudes finite and
  `n`-free) is the open statement `S1`.
- `h4-k9-uc-monodromy-module-construction` (26 theorems): builds the rank-5 D-module and the
  monodromy representation `ρ: π₁ → GL(5,C)` unconditionally; reduces the parent to `J-ROW` and
  `J-LIFT`.
- `h4-k9-uc-ub-boundary-and-a-positive` (43 theorems): `N2≠0`, the `n²=1/2` endpoint (not a
  boundary), the `a>0` rows and the derivative poles; reduces the `nl=0` case to the launch tie
  `T = {nl=0, κ_+ + κ_− = 0, κ_+ s_+ + κ_− s_− = 0}` (= the k5 tie). **Reduced** (read S1/S2).
- `h4-k9-uc-a-positive-arc-variation-meromorphy` (33 theorems): **refutes** the literal lemma
  ("the a>0 time integrals introduce no branch at the zeros of G,F" — the shape `1/G_σ` has a simple
  pole at `u0` with nonzero residue); replacement (`ell_i` kills every a>0 term at both digits) is
  **proved-conditional** (4 read `sorry`s).

### 2.2 U_b by p-adic order-by-order filtration (arithmetic)
- `h4-k9-uc-row-universe-complete` (no `sorry`): proves the budget identity `ord − N(j) = Δ − 6`, the
  first-digit window `Δ ≤ 6`, and the level filtration `m = ceil((Δ−6)/3)`; enumerates the census at
  `Δ ≤ 10` (665 rows) and identifies the first-digit survivors as note 129's rows (3),(4). **Reduced**:
  it is the finite combinatorial base; the higher-digit death/obstruction rules are open.
- `h4-k9-uc-order-seven-sequential-vanishing`: O7's `x^{-5}` unit is `2 i N1 n l ≠ 0`, R7c's `x^{-4}`
  unit is `a N1/4 ≠ 0`, so the scalars vanish sequentially. **Proved-conditional** on three read
  joins C1 (assembly), C3 (census), R (reflection convention).
- `h4-k9-uc-selected-prime-transfer-and-carry` (24 theorems): proves the **finiteness** half of the
  census (fixed 538-shape vocabulary), reduces the `j`-freeness half to a read join. **Reduced**
  (5 `sorry`s: J-QF, mod-`p` solutions, `j`-freeness, S2, a>0).
- `h4-k9-uc-arithmetic-descent-carry` (16 theorems): connects the characteristic-zero contradiction
  to the rational launch. **Proved-conditional**: capped by the no-arc theorem D4, itself open.

### 2.3 U_c by rigorous averaging and the trapping trichotomy
- `h4-k9-uc-kepler-fall-corrected` (33 theorems, **no `sorry`**): corrects the literal relative-`O(P^{-2})`
  claim (it is **false** — osculating `B` moves by `O(P^{-3})` absolute) and **discharges its NOHIT
  hypothesis** for inner eccentricity `1−e_in(0) ≥ 1.1·10^{-4}`. One hypothesis left (near-parabolic
  inner orbit), all steps by hand, no second-agent check.
- `h4-k9-uc-rigorous-margin-threshold` (26 theorems): certified one-sided hit-free threshold
  `P0(μ) = max(3·10⁴, (C1 m3/(μ√K))^{2/3})`, diverging like `μ^{-2/3}`; one-sided (never certifies
  HIT); no a-priori bound with these constants reaches the float edge (`P≈12`).
- `h4-k9-uc-exit-trapping-or-return` (38 theorems, 8 `sorry`s): the escape branch rests on the
  exponentially small kick `(Rem)`; middle range reduced to the open decision problem KM.
- `h4-k9-uc-all-return-alternatives` (27 theorems, 8 `sorry`s): the interface is **three**
  exclusions, not two: `(LateHit)`, `(PB)`, `(KM-iv)`, all open.
- `h4-k9-uc-kick-remainder-exponent` (13 theorems, 4 `sorry`s): the kick lemma's `o(A_1)` remainder
  is **expected false at fixed coupling** — the second-order term shares the outer exponent; only a
  joint-limit form (`4 K_R γ ≤ 1`) is provable.

---

## 3. Refutations and their consequences for the parent

1. **"Order seven is empty on U_b" is refuted.** `O7 = (r=2, L=p−1, loss=0, x=0, d=0)` exists at
   `Δ=7` with pole 5 (V1's even-tide assumption omitted it). V4 survives; the parent may not use
   "order seven empty".
2. **"The order-ten row Q10 is the leading obstruction" is superseded.** At equal t-degree
   `N(j)+4 = N(j+1)+1`; the order-seven scalars must vanish first. The order-ten pole leaf is
   **reduced with four gaps**, one of which (`two_b_one_d_one_rows_do_not_cancel_f10`) may flip the
   answer.
3. **The literal "a>0 time integrals introduce no branch at zeros of G,F" is refuted.** The shape
   `1/G_σ` has residue `R(u0)/(aG'(u0)) ≠ 0` at a simple zero `u0`. Replacement conditional.
4. **`U_b` is outside note 187's hypotheses.** Note 187 assumes fixed positive lower bounds on `|nl|`
   and `|n²−l²|`; the determinant `8i nl (n²−l²)` vanishes on `U_b`. So the order-six/order-seven
   route of note 187 does **not** cover `U_b`; the new second-digit (order-nine) route is the one that
   must, and it is unproved. **Parent consequence: the H772/H773 pole comparison does not yet apply
   to the real apsidal family, because the exact-`U_b` exclusion is not established.**
5. **`U_c` fixed-`P0` near/mid split is refuted as worded.** `P0 = P0(μ, S, sense)` (floats ≈ 11.9/12.1/12.3
   prograde, ≤ 5 retrograde).
6. **The literal Kepler-fall relative-`O(P^{-2})` claim is false.** The kick must be evaluated on the
   true energy at pericentre.
7. **"No hit in the window implies S1 or S2" is false as worded** (three exclusions, not two).
8. **"U_b refuted by order nine" is not a theorem** — it is conditional on K4 (arc-variation
   meromorphy, only an outline) and K5 (second-digit lift over all `n`).
9. **V1's stated reason and V2/`R7c` are corrected**: every octupole row at `Δ ≤ 6` dies by the
   Legendre drop, not by an even-tide assumption; both loss values of `R7c` are real at different
   digits.

---

## 4. Verified unconditional results (chemlean exact + independent check)

I reran the programs and independently reproduced the load-bearing exact algebra (sympy, `/tmp`):

- `C G − A F = 2u(CJ+AD)` (no hypotheses); `CJ+AD = −nl/2` on `U_b`;
  `F(u0) = u0 nl/A ≠ 0` at every zero of `G` (removes the half-band).
- `W_+ R⁵` `u`-coefficient `= 4 D̄ n l ≠ 0`, independent of the unknown scalar.
- Collision value `Y3(i)² = 4(n²−l²) + 8i n l = 8 i n l` on `U_b`.
- Discriminants `A²+J² = P1 J ≠ 0`, `C²+D² = P1 D ≠ 0`; simple zeros, none at `u=±i`.
- Census: `U10` = 665 rows by `Δ` `[0,0,1,1,4,12,23,47,98,171,308]`, `U6` = 41, `Z3` (e=2) = 126,
  tilt (kn≥1) = 335 — **independently reproduced**.
- Level identity `ord − N(j) = Δ − 6`; digit split `Δ = 7,8,9` second digit.
- Local monodromy of `L_+` unipotent with nonzero nilpotent part (local lemma, Sections 0–5 of the
  leading-log leaf); `rho` kills every `a>0` shape.
- Bell identity `B0^m(G^p R^{-2p}) = p G^p R^{-2p} B0^m(log(G/R²)) mod p²` for all `m`; the
  Leibniz/Taylor generating function.
- Legendre/Lucas drop `P_l = P_(p−1−l) mod p`, sign +1, **hand proof for every odd prime** (the
  all-`p` step is a program `sorry`).
- Kepler-fall falsity clause and the exit-state/signed-kick algebra.

These are individually exact and machine-checked; none of them alone closes the core, and several are
consumed by the parent only through the read joins below.

---

## 5. Remaining mathematical blockers (precise)

- **B1 (the load-bearing one — the census/assembly).** Both `U_b` routes reduce to: *`J = 0` makes the
  per-order second-digit equations assemble into one analytic function of the signed time `T`,
  single-valued in `u`* — equivalently the second-digit amplitudes are **finitely many and `n`-free**.
  Named variously `S1` (degree-one-obstruction), `class_C_closure_induction` + `row_census_from_note_129`
  (second-digit-log-obstruction), `J3/J4` (leading-log), `S1b` (selected-prime), `D4`
  (arithmetic-descent). It is **read from note 129**, never proved; the degree-one leaf proves it is
  exactly the obstruction. Without it there is no contradiction on the arc.
- **B2.** The term classification at `a=0`, (C-min), is reduced to a **bookkeeping induction over the
  normal-form recursion** `χ = δ^{-1}[(1−M)H1 + {Z0,χ}]`, and that induction is not written.
- **B3 (`a>0`, `s³` band).** The `B0`-on-the-`p`-th-power class carries a **function-valued** log
  `(R^{2a−r}/G_σ^a)·ell`; the replacement (`ell_i` kills it at both digits) is proved-conditional,
  and K4 (arc-variation meromorphy) is only an outline. So the `U_b` exclusion holds at best in the
  `s⁵` band, not the `s³` band.
- **B4.** Order-ten pole non-span: **four gaps**, incl. `two_b_one_d_one_rows_do_not_cancel_f10`
  (a zero there makes the lemma false).
- **B5.** Order-seven sequential vanishing: three read joins (C1 assembly, C3 census, R reflection).
  It is not on the leading route but is needed for the older order-ten chain.
- **B6.** V4 holds with no `sorry` but is conditional on reads R1–R5 of note 129's series/budget.
- **B7 (U_c interface).** Reduced to three open exclusions — `(LateHit)`, `(PB)`, `(KM-iv)` —
  mutually independent; none proved; KM (the fate of a return launch) is untouched.
- **B8.** The kick remainder `(Rem)` is open at fixed `γ` and **expected false**; only a joint-limit
  form with coupling threshold `4 K_R γ ≤ 1` is provable. The escape open set is therefore
  conditional on `(Rem)`.
- **B9.** A certified `P0` with error bounds is open (the current enclosure is one-sided and crude);
  no a-priori bound reaches the float near/mid edge.
- **B10 (degenerate cases).** `U_a` (`nl→0`) is reduced to the tie set `T` (the k5 tie) — open;
  circular inner pair `e=0` second-order kick rate open; `N1=0` cancellation (Sigma) open;
  near-coincident quadratics open; grazing/tangential launches admit no finite certificate (proved
  for the certificate form only). `P0(μ)→∞` proved up to the acknowledged uniformity caveat.
- **B11.** No second-agent check of any whole route; note 187 is not repaired; the phase convention
  (join J14 / h77 join 3) is unchecked.

---

## 6. One precise highest-value next step

**Prove the second-digit census/assembly at `a = 0` in the `s⁵` band** — i.e. the single statement B1:
write the **bookkeeping induction** over `χ = δ^{-1}[(1−M)H1 + {Z0,χ}]` showing that every
second-digit term at order `N(j+1)` is one of five classes (rational carry; valuation-1 whole row;
arc variation; single time-convolution; `p`-part of a leading row), and that the `n`-indexed
equations are the Taylor coefficients of **one** analytic function `S(T)` — equivalently the
second-digit amplitudes are finitely many and independent of `n = j+1`.

This is the convergence point of both `U_b` routes (`class_C_closure_induction`, `S1`, `S1b`,
`J4 = K5`, `D4`). With it and the already-proved facts on disk — the local monodromy lemma,
`rho(Mon(L_+)) = 2πi κ_+ D̄ nl/4 ≠ 0`, and `(P2)` nonconstant — `h4-k9-uc-degree-one-obstruction`
delivers the characteristic-zero failure of `J = 0`, hence the exact-`U_b` exclusion in the `s⁵`
band, which is what H772/H773/H774 consume. Nothing else on the `U_b` side needs new mathematics
first; on the `U_c` side the analogous single blocker is `(KM-iv)`.

---

## 7. Checks I ran (this judge pass)

- `uv run chemlean` and `uv run chemlean --sorries` on all 15 k9-uc h4 programs (plus the two
  background runs). Results: `row-universe-complete` `ok (14 assertions, 10 theorems)` no `sorry`;
  `kepler-fall-corrected` `ok (33 theorems)` no `sorry`; the rest `not finished` with the named
  `sorry` counts in §2. No program printed a false claim.
- Independent sympy recomputation (in `/tmp/k9uc_judge`, not the repo) of the disjointness identity,
  `CJ+AD = −nl/2`, the `W_+ R⁵` `u`-coefficient `4 D̄ n l`, the collision value `8 i n l`, and the
  discriminants — all confirmed.
- Independent brute-force reproduction of the census: `U10` = 665, `U6` = 41, `Z3` = 126, tilt = 335 —
  confirmed.
- Read directly: `LEAF_B.md` (H/H6/H7), `H-README.md`, `H-ROUND2.md`, `H-ROUND3.md` (k9 section),
  all k9-uc h4 leaves, the r3 k9-uc leaves, the H77-family leaves, note 187 §1–4.
- Not run (belong to the final judge): full-repo `ruff`, `pytest`, `--sorries` on
  `general_theorem.chem.py`.
- Wrote only this file; no round-1/2/3 leaf, note, chemlean source or other worktree was touched;
  nothing was committed.
