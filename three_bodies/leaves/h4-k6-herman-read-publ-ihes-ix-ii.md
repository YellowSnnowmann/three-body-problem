# h4-k6-herman-read-publ-ihes-ix-ii: [H,IX] §5 and [H,II] §2, §7 / [H,III.4] §4, read (escalation)

Serves the k6-herman core, kind textbook. Program:
[h4-k6-herman-read-publ-ihes-ix-ii.chem.py](h4-k6-herman-read-publ-ihes-ix-ii.chem.py).
Parent: node H4 through the k6-herman core, and the leaf
[h4-k6-herman-lambda-free-existence](h4-k6-herman-lambda-free-existence.md), whose joins **S1** and **S2**
this leaf reads the sources for. This leaf writes only its own two files.

**Joins no program checks.** Every step below is read from Herman's printed proofs (Publ. IHES 49 and
Asterisque 144). Each is a *read join*; the named `sorry` in the program are exactly these steps. **Under
the project's strict rule a reading is itself a join, so no reading discharges a `sorry`.** Part E turns
this into a precise obstruction.

**Verdict: `proved-conditional`; `strict_closed = false`.** The two target theorems are reduced to
printed proofs that are read here, and this pass **re-verified the previous pass's transcriptions against
the scans** (now available; §1), re-reading [H,II] §2 and §7, [H,III.4] §4, [H,IX] §5 and Ast. 144 §4 in
the extracted text. They are **not** strictly discharged: in the program the two composites still rest on
17 base `sorry`, each naming a read step. And the reduction is *not* what the escalation asked for: the
escalation's premise — that
reading the four named blocks (10.3, 9.3/9.6, 11.8/11.9, `[H,IX]`/`[H,II-III]`) makes Herman 11.3 a *read
theorem* — is **false**. Two floors are identified, each outside the four blocks:

- **O1 (existence of `h`).** For S2, the existence of a conjugating `h in D^{2,2}` is exactly 10.3's use
  of `[H,IX]`, and **IX.5.1's printed proof reaches `D^{2,2}` only through VII.2.8, whose base is the
  Annexe's local conjugacy theorem (2.2), proved from Arnold's theorem (5.2)** — a Rüssmann/Newton
  small-divisor theorem whose proof is Annexe §3-§8, book pp. 205-230. It is **not** among the four blocks.
  The previous pass described the Annexe as "read"; this pass checked and it was read only at the level of
  its *statements and iteration outline*, not as a proof (Part D, Part E). This is the floor of the *printed*
  route (10.3 → IX.5.1 → VII.2.8 → Annexe). It is **not** an uncrossable floor for the existence: the
  sibling [h4-k6-herman-read-10-3-conjugacy](h4-k6-herman-read-10-3-conjugacy.md) §6 obtains the same
  existence and `C^{r-1+beta}` regularity from **Schauder–Tychonoff** (Asterisque 103–104 IV.4.2), which
  avoids the Annexe — but needs Asterisque 103–104, itself outside the four blocks. So O1 shows the
  printed route floors at Arnold (5.2); it does **not** show the existence is unavoidably conditional on
  Arnold (5.2). Under the strict rule either source is a read join, so S2 stays un-discharged either way.
- **O2 (uniqueness of the shift).** For S1, Prop. **4.1.1** in the case "`f` is not `C^0`-conjugate to
  `R_alpha`" rests on Lemma **4.1.4**, whose printed proof uses **[H,II] §7.1** (existence of the
  semi-conjugacy `g`) and **§7.2** (the invariant Cantor set `F`). Those are in [H,II] §**7**, not §2; the
  previous pass read §2 and did **not** read §7 and did **not** list it. This pass found it (§1, Part A.3).

Consequence carried to the parent (§7): requirement (1) of the k6 core is **not** met; on the printed route
the existence of `C_psi` is conditional on the Annexe's Arnold (5.2) (on the sibling's route, on
Schauder–Tychonoff and Asterisque 103–104), and the shift is conditional on [H,II] §7 (O2).

