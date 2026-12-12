/- A small exact-coordinate model of Schedule 1's opening construction steps.

Source: Constitution of Nepal, government English edition, Schedule 1, PDF p. 185,
items (1)-(2). This formalizes the normalized AB=1 construction frame only; it does
not claim to prove the complete flag, the emblems, or the border construction.
-/
namespace NepalConstitution

structure Point where
  x : Rat
  y : Rat
  deriving DecidableEq, Repr

def flagBaseLength : Rat := 1
def flagA : Point := ⟨0, 0⟩
def flagB : Point := ⟨flagBaseLength, 0⟩
def flagC : Point := ⟨0, flagBaseLength + flagBaseLength / 3⟩
def flagD : Point := ⟨0, flagBaseLength⟩

def displacement (p q : Point) : Point := ⟨p.x - q.x, p.y - q.y⟩
def dot (u v : Point) : Rat := u.x * v.x + u.y * v.y

/-- Schedule 1 item (1): AB is the normalized required base length. -/
theorem flag_base_is_unit : flagB.x - flagA.x = flagBaseLength := by decide +kernel

/-- Schedule 1 item (2): AC is AB plus one third of AB. -/
theorem flag_height_is_four_thirds_base :
    flagC.y - flagA.y = (4 / 3 : Rat) * flagBaseLength := by
  decide +kernel

/-- Schedule 1 item (2): AD is equal to AB. -/
theorem flag_first_mark_equals_base : flagD.y - flagA.y = flagB.x - flagA.x := by decide +kernel

/-- Schedule 1 item (2): the coordinate construction makes AC perpendicular to AB. -/
theorem flag_first_lines_are_perpendicular :
    dot (displacement flagC flagA) (displacement flagB flagA) = 0 := by decide +kernel

end NepalConstitution
