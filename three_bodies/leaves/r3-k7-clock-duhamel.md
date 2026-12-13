# r3-k7-clock-duhamel: Duhamel's formula, without Leibniz

**Status: proved-conditional.** The proof is complete by hand. The program checks every algebra
step and leaves one named sorry, the angle-difference formulas, which are classical.

## Joins made by reading, and sources

* **Calculus facts used, by hand, no program:** the fundamental theorem of calculus (FTC), the
  product rule, and "a C^1 function with zero derivative on an interval is constant" (mean
  value theorem). chemlean has no derivative of a function, so the program writes each
  derivative out as a symbol and checks only the algebra between them.
* **Sorry `sine_of_a_difference_splits`:** sin(t-z) = sin t cos z - cos t sin z. Classical.
  Not proved in the prover.
* **Source:** Hartman, Ordinary Differential Equations, ch. IV (variation of constants).
  **Not read.** Nothing rests on it. The hand proof in `r2-g6a-clock-lemma.md` section 4 was
  read; this leaf replaces its Leibniz step.

## 1. Statement

Let tau1 > 0, f continuous on [0, tau1], delta in C^2([0, tau1]) with delta'' + delta = f,
delta(0) = delta'(0) = 0. Then for every tau in [0, tau1],

    delta(tau) = int_0^tau f(z) sin(tau - z) dz.

The statement is true as written. Nothing needs correcting. Continuity of f is all that is
used. (C^2 of delta is automatic: delta'' = f - delta is continuous.)

## 2. The Leibniz step is not needed

The task text allowed Leibniz as a named hand join. It is avoidable. Split the kernel with the
angle-difference formula and write, for tau in [0, tau1],

    A(tau) = int_0^tau f(z) cos z dz,    B(tau) = int_0^tau f(z) sin z dz,
    g(tau) = sin(tau) A(tau) - cos(tau) B(tau).

Then g(tau) = int_0^tau f(z) (sin tau cos z - cos tau sin z) dz = int_0^tau f(z) sin(tau - z) dz.

f cos and f sin are continuous, so by FTC A, B are C^1 with A' = f cos, B' = f sin. Write
s = sin tau, c = cos tau. Only the product rule is used below.

**g is C^2.**

    g' = c A + s f c + s B - c f s = c A + s B,                  (f terms cancel)
    g'' = -s A + c f c + c B + s f s = f (c^2 + s^2) - (s A - c B) = f - g.

Program: `first_derivative_of_g`, `second_derivative_of_g` (the second uses c^2 + s^2 = 1).
g' = cA + sB is C^1 because A, B are C^1, and g'' = f - g is continuous, so g is C^2.

**Initial values.** A(0) = B(0) = 0 (empty integrals), so g(0) = 0 and g'(0) = c A + s B = 0.
Program: `initial_values_of_g_vanish`.

## 3. Uniqueness by an energy argument

Put w = delta - g, in C^2. Then w'' = (f - delta) - (f - g) = -w, so w'' + w = 0
(program `the_difference_of_equations_is_homogeneous`), and w(0) = w'(0) = 0.

Let E = (w')^2 + w^2. Then E' = 2 w' w'' + 2 w w' = 2 w' (-w) + 2 w w' = 0
(program `energy_of_the_difference_is_constant`; the symbols are v = w', w'' = -w).
E is C^1 on an interval with E' = 0, so E is constant (mean value theorem, by hand), and
E(0) = 0. So (w')^2 + w^2 = 0 everywhere, which for reals forces w = 0 (and w' = 0)
(program `zero_energy_means_zero`). Hence delta = g on [0, tau1]. QED.

## 4. What is checked, what is by hand

* **Checked by program, quantified over reals:** both derivatives of g (the f terms cancel,
  and c^2 + s^2 = 1 is needed only for g''); the initial values; homogeneity of w; E' = 0;
  E = 0 implies w = 0.
* **By hand:** FTC; product rule; mean value theorem (E' = 0 implies E constant); the
  identification of the symbols s, c, A, B with the functions sin, cos and the integrals;
  that "derivative of a symbol" in the program matches the real derivative.
* **Sorry:** `sine_of_a_difference_splits`. Run `uv run chemlean --sorries` on the program
  to list it. It is a classical identity, so it is a hand join and not an open claim.

## 5. How it closes `sorry_duhamel`

`r2-g6a-clock-lemma.chem.py` `sorry_duhamel` stands for exactly the statement in section 1,
with f the forcing there (continuous on the window) and tau1 the window length. This leaf
proves it by hand and checks the algebra, up to the hand joins above. It does not change
that file; the owner of that file can cite this leaf in place of "Leibniz".

## 6. Remarks

* The hypothesis delta in C^2 can be weakened to delta in C^1 with delta' absolutely
  continuous, but the clock lemma does not need it. Not pursued.
* Float runs: none. Everything is exact algebra or hand calculus.
