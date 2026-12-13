# r2-g9-t3: which thresholds a verifier must be able to read

Node g9-t3 (T3 of [LEAF_B.md](../../LEAF_B.md)), kind reduction. Program:
[r2-g9-t3-effective-thresholds.chem.py](r2-g9-t3-effective-thresholds.chem.py)
(12 theorems, 3 rest on sorry, 8 on assumptions; `--sorries` lists two).

## Status

**Reduced.** The statement as posed is stronger than T3 needs, and it is corrected in section 1.
The corrected statement is proved in sections 2 and 3 (hand proof, one textbook sorry). The table
of section 4 is a reading of the other leaves. It is a classification, not a proof about the
dynamics: a "yes" row is only as good as the leaf it points to, and I did not audit those proofs.
The ineffective rows are moved to named hypotheses (section 5). Nothing here shows a certificate
exists for any start. That is the open half of T3.

## Joins made by reading, and sources

Hand joins (no program checks them):

* J1. Theorem 2 (section 3) is a dovetail argument. In the program it is the sorry
  `computable_majorant_iff_covering_recogniser`. Textbook recursion theory.
* J2. The threshold formula of `r2-g1-drift-bootstrap-nohit` section 1 is copied into the program.
  That it is a threshold for the drift lemma is that leaf's claim (sorry
  `bootstrap_S_star_is_a_threshold`).
* J3. Every row of the table in section 4 is by reading, and says what the cited leaf says.
* J4. "Domain", "witness" and "V decidable" are as in t2-finite-checkability section 4 and Theorem 6.
  A witness is a finite list of rationals, and V halts on every pair with an explicit bound.

Sources and read status.

| Source | Status |
| --- | --- |
| LEAF_B.md, T3 row and the table of "P, O and termination" | read |
| three_bodies/leaves/README.md | read |
| t2-finite-checkability-of-witnesses.md: status, sections 2, 4, 6, 7, 8 | read |
| r2-g9-t3-coverage-reduction.md: sections 1 to 5 | read. Its J3 (Chazy trichotomy) is a hypothesis there. |
| r2-g9-t3-flow-computable.md: status, joins, section 0 | read. Proofs of sections 2 to 7 not read. |
| t2-dovetail-semidecision.md: header and statement of D | read. Not used beyond the schedule. |
| t1-hypothesis-ledger.md | grep only. Not read. Nothing rests on it. |
| r2-g1-drift-bootstrap-nohit, r2-g1-drift-uniform-S-star | statement and constants read. Proof of the bootstrap not read. |
| s1-averaging-remainder-many-revolutions section 5, r2-g1-drift-averaging-remainder-h3 section 7 | read |
| r2-g6-r-spin-slack-one-sided-leg (status, section 7), r2-g6-r-ch-exponent-chain (status, section 8) | read in part |
| r2-g5-p2-equality-as-exact-energy-integral section 1, p3-strict-limit-clearance sections 1 to 4 | read |
| r2-g8-o-sitnikov-statement (Q1), r2-g8-o-lam-boxes (header, section 0) | read in part |
| p3-limit-binary-exists, o6, r1, s1-spin | header and the lines quoted. Proofs not read. |
| Notes 125, 132, 143, 39, 38 | **not read.** Quoted only through the leaves above. |
| Moser, Alekseev, Kohlenbach (proof mining), Kreisel | **not read, not used.** Named only to place the problem. |

No float is compared. The program prints one exact-fraction sample, which is arithmetic, not a result.

## 1. The statement, and what is wrong with it

Asked: for each format (S, R, M, P1 to P3, O1 to O3), "for every x in the domain there exist
constants computable from x (radii, margins, step counts)", and every "for all sufficiently
large or small delta" in a soundness proof has an explicit threshold or a finite recognising
procedure.

Two things are mixed. They have different answers.

