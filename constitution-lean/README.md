# नेपालको संविधान · Nepal Constitution in Lean

A source-grounded legal ontology and Lean 4 pilot forming a formal context layer for Nepali AI training data. The shared schema is designed to extend from the Constitution to statutes, regulations, Gazettes, bills, and judgments.
The project indexes **all 308 articles, 35 parts, and nine schedule headings** of a
specific government-published English snapshot. It formalizes **selected models**,
not the entire legal meaning of the Constitution. Proofs establish properties of
those models; source interpretation remains explicit and reviewable.

## Run end to end

Requirements: Python 3, Git, curl, and Poppler (`pdftotext`). Lean 4.36.0 is pinned;
the bootstrap installs elan locally when needed, without changing your shell profile.

```sh
cd constitution-lean
./scripts/bootstrap.sh
```

For the complete demo, install `uv`, FFmpeg and Manim's Cairo/Pango dependencies,
then run `./scripts/build_all.sh`. Narration is generated with Gemini 3.8 Flash TTS when `GEMINI_API_KEY` is set; otherwise provide chapter WAVs as described in `demo/README.md`.
Open the single-file `output/nepal-constitution-demo.html` directly for the interactive
source/reference explorer. Open `output/explorer.html` for the narrated video companion,
or run `make serve` and visit `http://127.0.0.1:8765/output/explorer.html`.

Existing local checkout:

```sh
./scripts/lake.sh build
python3 scripts/verify.py
python3 scripts/export_corpus.py
```

`output/verification.json` records every checked theorem, rejected mutation, toolchain,
and source-file hashes. `output/axioms.txt` records the kernel axiom audit. No Mathlib
or foreign legal model is required. Research references are pinned clones, not build
dependencies. Source PDFs, toolchains and clones are ignored by the parent Git repo;
manifests and reproducible import scripts are tracked.

## What is here

| Layer | Implemented | Boundary |
|---|---|---|
| Evidence | SHA-256 pinned English and Nepali government PDFs | Snapshot currency is not a claim about all later law |
| Structure | 308 article titles, part membership, PDF pages; nine schedule headings | Schedule text is preserved separately; diagrams and clause trees are not formalized |
| References | Explicit singular `Article N` / `Schedule-N` candidates and checked target existence | Not an exhaustive citation parser; no subclause or temporal validity claim |
| Semantics | Selected Articles 1, 16, 56, 83, 84, 86, 274 | Many rights, exceptions, procedures and judicial interpretations remain unmodeled |
| Proofs | Numbering, uniqueness, references, seat sums, vote thresholds, selected guards | Does not prove legal completeness, real-world compliance or semantic fidelity |
| Bilingual pilot | Three Nepali excerpts transcribed from rendered pages | Independent bilingual/legal review pending |
| Corpus | Reusable JSON-LD legal graph plus research JSONL and separately gated approved-training JSONL | Approved split is initially empty by design |
| Demo | Reproducible Manim animation, narration, uncaptained MP4 | Explains checked examples and their limitations |

Read [the model notes](docs/MODEL.md), [reference research](docs/REFERENCES.md),
and [the animation instructions](demo/README.md).

## Important modeling choices

Article 274's numerical vote condition is modeled **per House**, using the total
number of **then members**. At full constitutional capacity the minimums are
184 of 275 and 40 of 59. This is a draft interpretation of the threshold, not a
complete amendment-validity decision procedure. Provincial consent, timing,
substantive constraints and presidential authentication are separate requirements.

Article 1 is expressed over individual legal effects so that “to the extent of
inconsistency” is not silently expanded into whole-law invalidation. The user of
the model supplies the inconsistency predicate. Article 16 models a prohibition,
not the empirical claim that prohibited conduct cannot happen.

## Nepali source quality

The Nepali PDF renders correctly, but its embedded text mapping substitutes many
characters (`ि` for `ह`, among other errors). The extraction is preserved in
`data/nepali-pages.quarantine.jsonl` and excluded from training. Do not normalize
these errors into invented authoritative text. Three selected excerpts in
`data/annotations.json` were transcribed by the agent from rendered pages 2 and 8;
they still require independent review. `text_ne` in the English article records
remains null until a reviewed article-level alignment exists.

## Extending responsibly

1. Add a versioned source witness and verify its hash and publication metadata.
2. Parse a clause/subclause tree while preserving provisos, explanations and footnotes.
3. Align Nepali and English against rendered pages; record uncertainty and reviewers.
4. Add explicit norm subjects, actions, conditions, exceptions and temporal scope.
5. Write Lean properties plus negative examples that reject plausible mistakes.
6. Run verification and export. Promote to training only with recorded legal and
   bilingual review evidence; a successful Lean build alone is insufficient.

The next substantive tranche is Article 274's complete procedure, including the
interaction of clauses (5), (6), (7) and (8), followed by Article 17's qualified
freedoms and the federal power schedules. Historical amendment replay requires
separate Gazette witnesses, not reconstruction from the current text alone.

Original project code follows the parent repository's stated MIT license. Reference
repositories retain their own licenses. No separate license is asserted for the
Nepali source documents; provenance is recorded separately from code licensing.

## English structural training release

Run `make export` after bootstrapping the pinned PDFs and Lean toolchain. The exporter re-extracts the hashed English PDF, compares its article records to the stored snapshot, and checks one generated Lean theorem per distinct answer before writing the splits.

| Task | Train | Held out |
|---|---:|---:|
| Article to part | 246 | 62 |
| Complete a citation in context | 71 | 21 |

Use [training rows](output/structural.train.jsonl) and [evaluation rows](output/structural.heldout.jsonl) with [Lean proofs](output/StructuralFacts.lean). Each row has a prompt, answer, edition, article pages, part-heading page, source hash and half-open Unicode character offsets into the whitespace-normalized English article. For part membership the span identifies the article heading. For citation completion it covers the missing citation. The kernel checks the answer against the parsed index or reference list. PDF extraction and span anchoring run outside Lean. The holdout measures generalization to different source articles in the same public edition. Model training and accuracy have yet to be evaluated.

All 308 numbered articles are indexed. Legal interpretations and Nepali translations require independent review. The separate legal approval split remains empty.
