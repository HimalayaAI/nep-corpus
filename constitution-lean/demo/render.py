#!/usr/bin/env python3
"""Render the narrated Manim explainer with no subtitle overlays."""
import argparse,json,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def run(*args):
    subprocess.run(args,cwd=ROOT,check=True)

def duration(path):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',str(path)],text=True))

p=argparse.ArgumentParser(); p.add_argument('--preview',action='store_true'); p.add_argument('--audio-only',action='store_true'); args=p.parse_args()
chapters=json.loads((ROOT/'demo/narration.json').read_text())
audio=ROOT/'demo/audio'; audio.mkdir(exist_ok=True)
timing={}
for c in chapters:
    wav=audio/(c['scene']+'.wav')
    if not wav.exists():
        raise SystemExit(f'Missing narration WAV: {wav}. Run demo/synthesize_gemini.py first or provide chapter WAVs.')
    timing[c['scene']]=duration(wav)
(audio/'timing.json').write_text(json.dumps(timing,indent=2)+'\n')
if args.audio_only: raise SystemExit(0)
run('python3','scripts/export_corpus.py')
python=ROOT/'.tooling/video-venv/bin/python'
quality='l' if args.preview else 'h'
run(str(python),'-m','manim',f'-q{quality}','--fps','30','--disable_caching','--media_dir','demo/media','demo/scenes.py',*[c['scene'] for c in chapters])
folder=ROOT/'demo/media/videos/scenes'/('480p30' if args.preview else '1080p30')
files=[folder/(c['scene']+'.mp4') for c in chapters]
concat=ROOT/'demo/concat.txt'; concat.write_text(''.join(f"file '{f}'\n" for f in files))
markers=[]; offset=0
for c,f in zip(chapters,files):
    scene_duration=duration(f)
    markers.append({'scene':c['scene'],'title':c['title'],'start':round(offset,3),'duration':scene_duration})
    offset+=scene_duration
(ROOT/'output/chapters.json').write_text(json.dumps(markers,indent=2)+'\n')
out=ROOT/'output'/('constitution-demo-preview.mp4' if args.preview else 'constitution-demo.mp4')
run('ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(concat),'-map','0:v:0','-map','0:a:0','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart',str(out))
print(f'Rendered {out}: {duration(out):.1f}s')

# A complete short cut for social feeds, using the same chapter audio and frames.
if not args.preview:
    short_scenes = {'FlagWitness', 'TwoHouses', 'Threshold', 'StructuralRelease'}
    short_files = [f for c, f in zip(chapters, files) if c['scene'] in short_scenes]
    if len(short_files) != len(short_scenes):
        raise ValueError('Missing social-cut chapter')
    short_list = ROOT/'tmp/social-concat.txt'
    short_list.parent.mkdir(exist_ok=True)
    short_list.write_text(''.join(f"file '{f}'\n" for f in short_files))
    run('ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0',
        '-i',str(short_list),'-map','0:v:0','-map','0:a:0','-c:v','copy','-c:a','aac',
        '-b:a','160k','-movflags','+faststart',str(ROOT/'output/constitution-demo-short.mp4'))
