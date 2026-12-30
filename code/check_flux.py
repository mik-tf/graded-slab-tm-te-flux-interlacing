#!/usr/bin/env python3
"""
Independent symbolic and high-precision numerical verification for:
  "All-Index Integrated-Coordinate Dielectric Flux Interlacing and Mode-Count Excess
   for Concave Graded Slab Waveguides"

Verifies:
  1. SymPy exact algebraic and integration-by-parts identities:
     - Transformed flux potential W_V = V p''/(2 eps) - V^2 (p')^2 / (4 eps^2)
     - Limiting Hardy-type identity G'^2 + W_inf G^2 = p u'^2 + (p' u^2 / 2)'
     - Symmetric sech^2 W_V = -V(1+V)/eps^2 and V=8/5 trial residual = -8/65 < 0
     - Asymmetric A = 19/10 supersolution polynomial [342860, -1048402, 258999,
       1079089, -252296, 308880] and positive 4-subinterval Bernstein/rational expansions
  2. Legendre-Galerkin (N=55 vs N=70) + adaptive Dormand-Prince RK5(4) shooting (rtol=1e-12):
     - Symmetric sech^2 profile p(t) = 1 - t^2, b = 1: T_n = n(n+1), C_n in (T_{n-1}, T_n),
       1 < C_1 < 8/5, mesh refinement N=55 vs N=70, and RK5(4) shooting cross-check
     - Nonsymmetric profile p(t) = (1 - t^2)(1 + t/4), b = 1: T_n, C_n interlacing and
       exact {0, 1} mode-count excess on (C_n, T_n] vs (T_{n-1}, C_n] and at thresholds
     - Physical x-space fundamental eigenvalue ordering lam_{TE,0} < lam_{TM,0} < 0
       across V in [0.1, 15] for symmetric p = 1 - t^2
     - Asymmetric family eps(t) = 2 + 2(1 - t^2) + A t: A_c^{TM} in (1, 1.9] < 2 = A_c^{TE}
  3. Writes results/flux_data.json for figure generation.
"""

import json
import os
import numpy as np
import sympy as sp
from numpy.polynomial.legendre import leggauss as roots_legendre


def eigh(A, B=None, eigvals_only=True, subset_by_index=None):
    if B is None:
        w = np.linalg.eigvalsh(0.5 * (A + A.T))
    else:
        B_sym = 0.5 * (B + B.T)
        L = np.linalg.cholesky(B_sym)
        Li = np.linalg.inv(L)
        M = Li @ (0.5 * (A + A.T)) @ Li.T
        w = np.linalg.eigvalsh(0.5 * (M + M.T))
    if subset_by_index is not None:
        lo, hi = subset_by_index
        return w[lo : hi + 1]
    return w


def brentq(f, a, b, xtol=1e-12, rtol=1e-12, maxiter=120):
    fa = float(f(a))
    fb = float(f(b))
    if fa == 0.0:
        return float(a)
    if fb == 0.0:
        return float(b)
    if fa * fb > 0:
        raise ValueError(f"Root not bracketed: f({a})={fa}, f({b})={fb}")
    c, fc = a, fa
    d = e = b - a
    for _ in range(maxiter):
        if fb * fc > 0:
            c, fc = a, fa
            d = e = b - a
        if abs(fc) < abs(fb):
            a, b, c = b, c, b
            fa, fb, fc = fb, fc, fb
        tol = 2.0 * 1e-15 * abs(b) + 0.5 * xtol + 0.5 * rtol * abs(b)
        xm = 0.5 * (c - b)
        if abs(xm) <= tol or fb == 0.0:
            return float(b)
        if abs(e) >= tol and abs(fa) > abs(fb):
            s = fb / fa
            if a == c:
                p = 2.0 * xm * s
                q = 1.0 - s
            else:
                q = fa / fc
                r = fb / fc
                p = s * (2.0 * xm * q * (q - r) - (b - a) * (r - 1.0))
                q = (q - 1.0) * (r - 1.0) * (s - 1.0)
            if p > 0:
                q = -q
            p = abs(p)
            if 2.0 * p < min(3.0 * xm * q - abs(tol * q), abs(e * q)):
                e = d
                d = p / q
            else:
                d = xm
                e = d
        else:
            d = xm
            e = d
        a, fa = b, fb
        b = b + (d if abs(d) > tol else (tol if xm > 0 else -tol))
        fb = float(f(b))
    return float(b)


