# r3: a readable Schoenflies source, and the collar of r2-g3-annulus-embedding-extends

Round 3 leaf, kind textbook. It serves k8-topology and the global extension `F~` of
[r2-g3-annulus-embedding-extends](r2-g3-annulus-embedding-extends.md) (steps 5 to 7).
Program: [r3-k8-topology-schoenflies-source-and-collar.chem.py](r3-k8-topology-schoenflies-source-and-collar.chem.py).

**Verdict: proved-conditional** (adversarially re-checked: theorem numbers and pages 122, 123
confirmed against the scan; steps 5 to 7 hold; only wording fixed). A source was found and its statements were read. The
collar construction of steps 5 and 6 and the pasting of step 7 follow, with one small
repair (the disc automorphism in place of the radial move of `Psi(0)`). What the proof
rests on is the quoted Thomassen proof of Schoenflies and Hatcher's invariance of domain,
both named below. Nothing here is false or ill-posed.

## Sources, and what was read

- **Thomassen, *The Jordan-Schoenflies theorem and the classification of surfaces*,
  Amer. Math. Monthly 99 (1992), 116-130.** A scan of the paper is linked from
  Ranicki's Jordan page
  (`webhomes.maths.ed.ac.uk/~v1ranick/jordan/thomass.pdf`, 16 pages). I
  **read pages 116 to 124 as page images**: the introduction, Section 2 (Lemmas 2.1 to
  2.14, Proposition 2.11, Theorem 2.12) and Section 3 up to the middle of the proof of
  Theorem 3.1. The **statements** below are read. The proof of Theorem 3.1 (a limit
  of graph extensions, beginning p. 123; its opening was looked at, the rest not) was
  **not checked**. Nothing here rests on a check of that proof. The theorem is a quoted result.
  - **Theorem 2.12 (p. 122), Jordan curve theorem.** "If C is a simple closed curve in
    the plane, then R^2 \ C has precisely two regions, each of which has C as boundary."
  - **Theorem 3.1 (p. 123), Jordan-Schoenflies.** "If f is a homeomorphism of a simple
    closed curve C onto a simple closed curve C', then f can be extended into a
    homeomorphism of the whole plane."
  - Thomassen's "simple closed curve" is the image of `[0,1]` under a continuous map
    injective except `f(0) = f(1)`. That is an embedded circle. The theorem is stated
    for the **plane**, not `S^2`; section 2 below does the passage.
  - Remark on the paper's own scope (p. 117): the proof uses only that `K_{3,3}` is
    nonplanar (Lemma 2.5), and is combinatorial.
- **Cairns 1951** (Newman 1939 is also listed as an elementary proof by Wikipedia):
  **not found, not read.**
- **Moise, *Geometric Topology in Dimensions 2 and 3*, Springer 1977:** **not obtained,
  not read.** The Wikipedia article on the Schoenflies problem lists it for the
  polygonal case (pp. 26-29) and for approximating curves by polygons. That is a page
  list read from a web page, not from the book. **No chapter or theorem number of
  Moise's is claimed here**, and nothing rests on Moise.
- **Hatcher, Algebraic Topology, Thm 2B.3** (invariance of domain): numbered and read by
  [r3-k8-topology-invariance-of-domain-and-bookkeeping](r3-k8-topology-invariance-of-domain-and-bookkeeping.md);
  not re-read here.
- Klazar, arXiv 2604.04296 (a detailed exposition of Thomassen's proof of the
  *weak* Jordan theorem only): text extracted and checked. It does **not** contain the
  Schoenflies theorem. Not used.
- Wikipedia "Schoenflies problem": read as a web page for the list of references. Not a
  source for any proof.
- Epstein 1966: not read, not needed (see r2-g3-annulus-embedding-extends).
- No float run is used.

### Joins by reading

- **JR1.** Thomassen Theorems 2.12 and 3.1, statements read, proofs quoted (3.1) or read
  without line checks (2.12). The numbers are those of the printed paper (Monthly
  pagination 122 and 123).
- **JR2.** Hatcher Thm 2B.3 (invariance of domain), via the other leaf.
- **JR3.** Point-set topology: pasting lemma for finitely many closed sets, a continuous
  bijection from a compact space to a Hausdorff space is a homeomorphism, a homeomorphism
  of `R^2` extends to the one-point compactification. Standard, not read.
