#!/usr/bin/env python3
"""Preserve Nepali extraction as quarantined page evidence, never silently repair glyphs."""
import argparse, hashlib, json, subprocess, urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser(); p.add_argument('--fetch',action='store_true'); p.add_argument('--check',action='store_true'); args=p.parse_args()
m=json.loads((ROOT/'data/source-ne-manifest.json').read_text())
pdf=ROOT/'data/source/constitution-ne.pdf'
if args.fetch:
    payload=urllib.request.urlopen(m['url'],timeout=60).read()
    if hashlib.sha256(payload).hexdigest()!=m['sha256']: raise SystemExit('Nepali source changed')
    pdf.write_bytes(payload)
if hashlib.sha256(pdf.read_bytes()).hexdigest()!=m['sha256']: raise SystemExit('Nepali source hash mismatch')
pages=subprocess.check_output(['pdftotext','-layout',str(pdf),'-']).decode().split('\f')
if not pages[-1].strip(): pages.pop()
if len(pages)!=m['pdf_pages']: raise SystemExit('Unexpected Nepali page count')
text=''.join(json.dumps({'source_id':m['id'],'pdf_page':i,'text_raw':text,
    'quality':'quarantined-font-mapping-errors','training_eligible':False},ensure_ascii=False)+'\n' for i,text in enumerate(pages,1))
out=ROOT/'data/nepali-pages.quarantine.jsonl'
if args.check:
    if out.read_text()!=text: raise SystemExit('Stale Nepali extraction')
else: out.write_text(text)
print(f'{len(pages)} Nepali source pages preserved; glyph-corrupted extraction quarantined')
