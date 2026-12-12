#!/usr/bin/env python3
"""Export and validate the source-linked legal context graph."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'data'; OUT=ROOT/'output'

def load_json(path): return json.loads(path.read_text())
def lines(path): return [json.loads(s) for s in path.read_text().splitlines() if s.strip()]

en=load_json(DATA/'source-manifest.json'); ne=load_json(DATA/'source-ne-manifest.json')
articles=lines(DATA/'articles.en.jsonl'); schedules=lines(DATA/'schedules.en.jsonl')
refs=lines(DATA/'reference-candidates.jsonl'); annotations=load_json(DATA/'annotations.json')
parts={a['part'] for a in articles}
entities=[]
def add(kind,id,**props): entities.append({'@id':id,'@type':kind,**props})
add('LegalInstrument','np.const.2072',title='Constitution of Nepal',jurisdiction='NP',instrumentKind='constitution',languages=['ne','en'],semanticScope='partial-formalization')
add('InstrumentEdition',en['id'],instrument='np.const.2072',language='en',editionLabel=en['edition'],publisher=en['publisher'],sourceURL=en['url'],landingURL=en['landing_url'],retrievedOn=en['retrieved_on'],sha256=en['sha256'],pageCount=en['pdf_pages'],authorityNote=en['authority_note'])
add('InstrumentEdition',ne['id'],instrument='np.const.2072',language='ne',editionLabel=ne['edition'],publisher='Government of Nepal',sourceURL=ne['url'],retrievedOn=ne['retrieved_on'],sha256=ne['sha256'],pageCount=ne['pdf_pages'],authorityNote=ne['quality'],alignmentStatus=ne['alignment_status'])
for m in (en,ne): add('SourceWitness',m['id']+'.pdf',edition=m['id'],format='application/pdf',sha256=m['sha256'],extractionReview='verified-hash')
for p in sorted(parts): add('StructuralPart',f"np.const.2072.part.{p}",instrument='np.const.2072',number=p)
for a in articles:
    aid=a['id']; add('Provision',aid,instrument='np.const.2072',edition=en['id'],provisionKind='article',number=a['article'],part=f"np.const.2072.part.{a['part']}",title=a['title_en'],text=a['text_en'],language='en',sourceWitness=en['id']+'.pdf',sourcePages=[a['pdf_page_start'],a['pdf_page_end']],contentSha256=a['text_sha256'],extractionStatus=a['extraction_status'],legalReviewStatus=a['legal_review_status'],trainingEligible=False)
for s in schedules:
    add('Provision',s['id'],instrument='np.const.2072',edition=en['id'],provisionKind='schedule',number=s['schedule'],title=f"Schedule {s['schedule']}",text=s['text_en'],language='en',sourceWitness=en['id']+'.pdf',sourcePages=[s['pdf_page_start'],s['pdf_page_end']],legalReviewStatus='pending',trainingEligible=False)
provision_ids={e['@id'] for e in entities if e['@type']=='Provision'}
for r in refs:
    target=f"np.const.2072.art.{r['target']}" if r['target_kind']=='article' else f"np.const.2072.schedule.{r['target']}"
    if r['source'] not in provision_ids: raise ValueError(f"Reference source absent: {r['source']}")
    actual=target in provision_ids
    if actual != r['target_in_snapshot']: raise ValueError(f"Reference target mismatch: {r}")
    add('CandidateReference',f"ref:{r['source']}:{r['target_kind']}:{r['target']}:{len(entities)}",source=r['source'],target=target,mention=r['mention'],status=r['status'],targetExistsInSnapshot=actual,reviewStatus='pending')
for a in annotations:
    add('NormAnnotation',a['id'],provision=f"np.const.2072.art.{a['article']}",edition=a['edition'],clause=a['clause'],modality=a['modality'],quoteEnglish=a['quote_en'],quoteNepali=a['quote_ne'],interpretation=a['interpretation'],theorem=('NepalConstitution.'+a['theorem']) if a['theorem'] else None,reviewStatus=a['legal_review_status'],bilingualReviewStatus='pending',trainingEligible=False)
    add('EvidenceCitation',a['id']+'.evidence',annotation=a['id'],witness=('government-ne-second-amendment-2077.pdf' if a['quote_ne'] else en['id']+'.pdf'),page=a['ne_pdf_page'] or next(x['pdf_page_start'] for x in articles if x['article']==a['article']),quoteEnglish=a['quote_en'],quoteNepali=a['quote_ne'],reviewStatus='pending')
    if a['theorem']:
        add('FormalClaim',a['id']+'.claim',annotation=a['id'],leanName='NepalConstitution.'+a['theorem'],claimStatus='kernel-checked-model',semanticFidelity='requires-independent-legal-and-bilingual-review',axiomAudit='output/axioms.txt')
meta={'@context':'../ontology/legal-core.jsonld','@id':'np.const.2072.graph','@type':'LegalKnowledgeGraph','graphVersion':'1.0.0','generatedFrom':'verified source manifests and indexed data','scope':'Structure and selected model annotations; not a complete semantic formalization','entities':entities}
ids={x['@id'] for x in entities}
for x in entities:
    for prop in ('instrument','edition','sourceWitness','part','provision','source','target','annotation','witness'):
        val=x.get(prop)
        if val is not None and val not in ids: raise ValueError(f"Dangling {prop}={val} on {x['@id']}")
if sum(x['@type']=='Provision' and x['provisionKind']=='article' for x in entities)!=308: raise ValueError('Article count mismatch')
if sum(x['@type']=='Provision' and x['provisionKind']=='schedule' for x in entities)!=9: raise ValueError('Schedule count mismatch')
if any(x.get('trainingEligible') for x in entities if x['@type'] in ('Provision','NormAnnotation')): raise ValueError('Unreviewed record marked training eligible')
(OUT/'nepal-constitution.graph.jsonld').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
print(f"Exported {len(entities)} graph entities (308 articles, 9 schedules, {len(refs)} reference candidates, {len(annotations)} pending annotations)")
