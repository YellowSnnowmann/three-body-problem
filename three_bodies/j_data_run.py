"""Float runs of three bodies, and what the state looks like at each turn of the far body.

Everything here is a **guess**: floats, no bounds. It follows a start with a high-order
extrapolation stepper (Bulirsch and Stoer), finds the turns of the far body and the turns of the
near pair, and writes about 100 numbers for each turn. `j_data_map.py` searches those numbers
for a quantity that a J could be made of. Nothing that this file computes is claimed anywhere.
Whatever the search likes is stated in `j_data.totum.py` and judged there with exact bounds, or
said to be float only.

Units. Every start is scaled so that G = 1, the mass M = 1, and W = -E = 1, with E the energy about
the centre of mass. So a length is in units of G M^2 / W and u = E of a pair + 1.
"""

import math
import time

import any_start_map

# The turns are found here, in floats, from the start as exact rows.
HIT = 1e-3  # How near is a hit, as in `any_start`, in the units of the start (m).


def _cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def _dot(a, b):
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def _sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


def _norm(a):
    return math.sqrt(a[0] * a[0] + a[1] * a[1] + a[2] * a[2])


class Start:
    """A start in floats, in the frame of the centre of mass, with its masses."""

    def __init__(self, rows):
        """Take rows of (mass, place, velocity), in any number of directions up to three."""
        masses = [float(m) for m, _, _ in rows]
        pad = lambda v: [float(x) for x in v] + [0.0] * (3 - len(v))  # noqa: E731
        places = [pad(p) for _, p, _ in rows]
        speeds = [pad(v) for _, _, v in rows]
        total = sum(masses)
        for table in (places, speeds):
            mean = [
                sum(m * q[d] for m, q in zip(masses, table, strict=True)) / total for d in range(3)
            ]
            for q in table:
                for d in range(3):
                    q[d] -= mean[d]
        self.masses = masses
        self.y = [x for p in places for x in p] + [x for v in speeds for x in v]
        self.energy = energy(masses, self.y)


def energy(masses, y):
    """E about the centre, with G = 1."""
    t = sum(
        0.5 * m * (y[9 + 3 * i] ** 2 + y[10 + 3 * i] ** 2 + y[11 + 3 * i] ** 2)
        for i, m in enumerate(masses)
    )
    u = 0.0
    for i, j in ((0, 1), (0, 2), (1, 2)):
        d = math.dist(y[3 * i : 3 * i + 3], y[3 * j : 3 * j + 3])
        u -= masses[i] * masses[j] / d
    return t + u


def _rhs(masses, y):
    m0, m1, m2 = masses
    x0, y0, z0, x1, y1, z1, x2, y2, z2 = y[:9]
    dx, dy, dz = x1 - x0, y1 - y0, z1 - z0
    a = (dx * dx + dy * dy + dz * dz) ** -1.5
    ex, ey, ez = x2 - x0, y2 - y0, z2 - z0
    b = (ex * ex + ey * ey + ez * ez) ** -1.5
    fx, fy, fz = x2 - x1, y2 - y1, z2 - z1
    c = (fx * fx + fy * fy + fz * fz) ** -1.5
    return [
        *y[9:],
        m1 * a * dx + m2 * b * ex,
        m1 * a * dy + m2 * b * ey,
        m1 * a * dz + m2 * b * ez,
        -m0 * a * dx + m2 * c * fx,
        -m0 * a * dy + m2 * c * fy,
        -m0 * a * dz + m2 * c * fz,
        -m0 * b * ex - m1 * c * fx,
        -m0 * b * ey - m1 * c * fy,
        -m0 * b * ez - m1 * c * fz,
    ]


_SEQ = (2, 4, 6, 8, 10, 12, 14, 16)
_ORDER = len(_SEQ)


def _midpoint(masses, y, h, n):
    step = h / n
    f0 = _rhs(masses, y)
    z0 = y
    z1 = [a + step * b for a, b in zip(z0, f0, strict=True)]
    for _ in range(n - 1):
        f = _rhs(masses, z1)
        z0, z1 = z1, [a + 2 * step * b for a, b in zip(z0, f, strict=True)]
    f = _rhs(masses, z1)
    return [0.5 * (a + b + step * c) for a, b, c in zip(z0, z1, f, strict=True)]