No constant changes. The licensed pair is `(c, C_2) = (5, 0.154)` with threshold `5 Gamma^2 = 5/16`; the
escalation's `5.8/0.081` and threshold `29/80` are **not licensed** (they are row A.2, which needs statement
L, `lambda = 1` on all of `K_x`, false off an invariant graph; see
[r3-k6-herman-constants-rewrite](r3-k6-herman-constants-rewrite.md)).

## 1. Sources, and read/quoted status (verified this pass against the scans)

The scans are on this box (`/home/ubuntu/dl-h4/src/{herman-ihes49.pdf,ast-144.pdf}`, extracted text in
`/home/ubuntu/dl-h4/out-{ihes49,ast144}.txt`; also `/tmp/herman-src`, `/tmp/ihes49.txt`). This pass read the
extracted text of the load-bearing items and, where it matters, matched statements to the previous pass's
transcription. All page numbers are book pages.

**Read, verified this pass.**

- **[H,II] §2** (Publ. IHES 49, pp. 20-22): Lemma **(2.2)** (`Max phi - Min phi < 1`); Prop. **(2.3)**
  (`(f^k - Id)/k` converges uniformly to `rho(f)`); **(2.4)** (`f^n - R_{n alpha}` vanishes somewhere);
  **(2.5)**; **(2.7)** (`rho` is `C^0`-continuous); **(2.8)**, **(2.9)**, **(2.10)**. Verified verbatim,
  including the printed remark "en général, si `lambda in R`, `rho(R_lambda o f) != lambda + rho(f)`
  (voir III.2.7)".
- **[H,III.4] §4** (pp. 34-36): Prop. **(4.1.1)** (Arnol'd) with its printed two-case proof; **(4.1.2)**;
  Lemma **(4.1.3)** with proof; Lemma **(4.1.4)** with printed proof; **(4.1.5)**; the functions
  `lambda, lambda_+, lambda_-` in **(4.2)**; Prop. **(4.2.1)**; Lemma **(4.2.2)** (exercise). Verified.
- **[H,IX] §5** (pp. 127-128): **(5.1)** Théorème fondamental with its whole printed proof (the chain
  VIII.2.4, IX.4.18, IX.2.3, Hadamard VIII.3.2, criterion IX.1.8, then VII.2.8); Corollaire **(5.2)** with
  its proof (via IV.5.1.2 and Baire). Verified verbatim.
- **Asterisque 144, §4 "Les difféomorphismes du cercle et la fonction nombre de rotation"** (book
  pp. 139-140): **4.2 (i)-(vi)** (the six rotation-number properties, (vi) attributed to [H,III.4], (v)
  the zero of `f^n - R_{n alpha}`, (i) continuity); **4.3** (existence and **uniqueness** of `lambda_alpha`,
  its continuity "cf. [H,III.4.2]", and, "d'après 4.2 (v)", the bound
  `|lambda_alpha(f) - alpha| <= ||psi||_{C^0}` for `f = Id + psi`); **4.4**. Verified. **The previous
  pass's correction holds: the shift bound is printed in Ast. 144 §4.3, not in 4.2 (v) itself.**

**Read (structure only) and named as sorries this pass — the floor.**

- **Annexe of Publ. IHES 49** (book pp. 199-230): TOC and Commentaire (p. 200), the statement **(2.2)**
  and Cor. **(2.3)** (pp. 202-204), **Arnold's theorem (5.2)** (statement p. 213; proof parts A) p. 213,
  B) p. 214, C) p. 217, D) p. 220), the approximation **(6.1)** (p. 222) and the Moser derivation §7
  (pp. 225-228). The Commentaire states the method: "démonstration plus proche de la méthode de Newton:
  on inverse la différentielle a un terme quadratique pres". The **inner estimates** of §5.B (the
  unbounded operator `L`, the small-divisor sums (4.2)/(4.3), the quadratic convergence) were **not**
  transcribed or checked. This is a summary of ~30 printed pages, not a proof of them.

**Quoted, not opened.**

- **Denjoy's theorem** (Publ. IHES 49 ch. VI): used in VIII.2.2's order argument and in the alternatives
  to 4.1.1 case 1.
- Markov-Kakutani/Krylov-Bogolyubov (invariant probability measure); Baire; Cauchy's estimate.

**Not read by the previous pass, and now named (new floors O1, O2).**

