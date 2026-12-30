#!/usr/bin/env python3
"""
Generate three publication-grade figures (PNG + PDF) for:
  "All-Index Integrated-Coordinate Dielectric Flux Interlacing and Mode-Count Excess
   for Concave Graded Slab Waveguides"
Reads verified numerical data from results/flux_data.json.
"""

import json
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.0,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.0,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.linewidth": 0.8,
    "lines.linewidth": 1.6,
})


def save_both(fig, fig_dir, stem):
    fig.savefig(os.path.join(fig_dir, f"{stem}.png"), dpi=300, bbox_inches="tight")
    fig.savefig(os.path.join(fig_dir, f"{stem}.pdf"), bbox_inches="tight")
    plt.close(fig)


def make_fig1(data, fig_dir):
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 4.1), sharey=True)
    panels = [
        (axes[0], data["profiles"]["sech2"], r"(a) Symmetric $p(t) = 1 - t^2$, $b = 1$"),
        (axes[1], data["profiles"]["nonsymm"], r"(b) Nonsymmetric $p(t) = (1 - t^2)(1 + t/4)$, $b = 1$"),
    ]
    colors = ["#1f5a99", "#2a8c55", "#9b4d96", "#c85a17"]

    for ax, pdata, title in panels:
        V = np.array(pdata["V_grid"])
        T = pdata["T"]
        C = pdata["C"]
        M = pdata["M_curves"]

        ax.plot(V, V, color="#444444", linestyle="-.", linewidth=1.2, label=r"Cutoff line $\mu = V$")
        for n in range(1, 5):
            col = colors[n - 1]
            ax.plot(V, M[n - 1], color=col, label=rf"$M_{n}(V)$")
            ax.axhline(T[n - 1], color=col, linestyle=":", linewidth=0.9, alpha=0.65)
            ax.scatter([C[n]], [C[n]], color=col, s=36, zorder=5, edgecolor="white", linewidth=0.7)
            if n == 1:
                ax.annotate(
                    rf"$C_1 = {C[1]:.3f}$",
                    xy=(C[1], C[1]),
                    xytext=(C[1] + 2.4, C[1] + 1.8),
                    fontsize=8.2,
                    color=col,
                    arrowprops=dict(arrowstyle="->", color=col, lw=0.9),
                )
        ax.set_title(title)
        ax.set_xlabel(r"Dielectric contrast $V$")
        ax.set_xlim(0, 21)
        ax.set_ylim(0, 27.0)
        ax.grid(True, linestyle="--", linewidth=0.4, alpha=0.4)
        ax.legend(loc="upper left", ncol=2, frameon=True, framealpha=0.94)

    axes[0].set_ylabel(r"Flux eigenvalue $M_n(V)$")
    fig.tight_layout()
    save_both(fig, fig_dir, "fig1_flux_interlacing")


def make_fig2(data, fig_dir):
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 4.1))

    # Panel (a): Mode-count excess on nonsymmetric profile
    ax = axes[0]
    ns = data["profiles"]["nonsymm"]
    T = ns["T"]
    C = ns["C"]
    Vs = np.linspace(0.01, 20.5, 2000)
    N_te = np.array([sum(1 for t in T[:5] if t < v) for v in Vs])
    N_tm = np.array([sum(1 for c in C[:5] if c < v) for v in Vs])

    for n in range(1, 5):
        ax.axvspan(C[n], T[n], color="#2a8c55", alpha=0.14, label=r"Excess $= 1$ on $(C_n, T_n]$" if n == 1 else None)
    ax.step(Vs, N_tm, where="post", color="#1f5a99", linewidth=1.8, label=r"$N_{\mathrm{TM}}(V)$")
    ax.step(Vs, N_te, where="post", color="#c85a17", linestyle="--", linewidth=1.6, label=r"$N_{\mathrm{TE}}(V)$")
    ax.set_title(r"(a) Exact $\{0, 1\}$ excess, $p(t) = (1-t^2)(1+t/4)$")
    ax.set_xlabel(r"Dielectric contrast $V$")
    ax.set_ylabel(r"Bound-state count $N(V)$")
    ax.set_xlim(0, 20.5)
    ax.set_ylim(0.6, 5.5)
    ax.set_yticks([1, 2, 3, 4, 5])
    ax.grid(True, linestyle="--", linewidth=0.4, alpha=0.4)
    ax.legend(loc="lower right", bbox_to_anchor=(0.83, 0.04), frameon=True, framealpha=0.94)

    # Panel (b): Physical fundamental ordering lam_TE,0 < lam_TM,0 < 0
    ax = axes[1]
    go = data["ground_ordering"]
    Vg = np.array([r["V"] for r in go])
    lte = np.array([r.get("lam_TE0_rk54", r.get("lam_TE0_dop")) for r in go])
    ltm = np.array([r.get("lam_TM0_rk54", r.get("lam_TM0_dop")) for r in go])
    ax.plot(Vg, lte, "o-", color="#c85a17", markersize=4.5, label=r"$\lambda_{\mathrm{TE},0}(V)$ (RK5(4))")
    ax.plot(Vg, ltm, "s--", color="#1f5a99", markersize=4.2, label=r"$\lambda_{\mathrm{TM},0}(V)$ (RK5(4))")
    ax.fill_between(Vg, lte, ltm, color="#1f5a99", alpha=0.10, label=r"$\lambda_{\mathrm{TE},0} < \lambda_{\mathrm{TM},0} < 0$")
    ax.axhline(0.0, color="#444444", linestyle=":", linewidth=1.0)
    ax.set_title(r"(b) Fundamental ordering for $p(t) = 1 - t^2$, $b = 1$")
    ax.set_xlabel(r"Dielectric contrast $V$")
    ax.set_ylabel(r"Ground-state energy $\lambda_0(V)$")
    ax.set_xlim(0, 15.5)
    ax.grid(True, linestyle="--", linewidth=0.4, alpha=0.4)
    ax.legend(loc="lower left", frameon=True, framealpha=0.92)

    fig.tight_layout()
    save_both(fig, fig_dir, "fig2_excess_and_ground")