def bs_step(masses, y, h):
    """One extrapolation step of length h: the result, and an estimate of its error."""
    table = []
    err = 0.0
    for j, n in enumerate(_SEQ):
        row = [_midpoint(masses, y, h, n)]
        for k in range(1, j + 1):
            ratio = (_SEQ[j] / _SEQ[j - k]) ** 2 - 1
            prev = table[j - 1][k - 1]
            row.append([a + (a - b) / ratio for a, b in zip(row[k - 1], prev, strict=True)])
        table.append(row)
        if j > 0:
            err = max(abs(a - b) / (1e-3 + abs(a)) for a, b in zip(row[j], row[j - 1], strict=True))
    return table[-1][-1], err


def _nearest(y):
    d = [math.dist(y[3 * i : 3 * i + 3], y[3 * j : 3 * j + 3]) for i, j in ((0, 1), (0, 2), (1, 2))]
    k = min(range(3), key=d.__getitem__)
    return k, d


PAIRS = ((0, 1), (0, 2), (1, 2))


# --- The library of features. ---


def _vec(y, i, off=0):
    return (y[off + 3 * i], y[off + 3 * i + 1], y[off + 3 * i + 2])


def _kepler(mu, gm, rel, vel):
    """Energy, spin vector, eccentricity vector, a and e of a relative orbit about a point mass.

    `gm` is G times the mass pulled by, and `mu` the reduced mass. All in the units of the run.
    """
    r = _norm(rel)
    h = _cross(rel, vel)
    en = 0.5 * mu * _dot(vel, vel) - mu * gm / r
    ev = _cross(vel, h)
    ecc = tuple(ev[d] / gm - rel[d] / r for d in range(3))
    a = -mu * gm / (2 * en) if en < 0 else math.nan
    return en, h, ecc, a


