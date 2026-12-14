# Independent review: h7-effective-tree-descent

Verdict: **sound as a conditional reduction `NS => FT`, but not a proof of H7 and not an instance
for the H7 family.** `strict_closed = false`.

I read the leaf, all of `h7-effective-threshold-or-impossibility.md` (the parent) and its chemlean
file, and notes 125, 126, 129, 186 in full. I checked the pieces the task named: termination,
exhaustiveness, degree/component propagation, the `d=0` and `d=1` base cases, the claim that the
reduction is total, hidden infinite sequences, and unlisted premises. I did not edit the proof and
ran nothing that changes the programs.

The central implication is correct. Given the node-search hypothesis NS (W1–W3 and a halting
certificate at every irreducible node), the finite tree is finite, computable, and exhaustive. I
could not refute termination, exhaustiveness, the degree bound (Z), `d=0`, `d=1`, or find a hidden
sequence. But the leaf is a hand proof with no chemlean file, the one premise it needs most (NS)
is open, and one hypothesis it states (W1 boundedness) is **not** met by the family it claims to
serve. Those are why it does not close H7.

## What survives an adversarial check

1. **Termination.** Children of `A` are the finitely many `Q`-irreducible components of
   `A int V(P_A)`. `P_A` nonzero mod `I(A)` makes `A int V(P_A)` a proper closed subset, so every
   child has dimension at most `dim(A)-1` (Krull, a nonzero nonunit in the domain `Q[A]`). A
   nonzero constant `P_A` gives no children. Depth is at most `dim(W)+1`, width is finite per node,
   so the tree is finite without Konig. Correct as written.

2. **Degree/component propagation.** For irreducible `A` of `Q`-degree `delta` and `P_A` of degree
   `l` with `A` not contained in `V(P_A)`, `sum_B deg(B) <= delta*l` over `Q`-irreducible `B` holds
   by the geometric Bezout after scalar extension: `deg_Q` is preserved by `Q -> Qbar`, so
   `sum_B deg_Q(B)` is the geometric total. This inequality is **not load-bearing**: termination is
   by dimension, as the leaf itself says. Only the dimension drop is needed. So even if (Z) were
   shakier it would not dent FT.

3. **Exhaustiveness.** The induction `x bad through K(A), 0<s<s(A) => excluded` uses only
   `K(A) >= K(B)` and `s(A) <= s(B)`, which hold by the max/min definitions. A real point of
   `A int V(P_A)` contains a minimal prime of `I(A)+(P_A)` in its prime ideal, i.e. lies on some
   `Q`-irreducible child, and a real point of `W` lies on a root component. The covering is sound.

4. **`d=0`.** A `Q`-irreducible zero-dimensional component is a Galois orbit; `s` takes finitely
   many real algebraic values, none zero on `X`, and `s_A` below the least positive one excludes
   all points. Needs exact real-algebraic comparison, which is a stated algorithmic dependency.

5. **`d=1`.** `(N)` gives `dim Q[A]/(s,h) <= -1`, i.e. `(s,h)` is the unit ideal. From (E),
   `h = O(s)`, so `1 = sU + hV = O(s)` at a bad point with `s < s_A`; contradiction. The same
   mechanism handles a kernel vector that is a nonzero constant mod `I(A)` (`c in (s,h)`,
   `c = O(s)`). Correct, and it does not need Bezout.

6. **No hidden infinite sequence.** Every loop is over the naturals with halting deferred to an
   existence statement: `b`/`d_1`/`h` in step 1, `l` in step 3. The tree recursion is by strictly
   decreasing dimension. The leaf is right that no Zariski closure of a bad sequence or minimal
   variety is selected. The price is that the algorithm is total *only if* those existence
   statements hold — which is exactly NS.

## Findings (all open, none fatal to FT as stated)

1. **The reduction is not total; NS is the whole content and is unproved.** The leaf's step 1 needs
   `(b,d_1,h)` at every irreducible `A`, i.e. the note-125 sections 3–5 argument on an arbitrary
   node, including several minimal primes over `(s)`. The parent's chemlean sorry
   `descent_runs_on_every_irreducible_subvariety` asserts the *descent runs on every A*; this leaf
   proves only the covering induction, not the per-node existence of the descent data. So that
   sorry is **not discharged** by this leaf, and the program keeps its four sorries. The leaf says
   so; the review records it.

