---
title: "All-Index Integrated-Coordinate Dielectric Flux Interlacing and Mode-Count Excess for Concave Graded Slab Waveguides"
description: "For concave graded-index dielectric slab waveguides in integrated coordinates dt/dx = p(t) with eps(t) = b + V p(t), the TM depth cutoffs C_n strictly interlace the TE cutoffs T_n across every mode index n >= 1, giving an exact {0, 1} mode-count excess, even-profile fundamental ordering, and certified symmetric and asymmetric bounds."
author: "Michaël Perreault"
date: "2026-12-31"
format: "article"
mainfont: "Latin Modern Roman"
mainfontoptions: "SmallCapsFont=Latin Modern Roman Caps"
sansfont: "Latin Modern Sans"
monofont: "Latin Modern Mono"
greekfont: "cmunrm.otf"
greekfontoptions: "BoldFont=cmunbx.otf,ItalicFont=cmunti.otf,BoldItalicFont=cmunbi.otf"
toc: false
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header-includes:
  - |
    ```{=latex}
    \usepackage{float}\floatplacement{figure}{H}
    \usepackage{needspace}
    \numberwithin{theorem}{section}\numberwithin{lemma}{section}
    \makeatletter\AtBeginDocument{\let\c@corollary\c@theorem\let\thecorollary\thetheorem}\makeatother
    ```