- **JR4.** The winding number facts J4 of the r2 leaf (that `0` and `inf` are on
  different sides of `C_a`). Not part of this leaf; taken from there.

## 1. Setting

`A = R x S^1 = S \ {0, inf}` with `z = exp(j + 2 pi i lambda)`, `S = C u {inf}` the
Riemann sphere. `F : B = [a,b] x S^1 -> A` is continuous and injective of degree 1
on the edges. `C_a = F({a} x S^1)`, `C_b = F({b} x S^1)`. As in r2 steps 1 to 4:
`S \ C_a = D_a u E_a` with `0` in `D_a`, `inf` in `E_a`, `F(int B) = R = S \ (cl D_a u cl D_b)`.
This leaf takes steps 1 to 4 of r2 as given and checks steps 5 to 7.
Convention (as in r2 step 1): `D_a` is the component of `S \ C_a` holding `0`, and `D_b`
is the component of `S \ C_b` holding `inf` (not `0`); `U_a^- = D_a \ {0}`,
`U_b^+ = D_b \ {inf}`. Steps 1 to 4 of r2 are re-read here only for what steps 5 to 7
use: `cl D_a` and `cl D_b` are disjoint, `0` is not in `cl D_b`, `inf` is not in `cl D_a`,
`F(B) cap cl D_a = C_a`, `F(B) cap cl D_b = C_b`.

## 2. Schoenflies on `S^2`, from Thomassen's plane statement

**Claim S.** If `J` is an embedded circle in `S` then there is a homeomorphism `Psi`
of `S` with `Psi(J)` the unit circle `T`. For each component `D` of `S \ J` one
can choose `Psi` with `Psi(D)` the open unit disc `Delta`. Then `cl D = D u J` is a closed
disc: it is mapped onto `cl Delta`.

Proof. Pick `p` in `S \ J`. Let `sigma : S \ {p} -> R^2` be a stereographic projection
(a homeomorphism). `sigma(J)` is a simple closed curve in the plane. Pick a homeomorphism
`f : sigma(J) -> T` (both are circles; this is the definition of an embedded circle).
Thomassen Thm 3.1 (JR1) gives a homeomorphism `h` of `R^2` extending `f`. A
homeomorphism of `R^2` is proper (preimages of compact sets are compact, because `h` and
`h^{-1}` are continuous and a compact set is closed and bounded), so `h` extends to
a homeomorphism `h^` of `S` with `h^(inf) = inf` (JR3). Put `Psi_0 = h^ o sigma^`, where
`sigma^` sends `p` to `inf`. Then `Psi_0(J) = T`.

The complement `S \ T` has two components: `Delta` and `{|w| > 1} u {inf}`. A homeomorphism
of `S` carries the components of `S \ J` onto those of `S \ T`. So `Psi_0(D)` is one of
them. If it is the exterior, compose with `w -> 1/w` (a homeomorphism of `S` that fixes `T`
as a set and swaps the two sides). That gives `Psi(D) = Delta`. Closure: `Psi` is a
homeomorphism, so `Psi(cl D) = cl Psi(D) = cl Delta`. QED

Remark (the frontier of `D`). Jordan's theorem (Thm 2.12) says each region has `J` as
boundary. Thomassen states it for the plane. On `S`, with `p` as above, the same follows
by `sigma` and by the fact that `sigma` is a homeomorphism: the two components of `S \ J`
are the preimages of the two regions of `R^2 \ sigma(J)`, plus `p` in the unbounded one
(adding a point of the complement of `J` to a component that already contains the
neighbours of it keeps connectedness, and the frontier in `S` is still `J`). The program
lists the Jordan statement as `jordan_curve_in_the_plane` (a sorry that stands for the
quoted Thm 2.12). **Hand join.**

This answers the first request: a source that can be read, with numbered statements, and
the passage to `S^2` is shown.

## 3. The collar at the low end (r2 step 5), checked

Let `D = D_a`, the component of `S \ C_a` that holds `0`.

