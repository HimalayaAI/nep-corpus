# Constitution in Lean thread visuals

Five 1200 × 675 share graphics, in thread order. PNGs are ready to attach; matching SVG files are editable sources. The visual system follows HimalayaAI Brand Guidelines v1.1: airy sky-blue gradient, navy and brand-blue typography, subtle terrain and diamond motifs, and the official primary lockup. The lockup wordmark matches the mark width and sits on a clear white safe area. The approved lockup is in `assets/hal-primary-lockup.png`. The claim ledger in `thread-visuals/claims.json` maps every graphic’s factual claims to the underlying project records. `build_thread_assets.py` checks counts and review states before generating the SVGs.

## Attachment order and alt text

1. `thread-visuals/01-context-pilot.png` — A dark editorial diagram shows a five-step path from source edition to provision, evidence, Lean model, and training approval. It describes this work as a partial semantic pilot, with 308 indexed English articles, 23 Lean theorems, and zero approved training records.
2. `thread-visuals/02-structure-and-references.png` — A 308-dot article map draws candidate article-to-article links from the reference data. A side panel reports 98 candidates: 70 article targets and 28 schedule targets. It states that Lean checks target existence, not exact source phrase spans or destination clauses.
3. `thread-visuals/03-bilingual-source-evidence.png` — Two source panels compare the English consolidation (202 PDF pages) with the Nepali original (219 PDF pages). The Nepali text extraction is marked quarantined; three transcribed Nepali quote pairs are marked pending independent bilingual and legal review. No unreviewed quotation is shown.
4. `thread-visuals/04-two-houses-threshold.png` — Two horizontal threshold bars visualize the pilot’s Article 274(8) numerical model: 184 of 275 House of Representatives members and 40 of 59 National Assembly members at full capacity. A separate example shows why adding votes across Houses can hide a per-House failure. The graphic explicitly limits the model’s scope and calls for legal review.
5. `thread-visuals/05-review-gate.png` — A five-stage pipeline shows source, annotation, Lean model, human review, and training approval. It reports seven research examples, seven annotations pending review, and zero approved records.

## Scope

These are evidence-bounded project illustrations, not a claim that Nepal’s Constitution is completely formalized. Counts and statuses refer to the current checked-in source snapshot. They should be updated by rerunning `python3 constitution-lean/social/build_thread_assets.py` whenever source manifests, annotations, proof scope, or training review states change, then re-rendering the SVGs as PNGs.