2. **W1 boundedness is not met by the H7 family, and the leaf's Section 6 reassurance is
   inconsistent with its own blocker 4.** W1 requires every coordinate bounded on `X` by a
   computable constant. But notes 126 §4 (`s^(-o(1))`), 129 §6 ("subpower size") and 186 §4 ("at
   most subpower growth") give only `O(s^(-epsilon))` for every `epsilon>0`, which is unbounded.
   The parent already flags this at its weak spot 3 ("the notes say 'at most subpower growth', and
   I use polynomial", lines 228–230). The leaf goes further and assumes *bounded*, then in Section
   6 #2 says the notes "asserted to avoid precisely this problem by boundedness of all lifted
   coordinates." That is true of the note-125 compact base family but false for the serial families
   H7 actually uses. Concretely, H7 adjoins `x_c^2/H_c`, and §4 of note 186 only proves
   `H_c > x^{2+epsilon}` for each fixed `epsilon`, so `x_c^2/H_c = O(x^{-epsilon})` is allowed to
   grow. In that regime the `d>=1` unit base case ("`s^(-1)` polynomial, hence `s` bounded below")
   is **false** — Section 6 #2 is exactly the counterexample. So FT as proved covers the bounded
   subfamily, not H7. Transporting it needs a subpower form W1'/W3' (`|P| >= kappa s^{C l + eps}`)
   and the `s^{-eps}` slack in (D), which note 126 §4 sketches but the leaf does not formalize.
   This is an extra join, not just the NS blocker, and it means "only NS remains" is overstated.

3. **W3 is strengthened from a sequence statement to an all-points statement without a listed
   join.** Note 125 (4) gives `P=0` or `|P| >= s^{C l}` "for all sufficiently late terms" of a
   sequence. W3 needs it at every `x in X` with `s < sigma_P`. This is plausible from the uniform
   input-height bound via Liouville (`h(P(x)) <= c log(1/s)`), but it is a strengthening the notes
   do not state in that form and the leaf folds into W3 rather than listing. It rests on the
   uniform height bound over the whole family (parent join 4), which is itself quoted.

4. **The constant `O_P` in (D) must be uniform over `X int A`.** Step 2 asserts it is "computed from
   the input family bounds, the certificate, and the linear coefficients of `P`." This needs every
   fixed polynomial `h_i = d_1 J_(b+i)` bounded on `X` (W1 gives it for the bounded subfamily) and
   the repeated-division error accumulation shown to be finite and computable. It is not derived.
   It is a computation, not a gap, but it is unshown.

5. **Computable `s_0 = min_A s_A` needs exact comparison.** The `s_A` are built from
   `kappa_P, M_P, (kappa_P/M_P)^(1/(k-Cl)), sigma_P`; the leaf should state they are taken
   *rational* (or exact algebraic), otherwise the minimum over computable reals and `S_0 = s_0^{-2}`
   are not decidable. Minor, and easily repaired.

6. **Two small unlisted premises.** (i) `X` is assumed to lie in `W(R)`, so the component cover is a
   cover of `X`; this is implicit but not stated in W1. (ii) A component with `s` identically zero
   is vacuous (`0<s` on `X`), but the base case only says "zero `c` is excluded by W1" without
   making the node an explicit leaf. Neither changes the conclusion.

## Exact remaining joins and blockers

- **B1. No-arc to local unit, at every node.** Notes 126/186 (physical) and 181/186 (clock)
  reciprocal nonvanishing; hand proposals, not validated here.
- **B2. Local-to-global certificate at an arbitrary irreducible `A`**, note 125 §§3–5, including
  several minimal primes over `(s)` and a common `b`. This is the mathematical totality of NS and
  is **open**; it is the true bottleneck.
- **B3. Hilbert/Bezout facts**: the sharp step-2 count for `d>=2`, the component dimension drop,
  and (Z) over `Q`. Standard, not proved here or by chemlean.
- **B4. Uniform real-family estimates (this is where W1 fails for H7):** boundedness of all
  adjoined reciprocals, or the subpower substitute; uniform number-field degree; computable height
  constants; explicit `E_k` in (B). The H7 serial families only give subpower growth, so W1 must be
  replaced by a subpower W1'/W3' and the (D) slack re-derived (finding 2).
- **B5. Series variants**: each series/fractional-root variant needs its own `W,F`, its own
  subpower check, and its own NS verification.
- **Program status**: no chemlean file for this leaf; the parent's
  `descent_runs_on_every_irreducible_subvariety`, `no_algebraic_arc_...`,
  `bezout_lowers_dimension_...`, and `dynamical_constants_are_explicit` remain `sorry`. `--sorries`
  on the parent still lists four.

## Bottom line

The finite-tree implication is correct as a conditional hand argument, and the review found no
counterexample to termination, exhaustiveness, `d=0`, `d=1`, or degree propagation. It is not an
H7 result: NS (B1–B3) is open, no program checks the tree, and W1's boundedness does not hold for
the subpower families the H7 statement is about (B4). `strict_closed = false`.
