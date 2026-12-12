#!/usr/bin/env python3
"""Export research examples and a separate, strictly gated training split."""
import hashlib,json
from pathlib import Path
from export_structural import build as build_structural
import subprocess
ROOT=Path(__file__).resolve().parents[1]
report=json.loads((ROOT/'output/verification.json').read_text())
for name,expected in report['verified_file_sha256'].items():
    if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=expected:
        raise SystemExit(f'Verification stale: {name}; rerun scripts/verify.py')
articles={r['article']:r for r in map(json.loads,(ROOT/'data/articles.en.jsonl').read_text().splitlines())}
annotations=json.loads((ROOT/'data/annotations.json').read_text())
records=[]
for r in annotations:
    a=articles[r['article']]
    records.append(dict(r,source_url=json.loads((ROOT/'data/source-manifest.json').read_text())['url'],
        en_pdf_pages=[a['pdf_page_start'],a['pdf_page_end']],
        formal_statement_status='kernel-checked-model' if r['theorem'] else 'annotation-only',
        semantic_fidelity='requires-independent-legal-and-bilingual-review',
        lean_theorem='NepalConstitution.'+r['theorem'] if r['theorem'] else None))
# Review must carry identity/evidence, not just an eligibility boolean.
approved=[r for r in records if r['training_eligible'] and r['legal_review_status']=='approved'
          and r.get('reviewer') and r.get('review_evidence') and r.get('quote_ne')
          and r.get('bilingual_review_status')=='approved']
for name,rows in [('research.jsonl',records),('training.approved.jsonl',approved)]:
    (ROOT/'output'/name).write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
subprocess.run(['python3','scripts/build_ontology.py'],cwd=ROOT,check=True)
summary={k:report[k] for k in ['article_count','part_count','schedule_heading_count','reference_candidates','theorem_count','negative_checks_rejected','annotation_count']}
summary['structural'] = build_structural()
summary.update(research_records=len(records),approved_training_records=len(approved),
    scope='Complete article index; partial semantic pilot; schedule headings only',
    legal_review_status='pending',source_edition='English second-amendment snapshot; Nepali source quarantined')
(ROOT/'output/demo-data.json').write_text(json.dumps(summary,indent=2)+'\n')
print(f"Structural: {summary['structural']['train']} training, {summary['structural']['heldout']} held out. "
      f"Legal interpretations: {len(records)} research, {len(approved)} approved.")
