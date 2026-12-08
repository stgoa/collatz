import LeanLane.SquarefreePell
import LeanLane.QuarticEdge

/-! # Opposite valuation parities on a common squarefree edge stream -/

namespace LeanLane.SquarefreeRecord

open LeanLane.QuarticEdge (OddEdge alternating_coprime_factors)
open LeanLane.SquarefreePell (sf eq_sf_mul_sq sf_mul_of_coprime)

private theorem edge_coprime {x y a : ℕ} (e : OddEdge x y a) : x.Coprime y := by
  have d := Nat.gcd_dvd_left x y
  have f := Nat.gcd_dvd_right x y
  exact Nat.dvd_one.mp ((Nat.dvd_add_iff_right (dvd_mul_of_dvd_right d 3)).2
    (e.division ▸ dvd_mul_of_dvd_right f (2^a)))

private theorem sf_pos {n : ℕ} (hn : n % 2 = 1) : 0 < sf n := by
  obtain ⟨s,hs⟩ := eq_sf_mul_sq (show 0 < n by omega)
  by_contra! h
  have : sf n = 0 := by omega
  simp [this] at hs
  omega

private theorem core8 {n t u : ℕ} (hn : n % 2 = 1) (h : n = t*u^2) : n % 8 = t % 8 := by
  have odd : u%2=1 := by
    by_contra! hu
    obtain ⟨k,hk⟩ : 2∣u := by omega
    have d : 2∣n := ⟨t*(2*k^2),by rw [h,hk]; ring⟩
    omega
  have hu : u^2 % 8 = 1 := by
    rw [Nat.pow_mod]
    have hh := Nat.mod_lt u (by decide : 0 < 8)
    interval_cases e : u % 8 <;> norm_num <;> omega
  calc n % 8 = ((t%8)*(u^2%8))%8 := by rw [h,Nat.mul_mod]
       _ = t%8 := by simp [hu]

private theorem core3 {n t u : ℕ} (hn : n % 3 ≠ 0) (h : n = t*u^2) : n % 3 = t % 3 := by
  have hu : u^2 % 3 = if u % 3 = 0 then 0 else 1 := by
    rw [Nat.pow_mod]
    have hh := Nat.mod_lt u (by decide : 0 < 3)
    interval_cases e : u % 3 <;> norm_num
  have he : n % 3 = ((t % 3)*(u^2 % 3)) % 3 := by rw [h, Nat.mul_mod]
  rw [hu] at he
  split at he <;> simp_all

private theorem factor_intercept {c x y z a b : ℕ} (e : OddEdge x y a) (f : OddEdge y z b)
    (h : c ∣ x) (k : c ∣ z) : c ∣ 3 + 2^a := by
  have eqn : 2^a*(2^b*z) = 9*x + (3+2^a) := by
    rw [f.division, Nat.mul_add, mul_one]
    have eqx := e.division
    linarith only [congrArg (fun n : ℕ => 3*n) eqx, eqx]
  apply (Nat.dvd_add_iff_right (dvd_mul_of_dvd_right h 9)).2
  rw [←eqn]
  exact dvd_mul_of_dvd_right (dvd_mul_of_dvd_right k _) _

private theorem divis_of_core {c t x : ℕ} (hc : sf x = c*t) (hx : x%2=1) : c ∣ x := by
  obtain ⟨u,hu⟩ := eq_sf_mul_sq (show 0<x by omega)
  exact ⟨t*u^2, by rw [hu,hc,mul_assoc]⟩