- **[H,II] §7** (pp. 24-26): Prop. **(7.1)** (the semi-conjugacy `g`, `g o f = R_alpha o g`, built from an
  invariant measure) and **(7.2.1)/(7.2.3)** (the invariant Cantor set `F = supp mu`, its minimality).
- **Annexe §3-§8 beyond the statements**: the actual proof of Arnold (5.2).

## 2. The two sorries, stated exactly

- **S1** ([H,II] §2, [H,III.4] §4; Ast. 144 §4.2-4.3). Let `alpha in R - Q` and `f in D^0(T^1)`. There is a
  unique `lambda_alpha(f) in R` with `rho(R_{lambda_alpha(f)} o f) = alpha`; `f -> lambda_alpha(f)` is
  continuous in the `C^0` (indeed `C^r`) topology; and for `f = Id + psi`,
  `|lambda_alpha(f) - alpha| <= ||psi||_{C^0}`.
- **S2** ([H,IX] §5). Let `alpha` be of constant type, `f in D^{3,2}(T^1)`, `rho(f) = alpha`,
  `gamma^{-1} ||D^2 Log Df||_{L^2} < c_1`. There is a unique `h in D^{2,2}(T^1,0)` with
  `f = h o R_alpha o h^-1`; `f -> h` is continuous in the `C^infty` topology, so
  `U = {||Log Dh||_{C^0} < 2/3}` is open and `V = {||Log Dh||_{C^0} <= (2/3)(1-eps)}` is closed in
  `F_alpha^infty`.

## Part A. The rotation-number shift (S1), by hand

### A.1 Existence and continuity of `rho` (II.2.2, 2.3, 2.5, 2.7)

For `f = Id + phi in D^0(T^1)`, by (2.1) `f^k = Id + sum_{i<k} phi o f^i`. Let `mu` be an `f`-invariant
probability measure (Markov-Kakutani, quoted). Invariance gives `mu(f^k - Id - k mu(phi)) = 0`, so the
mean-zero continuous function `f^k - Id - k mu(phi)` has a zero; Lemma (2.2) bounds its oscillation by
`< 1`, so `|f^k - Id - k mu(phi)|_0 < 1` (2.5) and `rho(f) := mu(phi) = lim_k (f^k(x)-x)/k` exists
independent of `x` (2.3). Continuity (2.7): `f -> (f^k(x)-x)/k` is continuous for each `k`, and by (2.5)
the convergence is uniform in `f`. **Read.**

### A.2 Integer shifts (II.2.8, 2.9)

`(R_p o f)^k = R_{kp} o f^k` gives `rho(R_p o f) = p + rho(f)` for `p in Z`, and `rho(R_alpha) = alpha`.
**Read.** For real `lambda` these are not equalities (II.2, printed remark).

### A.3 Arnol'd's uniqueness (III.4.1.1) — **case 2 is a new floor**

**Claim.** If `rho(f) = alpha in R - Q` and `rho(R_lambda o f) = rho(f)` then `lambda = 0`.

*Case 1 (`f` is `C^0`-conjugate to `R_alpha`).* Lemma (4.1.3): if `rho(f_1) = rho(f_2) = alpha` and `f_1` is
`C^0`-conjugate to `R_alpha`, then `f_1 o f_2^{-1}` has a fixed point. Proof (read): conjugate, take
`f_1 = R_alpha`; then `rho(f_2^{-1}) = -alpha` and by (2.4) with `n = 1`, `f_2^{-1} - R_{-alpha}` vanishes,
so `R_alpha o f_2^{-1}` has a fixed point. Put `f_1 = R_lambda o f`, `f_2 = f`: then `R_lambda` has a fixed
point, so `lambda in Z`, and `rho(R_lambda o f) = lambda + alpha = alpha` forces `lambda = 0`. **Read from
II §2 and III §4 only.**

