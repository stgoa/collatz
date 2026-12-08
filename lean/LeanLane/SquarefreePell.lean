import LeanLane.QuarticEdge
import Mathlib.NumberTheory.Pell
import Mathlib.Tactic.LinearCombination

/-!
# Recovering a division exponent from a squarefree edge and its parity

For the genuine positive odd step, the squarefree part of the product of the two
ends and the parity of the division exponent determine the full exponent.
-/

namespace LeanLane.SquarefreePell

open LeanLane.QuarticEdge

/-- The squarefree part obtained by reducing each prime valuation modulo two. -/
def sf (n : ℕ) : ℕ := n.factorization.prod fun p e => p ^ (e % 2)

theorem eq_sf_mul_sq {n : ℕ} (hn : 0 < n) : ∃ s : ℕ, n = sf n * s ^ 2 := by
  refine ⟨n.factorization.prod (fun p e => p ^ (e / 2)), ?_⟩
  calc
    n = n.factorization.prod (· ^ ·) := (Nat.prod_factorization_pow_eq_self hn.ne').symm
    _ = sf n * (n.factorization.prod (fun p e => p ^ (e / 2))) ^ 2 := by
      unfold sf Finsupp.prod
      rw [← Finset.prod_pow, ← Finset.prod_mul_distrib]
      apply Finset.prod_congr rfl
      intro p _
      rw [← pow_mul, ← pow_add, Nat.mul_comm (n.factorization p / 2), Nat.mod_add_div]

theorem sf_mul_of_coprime {x y : ℕ} (h : Nat.Coprime x y) :
    sf (x * y) = sf x * sf y := by
  unfold sf
  rw [Nat.factorization_mul_of_coprime h, Finsupp.prod_add_index_of_disjoint]
  exact h.disjoint_primeFactors

/-- The squarefree edge label on the actual odd-only map. -/
def label (x : ℕ) : ℕ := sf (x * nextOdd x)

private theorem pell_trace_odd {b : ℤ} (a : Pell.Solution₁ (4*b)) : a.x % 2 = 1 := by
  by_contra h
  have hx : a.x = 2 * (a.x / 2) := by omega
  have eq := a.prop_x
  nth_rw 1 [hx] at eq
  have : 2 * (2 * ((a.x / 2) ^ 2) - 2 * (b * a.y ^ 2)) = 1 := by linarith only [eq]
  omega

/-- In a Pell power the multiplier of the fundamental second coordinate has
the same parity as the index. -/
private theorem pell_second_multiplier {b : ℤ} (a : Pell.Solution₁ (4*b)) (n : ℕ) :
    ∃ k : ℤ, (a ^ n).y = a.y * k ∧ k % 2 = (n : ℤ) % 2 := by
  induction n with
  | zero => exact ⟨0, by simp, by simp⟩
  | succ n ih =>
    obtain ⟨k, hk, hm⟩ := ih
    refine ⟨(a ^ n).x + k * a.x, ?_, ?_⟩
    · rw [pow_succ, Pell.Solution₁.y_mul, hk]
      ring
    · have h1 := pell_trace_odd (a ^ n)
      have h2 := pell_trace_odd a
      rw [Int.add_emod, Int.mul_emod, h1, h2, hm]
      push_cast
      omega

private theorem pell_odd_index {b : ℤ} (a : Pell.Solution₁ (4*b)) {n : ℕ}
    (hx : (a ^ n).x % 4 = 3) : n % 2 = 1 := by
  by_contra hn
  have hn' : n = n / 2 + n / 2 := by omega
  let t := a ^ (n / 2)
  have hh : (t*t).x = 1 + 4 * (2*b*t.y^2) := by
    rw [Pell.Solution₁.x_mul]
    nlinarith only [t.prop_x]
  rw [hn', pow_add, hh] at hx
  omega

/-- The second coordinates of any two positive Pell solutions with traces
three modulo four are odd multiples of a common positive integer. -/
theorem pell_second_odd_multiples {b : ℤ} (hb : 0 < b) (p q : Pell.Solution₁ (4*b))
    (hpx : 0 < p.x) (hpy : 0 < p.y) (hqx : 0 < q.x) (hqy : 0 < q.y)
    (hp : p.x % 4 = 3) (hq : q.x % 4 = 3) :
    ∃ g k l : ℕ, 0 < g ∧ k % 2 = 1 ∧ l % 2 = 1 ∧
      p.y = (g*k : ℕ) ∧ q.y = (g*l : ℕ) := by
  have hd : 0 < 4*b := by omega
  obtain ⟨a, ha⟩ := Pell.IsFundamental.exists_of_not_isSquare hd
    ((Pell.exists_iff_not_isSquare hd).mp ⟨p.x, p.y, p.prop, hpy.ne'⟩)
  obtain ⟨n, rfl⟩ := ha.eq_pow_of_nonneg hpx hpy.le
  obtain ⟨m, rfl⟩ := ha.eq_pow_of_nonneg hqx hqy.le
  obtain ⟨k, hk, hk'⟩ := pell_second_multiplier a n
  obtain ⟨l, hl, hl'⟩ := pell_second_multiplier a m
  have hn := pell_odd_index a hp
  have hm := pell_odd_index a hq
  have hy := ha.2.1
  have hkpos : 0 < k := pos_of_mul_pos_right (hk ▸ hpy) hy.le
  have hlpos : 0 < l := pos_of_mul_pos_right (hl ▸ hqy) hy.le
  lift a.y to ℕ using hy.le with g hg
  lift k to ℕ using hkpos.le with k
  lift l to ℕ using hlpos.le with l
  exact ⟨g,k,l, by omega, by omega, by omega, by exact_mod_cast hk, by exact_mod_cast hl⟩


private theorem pell_identity {x y a s h z : ℕ}
    (hd : 2 ^ a * y = 3 * x + 1) (hk : x * y = h * z ^ 2) (hs : s = a % 2) :
    ((6 * x + 1 : ℕ) : ℤ) ^ 2 -
      (4 * ((3 * 2 ^ s * h : ℕ) : ℤ)) * (((2 ^ (a/2) * z : ℕ) : ℤ) ^ 2) = 1 := by
  have hp : (2 : ℕ) ^ s * (2 ^ (a/2)) ^ 2 = 2 ^ a := by
    rw [← pow_mul, ← pow_add]
    congr 1
    omega
  have he : 2 ^ a * (h * z ^ 2) = x * (3 * x + 1) := by
    rw [← hk, ← hd]
    ring
  have hp' : (2 : ℤ) ^ s * (2 ^ (a/2)) ^ 2 = 2 ^ a := by exact_mod_cast hp
  have he' : (2 : ℤ) ^ a * (h * (z : ℤ) ^ 2) = x * (3 * (x : ℤ) + 1) := by
    exact_mod_cast he
  push_cast
  linear_combination -12 * he' - 12 * (h : ℤ) * (z : ℤ)^2 * hp'

private theorem odd_square_factor {x y h z : ℕ} (hx : x % 2 = 1) (hy : y % 2 = 1)
    (hk : x*y = h*z^2) : z % 2 = 1 := by
  have hx' : ¬ 2 ∣ x := by omega
  have hy' : ¬ 2 ∣ y := by omega
  by_contra hz
  have hd : 2 ∣ z := by omega
  have hd' : 2 ∣ x*y := by
    rw [hk, sq, ← mul_assoc]
    exact dvd_mul_of_dvd_right hd _
  exact (Nat.prime_two.dvd_mul.mp hd').elim hx' hy'

private theorem factorization_two_mul_odd {g k : ℕ} (hg : 0 < g) (hk : k % 2 = 1) :
    (g*k).factorization 2 = g.factorization 2 := by
  have hn : ¬ 2 ∣ k := by omega
  rw [Nat.factorization_mul hg.ne' (by omega : k ≠ 0), Finsupp.add_apply,
    Nat.factorization_eq_zero_of_not_dvd hn, add_zero]

/-- Matching actual squarefree labels and exponent parities force equality of
the full division exponents. This theorem has no Diophantine hypotheses. -/
theorem exponent_eq_of_label_eq_of_mod_two {x X : ℕ} (hx : x % 2 = 1) (hX : X % 2 = 1)
    (hl : label x = label X) (hp : exponent x % 2 = exponent X % 2) :
    exponent x = exponent X := by
  let y := nextOdd x
  let Y := nextOdd X
  have edge := actual_edge hx
  have Edge := actual_edge hX
  have hy : y % 2 = 1 := edge.target_odd
  have hY : Y % 2 = 1 := Edge.target_odd
  let h := label x
  obtain ⟨z,hz⟩ := eq_sf_mul_sq (Nat.mul_pos (by omega : 0 < x) (by omega : 0 < y))
  obtain ⟨Z,hZ⟩ := eq_sf_mul_sq (Nat.mul_pos (by omega : 0 < X) (by omega : 0 < Y))
  change x * y = h * z ^ 2 at hz
  change X * Y = label X * Z ^ 2 at hZ
  rw [← hl] at hZ
  have hzo := odd_square_factor hx hy hz
  have hZo := odd_square_factor hX hY hZ
  let s := exponent x % 2
  let b : ℤ := (3 * 2 ^ s * h : ℕ)
  let p : Pell.Solution₁ (4*b) := Pell.Solution₁.mk (6*x+1 : ℕ)
    (2 ^ (exponent x / 2) * z : ℕ) (pell_identity edge.division hz rfl)
  let q : Pell.Solution₁ (4*b) := Pell.Solution₁.mk (6*X+1 : ℕ)
    (2 ^ (exponent X / 2) * Z : ℕ) (pell_identity Edge.division hZ hp)
  have hpos : 0 < h := by
    by_contra! hc
    have h0 : h = 0 := by omega
    rw [h0,zero_mul] at hz
    rcases Nat.mul_eq_zero.mp hz with h | h <;> omega
  have hb : 0 < b := by dsimp [b]; positivity
  have hzpos : 0 < z := by omega
  have hZpos : 0 < Z := by omega
  have hpx : 0 < p.x := by dsimp [p]; positivity
  have hqx : 0 < q.x := by dsimp [q]; positivity
  have hpy : 0 < p.y := by dsimp [p]; positivity
  have hqy : 0 < q.y := by dsimp [q]; positivity
  have hp4 : p.x % 4 = 3 := by simp [p]; omega
  have hq4 : q.x % 4 = 3 := by simp [q]; omega
  obtain ⟨g,k,l,hg,hk,hl',hk',hl''⟩ :=
    pell_second_odd_multiples hb p q hpx hpy hqx hqy hp4 hq4
  change ((2 ^ (exponent x / 2) * z : ℕ) : ℤ) = (g*k : ℕ) at hk'
  change ((2 ^ (exponent X / 2) * Z : ℕ) : ℤ) = (g*l : ℕ) at hl''
  have h₁ : 2 ^ (exponent x / 2) * z = g*k := by exact_mod_cast hk'
  have h₂ : 2 ^ (exponent X / 2) * Z = g*l := by exact_mod_cast hl''
  have v₁ := congrArg (fun n : ℕ => n.factorization 2) h₁
  have v₂ := congrArg (fun n : ℕ => n.factorization 2) h₂
  simp only [factorization_two_mul_odd (by positivity : 0 < 2 ^ (exponent x / 2)) hzo,
    factorization_two_mul_odd (by positivity : 0 < 2 ^ (exponent X / 2)) hZo,
    factorization_two_mul_odd hg hk, factorization_two_mul_odd hg hl',
    Nat.factorization_pow_self Nat.prime_two] at v₁ v₂
  omega

end LeanLane.SquarefreePell

#print axioms LeanLane.SquarefreePell.pell_second_odd_multiples
#print axioms LeanLane.SquarefreePell.exponent_eq_of_label_eq_of_mod_two
