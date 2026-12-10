#!/usr/bin/env python3
"""Build, check reproducibility, audit theorem axioms, and require negative Lean cases to fail."""
import hashlib, json, re, subprocess, tempfile
from import_source import extract
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def run(*args):
    result=subprocess.run(args,cwd=ROOT,text=True,capture_output=True)
    if result.returncode:
        raise RuntimeError(f'Command failed: {args}\n{result.stdout}\n{result.stderr}')
    return result.stdout

def main():
    print(run('python3','scripts/import_source.py','--check').strip())
    print(run('python3','scripts/import_nepali.py','--check').strip())
    sources=[ROOT/'NepalConstitution.lean',*sorted((ROOT/'NepalConstitution').glob('*.lean'))]
    # Conservative hygiene scan includes comments; compiled axiom audit below is stronger.
    bad=re.compile(r'\b(sorry|admit|axiom|native_decide|unsafe)\b')
    for p in sources:
        if bad.search(p.read_text()): raise ValueError(f'Forbidden proof escape hatch: {p}')
    print(run('scripts/lake.sh','build').strip())
    names=[]
    for p in sources:
        names += re.findall(r'^theorem (\w+)',p.read_text(),re.M)
    audit='import NepalConstitution\n'+''.join(f'#print axioms NepalConstitution.{n}\n' for n in names)
    (ROOT/'Audit.lean').write_text(audit)
    output=run('scripts/lake.sh','env','lean','Audit.lean')
    audited=re.findall(r"'NepalConstitution\.(\w+)'",output)
    if set(audited)!=set(names): raise ValueError('Axiom audit did not report every theorem')
    allowed={'propext','Quot.sound','Classical.choice'}
    for group in re.findall(r'depends on axioms:\s*\[([^\]]*)\]',output):
        axioms={x.strip() for x in group.split(',') if x.strip()}
        if not axioms <= allowed: raise ValueError(f'Unexpected axioms {axioms-allowed}')
    (ROOT/'output/axioms.txt').write_text(output)
    negative={
      'too_few_representatives':'example : TwoThirds 275 183 := by decide +kernel',
      'too_few_assembly':'example : TwoThirds 59 39 := by decide +kernel',
      'impossible_ayes':'example : TwoThirds 59 60 := by decide +kernel',
      'empty_house':'example : TwoThirds 0 0 := by decide +kernel',
      'wrong_article_count':'example : articles.length = 307 := by decide +kernel',
      'dangling_article':'example : referenceResolves (1, true, 309) = true := by decide +kernel',
      'dangling_schedule':'example : referenceResolves (1, false, 10) = true := by decide +kernel',
      'wrong_seat_sum':'example : representativesFptp + representativesProportional = 274 := by decide +kernel',
    }
    for label,claim in negative.items():
        with tempfile.NamedTemporaryFile(mode='w',suffix='.lean',dir=ROOT/'output',delete=False) as f:
            f.write('import NepalConstitution\nopen NepalConstitution\n'+claim+'\n'); path=Path(f.name)
        try:
            result=subprocess.run(['scripts/lake.sh','env','lean',str(path)],cwd=ROOT,text=True,capture_output=True)
            if result.returncode==0 or 'error:' not in result.stdout or not any(message in result.stdout.lower() for message in ['proposition', '(kernel) application type mismatch']):
                raise ValueError(f'Negative case did not fail as expected: {label}\n{result.stdout}\n{result.stderr}')
        finally: path.unlink()
    source_text=subprocess.check_output(['pdftotext','-layout',str(ROOT/'data/source/constitution-en.pdf'),'-']).decode()
    parser_mutations={
      'missing_article':re.sub(r'(?m)^308\.', '309.', source_text),
      'missing_schedule':source_text.replace('Schedule-9','Schedule-10'),
      'duplicate_article':source_text.replace('2.   Sovereignty', '1.   Sovereignty'),
    }
    for label,mutant in parser_mutations.items():
        try: extract(mutant)
        except ValueError: pass
        else: raise ValueError(f'Parser accepted mutation: {label}')
    articles=[json.loads(x) for x in (ROOT/'data/articles.en.jsonl').read_text().splitlines()]
    annotations=json.loads((ROOT/'data/annotations.json').read_text())
    for r in annotations:
        a=articles[r['article']-1]
        if r['quote_en'] not in ' '.join(a['text_en'].split()): raise ValueError(f'Quote mismatch: {r["id"]}')
        if r['theorem'] and r['theorem'] not in names: raise ValueError('Unknown theorem')
        if r['training_eligible'] or r['legal_review_status']!='pending': raise ValueError('Pilot must remain review-gated')
    run('python3','scripts/build_ontology.py')
    hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()
            for p in [*sources,ROOT/'data/annotations.json',ROOT/'data/articles.en.jsonl',ROOT/'data/source-manifest.json',ROOT/'data/source-ne-manifest.json',ROOT/'data/schedules.en.jsonl',ROOT/'data/reference-candidates.jsonl',ROOT/'data/nepali-pages.quarantine.jsonl',ROOT/'ontology/legal-core.jsonld',ROOT/'scripts/build_ontology.py',ROOT/'output/nepal-constitution.graph.jsonld',ROOT/'lean-toolchain',ROOT/'lakefile.toml']}
    report={'lean_version':run('scripts/lake.sh','env','lean','--version').strip(),
      'article_count':len(articles),'part_count':35,'schedule_heading_count':9,
      'reference_candidates':len((ROOT/'data/reference-candidates.jsonl').read_text().splitlines()),
      'theorems':names,'theorem_count':len(names),'negative_checks':list(negative),
      'negative_checks_rejected':len(negative),'parser_mutations_rejected':list(parser_mutations),'annotation_count':len(annotations),
      'legal_review_status':'pending','full_semantic_formalization':False,'verified_file_sha256':hashes}
    (ROOT/'output/verification.json').write_text(json.dumps(report,indent=2)+'\n')
    print(f'PASS: {len(names)} theorems; {len(negative)} rejected mutations; {len(annotations)} source-linked annotations')

if __name__=='__main__': main()