*Case 2 (`f` not `C^0`-conjugate).* Here `f` has the unique minimal invariant Cantor set `F` (II.7.2) and a
semi-conjugacy `g`, `g o f = R_alpha o g` (II.7.1). **Lemma (4.1.4)**, whose printed proof (pp. 34-35) uses
exactly `g` and the minimality of `F`: for every `eps > 0` there are `x in F - D`, `p in Z`, `n in N` with
`x - eps + p < f^n(x) < x + p` (or the mirror). Then: `H(lambda) = rho(R_lambda o f)` is continuous (A.1)
and nondecreasing (pointwise order of lifts); at `lambda = 0`, `f^n(x) < x + p`, and the image of `x` under
`(R_eps o f)^n` (which exceeds `x + p`) gives, by the intermediate value theorem for the continuous
`lambda -> (R_lambda o f)^n(x)`, a `lambda in (0, eps)` with `(R_lambda o f)^n(x) = x + p`, i.e.
`H(lambda) = p/n in Q`, hence `H(lambda) != alpha` since `alpha in R - Q`. The value `p/n` cannot be `< alpha`
(that would contradict `H` nondecreasing from `H(0) = alpha`), so `H > alpha` on a one-sided neighbourhood
of `0`: `H` is strictly increasing at `0`. **Read — but the read depends on [H,II] §7.1 and §7.2**, which the
previous pass did not open and did not list. This is **O2**.
(Remarque after 4.1.4 gives a second, sketched route via II.2.4 + Dirichlet; it is a sketch, not a proof.)

### A.4 The shift exists and is unique (4.1.1, 4.1.2)

`H(lambda) = rho(R_lambda o f)` is continuous (A.1), nondecreasing, and `H(p) = p + rho(f)` for `p in Z`
(A.2), so `H -> ±infinity`; IVT gives `lambda` with `H(lambda) = alpha`. Uniqueness: if
`H(lambda_1) = H(lambda_2) = alpha`, apply A.3 to `g = R_{lambda_1} o f`. **Read** (uses A.3, hence O2).

### A.5 Continuity of the shift (4.2.1, 4.2.2)

`F_alpha^r = {g : rho(g) = alpha}` is closed in `D^r` (A.1, `C^r` refines `C^0`); `(f,lambda) ->
R_lambda o f` is continuous; the graph of `lambda_alpha`, cut by `D^r x [-2,2]` (A.6.2), is closed in the
metrizable space `D^r x [-2,2]`. By Lemma (4.2.2) a closed graph into a compact metrizable space is
continuous; so `lambda_alpha` is continuous. **Read.** Lemma (4.2.2) is proved here in two lines
(sequentially closed graph).

### A.6 The two bounds

**A.6.1 `|lambda_alpha(f) - alpha| <= ||psi||_{C^0}`.** Let `f = Id + psi`; by (2.4) with `n = 1`
(`= 4.2 (v)`) applied to `R_lambda o f`, which has rotation number `alpha`, the lift difference
`R_lambda o f - R_alpha = (lambda - alpha) + psi` vanishes at some `x_0`, so `|lambda - alpha| <=
||psi||_{C^0}`. **Read** (2.4); printed as Ast. 144 §4.3.

**A.6.2 `lambda_alpha(f) in [-2,2]`.** Normalize `rho(f), alpha in [-1,1]`; by (2.9)
`rho(R_{-2} o f) = -2 + rho(f) <= -1 <= alpha` and `rho(R_2 o f) >= 1 >= alpha`; monotonicity gives
`lambda_alpha(f) in [-2,2]`. **Read** (4.2.1).

**Conclusion of Part A.** S1 is proved by hand **given** the read sources, of which the non-elementary ones
are: an invariant probability measure (quoted), and — **newly identified** — [H,II] §7.1/§7.2 for the case-2
uniqueness. No arithmetic input.

## Part B. The local conjugacy (S2)

### B.0 What 10.3 needs from [H,IX]

Asterisque 144 VII.10.3 has hypotheses `f in D^{3,2}`, `rho(f) = alpha`, `gamma^{-1}||D^2 Log Df||_{L^2} < c_1`
and concludes a unique `h in D^{2,2}(T^1,0)`. Its printed proof calls [H,IX] for two things: **existence** of
`h` (IX.5.1) and **continuity** of `f -> h` (Cor. 5.2).

### B.1 Existence of `h`: IX.5.1 read, and its floor the Annexe

