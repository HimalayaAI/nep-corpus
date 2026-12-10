#!/usr/bin/env python3
"""Build one self-contained HTML demo with embedded source and reference data."""
import json, subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
subprocess.run(['python3','scripts/export_corpus.py'],cwd=ROOT,check=True)
def rows(path):return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
data={
 'articles':rows(ROOT/'data/articles.en.jsonl'),
 'annotations':json.loads((ROOT/'data/annotations.json').read_text()),
 'references':rows(ROOT/'data/reference-candidates.jsonl'),
 'source_url':json.loads((ROOT/'data/source-manifest.json').read_text())['url']
}
packed=json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
html=(ROOT/'demo/singlefile.template.html').read_text().replace('__DATA__',packed)
out=ROOT/'output/nepal-constitution-demo.html';out.write_text(html)
print(f'Built single-file demo {out} ({out.stat().st_size:,} bytes; {len(data["articles"])} embedded article records)')