**3.1 Normalising `Psi(0)`.** Take `Psi` from Claim S for `J = C_a`, `D = D_a`. Then
`q = Psi(0)` is in `Delta` (because `0` is in `D_a`, not on `C_a`). r2 moved `q` to `0` by a
radial rescaling of segments from `q`. That works but its continuity at `q` needs a
sentence. Here is a cleaner way.

For `|q| < 1` let `phi_q(w) = (w - q) / (1 - conj(q) w)`. It is a homeomorphism of `S`
(its inverse is `phi_{-q}` up to the same form; it is a Moebius map with pole
`1 / conj(q)` outside `cl Delta`). It sends `q` to `0`. It maps `T` onto `T`: for `|w| = 1`

    |w - q|^2 - |1 - conj(q) w|^2 = (|w|^2 - 1)(1 - |q|^2) = 0.

(The identity is checked in the program, `the_disc_automorphism_keeps_the_unit_circle`,
in real coordinates `w = x + i y`, `q = a + i b`; the program also checks that the
denominator `1 - |q|^2` is positive, `the_disc_automorphism_sends_q_to_zero`.) A
homeomorphism of `S` preserving `T` as a set and sending `q` in `Delta` to `0` in `Delta`
maps `Delta` onto `Delta`, since it permutes the two components of `S \ T` and `0` is in
`Delta`. Replace `Psi` by `phi_q o Psi`. Now `Psi(0) = 0`, `Psi(D_a) = Delta`,
`Psi(C_a) = T`.

**3.2 The edge map.** `g = Psi o F(a, .) : {j = a} -> T` is a continuous bijection:
`F(a, .)` is a bijection onto `C_a` and `Psi` maps `C_a` onto `T`. The circle is compact and
`T` is Hausdorff, so `g` is a homeomorphism (JR3).

**3.3 The chart.** `E(j, lambda) = e^{j-a} g(lambda)` on `(-inf, a] x S^1`. For `j <= a`
the radius `e^{j-a}` is in `(0, 1]`. The map `E` is a bijection onto `cl Delta \ {0}`
with inverse `w -> (a + ln|w|, g^{-1}(w / |w|))`, continuous on `cl Delta \ {0}` because
`ln`, `|.|`, `w / |w|` and `g^{-1}` are. So `E` is a homeomorphism onto `cl Delta \ {0}`.
(Program: the order step, `the_collar_chart_is_inverted_by_log_and_argument`. That a
bijection of the form is inverted by `ln` and the argument is calculus, not a program
fact.)

**3.4 The collar.** `H_a = Psi^{-1} o E`. `Psi^{-1}` is a homeomorphism of
`cl Delta \ {0}` onto `cl D_a \ {0}`. Here `cl D_a = D_a u C_a` by the frontier statement
(Thm 2.12), and `0` is in `D_a`, so `cl D_a \ {0} = (D_a \ {0}) u C_a = U_a^- u C_a`.
So `H_a` is a homeomorphism of `{j <= a}` onto `U_a^- u C_a`.
On `j = a`: `E(a, lambda) = g(lambda)`, so `H_a(a, lambda) = Psi^{-1}(Psi(F(a, lambda))) = F(a, lambda)`
(program: `the_collar_agrees_with_f_on_the_edge`). So the collar agrees with `F` on the edge.
**Step 5 of r2 is correct.**

Extra, used by the end claim: as `j -> -inf` the radius tends to `0`, so `H_a(j, lambda)`
tends to `Psi^{-1}(0) = 0` uniformly in `lambda`: the collar runs into the low end.

## 4. The collar at the high end (r2 step 6)

The map `iota(z) = 1/z` is a homeomorphism of `S` that swaps `0` and `inf`, and it
conjugates `A` to itself with `j -> -j`, `lambda -> -lambda` (since `1/exp(j + 2 pi i lambda) = exp(-j - 2 pi i lambda)`).
So `iota o F o (j,lambda) -> (-j, -lambda)` is again an injective continuous map of the band
`[-b, -a] x S^1` into `A`, with its edge `{-b}` playing the role of `a`, and the edge loop
still has degree `1` (two sign flips). The edge curve is the same `C_b` mapped by
`iota`. The disc of the new `C_b`-edge that holds `0` is `iota(D_b)`. Applying section 3 gives
`H_b` on `{j >= b}`: a homeomorphism onto `U_b^+ u C_b`, equal to `F` on `{j = b}`.
(Program: `the_inversion_swaps_the_collar_sides` of the r2 program.) **Step 6 is correct.**
The hypothesis "degree `+1`" is not needed: degree `-1` composes with one more flip.
(r2 already says so.)

