#!/usr/bin/env python3
"""Build five evidence-bounded SVG illustrations for the Constitution thread."""
import json, math
from pathlib import Path
from xml.sax.saxutils import escape
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'social/thread-visuals'; OUT.mkdir(parents=True,exist_ok=True)

def read(path): return json.loads(path.read_text())
def rows(path): return [json.loads(x) for x in path.read_text().splitlines() if x.strip()]
report=read(ROOT/'output/verification.json')
summary=read(ROOT/'output/demo-data.json')
refs=rows(ROOT/'data/reference-candidates.jsonl')
anns=read(ROOT/'data/annotations.json')
en=read(ROOT/'data/source-manifest.json'); ne=read(ROOT/'data/source-ne-manifest.json')
articles=rows(ROOT/'data/articles.en.jsonl')
assert len(articles)==report['article_count']==308
assert report['part_count']==35 and report['schedule_heading_count']==9
assert len(refs)==report['reference_candidates']==98
assert all(r['target_in_snapshot'] for r in refs)
assert sum(r['target_kind']=='article' for r in refs)==70
assert sum(r['target_kind']=='schedule' for r in refs)==28
assert len(anns)==summary['research_records']==7
assert sum(bool(a['quote_ne']) for a in anns)==3
assert all(a['legal_review_status']=='pending' and not a['training_eligible'] for a in anns)
assert summary['approved_training_records']==0
assert report['theorem_count']==23 and report['negative_checks_rejected']==8
assert en['pdf_pages']==202 and ne['pdf_pages']==219

BG='#0B1118'; PANEL='#121E28'; INK='#F2F3EF'; MUTED='#B9C4C7'; DIM='#73848D'; TEAL='#78D7C5'; BLUE='#81C7EC'; GOLD='#F3CB7D'; RED='#F09A94'; LINE='#31414B'
def esc(s): return escape(str(s))
def rect(x,y,w,h,fill=PANEL,rx=14,stroke='none',sw=1):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def line(x1,y1,x2,y2,color=LINE,sw=1,opacity=1,dash=None):
 d=f' stroke-dasharray="{dash}"' if dash else ''
 return f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" fill="none" stroke="{color}" stroke-width="{sw}" opacity="{opacity}"{d}/>'
def circle(x,y,r,fill,stroke='none',sw=1,opacity=1):return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{opacity}"/>'
def text(x,y,s,size=20,color=INK,weight=400,family='Inter, Arial, sans-serif',anchor='start',letter=0):
 return f'<text x="{x}" y="{y}" fill="{color}" font-family="{family}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" letter-spacing="{letter}">{esc(s)}</text>'
def multiline(x,y,lines,size=20,color=INK,weight=400,leading=None,family='Inter, Arial, sans-serif'):
 leading=leading or size*1.25
 out=[f'<text x="{x}" y="{y}" fill="{color}" font-family="{family}" font-size="{size}" font-weight="{weight}">']
 for i,s in enumerate(lines):out.append(f'<tspan x="{x}" dy="{0 if i==0 else leading}">{esc(s)}</tspan>')
 out.append('</text>');return ''.join(out)
def chip(x,y,label,color=TEAL,w=None):
 w=w or max(104, len(label)*8.4+28)
 return rect(x,y,w,31,'#1A2B31',15,color,1)+text(x+w/2,y+21,label,13,color,650,anchor='middle',letter=.7)
def frame(num,title,sub):
 return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="675" viewBox="0 0 1200 675" role="img" aria-labelledby="title desc">'
 '<title id="title">'+esc(title)+'</title><desc id="desc">'+esc(sub)+'</desc>'
 '<rect width="1200" height="675" fill="'+BG+'"/>'
 '<path d="M0 553H1200" stroke="'+LINE+'" stroke-width="1" opacity=".55"/>'
 +text(62,48,'HIMALAYA AI',14,TEAL,700,letter=1.8)
 +text(1138,48,'NEPALI CORPUS  /  CONSTITUTION IN LEAN',13,MUTED,550,anchor='end',letter=.7)
 +text(62,635,'SOURCE-BOUNDED PILOT  ·  SEMANTIC COVERAGE IS PARTIAL',13,DIM,550,letter=.65)
 +text(1138,635,'THREAD VISUAL  '+str(num).zfill(2)+'/05',13,DIM,550,anchor='end',letter=.65))
def save(name,content):
 (OUT/(name+'.svg')).write_text(content+'</svg>\n')