header_title: "All-index dielectric flux interlacing"
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** We determine the exact polarization cutoff ordering and guided-mode excess for planar graded-index dielectric slab waveguides with permittivity $\epsilon(t) = b + V p(t)$ ($b, V > 0$, frequency scale $k_0 = 1$) parametrized in the integrated coordinate $dt/dx = p(t)$ on a bounded open interval $I$, where $p \in C^2(\overline{I})$ is positive on $I$, has simple zeros at both endpoints, and satisfies $p'' \le 0$ (physical log-concavity $(\log p(t(x)))'' = p(t) p''(t) \le 0$). Letting $0 = T_0 < T_1 < T_2 < \dots$ be the natural eigenvalues of $-(p H')' = T H$ in $L^2(I, dt)$, we prove that the positive eigenvalues $M_n(V)$ ($n \ge 1$) of the transformed transverse magnetic (TM) flux problem $-(\epsilon F')' = \mu (\epsilon/p) F$ ($F = p H'/\epsilon \in H_0^1(I)$) decrease strictly in $V$, obey $M_n(0) = T_n$ and $M_n(V) > T_{n-1}$ for all $V > 0$, and determine unique TM depth cutoffs $C_0 = 0$ and $T_{n-1} < C_n < T_n$ for every $n \ge 1$. Counting bound states strictly below the continuum threshold ($\lambda < 0$) yields $N_{\mathrm{TE}}(V) = \#\{n \ge 0 : T_n < V\}$, $N_{\mathrm{TM}}(V) = \#\{n \ge 0 : C_n < V\}$, and the exact excess $N_{\mathrm{TM}}(V) - N_{\mathrm{TE}}(V) = 1$ on $\bigcup_{n \ge 1} (C_n, T_n]$ and $0$ elsewhere. For even $p$ on a centered interval, physical flux drift proves the opposite fundamental energy ordering $\lambda_{\mathrm{TE},0} < \lambda_{\mathrm{TM},0} < 0$ for all $V > 0$. Explicit rational and polynomial certificates establish $T_n = n(n+1)$ and $1 < C_1 < 8/5$ for the $\mathrm{sech}^2$ Epstein slab ($p(t) = 1 - t^2$, $b = 1$) and the single TM disappearance threshold $1 < A_c^{\mathrm{TM}} \le 1.9 < 2 = A_c^{\mathrm{TE}}$ for the asymmetric profile $\epsilon(t) = 2 + 2(1 - t^2) + A t$. Core inequalities and the degree-5 asymmetric certificate are proved in Lean 4 (`lean/DielectricFlux/Basic.lean`) on Mathlib v4.36.0 with zero `sorry` and standard axioms only, alongside a zero-libm C99 interval certifier and SymPy/Legendre-Galerkin/RK5(4) checks.

**Keywords.** graded-index slab waveguide, transverse magnetic modes, transverse electric modes, Sturm-Liouville theory, spectral interlacing, cutoff thresholds, supersolution certificate.

**MSC 2020.** 34L15 (primary); 34B24, 78A50, 35P15 (secondary).

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822567](https://doi.org/10.5281/zenodo.25822567). Preprint. CC BY 4.0.*

```{=latex}
\newtheorem{proposition}[theorem]{Proposition}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}
```

# Introduction {#sec.intro}

## Polarization cutoff interlacing in graded-index slabs {#sec.question}

Consider monochromatic electromagnetic waves propagating along a planar inhomogeneous dielectric slab whose relative permittivity $\epsilon(x) > 0$ varies smoothly in the transverse direction $x \in \mathbb{R}$ and approaches a constant cladding permittivity $b > 0$ as $x \to \pm\infty$. Scaling the free-space wavenumber to $k_0 = 1$ and separating longitudinal propagation $\exp(i \beta z)$ with shifted spectral parameter $\lambda := b - \beta^2$, the transverse electric (TE) electric field and transverse magnetic (TM) magnetic field $H(x)$ satisfy the respective self-adjoint eigenvalue problems on $\mathbb{R}$:
$$-H'' - (\epsilon(x) - b) H = \lambda H \quad (\text{TE}), \qquad -\left(\frac{H'}{\epsilon(x)}\right)' - \left(1 - \frac{b}{\epsilon(x)}\right) H = \frac{\lambda}{\epsilon(x)} H \quad (\text{TM}), \tag{1}$$
where guided modes correspond to eigenvalues $\lambda < 0$ strictly below the radiation continuum $[0, \infty)$ (equivalently $\beta^2 > b$). Because the TM operator incorporates the variable diffusivity $1/\epsilon(x)$ and an effective gradient drift $+(\epsilon'/\epsilon) H'$ when expanded in $x$ (specifically, $-H'' + (\epsilon'/\epsilon) H' - (\epsilon - b) H = \lambda H$), comparing TE and TM spectra across arbitrary mode indices and asymmetric profiles cannot be reduced to a naive pointwise potential inequality.

Classical treatments of graded-index optical waveguides solve specific symmetric profiles explicitly. In particular, van Duin [vD81] (Chapter 4, Table 4.1) and van Duin, Boersma, and Sluijter [vDBS86] analyzed TM modes in the symmetric Epstein waveguide via Heun functions and paired eigenvalue bounds; Table 4.1 of [vD81] explicitly records that the tabulated TE-minus-TM eigenvalue difference changes sign across mode indices (from $+0.142$ at index $0$ to $-0.012$ at index $3$ and $-0.013$ at index $4$). Kotlyar, Kovalev, Triandafilov, and Nalimov [KKTN10] also studied analytical TE and TM modes in planar hyperbolic-secant waveguides. We make no claim to first observing higher-mode TE/TM ordering reversal on symmetric Epstein profiles. Rather, paired eigenvalue differences at fixed refractive index contrast do not determine the universal all-index cutoff ordering across general (including nonsymmetric) concave profiles or count the resulting mode-count excess at the continuum edge.

A literature audit on 30 December 2026 across OpenAlex, Crossref, Zenodo, GitHub, Hexagon, and the static Lean Zulip archive through 25 October 2026 (note that automated arXiv API queries timed out or returned HTTP 429 and MathSciNet, zbMATH, and Google Scholar were not queried), together with inspection of [vD81], [vDBS86], and [KKTN10], found no prior proof of the general concave integrated-coordinate all-index cutoff interlacing theorem $T_{n-1} < C_n < T_n$, the exact $\{0, 1\}$ TM-to-TE bound-state excess law, or the certified asymmetric disappearance threshold established below.

## Main results {#sec.results}

Let $I = (t_-, t_+) \subset \mathbb{R}$ be a bounded open interval and let $p \in C^2(\overline{I})$ satisfy:
$$p(t) > 0 \text{ on } I, \qquad p(t_\pm) = 0, \qquad p'(t_-) > 0 > p'(t_+), \qquad p''(t) \le 0 \text{ on } I. \tag{2}$$
Because $\int_{t_0}^t ds/p(s)$ diverges logarithmically at both endpoints $t_\pm$, the ordinary differential equation $dt/dx = p(t)$ maps $x \in \mathbb{R}$ diffeomorphically onto $t \in I$. In physical space, the concavity condition $p''(t) \le 0$ is precisely log-concavity of the excess profile:
$$\frac{d^2}{dx^2} \log p(t(x)) = p(t) p''(t) \le 0. \tag{3}$$
For cladding permittivity $b > 0$ and dielectric contrast $V > 0$, set $\epsilon(t) := b + V p(t)$. Denote by $0 = T_0 < T_1 < T_2 < \dots \to \infty$ the simple natural eigenvalues of the self-adjoint operator associated with the quadratic form $\int_I p(t) H'(t)^2\,dt$ on the form domain $\mathcal{H} := H^1(I, p\,dt) \cap L^2(I, dt)$:
$$-(p(t) H')' = T H(t) \quad \text{on } I, \qquad H \in \mathcal{D}_{\mathrm{TE}} := \{H \in \mathcal{H} : -(p H')' \in L^2(I, dt)\}, \tag{4}$$
with $T_0 = 0$ corresponding to the constant mode $H_0 \equiv 1$. Let $N_{\mathrm{TE}}(V)$ and $N_{\mathrm{TM}}(V)$ count the $L^2(\mathbb{R}, dx)$ guided eigenvalues $\lambda < 0$ (strictly below the continuum threshold $0$, excluding threshold bounded resonances) of the TE and TM problems in (1).

```{=latex}
\begin{theorem}[All-index cutoff interlacing]\label{thm:interlacing}
Assume (2) and fix $b > 0$. For every $n \ge 1$ and $V > 0$, the $n$-th positive eigenvalue $\mu = M_n(V)$ of the Dirichlet flux problem
\[-(\epsilon(t) F')' = \mu \frac{\epsilon(t)}{p(t)} F(t) \quad \text{on } I, \qquad F \in H_0^1(I), \tag{5}\]
is simple, continuous and strictly decreasing in $V > 0$, satisfies $M_n(0) = T_n$ and $M_n(V) > T_{n-1}$ for all $V > 0$, and possesses a unique depth cutoff $C_n \in (T_{n-1}, T_n)$ solving $M_n(C_n) = C_n$ (with $C_0 := 0$). Moreover, $M_n(V) < V$ if and only if $V > C_n$, and $M_n(V) = V$ if and only if $V = C_n$.
\end{theorem}
```

<!-- statement
id: thm.interlacing
label: PROVED
-->

Because $T_{n-1} < C_n < T_n$ holds for every $n \ge 1$ without requiring symmetry of $p$, the TM cutoffs strictly lead the TE cutoffs by less than one spectral index everywhere.

```{=latex}
\begin{theorem}[Exact $\{0, 1\}$ mode-count excess]\label{thm:excess}
Under (2) and $b > 0$, for every $V > 0$ the strict bound-state counts below $\lambda = 0$ are given by
\[N_{\mathrm{TE}}(V) = \#\{n \ge 0 : T_n < V\}, \qquad N_{\mathrm{TM}}(V) = \#\{n \ge 0 : C_n < V\},\]
with threshold bounded resonances at $V = T_n$ or $V = C_n$ excluded from $L^2(\mathbb{R}, dx)$. Consequently,
\[N_{\mathrm{TM}}(V) - N_{\mathrm{TE}}(V) = \begin{cases} 1, & V \in \bigcup_{n \ge 1} (C_n, T_n], \\ 0, & \text{otherwise.} \end{cases}\]
\end{theorem}
```

<!-- statement
id: thm.excess
label: PROVED
-->

Even though TM always leads TE in cutoff count ($N_{\mathrm{TM}}(V) \ge N_{\mathrm{TE}}(V)$) and higher-mode eigenvalues reverse order at large $V$ in symmetric Epstein slabs [vD81, vDBS86], the fundamental mode energy obeys the opposite strict inequality whenever $p$ is symmetric.

```{=latex}
\begin{theorem}[Opposite fundamental ordering and explicit certificates]\label{thm:certs}
Assume (2).
\begin{enumerate}[label=(\arabic*)]
\item \emph{(Fundamental ordering.)} If $I = (-a, a)$ is centered and $p$ is even, then the fundamental guided energies satisfy $\lambda_{\mathrm{TE},0}(V) < \lambda_{\mathrm{TM},0}(V) < 0$ for every $b > 0$ and every $V > 0$.
\item \emph{(Symmetric $\mathrm{sech}^2$ bracket.)} For $p(t) = 1 - t^2$ on $I = (-1, 1)$ (corresponding to $\epsilon(x) = b + V\,\mathrm{sech}^2 x$) and $b = 1$, the TE cutoffs are $T_n = n(n+1)$ and the first TM cutoff obeys $1 < C_1 < 8/5$ (so even at $V = 2$ one has $N_{\mathrm{TM}}(2) = 2$ and $N_{\mathrm{TE}}(2) = 1$).
\item \emph{(Asymmetric disappearance threshold.)} For the asymmetric permittivity family $\epsilon(t) = 2 + 2(1 - t^2) + A t$ on $I = (-1, 1)$ ($0 \le A < 2$, cladding levels $\epsilon(-1) = 2 - A$ and $\epsilon(1) = 2 + A$), TE disappears at $A_c^{\mathrm{TE}} = 2$, whereas TM has a single disappearance threshold $A_c^{\mathrm{TM}}$ satisfying $1 < A_c^{\mathrm{TM}} \le 1.9 < 2 = A_c^{\mathrm{TE}}$.
\end{enumerate}
\end{theorem}
```

<!-- statement
id: thm.certs
label: PROVED
-->

Figure \ref{fig:flux_interlacing} illustrates the strict decrease of the flux eigenvalues $M_n(V)$ and the resulting interlacing $T_{n-1} < C_n < T_n$ for both the symmetric profile $p(t) = 1 - t^2$ and the nonsymmetric concave profile $p(t) = (1 - t^2)(1 + t/4)$.

![Flux eigenvalues $M_n(V)$ ($n = 1, 2, 3, 4$) solving (5) at $b = 1$ for (a) the symmetric profile $p(t) = 1 - t^2$ ($T_n = n(n+1)$) and (b) the nonsymmetric profile $p(t) = (1 - t^2)(1 + t/4)$ ($p''(t) = -2 - 3t/2 \le -1/2 < 0$). Horizontal dotted lines mark $T_{n-1}$; intersections with the diagonal $\mu = V$ occur uniquely at $C_n \in (T_{n-1}, T_n)$.\label{fig:flux_interlacing}](figures/fig1_flux_interlacing.png){width=98%}

<!-- audio-description
Figure 1 displays two side-by-side panels plotting flux eigenvalues M_1 through M_4 against contrast V from 0 to 21. In panel (a) for symmetric p(t) = 1 - t^2, each M_n starts at T_n = 2, 6, 12, 20 at V = 0, decreases monotonically above the dotted line T_{n-1} = 0, 2, 6, 12, and crosses the dash-dotted line mu = V once at C_1 = 1.416, C_2 = 4.857, C_3 = 10.314, and C_4 = 17.781. In panel (b) for nonsymmetric p(t) = (1 - t^2)(1 + t/4), each M_n starts at T_n = 1.962, 5.864, 11.720, 19.529, decreases monotonically above T_{n-1}, and crosses mu = V uniquely at C_1 = 1.403, C_2 = 4.770, C_3 = 10.106, and C_4 = 17.404.
-->

The remainder of the paper establishes these theorems in four self-contained stages: Section \ref{sec.form} constructs the weighted form core and links bound-state counts to sign forms; Section \ref{sec.flux} derives the flux transformation, monotonicity, and Hardy lower bound; Section \ref{sec.ordering_certs} proves the fundamental ordering and explicit certificates; and Section \ref{sec.checks} summarizes the Lean 4 formalization and numerical cross-checks.

# Sign forms, compact core, and essential threshold {#sec.form}

Under the change of variable $dx = dt/p(t)$ ($t \in I = (t_-, t_+)$), we have $d/dx = p(t)\,d/dt$ and $L^2(\mathbb{R}, dx) = L^2(I, dt/p(t))$. For any $H \in C_c^\infty(I)$ and $\lambda = 0$, the physical TE and TM Rayleigh numerators transform identically into the quadratic sign forms
$$\mathcal{Q}_{\mathrm{TE}}[H] := \int_I \big(p(t) H'(t)^2 - V H(t)^2\big)\,dt, \qquad \mathcal{Q}_{\mathrm{TM},V}[H] := \int_I \frac{p(t) H'(t)^2 - V H(t)^2}{\epsilon(t)}\,dt, \tag{6}$$
where $\epsilon(t) = b + V p(t) \in [b, b + V \max_{\overline{I}} p]$. Notice that the natural weighted Sobolev space $\mathcal{H} := H^1(I, p\,dt) \cap L^2(I, dt)$ is independent of $V$ and coincides with the form domain of the natural operator (4), while $0 < b \le \epsilon(t) \le b + V \|p\|_\infty$ makes the norms $(\int_I (p H'^2 + H^2)\,dt)^{1/2}$ and $(\int_I (p H'^2 + H^2)/\epsilon\,dt)^{1/2}$ equivalent on $\mathcal{H}$.

```{=latex}
\begin{lemma}[Logarithmic cutoff core and compact embedding]\label{lem:core}
Assume (2). Then $C_c^\infty(I)$ is dense in $\mathcal{H}$, and the embedding $\mathcal{H} \hookrightarrow L^2(I, dt)$ is compact.
\end{lemma}
```

<!-- statement
id: lem.core
label: PROVED
-->

*Proof of Lemma \ref{lem:core}.* After an affine change of $t$-coordinate we may assume $I = (-1, 1)$. Because $p \in C^2([-1, 1])$ is positive on $(-1, 1)$ with simple zeros at $\pm 1$, there exist constants $0 < c_1 \le c_2$ such that $c_1 (1 - t^2) \le p(t) \le c_2 (1 - t^2)$ on $[-1, 1]$. For density of $C_c^\infty(-1, 1)$ in $\mathcal{H}$, first note that any $H \in \mathcal{H}$ satisfies $H \in H_{\mathrm{loc}}^1(-1, 1)$ and can be truncated to bounded functions $H_M := \max(-M, \min(M, H)) \to H$ in $\mathcal{H}$ by dominated convergence. For bounded $H \in \mathcal{H}$ and $\delta \in (0, 1/4)$, define the continuous piecewise logarithmic cutoff $\chi_\delta(t)$ equal to $1$ on $[-(1 - \delta), 1 - \delta]$, $0$ outside $[-(1 - \delta^2), 1 - \delta^2]$, and linear in $\log(1 - |t|)$ on the two collars:
$$\chi_\delta(t) := \frac{\log\frac{1 - |t|}{\delta^2}}{\log(1/\delta)} \qquad (\delta^2 \le 1 - |t| \le \delta).$$
On these collars, $|\chi_\delta'(t)| = (\log(1/\delta))^{-1} (1 - |t|)^{-1}$, so
$$\int_{\delta^2 \le 1 - |t| \le \delta} p(t) |\chi_\delta'(t)|^2 H(t)^2\,dt \le \frac{4 c_2 \|H\|_\infty^2}{(\log(1/\delta))^2} \int_{\delta^2}^\delta \frac{ds}{s} = \frac{4 c_2 \|H\|_\infty^2}{\log(1/\delta)} \to 0 \quad (\delta \to 0^+).$$
Since $\chi_\delta H$ is compactly supported in $(-1, 1)$ and belongs to $H^1(-1, 1)$, standard mollification yields $C_c^\infty(-1, 1)$ approximations in $\mathcal{H}$. For compactness, the equivalence $c_1 (1 - t^2) \le p(t) \le c_2 (1 - t^2)$ identifies $\mathcal{H}$ topologically with the Legendre Sobolev space $\{u : \int_{-1}^1 ((1-t^2)u'^2 + u^2)\,dt < \infty\}$, whose compact embedding into $L^2(-1, 1)$ follows directly from its complete orthonormal Legendre basis $\{P_n\}_{n \ge 0}$ with eigenvalues $n(n+1) + 1 \to \infty$. $\square$

We next link the negative Morse index of the sign forms (6) on $\mathcal{H}$ to the $L^2(\mathbb{R}, dx)$ bound-state counts $N_{\mathrm{TE}}(V)$ and $N_{\mathrm{TM}}(V)$ strictly below $\lambda = 0$.

```{=latex}
\begin{lemma}[Essential threshold, sign-form equivalence, and resonance exclusion]\label{lem:sign_index}
Assume (2) and $b, V > 0$. In physical coordinates $x \in \mathbb{R}$, both operators in (1) have essential spectrum $[0, \infty)$. Moreover:
\begin{enumerate}[label=(\arabic*)]
\item The strict bound-state counts $N_{\mathrm{TE}}(V)$ and $N_{\mathrm{TM}}(V)$ below $\lambda = 0$ equal the maximal dimensions of subspaces of $\mathcal{H}$ on which $\mathcal{Q}_{\mathrm{TE}}$ and $\mathcal{Q}_{\mathrm{TM},V}$, respectively, are strictly negative.
\item Any bounded solution $H \in \mathcal{H}$ of $\mathcal{Q}_{\mathrm{TE}}[H, \varphi] = 0$ or $\mathcal{Q}_{\mathrm{TM},V}[H, \varphi] = 0$ for all $\varphi \in \mathcal{H}$ (in particular, $H_0 \equiv 1$ at $V = 0$ or a natural threshold mode at $V = T_n$ or $V = C_n$) fails to lie in $L^2(\mathbb{R}, dx)$ unless $H \equiv 0$.
\end{enumerate}
\end{lemma}
```

<!-- statement
id: lem.sign_index
label: PROVED
-->

*Proof of Lemma \ref{lem:sign_index}.* Because $p(t_\pm) = 0$ with $p'(t_-) > 0 > p'(t_+)$, solving $dt/dx = p(t)$ gives exponential decay $p(t(x)) = O(e^{-\kappa_\pm |x|})$ as $x \to \pm\infty$ with $\kappa_\pm := |p'(t_\pm)| > 0$. Thus $\epsilon(x) - b = V p(t(x))$ and its first two $x$-derivatives decay exponentially as $|x| \to \infty$. Writing the TM problem via Liouville substitution $\psi := \epsilon^{-1/2} H$ gives $-\psi'' + U_{\mathrm{TM}}(x) \psi = \lambda \psi$ in $L^2(\mathbb{R}, dx)$, where
$$U_{\mathrm{TM}}(x) = -\frac{\epsilon''}{2\epsilon} + \frac{3 (\epsilon')^2}{4\epsilon^2} - (\epsilon - b) \to 0 \quad (|x| \to \infty)$$
exponentially, and TE already has potential $U_{\mathrm{TE}}(x) = -(\epsilon(x) - b) \to 0$. By Weyl's essential spectrum theorem, $\sigma_{\mathrm{ess}} = [0, \infty)$ for both operators.

For (1), because $t \leftrightarrow x$ is a $C^2$ diffeomorphism on compact subintervals, compactly supported $H^1$ functions in $x$, $H_c^1(\mathbb{R})$, correspond bijectively to $H_c^1(I)$, on which the physical Rayleigh numerators at $\lambda = 0$ agree identically with $\mathcal{Q}_{\mathrm{TE}}$ and $\mathcal{Q}_{\mathrm{TM},V}$ in (6). Because $H_c^1(\mathbb{R})$ is dense in $H^1(\mathbb{R}, dx)$ and $H_c^1(I)$ is dense in $\mathcal{H}$ by Lemma \ref{lem:core}, approximating any finite-dimensional subspace on which the form is strictly negative preserves strict negativity of its finite Gram matrix in both spaces. Hence the maximal dimension of a strictly negative subspace on $H^1(\mathbb{R}, dx)$ (which equals the number of eigenvalues strictly below $\sigma_{\mathrm{ess}} = [0, \infty)$ by min-max) equals the maximal negative-subspace dimension on $\mathcal{H}$.

For (2), let $H \in \mathcal{H}$ be any weak solution of $-(p H'/a)' = \nu H/a$ in the operator domain (with $a \equiv 1$ for TE or $a = \epsilon$ for TM, and $\nu \ge 0$), and define the flux $F := p H'/a$. Then $F' = -\nu H/a \in L^2(I, dt)$ and $\int_I F^2/p\,dt = \int_I p (H'/a)^2\,dt < \infty$, so $F \in H^1(I)$ is continuous on $\overline{I}$ and must satisfy $F(t_\pm) = 0$ (otherwise $\int_I F^2/p\,dt = \infty$ at the simple zeros of $p$). Integrating $F'$ from either endpoint at distance $s = \mathrm{dist}(t, \partial I)$ gives $|F(t)| \le \sqrt{s}\,\|F'\|_{L^2(I)}$, whence $|H'(t)| = a(t)|F(t)|/p(t) = O(s^{-1/2}) \in L^1(I)$ and therefore $H \in W^{1,1}(I) \subset C(\overline{I})$. Moreover, if $H(t_+) = 0$ (or symmetrically $H(t_-) = 0$), then on a collar $[t_+ - s, t_+]$ where $p(t) \ge c_1 (t_+ - t)$, integrating $(p H'/a)' = -\nu H/a$ gives $|F(t)| \le C (t_+ - t) \|H\|_{L^\infty([t_+ - s, t_+])}$, so $|H'(t)| \le C_1 \|H\|_{L^\infty([t_+ - s, t_+])}$ and reintegration from $t_+$ yields $\|H\|_{L^\infty([t_+ - s, t_+])} \le C_1 s \|H\|_{L^\infty([t_+ - s, t_+])}$. Choosing $s < 1/C_1$ forces $H \equiv 0$ on the collar and hence $H \equiv 0$ on $I$ by interior second-order ODE uniqueness. In particular, every eigenvalue of (4) or (7) is simple (if two eigenfunctions share $\nu$, a nontrivial combination vanishes at $t_+$), and every nontrivial threshold solution $H \in \mathcal{H}$ satisfies $H(t_\pm) \neq 0$, giving $\int_{\mathbb{R}} H(t(x))^2\,dx = \int_I H(t)^2/p(t)\,dt = \infty$ and excluding it from $L^2(\mathbb{R}, dx)$. $\square$

In particular, since Lemma \ref{lem:core} embeds $\mathcal{H}$ compactly into $L^2(I, dt)$, the natural TE quotient $\int_I p H'^2\,dt / \int_I H^2\,dt$ has discrete spectrum $0 = T_0 < T_1 < T_2 < \dots$, so $\mathcal{Q}_{\mathrm{TE}}$ has negative index $\#\{n \ge 0 : T_n < V\}$, proving the $N_{\mathrm{TE}}(V)$ formula in Theorem \ref{thm:excess}.

# The flux transformation and all-index interlacing {#sec.flux}

Fix $V > 0$ and consider the natural TM eigenvalue problem in $\mathcal{H}$:
$$-\left(\frac{p(t) H'(t)}{\epsilon(t)}\right)' = \mu \frac{H(t)}{\epsilon(t)} \quad \text{on } I, \qquad H \in \mathcal{H}. \tag{7}$$
By Lemma \ref{lem:core} and $b \le \epsilon(t) \le b + V \|p\|_\infty$, (7) has compact resolvent in $L^2(I, dt/\epsilon(t))$ with simple eigenvalues $0 = \mu_0(V) < \mu_1(V) < \mu_2(V) < \dots \to \infty$, where $\mu_0(V) = 0$ corresponds to the constant mode $H \equiv 1$. Because $\mathcal{Q}_{\mathrm{TM},V}[H] = \int_I p H'^2/\epsilon\,dt - V \int_I H^2/\epsilon\,dt$, the maximal dimension of a strictly negative subspace for $\mathcal{Q}_{\mathrm{TM},V}$ equals $\#\{n \ge 0 : \mu_n(V) < V\}$.

```{=latex}
\begin{lemma}[Flux transformation removing the zero mode]\label{lem:flux_map}
Assume (2) and $b, V > 0$. The map $H \mapsto F := p H'/\epsilon$ gives a linear bijection from the positive-eigenvalue eigenspaces $\mu > 0$ of (7) onto the eigenspaces of the Dirichlet flux problem (5), preserving each eigenvalue $\mu_n(V) = M_n(V)$ for all $n \ge 1$. Moreover, $M_n(V)$ is the $n$-th Courant-Fischer min-max value of the Liouville flux form
\[\mathcal{F}_V[G] := \int_I \big(G'(t)^2 + W_V(t) G(t)^2\big)\,dt, \qquad W_V(t) := \frac{V p''(t)}{2\epsilon(t)} - \frac{V^2 (p'(t))^2}{4\epsilon(t)^2}, \tag{8}\]
normalized by $\int_I G(t)^2 / p(t)\,dt = 1$ over $G \in H_0^1(I)$ (for which $\int_I G^2/p\,dt < \infty$ by Hardy's inequality at the simple zeros of $p$).
\end{lemma}
```

<!-- statement
id: lem.flux_map
label: PROVED
-->

*Proof of Lemma \ref{lem:flux_map}.* First observe that if $G \in H_0^1(I)$, then $G(t_\pm) = 0$ and $p(t) \ge c_1 (t - t_-)(t_+ - t)$ on $I$, so Hardy's inequality on each half of $I$ yields $\int_I G(t)^2 / p(t)\,dt \le C \int_I G'(t)^2\,dt < \infty$. Because $\epsilon \in C^2(\overline{I})$ is strictly positive ($\epsilon \ge b > 0$), $F \in H_0^1(I)$ if and only if $G := \sqrt{\epsilon} F \in H_0^1(I)$.

Now let $H \in \mathcal{H}$ satisfy (7) with $\mu > 0$, and put $F := p H' / \epsilon$. By (7), $F' = -\mu H / \epsilon \in L^2(I, dt)$, and $p H'^2/\epsilon = \epsilon F^2 / p$ has finite integral on $I$, so $F \in H^1(I)$ and $\int_I F^2/p\,dt < \infty$. Because $\int_I F^2 / (t_+ - t)\,dt < \infty$ near $t_+$, any nonzero limit $\lim_{t \to t_+^-} F(t)$ would violate integrability of $F^2/p$; hence $F(t_\pm) = 0$, so $F \in H_0^1(I)$. Differentiating $\epsilon F' = -\mu H$ gives
$$-(\epsilon F')' = \mu H' = \mu \frac{\epsilon}{p} F,$$
which is (5), and $F \not\equiv 0$ since $H$ is nonconstant ($\mu > 0$). Conversely, if $F \in H_0^1(I)$ solves (5) with $\mu > 0$, define $H := -\epsilon F'/\mu$. From (5), $\epsilon F' \in H^1(I)$, so $H \in H^1(I)$ with $H' = -(\epsilon F')'/\mu = (\epsilon/p) F$, meaning $p H'/\epsilon = F$. Then $\int_I p H'^2/\epsilon\,dt = \int_I (\epsilon/p) F^2\,dt < \infty$ (so $H \in \mathcal{H}$) and $-(p H'/\epsilon)' = -F' = \mu H/\epsilon$, recovering (7). Because $H \equiv 1$ lies in the kernel of $H \mapsto p H'/\epsilon$ and has $\mu_0 = 0$, the positive eigenvalues match one-for-one: $\mu_n(V) = M_n(V)$ for every $n \ge 1$.

Finally, substituting $F = \epsilon^{-1/2} G$ for $G \in H_0^1(I)$ and integrating by parts the cross term $-\int_I (\epsilon'/\epsilon) G G'\,dt = \frac{1}{2} \int_I (\epsilon'/\epsilon)' G^2\,dt$ (boundary terms vanish since $G \in H_0^1(I)$ and $\epsilon \in C^2(\overline{I})$ with $\epsilon \ge b$) gives
$$\int_I \epsilon(t) F'(t)^2\,dt = \int_I \left(G'(t)^2 + \left(\frac{\epsilon''(t)}{2\epsilon(t)} - \frac{(\epsilon'(t))^2}{4\epsilon(t)^2}\right) G(t)^2\right)\,dt = \mathcal{F}_V[G],$$
since $\epsilon' = V p'$ and $\epsilon'' = V p''$, while $\int_I (\epsilon/p) F^2\,dt = \int_I G^2 / p\,dt$. Because $H_0^1(I) \hookrightarrow L^2(I, dt/p)$ is compact (by Hardy's inequality at $\partial I$ combined with Rellich compactness on interior subintervals), the Courant-Fischer min-max characterization holds directly for $\mathcal{F}_V[G] / \int_I (G^2/p)\,dt$ on $H_0^1(I)$. $\square$

We now establish monotonicity of $M_n(V)$ in $V$ and the uniform lower bound $M_n(V) > T_{n-1}$.

```{=latex}
\begin{lemma}[Strict decrease and Hardy lower bound]\label{lem:monotone_lower}
Assume (2) and $b > 0$, and fix $n \ge 1$. Then:
\begin{enumerate}[label=(\arabic*)]
\item $M_n(V)$ is continuous on $[0, \infty)$ with $M_n(0) = T_n$, and strictly decreases for $V \ge 0$.
\item For every $V > 0$, $M_n(V) > T_{n-1}$.
\end{enumerate}
\end{lemma}
```

<!-- statement
id: lem.monotone_lower
label: PROVED
-->

*Proof.* At $V = 0$, $\epsilon \equiv b$ cancels from (7), so $\mu_n(0) = T_n$ and hence $M_n(0) = T_n$. Write $z(t, V) := V / (b + V p(t)) \in [0, 1/p(t))$ and $W_V(t) = W(p'(t), p''(t), z(t, V))$, where $W(q, r, z) := z r / 2 - z^2 q^2 / 4$. Because $b > 0$ and $p(t) > 0$ on $I$, $z(t, V)$ is continuous and strictly increasing in $V \ge 0$ at every $t \in I$. Moreover, since $p \in C^2(\overline{I})$ is positive on $I$ with $p'(t_+) < 0$, there exists a connected open endpoint collar $U_+ \subset I$ abutting $t_+$ on which $p'(t) < 0$ everywhere, while $p''(t) \le 0$ throughout $I$. By the pointwise inequality `flux_order` (verified formally in `lean/DielectricFlux/Basic.lean`), for any $0 \le V_1 < V_2$ we have $W_{V_2}(t) \le W_{V_1}(t)$ everywhere on $I$ and $W_{V_2}(t) < W_{V_1}(t)$ strictly on $U_+$.

Let $G_1, \dots, G_n \in H_0^1(I)$ be orthonormal eigenfunctions of (8) at $V_1$ spanning the $n$-dimensional subspace $E_n := \mathrm{span}\{G_1, \dots, G_n\}$ on which $\mathcal{F}_{V_1}[G] \le M_n(V_1) \int_I (G^2/p)\,dt$. If some nonzero $G \in E_n$ vanished identically on $U_+$, then writing $G = \sum_{j=1}^n c_j G_j$ with distinct eigenvalues $\lambda_j = M_j(V_1)$ and applying $p \cdot L_{V_1}$ repeatedly on $U_+$ (where $L_{V_1} := -\frac{d^2}{dt^2} + W_{V_1}$ is regular on $U_+ \subset I$) gives $\sum_{j=1}^n c_j \lambda_j^k G_j \equiv 0$ on $U_+$ for $k = 0, \dots, n - 1$. Vandermonde invertibility forces $c_j G_j \equiv 0$ on $U_+$ for each $j$, and unique continuation for the regular second-order ODE $-G_j'' + (W_{V_1} - \lambda_j/p) G_j = 0$ on the connected open set $U_+ \subset I$ forces $c_j = 0$ for all $j$, a contradiction. Thus every nonzero $G \in E_n$ satisfies $\int_{U_+} G^2\,dt > 0$, whence $\mathcal{F}_{V_2}[G] < \mathcal{F}_{V_1}[G] \le M_n(V_1) \int_I (G^2/p)\,dt$ for all nonzero $G \in E_n$. Taking the maximum over the unit sphere of $E_n$ (compactness of the unit sphere in $n$ dimensions) gives $M_n(V_2) < M_n(V_1)$ by Courant-Fischer. Continuity of $M_n(V)$ on $[0, \infty)$ follows from uniform convergence of $W_V(t)$ on compact subsets of $I$ together with the uniform $p^{-1}$-form bound on $H_0^1(I)$ via Hardy's inequality: near $\partial I$, $|W_{V_2} - W_{V_1}| \le C |V_2 - V_1|$ uniformly on $\overline{I}$ because $p, p', p''$ are bounded on $\overline{I}$ and $\epsilon \ge b > 0$.

For (2), define the limiting potential on $I$:
$$W_\infty(t) := \frac{p''(t)}{2 p(t)} - \frac{(p'(t))^2}{4 p(t)^2} = W\left(p'(t), p''(t), \frac{1}{p(t)}\right). \tag{9}$$
For any compactly supported smooth function $G \in C_c^\infty(I)$, because $p \in C^2(\overline{I})$ is strictly positive on $I$, the quotient $u := G / \sqrt{p}$ belongs to $C_c^2(I)$ (precisely the regularity required for pointwise differentiation in (10)). Direct differentiation gives $G' = \sqrt{p}\,u' + \frac{p'}{2\sqrt{p}} u$, and hence the exact identity
$$G'(t)^2 + W_\infty(t) G(t)^2 = p(t) u'(t)^2 + \frac{d}{dt}\left(\frac{p'(t)}{2} u(t)^2\right), \tag{10}$$
whose integral over $I$ equals $\int_I p(t) u'(t)^2\,dt$ since $u \in C_c^2(I)$. Because $z(t, V) = V/(b + V p(t)) < 1/p(t)$ on $I$ for every finite $V > 0$, `flux_order` yields $W_\infty(t) \le W_V(t)$ on $I$ with strict inequality $W_\infty(t) < W_V(t)$ on $U_+$. Let $G_1, \dots, G_n \in H_0^1(I)$ be the first $n$ eigenfunctions of (8) at $V > 0$, spanning $E_n$. Approximating each $G_j$ in $H_0^1(I)$ by $G_{j,k} \in C_c^\infty(I)$ requires passing to the limit carefully because $W_\infty(t)$ diverges as $-(p')^2 / (4 p^2)$ near $\partial I$. To carry out this passage cleanly, let $\Pi_{n-1} : \mathcal{H} \to \mathbb{R}^{n-1}$ map $u$ to its $L^2(I, dt)$-projections onto the first $n - 1$ natural eigenfunctions $H_0, \dots, H_{n-2}$ of (4) (note $n - 1 = 0$ for $n = 1$, where the kernel is all of $\mathcal{H}$). For any $G \in C_c^\infty(I)$, $u = G/\sqrt{p} \in C_c^2(I) \subset \mathcal{H}$, and whenever $\Pi_{n-1}(u) = 0$ we have $\int_I p u'^2\,dt \ge T_{n-1} \int_I u^2\,dt = T_{n-1} \int_I (G^2/p)\,dt$. Because $C_c^\infty(I)$ is dense in $H_0^1(I)$, we may approximate the orthonormal basis $\{G_1, \dots, G_n\}$ of $E_n$ in $H_0^1(I)$ by $G_{1,k}, \dots, G_{n,k} \in C_c^\infty(I)$. Notice that $W_\infty \le W_V$ everywhere and $W_V - W_\infty > 0$ on $U_+$: in fact, for fixed $V > 0$, near $\partial I$ one has $W_\infty(t) \sim -1/(4\,\mathrm{dist}(t, \partial I)^2)$ while $W_V(t) = O(1)$, so $G^2 (W_V - W_\infty) \ge 0$ is integrable on $I$ for every $G \in H_0^1(I)$ by Fatou's lemma and Hardy's inequality. Indeed, for any sequence $G^{(k)} \to G$ in $H_0^1(I)$ with $G^{(k)} \in C_c^\infty(I)$, setting $u^{(k)} = G^{(k)}/\sqrt{p} \in C_c^2(I)$ gives
$$\int_I p \left|(u^{(k)})'\right|^2\,dt + \int_I (W_V - W_\infty) \big(G^{(k)}\big)^2\,dt = \mathcal{F}_V[G^{(k)}] \to \mathcal{F}_V[G].$$
Because $u^{(k)} = G^{(k)}/\sqrt{p}$ converges in $L^2(I, dt)$ to $u := G/\sqrt{p}$ (by Hardy's inequality $\int_I |G^{(k)} - G|^2/p\,dt \le C \|G^{(k)} - G\|_{H_0^1}^2 \to 0$) and $\int_I p |(u^{(k)})'|^2\,dt \le \mathcal{F}_V[G^{(k)}]$ is uniformly bounded, $u \in \mathcal{H}$ with weak $\mathcal{H}$-convergence $u^{(k)} \rightharpoonup u$, and weak lower semicontinuity plus Fatou's lemma yield
$$\int_I p(t) u'(t)^2\,dt + \int_I \big(W_V(t) - W_\infty(t)\big) G(t)^2\,dt \le \mathcal{F}_V[G] \qquad (\forall G \in H_0^1(I)). \tag{11}$$
Applying Lean 4 theorem `index_obstruction` to $L : E_n \to \mathbb{R}^{n-1}$ defined by $L(G) := \Pi_{n-1}(G/\sqrt{p})$ and $Q(G) := \int_I p (G/\sqrt{p})'^2\,dt - T_{n-1} \int_I (G^2/p)\,dt$ (which is nonnegative on $\ker L$ by the variational characterization of $T_{n-1}$), there exists a nonzero $G_* \in E_n$ satisfying both $\Pi_{n-1}(G_*/\sqrt{p}) = 0$ and $\int_I p u_*'^2\,dt \ge T_{n-1} \int_I u_*^2\,dt = T_{n-1} \int_I (G_*^2/p)\,dt$, where $u_* := G_*/\sqrt{p} \in \mathcal{H} \setminus \{0\}$. Because $G_* \in E_n \setminus \{0\}$ cannot vanish on $U_+$ by the ODE continuation argument above, $\int_I (W_V - W_\infty) G_*^2\,dt \ge \int_{U_+} (W_V - W_\infty) G_*^2\,dt > 0$. Combining this with (11) gives
$$T_{n-1} \int_I \frac{G_*^2}{p}\,dt < \mathcal{F}_V[G_*] \le M_n(V) \int_I \frac{G_*^2}{p}\,dt,$$
and dividing by $\int_I (G_*^2/p)\,dt > 0$ proves $M_n(V) > T_{n-1}$. $\square$

*Proof of Theorems \ref{thm:interlacing} and \ref{thm:excess}.* Fix $n \ge 1$. By Lemma \ref{lem:monotone_lower}, $M_n(V)$ is continuous and strictly decreasing on $[0, \infty)$ with $M_n(0) = T_n > T_{n-1}$, so $M_n(T_{n-1}) > T_{n-1}$ (for $n = 1$, $M_1(0) = T_1 > 0 = T_0$, while for $n \ge 2$, Lemma \ref{lem:monotone_lower}(2) at $V = T_{n-1} > 0$ gives $M_n(T_{n-1}) > T_{n-1}$). At $V = T_n > 0$, strict decrease gives $M_n(T_n) < M_n(0) = T_n$. Applying Lean 4 theorem `cutoff` on $[T_{n-1}, T_n]$ yields a unique $C_n \in (T_{n-1}, T_n)$ solving $M_n(C_n) = C_n$, with $M_n(V) < V \iff V > C_n$ and $M_n(V) = V \iff V = C_n$ for all $V \ge T_{n-1}$ (and hence for all $V > 0$, since for $0 < V < T_{n-1}$ we have $M_n(V) > T_{n-1} > V$). This completes Theorem \ref{thm:interlacing}.

For Theorem \ref{thm:excess}, by Lemma \ref{lem:sign_index} and Lemma \ref{lem:flux_map}, $N_{\mathrm{TE}}(V) = \#\{n \ge 0 : T_n < V\}$ and $N_{\mathrm{TM}}(V) = \#\{n \ge 0 : \mu_n(V) < V\} = 1 + \#\{n \ge 1 : M_n(V) < V\} = \#\{n \ge 0 : C_n < V\}$ for every $V > 0$ (since $C_0 = 0 < V$ and $M_n(V) < V \iff C_n < V$ for $n \ge 1$). Because $0 = T_0 = C_0 < C_1 < T_1 < C_2 < T_2 < \dots$, Lean 4 theorem `excess` gives on each half-open interval $(T_n, T_{n+1}]$: $\{i : T_i < V\} = \{0, \dots, n\}$ of cardinality $n + 1$, while $\{i : C_i < V\} = \{0, \dots, n\}$ if $V \le C_{n+1}$ and $\{0, \dots, n+1\}$ if $C_{n+1} < V$. Hence $N_{\mathrm{TM}}(V) - N_{\mathrm{TE}}(V) = 1$ on $(C_{n+1}, T_{n+1}]$ and $0$ on $(T_n, C_{n+1}]$. $\square$

# Fundamental energy ordering and explicit certificates {#sec.ordering_certs}

We now prove all three parts of Theorem \ref{thm:certs}.

## Even-profile fundamental ordering $\lambda_{\mathrm{TE},0} < \lambda_{\mathrm{TM},0} < 0$ {#sec.ground_order}

*Proof of Theorem \ref{thm:certs}(1).* Suppose $I = (-a, a)$ and $p(-t) = p(t)$, so in physical coordinates $x \in \mathbb{R}$ (choosing $t(0) = 0$) the permittivity $\epsilon(x) = b + V p(t(x))$ is even, smooth, strictly positive ($\epsilon \ge b > 0$), and satisfies $\epsilon'(x) = V p(t(x)) p'(t(x))$. Because $p$ is even and concave ($p'' \le 0$) on $(-a, a)$ with $p > 0$ inside and $p(\pm a) = 0$, $p'$ is nonincreasing with $p'(0) = 0$, so $p'(t) \le 0$ for $t \in (0, a)$ and $p$ attains its global maximum on $(-a, a)$ at $t = 0$ (possibly on a flat plateau containing $0$, while $p'(t) < 0$ on some open interval near $a$). Hence $\epsilon'(x) \le 0$ on $(0, \infty)$ with $\epsilon'(x) < 0$ on a nonempty open subset of $(0, \infty)$.

First, testing the TM Rayleigh quotient in $x$ with a symmetric cutoff plateau $\eta_R(x)$ equal to $1$ on $[-R, R]$ and decaying linearly to $0$ on $[R, 2R]$ gives $\int_{\mathbb{R}} (\eta_R')^2/\epsilon\,dx = O(1/R) \to 0$ while $\int_{\mathbb{R}} (\epsilon - b)/\epsilon\,\eta_R^2\,dx \to \int_{\mathbb{R}} (V p(t(x))/\epsilon(x))\,dx > 0$; thus $\lambda_{\mathrm{TM},0} < 0$ for every $V > 0$.

Let $H \in H^1(\mathbb{R})$ be the strictly positive even ground-state eigenfunction of the TM operator (1) at eigenvalue $\lambda = \lambda_{\mathrm{TM},0} < 0$, satisfying
$$-\left(\frac{H'(x)}{\epsilon(x)}\right)' = \frac{V p(t(x)) + \lambda}{\epsilon(x)} H(x), \qquad H'(0) = 0, \qquad \lim_{x \to \infty} \frac{H'(x)}{\epsilon(x)} = 0.$$
Notice that $V p(t(x)) + \lambda$ starts at $V p(0) + \lambda$ at $x = 0$ and decreases monotonically (nonincreasingly) to $\lambda < 0$ as $x \to \infty$. Because $H(x) > 0$ and $\int_0^\infty (V p + \lambda) H/\epsilon\,dx = -(H'/\epsilon)(0) = 0$, the sign of $V p(t(x)) + \lambda$ must change from positive near $x = 0$ to negative at large $x$ (a possible plateau of $p$ near $0$ only stays positive). Let $x_0 > 0$ be any point where $V p(t(x)) + \lambda \ge 0$ on $[0, x_0]$ and $\le 0$ on $[x_0, \infty)$. For $0 < x \le x_0$, integrating from $0$ to $x$ gives
$$-\frac{H'(x)}{\epsilon(x)} = \int_0^x \frac{V p + \lambda}{\epsilon} H\,ds \ge 0,$$
and since $V p(t(0)) + \lambda > 0$ (otherwise $V p + \lambda \le 0$ everywhere on $[0, \infty)$, contradicting $\int_0^\infty (V p + \lambda) H / \epsilon\,dx = 0$), the integral is strictly positive for all $x \in (0, x_0]$. For $x > x_0$, integrating from $x$ to $\infty$ gives
$$-\frac{H'(x)}{\epsilon(x)} = -\int_x^\infty \frac{V p + \lambda}{\epsilon} H\,ds > 0,$$
because $V p + \lambda < 0$ on $(x_0, \infty)$ except possibly at $x_0$ itself (and $\lambda < 0$ forces strict negativity for large $x$). Thus $H'(x) < 0$ for every $x > 0$! Now multiply the expanded TM equation $-H'' + \frac{\epsilon'}{\epsilon} H' - V p H = \lambda_{\mathrm{TM},0} H$ by $H$ and integrate over $\mathbb{R}$. Because $\epsilon'(x) \le 0$ on $(0, \infty)$ with strict inequality on a nonempty open set while $H'(x) < 0$ and $H(x) > 0$ everywhere on $(0, \infty)$, evenness gives
$$\int_{\mathbb{R}} \frac{\epsilon'(x)}{\epsilon(x)} H'(x) H(x)\,dx = 2 \int_0^\infty \frac{\epsilon'(x)}{\epsilon(x)} H'(x) H(x)\,dx > 0.$$
Consequently,
$$\frac{\int_{\mathbb{R}} \big(H'(x)^2 - V p(t(x)) H(x)^2\big)\,dx}{\int_{\mathbb{R}} H(x)^2\,dx} = \lambda_{\mathrm{TM},0} - \frac{\int_{\mathbb{R}} (\epsilon'/\epsilon) H' H\,dx}{\int_{\mathbb{R}} H^2\,dx} < \lambda_{\mathrm{TM},0},$$
so the TE Rayleigh minimum satisfies $\lambda_{\mathrm{TE},0}(V) < \lambda_{\mathrm{TM},0}(V) < 0$ for every $V > 0$. $\square$

Figure \ref{fig:excess_ground} demonstrates both the exact $\{0, 1\}$ mode-count excess on the nonsymmetric profile $p(t) = (1 - t^2)(1 + t/4)$ and the uniform fundamental energy gap $\lambda_{\mathrm{TE},0}(V) < \lambda_{\mathrm{TM},0}(V) < 0$ across $V \in [0.1, 15]$ for $p(t) = 1 - t^2$.

![Left (a): Exact $\{0, 1\}$ bound-state count excess $N_{\mathrm{TM}}(V) - N_{\mathrm{TE}}(V)$ for the nonsymmetric concave profile $p(t) = (1 - t^2)(1 + t/4)$ at $b = 1$, equal to $1$ on the shaded intervals $(C_n, T_n]$ and $0$ elsewhere. Right (b): Fundamental guided energies $\lambda_{\mathrm{TE},0}(V) < \lambda_{\mathrm{TM},0}(V) < 0$ computed by adaptive `RK5(4)` shooting for $p(t) = 1 - t^2$, $b = 1$ across $V \in [0.1, 15]$.\label{fig:excess_ground}](figures/fig2_excess_and_ground.png){width=98%}

<!-- audio-description
Figure 2 presents two side-by-side panels. Panel (a) shows stepped counts N_TM(V) (solid blue) and N_TE(V) (dashed orange) rising from 1 to 5 over V in [0, 20.5] for nonsymmetric p(t) = (1 - t^2)(1 + t/4), with green shaded vertical strips on (C_n, T_n] marking every interval where N_TM - N_TE = 1. Panel (b) plots ground-state energies against V in [0.1, 15] for symmetric p(t) = 1 - t^2, b = 1: the orange circle curve for TE lies strictly below the blue square curve for TM across the entire range, descending from (-0.0084, -0.0076) at V = 0.1 to (-11.595, -10.702) at V = 15.0.
-->

In panel (a) of Figure \ref{fig:excess_ground}, the bound-state excess steps cleanly to $1$ on each half-open window $(C_n, T_n]$ and vanishes throughout $(T_n, C_{n+1}]$; in panel (b), the fundamental energy gap $\lambda_{\mathrm{TM},0}(V) - \lambda_{\mathrm{TE},0}(V)$ increases monotonically from $+8.18 \times 10^{-4}$ at $V = 0.1$ to $+0.8927$ at $V = 15.0$, illustrating the strict sign of the even flux-drift integral across more than two decades of contrast.

## Symmetric $\mathrm{sech}^2$ cutoff bracket $1 < C_1 < 8/5$ {#sec.sech2_cert}

*Proof of Theorem \ref{thm:certs}(2).* For $p(t) = 1 - t^2$ on $(-1, 1)$, (4) is the classical Legendre equation $-((1 - t^2) H')' = T H$ in $L^2(-1, 1)$, whose eigenvalues are $T_n = n(n + 1)$ ($n \ge 0$), with $T_0 = 0, T_1 = 2, T_2 = 6$. At $b = 1$ ($\epsilon(t) = 1 + V(1 - t^2)$), note first that the $V = 0$ Dirichlet flux problem $-(F')' = \mu F/(1 - t^2)$ on $(-1, 1)$ has lowest eigenvalue $M_1(0) = T_1 = 2$ (realized by $F_1(t) = 1 - t^2$), so $\int_{-1}^1 F'(t)^2\,dt \ge 2 \int_{-1}^1 F(t)^2/(1 - t^2)\,dt$ for all $F \in H_0^1(-1, 1)$. Testing the original flux quotient (5) for any nonzero $F \in H_0^1(-1, 1)$ gives
$$\int_{-1}^1 \epsilon(t) F'(t)^2\,dt > \int_{-1}^1 F'(t)^2\,dt \ge 2 \int_{-1}^1 \frac{F(t)^2}{1 - t^2}\,dt > \frac{2}{1 + V} \int_{-1}^1 \frac{\epsilon(t)}{1 - t^2} F(t)^2\,dt,$$
because $1 < 1 + V(1 - t^2) < 1 + V$ on $(-1, 1) \setminus \{0\}$. Taking the infimum over $F \in H_0^1(-1, 1)$ yields $M_1(V) > 2/(1 + V)$ for every $V > 0$; in particular, $M_1(1) > 1$.

For the upper bound at $V = 8/5$, direct differentiation gives
$$W_V(t) = \frac{V(-2)}{2\epsilon(t)} - \frac{V^2(-2t)^2}{4\epsilon(t)^2} = \frac{-V(1 + V(1 - t^2)) - V^2 t^2}{\epsilon(t)^2} = -\frac{V(1 + V)}{\epsilon(t)^2} \le -\frac{V}{1 + V}$$
everywhere on $[-1, 1]$ since $\epsilon(t) \le 1 + V$. Testing (8) with the trial function $G(t) = p(t) = 1 - t^2 \in H_0^1(-1, 1)$ gives $\int_{-1}^1 (G')^2\,dt = \int_{-1}^1 4t^2\,dt = 8/3$, $\int_{-1}^1 G^2/p\,dt = \int_{-1}^1 (1 - t^2)\,dt = 4/3$, and $\int_{-1}^1 G^2\,dt = \int_{-1}^1 (1 - t^2)^2\,dt = 16/15$. Hence
$$\mathcal{F}_V[p] - V \int_{-1}^1 \frac{p^2}{p}\,dt \le \frac{8}{3} - \frac{4V}{3} - \frac{16 V}{15(1 + V)}.$$
Evaluating at $V = 8/5$ produces $\frac{8}{3} - \frac{32}{15} - \frac{128}{195} = -\frac{8}{65} < 0$, so $M_1(8/5) < 8/5$. By Theorem \ref{thm:interlacing}, $1 < C_1 < 8/5$. $\square$

## Asymmetric disappearance threshold $1 < A_c^{\mathrm{TM}} \le 1.9 < 2 = A_c^{\mathrm{TE}}$ {#sec.asym_cert}

*Proof of Theorem \ref{thm:certs}(3).* For $\epsilon(t) = 2 + 2(1 - t^2) + A t$ with $p(t) = 1 - t^2$ ($t = \tanh x$) and $0 \le A < 2$, the cladding limits are $\epsilon(-1) = 2 - A \le \epsilon(1) = 2 + A =: D$, so radiation sets in above $\epsilon(1) = 2 + A$. In $x$-space, the TE equation $-H'' - (\epsilon(x) - (2 + A)) H = \lambda H$ reads $-H'' + (A(1 - \tanh x) - 2\,\mathrm{sech}^2 x) H = \lambda H$, which admits the exact ground eigenfunction $H_{\mathrm{TE},0}(x) = \mathrm{sech}\,x\,\exp(Ax/2) \in L^2(\mathbb{R})$ with energy $\lambda_{\mathrm{TE},0}(A) = -(1 - A/2)^2 < 0$ for $0 \le A < 2$. At $A = 2$, the positive zero solution $h(x) = 1 + \tanh x$ gives the ground-state factorization $\int_{\mathbb{R}} (|\varphi'|^2 + (2(1 - \tanh x) - 2\,\mathrm{sech}^2 x)|\varphi|^2)\,dx = \int_{\mathbb{R}} h(x)^2 |(\varphi/h)'(x)|^2\,dx \ge 0$ for all $\varphi \in C_c^\infty(\mathbb{R})$, ruling out negative TE spectrum and confirming $A_c^{\mathrm{TE}} = 2$.

For TM, the physical shifted operator $-(H'/\epsilon)' - (1 - (2 + A)/\epsilon) H = (\lambda/\epsilon) H$ has Liouville tail potential converging to $0$ as $x \to +\infty$ ($\epsilon \to 2 + A$) and $2 A \ge 0$ as $x \to -\infty$ ($\epsilon \to 2 - A$; equal to $0$ when $A = 0$ and strictly positive when $A > 0$). By half-line decoupling and compact perturbation of the step potential, its essential spectrum is $[0, \infty)$ for every $A \in [0, 2)$. Relative to the threshold $\lambda = 0$, the sign form in the $t$-coordinate ($dt/dx = 1 - t^2$) on $\mathcal{H}_{\mathrm{asym}} := \mathcal{H} \cap L^2((-1, 1), dt/(1 + t))$ (note that constants do not belong to $\mathcal{H}_{\mathrm{asym}}$, and $H_c^1(-1, 1)$ is a common dense core for both $H^1(\mathbb{R}, dx)$ and $\mathcal{H}_{\mathrm{asym}}$) is
$$\mathcal{Q}_{\mathrm{TM}}^{\mathrm{asym}}(A)[H] := \int_{-1}^1 \frac{(1 - t^2) H'(t)^2 + \frac{A - B(t)}{1 + t} H(t)^2}{\epsilon(t)}\,dt, \qquad B(t) := 2(1 + t), \tag{12}$$
where we used $\frac{\epsilon(1) - \epsilon(t)}{1 - t^2} = \frac{A(1 - t) - 2(1 - t^2)}{1 - t^2} = \frac{A - 2(1 + t)}{1 + t}$. Thus a TM bound state $\lambda < 0$ exists at parameter $A \in [0, 2)$ if and only if there exists $\varphi \in C_c^\infty(-1, 1)$ with $\mathcal{Q}_{\mathrm{TM}}^{\mathrm{asym}}(A)[\varphi] < 0$.

1. *Binding for $0 \le A \le 1$:* Take $H(t) := 1 + t \in \mathcal{H}_{\mathrm{asym}}$, whose integrand numerator in (12) is $(1 - t^2) + (1 + t)(A - 2(1 + t)) = (1 + t)(A - 1 - 3t)$, giving
   $$\mathcal{Q}_{\mathrm{TM}}^{\mathrm{asym}}(A)[1 + t] = \int_{-1}^1 w(t)(A - 1 - 3t)\,dt, \qquad w(t) := \frac{1 + t}{\epsilon(t)}.$$
   For $0 \le A \le 1$, $w'(t) = \frac{2 - A + 2(1 + t)^2}{\epsilon(t)^2} > 0$ on $[-1, 1]$, so $w$ is strictly increasing. Setting $t_0 := (A - 1)/3 \in [-1/3, 0]$, we have $(w(t) - w(t_0))(A - 1 - 3t) < 0$ for almost every $t \in (-1, 1)$, while the constant term integrates to $w(t_0)\int_{-1}^1 (A - 1 - 3t)\,dt = 2(A - 1) w(t_0) \le 0$ (including $A = 1$, where it vanishes). Hence $\mathcal{Q}_{\mathrm{TM}}^{\mathrm{asym}}(A)[1 + t] < 0$. Multiplying $H(t) = 1 + t$ by the logarithmic cutoff $\chi_\delta$ of Lemma \ref{lem:core} (transition collar $\delta^2 \le 1 - |t| \le \delta$) yields $\chi_\delta H \in H_c^1(-1, 1)$: near $t = -1$ ($[-1+\delta^2, -1+\delta]$), $H(t) = 1 + t = O(\delta)$ keeps the kinetic collar change $O(\delta^2/\log(1/\delta))$ and potential error $O(\delta^2)$, while near $t = +1$ ($[1-\delta, 1-\delta^2]$), $H \in L^\infty$ gives $\int_{1-\delta}^{1-\delta^2} \frac{1-t^2}{\epsilon} |(\chi_\delta H)'|^2\,dt \le C/\log(1/\delta) \to 0$ cleanly by the collar bound of Lemma \ref{lem:core}; mollifying then produces $\varphi \in C_c^\infty(-1, 1)$ with $\mathcal{Q}_{\mathrm{TM}}^{\mathrm{asym}}(A)[\varphi] < 0$, proving at least one TM bound state for all $A \in [0, 1]$.

2. *Unique disappearance (non-reentry) for $A \ge 1$:* Multiplying (12) by $D = 2 + A > 0$ preserves its sign. On the open interval $t \in (-1, 1)$ and $A \in [1, 2)$, compute $\partial_A (D/\epsilon) = \frac{(1 - t)(2 + B)}{\epsilon^2} > 0$ and
   $$\partial_A \left(\frac{D(A - B)}{(1 + t)\epsilon}\right) = \frac{(A - B)\epsilon + D(2 + B)}{(1 + t)\epsilon^2}.$$
   If $A \ge B$, the numerator is manifestly positive; if $A < B$, using $A \ge 1$, $D \ge 3$, $B \le 4$, and for each fixed $A \in [1, 2)$ the spatial bound $\max_{t \in [-1, 1]} \epsilon(t) \le 4 + \max_{t \in [-1,1]}(A t - 2t^2) = 4 + A^2/8 < 4.5$ gives $(A - B)\epsilon + D(2 + B) > (1 - B)(4.5) + 3(2 + B) = 10.5 - 1.5 B \ge 4.5 > 0$. Thus $D \mathcal{Q}_{\mathrm{TM}}^{\mathrm{asym}}(A)[\varphi]$ is strictly increasing in $A \in [1, 2)$ for every nonzero $\varphi \in C_c^\infty(-1, 1)$. Because $\mathcal{Q}_{\mathrm{TM}}^{\mathrm{asym}}(A)[\varphi]$ is continuous in $A$ for each fixed $\varphi$, the binding set $\{A \in [0, 2) : \exists \varphi \in C_c^\infty(-1, 1),\, \mathcal{Q}_{\mathrm{TM}}^{\mathrm{asym}}(A)[\varphi] < 0\}$ is an open interval $[0, A_c^{\mathrm{TM}})$ with $A_c^{\mathrm{TM}} > 1$.

3. *Certified disappearance at $A = 19/10$:* Set $A = 19/10$ ($\epsilon(t) = 4 + \frac{19}{10} t - 2 t^2 > 0$ on $[-1, 1]$) and consider the positive trial function
   $$H(t) := (1 + t)^{9/10} (588 + 187 t - 44 t^2) > 0 \qquad (t \in (-1, 1]),$$
   which is strictly positive on $(-1, 1]$ since $588 + 187 t - 44 t^2 \ge 588 - 187 - 44 = 357 > 0$. Applying the TM differential operator $\mathcal{L}_{\mathrm{TM}} H := -\left(\frac{(1 - t^2) H'}{\epsilon}\right)' + \frac{19/10 - 2(1 + t)}{(1 + t)\epsilon} H$ and clearing the positive denominator gives the exact polynomial identity
   $$1000\,\epsilon(t)^2 (1 + t)^{1/10} \mathcal{L}_{\mathrm{TM}} H(t) = P(t),$$
   where
   $$P(t) := 342860 - 1048402 t + 258999 t^2 + 1079089 t^3 - 252296 t^4 + 308880 t^5.$$
   By Lean 4 theorems `asymmetric_cert_min` and `asymmetric_cert` (via four exact degree-5 Bernstein expansions on $[-1, -1/2], [-1/2, 0], [0, 1/2], [1/2, 1]$), $P(t) \ge 9996 > 0$ everywhere on $[-1, 1]$. Hence $H$ is a strictly positive supersolution ($\mathcal{L}_{\mathrm{TM}} H > 0$ on $(-1, 1)$). For any nonzero compactly supported test $\varphi \in C_c^\infty(-1, 1)$, writing $\varphi = H \psi$ ($\psi \in C_c^\infty(-1, 1) \setminus \{0\}$) yields the Picone/ground-state factorization
   $$\int_{-1}^1 \left(\frac{1 - t^2}{\epsilon} \varphi'^2 + \frac{19/10 - 2(1+t)}{(1+t)\epsilon} \varphi^2\right) dt = \int_{-1}^1 \frac{1 - t^2}{\epsilon} H^2 (\psi')^2\,dt + \int_{-1}^1 H \psi^2 (\mathcal{L}_{\mathrm{TM}} H)\,dt > 0.$$
   Therefore no nonzero $\varphi \in C_c^\infty(-1, 1)$ makes $\mathcal{Q}_{\mathrm{TM}}^{\mathrm{asym}}(19/10)[\varphi] < 0$, so $19/10 \notin [0, A_c^{\mathrm{TM}})$ and $1 < A_c^{\mathrm{TM}} \le 1.9$. $\square$

Figure \ref{fig:asym_cert} displays the TM disappearance crossing $A_c^{\mathrm{TM}} \approx 1.7669$ inside $(1, 1.9]$ and the certified supersolution polynomial $P(t) \ge 9996$ on $[-1, 1]$.

![Left (a): Sign-form ground eigenvalue for TM (solid blue) crossing $0$ uniquely at $A_c^{\mathrm{TM}} \approx 1.7669$ inside the proved band $(1, 1.9]$ (shaded), compared with the TE ground energy $-(1 - A/2)^2$ (dashed orange) reaching $0$ at $A_c^{\mathrm{TE}} = 2$. Right (b): Degree-5 supersolution certificate polynomial $P(t)$ at $A = 19/10$, attaining its global minimum $9996 > 0$ at $t = -1$.\label{fig:asym_cert}](figures/fig3_asymmetric_cert.png){width=98%}

<!-- audio-description
Figure 3 shows two side-by-side panels. Panel (a) plots the TM sign-form ground eigenvalue (solid blue) increasing monotonically with asymmetry parameter A from the N = 55 basis value -1.83431 at A = 0 (continuum infimum -2) and crossing zero at A_c^TM = 1.7669 inside the shaded green band [1, 1.9], while the dashed orange TE ground energy -(1 - A/2)^2 approaches zero only at A = 2. Panel (b) plots P(t)/10^5 across [-1, 1], showing a strictly positive curve with vertical dotted markers at the three interior Bernstein subinterval boundaries -0.5, 0.0, and 0.5 and global minimum 9996 marked at t = -1.
-->

In contrast to the symmetric slab where TM enjoys a strict cutoff lead across all modes, lowering one cladding edge sufficiently strongly strips the TM mode strictly before the TE threshold $A_c^{\mathrm{TE}} = 2$.

# Formal verification and numerical checks {#sec.checks}

## Lean 4 formalization {#sec.lean}

The directory `lean/` contains a standalone Lean 4 project (`leanprover/lean4:v4.36.0`, Mathlib `v4.36.0`) whose proof module `DielectricFlux.Basic` compiles cleanly (`lake build`, `lake env lean AxiomsCheck.lean`, and `lake env leanchecker DielectricFlux.Basic`) with zero `sorry`, zero `native_decide`, and standard axioms `propext`, `Classical.choice`, and `Quot.sound` only, together with the 43-line statement-audit file `lean/Challenge.lean` verified by `lean-challenge-check`. Table \ref{tab:lean} summarizes the five formalized theorems.

| Theorem | Mathematical role in paper | Axioms |
|:--|:--|:--|
| `flux_order` | Pointwise monotonicity of $W_V(t)$ in $z = V/(b + V p)$ (Lemma \ref{lem:monotone_lower}) | Standard only |
| `index_obstruction` | Dimension obstruction $\ker(L) \cap E_n \neq \{0\}$ yielding $x \neq 0$, $L x = 0$, and $Q(x) \ge 0$ | Standard only |
| `cutoff` | Unique crossing $M_n(C_n) = C_n$ for antitone continuous $M_n$ (Theorem \ref{thm:interlacing}) | Standard only |
| `excess` | Exact $\{0, 1\}$ index excess on $(C_n, T_n]$ vs $(T_{n-1}, C_n]$ (Theorem \ref{thm:excess}) | Standard only |
| `asymmetric_cert` | Positivity $P(t) > 0$ on $[-1, 1]$ for $A = 19/10$ (Theorem \ref{thm:certs}(3)) | Standard only |

: Formalized theorems in `lean/DielectricFlux/Basic.lean` (0 `sorry`) with types mirrored in `lean/Challenge.lean`. All five pass `leanchecker DielectricFlux.Basic` and `lean-challenge-check` with standard axioms (`propext`, `Classical.choice`, `Quot.sound`) only.\label{tab:lean}

The Sturm-Liouville form-core density, compact embedding, flux-reintegration regularity and trace exclusion, flux-map isomorphism, Hardy integration-by-parts identity, and even-profile drift ordering are proved analytically in Sections \ref{sec.form}--\ref{sec.ordering_certs} (note that `DielectricFlux.Basic` additionally proves the sharp lower bound `asymmetric_cert_min` showing $9996 \le P(t)$ on $[-1, 1]$ from which `asymmetric_cert` follows).

## Zero-libm C99 interval certifier and numerical cross-checks {#sec.numerics}

To cross-check the polynomial and rational certificates independently of Python floating-point arithmetic, `code/flux_cert.c` implements an IEEE-754 binary64 outward-rounded interval certifier using `uint64_t` bit manipulation with zero `<math.h>` or `libm.so` links (`libm_linked=0`), zero FMA instructions (`FMA=0`), and byte-identical output across `-O0`, `-O2`, and `-O2 -fsanitize=undefined,address` on both GCC 15.2.0 and GCC 13.3.0 (`code/verify_c99.sh`). It prints exact IEEE-754 hexadecimal endpoints (`%a`) alongside verified outward-directed bounds for all five enclosures: $P(t) \ge 9995.999999 > 0$ (`0x1.385fffffffac6p+13`) across 4096 centered-Taylor boxes, the flux-quotient factor $2/(1 + 1) \ge 0.999999999999999$ (`0x1.ffffffffffffcp-1`, which with analytic $M_1(1) > 2/(1 + 1)$ proves $M_1(1) > 1$), the $V = 8/5$ Rayleigh residual upper endpoint $\le -0.290361 < 0$ (`-0x1.29548748bfdacp-2`) across 2048 quadrature intervals, the $A \in [0, 1]$ asymmetric derivative factor $\ge 0.999999999999999$ (`0x1.ffffffffffff8p-1`), and the $A \in [1, 19/10]$ asymmetric derivative margin $\ge 6.892665$ (`0x1.b9216ffffffe7p+2`), together with 608 lattice checks of `flux_order` and full 2D `(t, A)` rational-cell coverage (including cells straddling $B = A$), while `--selftest` rejects 4/4 adversarial sabotage mutants.

Notice the strict proof split for the asymmetric certificate: Lean 4 `asymmetric_cert_min` establishes the exact global bound $P(t) \ge 9996$ on $[-1, 1]$ via Bernstein decompositions, SymPy verifies the exact rational identity $P(-1) = 9996$ (proving attainment), and `code/flux_cert.c` independently encloses $P(t) \ge 9995.999999 > 0$ in IEEE-754 binary64 arithmetic. Independently, `code/check_flux.py` verifies all symbolic identities in SymPy with zero residual, evaluates $P(t)$ on critical points numerically, and computes the Legendre-Galerkin ($N = 55$ vs $70$), adaptive `RK5(4)` (`rtol=1e-11`), and physical finite-difference spectra summarized in Table \ref{tab:numerics}.

| Mode $n$ | $T_n$ (symm) | $C_n$ (symm) | $T_n$ (nonsymm) | $C_n$ (nonsymm) | Excess $(C_n, T_n]$ |
|:---:|---:|---:|---:|---:|:---:|
| $1$ | $2.00000000$ | $1.41568377^*$ | $1.96186666$ | $1.40276274$ | $1$ |
| $2$ | $6.00000000$ | $4.85738825$ | $5.86379026$ | $4.76994230$ | $1$ |
| $3$ | $12.00000000$ | $10.31447612$ | $11.72029359$ | $10.10622559$ | $1$ |
| $4$ | $20.00000000$ | $17.78064928$ | $19.52940885$ | $17.40447106$ | $1$ |
| $5$ | $30.00000000$ | $27.25167239$ | $29.29093071$ | $26.66000159$ | $1$ |

: Natural TE cutoffs $T_n$ and TM cutoffs $C_n$ at $b = 1$ for symmetric $p(t) = 1 - t^2$ and nonsymmetric $p(t) = (1 - t^2)(1 + t/4)$, computed via Legendre-Galerkin ($N = 55$ vs $N = 70$ max discrepancy $7.92 \times 10^{-13}$ on $T_n$ and $4.84 \times 10^{-8}$ on $C_n$). Asterisk marks $C_1$ also verified by `RK5(4)` shooting ($1.4156837661$, discrepancy $2.22 \times 10^{-15}$); all 15 sampled depths per profile confirm exact $N_{\mathrm{TM}} - N_{\mathrm{TE}} \in \{0, 1\}$ agreement.\label{tab:numerics}

In addition, `code/check_flux.py` confirms $\lambda_{\mathrm{TE},0}(V) < \lambda_{\mathrm{TM},0}(V) < 0$ via both `RK5(4)` shooting and physical finite differences across $V \in \{0.1, 0.5, 1.0, 2.0, 4.0, 8.0, 12.0, 15.0\}$, and locates $A_c^{\mathrm{TM}} \approx 1.76692598$ (conforming $(1+t)P_n(t)$ basis, $N = 60$ vs $75$ discrepancy $1.31 \times 10^{-9}$) inside $(1, 1.9] < 2 = A_c^{\mathrm{TE}}$.

# Scope and consequences {#sec.scope}

The theorems apply to one-dimensional linear graded-index dielectric slab waveguides of the integrated-coordinate form $\epsilon(t) = b + V p(t)$ ($b, V > 0$) with $dt/dx = p(t)$, $p \in C^2(\overline{I})$ strictly positive on $I$, simple zeros at $\partial I$, and $p'' \le 0$ on $I$ (physical log-concavity $(\log p(t(x)))'' \le 0$). Theorem \ref{thm:interlacing} and Theorem \ref{thm:excess} require no symmetry of $p$ and show that TM mode counts exceed TE mode counts by at most $1$ across every dielectric depth $V > 0$.

Discontinuous step-index slabs, non-concave profiles violating $p'' \le 0$, degenerate endpoint zeros ($p'(t_\pm) = 0$), and nonlinear or higher-dimensional waveguides lie outside the scope of this work.

# Concluding remarks {#sec.concluding}

Transforming the transverse magnetic cutoff problem on a concave integrated-coordinate dielectric slab via the flux variable $F = p H' / \epsilon$ reduces the positive cutoff spectrum to a strictly $V$-decreasing Liouville operator bounded below by the Hardy-shifted natural operator $-(p H')'$, proving $T_{n-1} < C_n < T_n$ for every $n \ge 1$ and the exact $\{0, 1\}$ mode-count excess on $\bigcup_{n \ge 1} (C_n, T_n]$. Combined with physical flux-drift ordering of the even fundamental state and explicit rational and polynomial certificates for the symmetric $\mathrm{sech}^2$ and asymmetric graded slabs, the mechanism accounts uniformly for both fundamental TE dominance and all-index TM cutoff lead.

# Code and data {#sec.code}

This archive contains the Lean 4 project in `lean/`, the zero-libm C99 interval certifier, Python verification scripts, and figure generator in `code/`, archived verification logs in `results/`, the figures in `figures/`, and an introduction for non-specialists in `intro/`. The code and data are archived at https://github.com/mik-tf/graded-slab-tm-te-flux-interlacing (DOI: 10.5281/zenodo.25822567).

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to C. A. van Duin, J. Boersma and F. W. Sluijter, whose analysis of TM modes in symmetric Epstein waveguides in *TM-modes in a planar optical waveguide with a graded index of the symmetric Epstein type* [vDBS86], is the starting point of the graded-index TM/TE spectral comparison studied here.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), ChatGPT (OpenAI), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, checks, literature search and drafting.

# References {#sec.refs .unnumbered}

- **[KKTN10]** V. V. Kotlyar, A. A. Kovalev, Ya. R. Triandafilov, A. G. Nalimov, *Modes of planar gradient-index hyperbolic secant waveguide*, Computer Optics **34** (2010), no. 2, 146-155, https://journals.ssau.ru/computeroptics/en/article/view/1305.
- **[vD81]** C. A. van Duin, *On the propagation and ducting of waves in inhomogeneous media*, Doctoral thesis, Eindhoven University of Technology (1981), doi:10.6100/IR109075.
- **[vDBS86]** C. A. van Duin, J. Boersma, F. W. Sluijter, *TM-modes in a planar optical waveguide with a graded index of the symmetric Epstein type*, Wave Motion **8** (1986), no. 2, 175-185, doi:10.1016/0165-2125(86)90023-5.
