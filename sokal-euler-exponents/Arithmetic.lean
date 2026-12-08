import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Arithmetic obligations in proof.md. This file does not formalize
the analytic root separation, interval checker, or the Euler-exponent conjecture. -/
namespace EulerArithmetic

set_option exponentiation.threshold 4096

theorem tail_step (m : ℝ) (hm : 4000 ≤ m) :
    31*(m+2)^2*(m+3)^2 ≤ 32*m^2*(m+1)^2 := by
  have hz : 0 ≤ m-4000 := by linarith
  have he : 32*m^2*(m+1)^2 - 31*(m+2)^2*(m+3)^2 =
      (m-4000)^4 + 15754*(m-4000)^3 + 93046885*(m-4000)^2 +
      244183078140*(m-4000) + 240238152558884 := by ring
  have hp : 0 ≤ (m-4000)^4 + 15754*(m-4000)^3 + 93046885*(m-4000)^2 +
      244183078140*(m-4000) + 240238152558884 := by positivity
  linarith

theorem positive_margin (m : ℝ) (hm : 4000 ≤ m) :
    0 < 19*m^2 - 30300*m - 78400 := by
  have hz : 0 ≤ m-4000 := by linarith
  have he : 19*m^2 - 30300*m - 78400 =
      19*(m-4000)^2 + 121700*(m-4000) + 182721600 := by ring
  have hp : 0 < 19*(m-4000)^2 + 121700*(m-4000) + 182721600 := by positivity
  linarith

theorem derivative_constants :
    (3/2 : ℚ)/(49/100)^2 < 7 ∧ (3 : ℚ)/(49/100)^3 < 26 ∧
    (600/49 : ℚ) < 13 ∧ (4 : ℚ)*(49/2+26) = 202 := by norm_num

set_option maxRecDepth 10000 in
theorem tail_base_even :
    137600 * 4000^2 * 4001^2 * 31^2000 < (32^2000 : ℕ) := by norm_num

set_option maxRecDepth 10000 in
theorem tail_base_odd :
    137600 * 4001^2 * 4002^2 * 31^2000 < (32^2000 : ℕ) := by norm_num

def TailBound (m : ℕ) : Prop :=
  137600*m^2*(m+1)^2*31^(m/2) ≤ 32^(m/2)

theorem tail_step_nat (m : ℕ) (hm : 4000 ≤ m) :
    31*(m+2)^2*(m+3)^2 ≤ 32*m^2*(m+1)^2 := by
  exact_mod_cast tail_step (m : ℝ) (by exact_mod_cast hm)

theorem tail_advance (m : ℕ) (hm : 4000 ≤ m) (h : TailBound m) :
    TailBound (m+2) := by
  have he : (m+2)/2 = m/2+1 := by omega
  unfold TailBound at *
  rw [he, Nat.pow_succ, Nat.pow_succ]
  calc
    137600*(m+2)^2*(m+2+1)^2*(31^(m/2)*31) =
        (31*(m+2)^2*(m+3)^2)*(137600*31^(m/2)) := by ring
    _ ≤ (32*m^2*(m+1)^2)*(137600*31^(m/2)) :=
        Nat.mul_le_mul_right _ (tail_step_nat m hm)
    _ = 32*(137600*m^2*(m+1)^2*31^(m/2)) := by ring
    _ ≤ 32*(32^(m/2)) := Nat.mul_le_mul_left _ h
    _ = 32^(m/2)*32 := by ring

theorem tail_bound (m : ℕ) (hm : 4000 ≤ m) : TailBound m := by
  induction m using Nat.strong_induction_on with
  | h m ih =>
    by_cases hsmall : m < 4002
    · have cases : m = 4000 ∨ m = 4001 := by omega
      rcases cases with rfl | rfl
      · exact le_of_lt tail_base_even
      · exact le_of_lt tail_base_odd
    · have hprev : 4000 ≤ m-2 := by omega
      have h := tail_advance (m-2) hprev (ih (m-2) (by omega) hprev)
      have he : m-2+2 = m := by omega
      simpa only [he] using h

#print axioms tail_step
#print axioms positive_margin
#print axioms derivative_constants
#print axioms tail_base_even
#print axioms tail_base_odd
#print axioms tail_bound



theorem normalization_constants :
    (1/2 : ℚ) + (8/25)*5/(2*(1/4)) < 4 ∧
    ((2*3*12+4*8 : ℚ)/(8*(1/4)*(1/8))) < 512 ∧
    (4 : ℚ)+512*(5/2) < 1300 := by norm_num

theorem shift_constants :
    (999/1000 : ℚ)^4 > 49/50 ∧
    (49/100 : ℚ)*(49/50) > 12/25 ∧
    (1/32 : ℚ)-1/50 = 9/800 := by norm_num

theorem first_difference_margin (x : ℝ) (hx : 3 ≤ x) :
    0 < 12*x-13 := by linarith

theorem second_difference_margin (x : ℝ) (hx : 3 ≤ x) :
    0 < 12*(x^2+1)-26*x := by
  have hz : 0 ≤ x-3 := by linarith
  have he : 12*(x^2+1)-26*x = 12*(x-3)^2+46*(x-3)+42 := by ring
  have hp : 0 < 12*(x-3)^2+46*(x-3)+42 := by positivity
  linarith

theorem third_difference_margin (x : ℝ) (hx : 3 ≤ x) :
    0 < 12*(x^3+3*x)-13*(3*x^2+1) := by
  have hz : 0 ≤ x-3 := by linarith
  have he : 12*(x^3+3*x)-13*(3*x^2+1) =
      12*(x-3)^3+69*(x-3)^2+126*(x-3)+68 := by ring
  have hp : 0 < 12*(x-3)^3+69*(x-3)^2+126*(x-3)+68 := by positivity
  linarith

theorem fourth_difference_margin (x : ℝ) (hx : 3 ≤ x) :
    0 < 12*(x^4+6*x^2+1)-13*(4*x^3+4*x) := by
  have hz : 0 ≤ x-3 := by linarith
  have he : 12*(x^4+6*x^2+1)-13*(4*x^3+4*x) =
      12*(x-3)^4+92*(x-3)^3+252*(x-3)^2+272*(x-3)+72 := by ring
  have hp : 0 < 12*(x-3)^4+92*(x-3)^3+252*(x-3)^2+272*(x-3)+72 := by positivity
  linarith

#print axioms normalization_constants
#print axioms shift_constants
#print axioms first_difference_margin
#print axioms second_difference_margin
#print axioms third_difference_margin
#print axioms fourth_difference_margin

end EulerArithmetic
