# Model, evidence and trust boundaries

The intended ontology separates five things: a published source witness; a provision
in a particular edition; an interpretation of that provision; a proposition in Lean;
and a kernel-checked proof of that proposition. None of the latter three silently
changes the publication status of the first two.

Stable IDs use `np.const.2072.art.N` plus clause suffixes, with the edition stored
separately. BS 2072 is the constitutional identifier; it is not an ISO calendar date.
Access date, publication date and legal effective date must not be conflated.

## Formal modules

- `Basic`: article metadata, citation pinpoints, modalities, review states and a
  well-formed two-thirds vote predicate. A zero-member house or votes exceeding
  membership cannot pass.
- `Index`: generated article metadata with count, consecutive numbering, uniqueness,
  part-bound and schedule-numbering proofs.
- `References`: generated explicit reference candidates, target existence proof,
  and rejection of article 309 and schedule 10.
- `Pilot`: normative annotations, supremacy model, death-penalty prohibition,
  government levels, parliamentary chambers and seat totals, voting thresholds,
  and selected substantive amendment guards.

The `SupremacyModel.article1` field is a transparent premise of the model, not a
new Lean axiom. Its theorem derives a consequence under that premise. Similarly,
the protected-clause theorem is a projection from an explicitly defined guard.
Neither theorem independently establishes the correctness of the legal reading.

The numeric threshold proofs include universally quantified minimum bounds, a
vacancy scenario, and a counterexample to pooling both chambers' votes. The combined
count 223/334 passes a pooled two-thirds test, while a split of 200/275 and 23/59
fails the per-House reading. This is a counterexample to a modeling shortcut, **not
a discovered defect in Nepal's Constitution**.

## What verification establishes

The Lean kernel checks the propositions in the project, with no project axioms,
`sorry`, `admit` or `native_decide`. Standard Lean logical axioms are allowlisted in
the audit. Eight invalid claims must fail to compile. Python separately checks PDF
hashes, exact regeneration of derived records, English excerpt membership after
whitespace normalization, annotation/theorem links and export gating. Python
extraction and quote checks are mechanical evidence, not Lean proofs.

The English index is derived by sequential article headings, with exact expected
counts and part/schedule bounds. This prevents silent omission but does not prove
body extraction fidelity. Article body text retains source footnotes and PDF glyph
artifacts. It must be reviewed before use as clean training text. A SHA-256 hash
identifies bytes; it cannot establish their legal authority or truth.

## Corpus contract

`data/annotations.json` is the authored bridge between legal quotations and models.
`output/research.jsonl` exposes those quotations, source pages, interpretations,
review statuses and theorem names. It is suitable for inspection and development.
`output/training.approved.jsonl` contains only records with affirmative eligibility,
legal and bilingual approval, reviewer identity and evidence. Initially there are
no such approvals. Verification intentionally freezes the pilot at pending status;
a promotion workflow must update the validator together with review evidence.

No fabricated source translations, legal defect counts, or completed-proof claims
are added to the parent corpus pipeline. Integrate approved exports only after
versioned review and split/contamination policy have been defined.