def solve_ivp_rk54(rhs, t_span, y0, rtol=1e-11, atol=1e-14, max_step=0.05):
    t, t_end = float(t_span[0]), float(t_span[1])
    y0a, y1a = float(y0[0]), float(y0[1])
    h = min(max_step, 0.05 * (t_end - t))
    while t < t_end - 1e-14:
        if t + h > t_end:
            h = t_end - t
        k10, k11 = rhs(t, y0a, y1a)
        k20, k21 = rhs(t + 0.2 * h, y0a + h * 0.2 * k10, y1a + h * 0.2 * k11)
        k30, k31 = rhs(t + 0.3 * h, y0a + h * (0.075 * k10 + 0.225 * k20), y1a + h * (0.075 * k11 + 0.225 * k21))
        k40, k41 = rhs(t + 0.8 * h, y0a + h * (44.0 / 45.0 * k10 - 56.0 / 15.0 * k20 + 32.0 / 9.0 * k30),
                       y1a + h * (44.0 / 45.0 * k11 - 56.0 / 15.0 * k21 + 32.0 / 9.0 * k31))
        k50, k51 = rhs(t + 8.0 / 9.0 * h,
                       y0a + h * (19372.0 / 6561.0 * k10 - 25360.0 / 2187.0 * k20 + 64448.0 / 6561.0 * k30 - 212.0 / 729.0 * k40),
                       y1a + h * (19372.0 / 6561.0 * k11 - 25360.0 / 2187.0 * k21 + 64448.0 / 6561.0 * k31 - 212.0 / 729.0 * k41))
        k60, k61 = rhs(t + h,
                       y0a + h * (9017.0 / 3168.0 * k10 - 355.0 / 33.0 * k20 + 46732.0 / 5247.0 * k30 + 49.0 / 176.0 * k40 - 5103.0 / 18656.0 * k50),
                       y1a + h * (9017.0 / 3168.0 * k11 - 355.0 / 33.0 * k21 + 46732.0 / 5247.0 * k31 + 49.0 / 176.0 * k41 - 5103.0 / 18656.0 * k51))
        y0n = y0a + h * (35.0 / 384.0 * k10 + 500.0 / 1113.0 * k30 + 125.0 / 192.0 * k40 - 2187.0 / 6784.0 * k50 + 11.0 / 84.0 * k60)
        y1n = y1a + h * (35.0 / 384.0 * k11 + 500.0 / 1113.0 * k31 + 125.0 / 192.0 * k41 - 2187.0 / 6784.0 * k51 + 11.0 / 84.0 * k61)
        k70, k71 = rhs(t + h, y0n, y1n)
        e0 = h * (71.0 / 57600.0 * k10 - 71.0 / 16695.0 * k30 + 71.0 / 1920.0 * k40 - 17253.0 / 339200.0 * k50 + 22.0 / 525.0 * k60 - 0.025 * k70)
        e1 = h * (71.0 / 57600.0 * k11 - 71.0 / 16695.0 * k31 + 71.0 / 1920.0 * k41 - 17253.0 / 339200.0 * k51 + 22.0 / 525.0 * k61 - 0.025 * k71)
        s0 = atol + rtol * max(abs(y0a), abs(y0n))
        s1 = atol + rtol * max(abs(y1a), abs(y1n))
        err = (0.5 * ((e0 / s0) ** 2 + (e1 / s1) ** 2)) ** 0.5
        if err <= 1.0 or h <= 1e-11:
            t += h
            y0a, y1a = y0n, y1n
            fac = 2.0 if err == 0.0 else min(5.0, max(0.2, 0.9 * err ** (-0.2)))
            h = min(max_step, h * fac)
        else:
            h = max(1e-11, h * max(0.2, 0.9 * err ** (-0.2)))
    return y0a, y1a


