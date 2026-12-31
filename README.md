# All-Index Integrated-Coordinate Dielectric Flux Interlacing and Mode-Count Excess for Concave Graded Slab Waveguides

Michaël Perreault, ORCID [0009-0003-0017-7658](https://orcid.org/0009-0003-0017-7658), Independent researcher.

Version 1.0.1, 2026-12-31. (DOI: [10.5281/zenodo.25822567](https://doi.org/10.5281/zenodo.25822567))

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25822567.svg)](https://doi.org/10.5281/zenodo.25822567)

Consider a planar dielectric slab waveguide with permittivity $\epsilon(t) = b + V p(t)$ ($b, V > 0$) expressed in the integrated physical coordinate $dx = dt/p(t)$ on a bounded open interval $I$, where $p \in C^2(\overline{I})$ is strictly positive on $I$, has simple zeros at both endpoints, and satisfies $p'' \le 0$ (physical $\log p(t(x))$ concavity). Letting $0 = T_0 < T_1 < T_2 < \dots$ denote the natural eigenvalues of $-(p H')' = T H$ in $L^2(I, dt)$, we establish that the transverse magnetic (TM) depth cutoffs $C_n$ strictly interlace the transverse electric (TE) cutoffs across every mode index and produce an exact $\{0, 1\}$ mode-count excess law.

## Main results

- **All-index cutoff interlacing.** For every $n \ge 1$, the $n$-th positive eigenvalue $M_n(V)$ of the transformed TM flux operator $-(\epsilon F')' = \mu (\epsilon/p) F$ ($F = p H'/\epsilon \in H_0^1(I)$) is strictly decreasing in $V$, satisfies $M_n(0) = T_n$ and $M_n(V) > T_{n-1}$ for all $V > 0$, and determines a unique TM depth cutoff $C_n \in (T_{n-1}, T_n)$ solving $M_n(C_n) = C_n$ (with $C_0 = 0$).
- **Exact mode-count excess.** Counting bound states strictly below the continuum threshold ($\lambda < 0$), $N_{\mathrm{TE}}(V) = \#\{n \ge 0 : T_n < V\}$ and $N_{\mathrm{TM}}(V) = \#\{n \ge 0 : C_n < V\}$, so $N_{\mathrm{TM}}(V) - N_{\mathrm{TE}}(V) = 1$ on $\bigcup_{n \ge 1} (C_n, T_n]$ and $0$ elsewhere.
- **Opposite fundamental ordering.** For even $p$ on a centered interval, the fundamental guided energies obey $\lambda_{\mathrm{TE},0} < \lambda_{\mathrm{TM},0} < 0$ for every $V > 0$.
- **Exact symmetric and asymmetric certificates.** For the $\mathrm{sech}^2$ Epstein profile $p(t) = 1 - t^2$ with $b = 1$, $T_n = n(n+1)$ and $1 < C_1 < 8/5$. For the asymmetric family $\epsilon(t) = 2 + 2(1 - t^2) + A t$ ($0 \le A < 2$), TM exhibits a single disappearance threshold $1 < A_c^{\mathrm{TM}} \le 1.9 < 2 = A_c^{\mathrm{TE}}$, certified at $A = 19/10$ by an explicit degree-5 supersolution polynomial.

## Contents

| Path | What it is |
|:--|:--|
| `paper.md`, `graded-slab-tm-te-flux-interlacing.pdf` | the research paper |
| `intro/intro.md`, `intro/intro.pdf` | an introduction for non-specialists |
| `lean/` | Lean 4 project on Mathlib v4.36.0 plus `Challenge.lean` |
| `code/` | zero-libm C99 interval certifier, Python checks, and figure script |
| `figures/` | the three figures, as PDF and PNG |
| `results/` | archived outputs of checks, Lean build, C99 parity, and checksums |
| `PROVENANCE.md` | how the paper was made and what has not been done |

## Verification

```
pip install -r code/requirements.txt
make check      # SymPy, Legendre-Galerkin, and adaptive RK5(4) checks
make c99        # zero-libm C99 interval certifier (-O0 == -O2 == UBSan)
make figures    # redraws the figures
make pdf        # needs pandoc and xelatex
make lean       # needs elan; builds DielectricFlux and runs leanchecker
```

The Lean 4 project builds with zero `sorry` and standard axioms only, verifying the flux-potential monotonicity, dimension obstruction, antitone cutoff crossing, exact excess indexing, and asymmetric supersolution polynomial positivity used in the proof. The Sturm-Liouville domain, Hardy comparison, drift ordering, and supersolution PDE steps are proved analytically in the paper. The C99 and Python checks verify finite cases and do not replace the analytic proofs.

## Cite as

Michaël Perreault, *All-Index Integrated-Coordinate Dielectric Flux Interlacing and Mode-Count Excess for Concave Graded Slab Waveguides*, research paper, version 1.0.1, 2026. See `CITATION.cff`.

## Licenses

The text and figures are licensed under CC BY 4.0 (`LICENSE-paper.md`). The code and the Lean project are licensed under the MIT License (`LICENSE`).