# 1 — framing and data lineage, explicitly marked as a pilot.
c=frame(1,'A first Lean pilot for Nepal’s Constitution','A source-grounded legal context pilot for Nepali AI data, not a complete formalization.')
c+=chip(62,82,'FORMAL CONTEXT PILOT',GOLD,202)
c+=multiline(62,164,['A source-grounded','legal context for','Nepali AI.'],53,INK,650,59,'Georgia, serif')
c+=multiline(62,366,['Start with a verified text.','Connect provisions to evidence.','Keep interpretations reviewable.'],20,MUTED,430,31)
c+=rect(62,472,474,59,'#1A252C',11,GOLD,1)
c+=text(84,498,'308 English article records indexed',18,INK,600)
c+=text(84,520,'Selected Lean models · partial semantics',15,GOLD,500)
# Five-stage evidence-to-context ribbon.
stages=[('SOURCE','edition + hash',BLUE),('PROVISION','article + page',TEAL),('EVIDENCE','quote + review',GOLD),('LEAN MODEL','claim + proof',BLUE),('TRAINING','approval gate',RED)]
xs=[658,770,882,994,1106]
for i,(head,sub,col) in enumerate(stages):
 x=xs[i]
 c+=circle(x,304,28,'#15242B',col,2)+text(x,310,str(i+1),16,col,700,anchor='middle')
 c+=text(x,354,head,12,col,700,anchor='middle',letter=.55)
 c+=text(x,378,sub,12,MUTED,450,anchor='middle')
 if i<len(stages)-1:c+=line(x+31,304,xs[i+1]-31,304,DIM,1.5,.8)
c+=text(882,433,'23 Lean theorems checked',16,INK,600,anchor='middle')
c+=text(882,456,'0 records approved for training',15,RED,600,anchor='middle')
c+=text(882,493,'Proofs concern declared models;',13,MUTED,450,anchor='middle')
c+=text(882,513,'legal meaning still needs review.',13,MUTED,450,anchor='middle')
save('01-context-pilot',c)

