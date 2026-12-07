import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Algebraic lemmas used by the written proof.
The tree surgery and the arbitrary-tree theorem are not formalized here. -/

namespace TripletSombor

theorem leaf_splice_squared (d : ℝ) (hd : 3 ≤ d) :
    (d - 1)^2 + 5 < d^2 + 2 := by
  nlinarith

theorem long_splice_margin (d : ℝ) (hd : 3 ≤ d) :
    2 * Real.sqrt 12 - 3 < (d - 1) * Real.sqrt (d^2 + 2) := by
  have h12 : Real.sqrt 12 < 4 := by
    rw [Real.sqrt_lt' (by norm_num : (0 : ℝ) < 4)]
    norm_num
  have hs : 3 < Real.sqrt (d^2 + 2) := by
    rw [Real.lt_sqrt (by norm_num : (0 : ℝ) ≤ 3)]
    nlinarith
  nlinarith [Real.sqrt_nonneg (d^2 + 2)]

theorem short_leg_margin (d : ℝ) (hd : 3 ≤ d) :
    Real.sqrt 12 < Real.sqrt (d^2 + 5) := by
  apply Real.sqrt_lt_sqrt (by norm_num)
  nlinarith

theorem long_leg_margin (d : ℝ) (hd : 3 ≤ d) :
    2 * Real.sqrt 12 < Real.sqrt (d^2 + 8) + 3 := by
  have h12 : Real.sqrt 12 < 7 / 2 := by
    rw [Real.sqrt_lt' (by norm_num : (0 : ℝ) < 7 / 2)]
    norm_num
  have hs : 4 < Real.sqrt (d^2 + 8) := by
    rw [Real.lt_sqrt (by norm_num : (0 : ℝ) ≤ 4)]
    nlinarith
  linarith

theorem two_short_legs_margin (d : ℝ) (hd : 3 ≤ d) :
    Real.sqrt (d^2 + 8) + 3 < 2 * Real.sqrt (d^2 + 5) := by
  have hb0 := Real.sqrt_nonneg (d^2 + 5)
  have hc0 := Real.sqrt_nonneg (d^2 + 8)
  have hb2 := Real.sq_sqrt (show 0 ≤ d^2 + 5 by positivity)
  have hc2 := Real.sq_sqrt (show 0 ≤ d^2 + 8 by positivity)
  have hb3 : 3 < Real.sqrt (d^2 + 5) := by
    rw [Real.lt_sqrt (by norm_num : (0 : ℝ) ≤ 3)]
    nlinarith
  have hd2 : 9 ≤ d^2 := by nlinarith
  have haux : 2 * Real.sqrt (d^2 + 8) < d^2 + 1 := by
    by_contra h
    have h := le_of_not_gt h
    nlinarith [sq_nonneg (d^2 - 9)]
  nlinarith

#print axioms leaf_splice_squared
#print axioms long_splice_margin
#print axioms short_leg_margin
#print axioms long_leg_margin
#print axioms two_short_legs_margin
end TripletSombor