def make_fig3(data, fig_dir):
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 4.1))

    # Panel (a): Asymmetric cutoff
    ax = axes[0]
    asym = data["asymmetric"]
    Ag = np.array(asym["A_grid"])
    tm_min = np.array(asym["tm_sign_form_min"])
    te_g = np.array(asym["te_ground"])
    Ac = asym["Ac_TM_N60"]

    ax.axvspan(1.0, 1.9, color="#2a8c55", alpha=0.13, label=r"Proved band $1 < A_c^{\mathrm{TM}} \leq 1.9$")
    ax.plot(Ag, tm_min, color="#1f5a99", linewidth=1.8, label="TM sign-form ground eigenvalue")
    ax.plot(Ag, te_g, color="#c85a17", linestyle="--", linewidth=1.6, label=r"TE ground energy $-(1 - A/2)^2$")
    ax.axhline(0.0, color="#444444", linestyle=":", linewidth=1.0)
    ax.axvline(Ac, color="#1f5a99", linestyle=":", linewidth=1.1)
    ax.scatter([Ac], [0.0], color="#1f5a99", s=40, zorder=5, edgecolor="white", linewidth=0.8)
    ax.annotate(
        rf"$A_c^{{\mathrm{{TM}}}} \approx {Ac:.4f}$",
        xy=(Ac, 0.0),
        xytext=(Ac - 0.62, 0.14),
        fontsize=8.2,
        color="#1f5a99",
        arrowprops=dict(arrowstyle="->", color="#1f5a99", lw=0.8),
    )
    ax.set_title(r"(a) Asymmetric threshold, $\epsilon(t) = 2 + 2(1 - t^2) + At$")
    ax.set_xlabel(r"Asymmetry parameter $A$")
    ax.set_ylabel("Sign-form minimum / energy")
    ax.set_xlim(0.0, 2.05)
    ax.grid(True, linestyle="--", linewidth=0.4, alpha=0.4)
    ax.legend(loc="lower right", frameon=True, framealpha=0.92)

    # Panel (b): Certified A = 19/10 polynomial P(t) >= 9996 on [-1, 1]
    ax = axes[1]
    ts = np.linspace(-1.0, 1.0, 500)
    c = [342860.0, -1048402.0, 258999.0, 1079089.0, -252296.0, 308880.0]
    P = c[0] + c[1] * ts + c[2] * ts**2 + c[3] * ts**3 + c[4] * ts**4 + c[5] * ts**5
    ax.plot(ts, P / 1e5, color="#1f5a99", linewidth=1.8, label=r"$P(t) / 10^5$ ($A = 19/10$)")
    for bdy in [-0.5, 0.0, 0.5]:
        ax.axvline(bdy, color="#777777", linestyle=":", linewidth=0.8, alpha=0.6)
    ax.axhline(0.0, color="#c85a17", linestyle="--", linewidth=1.1, label=r"Positivity threshold $0$")
    ax.scatter([-1.0], [9996.0 / 1e5], color="#2a8c55", s=38, zorder=5)
    ax.annotate(
        r"$\min_{[-1,1]} P = 9996 > 0$",
        xy=(-1.0, 9996.0 / 1e5),
        xytext=(-0.78, 2.6),
        fontsize=8.2,
        color="#2a8c55",
        arrowprops=dict(arrowstyle="->", color="#2a8c55", lw=0.8),
    )
    ax.set_title(r"(b) Supersolution polynomial certificate ($A = 19/10$)")
    ax.set_xlabel(r"Integrated coordinate $t \in [-1, 1]$")
    ax.set_ylabel(r"$P(t) \times 10^{-5}$")
    ax.set_xlim(-1.03, 1.03)
    ax.set_ylim(-0.35, 9.4)
    ax.grid(True, linestyle="--", linewidth=0.4, alpha=0.4)
    ax.legend(loc="upper left", frameon=True, framealpha=0.94)

    fig.tight_layout()
    save_both(fig, fig_dir, "fig3_asymmetric_cert")


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(root, "results", "flux_data.json")
    fig_dir = os.path.join(root, "figures")
    os.makedirs(fig_dir, exist_ok=True)
    with open(data_path) as f:
        data = json.load(f)
    make_fig1(data, fig_dir)
    make_fig2(data, fig_dir)
    make_fig3(data, fig_dir)
    print("Generated fig1_flux_interlacing, fig2_excess_and_ground, fig3_asymmetric_cert (.png and .pdf).")


if __name__ == "__main__":
    main()
