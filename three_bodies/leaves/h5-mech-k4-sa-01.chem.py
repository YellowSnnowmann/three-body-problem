"""Leaf h5-mech-k4-sa-01: near-identity first-order cancellation (the mechanical core of S-avg).

The near-identity change y = x - eps*F of the first-order averaging lemma of
[h4-k4-cnew-row12-hamiltonian-derivation.md](h4-k4-cnew-row12-hamiltonian-derivation.md) section 7.
For the slow/fast system

    x' = eps * f,      phi' = omega + eps * g,      F_phi = dF/dphi = (f - A f) / omega,

the O(eps) coefficient of dy/dt is

    f - (f - A f) = A f,     equivalently      eps*f - eps*(f - A f) = eps*(A f).

This file proves that exact coefficient identity, and the exact split of dy/dt into that
first-order part plus an O(eps^2) remainder. It is plain algebra in the symbols; no float is used.

What is proved here (every `@theorem` below):
  * the omega cancellation   F_phi * omega = f - A f      (uses omega > 0 to divide);
  * the coefficient identity eps*f - eps*(f - A f) = eps*(A f), for every eps, f, A f;
  * the same after substituting F_phi * omega, so the coefficient is read off the actual rate;
  * the split   dy/dt = (eps*f - eps*(F_phi*omega)) + eps^2 * (-(F_x*f) - F_phi*g);
  * the exact remainder form  dy/dt = eps*(A f) - eps^2 * (F_x*f + F_phi*g);
  * the remainder vanishes at eps = 0, so there is no constant term in eps;
  * a model check that chemlean's own `change` reproduces the chain rule for a polynomial F.

Joins by reading or by hand (no program below checks them):
  J1. Regularity and the chain rule. `f` and `g` are smooth, `omega > 0`, and `F` is the definite
      integral (1/omega) int_0^phi (f - A f) dphi', so F is C^1 in (x, phi) and along the flow
      dF/dt = F_x * x' + F_phi * phi'. This is the ordinary chain rule for a C^1 function; it is
      not a polynomial identity, so chemlean cannot state it. The program checks the algebra that
      this chain rule feeds.
  J2. `A f` is the phi-average of f, so it does not depend on phi; and int_0^{2 pi}(f - A f) = 0,
      so F is 2 pi-periodic. Neither is used in this cancellation; both belong to the averaging
      step (SA-03/SA-04) and stay there.
  J3. The coefficient of eps^0 in dy/dt is zero and the coefficient of eps^1 is the one shown.
      This is the expansion in powers of eps of the exact expression of J1; the program checks the
      grouping, not the asymptotic reading.

Strict closure: NOT claimed. J1 is a read join (the chain rule for a general C^1 F is not a
polynomial identity, so chemlean cannot state it), and J3 is a read reading of the exact grouping
as "the coefficient of eps". The exact algebra that J1 feeds is machine-checked with no sorry and
no reduction, but under the strict rule a hand join that is only read keeps the obligation from
being strictly closed. This leaf is therefore proved up to read join J1, not strictly closed.

Sources: [h4-k4-cnew-row12-hamiltonian-derivation.md](h4-k4-cnew-row12-hamiltonian-derivation.md)
section 7 (read in full in this worktree; the `S-avg` hand proof there is the parent of this
lemma). The chain rule and the definition of the average are textbook; no paper was consulted.
"""

from chemlean import *

# The symbols of the slow/fast system and of the generating function F.
eps = unknown("eps")
f = unknown("f")
Af = unknown("Af")
g = unknown("g")
omega = unknown("omega", above=0)
Fphi = unknown("Fphi")
Fx = unknown("Fx")
xvar = unknown("x")
phivar = unknown("phi")


@theorem
def the_omega_factor_cancels():
    """F_phi = (f - A f)/omega and omega > 0 give F_phi * omega = f - A f."""
    with given(Fphi == (f - Af) / omega):
        return show(Fphi * omega == f - Af)


@theorem
def the_first_order_cancellation_is_A_f():
    """eps*f - eps*(f - A f) = eps*(A f), for every eps, f and A f."""
    return show(eps * f - eps * (f - Af) == eps * Af)


@theorem
def the_first_order_coefficient_is_A_f():
    """After F_phi * omega = f - A f, the coefficient eps*f - eps*(F_phi*omega) is eps*(A f)."""
    with given(Fphi == (f - Af) / omega):
        return show(eps * f - eps * (Fphi * omega) == eps * Af)


@theorem
def the_equivalently_rearranged_identity():
    """The same identity, written as eps*f - eps*(A f) = eps*(f - A f)."""
    return show(eps * f - eps * Af == eps * (f - Af))


@theorem
def the_rate_splits_into_a_first_order_and_a_second_order_part():
    """dy/dt = (eps*f - eps*(F_phi*omega)) + eps^2 * (-(F_x*f) - F_phi*g).

    Here dy/dt is the chain-rule expression eps*f - eps*(F_x*(eps*f) + F_phi*(omega + eps*g))
    of join J1. The first bracket is the whole O(eps) part; nothing else has a factor eps.
    """
    dydt = eps * f - eps * (Fx * (eps * f) + Fphi * (omega + eps * g))
    with given(Fphi == (f - Af) / omega):
        return show(dydt == (eps * f - eps * (Fphi * omega)) + eps**2 * (-(Fx * f) - Fphi * g))


@theorem
def the_rate_is_eps_A_f_plus_an_eps_squared_remainder():
    """dy/dt = eps*(A f) - eps^2*(F_x*f + F_phi*g), exactly, so its O(eps) coefficient is A f."""
    dydt = eps * f - eps * (Fx * (eps * f) + Fphi * (omega + eps * g))
    with given(Fphi == (f - Af) / omega):
        return show(dydt == eps * Af - eps**2 * (Fx * f + Fphi * g))


@theorem
def the_remainder_vanishes_at_eps_zero():
    """At eps = 0 the whole dy/dt is 0: there is no constant term beside the eps*(A f) one."""
    dydt = eps * f - eps * (Fx * (eps * f) + Fphi * (omega + eps * g))
    with given(Fphi == (f - Af) / omega, eps == 0):
        return show(dydt == 0)


@theorem
def the_chain_rule_for_a_linear_model_of_F():
    """chemlean's `change` gives the chain rule F_x*x' + F_phi*phi' for a polynomial model of F.

    This is only a model: F in the lemma is an arbitrary C^1 function, whose chain rule is join J1.
    The check shows the machinery that J1 feeds computes the same expression the algebra uses.
    """
    model = Fx * xvar + Fphi * phivar
    rate = change(model, [(xvar, eps * f), (phivar, omega + eps * g)])
    return show(rate == Fx * (eps * f) + Fphi * (omega + eps * g))


# Prints:
#
#     h5-mech-k4-sa-01: first-order cancellation dy/dt = eps*(A f) + O(eps^2) checked exactly
#
@main
def run():
    print("h5-mech-k4-sa-01: first-order cancellation dy/dt = eps*(A f) + O(eps^2) checked exactly")