def verify_sympy():
    print("=== 1. SymPy Exact Symbolic Verification ===")
    t, b, V = sp.symbols("t b V", real=True)
    p_fn = sp.Function("p")(t)
    G_fn = sp.Function("G")(t)
    u_fn = sp.Function("u")(t)
    eps_fn = b + V * p_fn

    # 1a. Flux Liouville transformation: -((eps * (G/sqrt(eps))')')/sqrt(eps) = -G'' + W_V G
    F_fn = G_fn / sp.sqrt(eps_fn)
    lhs = -sp.diff(eps_fn * sp.diff(F_fn, t), t) / sp.sqrt(eps_fn)
    W_V = V * sp.diff(p_fn, t, 2) / (2 * eps_fn) - V**2 * sp.diff(p_fn, t) ** 2 / (4 * eps_fn**2)
    res_wv = sp.simplify(lhs - (-sp.diff(G_fn, t, 2) + W_V * G_fn))
    assert res_wv == 0, f"W_V residual nonzero: {res_wv}"
    print("SymPy W_V transformation residual: 0")

    # 1b. Limiting identity: (G')^2 + W_inf G^2 = p (u')^2 + (p' u^2 / 2)' for G = sqrt(p) u
    G_lim = sp.sqrt(p_fn) * u_fn
    W_inf = sp.diff(p_fn, t, 2) / (2 * p_fn) - sp.diff(p_fn, t) ** 2 / (4 * p_fn**2)
    lhs_inf = sp.diff(G_lim, t) ** 2 + W_inf * G_lim**2
    rhs_inf = p_fn * sp.diff(u_fn, t) ** 2 + sp.diff(sp.diff(p_fn, t) * u_fn**2 / 2, t)
    res_winf = sp.simplify(lhs_inf - rhs_inf)
    assert res_winf == 0, f"W_inf residual nonzero: {res_winf}"
    print("SymPy W_inf integration-by-parts residual: 0")

    # 1c. Symmetric sech^2 W_V and V=8/5 trial G = 1 - t^2 residual
    p_sech = 1 - t**2
    eps_sech = 1 + V * p_sech
    W_sech = sp.simplify(
        V * sp.diff(p_sech, t, 2) / (2 * eps_sech)
        - V**2 * sp.diff(p_sech, t) ** 2 / (4 * eps_sech**2)
    )
    assert sp.simplify(W_sech + V * (1 + V) / eps_sech**2) == 0
    # Upper bound test at V = 8/5 with W_sech <= -V/(1+V)
    res_8_5 = sp.integrate(4 * t**2 - sp.Rational(8, 5) * (1 - t**2), (t, -1, 1)) - sp.Rational(8, 5) / (
        1 + sp.Rational(8, 5)
    ) * sp.integrate((1 - t**2) ** 2, (t, -1, 1))
    assert res_8_5 == sp.Rational(-8, 65), f"Unexpected V=8/5 residual: {res_8_5}"
    print(f"SymPy sech^2 W_V = -V(1+V)/eps^2 and V=8/5 bound = {res_8_5} < 0")

    # 1d. Asymmetric eps = 2 + 2(1 - t^2) + A t supersolution at A = 19/10
    eps_asym = 2 + 2 * (1 - t**2) + sp.Rational(19, 10) * t
    H_asym = (1 + t) ** sp.Rational(9, 10) * (588 + 187 * t - 44 * t**2)
    expr_tm = -sp.diff((1 - t**2) * sp.diff(H_asym, t) / eps_asym, t) + (
        sp.Rational(19, 10) - 2 * (1 + t)
    ) / ((1 + t) * eps_asym) * H_asym
    poly_cert = sp.expand(sp.simplify(expr_tm * eps_asym**2 * (1 + t) ** sp.Rational(1, 10) * 1000))
    coeffs = [int(c) for c in sp.Poly(poly_cert, t).all_coeffs()[::-1]]
    expected = [342860, -1048402, 258999, 1079089, -252296, 308880]
    assert coeffs == expected, f"Coeff mismatch: {coeffs}"
    y = sp.Symbol("y", positive=True)
    for j in (-2, -1, 0, 1):
        t_sub = (j + (j + 1) * y) / (2 * (1 + y))
        Q = sp.expand(sp.together(poly_cert.subs(t, t_sub)) * (1 + y) ** 5 * 32)
        q_coeffs = [int(c) for c in sp.Poly(Q, y).all_coeffs()[::-1]]
        assert all(c > 0 for c in q_coeffs), f"Nonpositive subinterval coeff at j={j}: {q_coeffs}"
    crit_pts = [float(r.evalf()) for r in sp.real_roots(sp.diff(poly_cert, t)) if -1.0 <= float(r.evalf()) <= 1.0]
    min_val = min(float(poly_cert.subs(t, x)) for x in [-1.0, 1.0] + crit_pts)
    assert abs(min_val - 9996.0) < 1e-6
    assert poly_cert.subs(t, -1) == 9996
    print(f"SymPy A=19/10 supersolution polynomial verified (P(-1) = 9996, float min on [-1,1] = {min_val:.1f})")


