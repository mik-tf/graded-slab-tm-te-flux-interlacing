# Provenance

Author model family: Gemini (Google)
Referee model family: ChatGPT (OpenAI), Grok (xAI)
Priority auditor model family: ChatGPT (OpenAI), Grok (xAI)

## Commit log

| Date (UTC) | Commit | Milestone |
|---|---|---|
| 2026-12-30 | b830aa9e | Formulation, analytic proofs, Lean 4 formalization, zero-libm C99 certifier, Python checks, figures, paper and intro (v1.0 Milestone 1) |
| 2026-12-30 | c1e68645 | Addressed all 6 Round-1 findings from ChatGPT (OpenAI) (v1.0 Milestone 2) |
| 2026-12-30 | bfe586e8 | Addressed Round-2 boundary-domain and C99 interval-precision findings from ChatGPT (OpenAI) (v1.0 Milestone 3) |
| 2026-12-30 | 1aea35b1 | Addressed Round-3 C99 endpoint, proof-split, and Figure 3 audio-description reporting items from ChatGPT (OpenAI) (v1.0 Milestone 4) |
| 2026-12-30 | fbe87053 | Exported L x = 0 alongside 0 <= Q x in Lean index_obstruction and sharpened asymmetric collar rates (v1.0 Milestone 5) |
| 2026-12-30 | 090548b3 | Corrected [1-delta, 1-delta^2] transition collar limits in Section 4.3 per ChatGPT (OpenAI) Round 5 (v1.0 Milestone 6) |
| 2026-12-30 | a1506b12 | Fixed intro Use of AI, MT-401/MT-424/MT-433 checks, and separated Novelty proof-body sentence |
| 2026-12-30 | 4dd11f60 | Added Proof of Lemma anchors, scipy-free pure-NumPy/SymPy RK5(4) check_flux, fig2 update, and release manifest fields |
| 2026-12-30 | 24cb15f1 | Added closing body prose after Figure 2 for MT-365 layout separation |
| 2026-12-30 | 60067944 | Added ulimit -v ASan guard in verify_c99.sh (keeping UBSan unconditional) and anchored volatile prefixes in paper.json |
| 2026-12-30 | bd88c77b | Trimmed paper.md description under 400 chars (MT-180) and matched intro Use of AI line (MT-169) |
| 2026-12-30 | gate | Archived ChatGPT R10 ACCEPT (10.0/10), Grok R9 ACCEPT (9.8/10), Qwen MT-45 writing review (9/9 pass), and PUBLISH gate assessment |

## Authorship

- Idea and mathematical direction: Michaël Perreault.
- AI assistance: disclosed in the paper's `Use of AI` section using canonical product-family names (`Gemini (Google)`, `ChatGPT (OpenAI)`, `Grok (xAI)`, `Qwen (Alibaba)`), checked by independent cross-family referees.

## Unformalized-Prose Lemma Inventory

| Lemma / Result | Status (new or cited) | Why not in Lean/C99 | Checked by independent referee family |
|---|---|---|---|
| Lemma 2.1 (`lem:core`: logarithmic cutoff core and compact embedding) | new | Weighted Sobolev truncation density and Legendre Sobolev comparison not formalized here | ChatGPT (OpenAI), Grok (xAI) |
| Lemma 2.2 (`lem:sign_index`: essential threshold, sign-form equivalence, resonance exclusion) | new (uses Weyl essential spectrum and Glazman-Povzner-Wienholtz) | Unbounded-line Weyl sequence and Frobenius regular-singular uniqueness not formalized here | ChatGPT (OpenAI), Grok (xAI) |
| Lemma 3.1 (`lem:flux_map`: flux transformation removing zero mode) | new | Weighted `H_0^1(I)` Hardy inequality and integration by parts not formalized here | ChatGPT (OpenAI), Grok (xAI) |
| Lemma 3.2 (`lem:monotone_lower`: strict decrease and Hardy lower bound) | new | Courant-Fischer min-max, Vandermonde ODE continuation, and Fatou/Hardy passage proved in prose; `flux_order` and `index_obstruction` proved in Lean 4 | ChatGPT (OpenAI), Grok (xAI) |
| Theorem 1.1 (`thm:interlacing`: all-index cutoff interlacing) | new | Analytic branches from Lemmas 3.1-3.2; `cutoff` proved in Lean 4 | ChatGPT (OpenAI), Grok (xAI) |
| Theorem 1.2 (`thm:excess`: exact `{0, 1}` mode-count excess) | new | Count linkage from Lemma 2.2; `excess` proved in Lean 4 | ChatGPT (OpenAI), Grok (xAI) |
| Theorem 1.3 (`thm:certs`: even fundamental ordering, `sech^2` bracket, asymmetric disappearance) | new | Physical flux-drift sign argument, rational flux quotient, and Picone supersolution factorization in prose; `asymmetric_cert` proved in Lean 4 and C99 | ChatGPT (OpenAI), Grok (xAI) |

## Cross-Family Adversarial Priority Audit

- Auditor model family: ChatGPT (OpenAI), Grok (xAI)
- Adjacent works audited:
  - [vD81] (`doi:10.6100/IR109075`) and [vDBS86] (`doi:10.1016/0165-2125(86)90023-5`): full proof bodies and intermediate estimates in Chapter 4 (Tables 4.1-4.3) of [vD81] and symmetric Epstein TM/TE dispersion bounds in [vDBS86] inspected; higher-mode TE/TM difference sign reversal is explicitly acknowledged and excluded from novelty claims.
  - [KKTN10] (`https://journals.ssau.ru/computeroptics/en/article/view/1305`): abstract and hyperbolic-secant waveguide optics scope inspected.
  - Standard waveguide references (Marcuse, Snyder and Love, Kogelnik, Conwell): targeted checks conducted for all-index concave cutoff interlacing.
- Scope note: Inspected accessible proof bodies and intermediate estimates of [vD81] and [vDBS86], plus the abstract and model scope of [KKTN10]. Automated `lit-check` queries on OpenAlex, Crossref, Zenodo, GitHub, and Hexagon plus static Lean Zulip archive search (`zulip-search`) completed on 2026-12-30; automated arXiv API queries timed out or returned HTTP 429, and MathSciNet, zbMATH, and Google Scholar were not queried.
- Verdict: CLEAR (higher-mode reversal on symmetric Epstein profiles in [vD81]/[vDBS86] is cited openly without claiming first observation; the universal all-index concave interlacing theorem $T_{n-1} < C_n < T_n$ and exact $\{0, 1\}$ excess law are CLEAR).