def features(masses, y, k_far, scale):
    """The library: about 100 numbers of the state, with the far body `k_far`.

    `scale` is (W, M): lengths are divided by G M^2 / W, speeds by sqrt(W / M), and masses by M.
    A number that is a ratio of such quantities does not depend on the scale.
    """
    w, tot = scale
    lu = tot * tot / w  # unit of length
    vu = math.sqrt(w / tot)  # unit of speed
    m = [x / tot for x in masses]
    pos = [tuple(c / lu for c in _vec(y, i)) for i in range(3)]
    vel = [tuple(c / vu for c in _vec(y, i, 9)) for i in range(3)]
    i, j = (a for a in range(3) if a != k_far)
    k = k_far
    mi, mj, mk = m[i], m[j], m[k]
    mij = mi + mj
    mu_in = mi * mj / mij
    mu_out = mk * mij
    f: dict[str, float] = {}
    d = {(a, b): _sub(pos[b], pos[a]) for a, b in PAIRS}
    dist = {p: _norm(d[p]) for p in PAIRS}
    rel_v = {(a, b): _sub(vel[b], vel[a]) for a, b in PAIRS}
    pair_e = {}
    pair_h = {}
    for a, b in PAIRS:
        mua = m[a] * m[b] / (m[a] + m[b])
        pair_e[(a, b)] = 0.5 * mua * _dot(rel_v[(a, b)], rel_v[(a, b)]) - m[a] * m[b] / dist[(a, b)]
        pair_h[(a, b)] = tuple(mua * c for c in _cross(d[(a, b)], rel_v[(a, b)]))
    near = (min(i, j), max(i, j))
    others = sorted(((a, b) for a, b in PAIRS if (a, b) != near), key=lambda p: dist[p])
    close, wide = others
    # Pair energies: u of each pair is E of the pair - E, with E = -1.
    f["u_near"] = pair_e[near] + 1
    f["u_close"] = pair_e[close] + 1
    f["u_wide"] = pair_e[wide] + 1
    f["u_min3"] = min(pair_e.values()) + 1
    f["u_max3"] = max(pair_e.values()) + 1
    f["u_sum3"] = sum(pair_e.values()) + 3
    f["Epair_near"] = pair_e[near]
    f["e_far_share"] = -(sum(pair_e.values()) - pair_e[near])  # others' binding
    # Pair spins, and their sum.
    for tag, p in (("near", near), ("close", close), ("wide", wide)):
        f[f"s_{tag}"] = _norm(pair_h[p])
    f["s_sum3"] = f["s_near"] + f["s_close"] + f["s_wide"]
    f["s_max3"] = max(f["s_near"], f["s_close"], f["s_wide"])
    f["s_min3"] = min(f["s_near"], f["s_close"], f["s_wide"])
    star2 = mu_in * (mi * mj) ** 2 / 2
    f["v_near"] = f["s_near"] ** 2 / star2 - 1
    for tag, p in (("close", close), ("wide", wide)):
        a, b = p
        mua = m[a] * m[b] / (m[a] + m[b])
        f[f"v_{tag}"] = f[f"s_{tag}"] ** 2 / (mua * (m[a] * m[b]) ** 2 / 2) - 1
    f["v_max3"] = max(f["v_near"], f["v_close"], f["v_wide"])
    f["v_min3"] = min(f["v_near"], f["v_close"], f["v_wide"])
    # Jacobi: inner and outer orbit.
    rel = d[near]
    rv = rel_v[near]
    e_in, h_in, ecc_in, a_in = _kepler(mu_in, mij, rel, rv)
    middle = tuple((mi * pos[i][c] + mj * pos[j][c]) / mij for c in range(3))
    drift = tuple((mi * vel[i][c] + mj * vel[j][c]) / mij for c in range(3))
    rho = _sub(pos[k], middle)
    rho_v = _sub(vel[k], drift)
    mu_out2 = mu_out
    e_out, h_out, ecc_out, a_out = _kepler(mu_out2, 1.0, rho, rho_v)
    h_in_n, h_out_n = _norm(h_in), _norm(h_out)
    ltot = tuple(sum(m[q] * _cross(pos[q], vel[q])[c] for q in range(3)) for c in range(3))
    f["L_in"] = h_in_n
    f["L_out"] = h_out_n
    f["L_tot"] = _norm(ltot)
    f["L_sum"] = h_in_n + h_out_n
    f["L_in_share"] = h_in_n / f["L_tot"] if f["L_tot"] > 0 else math.nan
    f["L_out_share"] = h_out_n / f["L_tot"] if f["L_tot"] > 0 else math.nan
    f["L_dot"] = _dot(h_in, h_out)
    f["cos_incl"] = f["L_dot"] / (h_in_n * h_out_n) if h_in_n * h_out_n > 0 else math.nan
    f["L_diff"] = f["L_tot"] - h_in_n - h_out_n  # 0 for a plane, with the orbits turning alike
    f["E_in"] = e_in
    f["E_out"] = e_out
    f["Q_inter"] = -1 - e_in - e_out  # the energy in the pull between the two orbits
    f["a_in"] = a_in
    f["a_out"] = a_out
    f["inv_a_in"] = 1 / a_in if a_in == a_in else math.nan
    f["inv_a_out"] = 1 / a_out if a_out == a_out else math.nan
    f["e_in"] = _norm(ecc_in)
    f["e_out"] = _norm(ecc_out)
    f["e_in_sq"] = f["e_in"] ** 2
    f["e_out_sq"] = f["e_out"] ** 2
    f["one_m_e2_in"] = 1 - f["e_in"] ** 2
    f["one_m_e2_out"] = 1 - f["e_out"] ** 2
    f["a_ratio"] = a_in / a_out if a_in == a_in and a_out == a_out else math.nan
    f["peri_in"] = a_in * (1 - f["e_in"]) if a_in == a_in else math.nan
    f["apo_out_peri"] = a_out * (1 - f["e_out"]) if a_out == a_out else math.nan
    f["mardling_ratio"] = f["apo_out_peri"] / a_in if a_in == a_in and a_out == a_out else math.nan
    ein_n, eout_n = f["e_in"], f["e_out"]
    f["cos_dvarpi"] = _dot(ecc_in, ecc_out) / (ein_n * eout_n) if ein_n * eout_n > 0 else math.nan
    f["ein_dot_eout"] = _dot(ecc_in, ecc_out)
    rn = _norm(rho)
    f["cos_omega_in"] = _dot(ecc_in, rho) / (ein_n * rn) if ein_n > 0 else math.nan
    f["ecc_in_cross_rho"] = (
        (_dot(_cross(ecc_in, rho), h_in) / (h_in_n * rn)) if h_in_n > 0 else math.nan
    )
    f["ein_dot_rho"] = _dot(ecc_in, rho) / rn
    # Kepler actions.
    f["Lam_in"] = mu_in * math.sqrt(mij * a_in) if a_in == a_in else math.nan
    f["Lam_out"] = mu_out * math.sqrt(a_out) if a_out == a_out else math.nan
    f["Lam_sum"] = f["Lam_in"] + f["Lam_out"]
    f["Lam_ratio"] = f["Lam_in"] / f["Lam_out"] if f["Lam_out"] == f["Lam_out"] else math.nan
    f["Gam_in"] = h_in_n
    f["Gam_out"] = h_out_n
    f["act_in_rad"] = f["Lam_in"] - h_in_n if a_in == a_in else math.nan
    f["act_out_rad"] = f["Lam_out"] - h_out_n if a_out == a_out else math.nan
    f["act_rad_sum"] = f["act_in_rad"] + f["act_out_rad"]
    # Far body.
    r_pair = dist[near]
    f["R"] = rn
    f["R_dot"] = _dot(rho, rho_v) / rn
    f["R_over_r"] = rn / r_pair
    f["r_pair"] = r_pair
    f["r_close"] = dist[close]
    f["r_wide"] = dist[wide]
    f["R_over_a_in"] = rn / a_in if a_in == a_in else math.nan
    f["R_over_peri_in"] = (
        rn / f["peri_in"] if f["peri_in"] == f["peri_in"] and f["peri_in"] > 0 else math.nan
    )
    f["rho_speed2"] = _dot(rho_v, rho_v)
    f["r_speed2"] = _dot(rv, rv)
    f["r_dot"] = _dot(rel, rv) / r_pair
    f["tidal"] = mk * r_pair**3 / (mij * rn**3)
    f["tidal_eff"] = mk / mij * (r_pair / rn) ** 3
    f["hill_ratio"] = (r_pair / rn) * (mk / mij) ** (1 / 3)
    # Moment of inertia and the virial.
    ip = sum(m[a] * m[b] * dist[(a, b)] ** 2 for a, b in PAIRS)  # I of `what_staying_needs`
    jj = sum(m[a] * m[b] * _dot(d[(a, b)], rel_v[(a, b)]) for a, b in PAIRS)
    u_pot = -sum(m[a] * m[b] / dist[(a, b)] for a, b in PAIRS)
    t_kin = -1 - u_pot
    f["I"] = ip
    f["half_I_dot"] = jj
    f["U"] = u_pot
    f["T"] = t_kin
    f["I_ddot"] = 4 * t_kin + 2 * u_pot  # Lagrange and Jacobi: I'' = 4T + 2U
    f["virial"] = 2 * t_kin / -u_pot
    f["I_dot_over_I"] = 2 * jj / ip
    f["I_dot_sq_over_I"] = 4 * jj * jj / ip
    f["inv_dist_sum"] = -u_pot
    f["rmin"] = min(dist.values())
    f["rmax"] = max(dist.values())
    f["rmid"] = sum(dist.values()) - f["rmin"] - f["rmax"]
    f["rmin_over_rmax"] = f["rmin"] / f["rmax"]
    f["rmid_over_rmax"] = f["rmid"] / f["rmax"]
    f["anisotropy"] = (f["rmax"] - f["rmin"]) / (f["rmax"] + f["rmin"])
    # Energy exchange between the orbits and the far body's own energy.
    f["Eout_share"] = e_out / (e_in + e_out) if e_in + e_out != 0 else math.nan
    f["far_kin_cm"] = 0.5 * mu_out * f["rho_speed2"]
    f["far_kin_cm_over_pot"] = f["far_kin_cm"] / (mk * mij / rn)
    f["pair_kin"] = 0.5 * mu_in * f["r_speed2"]
    f["pair_pot"] = mi * mj / r_pair
    f["pair_virial"] = 2 * f["pair_kin"] / f["pair_pot"]
    # The masses and the spin of the whole, which do not change in the run.
    f["m_far"] = mk
    f["m_near_ratio"] = min(mi, mj) / max(mi, mj)
    f["m_far_over_pair"] = mk / mij
    f["mu_in"] = mu_in
    f["mu_out"] = mu_out
    f["L2W"] = f["L_tot"] ** 2  # L^2 W / (G^2 M^5), as W = M = G = 1
    # Radial and tangential speed of the far body, and its angular momentum about the middle.
    f["rho_tangential"] = h_out_n / (mu_out * rn)
    f["Gamma_out_over_Lam_out"] = (
        h_out_n / f["Lam_out"] if f["Lam_out"] == f["Lam_out"] else math.nan
    )
    f["Gamma_in_over_Lam_in"] = h_in_n / f["Lam_in"] if f["Lam_in"] == f["Lam_in"] else math.nan
    # Quadrupole secular terms: how the far body's pull would turn the inner orbit.
    f["quad_energy"] = mu_in * mk * f["r_pair"] ** 2 / rn**3
    f["dipole_u"] = mk * r_pair / rn**2
    f["jac_cos"] = _dot(rel, rho) / (r_pair * rn)
    f["pair_far_tilt"] = abs(_dot(rel, rho)) / (r_pair * rn)
    return f


