import Std

namespace NepalConstitution

/-- Snapshot identity is separate from publication/access dates and legal validity. -/
def edition : String := "nlc-en-second-amendment-2020"

structure ArticleRecord where
  number : Nat
  part : Nat
  titleEn : String
  pdfPage : Nat
  deriving Repr, DecidableEq

inductive Modality where
  | duty | prohibition | permission | right | power | definition
  deriving Repr, DecidableEq

inductive ReviewStatus where
  | draft | bilingualReviewed | legallyReviewed
  deriving Repr, DecidableEq

/-- A pinpoint is not proof that its interpretation is faithful to the source. -/
structure Citation where
  article : Nat
  clause : Option Nat := none
  subclause : Option String := none
  deriving Repr, DecidableEq

structure Norm where
  id : String
  citation : Citation
  modality : Modality
  subject : String
  action : String
  conditions : List String := []
  exceptions : List String := []
  review : ReviewStatus := .draft
  deriving Repr

/-- Vote count uses current total membership, not turnout or fixed constitutional capacity. -/
def TwoThirds (total ayes : Nat) : Prop :=
  0 < total ∧ ayes ≤ total ∧ 2 * total ≤ 3 * ayes

instance (t a : Nat) : Decidable (TwoThirds t a) :=
  inferInstanceAs (Decidable (_ ∧ _ ∧ _))

end NepalConstitution
