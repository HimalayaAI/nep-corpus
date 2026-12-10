# Legal context ontology

This project treats a legal text as a versioned, source-grounded context for Nepali AI training data. The Constitution is the first pilot instrument; the same core model is intended to cover Acts, regulations, Gazette notices, bills, judgments, and amendments.

## Layers

1. **Instrument and edition** identify jurisdiction, kind, language, publication/consolidation state, and temporal scope.
2. **Source witness** preserves the original artifact, publisher, retrieval provenance, page locator, and SHA-256 digest.
3. **Provision** represents a hierarchy such as part → article → clause, retaining source language and exact locator.
4. **Norm annotation** records subject, modality, action, conditions, exceptions, temporal scope, and reviewer status. Unknown or disputed interpretations remain explicit.
5. **Evidence citation** connects each annotation and claim to pinpoint source text in a particular witness.
6. **Formal claim** names a Lean proposition and reports what the kernel checked about a declared model. It never silently upgrades a model theorem into a legal conclusion.
7. **Amendment event** will connect dated editions as sourced changes; the pilot does not infer amendment history from a consolidated text.
8. **Review activity and dataset record** preserve human review identity, bilingual/legal evidence, decision, and eligibility state.

The machine-readable vocabulary is [legal-core.jsonld](../ontology/legal-core.jsonld). The generated [Nepal Constitution graph](../output/nepal-constitution.graph.jsonld) contains source-edition metadata, 308 English article provisions, nine schedules, structural parts, candidate cross-references, pending norm annotations, and model claims. Its exporter checks every graph edge and verifies cross-reference target existence within this snapshot.

## Training gate

A record is not eligible because its text is official or a Lean proof compiles. Eligibility requires source-grounded extraction, an identified reviewer and evidence, legal review, bilingual alignment review where relevant, and an explicit approved decision. At this stage every annotation is pending and `training.approved.jsonl` is empty. The Nepali PDF's broken text layer remains quarantined; Nepali quotations transcribed from page images still need independent review.

## Interpretation boundary

The graph faithfully describes what was extracted and what a model assumes. It does not claim that the indexed English consolidation is current law, that candidate references are legally operative, or that formalized examples exhaust a provision's meaning. A full corpus should retain contradictory interpretations as attributed annotations rather than flattening them into a single supposedly neutral fact.