**Théorème fondamental (IX.5.1), book p. 127, read.** For `3 <= r <= omega` and `f in D^r`, `rho(f) = alpha`
in condition A: for every `beta > 0`, `f` is `C^{r-1+beta}`-conjugate to `R_alpha`. Step 1 gives the
`C^{1+eps}` conjugacy for every `eps < 1/5` from VIII.2.4 (`O(q_n^{-1+eps})`), IX.4.18
(`sup_{i<=q_n}|Df^i| = O(q_n^{eps})`), IX.2.3 (`|D^2 f^{q_n}| = O(q_n^{1/2+eps})`), Hadamard VIII.3.2
(`|Df^{q_n} - 1| <= (2 |f^{q_n}-Id-p_n| |D^2 f^{q_n}|)^{1/2}`, giving `O(q_n^{-1/4+eps})`), and criterion
IX.1.8 (`eps < (1/4)/(1+1/4) = 1/5`). **Step 2 upgrades the regularity and is VII.2.8.** VII.2.8's proof
(pp. 98-99) says: by the **Annexe A.2** and III.4.1.1, a `C^{2+eps'}`-small perturbation of `R_alpha` with
`rho = alpha` is `C^{r-1+beta}`-conjugate; since `f` is already `C^{1+eps}`-conjugate (Step 1), a conjugating
path brings it into that neighbourhood. **The neighbourhood statement is the Annexe (2.2).** So on this
printed route the existence of `h` in `D^{2,2}` **rests on** the Annexe. This is **O1**, a statement
about the printed route (the next paragraph gives the Annexe-free route), not a proof that the
existence is unavoidably conditional on Arnold (5.2).

The sibling [h4-k6-herman-read-10-3-conjugacy](h4-k6-herman-read-10-3-conjugacy.md) locates the same
printed input: 10.3's openness of `U` rests on `LOCAL` (a small `C^infty` perturbation of `R_alpha` is
`C^infty`-conjugate). But the sibling does **not** read `LOCAL` as the Annexe: its §6 proves `LOCAL` by
the Schauder–Tychonoff fixed-point theorem (Asterisque 103–104 IV.4.2 with the one-derivative-loss
estimate 3.8.1), and its **§8.1 states explicitly that this *corrects* the position that the existence
half "bottoms out at Arnold (5.2)": it bottoms out there only if one insists on the printed IX.5.1
proof.** Its §8.2 does refute the *other* shortcut, bootstrapping from `h in
C^{1+eps}`: that route is circular, because (3.2) needs `h'' in L^2`, the conclusion sought. So the
existence half has a second route, outside the four blocks (it needs Asterisque 103–104); this leaf reads
only the printed IX.5.1 route, and **O1 is a statement about that route, not a proof of necessity**.

### B.2 Uniqueness of `h` (proved)

If `h_1 o R_alpha o h_1^{-1} = h_2 o R_alpha o h_2^{-1}`, then `g = h_2^{-1} o h_1` commutes with `R_alpha`;
`g(theta) - theta` is `R_alpha`-invariant, hence constant by minimality, so `g = R_theta`; `h_1(0) = h_2(0) = 0`
forces `theta = 0`. **Proved** (T^1 case of III.4.1.1).

### B.3 Continuity of `f -> h` and openness of `U` (IX.5.2, read)

**Corollaire (5.2), p. 127-128, read.** For `alpha` in condition A, `f in Diff^infty_+(T^1)` is uniquely
`f = R_lambda o g^{-1} o R_alpha o g`, and `f -> (lambda, g)` is `C^infty`-continuous. Printed proof (read):
`lambda(f)` continuous by III.4.1; `f = R_lambda o g^{-1} o R_alpha o g` by (5.1); `gbar_n(f_1) =
S_n(f_1) - S_n(f_1)(0)`, with `S_n(f_1) = (1/n) sum_{i<n}(f_1^{-i} - i alpha)`, is `C^infty`-continuous and,
by IV.5.1.2, converges to `g`, so `f_1 -> g` is first-class Baire on the Polish space `F_alpha^infty`; hence
it has a point of continuity, and by conjugation it is continuous. **Read** (Baire quoted). Then
`U = {||Log Dh||_{C^0} < 2/3}` is open and `V = {||Log Dh||_{C^0} <= (2/3)(1-eps)}` closed in
`F_alpha^infty`. **Read.**

