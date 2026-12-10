#!/usr/bin/env python3
"""Generate expressive narration with Gemini 3.8 Flash TTS; API keys stay in environment."""
import argparse
import base64
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
API = 'https://generativelanguage.googleapis.com/v1beta/interactions'
MODEL = 'gemini-3.8-flash-tts'
VOICE = 'Kore'
STYLE = ('Warm, confident documentary narrator. Clear international English with a gentle South Asian cadence. '
         'Unhurried educational delivery, precise consonants, natural pauses, expressive emphasis on contrasts and numbers. '
         'Sound like a polished science explainer, never like a commercial.')

def request(text):
    key = os.environ.get('GEMINI_API_KEY') or os.environ.get('GOOGLE_API_KEY')
    if not key:
        raise SystemExit('Set GEMINI_API_KEY or GOOGLE_API_KEY in the environment.')
    payload = {
        'model': MODEL,
        'input': [{'type':'user_input','content':[{'type':'text','text':text,
            'annotations':[{'type':'speech_metadata','style':STYLE}]}]}],
        'response_format': {'type':'audio'},
        'generation_config': {'speech_config':[{'voice':VOICE}]},
    }
    req = urllib.request.Request(API, data=json.dumps(payload).encode(), headers={
        'Content-Type':'application/json','x-goog-api-key':key}, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=180) as res: data=json.load(res)
    except urllib.error.HTTPError as e:
        body=e.read().decode(errors='replace')
        # Only error diagnostics, never request headers or API key.
        raise RuntimeError(f'Gemini TTS returned HTTP {e.code}: {body[:900]}') from None
    blocks=[]
    if isinstance(data.get('output_audio'),dict) and data['output_audio'].get('data'):
        blocks.append(data['output_audio']['data'])
    for step in data.get('steps',[]):
        for item in step.get('content',[]):
            if item.get('type')=='audio' and item.get('data'):
                blocks.append(item['data'])
    if not blocks:
        raise RuntimeError('Gemini TTS response contained no audio block')
    return base64.b64decode(blocks[-1])

def load_env(path):
    if not path: return
    for raw in Path(path).read_text().splitlines():
        line=raw.strip()
        if not line or line.startswith('#') or '=' not in line: continue
        name,value=line.split('=',1)
        if name.strip() in ('GEMINI_API_KEY','GOOGLE_API_KEY'):
            value=value.strip()
            if len(value)>=2 and value[0]==value[-1] and value[0] in ('\"',"'"):
                value=value[1:-1]
            if value: os.environ.setdefault(name.strip(),value)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--env-file',help='Optional existing dotenv file; only the Gemini key is read')
    parser.add_argument('--force',action='store_true',help='Replace existing chapter audio')
    args=parser.parse_args()
    load_env(args.env_file)
    audio=ROOT/'demo/audio'; audio.mkdir(exist_ok=True)
    narration=json.loads((ROOT/'demo/narration.json').read_text())
    for i,chapter in enumerate(narration,1):
        out=audio/(chapter['scene']+'.wav')
        if out.exists() and out.stat().st_size>44 and not args.force:
            print(f'[{i}/{len(narration)}] reusing {chapter["scene"]}.wav')
            continue
        data=request(chapter['text'])
        if data[:4]!=b'RIFF' or data[8:12]!=b'WAVE':
            raise RuntimeError(f'Expected WAV bytes for {chapter["scene"]}')
        temp=out.with_suffix('.wav.tmp'); temp.write_bytes(data); temp.replace(out)
        print(f'[{i}/{len(narration)}] generated {chapter["scene"]} ({len(data)//1024} KiB)')
        time.sleep(.5)
    print(f'Model={MODEL}; voice={VOICE}; voice direction recorded in script')

if __name__=='__main__': main()
