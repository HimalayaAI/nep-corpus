#!/usr/bin/env python3
"""Generate the bilingual Himalaya TTS narration; credentials stay in environment."""
import argparse
import hashlib
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODEL = 'himalaya-tts-115m'
VOICE = 'default'


def load_env(path):
    if not path:
        return
    for raw in Path(path).read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith('#') or '=' not in line:
            continue
        name, value = line.split('=', 1)
        name, value = name.strip(), value.strip().strip('"').strip("'")
        if name in ('TARKA_API_KEY', 'TARKA_BASE_URL') and value:
            os.environ.setdefault(name, value)


def synthesize(text):
    key = os.environ.get('TARKA_API_KEY')
    if not key:
        raise SystemExit('Set TARKA_API_KEY or pass --env-file with a TARKA_API_KEY entry.')
    base = os.environ.get('TARKA_BASE_URL', 'https://tarka.rest/v1').rstrip('/')
    if not base.endswith('/v1'):
        base += '/v1'
    payload = {
        'model': MODEL,
        'input': text,
        'voice': VOICE,
        'response_format': 'wav',
        'speed': 1,
    }
    req = urllib.request.Request(
        base + '/audio/speech',
        data=json.dumps(payload, ensure_ascii=False).encode('utf-8'),
        headers={'Authorization': 'Bearer ' + key, 'Content-Type': 'application/json'},
        method='POST',
    )
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=240) as response:
                data = response.read()
            if data[:4] != b'RIFF' or data[8:12] != b'WAVE':
                raise RuntimeError('Tarka response was not a WAV file.')
            return data
        except urllib.error.HTTPError as error:
            detail = error.read().decode(errors='replace')[:500]
            if error.code in (429, 500, 502, 503, 504) and attempt < 3:
                time.sleep(2 ** attempt)
                continue
            raise RuntimeError(f'Tarka TTS returned HTTP {error.code}: {detail}') from None
    raise RuntimeError('Tarka TTS retry limit reached.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--env-file', help='Optional existing dotenv file; only Tarka settings are read')
    parser.add_argument('--narration', default='demo/narration-himalaya.json', help='Narration JSON, relative to constitution-lean')
    parser.add_argument('--audio-dir', default='demo/audio/himalaya', help='Output directory, relative to constitution-lean')
    parser.add_argument('--manifest', default='output/himalaya-tts-narration-manifest.json', help='Output manifest, relative to constitution-lean')
    parser.add_argument('--force', action='store_true', help='Replace existing chapter audio')
    args = parser.parse_args()
    load_env(args.env_file)

    narration_path = ROOT / args.narration
    chapters = json.loads(narration_path.read_text())
    audio_dir = ROOT / args.audio_dir
    audio_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = ROOT / args.manifest
    previous = json.loads(manifest_path.read_text()) if manifest_path.exists() else {}
    previous_chapters = {c['scene']: c for c in previous.get('chapters', [])}
    records = []
    for index, chapter in enumerate(chapters, 1):
        out = audio_dir / f"{chapter['scene']}.wav"
        expected_text_hash = hashlib.sha256(chapter['text'].encode()).hexdigest()
        prior = previous_chapters.get(chapter['scene'], {})
        reusable = (
            not args.force and out.exists() and out.stat().st_size > 44
            and previous.get('model') == MODEL and previous.get('voice') == VOICE
            and prior.get('narration_sha256') == expected_text_hash
            and prior.get('sha256') == hashlib.sha256(out.read_bytes()).hexdigest()
        )
        if reusable:
            print(f"[{index}/{len(chapters)}] reusing {chapter['scene']}.wav")
            data = out.read_bytes()
        else:
            data = synthesize(chapter['text'])
            temp = out.with_suffix('.wav.tmp')
            temp.write_bytes(data)
            temp.replace(out)
            print(f"[{index}/{len(chapters)}] generated {chapter['scene']} ({len(data) // 1024} KiB)")
            time.sleep(.4)
        records.append({
            'scene': chapter['scene'],
            'sha256': hashlib.sha256(data).hexdigest(),
            'bytes': len(data),
            'narration_sha256': hashlib.sha256(chapter['text'].encode()).hexdigest(),
        })

    manifest = {
        'provider': 'Tarka REST API',
        'model': MODEL,
        'voice': VOICE,
        'voice_note': 'Same model and default voice selection for each chapter; English and Nepali clause are synthesized in one request.',
        'narration_file': 'demo/narration-himalaya.json',
        'chapters': records,
    }
    manifest_path.write_text(json.dumps(manifest, indent=2) + '\n')
    print(f'Model={MODEL}; voice={VOICE}; chapters={len(chapters)}')


if __name__ == '__main__':
    main()
