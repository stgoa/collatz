import Mathlib.Data.Nat.Factorization.Induction
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# Two adjacent fourth-power edge-label matches

In the positive odd-only map, two consecutive matched edges cannot both have
combined division cost three. The proof uses Bennett's uniqueness theorem as
an explicit proposition and derives all remaining hypotheses from the map.
-/

namespace LeanLane.QuarticEdge

/-- The product of the prime powers of `n` with exponents reduced modulo four. -/
def K4 (n : ℕ) : ℕ := n.factorization.prod fun p e => p ^ (e % 4)

/-- Each positive integer is its fourth-power-free part times a fourth power. -/
theorem eq_K4_mul_fourth {n : ℕ} (hn : 0 < n) : ∃ s : ℕ, n = K4 n * s ^ 4 := by
  refine ⟨n.factorization.prod (fun p e => p ^ (e / 4)), ?_⟩
  calc
    n = n.factorization.prod (· ^ ·) := (Nat.prod_factorization_pow_eq_self hn.ne').symm
    _ = K4 n * (n.factorization.prod (fun p e => p ^ (e / 4))) ^ 4 := by
      unfold K4 Finsupp.prod
      rw [← Finset.prod_pow, ← Finset.prod_mul_distrib]
      apply Finset.prod_congr rfl
      intro p _
      rw [← pow_mul, ← pow_add, Nat.mul_comm (n.factorization p / 4), Nat.mod_add_div]

/-- The fourth-power-free part is multiplicative on coprime inputs. -/
theorem K4_mul_of_coprime {x y : ℕ} (h : Nat.Coprime x y) :
    K4 (x * y) = K4 x * K4 y := by
  unfold K4
  rw [Nat.factorization_mul_of_coprime h, Finsupp.prod_add_index_of_disjoint]
  exact h.disjoint_primeFactors


/-- The same-sign part of Bennett's binomial Thue uniqueness theorem at exponent four. -/
def BennettQuartic : Prop :=
  ∀ a b p q r s : ℕ, 0 < a → 0 < b → 0 < p → 0 < q → 0 < r → 0 < s →
    a * p ^ 4 = b * q ^ 4 + 1 → a * r ^ 4 = b * s ^ 4 + 1 → p = r ∧ q = s

private theorem fourth_mod16 (a : ℕ) :
    a ^ 4 % 16 = if a % 2 = 0 then 0 else 1 := by
  rw [Nat.pow_mod]
  have h := Nat.mod_lt a (by decide : 0 < 16)
  interval_cases v : a % 16 <;> norm_num <;> omega

private theorem fourth_mod3 (a : ℕ) :
    a ^ 4 % 3 = if a % 3 = 0 then 0 else 1 := by
  rw [Nat.pow_mod]
  have h := Nat.mod_lt a (by decide : 0 < 3)
  interval_cases v : a % 3 <;> norm_num

private theorem odd_core {x t a : ℕ} (h : x = t * a ^ 4) (ho : x % 2 = 1) :
    x % 16 = t % 16 := by
  have eqn : x % 16 = (t % 16 * (a ^ 4 % 16)) % 16 := by rw [h, Nat.mul_mod]
  rw [fourth_mod16] at eqn
  split at eqn
  · simp at eqn
    omega
  · simpa using eqn

private theorem unit_core {x t a : ℕ} (h : x = t * a ^ 4) (hu : x % 3 ≠ 0) :
    x % 3 = t % 3 := by
  have eqn : x % 3 = (t % 3 * (a ^ 4 % 3)) % 3 := by rw [h, Nat.mul_mod]
  rw [fourth_mod3] at eqn
  split at eqn <;> simp_all

/-- Each occurrence of a common factor at two positions bounds it by the two-step trace intercept. -/
private theorem factor_dvd_intercept {f x y z u k : ℕ} (h₀ : f ∣ x) (h₂ : f ∣ z)
    (h : u * (k * z) = 9 * x + y) : f ∣ y := by
  apply (Nat.dvd_add_iff_right (dvd_mul_of_dvd_right h₀ 9)).2
  rw [← h]
  exact dvd_mul_of_dvd_right (dvd_mul_of_dvd_right h₂ k) u

private theorem parts_positive {x f t a : ℕ} (hx : 0 < x) (h : x = f * t * a ^ 4) :
    0 < t ∧ 0 < a := by
  constructor
  · by_contra! hc
    have : t = 0 := by omega
    simp_all
  · by_contra! hc
    have : a = 0 := by omega
    simp_all

private theorem small_three {c d t y Y x X : ℕ}
    (hc : c = 1 ∨ c = 5) (hd : d = 1 ∨ d = 7)
    (hy : y % 3 = (d * t) % 3) (hY : Y % 3 = (c * t) % 3)
    (hx : 2 * y = 3 * x + 1) (hX : 4 * Y = 3 * X + 1) : c = 5 := by
  rcases hc with rfl | h
  · rcases hd with rfl | rfl <;> omega
  · exact h

private theorem small_four {d t x X y Y : ℕ}
    (hd : d = 1 ∨ d = 7) (hx : x % 16 = (5 * t) % 16) (hX : X % 16 = (d * t) % 16)
    (eqx : 2 * y = 3 * x + 1) (eqX : 4 * Y = 3 * X + 1) (ho : y % 2 = 1) (hO : Y % 2 = 1) : d = 7 := by
  rcases hd with rfl | h
  · omega
  · exact h

private theorem second_orientation {t x X y Y z k l : ℕ}
    (hx : x % 16 = (5 * t) % 16) (hX : X % 16 = (7 * t) % 16)
    (eqx : 2 * y = 3 * x + 1) (eqX : 4 * Y = 3 * X + 1) (hO : Y % 2 = 1)
    (hy : k * z = 3 * y + 1) (hz : z % 2 = 1) (hk : k = 2 ∧ l = 4 ∨ k = 4 ∧ l = 2) :
    k = 4 ∧ l = 2 := by
  rcases hk with ⟨rfl, rfl⟩ | h
  · omega
  · exact h

private theorem fourth_contradiction {P Q : ℕ} (h : 49 * P ^ 4 = 50 * Q ^ 4 + 1)
    (hO : (5 * Q ^ 4) % 2 = 1) : False := by
  have hp := fourth_mod16 P
  have hq := fourth_mod16 Q
  split at hp <;> split at hq <;> omega

private theorem step_facts_two {x y : ℕ} (eq : 2 * y = 3 * x + 1) :
    y % 3 ≠ 0 ∧ x % 2 = 1 ∧ 0 < x := by omega

private theorem step_facts_four {x y : ℕ} (eq : 4 * y = 3 * x + 1) :
    y % 3 ≠ 0 ∧ x % 2 = 1 ∧ 0 < x := by omega

private theorem positive_odd {x : ℕ} (ho : x % 2 = 1) : 0 < x := by omega

private theorem two_step_five {x y z k : ℕ} (hx : 2 * y = 3 * x + 1) (hy : k * z = 3 * y + 1) :
    2 * (k * z) = 9 * x + 5 := by omega

private theorem two_step_seven {x y z k : ℕ} (hx : 4 * y = 3 * x + 1) (hy : k * z = 3 * y + 1) :
    4 * (k * z) = 9 * x + 7 := by omega

/-- Two adjacent matched kernels can be split into two reduced factors and three common factors.
Once presented in this form, the local two-cost-three configuration is arithmetically impossible. -/
private theorem no_normalized_pair (hb : BennettQuartic)
    {x X y Y z Z c d t w s A B P Q C D k l : ℕ}
    (h₀ : x = c * t * A ^ 4) (h₀' : X = d * t * B ^ 4)
    (h₁ : y = d * w * P ^ 4) (h₁' : Y = c * w * Q ^ 4)
    (h₂ : z = c * s * C ^ 4) (h₂' : Z = d * s * D ^ 4)
    (hodd : y % 2 = 1) (hOdd : Y % 2 = 1)
    (hodd₂ : z % 2 = 1) (hOdd₂ : Z % 2 = 1)
    (hx : 2 * y = 3 * x + 1) (hX : 4 * Y = 3 * X + 1)
    (hy : k * z = 3 * y + 1) (hY : l * Z = 3 * Y + 1)
    (hkl : (k = 2 ∧ l = 4) ∨ (k = 4 ∧ l = 2)) : False := by
  have hcx : c ∣ x := ⟨t * A ^ 4, by rw [h₀]; ring⟩
  have hcz : c ∣ z := ⟨s * C ^ 4, by rw [h₂]; ring⟩
  have hdX : d ∣ X := ⟨t * B ^ 4, by rw [h₀']; ring⟩
  have hdZ : d ∣ Z := ⟨s * D ^ 4, by rw [h₂']; ring⟩
  have h5 : c ∣ 5 := factor_dvd_intercept hcx hcz (two_step_five hx hy)
  have h7 : d ∣ 7 := factor_dvd_intercept hdX hdZ (two_step_seven hX hY)
  have hc := (Nat.dvd_prime (by decide : Nat.Prime 5)).mp h5
  have hd := (Nat.dvd_prime (by decide : Nat.Prime 7)).mp h7
  obtain ⟨uy, ox, px⟩ := step_facts_two hx
  obtain ⟨uY, oX, pX⟩ := step_facts_four hX
  have c3 := unit_core h₁ uy
  have d3 := unit_core h₁' uY
  have c0 := small_three hc hd c3 d3 hx hX
  subst c
  have c16 := odd_core h₀ ox
  have d16 := odd_core h₀' oX
  have d0 := small_four hd c16 d16 hx hX hodd hOdd
  subst d
  obtain ⟨rfl, rfl⟩ := second_orientation c16 d16 hx hX hOdd hy hodd₂ hkl
  obtain ⟨ht, ha⟩ := parts_positive px h₀
  obtain ⟨_, hb'⟩ := parts_positive pX h₀'
  obtain ⟨hs, hc'⟩ := parts_positive (positive_odd hodd₂) h₂
  obtain ⟨_, hd'⟩ := parts_positive (positive_odd hOdd₂) h₂'
  have p1 : 8 * s * C ^ 4 = 9 * t * A ^ 4 + 1 := by linarith only [h₀, h₂, hx, hy]
  have p2 : 8 * s * D ^ 4 = 9 * t * B ^ 4 + 1 := by linarith only [h₀', h₂', hX, hY]
  obtain ⟨_, rfl⟩ := hb (8 * s) (9 * t) C A D B (Nat.mul_pos (by decide) hs) (Nat.mul_pos (by decide) ht) hc' ha hd' hb' p1 p2
  have residual : w * (49 * P ^ 4) = w * (50 * Q ^ 4) + 1 := by
    linarith only [h₀, h₀', h₁, h₁', hx, hX]
  have hw : w ∣ 1 := (Nat.dvd_add_iff_right (dvd_mul_right w (50 * Q ^ 4))).2
    (residual ▸ dvd_mul_right w (49 * P ^ 4))
  have : w = 1 := Nat.dvd_one.mp hw
  subst w
  simp at h₁ h₁' residual
  exact fourth_contradiction residual (h₁' ▸ hOdd)

private theorem switch_coprime_factors {c d a b : ℕ} (hcd : Nat.Coprime c d)
    (hd : 0 < d) (h : c * a = d * b) : ∃ t, a = d * t ∧ b = c * t := by
  have hdvd : d ∣ c * a := ⟨b, h⟩
  obtain ⟨t, hat⟩ := hcd.symm.dvd_of_dvd_mul_left hdvd
  refine ⟨t, hat, Nat.eq_of_mul_eq_mul_left hd ?_⟩
  calc
    d * b = c * a := h.symm
    _ = d * (c * t) := by rw [hat]; ac_rfl

/-- Suppose two triples of positive integers have equal products on both edges.
The same two coprime factors then alternate between the triples. -/
theorem alternating_coprime_factors {A0 B0 A1 B1 A2 B2 : ℕ}
    (hA0 : 0 < A0) (hB0 : 0 < B0) (hA1 : 0 < A1) (hA2 : 0 < A2)
    (h01 : A0 * A1 = B0 * B1) (h12 : A1 * A2 = B1 * B2) :
    ∃ c d t0 t1 t2 : ℕ, Nat.Coprime c d ∧ 0 < c ∧ 0 < d ∧
      0 < t0 ∧ 0 < t1 ∧ 0 < t2 ∧ A0 = c * t0 ∧ B0 = d * t0 ∧
      A1 = d * t1 ∧ B1 = c * t1 ∧ A2 = c * t2 ∧ B2 = d * t2 := by
  obtain ⟨t0, c, d, ht0, hcd, h0a, h0b⟩ :=
    Nat.exists_coprime' (Nat.gcd_pos_of_pos_left B0 hA0)
  have hc : 0 < c := by by_contra! hz; simp [h0a, Nat.eq_zero_of_le_zero hz] at hA0
  have hd : 0 < d := by by_contra! hz; simp [h0b, Nat.eq_zero_of_le_zero hz] at hB0
  have h1 : c * A1 = d * B1 := by
    apply Nat.eq_of_mul_eq_mul_left ht0
    simpa only [h0a, h0b, mul_assoc, mul_left_comm, mul_comm] using h01
  obtain ⟨t1, h1a, h1b⟩ := switch_coprime_factors hcd hd h1
  have ht1 : 0 < t1 := by by_contra! hz; simp [h1a, Nat.eq_zero_of_le_zero hz] at hA1
  have h2 : d * A2 = c * B2 := by
    apply Nat.eq_of_mul_eq_mul_left ht1
    simpa only [h1a, h1b, mul_assoc, mul_left_comm, mul_comm] using h12
  obtain ⟨t2, h2a, h2b⟩ := switch_coprime_factors hcd.symm hc h2
  have ht2 : 0 < t2 := by by_contra! hz; simp [h2a, Nat.eq_zero_of_le_zero hz] at hA2
  exact ⟨c, d, t0, t1, t2, hcd, hc, hd, ht0, ht1, ht2, h0a, h0b, h1a, h1b, h2a, h2b⟩

/-- Exact odd-only edge data, including the oddness of the quotient that makes
the exponent the full two-adic valuation of 3x + 1. -/
structure OddEdge (x y a : ℕ) : Prop where
  source_odd : x % 2 = 1
  target_odd : y % 2 = 1
  exponent_pos : 0 < a
  division : 2 ^ a * y = 3 * x + 1

private theorem OddEdge.coprime {x y a : ℕ} (edge : OddEdge x y a) : Nat.Coprime x y := by
  have dx := Nat.gcd_dvd_left x y
  have dy := Nat.gcd_dvd_right x y
  have dh : Nat.gcd x y ∣ 1 := (Nat.dvd_add_iff_right (dvd_mul_of_dvd_right dx 3)).2
    (edge.division ▸ dvd_mul_of_dvd_right dy (2 ^ a))
  exact Nat.dvd_one.mp dh

private theorem K4_pos {x : ℕ} (hx : x % 2 = 1) : 0 < K4 x := by
  obtain ⟨r, hr⟩ := eq_K4_mul_fourth (show 0 < x by omega)
  by_contra! hk
  have : K4 x = 0 := by omega
  rw [this, zero_mul] at hr
  omega

private theorem oriented (hb : BennettQuartic) {x X y Y z Z a b : ℕ}
    (e₀ : OddEdge x y 1) (e₀' : OddEdge X Y 2)
    (e₁ : OddEdge y z a) (e₁' : OddEdge Y Z b) (hab : a + b = 3)
    (m₀ : K4 (x * y) = K4 (X * Y)) (m₁ : K4 (y * z) = K4 (Y * Z)) : False := by
  rw [K4_mul_of_coprime e₀.coprime, K4_mul_of_coprime e₀'.coprime] at m₀
  rw [K4_mul_of_coprime e₁.coprime, K4_mul_of_coprime e₁'.coprime] at m₁
  obtain ⟨c, d, t, w, s, _, _, _, _, _, _, f₀, f₀', f₁, f₁', f₂, f₂'⟩ :=
    alternating_coprime_factors (K4_pos e₀.source_odd) (K4_pos e₀'.source_odd)
      (K4_pos e₁.source_odd) (K4_pos e₁.target_odd) m₀ m₁
  obtain ⟨A, h₀⟩ := eq_K4_mul_fourth (positive_odd e₀.source_odd)
  obtain ⟨B, h₀'⟩ := eq_K4_mul_fourth (positive_odd e₀'.source_odd)
  obtain ⟨P, h₁⟩ := eq_K4_mul_fourth (positive_odd e₁.source_odd)
  obtain ⟨Q, h₁'⟩ := eq_K4_mul_fourth (positive_odd e₁'.source_odd)
  obtain ⟨C, h₂⟩ := eq_K4_mul_fourth (positive_odd e₁.target_odd)
  obtain ⟨D, h₂'⟩ := eq_K4_mul_fourth (positive_odd e₁'.target_odd)
  have pair : (a = 1 ∧ b = 2) ∨ (a = 2 ∧ b = 1) := by
    have := e₁.exponent_pos
    have := e₁'.exponent_pos
    omega
  apply no_normalized_pair hb (f₀ ▸ h₀) (f₀' ▸ h₀') (f₁ ▸ h₁)
    (f₁' ▸ h₁') (f₂ ▸ h₂) (f₂' ▸ h₂') e₁.source_odd e₁'.source_odd
    e₁.target_odd e₁'.target_odd (by simpa using e₀.division)
    (by simpa using e₀'.division) e₁.division e₁'.division
  rcases pair with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> decide

/-- Two pairs of consecutive, genuine odd-only steps cannot have the same two
fourth-power-free edge labels if both pairs of valuation sums equal three.
The only external arithmetic input is Bennett's stated uniqueness theorem. -/
theorem no_two_matched_cost_three (hb : BennettQuartic) {x X y Y z Z a b c d : ℕ}
    (e₀ : OddEdge x y a) (e₀' : OddEdge X Y b)
    (e₁ : OddEdge y z c) (e₁' : OddEdge Y Z d)
    (h₀ : a + b = 3) (h₁ : c + d = 3) :
    ¬ (K4 (x * y) = K4 (X * Y) ∧ K4 (y * z) = K4 (Y * Z)) := by
  rintro ⟨m₀, m₁⟩
  have ha := e₀.exponent_pos
  have hb' := e₀'.exponent_pos
  have perm : (a = 1 ∧ b = 2) ∨ (a = 2 ∧ b = 1) := by omega
  rcases perm with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · exact oriented hb e₀ e₀' e₁ e₁' h₁ m₀ m₁
  · exact oriented hb e₀' e₀ e₁' e₁ (by omega) m₀.symm m₁.symm

/-- The full division exponent and positive odd-only map, calculated on natural numbers. -/
def exponent (x : ℕ) : ℕ := (3 * x + 1).factorization 2

def nextOdd (x : ℕ) : ℕ := (3 * x + 1) / 2 ^ exponent x

def label (x : ℕ) : ℕ := K4 (x * nextOdd x)

theorem actual_edge {x : ℕ} (ho : x % 2 = 1) : OddEdge x (nextOdd x) (exponent x) := by
  have pos : 3 * x + 1 ≠ 0 := by omega
  have hnot := Nat.not_dvd_ordCompl Nat.prime_two pos
  refine ⟨ho, ?_, Nat.prime_two.factorization_pos_of_dvd pos (by omega), ?_⟩
  · change ¬ 2 ∣ nextOdd x at hnot
    omega
  · exact Nat.ordProj_mul_ordCompl_eq_self (3 * x + 1) 2

/-- Canonical-map version. No factorization witnesses or putative prime supports are supplied. -/
theorem two_cheap_edges_cannot_match (hb : BennettQuartic) {x X : ℕ}
    (hx : x % 2 = 1) (hX : X % 2 = 1)
    (first : exponent x + exponent X = 3)
    (second : exponent (nextOdd x) + exponent (nextOdd X) = 3) :
    ¬ (label x = label X ∧ label (nextOdd x) = label (nextOdd X)) :=
  no_two_matched_cost_three hb (actual_edge hx) (actual_edge hX)
    (actual_edge (actual_edge hx).target_odd) (actual_edge (actual_edge hX).target_odd)
    first second

end LeanLane.QuarticEdge

#print axioms LeanLane.QuarticEdge.eq_K4_mul_fourth
#print axioms LeanLane.QuarticEdge.K4_mul_of_coprime
#print axioms LeanLane.QuarticEdge.alternating_coprime_factors
#print axioms LeanLane.QuarticEdge.no_two_matched_cost_three
#print axioms LeanLane.QuarticEdge.two_cheap_edges_cannot_match
