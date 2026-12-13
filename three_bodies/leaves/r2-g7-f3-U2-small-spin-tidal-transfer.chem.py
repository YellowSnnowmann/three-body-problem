from chemlean import *

# Lemma r2-g7-f3-U2-small-spin-tidal-transfer.  See the .md of the same name.
#
# Joins by reading, not checked here (all hand, listed in the .md as J1..J8):
#  J1. r'' = -mu r/R^3 + F, with F = mk (g(s - (mi/M) r) - g(s + (mj/M) r)), g(y) = y/|y|^3.
#  J2. |Dg(y)| = 2/|y|^3 (eigenvalues 1/|y|^3, 1/|y|^3, -2/|y|^3), so |F| <= 2 mk R/(Lam-R)^3.
#  J3. d(r x r')/dt = r x F and dE/dt = r'.F, hence |c|' <= R|F| and |E'| <= |r'||F|.
#  J4. R'' = c^2/R^3 - mu/R^2 + (r/R).F.
#  J5. E < 0 gives R <= mu/|E| and |r'|^2 <= 2 mu / R.
#  J6. Jacobi split of the kinetic energy in the centre-of-mass frame.
#  J7. The continuation (bootstrap) argument and the integrals of R'' <= -eta.
#  J8. Collinear invariance: c stays 0 and F stays on the line.
# The program checks the algebra of the constants only.

mu = unknown("mu", "m^3 s^-2", above=0)
d = unknown("d", "m", above=0)
eps = unknown("eps", "", above=0)
R = unknown("R", "m", above=0)
rmax = unknown("rmax", "m", above=0)
c2 = unknown("c2", "m^4 s^-2", above=0)
eta0 = mu * d * eps / (2 * rmax**3)


@theorem
def radial_restoring_floor():
    """c2 <= mu d (1 - eps/2), d <= R <= rmax: (mu R - c2) / R^3 >= eta0."""
    with given(c2 <= mu * d * (1 - eps / 2), R >= d, R <= rmax, eps <= 1):
        a = mu * R - c2 >= mu * d * eps / 2  # mu R >= mu d, then subtract
        b = (mu * d * eps / 2) * (rmax**3 - R**3) >= 0  # R <= rmax
        return show(mu * R - c2 >= eta0 * R**3, using=[a, b])


# Tidal constant: phi = 128 mk rmax / L^3 is at most eta0 / 2 iff L^3 >= 512 mk rmax^4 / (mu d eps).
mk = unknown("mk", "m^3 s^-2", above=0)
L = unknown("L", "m", above=0)
phi = 128 * mk * rmax / L**3


@theorem
def tidal_constant_below_half_restoring():
    with given(L**3 >= 512 * mk * rmax**4 / (mu * d * eps)):
        return show(phi <= eta0 / 2)


# Tidal bound with the separation: Lam - R >= L/4 gives 2 mk R/(Lam-R)^3 <= 128 mk rmax / L^3.
Lam = unknown("Lam", "m", above=0)


@theorem
def separation_gives_tidal_constant():
    with given(Lam >= L / 2, L >= 4 * rmax, R <= rmax):
        sep = Lam - R >= L / 4  # L/2 - rmax >= L/2 - L/4
        cube = 64 * (Lam - R) ** 3 >= L**3  # from sep, cubes of positives
        return show(2 * mk * R * L**3 <= 128 * mk * rmax * (Lam - R) ** 3, using=[sep, cube])


# Spin margin: with u = c0/w <= sqrt(1-eps) (u^2 <= 1 - eps, u > 0) and delta <= eps/5,
# (u + delta)^2 <= 1 - eps/2.  (eps/4 also works, by sqrt(1-eps/2) - sqrt(1-eps) >= eps/4, but the
# crude proof below needs eps/5.  The crude bound with eps/4 misses by eps^2/16, and that is only slack.)
u = unknown("u", "", above=0)
delta = unknown("delta", "", above=0)


