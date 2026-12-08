import LeanLane.SquarefreeRecord
import Mathlib.Data.Nat.ModEq

/-! The squarefree edge record of the positive odd Collatz orbit determines its start. -/

namespace LeanLane.SquarefreeOrbit
open LeanLane.QuarticEdge

private theorem two_pow_mod_three (a : ℕ) : 2 ^ a % 3 = 1 + a % 2 := by
  induction a with
  | zero => decide
  | succ a ih =>
    rw [pow_succ, Nat.mul_mod, ih]
    have h := Nat.mod_lt a (by decide : 0 < 2)
    rcases (show a % 2 = 0 ∨ a % 2 = 1 by omega) with hp | hp <;> rw [hp] <;> omega

private theorem output_mod_three {x y a : ℕ} (e : OddEdge x y a) :
    y % 3 = 1 + a % 2 := by
  have h := congrArg (· % 3) e.division
  simp only [Nat.mul_mod (2 ^ a) y, two_pow_mod_three] at h
  have hg : (3*x+1) % 3 = 1 := by omega
  rw [hg] at h
  rcases (show a % 2 = 0 ∨ a % 2 = 1 by omega) with hp | hp <;> rw [hp] at h ⊢ <;> omega

private theorem square_class_mod_three {v d k : ℕ} (hv : v % 3 ≠ 0)
    (h : v = d*k^2) : v % 3 = d % 3 := by
  have hm := congrArg (· % 3) h
  simp only [Nat.mul_mod d, Nat.pow_mod k] at hm
  rcases (show k % 3 = 0 ∨ k % 3 = 1 ∨ k % 3 = 2 by omega) with hk | hk | hk <;>
    rw [hk] at hm <;> omega

/-- The two successive exponent parities have a fixed relation once their common edge label is known. -/
private theorem edge_pair_parity {x y z X Y Z a b A B d k K : ℕ}
    (e : OddEdge x y a) (f : OddEdge y z b) (E : OddEdge X Y A) (F : OddEdge Y Z B)
    (small : y*z = d*k^2) (large : Y*Z = d*K^2) :
    (a % 2 = A % 2) ↔ (b % 2 = B % 2) := by
  have hy := output_mod_three e
  have hz := output_mod_three f
  have hY := output_mod_three E
  have hZ := output_mod_three F
  have prod₁ := Nat.mul_mod y z 3
  have prod₂ := Nat.mul_mod Y Z 3
  rw [hy, hz] at prod₁
  rw [hY, hZ] at prod₂
  have unit : ∀ i j : ℕ, ((1 + i % 2) * (1 + j % 2)) % 3 ≠ 0 := by
    intro i j
    rcases (show i % 2 = 0 ∨ i % 2 = 1 by omega) with hi | hi <;>
      rcases (show j % 2 = 0 ∨ j % 2 = 1 by omega) with hj | hj <;> rw [hi,hj] <;> decide
  have hs := square_class_mod_three (prod₁ ▸ unit a b) small
  have hl := square_class_mod_three (prod₂ ▸ unit A B) large
  have eq := hs.trans hl.symm
  rw [prod₁,prod₂] at eq
  rcases (show a % 2 = 0 ∨ a % 2 = 1 by omega) with ha | ha <;>
    rcases (show A % 2 = 0 ∨ A % 2 = 1 by omega) with hA | hA <;>
    rcases (show b % 2 = 0 ∨ b % 2 = 1 by omega) with hb | hb <;>
    rcases (show B % 2 = 0 ∨ B % 2 = 1 by omega) with hB | hB <;>
    revert eq <;> norm_num [ha, hA, hb, hB]

/-- Equal exponents at every clock force equal residues modulo every power of two. -/
private theorem starting_value_of_equal_exponents {x X a : ℕ → ℕ}
    (ex : ∀ i, OddEdge (x i) (x (i+1)) (a i))
    (eX : ∀ i, OddEdge (X i) (X (i+1)) (a i)) : x 0 = X 0 := by
  have congr_at : ∀ j i, x i ≡ X i [MOD 2^j] := by
    intro j
    induction j with
    | zero =>
      intro i
      simpa using (Nat.modEq_one (a := x i) (b := X i))
    | succ j ih =>
      intro i
      have h := (ih (i+1)).mul_left' (2^(a i))
      have ha := (ex i).exponent_pos
      have hd : 2^(j+1) ∣ 2^(a i)*2^j := by
        rw [← pow_add]
        exact pow_dvd_pow 2 (by omega)
      have hh := h.of_dvd hd
      rw [(ex i).division,(eX i).division] at hh
      apply Nat.ModEq.cancel_left_of_coprime (c := 3)
      · exact ((by decide : Nat.Coprime 2 3).pow_left (j+1)).gcd_eq_one
      · exact hh.add_right_cancel' 1
  have bound := Nat.lt_two_pow_self (n := x 0 + X 0)
  exact (congr_at (x 0 + X 0) 0).eq_of_lt_of_lt (by omega) (by omega)