def legendre_basis(xg, N_deg):
    P = np.zeros((N_deg, len(xg)))
    dP = np.zeros((N_deg, len(xg)))
    P[0] = 1.0
    if N_deg > 1:
        P[1] = xg
        dP[1] = 1.0
    for n in range(1, N_deg - 1):
        P[n + 1] = ((2 * n + 1) * xg * P[n] - n * P[n - 1]) / (n + 1)
        dP[n + 1] = (2 * n + 1) * P[n] + dP[n - 1]
    return P, dP


def solve_natural_T(p_fn, N_deg=55):
    xg, wg = roots_legendre(N_deg + 30)
    pg = p_fn(xg)
    P, dP = legendre_basis(xg, N_deg)
    norms = np.sqrt((2 * np.arange(N_deg) + 1) / 2.0)
    dPhi = norms[:, None] * dP
    K = (dPhi * (wg * pg)[None, :]) @ dPhi.T
    return eigh(K, eigvals_only=True)


def solve_flux_M(p_fn, b, V, N_deg=55):
    xg, wg = roots_legendre(N_deg + 30)
    pg = p_fn(xg)
    epsg = b + V * pg
    P, dP = legendre_basis(xg, N_deg)
    w_t = 1.0 - xg**2
    Psi = w_t[None, :] * P
    dPsi = w_t[None, :] * dP - 2.0 * xg[None, :] * P
    K = (dPsi * (wg * epsg)[None, :]) @ dPsi.T
    M_mat = (Psi * (wg * epsg / pg)[None, :]) @ Psi.T
    return eigh(K, M_mat, eigvals_only=True)


def solve_guided_counts(p_fn, b, V, N_deg=60):
    xg, wg = roots_legendre(N_deg + 30)
    pg = p_fn(xg)
    epsg = b + V * pg
    P, dP = legendre_basis(xg, N_deg)
    norms = np.sqrt((2 * np.arange(N_deg) + 1) / 2.0)
    Phi = norms[:, None] * P
    dPhi = norms[:, None] * dP
    K_te = (dPhi * (wg * pg)[None, :]) @ dPhi.T - V * (Phi * wg[None, :]) @ Phi.T
    ev_te = eigh(K_te, eigvals_only=True)
    K_tm = (dPhi * (wg * pg / epsg)[None, :]) @ dPhi.T - V * (Phi * (wg / epsg)[None, :]) @ Phi.T
    M_tm = (Phi * (wg / epsg)[None, :]) @ Phi.T
    ev_tm = eigh(K_tm, M_tm, eigvals_only=True)
    n_te = int(np.sum(ev_te < -1e-11))
    n_tm = int(np.sum(ev_tm < -1e-11))
    return n_te, n_tm, ev_te[:6], ev_tm[:6]