private theorem cheap_proportion {x X y Y z Z a b : ℕ} (e : OddEdge x y 1) (E : OddEdge X Y 2)
    (f : OddEdge y z a) (F : OddEdge Y Z b)
    (h : sf x * sf y = sf X * sf Y) (k : sf y * sf z = sf Y * sf Z) :
    7*sf x = 5*sf X := by
  obtain ⟨c,d,t,w,s,_,_,_,_,_,_,cx,dX,dy,cY,cz,dZ⟩ :=
    alternating_coprime_factors (sf_pos e.source_odd) (sf_pos E.source_odd)
      (sf_pos f.source_odd) (sf_pos f.target_odd) h k
  have hc : c ∣ 5 := by
    simpa using factor_intercept e f (divis_of_core cx e.source_odd) (divis_of_core cz f.target_odd)
  have hd : d ∣ 7 := by
    simpa using factor_intercept E F (divis_of_core dX E.source_odd) (divis_of_core dZ F.target_odd)
  have hc' := (Nat.dvd_prime (by decide : Nat.Prime 5)).mp hc
  have hd' := (Nat.dvd_prime (by decide : Nat.Prime 7)).mp hd
  have de : 2*y=3*x+1 := by simpa using e.division
  have DE : 4*Y=3*X+1 := by simpa using E.division
  have ox := e.source_odd
  have oy := e.target_odd
  have oX := E.source_odd
  have oY := E.target_odd
  obtain ⟨u,hu⟩ := eq_sf_mul_sq (show 0<x by omega)
  obtain ⟨v,hv⟩ := eq_sf_mul_sq (show 0<X by omega)
  obtain ⟨r,hr⟩ := eq_sf_mul_sq (show 0<y by omega)
  obtain ⟨s',hs'⟩ := eq_sf_mul_sq (show 0<Y by omega)
  have my := core3 (show y%3≠0 by omega) (dy ▸ hr)
  have mY := core3 (show Y%3≠0 by omega) (cY ▸ hs')
  have mx := core8 ox (cx ▸ hu)
  have mX := core8 oX (dX ▸ hv)
  rcases hc' with rfl | rfl <;> rcases hd' with rfl | rfl <;> omega

private theorem swap_proportion {A B C D f g : ℕ} (ha : 0<A) (h : f*A = g*B)
    (e : A*C=B*D) : g*C = f*D := by
  apply Nat.eq_of_mul_eq_mul_left ha
  calc A*(g*C) = g*(A*C) := by ac_rfl
       _ = (g*B)*D := by rw [e]; ac_rfl
       _ = A*(f*D) := by rw [←h]; ac_rfl

private theorem five_power_odd {a : ℕ} (h : 5 ∣ 3+2^a) : a%2=1 := by
  by_contra! hn
  have ha : a = (a/2)*2 := by omega
  rw [ha, pow_mul] at h
  have hsq := Nat.mod_lt (2^(a/2)) (by decide : 0<5)
  have hh := Nat.dvd_iff_mod_eq_zero.mp h
  rw [Nat.add_mod, Nat.pow_mod] at hh
  interval_cases he : (2^(a/2))%5 <;> norm_num [he] at hh

private theorem four_dvd_step {x y a : ℕ} (e : OddEdge x y a) (ha : 2≤a) : 4 ∣ 3*x+1 := by
  rw [←e.division]
  exact dvd_mul_of_dvd_left (pow_dvd_pow 2 ha) y

private theorem eight_dvd_step {x y a : ℕ} (e : OddEdge x y a) (ha : 3≤a) : 8 ∣ 3*x+1 := by
  rw [←e.division]
  exact dvd_mul_of_dvd_left (pow_dvd_pow 2 ha) y

private theorem oriented_first {x X y Y z Z a b a' b' : ℕ} (e : OddEdge x y a) (E : OddEdge X Y b)
    (f : OddEdge y z a') (_F : OddEdge Y Z b') (hx : 7*sf x=5*sf X) (hz : 7*sf z=5*sf Z)
    (op : a%2≠b%2) : a=1 ∧ X%4=1 ∧ x%8=(3*(X%8))%8 := by
  have five : ∀ {v V : ℕ}, 7*sf v=5*sf V → v%2=1 → 5∣v := by
    intro v V hv ho
    have d : 5∣7*sf v := ⟨sf V,hv⟩
    obtain ⟨t,ht⟩ := (show Nat.Coprime 7 5 by decide).symm.dvd_of_dvd_mul_left d
    exact divis_of_core ht ho
  have hop := five_power_odd (factor_intercept e f (five hx e.source_odd) (five hz f.target_odd))
  have bp := E.exponent_pos
  have d := four_dvd_step E (by omega)
  have ox := e.source_odd
  have oX := E.source_odd
  obtain ⟨u,hu⟩ := eq_sf_mul_sq (show 0<x by omega)
  obtain ⟨v,hv⟩ := eq_sf_mul_sq (show 0<X by omega)
  have ux := core8 ox hu
  have vX := core8 oX hv
  have hm : x%8=(3*(X%8))%8 := by omega
  have ap := e.exponent_pos
  have a1 : a=1 := by
    by_contra! ne
    have dd := four_dvd_step e (by omega)
    omega
  exact ⟨a1,by omega,hm⟩

private theorem exact_cost {x X a b : ℕ → ℕ} (ex : ∀ i, OddEdge (x i) (x (i+1)) (a i))
    (eX : ∀ i, OddEdge (X i) (X (i+1)) (b i)) (op : ∀ i, a i%2 ≠ b i%2)
    (i : ℕ) (h0 : 7*sf (x i)=5*sf (X i)) (h1 : 7*sf (X (i+1))=5*sf (x (i+1)))
    (h2 : 7*sf (x (i+2))=5*sf (X (i+2))) (h3 : 7*sf (X (i+3))=5*sf (x (i+3))) :
    a i=1 ∧ b i=2 := by
  obtain ⟨a1,_,m8⟩ := oriented_first (ex i) (eX i) (ex (i+1)) (eX (i+1)) h0 h2 (op i)
  have next4 := (oriented_first (eX (i+1)) (ex (i+1)) (eX (i+2)) (ex (i+2))
    h1 h3 (Ne.symm (op (i+1)))).2.1
  have ex1 := (ex i).division
  rw [a1] at ex1
  norm_num at ex1
  have xx : X i%8=1 := by omega
  have bpos := (eX i).exponent_pos
  have diff := op i
  have not1 : b i ≠ 1 := by omega
  have b2 : b i=2 := by
    by_contra! ne
    have d := eight_dvd_step (eX i) (by omega)
    omega
  exact ⟨a1,b2⟩

private theorem no_descent (v : ℕ → ℕ) (h : ∀ i, v (i+1) < v i) : False := by
  have ineq (n : ℕ) : v n + n ≤ v 0 := by
    induction n with
    | zero => simp
    | succ n ih => have := h n; omega
  have := ineq (v 0 + 1)
  omega

private theorem exists_cheap {x X a b : ℕ → ℕ} (ex : ∀ i, OddEdge (x i) (x (i+1)) (a i))
    (eX : ∀ i, OddEdge (X i) (X (i+1)) (b i)) (op : ∀ i, a i%2 ≠ b i%2) :
    ∃ i, a i + b i = 3 := by
  by_contra! h
  apply no_descent (fun i => x i * X i)
  intro i
  have ai := (ex i).exponent_pos
  have bi := (eX i).exponent_pos
  have oi := op i
  have neq := h i
  have powbound : 32 ≤ 2^(a i+b i) := Nat.pow_le_pow_right (by decide : 0<2) (show 5≤a i+b i by omega)
  have xpos := (ex i).source_odd
  have Xpos := (eX i).source_odd
  have eqn : 2^(a i+b i)*(x (i+1)*X (i+1))=(3*x i+1)*(3*X i+1) := by
    rw [pow_add]
    calc (2^a i * 2^b i) * (x (i+1) * X (i+1)) =
        (2^a i*x (i+1))*(2^b i*X (i+1)) := by ac_rfl
      _ = _ := by rw [(ex i).division,(eX i).division]
  have bnd := Nat.mul_le_mul (show 3*x i+1≤4*x i by omega) (show 3*X i+1≤4*X i by omega)
  have k := Nat.mul_le_mul_right (x (i+1)*X (i+1)) powbound
  change x (i+1)*X (i+1)<x i*X i
  have yy := (ex i).target_odd
  have YY := (eX i).target_odd
  have pos := Nat.mul_pos (show 0<x (i+1) by omega) (show 0<X (i+1) by omega)
  linarith only [eqn,bnd,k,pos]

private theorem no_two_step_shadow (v : ℕ → ℕ) (h : ∀ i, 8*(v (i+1)+5)=9*(v i+5)) : False := by
  apply no_descent (fun i => (v i+5).factorization 2)
  intro i
  have he := congrArg (fun n : ℕ => n.factorization 2) (h i)
  change (8*(v (i+1)+5)).factorization 2 = (9*(v i+5)).factorization 2 at he
  rw [Nat.factorization_mul (by decide) (by omega),Nat.factorization_mul (by decide) (by omega)] at he
  simp only [Finsupp.add_apply] at he
  have e8 : Nat.factorization 8 2=3 := by
    calc (Nat.factorization 8) 2 = (3 • Nat.factorization 2) 2 :=
           congrArg (fun f : ℕ →₀ ℕ => f 2) (Nat.factorization_pow 2 3)
         _ = 3 := by simp only [Finsupp.smul_apply,smul_eq_mul,Nat.prime_two.factorization_self,mul_one]
  have e9 : Nat.factorization 9 2=0 := Nat.factorization_eq_zero_of_not_dvd (by decide)
  rw [e8,e9] at he
  omega

private theorem oriented_tail {x X a b : ℕ → ℕ} (ex : ∀ i, OddEdge (x i) (x (i+1)) (a i))
    (eX : ∀ i, OddEdge (X i) (X (i+1)) (b i)) (op : ∀ i, a i%2 ≠ b i%2)
    (eqp : ∀ i, sf (x i)*sf (x (i+1))=sf (X i)*sf (X (i+1)))
    (h0 : 7*sf (x 0)=5*sf (X 0)) : False := by
  have ev (n : ℕ) : 7*sf (x (2*n))=5*sf (X (2*n)) := by
    induction n with
    | zero => exact h0
    | succ n ih =>
      have s1 := swap_proportion (sf_pos (ex (2*n)).source_odd) ih (eqp (2*n))
      have s2 := swap_proportion (sf_pos (ex (2*n+1)).source_odd) s1 (eqp (2*n+1))
      simpa [Nat.mul_succ] using s2
  have od (n : ℕ) : 7*sf (X (2*n+1))=5*sf (x (2*n+1)) :=
    (swap_proportion (sf_pos (ex (2*n)).source_odd) (ev n) (eqp (2*n))).symm
  apply no_two_step_shadow (fun n => x (2*n))
  intro n
  have E2 : 7*sf (x (2*n+2))=5*sf (X (2*n+2)) := by simpa [Nat.mul_succ] using ev (n+1)
  have E4 : 7*sf (x (2*n+4))=5*sf (X (2*n+4)) := by
    simpa [Nat.mul_add, Nat.add_assoc] using ev (n+2)
  have O3 : 7*sf (X (2*n+3))=5*sf (x (2*n+3)) := by simpa [Nat.mul_succ,Nat.add_assoc] using od (n+1)
  have A1 := (exact_cost ex eX op (2*n) (ev n) (od n) E2 O3).1
  have A2 := (exact_cost eX ex (fun i => (op i).symm) (2*n+1) (od n) E2 O3 E4).2
  have hx := (ex (2*n)).division
  have hy := (ex (2*n+1)).division
  rw [A1] at hx
  rw [A2] at hy
  norm_num at hx hy
  change 8*(x (2*(n+1))+5)=9*(x (2*n)+5)
  rw [show 2*(n+1)=2*n+1+1 by omega]
  linarith only [hx,hy]

/-- Two exact positive odd trajectories with coincident squarefree labels
cannot maintain opposite valuation parities at every clock. -/
theorem no_opposite_along {x X a b : ℕ → ℕ} (ex : ∀ i, OddEdge (x i) (x (i+1)) (a i))
    (eX : ∀ i, OddEdge (X i) (X (i+1)) (b i))
    (eqh : ∀ i, sf (x i * x (i+1)) = sf (X i * X (i+1)))
    (hop : ∀ i, a i % 2 ≠ b i % 2) : False := by
  have eqp (i : ℕ) : sf (x i)*sf (x (i+1))=sf (X i)*sf (X (i+1)) := by
    simpa only [sf_mul_of_coprime (edge_coprime (ex i)),sf_mul_of_coprime (edge_coprime (eX i))] using eqh i
  obtain ⟨i,hi⟩ := exists_cheap ex eX hop
  have pa := (ex i).exponent_pos
  have pb := (eX i).exponent_pos
  have pair : (a i=1 ∧ b i=2) ∨ (b i=1 ∧ a i=2) := by omega
  rcases pair with ⟨e,f⟩ | ⟨f,e⟩
  · have proportion := cheap_proportion (e ▸ ex i) (f ▸ eX i) (ex (i+1)) (eX (i+1)) (eqp i) (eqp (i+1))
    exact oriented_tail (x := fun n => x (i+n)) (X := fun n => X (i+n))
      (fun n => ex (i+n)) (fun n => eX (i+n)) (fun n => hop (i+n)) (fun n => eqp (i+n)) proportion
  · have proportion := cheap_proportion (f ▸ eX i) (e ▸ ex i) (eX (i+1)) (ex (i+1))
      (eqp i).symm (eqp (i+1)).symm
    exact oriented_tail (x := fun n => X (i+n)) (X := fun n => x (i+n))
      (fun n => eX (i+n)) (fun n => ex (i+n)) (fun n => (hop (i+n)).symm) (fun n => (eqp (i+n)).symm) proportion

end LeanLane.SquarefreeRecord

#print axioms LeanLane.SquarefreeRecord.no_opposite_along
