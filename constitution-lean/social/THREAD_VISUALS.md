# Constitution in Lean thread visuals

Five 1200 × 675 share graphics, in thread order. PNGs are ready to attach; matching SVG files are editable sources. The visual system follows HimalayaAI Brand Guidelines v1.1: airy sky-blue gradient, navy and brand-blue typography, subtle terrain and diamond motifs, and the official primary lockup. The lockup wordmark matches the mark width and sits on a clear white safe area. The approved lockup is in `assets/hal-primary-lockup.png`. The claim ledger in `thread-visuals/claims.json` maps every graphic’s factual claims to the underlying project records. `build_thread_assets.py` checks counts and review states before generating the SVGs.

## Attachment order and alt text

1. `thread-visuals/01-context-pilot.png` — A diagram shows a five-step path from source edition to provision, evidence, Lean model, and training approval. It describes this work as a structural pilot, with 308 indexed English articles, 28 pilot theorems, 317 structural training facts and 83 held out.
2. `thread-visuals/02-structure-and-references.png` — A 308-dot article map draws candidate article-to-article links from the reference data. A side panel reports 98 candidates: 70 article targets and 28 schedule targets. It states that Lean checks target existence, not exact source phrase spans or destination clauses.
3. `thread-visuals/03-bilingual-source-evidence.png` — Two source panels compare the English consolidation (202 PDF pages) with the Nepali original (219 PDF pages). The Nepali text extraction is marked quarantined; three transcribed Nepali quote pairs are marked pending independent bilingual and legal review. No unreviewed quotation is shown.
4. `thread-visuals/04-flag-geometry.png` — Schedule 1 item (2) is visualized as a right angle and an exact 4/3 length ratio. The adjacent flag is cropped from the government English edition, page 185. The graphic says the remaining construction and emblem placement are still open.
5. `thread-visuals/05-review-gate.png` — A five-stage pipeline shows source, annotation, Lean model, human review, and training approval. It reports 317 structural training facts, 83 held out and seven legal annotations pending review.

## Scope

These are evidence-bounded project illustrations, not a claim that Nepal’s Constitution is completely formalized. Counts and statuses refer to the current checked-in source snapshot. They should be updated by rerunning `python3 constitution-lean/social/build_thread_assets.py` whenever source manifests, annotations, proof scope, or training review states change, then re-rendering the SVGs as PNGs.

## Release thread

1. We indexed all 308 articles in the government English edition of Nepal’s Constitution. Our first structural corpus has 317 training facts and 83 held-out facts. Every answer has source evidence and a proposition checked by Lean.
2. Where does Article 8(2) send you for the instructions to draw Nepal’s flag? Schedule 1. Change the answer to Schedule 2 and an existence check still passes. Lean can distinguish the recorded Article 8 citation from that altered link.
3. English and Nepali evidence travel with their own editions and page references. Three Nepali quotation pairs await independent review. This release’s structural training questions are in English.
4. Schedule 1 gives a precise first step in the flag construction: AC is perpendicular to AB and equals AB plus one third of AB. Our normalized Lean model checks the right angle and four-thirds ratio. The complete flag shown is from the government edition; the remaining construction is still open.
5. The structural tasks ask which part contains an article or which citation completes a passage. We reserved 62 whole articles for evaluation. All seven legal annotations await independent review. Data, proofs and demo source: https://github.com/HimalayaAI/nep-corpus/tree/codex/multimodal-dataset-compiler/constitution-lean
