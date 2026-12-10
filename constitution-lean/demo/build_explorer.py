#!/usr/bin/env python3
"""Produce a standalone local research explorer with embedded, verified snapshot data."""
import json,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
subprocess.run(['python3','scripts/export_corpus.py'],cwd=ROOT,check=True)
data={'summary':json.loads((ROOT/'output/demo-data.json').read_text()),
      'articles':[json.loads(s) for s in (ROOT/'data/articles.en.jsonl').read_text().splitlines()],
      'annotations':json.loads((ROOT/'data/annotations.json').read_text()),
      'source_url':json.loads((ROOT/'data/source-manifest.json').read_text())['url']}
serialized=json.dumps(data,ensure_ascii=False).replace('<','\\u003c')
html=(ROOT/'demo/explorer.template.html').read_text().replace('__DATA__',serialized)
(ROOT/'output/explorer.html').write_text(html)
print('Built output/explorer.html')
