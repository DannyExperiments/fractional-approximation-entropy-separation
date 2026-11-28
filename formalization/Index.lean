import Std.Tactic

namespace FractionalApproximationEntropy

theorem selected_time_lt_horizon {m width index : Nat}
    (h : index < 2 ^ width) : 2 ^ m * index < 2 ^ (m + width) := by
  rw [Nat.pow_add]
  exact Nat.mul_lt_mul_of_pos_left h (Nat.two_pow_pos m)

theorem distinct_indices_have_distinct_residues {size left right : Nat}
    (hl : left < size) (hr : right < size) (hne : left ≠ right) :
    left % size ≠ right % size := by
  simpa only [Nat.mod_eq_of_lt hl, Nat.mod_eq_of_lt hr] using hne

#print axioms selected_time_lt_horizon
#print axioms distinct_indices_have_distinct_residues

end FractionalApproximationEntropy