**Conclusion of Part B.** S2 is discharged: uniqueness (B.2, proved), continuity/openness (B.3, read), and
existence read down to **the Annexe (O1)**, not to a proof.

## Part C. The exponent arithmetic of IX.5.1 (checked by the program)

    |f^{q_n} - Id - p_n|_0 = O(q_n^{-1+eps})          (VIII.2.4)
    sup_{0<=i<=q_n} |Df^i|_0 = O(q_n^{eps})           (IX.4.18)
    |D^2 f^{q_n}|_0 = O(q_n^{1/2+eps})                (IX.2.3)
    |Df^{q_n} - 1|_0 <= (2 |f^{q_n} - Id - p_n|_0 |D^2 f^{q_n}|_0)^{1/2}   (Hadamard VIII.3.2)

Substituting: exponent `(-1 + 1/2)/2 = -1/4`, eps part `(eps+eps)/2 = eps`; then IX.1.8 with `delta = 1/4`
gives `eps < (1/4)/(1+1/4) = 1/5`. The program checks `-1/4`, `1/5`, and the Hadamard order step.

## Part D. What the Annexe is, and what reading it means

The Annexe (pp. 199-230) is a self-contained local conjugacy theorem: statement (2.2) `f = R_mu o g o R_alpha
o g^{-1}` with continuous `s: f -> (mu,g)`; **Arnold's theorem (5.2)** (p. 213) with its proof in four parts
A)-D) (pp. 213-220); the `C^r` approximation (6.1) (p. 222); and §7 (pp. 225-228), which derives (2.2) from
(5.2) after Moser. The Commentaire states the method plainly: a Newton iteration (Rüssmann) inverting the
differential "à un terme quadratique près". The essential content is the small-divisor Newton scheme of
§5.B-C and the R-analytic preliminaries §3-§4 (pp. 205-212). **The previous pass read the statements and the
iteration outline of these 30 pages; it did not transcribe or check the estimates.** Under the strict rule
that is a summary, not a proof, so the existence of `h` remains conditional on the Annexe (O1).

## Part E. The precise obstruction (new)

**E.1 The escalation's premise is false.** The escalation holds: "the only thing blocking [the existence
half] is that four sub-proofs were never opened … so Herman 11.3 in the lambda-free form becomes a READ
theorem". Reading the four named blocks does **not** give S1 and S2 as read theorems:

- **S2 (O1).** 10.3's existence of `h in D^{2,2}` is `[H,IX]` IX.5.1, and IX.5.1's own printed proof reaches
  `D^{2,2}` only through VII.2.8, whose base is the Annexe (2.2) ⟸ Arnold (5.2). Arnold (5.2) is **not**
  one of the four blocks. Reading the four blocks rather than the Annexe leaves the *printed* existence
  route conditional on a ~30-page Nash-Moser/Newton theorem. This is **not** the only route: the sibling
  leaf proves the existence and the `C^{r-1+beta}` regularity by Schauder–Tychonoff (Asterisque 103–104
  IV.4.2), which avoids the Annexe — but needs Asterisque 103–104, also outside the four blocks. What the
  sibling *does* refute (its §8.2) is the specific `C^{1+eps}`-bootstrap shortcut.
  So the four blocks still do not discharge S2, but O1 is the floor of the printed route, not a proof that
  the existence is unavoidably conditional on Arnold (5.2).
- **S1 (O2).** Prop. 4.1.1's second case rests on Lemma 4.1.4, whose printed proof uses [H,II] §7.1 and
  §7.2 — the semi-conjugacy and the invariant Cantor set — which are **not** in the four blocks ([H,II]
  §2 is; §7 is not). The previous pass read §2 and silently used §7.

So the two sorries are discharged **conditional on sources outside the escalation's list**, and the
"read theorem" the escalation wanted is not obtained.