FEATURE_NAMES = None


def feature_names(masses=(0.3, 0.3, 0.4)):
    """The names, in a fixed order, from a trial state."""
    global FEATURE_NAMES
    if FEATURE_NAMES is None:
        y = [-1.0, 0, 0.1, 1.2, 0, 0, 0.1, 5.0, 0.3, 0, 0.5, 0, 0, -0.3, 0.1, 0.2, 0, -0.1]
        FEATURE_NAMES = tuple(features(list(masses), y, 2, (1.0, 1.0)))
    return FEATURE_NAMES


# --- Following a start and finding its turns. ---

TOL = 1e-12


def _frame(masses, y):
    """(far body, pair, lean of the far body, lean of the pair, distances) for the nearest two."""
    far, dist = _nearest(y)
    pair = PAIRS[far]
    k = 3 - pair[0] - pair[1]
    a, b = pair
    mi, mj, mk = masses[a], masses[b], masses[k]
    mij = mi + mj
    rel = _sub(_vec(y, b), _vec(y, a))
    rv = _sub(_vec(y, b, 9), _vec(y, a, 9))
    middle = tuple((mi * y[3 * a + c] + mj * y[3 * b + c]) / mij for c in range(3))
    drift = tuple((mi * y[9 + 3 * a + c] + mj * y[9 + 3 * b + c]) / mij for c in range(3))
    rho = _sub(_vec(y, k), middle)
    rho_v = _sub(_vec(y, k, 9), drift)
    return pair, k, _dot(rho, rho_v), _dot(rel, rv), dist, (rho, rho_v, mk, mij)


