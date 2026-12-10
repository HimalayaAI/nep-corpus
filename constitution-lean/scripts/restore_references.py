#!/usr/bin/env python3
"""Restore pinned research checkouts without importing their code into the Lean build."""
import json
from pathlib import Path
import subprocess
ROOT=Path(__file__).resolve().parents[1]
for ref in json.loads((ROOT/'references/manifest.json').read_text()):
    dest=ROOT/'references'/ref['name']
    if dest.exists():
        current=subprocess.check_output(['git','-C',str(dest),'rev-parse','HEAD'],text=True).strip()
        if current!=ref['commit']:
            raise SystemExit(f'{dest}: existing checkout differs; leaving it untouched')
        continue
    subprocess.run(['git','init',str(dest)],check=True)
    def git(*args):
        subprocess.run(['git','-C',str(dest),*args],check=True)
    git('remote','add','origin',ref['url'])
    git('config','remote.origin.promisor','true')
    git('config','remote.origin.partialclonefilter','blob:none')
    git('fetch','--depth','1','--filter=blob:none','origin',ref['commit'])
    if ref['name']=='lean-us-law':
        git('sparse-checkout','set','UsLaw/Kernel')
    git('checkout','--detach','FETCH_HEAD')
print('Pinned references ready')
