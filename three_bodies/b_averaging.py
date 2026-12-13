"""Rational error budgets for the iteration of note 52.

I read the finite order construction in note 19. The analytic domains,
norm estimates and the join to actual Hamiltonians are by hand. Supply
bounds already proved for the problem under study. The code does not
estimate analytic norms from orbit samples. No external source is used.
"""

from dataclasses import dataclass
from fractions import Fraction as F


@dataclass(frozen=True)
class Budget:
    """The first step takes half the width, the remaining steps share the rest."""

    extra_steps: int
    contraction_cost: F
    initial: F
    mean_error: F
    displacement: F

    def defect(self, bits):
        """Bound the final remainder, using at most bits halvings in the output."""
        if type(bits) is not int or bits < 0:
            raise ValueError("nonnegative integer required")
        return 2 * self.contraction_cost * self.initial / (1 << min(bits, self.extra_steps))


def budget(*, slow, perturbation, averaging, flow):
    """Allocate a unit domain loss from the four upper bounds of note 52."""
    args = slow, perturbation, averaging, flow
    if not all(type(x) in (F, int) for x in args):
        raise TypeError("expected integer or Fraction bounds")
    b, d, m, k = map(F, args)
    if b < 0 or d <= 0 or m < 1 or k < 1:
        raise ValueError("invalid norm or operator bound")
    cost = k * m * (b + (2 + 3 * m) * d)
    if cost > F(1, 8):
        raise ValueError("insufficient domain width")
    steps = 1 // (4 * cost)
    return Budget(steps, cost, d, 4 * m * cost * d, 2 * m * d)