@theorem
def spin_stays_below_threshold():
    with given(u**2 <= 1 - eps, delta <= eps / 5, eps <= 1, u <= 1):
        a = 2 * u * delta <= 2 * eps / 5  # u <= 1
        b = delta**2 <= eps**2 / 25  # delta <= eps/5, both positive
        c = eps**2 / 25 <= eps / 10  # eps <= 1 <= 5/2
        return show((u + delta) ** 2 <= 1 - eps / 2, using=[a, b, c])


# Time to pass d: R' <= V0 - eta t, R(t1) <= rmax, then R(t) <= rmax - eta (t-t0)^2 / 2.
eta = unknown("eta", "m s^-2", above=0)
sgap = unknown("sgap", "s", above=0)


@theorem
def time_to_pass_d():
    with given(sgap**2 == 2 * rmax / eta):
        return show(rmax - eta * sgap**2 / 2 == 0)


# Collinear: R'' <= -mu/R^2 + phi <= -eta on (0, rmax] as soon as phi <= mu/(2 rmax^2).
@theorem
def collinear_restoring_floor():
    with given(R <= rmax, phi <= eta0 / 2, eps <= 1, d <= rmax):
        a = mu / R**2 >= mu / rmax**2
        b = eta0 <= mu / (2 * rmax**2)  # d eps / rmax <= 1
        return show(mu / R**2 - phi >= eta0 / 2, using=[a, b])


# Exact worked example.  mi = mj = mk = 1, G = 1, mu = 2, h0 = 4 (a0 = 1/4), rmax = 2 mu/h0 = 1,
# d = 1/10, eps = 1/2, E_tot = 0, mu_r = 1/2, mu_k = 2/3.  Rational upper bounds for the roots.
@theorem
def worked_example_bounds():
    muv, dv, ev, rm, mkv, h0 = exact("2"), exact("1/10"), exact("1/2"), exact("1"), exact("1"), exact("4")
    eta_v = muv * dv * ev / (4 * rm**3)  # eta = eta0/2
    V0 = exact("7")  # sqrt(2 mu / d) = sqrt(40) <= 7
    S = exact("9")  # sqrt(2 rmax / eta) = sqrt(80) <= 9
    tau = V0 / eta_v + S
    Lv = exact("2400")
    phi_v = 128 * mkv * rm / Lv**3
    Vk = exact("4")  # Vk^2 = 3 (3/2 * 1/2 * 4 + 4*2/L) = 9.01.. <= 16
    ok_a = Lv >= 4 * rm
    ok_b = Lv**3 >= 512 * mkv * rm**4 / (muv * dv * ev)
    ok_c = (rm * phi_v * tau) ** 2 < ev**2 * muv * dv / 25  # spin change below eps sqrt(mu d)/5
    ok_d = V0 * phi_v * tau < h0 / 2  # energy change below h0/2 (uses sqrt(2mu/d) <= V0)
    ok_e = Vk * tau < Lv / 2  # leaver stays beyond L/2
    ok_vk = 3 * (exact("3") + 8 / Lv) <= Vk**2
    ok_c0 = exact("1/10") <= muv * dv * (1 - ev)  # c0^2 = 1/10 allowed
    return tau == exact("289") and ok_a and ok_b and ok_c and ok_d and ok_e and ok_vk and ok_c0


@theorem
def worked_example_L_just_below_fails_e():
    """With L = 1100 the leaver condition (e) fails for the same constants, so L1 is not sharp but is binding."""
    tau = exact("289")
    return not (exact("4") * tau < exact("1100") / 2)


# Unshown steps, named.
@theorem
def unshown_steps():
    sorry("bootstrap: continuation argument closing the three window hypotheses (J7)")
    sorry("Jacobi kinetic energy split and the Hessian norm of y/|y|^3 (J2, J6), textbook")
    sorry("total angular momentum small does not give pair spin c small: the leaver's own spin must be bounded (open, U2c)")
    return True


@main
def show_it():
    print("U2 constants checked; example L1 about 2400 for rmax = 1")
