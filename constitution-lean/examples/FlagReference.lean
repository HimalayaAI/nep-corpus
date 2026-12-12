import NepalConstitution.References
open NepalConstitution
example : referenceCandidates.contains (8,false,1) = true := by decide +kernel
example : referenceCandidates.contains (8,false,2) = false := by decide +kernel
example : referenceResolves (8,false,2) = true := by decide +kernel