def follow(start, until, seconds, want=("A", "P"), keep=100_000):
    """Follow `start` (a `Start`) to the time `until` or `seconds` on the clock.

    Returns (events, ending, drift). An event is (kind, time, features) with kind "A" for a turn of
    the far body away from the pair and "P" for a turn of the pair towards itself. `ending` is
    "time", "seconds", "left" (one body is going away for good), or "hit".
    """
    masses, y = start.masses, start.y
    total = sum(masses)
    scale = (-start.energy, total)
    stop = time.time() + seconds
    t = 0.0
    h = 1e-4
    events = []
    counts = {"A": 0, "P": 0}
    ending = "time"
    worst = 0.0
    prev = _frame(masses, y)
    while t < until:
        if time.time() > stop:
            ending = "seconds"
            break
        dmin = min(prev[4])
        h = min(h, 0.1 * dmin**1.5)
        y_new, err = bs_step(masses, y, h)
        if err > TOL:
            h *= max(0.2, 0.9 * (TOL / err) ** (1 / 15))
            continue
        now = _frame(masses, y_new)
        if min(now[4]) < HIT:
            ending = "hit"
            break
        if now[0] == prev[0]:
            kinds = []
            if prev[2] > 0 >= now[2]:
                kinds.append("A")
            if prev[3] < 0 <= now[3]:
                kinds.append("P")
            for kind in kinds:
                if kind not in want or (kind == "P" and counts["P"] >= 400):
                    continue
                lo, hi = 0.0, h
                for _ in range(48):
                    mid = (lo + hi) / 2
                    ym, _ = bs_step(masses, y, mid)
                    fm = _frame(masses, ym)
                    value = fm[2] if kind == "A" else fm[3]
                    if (kind == "A" and value > 0) or (kind == "P" and value < 0):
                        lo = mid
                    else:
                        hi = mid
                ym, _ = bs_step(masses, y, (lo + hi) / 2)
                fm = _frame(masses, ym)
                if fm[0] == now[0]:
                    counts[kind] += 1
                    events.append(
                        (
                            kind,
                            t + (lo + hi) / 2,
                            features(masses, ym, 3 - fm[0][0] - fm[0][1], scale),
                        )
                    )
        # Has one body gone for good? Its energy about the pair is above 0 and it is going away.
        rho, rho_v, mk, mij = now[5]
        if now[2] > 0:
            mu_out = mk * mij / total
            e_out = 0.5 * mu_out * _dot(rho_v, rho_v) - mk * mij / _norm(rho)
            if e_out > 0 and _norm(rho) > 20 * scale[1] ** 2 / scale[0]:
                ending = "left"
                break
        y, t, prev = y_new, t + h, now
        h *= min(2.0, max(0.2, 0.9 * (TOL / max(err, 1e-300)) ** (1 / 15)))
        if counts["A"] >= keep:
            ending = "turns"
            break
        if counts["A"] % 20 == 0:
            worst = max(worst, abs(energy(masses, y) / start.energy - 1))
    worst = max(worst, abs(energy(masses, y) / start.energy - 1))
    return events, ending, worst, t


def draw(number, seed="litmas"):
    """The start with this number from `any_start_map`, as a `Start`."""
    return Start(any_start_map.draw(seed, number))
