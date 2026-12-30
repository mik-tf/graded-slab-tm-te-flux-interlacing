import Mathlib

/-!
Core formal verification for:
  "All-Index Integrated-Coordinate Dielectric Flux Interlacing and Mode-Count Excess
   for Concave Graded Slab Waveguides"

Theorems:
  1. `flux_order`: Strict pointwise decrease of the transformed flux potential `W(q, r, z)`
     as `z = V / (b + V p)` increases, whenever `r ≤ 0` and `(r < 0 ∨ q ≠ 0)`.
  2. `index_obstruction`: Linear-algebraic dimension obstruction proving nontriviality of
     intersection of an `(n+1)`-dimensional subspace with the kernel of `n` linear forms.
  3. `cutoff`: Existence, uniqueness, and strict crossing characterization for an antitone
     continuous function `M` on `[a, b]` satisfying `M(a) > a` and `M(b) < b`.
  4. `excess`: Exact `{0, 1}` mode-count excess law for strictly interlaced cutoff sequences
     `T_n < C_{n+1} < T_{n+1}`.
  5. `asymmetric_cert`: Positivity on `[-1, 1]` of the degree-5 polynomial certificate for
     the `A = 19/10` TM supersolution on `ε(t) = 2 + 2(1 - t^2) + A t`.
-/

namespace DielectricFlux

/-- Transformed flux potential `W_V(t) = z p''(t)/2 - z^2 (p'(t))^2 / 4`
evaluated at `q = p'(t)`, `r = p''(t)`, `z = V / (b + V p(t))`. -/
noncomputable def W (q r z : ℝ) : ℝ := z * r / 2 - z ^ 2 * q ^ 2 / 4

/-- Pointwise strict monotonicity of `W(q, r, z)` in `z ≥ 0` when `r ≤ 0`
and either `r < 0` or `q ≠ 0`. -/
theorem flux_order (q r z w : ℝ) (hr : r ≤ 0)
    (hz : 0 ≤ z) (hw : z < w) (hs : r < 0 ∨ q ≠ 0) :
    W q r w < W q r z := by
  unfold W
  have hzw : 0 < w - z := sub_pos.mpr hw
  have hpos_sum : 0 < z + w := by linarith
  have hdiff : z * r / 2 - z ^ 2 * q ^ 2 / 4 - (w * r / 2 - w ^ 2 * q ^ 2 / 4) =
      (w - z) * (-r / 2 + (z + w) * q ^ 2 / 4) := by ring
  suffices h : 0 < (w - z) * (-r / 2 + (z + w) * q ^ 2 / 4) by linarith
  apply mul_pos hzw
  rcases hs with hr_lt | hq_ne
  · have h1 : 0 < -r / 2 := by linarith
    have h2 : 0 ≤ (z + w) * q ^ 2 / 4 := by positivity
    linarith
  · have h1 : 0 ≤ -r / 2 := by linarith
    have hq2 : 0 < q ^ 2 := sq_pos_of_ne_zero hq_ne
    have h2 : 0 < (z + w) * q ^ 2 / 4 := by positivity
    linarith