* **Completeness side.** "For every x in K there is a witness w with V(x,w)", where V is a decidable
  predicate that reads the constants *from w* and checks them. The constants may come from a
  compactness argument. Nothing about them has to be computable (Theorem 3: they are computable
  from x anyway, by search, once V is decidable and the claim is true).
* **Soundness side.** "If V accepts (x,w) then the conclusion holds." A threshold here is part of
  the code of V. If it is not computable, V is not a program, and nothing is certified.

So the requirement in the task is right for the soundness side and **ill-posed as an extra demand on
the completeness side**: there it asks for a computable modulus (a bound on the size of w in terms
of x), which gives a running time but is not part of Sigma_1 membership. T3 needs only that the
search halts on every x of the kind.

**Corrected statement.** For each format F with verifier V_F:

* (E1, soundness) every threshold delta* that the soundness proof of V_F needs has a computable
  majorant rho (a partial computable function with rho(d) >= delta*(d) on the data d that V_F
  reads), and V_F tests delta >= rho(d). Equivalent forms are in Theorem 2.
* (E2, completeness) nothing beyond existence. A computable modulus, if wanted, is a separate
  statement (a time bound), and is listed in the table as "modulus".

## 2. What recognition needs

Data d is a finite string of rationals (a candidate parameter set: masses, a_lo, a_hi, da, eta, h_max).
W(d, delta) is the statement "the conclusion holds for d at level delta". All soundness lemmas in
the repo have the shape of the lemma below, so W is monotone in delta.

**Lemma (shape).** If W(d, delta) and delta' >= delta then W(d, delta'). The threshold is
delta*(d) = min of the delta with W(d, delta), when W(d,.) is non-empty.

**Theorem 1 (a computable majorant gives a decidable sound test).** Let rho be partial computable with
rho(d) >= delta*(d) for d in Y. Put V(d, delta, n) to be: rho halts on d within n steps with value
at most delta. V is decidable. If V(d, delta, n) then W(d, delta). For every d in Y there are
(delta, n) with V(d, delta, n).

*Proof.* Step-bounded runs of a fixed program are decidable. If V holds then delta >= rho(d) >= delta*(d),
so W(d, delta) by monotonicity. For d in Y, rho(d) halts in some n steps, and delta = rho(d) does it. QED.

Fuel n is carried in the witness. This is the same trick as t2 Theorem 6.

**Theorem 2 (no free lunch).** Let Y be a set of data on which delta* is defined. These are
equivalent.

* (a) There is a partial computable rho, defined on Y, with rho(d) >= delta*(d).
* (b) There is a recursively enumerable relation R(d, delta) with R(d, delta) implying W(d, delta),
  and for every d in Y some delta with R(d, delta). (A decidable V with a witness is a special case.
  Any proof system in which one can certify W(d, delta) is another.)

*Proof.* (a => b) is Theorem 1. (b => a): enumerate R by a fixed dovetailing; rho(d) is the delta of
the first pair (d, delta) listed. It halts on Y. W(rho(d)) holds, so rho(d) >= delta*(d). QED (J1).

*Reading.* If the threshold of a soundness lemma has no computable majorant on a set Y, then
**no verifier, however clever, can certify the conclusion for every d in Y with that lemma.** In
particular a proof-carrying witness does not help. A recogniser can only cover a part of Y: the
part where it supplies a majorant. The program has a finite model (`finite_model_of_the_equivalence`):
a sound test that covers all of 1..40 yields the least threshold by search, and one that covers
1..20 leaves 21..40 undecided. The model is not the proof.

**Theorem 3 (the completeness side needs no effectivity).** Let V be decidable and K a set of starts.
These are equivalent.

* (a) For every x in K there is a w with V(x, w).
* (b) There is a partial computable w_K, defined on K, with V(x, w_K(x)) for x in K.

*Proof.* (b => a) is clear. (a => b): enumerate all finite strings w in a fixed order; w_K(x) is the first
w with V(x, w). V is decidable, so each test ends; the search halts on K by (a). QED.