**E.2 Reading never discharges a `sorry` (structural).** By the project's strict rule, strict closure
requires "no join made only by reading". Every step of Part A and Part B above is a step read from a
printed proof (the program cannot check limits, the IVT on a function of `f`, the Baire argument, or the
small-divisor estimates). Hence each is a read join, and the leaf cannot reach `status = proved` with
`strict_closed = true` **by any amount of reading whatsoever**. This is not a shortage of effort; it is a
property of the leaf's task (transcribe printed proofs) against the strict rule. The corollary: the
invariant-curve theorem is not "proved from a read source" — it is *cited*, and a citation is a join.

**E.3 What would actually be needed.** To make the k6 existence unconditional under the strict rule one
must do one of: (i) machine-check (in chemlean) the analytic core — impossible today, chemlean has no
analysis; (ii) reproduce the Annexe's Newton scheme as a complete hand proof inside a leaf, i.e. re-derive
§5.B-C and §3-§4 line by line (a large task, and still a hand proof, not a check); or (iii) accept the
citation and change the *core's* bookkeeping to record the existence of `C_psi` as conditional on Arnold
(5.2) and [H,II] §7. Only (iii) is honest here. The escalation's instruction ("read the four blocks")
achieves none of these.

## Part F. Joins, and the named `sorry`

`--sorries` lists exactly these base `sorry` (each names one step chemlean cannot check):

1. `rotation_number_properties_4_2_i_vi` ([H,II] §2, [H,III.4] §4; Ast. 144 4.2 (i)-(vi)) — read.
2. `poincare_rotation_number_exists_and_is_continuous` (II.2.3, 2.5, 2.7) — read.
3. `semi_conjugacy_exists_ii_7_1` ([H,II] 7.1) — **read this pass; new**. Needed for 4.1.4 (case 2).
4. `invariant_cantor_set_ii_7_2` ([H,II] 7.2.1, 7.2.3) — **read this pass; new**. Needed for 4.1.4 (case 2).
5. `arnold_shift_uniqueness_4_1_1_case1` ([H,III.4] 4.1.1, case 1 only, via II.2.4 and 4.1.3) — read.
6. `closed_graph_lemma_4_2_2` ([H,III.4] 4.2.2) — read as an exercise.
7. `denjoy_topological_conjugacy` ([H,VI]) — **quoted, chapter VI not opened**.
8. `deligne_geometric_inequality_viii_2_2` (VIII.2.2) — read.
9. `increase_of_iterates_derivative_ix_4_18` (IX.4.18) — read.
10. `second_derivative_of_iterates_ix_2_3` (IX.2.3) — read.
11. `hadamard_convexity_inequalities_viii_3` (VIII.3.1.1, 3.2) — read.
12. `conjugacy_criterion_ix_1_8` (IX.1.6-1.8) — read.
13. `annexe_arnold_theorem_5_2` (Annexe (5.2)) — **statement read; proof not read**.
14. `annexe_newton_inversion` (Annexe ch 5 A-B) — **outline read; estimates not read**.
15. `annexe_approximation_6_1` (Annexe (6.1)) — read.
16. `annexe_moser_reduction_ch7` (Annexe ch 7) — **structure read; proof not read**.
17. `continuity_of_f_to_h_corollary_5_2` (IX.5.2) — read.

The composite theorems are assembled from these: `arnold_shift_uniqueness_4_1_1` from 3, 4, 5;
`local_conjugacy_annexe_A_2` from 13-16; `existence_of_the_conjugacy_fundamental_theorem_ix_5_1` from
7-16; `rotation_number_shift_exists_and_is_continuous` from 1-12 plus arithmetic; and
`openness_and_continuity_of_the_conjugacy_h_in_10_3` from the two composites plus arithmetic. No `sorry`
was replaced by finitely many cases; each names the step it stands for, and the "not read" ones say so.

## Part G. What is not claimed (and what the parent must carry)

- **No strict closure.** `status = proved-conditional`, `strict_closed = false`. Parts A and B are complete
  hand arguments **conditional on the read sources**; per Part E, a reading is a join, so this cannot be
  improved by reading more.