private theorem recover_initial_state
    {x X a b : ℕ → ℕ}
    (ex : ∀ i, OddEdge (x i) (x (i+1)) (a i))
    (eX : ∀ i, OddEdge (X i) (X (i+1)) (b i))
    (equalRecord : ∀ i, SquarefreePell.sf (x i * x (i+1)) = SquarefreePell.sf (X i * X (i+1)))
    (recoverExponent : ∀ i, a i % 2 = b i % 2 → a i = b i)
    (excludeOpposite : (∀ i, a i % 2 ≠ b i % 2) → False) : x 0 = X 0 := by
  have transfer (i : ℕ) : (a i % 2 = b i % 2) ↔ (a (i+1) % 2 = b (i+1) % 2) := by
    have xpos (j : ℕ) : 0 < x j := by
      have h := (ex j).source_odd
      omega
    have Xpos (j : ℕ) : 0 < X j := by
      have h := (eX j).source_odd
      omega
    obtain ⟨k, hk⟩ := SquarefreePell.eq_sf_mul_sq (Nat.mul_pos (xpos (i+1)) (xpos (i+1+1)))
    obtain ⟨K, hK⟩ := SquarefreePell.eq_sf_mul_sq (Nat.mul_pos (Xpos (i+1)) (Xpos (i+1+1)))
    rw [equalRecord (i+1)] at hk
    exact edge_pair_parity (ex i) (ex (i+1)) (eX i) (eX (i+1)) hk hK
  have initialBit (i : ℕ) : (a i % 2 = b i % 2) ↔ (a 0 % 2 = b 0 % 2) := by
    induction i with
    | zero => rfl
    | succ j ih => exact (transfer j).symm.trans ih
  have h0 : a 0 % 2 = b 0 % 2 := by
    by_contra h
    exact excludeOpposite fun i hi => h ((initialBit i).mp hi)
  have letters (i : ℕ) := recoverExponent i ((initialBit i).mpr h0)
  apply starting_value_of_equal_exponents ex
  exact fun i => letters i ▸ eX i

private theorem orbit_is_odd {n : ℕ} (hn : n % 2 = 1) (i : ℕ) :
    ((nextOdd^[i]) n) % 2 = 1 := by
  induction i with
  | zero => exact hn
  | succ j ih =>
    rw [Function.iterate_succ_apply']
    exact (actual_edge ih).target_odd

/-- Equality of the unmarked squarefree records at every odd clock identifies
two positive odd starting integers. The division exponents are recovered inside the proof. -/
theorem equal_start_of_equal_records {n m : ℕ} (hn : n % 2 = 1) (hm : m % 2 = 1)
    (same : ∀ i : ℕ, SquarefreePell.label ((nextOdd^[i]) n) =
      SquarefreePell.label ((nextOdd^[i]) m)) : n = m := by
  let x := fun i : ℕ => (nextOdd^[i]) n
  let X := fun i : ℕ => (nextOdd^[i]) m
  have ex (i : ℕ) : OddEdge (x i) (x (i+1)) (exponent (x i)) := by
    simpa [x, Function.iterate_succ_apply'] using actual_edge (orbit_is_odd hn i)
  have eX (i : ℕ) : OddEdge (X i) (X (i+1)) (exponent (X i)) := by
    simpa [X, Function.iterate_succ_apply'] using actual_edge (orbit_is_odd hm i)
  have labels (i : ℕ) : SquarefreePell.sf (x i * x (i+1)) = SquarefreePell.sf (X i * X (i+1)) := by
    simpa [x, X, SquarefreePell.label, Function.iterate_succ_apply'] using same i
  exact recover_initial_state ex eX labels
    (fun i => SquarefreePell.exponent_eq_of_label_eq_of_mod_two (orbit_is_odd hn i) (orbit_is_odd hm i) (same i))
    (SquarefreeRecord.no_opposite_along ex eX labels)

#print axioms equal_start_of_equal_records

end LeanLane.SquarefreeOrbit