So "constants computable from x" for a kind K, once V is decidable, is the same as (a), and an
ineffective proof of (a) (compactness, a diagonal limit, a contradiction by limit) is fully enough for
Sigma_1 membership. No modulus comes with it. A modulus would be a bound on |w_K(x)| as a computable
function of x. It is not shown for any format.

**Proposition 4 (rational tests).** Cube roots and square roots in a threshold cost nothing.
The program proves (exact arithmetic, no float):

* `S >= D^(2/3)` for D >= 0 is the rational test `S^3 >= D^2` (theorems `cube_test_forward`,
  `cube_test_backward`, with T = S^(3/2), T^2 = S^3).
* `S >= (4 C_L / j)^(2/3)` is `S^3 j^2 >= 16 C_L^2` (theorems `margin_threshold_without_root`
  and its converse). This is the S_0 of r2-g1-drift-uniform-S-star.
* A sound test may use any rational majorant: a root in a numerator is replaced by a rational u with
  u^2 >= x, and a root in a denominator by a rational lo with lo^2 <= x (theorems `numerator_root_above`,
  `denominator_root_below`, `majorant_threshold_is_sound`).

On the sample (m1 = m2 = 1, m3 = 1/2, a_lo = 1, a_hi = 2, da = 1/4, eta = 1/2, h_max = 1) the rounded
threshold of r2-g1-drift-bootstrap-nohit is S_geo = 28 and a rational D_up. The test
`S >= S_geo and S^3 >= D_up^2` accepts S = 10^12 and refuses S = 14 at both precisions 10^-6 and 10^-12.
This checks only that the arithmetic runs. Whether S = 10^12 is large enough for that sample is the claim of
the other leaf (J2).

## 3. Kinds of ineffectiveness found

Reading the leaves, the places where a limit or compactness argument produces a number are these.