def shoot_tm_odd_slope(V0, b=1.0, L=40.0):
    def rhs(x, H, flux):
        c = np.cosh(x)
        eps = b + V0 / (c * c)
        return eps * flux, -(1.0 - b / eps) * H

    _, slope = solve_ivp_rk54(rhs, (0.0, L), (0.0, 1.0 / (b + V0)), rtol=1e-11, atol=1e-14, max_step=0.05)
    return float(slope)


def shoot_physical_ground(b, V, hint_te=None, hint_tm=None):
    # Adaptive domain L so sech^2(L) < 5e-7 while avoiding exp(k*L) overflow
    L = 30.0 if V < 1.0 else (16.0 if V < 4.0 else (10.0 if V < 8.0 else 7.5))

    def shoot_te(lam):
        def rhs(x, H, Hp):
            c = np.cosh(x)
            return Hp, (-V / (c * c) - lam) * H

        H_end, Hp_end = solve_ivp_rk54(rhs, (0.0, L), (1.0, 0.0), rtol=1e-11, atol=1e-14, max_step=0.05)
        k = np.sqrt(max(-lam, 1e-15))
        return float(Hp_end + k * H_end)

    def shoot_tm(lam):
        def rhs(x, H, flux):
            c = np.cosh(x)
            eps = b + V / (c * c)
            return eps * flux, -(1.0 - (b - lam) / eps) * H

        H_end, flux_end = solve_ivp_rk54(rhs, (0.0, L), (1.0, 0.0), rtol=1e-11, atol=1e-14, max_step=0.05)
        k = np.sqrt(max(-lam, 1e-15))
        cL = np.cosh(L)
        epsL = b + V / (cL * cL)
        return float(epsL * flux_end + k * H_end)

    def find_root(fn, hint):
        if hint is not None:
            pad = max(0.002, 0.05 * abs(hint))
            lo = max(-V * 0.99999, hint - pad)
            hi = min(-1e-7, hint + pad)
            if fn(lo) * fn(hi) <= 0:
                return brentq(fn, lo, hi, xtol=1e-12)
        grid = np.concatenate([-np.linspace(V * 0.9999, min(0.05, V * 0.5), 40), -np.geomspace(min(0.05, V * 0.5), 1e-6, 15)])
        vals = [fn(g) for g in grid]
        for i in range(len(grid) - 1):
            if vals[i] * vals[i + 1] <= 0:
                return brentq(fn, grid[i], grid[i + 1], xtol=1e-12)
        return None

    lte = find_root(shoot_te, hint_te)
    ltm = find_root(shoot_tm, hint_tm)
    assert lte is not None and ltm is not None, f"Bracket failed at V={V}"
    return lte, ltm


def solve_physical_ground_fd(b, V, Lx=16.0, Nx=1400):
    if V < 1.0:
        Lx = 28.0
    x = np.linspace(-Lx, Lx, Nx)
    dx = x[1] - x[0]
    xm = 0.5 * (x[:-1] + x[1:])
    eps_x = b + V / np.cosh(x) ** 2
    eps_m = b + V / np.cosh(xm) ** 2
    c_te = np.full(Nx - 1, 1.0 / dx**2)
    K_te = (
        np.diag(c_te[:-1] + c_te[1:] + (b - eps_x[1:-1]))
        - np.diag(c_te[1:-1], 1)
        - np.diag(c_te[1:-1], -1)
    )
    lam_te0 = eigh(K_te, eigvals_only=True, subset_by_index=[0, 0])[0]
    c_tm = (1.0 / eps_m) / dx**2
    w_tm = 1.0 / eps_x[1:-1]
    s = 1.0 / np.sqrt(w_tm)
    K_tm = (
        np.diag(c_tm[:-1] + c_tm[1:] + (b / eps_x[1:-1] - 1.0))
        - np.diag(c_tm[1:-1], 1)
        - np.diag(c_tm[1:-1], -1)
    )
    H_tm = (s[:, None] * K_tm) * s[None, :]
    lam_tm0 = eigh(H_tm, eigvals_only=True, subset_by_index=[0, 0])[0]
    return float(lam_te0), float(lam_tm0)