# 2 — actual 308 article node grid and the 70 article→article candidates; 28 schedule edges are counted separately.
c=frame(2,'308 articles. 98 candidate references.','A faithful structural snapshot: 70 article targets and 28 schedule targets exist in this edition.')
c+=text(62,112,'The English snapshot’s reference map',36,INK,650,'Georgia, serif')
c+=text(62,145,'Every dot is an indexed article · connecting lines are parsed candidate links',17,MUTED)
cols=22; rows_count=math.ceil(308/cols); x0=82;y0=213;dx=29.1;dy=21.2
pos={i+1:(x0+(i%cols)*dx,y0+(i//cols)*dy) for i in range(308)}
# Lines are generated directly from the vetted candidate file, not illustrative fake links.
for r in refs:
 if r['target_kind']!='article':continue
 try:snum=int(r['source'].rsplit('.',1)[1])
 except ValueError:continue
 sx,sy=pos[snum];tx,ty=pos[int(r['target'])]
 c+=line(sx,sy,tx,ty,BLUE,0.85,.15)
for i in range(1,309):
 x,y=pos[i]
 c+=circle(x,y,2.5,TEAL if i in (1,16,84,86,274) else '#A9BBC3',opacity=.78)
# Mark the article models and source map legend.
for i,col in [(1,GOLD),(16,GOLD),(84,BLUE),(86,BLUE),(274,GOLD)]:
 x,y=pos[i];c+=circle(x,y,5,'none',col,1.5)
c+=rect(770,185,368,332,PANEL,16)
c+=text(806,240,'98',64,TEAL,700,'Georgia, serif')
c+=text(806,267,'REFERENCE CANDIDATES',14,MUTED,650,letter=.8)
c+=line(806,289,1096,289,LINE,1)
c+=text(806,324,'70',28,BLUE,700,'Georgia, serif')+text(852,323,'article → article',17,INK,500)
c+=text(806,361,'28',28,GOLD,700,'Georgia, serif')+text(852,360,'article → schedule',17,INK,500)
c+=text(806,399,'98 / 98',20,TEAL,700)+text(895,399,'targets exist in this snapshot',14,MUTED,450)
c+=multiline(806,439,['Lean checks target existence. It does not yet','prove each source phrase span or destination clause.'],14,MUTED,430,22)
c+=text(82,528,'PARTITIONS',12,DIM,700,letter=1.1)
c+=text(190,528,'35 parts',16,INK,550)+text(310,528,'9 schedule headings',16,INK,550)
c+=text(770,544,'Explicit candidates ≠ fully checked citations',14,GOLD,600)
save('02-structure-and-references',c)

# 3 — separate source witnesses, no unreviewed quotation content printed.
c=frame(3,'Two languages. Separate source witnesses.','The official Nepali PDF and English consolidation have distinct hashes, page counts, and alignment states.')
c+=text(62,112,'Bilingual coverage starts with provenance',36,INK,650,'Georgia, serif')
c+=text(62,145,'Keep each language tied to its own edition and page image.',17,MUTED)
# source artifact cards
c+=rect(62,186,502,292,PANEL,18,BLUE,1.3)
c+=chip(88,210,'ENGLISH CONSOLIDATION',BLUE,223)
c+=text(88,292,'202',60,BLUE,700,'Georgia, serif')+text(202,289,'PDF pages',17,MUTED,500)
c+=text(88,332,'Nepal Law Commission',19,INK,600)
c+=text(88,365,'Edition listed through second amendment (2020)',15,MUTED,450)
c+=text(88,409,'SHA-256 pinned',14,TEAL,600)
c+=text(88,438,'Exact hash recorded in source manifest',14,MUTED,450)
c+=rect(636,186,502,292,PANEL,18,GOLD,1.3)
c+=chip(662,210,'NEPALI ORIGINAL',GOLD,177)
c+=text(662,292,'219',60,GOLD,700,'Georgia, serif')+text(777,289,'PDF pages',17,MUTED,500)
c+=text(662,332,'नेपाल · Nepali source',20,INK,600,family="'Devanagari Sangam MN', Inter, sans-serif")
c+=text(662,365,'Page images render; embedded text extraction is unreliable.',15,MUTED,450)
c+=text(662,409,'Corrupted extraction quarantined',14,RED,600)
c+=text(662,438,'Use page images for reviewed transcription.',14,MUTED,450)
# bilingual review bar
c+=rect(62,496,1076,44,'#1C272A',10,'none')
c+=text(84,524,'3',23,GOLD,700,'Georgia, serif')+text(111,523,'Nepali quote pairs transcribed',15,INK,550)
c+=line(462,507,462,530,LINE,1)
c+=text(487,523,'PENDING',14,RED,700,letter=.6)+text(566,523,'independent bilingual + legal review',15,MUTED,500)
c+=text(62,572,'No translation equivalence or training eligibility is inferred from a paired quotation.',15,GOLD,550)
save('03-bilingual-source-evidence',c)

# 4 — transparent arithmetic in the Article 274(8) pilot model.
c=frame(4,'Each House gets its own denominator.','Pilot reading of Article 274(8): the two-thirds numerical condition is applied per House.')
c+=text(62,112,'Article 274(8) · numerical condition only',36,INK,650,'Georgia, serif')
c+=text(62,145,'a = yes votes   ·   n = then-members   ·   model condition: 3a ≥ 2n',17,MUTED)
# Full capacity house threshold bars
for y,label,total,yes,minimum,col in [(225,'House of Representatives',275,184,184,BLUE),(314,'National Assembly',59,40,40,TEAL)]:
 c+=text(74,y,label,19,INK,600)
 c+=text(74,y+30,f'{yes} / {total} yes · minimum {minimum}',16,col,600)
 bx=74;by=y+46;bw=646
 c+=rect(bx,by,bw,12,'#24333C',6)
 threshold=bw*2/3;passed=bw*yes/total
 c+=rect(bx,by,passed,12,col,6)
 c+=line(bx+threshold,by-8,bx+threshold,by+20,GOLD,2,1)
 c+=text(bx+threshold,by+39,'2/3',13,GOLD,600,anchor='middle')
# pooling trap panel
c+=rect(770,183,368,212,PANEL,16,RED,1.2)
c+=chip(796,204,'POOLING SHORTCUT',RED,175)
c+=text(796,278,'200 + 23 = 223',30,INK,650,'Georgia, serif')
c+=text(796,310,'223 / 334 ≥ 2/3  → pooled pass',16,TEAL,600)
c+=text(796,342,'23 / 59 < 40 / 59  → House fails',16,RED,600)
c+=text(796,373,'A model counterexample—not a legal defect.',13,MUTED,500)
# bound statement
c+=rect(62,436,1076,86,'#1A282E',13,'none')
c+=text(88,468,'What this proves',16,TEAL,700)
c+=text(88,496,'The pilot checks the per-House vote model at full constitutional capacity.',16,INK,550)
c+=text(696,468,'What it does not decide',16,GOLD,700)
c+=text(696,496,'Provincial consent, deadlines, other limits, or authentication.',16,INK,550)
c+=text(62,548,'Article 274 interpretation remains a draft and needs independent legal review.',14,GOLD,550)
save('04-two-houses-threshold',c)

# 5 — review gate facts and path into training exports.
c=frame(5,'A proof is not a training approval.','Keep source evidence, interpretation, theorem, and human review as distinct records.')
c+=text(62,112,'From legal text to corpus record',36,INK,650,'Georgia, serif')
c+=text(62,145,'Training examples keep provenance and review attached at every step.',17,MUTED)
steps=[('01','SOURCE','edition · page'),('02','ANNOTATION','rule · quote'),('03','LEAN','model · theorem'),('04','REVIEW','legal + bilingual'),('05','TRAINING','approved record')]
start=92;gap=218
for i,(num,head,sub) in enumerate(steps):
 x=start+i*gap; col=TEAL if i<3 else (GOLD if i==3 else RED)
 c+=circle(x+40,260,38,'#16252A',col,2)+text(x+40,266,num,17,col,700,anchor='middle')
 c+=text(x+40,324,head,15,col,700,anchor='middle',letter=.55)
 c+=text(x+40,351,sub,13,MUTED,500,anchor='middle')
 if i<4:c+=line(x+81,260,x+gap-3,260,DIM,1.5,.8)
# gate between review and train
c+=line(start+3*gap+150,208,start+3*gap+150,370,GOLD,3)
c+=text(start+3*gap+150,397,'GATE',12,GOLD,700,anchor='middle',letter=.8)
# current snapshot metrics
c+=rect(62,429,1076,99,PANEL,15)
c+=text(92,470,'7',35,BLUE,700,'Georgia, serif')+text(127,468,'research examples',16,INK,500)
c+=text(391,470,'0',35,RED,700,'Georgia, serif')+text(426,468,'approved for training',16,INK,500)
c+=text(790,465,'All 7 annotations pending review',16,GOLD,600)
c+=text(790,492,'The approved split is empty by design.',14,MUTED,450)
c+=text(62,562,'Next: align Nepali provisions to page images, then record independent legal and bilingual review.',15,MUTED,500)
save('05-review-gate',c)

# machine-readable claim ledger next to artifacts
ledger={
 'aspect_ratio':'16:9','dimensions_px':[1200,675],
 'source_commit':'d76a7b1592d26957779f29b11501792a826d0e84',
 'guide':'social/THREAD_VISUALS.md',
 'claims':{
  '01-context-pilot':{'facts':['308 English article records','23 Lean theorems checked','0 approved training records'],'sources':['README.md','output/verification.json','output/demo-data.json']},
  '02-structure-and-references':{'facts':['308 articles','35 parts','9 schedule headings','98 candidates: 70 article and 28 schedule','all candidate targets exist in snapshot','exact source phrase and destination clause are not proved'],'sources':['output/verification.json','data/reference-candidates.jsonl','NepalConstitution/References.lean']},
  '03-bilingual-source-evidence':{'facts':['English PDF has 202 pages','Nepali PDF has 219 pages','Nepali text-layer extraction errors quarantined','3 manually transcribed quote pairs, all pending review'],'sources':['data/source-manifest.json','data/source-ne-manifest.json','data/nepali-pages.quarantine.jsonl','data/annotations.json']},
  '04-two-houses-threshold':{'facts':['184/275 and 40/59 are minimum passing counts at full capacity under pilot model','200/275 + 23/59 pooled sum passes but second house fails','other amendment steps out of scope'],'sources':['NepalConstitution/Pilot.lean','data/annotations.json','output/verification.json']},
  '05-review-gate':{'facts':['7 research examples','0 approved training records','7 annotations pending review'],'sources':['output/demo-data.json','data/annotations.json','output/training.approved.jsonl']}
 },
 'render_note':'SVG is editable vector source. PNG raster was rendered with local Chromium at native 1200×675. No image-generation model was used; all diagrams are generated from project data.'
}
(OUT/'claims.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
print(f'Built {len(ledger["claims"])} evidence-mapped SVG graphics in {OUT}')