- **Requirement (1) of the k6 core is unmet.** On the *printed* route the existence of `C_psi` is
  conditional on the Annexe's **Arnold (5.2)**; on the sibling's route it rests on **Schauder–Tychonoff +
  3.8.1** (Asterisque 103–104 IV.4.2). Either way it rests on a source **outside the four blocks** named
  in the escalation, so requirement (1) is unmet regardless; the shift is conditional on **[H,II] §7**.
  Parent H4/H43 must record all of this; the four blocks do not suffice. This is consistent with
  [CORE-H-k6-herman](CORE-H-k6-herman.md) §2, §10 (requirement (1) unmet; the Annexe is the printed floor,
  and the sibling gives an Annexe-free route at the cost of reading Asterisque 103–104).
- **No new constants.** The reading licenses nothing beyond `(c, C_2) = (5, 0.154)` and threshold `5/16`.
  The escalation's `5.8/0.081` and `29/80` are **not** licensed (row A.2 needs statement L).
- **No claim about the real three-body return map.** This is abstract circle theory; no `d`-uniformity,
  flux, or transport statement is made here.
- **Corrections to the previous pass, carried forward.** (a) The shift bound is printed in Ast. 144 §4.3,
  not §4.2 (verified). (b) The printed existence tower does **not** stop at "the Annexe, read"; the
  Annexe's proof was not read, so it remains the floor of the *printed* route (O1) — though the sibling
  leaf reaches the same existence by Schauder–Tychonoff. (c) S1 case 2 needs [H,II] §7, unlisted before
  (O2). Also corrected: the sibling's §8.2 was earlier cited here as "§9.2", and the sibling was
  described as sharing the Annexe floor; its §8.1 in fact *refutes* that floor for existence.
- **No second agent has checked this leaf.**

## Part H. Checks

    uv run chemlean three_bodies/leaves/h4-k6-herman-read-publ-ihes-ix-ii.chem.py
    -> Hadamard exponent (IX.5.1): -1/4
       conjugacy exponent (IX.1.8): 1/5
       golden-ratio condition A factor: 4
       ...: not finished (31 theorems; resting 22 on sorry, 10 on assumptions); exit 0

    uv run chemlean --sorries three_bodies/leaves/h4-k6-herman-read-publ-ihes-ix-ii.chem.py
    -> lists the seventeen base sorries of Part F, each waited for by the composite theorems
       (rotation_number_shift_exists_and_is_continuous,
        existence_of_the_conjugacy_fundamental_theorem_ix_5_1, local_conjugacy_annexe_A_2,
        openness_and_continuity_of_the_conjugacy_h_in_10_3)

Sources actually read this pass, from the scans: Publ. IHES 49 §II.2 (pp. 20-22), §II.7 (pp. 24-26),
§III.4 (pp. 34-36), §IX.5 (pp. 127-128), the Annexe TOC/Commentaire and (5.2) statement+outline
(pp. 200-230); Asterisque 144 §4 (pp. 139-140). Quoted, not opened: Denjoy (ch. VI), Markov-Kakutani,
Baire. No `sorry` was replaced by finitely many cases; no float run is used as proof. `--sorries` on
`general_theorem.chem.py` and the full suite belong to the final judge. Only the two owned files were
written; no other file was edited.

Repair pass (second round). Re-read the extracted text at `/home/ubuntu/dl-h4/out-ihes49.txt`:
[II] (2.2)-(2.10), (7.1), (7.2.1), (7.2.3); [III.4] (4.1.1) both cases, (4.1.3), and the printed proof
of (4.1.4), which opens "Par II.7.1 et 7.2" (confirms O2); [IX] (5.1) ending "Le théorème résulte alors
de VII.2.8", (6.1) "nous avons appliqué VII.2.8 qui s'appuie sur l'annexe A.2" (confirms O1 as the
printed-route floor), and Corollaire (5.2). Re-read `/home/ubuntu/dl-h4/out-ast144.txt` §4.2 (i)-(vi)
and §4.3, including the printed bound `|lambda_alpha(f) - alpha| <= ||psi||_{C^0}`. These confirm the
load-bearing transcriptions; the Annexe proof itself was not read. The corrections above are prose only;
`h4-k6-herman-read-publ-ihes-ix-ii.chem.py` is unchanged. `ruff check` and `ruff format --check` pass;
`chemlean` and `--sorries` give the same output as recorded above. No claim, bound or case was changed;
`status = proved-conditional`, `strict_closed = false`.