/-- Dimension obstruction: if a functional `Q` is nonnegative on the kernel of a
linear map `L : ℝ^{n+1} → ℝ^n`, there exists a nonzero vector `x ∈ ker L` with `Q x ≥ 0`. -/
theorem index_obstruction {n : ℕ} (Q : (Fin (n + 1) → ℝ) → ℝ)
    (L : (Fin (n + 1) → ℝ) →ₗ[ℝ] (Fin n → ℝ))
    (h : ∀ x, L x = 0 → 0 ≤ Q x) :
    ∃ x, x ≠ 0 ∧ L x = 0 ∧ 0 ≤ Q x := by
  have hker : ∃ x : Fin (n + 1) → ℝ, x ≠ 0 ∧ L x = 0 := by
    by_contra hnone
    push Not at hnone
    have hinj : Function.Injective L := by
      rw [← LinearMap.ker_eq_bot, LinearMap.ker_eq_bot']
      intro x hx
      by_contra hx0
      exact hnone x hx0 hx
    have hle : Module.finrank ℝ (Fin (n + 1) → ℝ) ≤ Module.finrank ℝ (Fin n → ℝ) :=
      LinearMap.finrank_le_finrank_of_injective hinj
    simp only [Module.finrank_fin_fun] at hle
    omega
  rcases hker with ⟨x, hx0, hLx⟩
  exact ⟨x, hx0, hLx, h x hLx⟩

/-- Unique cutoff crossing for a continuous antitone eigenvalue branch `M`
satisfying `M(a) > a` and `M(b) < b`. -/
theorem cutoff (a b : ℝ) (hab : a < b) (M : ℝ → ℝ)
    (hc : ContinuousOn M (Set.Icc a b))
    (hm : AntitoneOn M (Set.Ici a))
    (hl : a < M a) (hu : M b < b) :
    ∃ c ∈ Set.Ioo a b, M c = c ∧
      ∀ v ≥ a, (M v < v ↔ c < v) ∧ (M v = v ↔ v = c) := by
  let f : ℝ → ℝ := fun v => M v - v
  have hf : ContinuousOn f (Set.Icc a b) := hc.sub continuousOn_id
  have hfa : 0 < f a := sub_pos.mpr hl
  have hfb : f b < 0 := sub_neg.mpr hu
  have h0 : (0 : ℝ) ∈ Set.Icc (f b) (f a) := ⟨hfb.le, hfa.le⟩
  obtain ⟨c, hcIcc, hfc⟩ := intermediate_value_Icc' hab.le hf h0
  have hMc : M c = c := sub_eq_zero.mp hfc
  have hca : c ≠ a := by
    intro h_eq
    rw [h_eq] at hMc
    linarith
  have hcb : c ≠ b := by
    intro h_eq
    rw [h_eq] at hMc
    linarith
  have hcIoo : c ∈ Set.Ioo a b :=
    ⟨lt_of_le_of_ne hcIcc.1 hca.symm, lt_of_le_of_ne hcIcc.2 hcb⟩
  refine ⟨c, hcIoo, hMc, ?_⟩
  intro v hva
  have hv_ici : v ∈ Set.Ici a := hva
  have hc_ici : c ∈ Set.Ici a := hcIoo.1.le
  constructor
  · constructor
    · intro hMv
      by_contra hvc
      have hvle : v ≤ c := not_lt.mp hvc
      have hMle : M c ≤ M v := hm hv_ici hc_ici hvle
      linarith
    · intro hcv
      have hMle : M v ≤ M c := hm hc_ici hv_ici hcv.le
      linarith
  · constructor
    · intro hMv
      rcases lt_trichotomy v c with hlt | heq | hgt
      · have hMle : M c ≤ M v := hm hv_ici hc_ici hlt.le
        linarith
      · exact heq
      · have hMle : M v ≤ M c := hm hc_ici hv_ici hgt.le
        linarith
    · intro hvc
      rw [hvc, hMc]

/-- Exact `{0, 1}` mode-count excess law on `(T_n, T_{n+1}]` for interlaced sequences
`T_n < C_{n+1} < T_{n+1}`. -/
theorem excess (T C : ℕ → ℝ) (hT : StrictMono T) (h0 : C 0 = T 0)
    (h : ∀ n, T n < C (n + 1) ∧ C (n + 1) < T (n + 1))
    (v : ℝ) (n : ℕ) (hl : T n < v) (hu : v ≤ T (n + 1)) :
    {i | T i < v} = Set.Iic n ∧
    {i | C i < v} = Set.Iic (if C (n + 1) < v then n + 1 else n) := by
  have hCT : ∀ k, C k ≤ T k := by
    intro k
    cases k with
    | zero => exact h0.le
    | succ m => exact (h m).2.le
  have hC_mono : StrictMono C := by
    apply strictMono_nat_of_lt_succ
    intro k
    exact lt_of_le_of_lt (hCT k) (h k).1
  constructor
  · ext i
    simp only [Set.mem_ofPred_eq, Set.mem_Iic]
    constructor
    · intro hi
      have hlt : T i < T (n + 1) := lt_of_lt_of_le hi hu
      have hin : i < n + 1 := hT.lt_iff_lt.mp hlt
      omega
    · intro hi
      exact lt_of_le_of_lt (hT.monotone hi) hl
  · by_cases hcn : C (n + 1) < v
    · simp only [hcn, ↓reduceIte]
      ext i
      simp only [Set.mem_ofPred_eq, Set.mem_Iic]
      constructor
      · intro hi
        have hlt : C i < C (n + 2) :=
          lt_of_lt_of_le hi (le_trans hu (h (n + 1)).1.le)
        have hin : i < n + 2 := hC_mono.lt_iff_lt.mp hlt
        omega
      · intro hi
        exact lt_of_le_of_lt (hC_mono.monotone hi) hcn
    · simp only [hcn, ↓reduceIte]
      have hvle : v ≤ C (n + 1) := not_lt.mp hcn
      ext i
      simp only [Set.mem_ofPred_eq, Set.mem_Iic]
      constructor
      · intro hi
        have hlt : C i < C (n + 1) := lt_of_lt_of_le hi hvle
        have hin : i < n + 1 := hC_mono.lt_iff_lt.mp hlt
        omega
      · intro hi
        exact lt_of_le_of_lt (le_trans (hC_mono.monotone hi) (hCT n)) hl

private lemma bernstein5_min9996 (w u c0 c1 c2 c3 c4 c5 : ℝ)
    (hw : 0 ≤ w) (hu : 0 ≤ u) (hwu : w + u = 1)
    (h0 : 79968 ≤ c0) (h1 : 399840 ≤ c1) (h2 : 799680 ≤ c2)
    (h3 : 799680 ≤ c3) (h4 : 399840 ≤ c4) (h5 : 79968 ≤ c5) :
    79968 ≤ c0 * w ^ 5 + c1 * w ^ 4 * u + c2 * w ^ 3 * u ^ 2 +
        c3 * w ^ 2 * u ^ 3 + c4 * w * u ^ 4 + c5 * u ^ 5 := by
  have hsum : w ^ 5 + 5 * w ^ 4 * u + 10 * w ^ 3 * u ^ 2 +
      10 * w ^ 2 * u ^ 3 + 5 * w * u ^ 4 + u ^ 5 = 1 := by
    have hpow : (w + u) ^ 5 = 1 := by rw [hwu, one_pow]
    linarith [show (w + u) ^ 5 = w ^ 5 + 5 * w ^ 4 * u + 10 * w ^ 3 * u ^ 2 +
      10 * w ^ 2 * u ^ 3 + 5 * w * u ^ 4 + u ^ 5 by ring]
  have m0 : 79968 * w ^ 5 ≤ c0 * w ^ 5 :=
    mul_le_mul_of_nonneg_right h0 (pow_nonneg hw 5)
  have m1 : 399840 * w ^ 4 * u ≤ c1 * w ^ 4 * u := by
    have : 399840 * (w ^ 4 * u) ≤ c1 * (w ^ 4 * u) := mul_le_mul_of_nonneg_right h1 (by positivity)
    linarith
  have m2 : 799680 * w ^ 3 * u ^ 2 ≤ c2 * w ^ 3 * u ^ 2 := by
    have : 799680 * (w ^ 3 * u ^ 2) ≤ c2 * (w ^ 3 * u ^ 2) := mul_le_mul_of_nonneg_right h2 (by positivity)
    linarith
  have m3 : 799680 * w ^ 2 * u ^ 3 ≤ c3 * w ^ 2 * u ^ 3 := by
    have : 799680 * (w ^ 2 * u ^ 3) ≤ c3 * (w ^ 2 * u ^ 3) := mul_le_mul_of_nonneg_right h3 (by positivity)
    linarith
  have m4 : 399840 * w * u ^ 4 ≤ c4 * w * u ^ 4 := by
    have : 399840 * (w * u ^ 4) ≤ c4 * (w * u ^ 4) := mul_le_mul_of_nonneg_right h4 (by positivity)
    linarith
  have m5 : 79968 * u ^ 5 ≤ c5 * u ^ 5 :=
    mul_le_mul_of_nonneg_right h5 (pow_nonneg hu 5)
  linarith

/-- Sharp global minimum bound `9996 ≤ P(t)` on `[-1, 1]` for the degree-5
polynomial certificate of the `A = 19/10` asymmetric TM supersolution. -/
theorem asymmetric_cert_min (t : ℝ) (h : t ∈ Set.Icc (-1 : ℝ) 1) :
    9996 ≤ 342860 - 1048402 * t + 258999 * t ^ 2 + 1079089 * t ^ 3 - 252296 * t ^ 4 + 308880 * t ^ 5 := by
  rcases h with ⟨ht_lo, ht_hi⟩
  suffices h8 : 79968 ≤ 8 * (342860 - 1048402 * t + 258999 * t ^ 2 + 1079089 * t ^ 3 - 252296 * t ^ 4 + 308880 * t ^ 5) by
    linarith
  by_cases h0 : t ≤ 0
  · by_cases hm : t ≤ -1 / 2
    · let w := -1 - 2 * t
      let u := 2 * t + 2
      have hpoly : 8 * (342860 - 1048402 * t + 258999 * t ^ 2 + 1079089 * t ^ 3 - 252296 * t ^ 4 + 308880 * t ^ 5) =
          79968 * w ^ 5 + 17297644 * w ^ 4 * u + 53229208 * w ^ 3 * u ^ 2 +
          61878513 * w ^ 2 * u ^ 3 + 31961790 * w * u ^ 4 + 6172029 * u ^ 5 := by
        dsimp [w, u]; ring
      rw [hpoly]
      exact bernstein5_min9996 w u 79968 17297644 53229208 61878513 31961790 6172029
        (by dsimp [w]; linarith) (by dsimp [u]; linarith) (by dsimp [w, u]; ring)
        (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    · have hm' : -1 / 2 ≤ t := le_of_not_ge hm
      let w := -2 * t
      let u := 2 * t + 1
      have hpoly : 8 * (342860 - 1048402 * t + 258999 * t ^ 2 + 1079089 * t ^ 3 - 252296 * t ^ 4 + 308880 * t ^ 5) =
          6172029 * w ^ 5 + 29758500 * w ^ 4 * u + 53065353 * w ^ 3 * u ^ 2 +
          44721230 * w ^ 2 * u ^ 3 + 17908008 * w * u ^ 4 + 2742880 * u ^ 5 := by
        dsimp [w, u]; ring
      rw [hpoly]
      exact bernstein5_min9996 w u 6172029 29758500 53065353 44721230 17908008 2742880
        (by dsimp [w]; linarith) (by dsimp [u]; linarith) (by dsimp [w, u]; ring)
        (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  · have h0' : 0 ≤ t := le_of_not_ge h0
    by_cases hp : t ≤ 1 / 2
    · let w := 1 - 2 * t
      let u := 2 * t
      have hpoly : 8 * (342860 - 1048402 * t + 258999 * t ^ 2 + 1079089 * t ^ 3 - 252296 * t ^ 4 + 308880 * t ^ 5) =
          2742880 * w ^ 5 + 9520792 * w ^ 4 * u + 11172366 * w ^ 3 * u ^ 2 +
          4900235 * w ^ 2 * u ^ 3 + 525992 * w * u ^ 4 + 97431 * u ^ 5 := by
        dsimp [w, u]; ring
      rw [hpoly]
      exact bernstein5_min9996 w u 2742880 9520792 11172366 4900235 525992 97431
        (by dsimp [w]; linarith) (by dsimp [u]; linarith) (by dsimp [w, u]; ring)
        (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    · have hp' : 1 / 2 ≤ t := le_of_not_ge hp
      let w := 2 - 2 * t
      let u := 2 * t - 1
      have hpoly : 8 * (342860 - 1048402 * t + 258999 * t ^ 2 + 1079089 * t ^ 3 - 252296 * t ^ 4 + 308880 * t ^ 5) =
          97431 * w ^ 5 + 448318 * w ^ 4 * u + 4589539 * w ^ 3 * u ^ 2 +
          13399716 * w ^ 2 * u ^ 3 + 14596884 * w * u ^ 4 + 5513040 * u ^ 5 := by
        dsimp [w, u]; ring
      rw [hpoly]
      exact bernstein5_min9996 w u 97431 448318 4589539 13399716 14596884 5513040
        (by dsimp [w]; linarith) (by dsimp [u]; linarith) (by dsimp [w, u]; ring)
        (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)

/-- Positivity on `[-1, 1]` of the degree-5 polynomial certificate for the
`A = 19/10` asymmetric TM supersolution `H(t) = (1 + t)^{9/10} (588 + 187 t - 44 t^2)`. -/
theorem asymmetric_cert (t : ℝ) (h : t ∈ Set.Icc (-1 : ℝ) 1) :
    0 < 342860 - 1048402 * t + 258999 * t ^ 2 + 1079089 * t ^ 3 - 252296 * t ^ 4 + 308880 * t ^ 5 := by
  have hmin := asymmetric_cert_min t h
  linarith

end DielectricFlux