## 5. Gluing (r2 step 7), checked

Let `F~ = H_a` on `{j <= a}`, `F` on `B`, `H_b` on `{j >= b}`.

- **Continuity.** The three domains are closed in `A` and cover it; they agree on the two
  overlap circles `{j = a}` and `{j = b}`. Pasting lemma (JR3). Continuous.
- **Bijection.** The three image pieces are `U_a^- u C_a`, `F(B) = R u C_a u C_b`, and
  `U_b^+ u C_b`. By r2 steps 2 and 4,
  `A = U_a^- u C_a u R u C_b u U_b^+` (disjoint). The pieces overlap exactly in `C_a` and in `C_b`,
  where all maps agree and are injective on the circle. Each piece map is injective. So
  `F~` is a bijection of `A`.
- **Inverse continuous.** The three image pieces are closed in `A`: `U_a^- u C_a = cl D_a \ {0}`
  is closed in `S \ {0, inf}` (as `cl D_a` is closed in `S`); `U_b^+ u C_b` likewise;
  `F(B)` is compact. `F^{-1} : F(B) -> B` is continuous (compact to Hausdorff). `H_a^{-1}`,
  `H_b^{-1}` continuous by section 3. They agree on overlaps, so by the pasting
  lemma `F~^{-1}` is continuous.

So `F~` is a homeomorphism of `A`. **Where invariance of domain enters:** only in r2 step 4,
to show `F(int B)` is open (hence equals the connected set `R`). It is not needed in step 7.
That is exactly as the task states, and it is also the only place where one needs the
domain to be a surface: `int B = (a,b) x S^1` is an open surface and `F` maps it
into `S`, so use Hatcher 2B.3 in a chart around each image point (JR2). Note: if `F` is
known to be a `C^1` embedding with invertible derivative, the inverse function theorem
gives openness and invariance of domain is not used (audit leaf, row 7). **Hand join** (the
chart argument).

## 6. What is and is not obtained

Shown here, from the quoted statements JR1 to JR3:

1. Claim S: Schoenflies on `S^2` from Thomassen's plane theorem, with a choice of side.
2. Steps 5 to 7 of r2-g3-annulus-embedding-extends, in full detail, with one repair
   (`phi_q` instead of the radial move) and the observation that the frontier of
   `D_a` being `C_a` is Jordan, which Thomassen's Thm 2.12 states.

Not shown here:

- The proof of Thomassen's Theorem 3.1. Quoted, statement read.
- Invariance of domain and steps 1 to 4 of r2 (taken from there).
- Cairns 1951 and Moise ch. 10: no theorem numbers are recorded because the books were
  not read. If a reader wants Moise, they must look up the numbering; none is claimed.

**Does the leaf matter on the path of G3?** Per
[r3-k8-topology-audit-global-extension](r3-k8-topology-audit-global-extension.md)
(row 7 and section 4), Schoenflies is used nowhere on the G3 barrier path. This leaf
supplies the global extension only. If a global homeomorphism is wanted later, for example
with end preservation in h43 (i), the construction above is checked, modulo the quoted
theorems. The end preservation of r2 step 7 (compactness argument for large `j`) is not
re-checked here, and is taken from r2.

## 7. Checks

`uv run chemlean three_bodies/leaves/r3-k8-topology-schoenflies-source-and-collar.chem.py`
ends "not finished (9 theorems; resting 5 on sorry, 3 on assumptions)". `--sorries` lists:
Thomassen 3.1, Thomassen 2.12, the passage from the plane to the sphere, the
pasting and compact-to-Hausdorff step, and invariance of domain. Four theorems are
checked arithmetic: the disc automorphism identity (a real polynomial identity in
`x, y, a, b`), the positivity of its denominator, the order step of the collar, and the
agreement at `j = a`. The last two are near-tautologies; they add little to the
hand argument above. The topology rests on the five sorries.

The ruff and pytest checks were not run, as instructed. No other file was edited.
