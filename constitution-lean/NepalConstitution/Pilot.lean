import NepalConstitution.Index

namespace NepalConstitution

/-- Draft ontological annotations, not authoritative legal interpretations. -/
def pilotNorms : List Norm := [
  { id := "np.const.2072.art.1.1", citation := ⟨1, some 1, none⟩,
    modality := .definition, subject := "law", action := "void to extent of inconsistency",
    conditions := ["inconsistent with this Constitution"] },
  { id := "np.const.2072.art.1.2", citation := ⟨1, some 2, none⟩,
    modality := .duty, subject := "every person", action := "uphold this Constitution" },
  { id := "np.const.2072.art.16.2", citation := ⟨16, some 2, none⟩,
    modality := .prohibition, subject := "lawmaker", action := "make a law providing for the death penalty" }
]

theorem pilot_citations_resolve :
    pilotNorms.all (fun n => articles.any (fun a => a.number == n.citation.article)) = true := by
  decide +kernel

/-- Article 1(1): model at the level of a law's individual effects.
The inconsistency predicate must be supplied by legal interpretation. -/
structure SupremacyModel (Effect : Type) where
  inconsistent : Effect → Prop
  void : Effect → Prop
  article1 : ∀ e, inconsistent e → void e

theorem inconsistent_effect_void {E : Type} (m : SupremacyModel E)
    (e : E) (h : m.inconsistent e) : m.void e := m.article1 e h

/-- Article 16(2) prohibits making such a law; it does not assert that violations never occur. -/
def DeathPenaltyLawPermitted (providesDeathPenalty : Bool) : Prop :=
  providesDeathPenalty = false

theorem death_penalty_law_not_permitted : ¬ DeathPenaltyLawPermitted true := by
  unfold DeathPenaltyLawPermitted
  decide +kernel

/-- Article 56(1): levels of government, not a claim about allocation of every power. -/
inductive GovernmentLevel where
  | federation | province | local
  deriving Repr, DecidableEq

/-- Article 83. -/
inductive FederalHouse where
  | representatives | nationalAssembly
  deriving Repr, DecidableEq

/-- Article 84(1)(a)-(b), constitutional capacity, not live occupied seats. -/
def representativesFptp : Nat := 165
def representativesProportional : Nat := 110
def representativesCapacity : Nat := 275

theorem representatives_composition :
    representativesFptp + representativesProportional = representativesCapacity := by decide +kernel

/-- Article 86(2)(a)-(b). Election details and representation constraints are not modeled here. -/
def assemblyElected : Nat := 56
def assemblyNominated : Nat := 3
def assemblyCapacity : Nat := 59

theorem assembly_composition : assemblyElected + assemblyNominated = assemblyCapacity := by
  decide +kernel

/-- Article 274(8), reading the threshold separately in each House.
This numerical condition alone is NOT legal amendment validity. -/
def AmendmentVoteCondition (repTotal repAyes assemblyTotal assemblyAyes : Nat) : Prop :=
  TwoThirds repTotal repAyes ∧ TwoThirds assemblyTotal assemblyAyes

theorem representatives_threshold : TwoThirds 275 184 := by decide +kernel
theorem representatives_one_short : ¬ TwoThirds 275 183 := by decide +kernel
theorem assembly_threshold : TwoThirds 59 40 := by decide +kernel
theorem assembly_one_short : ¬ TwoThirds 59 39 := by decide +kernel

theorem passing_votes : AmendmentVoteCondition 275 184 59 40 :=
  ⟨representatives_threshold, assembly_threshold⟩

/-- A combined vote count must not replace the per-House interpretation. -/
theorem combined_count_is_insufficient :
    TwoThirds (275 + 59) (200 + 23) ∧ ¬ AmendmentVoteCondition 275 200 59 23 := by
  constructor
  · decide +kernel
  · intro h
    have : ¬ TwoThirds 59 23 := by decide +kernel
    exact this h.2

theorem representatives_minimum (ayes : Nat) (h : TwoThirds 275 ayes) : 184 ≤ ayes := by
  unfold TwoThirds at h
  omega

theorem assembly_minimum (ayes : Nat) (h : TwoThirds 59 ayes) : 40 ≤ ayes := by
  unfold TwoThirds at h
  omega

/-- Explicitly demonstrate that the denominator is current membership. -/
theorem vacancy_scenario : TwoThirds 270 180 := by decide +kernel

/-- Article 274(1)-(2): selected substantive guards only. -/
structure AmendmentProposal where
  prejudicesSovereignty : Bool
  prejudicesTerritorialIntegrity : Bool
  prejudicesIndependence : Bool
  prejudicesPopularSovereignty : Bool
  amendsClause274_1 : Bool
  deriving Repr

def SubstantiveGuard (p : AmendmentProposal) : Prop :=
  p.prejudicesSovereignty = false ∧
  p.prejudicesTerritorialIntegrity = false ∧
  p.prejudicesIndependence = false ∧
  p.prejudicesPopularSovereignty = false ∧
  p.amendsClause274_1 = false

theorem cannot_amend_protected_clause (p : AmendmentProposal)
    (h : SubstantiveGuard p) : p.amendsClause274_1 = false := h.2.2.2.2

end NepalConstitution