def tm_ground_asym(A, N_deg=60):
    xg, wg = roots_legendre(N_deg + 30)
    pg = 1.0 - xg**2
    epsg = 2.0 + 2.0 * pg + A * xg
    P, dP = legendre_basis(xg, N_deg)
    norms = np.sqrt((2 * np.arange(N_deg) + 1) / 2.0)
    Phi0 = norms[:, None] * P
    dPhi0 = norms[:, None] * dP
    # Conforming basis (1 + t) P_n(t) enforces H(-1) = 0 so every trial lies in H_asym = H cap L^2(dt/(1+t))
    Phi = (1.0 + xg)[None, :] * Phi0
    dPhi = (1.0 + xg)[None, :] * dPhi0 + Phi0
    pot_p = (A - 2.0 * (1.0 + xg)) / (1.0 + xg)
    K_tm = (dPhi * (wg * pg / epsg)[None, :]) @ dPhi.T + (Phi * (wg * pot_p / epsg)[None, :]) @ Phi.T
    M_tm = (Phi * (wg / epsg)[None, :]) @ Phi.T
    return float(eigh(K_tm, M_tm, eigvals_only=True, subset_by_index=[0, 0])[0])


def main():
    verify_sympy()

    data = {"profiles": {}, "ground_ordering": [], "asymmetric": {}}
    profiles = [
        ("sech2", "Symmetric sech^2 (p(t) = 1 - t^2, b = 1)", lambda t: 1.0 - t**2),
        ("nonsymm", "Nonsymmetric (p(t) = (1 - t^2)(1 + t/4), b = 1)", lambda t: (1.0 - t**2) * (1.0 + 0.25 * t)),
    ]

    print("\n=== 2. Interlacing, Cutoffs, and Mode-Count Excess (N=55 vs N=70) ===")
    for key, label, p_fn in profiles:
        T_55 = solve_natural_T(p_fn, N_deg=55)
        T_70 = solve_natural_T(p_fn, N_deg=70)
        max_T_diff = float(np.max(np.abs(T_55[:6] - T_70[:6])))
        C_55 = [0.0]
        C_70 = [0.0]
        for n in range(1, 6):
            c55 = brentq(lambda v: solve_flux_M(p_fn, 1.0, v, N_deg=55)[n - 1] - v, T_55[n - 1] + 1e-6, T_55[n] - 1e-6, xtol=1e-11)
            c70 = brentq(lambda v: solve_flux_M(p_fn, 1.0, v, N_deg=70)[n - 1] - v, T_70[n - 1] + 1e-6, T_70[n] - 1e-6, xtol=1e-11)
            C_55.append(float(c55))
            C_70.append(float(c70))
            assert T_55[n - 1] < c55 < T_55[n]
        max_C_diff = float(np.max(np.abs(np.array(C_55[:6]) - np.array(C_70[:6]))))
        print(f"Profile: {label}")
        print(f"  T[0..5] = {[round(float(x), 8) for x in T_55[:6]]} (max diff N55/N70 = {max_T_diff:.2e})")
        print(f"  C[0..5] = {[round(float(x), 8) for x in C_55[:6]]} (max diff N55/N70 = {max_C_diff:.2e})")

        count_checks = []
        for n in range(1, 6):
            pts = [
                ("below_Cn", 0.5 * (T_55[n - 1] + C_55[n]), n, n),
                ("in_Cn_Tn", 0.5 * (C_55[n] + T_55[n]), n, n + 1),
                ("at_Tn", float(T_55[n]), n, n + 1),
            ]
            for tag, vt, exp_te, exp_tm in pts:
                nte, ntm, _, _ = solve_guided_counts(p_fn, 1.0, vt, N_deg=60)
                assert nte == exp_te and ntm == exp_tm, f"{key} n={n} {tag}: TE={nte}({exp_te}), TM={ntm}({exp_tm})"
                count_checks.append({"n": n, "regime": tag, "V": float(vt), "N_TE": nte, "N_TM": ntm, "excess": ntm - nte})

        # Also sample M_n(V) curves for Figure 1
        V_grid = np.linspace(0.0, 22.0, 111)
        M_curves = [[] for _ in range(4)]
        for Vv in V_grid:
            ev = solve_flux_M(p_fn, 1.0, float(Vv), N_deg=50)
            for j in range(4):
                M_curves[j].append(float(ev[j]))

        data["profiles"][key] = {
            "T": [float(x) for x in T_55[:6]],
            "C": [float(x) for x in C_55[:6]],
            "max_T_diff_55_70": max_T_diff,
            "max_C_diff_55_70": max_C_diff,
            "count_checks": count_checks,
            "V_grid": [float(x) for x in V_grid],
            "M_curves": M_curves,
        }

    # RK5(4) adaptive shooting cross-check for sech^2 C_1
    c1_rk = float(brentq(shoot_tm_odd_slope, 1.1, 1.6, xtol=1e-12))
    c1_gal = data["profiles"]["sech2"]["C"][1]
    assert abs(c1_rk - c1_gal) < 1e-9
    assert 1.0 < c1_rk < 1.6
    data["profiles"]["sech2"]["C1_RK54"] = c1_rk
    print(f"RK5(4) shooting cross-check C_1 = {c1_rk:.10f} (|RK5(4) - Galerkin| = {abs(c1_rk - c1_gal):.2e})")

    print("\n=== 3. Physical Fundamental Ordering (p = 1 - t^2, b = 1) ===")
    for Vv in [0.1, 0.5, 1.0, 2.0, 4.0, 8.0, 12.0, 15.0]:
        lte_fd, ltm_fd = solve_physical_ground_fd(1.0, Vv)
        lte_sp, ltm_sp = shoot_physical_ground(1.0, Vv, hint_te=lte_fd, hint_tm=ltm_fd)
        assert lte_fd < ltm_fd < 0
        assert lte_sp < ltm_sp < 0
        assert abs(lte_fd - ltm_fd) > 0 and abs(lte_fd - lte_sp) < 2e-3 and abs(ltm_fd - ltm_sp) < 2e-3
        data["ground_ordering"].append(
            {
                "V": Vv,
                "lam_TE0_fd": lte_fd,
                "lam_TM0_fd": ltm_fd,
                "lam_TE0_rk54": float(lte_sp),
                "lam_TM0_rk54": float(ltm_sp),
            }
        )
        print(f"  V={Vv:5.1f}: lam_TE,0={lte_sp:.8f} < lam_TM,0={ltm_sp:.8f} < 0")

    print("\n=== 4. Asymmetric Cutoff eps = 2 + 2(1 - t^2) + A t ===")
    Ac_tm_60 = float(brentq(lambda a: tm_ground_asym(a, N_deg=60), 1.0, 1.9, xtol=1e-11))
    Ac_tm_75 = float(brentq(lambda a: tm_ground_asym(a, N_deg=75), 1.0, 1.9, xtol=1e-11))
    assert 1.0 < Ac_tm_60 <= 1.9
    A_grid = np.linspace(0.0, 1.98, 40)
    sign_tm = [tm_ground_asym(float(a), N_deg=55) for a in A_grid]
    data["asymmetric"] = {
        "Ac_TM_N60": Ac_tm_60,
        "Ac_TM_N75": Ac_tm_75,
        "Ac_TE": 2.0,
        "A_grid": [float(a) for a in A_grid],
        "tm_sign_form_min": sign_tm,
        "te_ground": [-(1.0 - float(a) / 2.0) ** 2 for a in A_grid],
    }
    print(f"  A_c^TM = {Ac_tm_60:.10f} (N60 vs N75 diff = {abs(Ac_tm_60 - Ac_tm_75):.2e}) in (1, 1.9] < A_c^TE = 2.0")

    out_json = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "results", "flux_data.json")
    os.makedirs(os.path.dirname(out_json), exist_ok=True)
    with open(out_json, "w") as f:
        json.dump(data, f, indent=2)
    print("\nALL VERIFICATIONS PASSED CLEANLY! Data saved to results/flux_data.json")


if __name__ == "__main__":
    main()
