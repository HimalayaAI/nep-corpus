# Reference projects and provenance

Investigated 10 December 2026. Exact cloned revisions and licenses are in
[`references/manifest.json`](../references/manifest.json).

## US federal law

- User post: https://x.com/lexifinadotcom/status/2129733723381706938
- Explanation: https://lexifina.com/blog/logical-errors-in-us-law
- Repository: https://github.com/lexifina/lean-us-law

Cloned as a shallow, sparse checkout of root documentation and `UsLaw/Kernel`.
The repository is large, and its generated US legal corpus is not needed for Nepal.
Its useful architecture separates structure, references, typed norms, and evidence
categories for findings. Kernel proofs, mechanical checks and human readings must
not be reported as if they were the same kind of evidence. License: CC0-1.0.
We inspected its model; we did not build or independently validate its reported results.

## Indian constitution

- User post: https://x.com/kuberwastaken/status/2130939600399106551
- Repository: https://github.com/Kuberwastaken/leanvidhan

Cloned in full at a pinned shallow revision. Useful ideas include amendment replay,
source-backed quotations and mutation testing. Its README describes 2,955 rejected
mutations of amendment history, rather than 2,955 proven constitutional errors.
It uses core Lean without Mathlib. License: Apache-2.0. Its Indian legal assumptions
are not imported into the Nepal model. We did not build its whole proof corpus.

Direct X fetching failed in the web tool. Post text was recovered through the
FxTwitter API; repository contents, rather than post claims, guided implementation.

## Riemann visualization

- User post: https://x.com/b1rkh0ff/status/2124830445389119988
- Located archival repository: https://github.com/tamnd/riemann-lean

The linked post is a visualization/claim, with no reusable legal library in its text.
The archival repository explicitly describes a *claimed* proof. We did not audit
that mathematical result or clone its enormous unrelated proof corpus. It is visual
inspiration for presenting dependencies, not a dependency or evidence for this project.

## Nepal sources

- Commission landing page: https://www.lawcommission.gov.np/content/13437/the-constitution-of-nepal/
- English PDF: https://giwmscdnone.gov.np/media/files/Constitution%20of%20Nepal%20%282nd%20amd.%20English%29_xf33zb3.pdf
- Nepali PDF: https://giwmscdnone.gov.np/media/files/Constitution-of-Nepal-2072-1676266091.pdf

Both list first and second amendments. Separate manifests record their exact bytes,
page counts and quality limitations. These sources were acquired independently;
we have not established complete bilingual equivalence or replayed Gazette changes.

## Design rationale

Use the small trusted Lean kernel for what can be stated precisely. Preserve legal
meaning, ambiguity, source language and reviewer judgments as separate, visible
metadata. The resulting corpus can teach an AI to distinguish a source, a model,
a conditional theorem and an unresolved interpretation.
