---
title: "How smooth optical waveguides interleave two light polarizations"
description: "A plain-language introduction to the paper: in a smooth concave optical slab waveguide, transverse magnetic modes reach cutoff before transverse electric modes one by one across every mode index, creating an exact zero-or-one excess."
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
  - \usepackage{float}
  - \floatplacement{figure}{H}
header_title: "How smooth waveguides interleave polarizations"
---

**Abstract.** Planar optical waveguides carry two distinct light polarizations: transverse electric (TE) waves and transverse magnetic (TM) waves. Even though the fundamental TE mode sits deeper in energy than the fundamental TM mode on symmetric profiles, TM modes consistently switch on at lower refractive-index contrasts $V$ than their TE partners across every mode number $n \ge 1$. This short introduction explains why a single coordinate change turns the TM equation into a strictly decreasing flux problem whose cutoff thresholds $C_n$ stay trapped strictly between consecutive TE thresholds $T_{n-1}$ and $T_n$, guaranteeing that a concave graded slab never holds more than one extra TM mode. It accompanies a research paper containing the full proofs, a Lean 4 formalization, and numerical certificates.

**Keywords.** graded-index waveguide; polarization cutoffs; spectral interlacing; optical modes.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822567](https://doi.org/10.5281/zenodo.25822567). Preprint. CC BY 4.0.*

An optical slab waveguide traps light inside a thin layer whose refractive index is higher than that of the surrounding cladding. When light travels along the slab, Maxwell's equations split into two families of waves: transverse electric (TE) modes, whose electric field points along the flat layer, and transverse magnetic (TM) modes, whose magnetic field points along the layer and feels spatial variations of the dielectric permittivity $\epsilon(x)$. It accompanies the research paper *All-Index Integrated-Coordinate Dielectric Flux Interlacing and Mode-Count Excess for Concave Graded Slab Waveguides*, which contains the full mathematical proofs.

# Why TE and TM modes count differently {#sec.why}

In a textbook symmetric slab with a $\mathrm{sech}^2$ index profile, van Duin [vD81] (Table 4.1) and van Duin, Boersma, and Sluijter [vDBS86] observed decades ago that while the lowest TE mode is more tightly bound than the lowest TM mode, higher modes can reverse order at large index contrast. That raises a basic counting question across general (even non-symmetric) graded profiles: can TM modes pull arbitrarily far ahead of TE modes in bound-state count, or are the two polarization ladders locked together?

# Integrated coordinates and the flux ladder {#sec.flux}

For any smooth concave excess profile $p(t)$ on a bounded interval $I$ in the integrated coordinate $dt/dx = p(t)$ (where $\epsilon(t) = b + V p(t)$ and concavity $p'' \le 0$ means log-concavity of the physical excess profile), the TE cutoff thresholds $0 = T_0 < T_1 < T_2 < \dots$ are simply the eigenvalues of $-(p H')' = T H$. Switching from the magnetic field $H$ to the scaled dielectric flux $F = p H'/\epsilon$ removes the constant mode $T_0 = 0$ once and maps every positive TM cutoff problem onto a strictly decreasing eigenvalue sequence $M_n(V)$ trapped above $T_{n-1}$.

![Flux eigenvalues $M_n(V)$ decreasing from $T_n$ above $T_{n-1}$ and crossing the cutoff line $\mu = V$ uniquely at $C_n \in (T_{n-1}, T_n)$ for (a) symmetric $p(t) = 1 - t^2$ and (b) nonsymmetric $p(t) = (1 - t^2)(1 + t/4)$.\label{fig:intro_interlace}](../figures/fig1_flux_interlacing.png){width=98%}

<!-- audio-description
Figure 1 shows two side-by-side panels of flux eigenvalues M_1 through M_4 decreasing monotonically from T_n at V = 0 while staying strictly above T_{n-1} and crossing the diagonal line mu = V once at C_n in (T_{n-1}, T_n), both for symmetric p(t) = 1 - t^2 and nonsymmetric p(t) = (1 - t^2)(1 + t/4).
-->

Because $M_n(V)$ starts at $T_n$ and never drops below $T_{n-1}$, its unique crossing $C_n$ where $M_n(C_n) = C_n$ must lie strictly inside $(T_{n-1}, T_n)$ for every mode index $n \ge 1$. This single structural property holds regardless of whether the profile $p$ is symmetric or asymmetric.

# Always zero or one extra TM mode {#sec.excess}

Because $0 = C_0 = T_0 < C_1 < T_1 < C_2 < T_2 < \dots$, increasing the dielectric contrast $V$ switches on one TM mode at $C_n$ and then catches up with one TE mode at $T_n$. As a result, the mode-count excess $N_{\mathrm{TM}}(V) - N_{\mathrm{TE}}(V)$ is always $1$ inside $(C_n, T_n]$ and $0$ everywhere else.

This alternating cutoff ladder applies across arbitrary smooth concave profiles, whether symmetric or skewed, as illustrated in Figure \ref{fig:intro_excess}.

![Left (a): Stepped mode counts for nonsymmetric $p(t) = (1 - t^2)(1 + t/4)$ showing unit excess on $(C_n, T_n]$. Right (b): On symmetric $p(t) = 1 - t^2$, the fundamental TE energy stays strictly below the fundamental TM energy for every $V > 0$.\label{fig:intro_excess}](../figures/fig2_excess_and_ground.png){width=98%}

<!-- audio-description
Figure 2 displays two panels: on the left, stepped counts N_TM(V) and N_TE(V) for nonsymmetric p(t) = (1 - t^2)(1 + t/4) differ by 1 inside each shaded interval (C_n, T_n] and by 0 elsewhere; on the right, the symmetric fundamental TE energy curve lies strictly below the TM energy curve across V from 0.1 to 15.
-->

Meanwhile, on symmetric profiles, the flux drift term forces the fundamental TE mode to sit strictly lower in energy than the fundamental TM mode at every contrast $V > 0$, even while TM leads in total mode count on $(C_n, T_n]$. And for the specific asymmetric tilted family $\epsilon(t) = 2 + 2(1 - t^2) + A t$ ($0 \le A < 2$) that lowers one cladding edge relative to the other, the last TM mode vanishes cleanly at a single threshold $1 < A_c^{\mathrm{TM}} \le 1.9 < 2 = A_c^{\mathrm{TE}}$ before the last TE mode disappears.

# Scope {#sec.scope}

The theorems apply to one-dimensional graded-index dielectric slab waveguides whose permittivity $\epsilon(t) = b + V p(t)$ ($b, V > 0$) has a $C^2$ concave profile $p$ with simple endpoint zeros in integrated coordinates $dt/dx = p(t)$. Discontinuous step slabs, non-concave profiles, and nonlinear effects lie outside the scope of this work.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to C. A. van Duin, J. Boersma and F. W. Sluijter, whose analysis of TM modes in symmetric Epstein waveguides in *TM-modes in a planar optical waveguide with a graded index of the symmetric Epstein type* [vDBS86], led us to the graded-index TM/TE cutoff comparison on which the paper is built.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), ChatGPT (OpenAI), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {#sec.paper .unnumbered}

For full proofs, the Lean 4 formalization, the zero-libm C99 interval certifier, and numerical checks, see the accompanying research paper, *All-Index Integrated-Coordinate Dielectric Flux Interlacing and Mode-Count Excess for Concave Graded Slab Waveguides*, archived in the same repository.

# References {#sec.refs .unnumbered}

- **[vD81]** C. A. van Duin, *On the propagation and ducting of waves in inhomogeneous media*, Doctoral thesis, Eindhoven University of Technology (1981), doi:10.6100/IR109075.
- **[vDBS86]** C. A. van Duin, J. Boersma, F. W. Sluijter, *TM-modes in a planar optical waveguide with a graded index of the symmetric Epstein type*, Wave Motion **8** (1986), no. 2, 175-185, doi:10.1016/0165-2125(86)90023-5.