1. **Compactness for a constant** (a smooth function on a compact set has a bound; no value given).
   Present in: t2 Theorem 2 (M, C, D of the validated chain); s1-averaging section 5 (the bound
   C_W' for the Kepler primitive, so C of `C S^-5/2` is not explicit); r2-g1-averaging section 7.
2. **Non-effective descent** (note 125's clock order p and R_0). Present in the R route through
   note 132 (read in r2-g6-r-ch-exponent-chain, not by me).
3. **Perturbative "sufficiently small"** (Moser, Alekseev): e_0 and m(e) of the Sitnikov theorem.
   No source read there gives a value (r2-g8-o-sitnikov-statement Q1).
4. **A missing constant** that is not a limit argument but is simply not written: note 39
   estimate 1 (H-C of r2-g8-o-lam-boxes); the P3 rate constants K and T_0 (H_conv); the dependence
   S*(H) for a general H (r2-g1-drift-h-and-outer-bound-uniform).
5. **Diagonal limit to build a start** (note 143, read in o4 and o6): existence of a real start with
   infinitely many matched returns. Completeness side, and not a rational start anyway.
6. **Chazy-type existence**: the trichotomy B, P, O of J3 in r2-g9-t3-coverage-reduction. It is
   a hypothesis of Theorem A there, used only for totality of the decision method, and not a threshold
   of any V.
7. **Contradiction by limit in a tail.** One occurrence: r1 section 2 shows s_inf^2 >= kappa d^3/a^2 by
   "suppose not; then for t large r'' <= -c". It concludes a bound on a limit value, not a threshold
   that a verifier must read. r2-g6-r-spin-slack-one-sided-leg replaces it by a direct argument
   with explicit constants (its status line says no compactness is used). In the M1 drift lemma
   as stated in r2-g1-drift-bootstrap-nohit the argument is a continuity (bootstrap) argument on
   a set of "good" times with explicit constants. I did not read its proof, so I do not say it has no
   hidden limit.

I found no contradiction by limit in the P3 tail of p3-strict-limit-clearance: `T_tail = max(T0, 2K/delta)`
is explicit once K, T0, delta are given. The ineffectiveness is one step earlier, in H_conv (K and T0 are
not shown to exist or to be computable).

## 4. The table

Columns: **format** (node of LEAF_B.md); **threshold**; **side** (S soundness, C completeness);
**effective** (yes, no, open; "n/a" when the item is not a threshold of V); **where**.
"Proved" means proved in the cited leaf, to the status that leaf gives. Joins and sorries are in
those leaves.

| Format | Threshold | Side | Effective | Where proved or stated |
| --- | --- | --- | --- | --- |
| A (start) | sign of E; equality test | S | yes | a1 (hand), a2, a4: decidable. No bit-size bound (a4). Radical termination rests on a1. |
| S1 | section radius S* of the drift lemma DR, single trip, all three far bodies | S | yes, if the leaf is right | r2-g1-drift-bootstrap-nohit section 1: S* = max(S_geo, D*^(2/3)), explicit in masses, a_lo, a_hi, da, eta, h_max. Rational test in Prop. 4. Bootstrap proof not read by me. |
| S1 | S* = 10^12 of s1-spin, range kappa >= 1/4, e0 in [1/10, 9/10], a0 = 1, h0 <= 4 | S | yes (in range) | s1-spin-and-energy-drift (Range line). Other ranges: see next row. |
| S1 | S*(H) for general h bound, and general range | S | open | r2-g1-drift-h-and-outer-bound-uniform (S* depends on H, "the one named sorry"); the bootstrap-nohit leaf has h_max inside D*, so this row may already be closed. Not reconciled. |
| S1 | constant C of the averaging remainder `C S^-5/2` (spin to order S^-5/2) | S | **no** | s1-averaging section 5, r2-g1-averaging section 7: compactness, `C_W'` not explicit. Hypothesis H-AVG (section 5). |
| S1 | tidal force and potential constants | S | yes | s1-tidal-force-and-potential-bounds-general (explicit; one Taylor sorry). |
| S1 | launch-set test; grazing band | S | yes (exact launch test); band fails the test | s1-compact-launch-set-interval-validation (index). Not a threshold. |
| S2 | validated chain constants M, C, D, step size h, bit width B | C | no, not needed | t2 Theorem 2 (compactness). V checks the chain (t2 Theorem 6). Modulus: n of order T/q^3 for the scheme; not shown for the true orbit (L2). |
| S2 | window T and level S of the finite cover | C | no, not needed | r2-g3-s2-finite-cover-good-S ("how large T can be taken is not given"). |
| S2 | change-of-pair constant | S | yes | s2-jacobi-change-map (proved, norm at most the golden ratio). |
| S2 | hysteresis dwell time | S | yes | s2-hysteresis-dwell-time (proved). |
| S2 | tail barrier exists for the compact tail | C | open (existence, not a threshold) | t2 L3. |
| S2 | flow size computable, uniformly in x | C | yes (semi); modulus open | r2-g9-t3-flow-computable: F(x,t,n) halts exactly when the lifted orbit exists on [0,t] and is within 2^-n. No running-time bound (its section 0 (c)). |
| R | tail constants of the zero-speed departure | S | yes | r1 (proved by hand, own constants). |
| R | spin slack on a one-sided leg | S | yes (conditional on r1 tail facts) | r2-g6-r-spin-slack-one-sided-leg (no compactness; explicit). |
| R | e_inf > 0 (the limit eccentricity, feeds eta = e_inf/2) | S | open | same leaf section 7: "cannot be made effective in this file". Needs a certificate of e_inf > 0, which is a P3-type tail claim. |
| R | clock order p, R_0, exponent C(H) of note 132 | S | **no** | r2-g6-r-ch-exponent-chain (note 125 says no effective p or R_0). And the grid contradiction fails anyway: C(H) > 2H + 5 (same leaf). Hypothesis H-CLK. |
| M0 | confinement bound S1 + 2P/(-E) | S | yes | m0-confinement-bound (index: proved). |
| M1 | S_0 = max(S*, (4 C_L/j*)^(2/3), 2 a_hi + d), one trip | S | yes given DR constants | r2-g1-drift-uniform-S-star (algebra in its program). DR is its named sorry `DR_uniform_in_B`; see the S1 rows. |
| M1 | one margin j* for all trips, one S for all trips | C | open (existence) | t1 ledger class K. The error-class route cannot close it (m1o-no-summable-shortcut). |
| M2 | gate: which levels switch | S | yes | s2-switch-gate-all-levels (exact table, 12 of 195 gated). Carry beyond the band: sorry there. |
| M2 | number of switches, time cost | C | open | m2-infinite-switches-time (needs hypothesis DENS). |
| P1 | certified prefix: step count, box widths | C | yes (check); modulus open | p1-certified-prefix (soundness conditional; completeness a sketch); t2 Theorem 6 gives the cost of V. |
| P1 | existence of a last outward crossing at a finite time | C | n/a | in the definition of kind P; search finds it. |
| P2 | S* = max(1, 2a, 2 c2/K) of the energy integral | S | yes, given (H) | r2-g5-p2-equality-as-exact-energy-integral section 1. (H) bounds r <= a and |h| <= H along the orbit; it is a hypothesis (H16, J2), so it needs its own certificate. Open. |
| P2 | equality Delta = 0 | S | n/a: no threshold, no finite certificate off invariant varieties | r2-g5-p2-no-open-certificate-for-equality; t2 Theorems 7, 8, L5'. |
| P3 | T_tail = max(T0, 2K/delta) | S | yes given K, T0, delta | p3-strict-limit-clearance sections 2, 3 (explicit). |
| P3 | K, T0 of H_conv; H_R | S | open | p3-strict-limit-clearance sorries 1, 2. p3-limit-binary-exists gives upper bounds under H1 to H5; I did not check that K is explicit there. |
| P3 | delta <= rho_inf - d, delta > 0 | C | yes, carried in w | p3-strict-limit-clearance section 1 item 2. Absent at rho_inf = d (P2). |
| O1 | return times, uniform estimates as b -> 0 along the family | S | open | t2 L6. |
| O1 | e_0 and m(e) of Moser's theorem (Sitnikov model) | S | **no** | r2-g8-o-sitnikov-statement Q1 (no source gives a value; sources not read by me). Hypothesis H-MOS. |
| O2 | window `3/4 <= beta M <= 1`, M > 2 H^2 | S | yes, conditional | o6 (two sorries). |
| O2 | time of a visit against its peak | S | yes, conditional | o2 (takes note 41's bounds as hypothesis). |
| O3 | explicit constant of note 39 estimate 1 (binding covector box) | S | **no** | r2-g8-o-lam-boxes (H-C; the sibling leaf is missing). Hypothesis H-LAM. |
| O3 | diagonal limit that builds a start (note 143) | C | no, not needed; but yields no rational start | o4, o6 (read through those leaves). |
| O3 | change-of-pair map on each transition | S | yes | s2-jacobi-change-map. |
| T | Chazy trichotomy B, P, O | n/a | n/a | r2-g9-t3-coverage-reduction J3. Used for totality only. |

Count. Rows marked **no**: four on the soundness side (averaging constant, clock order, Moser,
note 39 constant). Rows marked no and not needed: three, on the completeness side. Rows marked open on
the soundness side: five. The rest are yes, mostly conditional on named sorries of their own leaves.

## 5. Ineffective thresholds moved to named hypotheses

By Theorem 2, a soundness lemma with an ineffective threshold gives no verifier, so each one is
stated as an assumption that a leaf must carry.

* **H-AVG.** There is a computable function C(M, a_lo, a_hi, delta) bounding the averaging remainder:
  `|Delta s - A| <= C S^(-5/2)` for the inner elements in K. Today only existence (compactness).
  Needed wherever spin is controlled beyond the order S^(-3/2) of the bootstrap route. Leaf to carry it:
  s1-averaging-remainder-many-revolutions, r2-g1-drift-averaging-remainder-h3.
* **H-CLK.** An effective clock order p_eff(H, D, d_F, masses, eta) (the (E) of r2-g6-r-ch-exponent-chain).
  Without it note 132's exponent is not a function. With it, the grid argument still gives no
  contradiction, because C(H) > 2H + 5 (same leaf). So the R route through note 132 is blocked twice, and
  the replacement is r2-g6-r-spin-slack (which needs only H-EINF below).
* **H-EINF.** A certified rational eta with eta <= e_inf / 2, for the limit orbit of a P-start. This is not
  a threshold of a lemma but an input that the spin-slack leaf cannot compute.
* **H-MOS.** A rational e_0 > 0 and a computable m_bar(e) >= m(e) for rational e in (0, e_0], with Moser's
  theorem (or Alekseev's, with a larger range) holding at those values. Only if an O-verifier is built on
  that theorem. The leaves list the theorem as quoted from sources not read.
* **H-LAM.** The explicit constant C of note 39 estimate 1, in the form `|d(beta) - d(1 - x^2/2)| <= C S^(-1/2)`
  with C computable from the box. Leaf to carry it: r2-g8-o-lam-boxes (as H-C), o4 (as `Lam`).
* **H-CONV.** Rationals K, T0, S0 with the rate `rho(t) >= rho_inf - K/t` for t >= T0 and R(t) >= S0 on the
  tail, as functions of the certified crossing tube. Leaf: p3-strict-limit-clearance (H_conv, H_R).
* **H-H.** S*(H) computable for every bound H on the angular momentum of the outer orbit. Leaf:
  r2-g1-drift-h-and-outer-bound-uniform; may be closed by the h_max of the bootstrap-nohit leaf.

None of these is proved here. Each is a precise statement that a later leaf can discharge or refute.

## 6. What this does for T3

* A format's **soundness** proof is a computable test exactly when its thresholds are computable (Theorem 2),
  so for the formats whose rows are all "yes" the verifier is a program. These are the S1 single trip
  with the bootstrap constants, M1 one trip, R by spin slack, P3 given H_conv, and S2 chains and swaps.
  Not shown for any format as a whole: every row is conditional on its leaf.
* The formats P2 and O have no threshold-free route today: P2 needs (H) and a finite certificate of
  equality (open, L5'), and O needs H-MOS or H-LAM and the family estimates (L6).
* **Completeness** is not helped or hurt by ineffective existence (Theorem 3). The open half of T3 is
  existence of a certificate for every start of each kind, which this leaf does not address.
* A time bound for the dovetail would need moduli (section 1, E2). None is proved for any format.

## 7. What is not shown

* No row was checked against the proof in its leaf. I read statements and status lines.
* The set of formats is the list of LEAF_B.md nodes. I did not check that the t1 ledger has no further
  threshold. The ledger was not read.
* Theorem 2 treats thresholds one-dimensional and monotone. A threshold in several variables with a
  non-monotone condition would need the same argument per variable, not done.
* Whether proof mining (Kohlenbach) could extract computable bounds from the compactness steps of rows
  marked **no** is not studied. Sources not read. It would turn H-AVG into a theorem if it applies.

Sorries listed by `uv run chemlean --sorries`: `bootstrap_S_star_is_a_threshold` (J2) and
`computable_majorant_iff_covering_recogniser` (J1). The full test suite was not run. Ruff was run on the new program file only.
`general_theorem.chem.py --sorries` was not run, since no file of the repo changed.
